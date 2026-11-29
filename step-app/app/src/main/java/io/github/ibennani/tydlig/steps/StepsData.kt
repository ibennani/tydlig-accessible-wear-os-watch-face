package io.github.ibennani.tydlig.steps

import android.content.Context
import androidx.datastore.core.DataStore
import androidx.datastore.preferences.core.Preferences
import androidx.datastore.preferences.core.doublePreferencesKey
import androidx.datastore.preferences.core.edit
import androidx.datastore.preferences.core.intPreferencesKey
import androidx.datastore.preferences.core.longPreferencesKey
import androidx.datastore.preferences.core.stringPreferencesKey
import androidx.datastore.preferences.preferencesDataStore
import android.util.Log
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.map
import java.time.LocalDate
import java.time.LocalTime
import java.time.ZoneId
import java.time.ZonedDateTime

private val Context.stepsStore: DataStore<Preferences> by preferencesDataStore(name = "steps")

const val DEFAULT_GOAL = 6000
const val GOAL_STEP = 500
/**
 * Daily data. The source is the hardware step counter (TYPE_STEP_COUNTER), cumulative since boot.
 * daily = carry + (counter - baseline). hours[h] = daily total at the last sample in hour h, -1 = none.
 */
data class StepsState(
    val date: String = "",
    val daily: Long = 0,
    val baselineTime: Long? = null,
    val hours: LongArray = LongArray(24) { -1L },
    val goal: Int = DEFAULT_GOAL,
) {
}

/** Largest steps value accepted from the steps hint in tydlig://steps?steps=N. */
const val MAX_STEPS_HINT = 1_000_000L

/** Parses the optional steps hint. Returns null when it is missing, not a number, negative or implausibly large. */
fun parseStepsHint(raw: String?): Long? {
    val value = raw?.trim()?.toLongOrNull() ?: return null
    return if (value in 0..MAX_STEPS_HINT) value else null
}

/** Steps to add to today's total so that it reaches the hint. 0 when there is no hint or the total is already at least the hint. */
fun hintAdjustment(total: Long, hint: Long?): Long =
    if (hint != null && hint > total) hint - total else 0L

/** Steps per hour: steps(h) = total at end of h minus total at end of h-1 (0 at midnight). Missing hours are carried forward. */
fun hourlySteps(hours: LongArray): LongArray {
    val result = LongArray(24)
    var prevEnd = 0L
    var lastKnown: Long? = null
    for (h in 0..23) {
        if (hours[h] >= 0) lastKnown = hours[h]
        val end = lastKnown
        if (end != null) {
            result[h] = maxOf(0L, end - prevEnd)
            prevEnd = end
        }
    }
    return result
}

class StepsRepository(private val context: Context) {
    private val zone: ZoneId = ZoneId.systemDefault()

    private object Keys {
        val DATE = stringPreferencesKey("date")
        val BASELINE = longPreferencesKey("baseline")
        val BASELINE_TIME = longPreferencesKey("baseline_time")
        val LAST_COUNTER = longPreferencesKey("last_counter")
        val CARRY = longPreferencesKey("carry")
        val DAILY = longPreferencesKey("daily")
        val HOURS = stringPreferencesKey("hours")
        val GOAL = intPreferencesKey("goal")
    }

    val state: Flow<StepsState> = context.stepsStore.data.map { p ->
        val today = today()
        if (p[Keys.DATE] != today) {
            StepsState(date = today, goal = p[Keys.GOAL] ?: DEFAULT_GOAL)
        } else {
            StepsState(
                date = today,
                daily = p[Keys.DAILY] ?: 0L,
                baselineTime = p[Keys.BASELINE_TIME],
                hours = parseHours(p[Keys.HOURS]),
                goal = p[Keys.GOAL] ?: DEFAULT_GOAL,
            )
        }
    }

    private fun today(): String = LocalDate.now(zone).toString()

    /**
     * Takes a counter value and updates today's steps. Handles a day change (new baseline) and
     * a reboot (counter lower than the last seen value: steps counted before the reboot go to carry).
     * Returns today's steps.
     */
    suspend fun recordCounter(counter: Long, now: ZonedDateTime = ZonedDateTime.now(zone), hint: Long? = null): Long {
        var total = 0L
        context.stepsStore.edit { p ->
            val today = now.toLocalDate().toString()
            if (p[Keys.DATE] != today) {
                p[Keys.DATE] = today
                p[Keys.BASELINE] = counter
                p[Keys.BASELINE_TIME] = now.toInstant().toEpochMilli()
                p[Keys.LAST_COUNTER] = counter
                p[Keys.CARRY] = 0L
                p[Keys.DAILY] = 0L
                p[Keys.HOURS] = encodeHours(LongArray(24) { -1L })
            }
            if (p[Keys.BASELINE] == null || p[Keys.BASELINE_TIME] == null) {
                // No baseline for today yet (e.g. after an update from an older version): set it now.
                p[Keys.BASELINE] = counter
                p[Keys.BASELINE_TIME] = now.toInstant().toEpochMilli()
                p[Keys.LAST_COUNTER] = counter
                p[Keys.CARRY] = 0L
            }
            var baseline = p[Keys.BASELINE] ?: counter
            val last = p[Keys.LAST_COUNTER] ?: counter
            var carry = p[Keys.CARRY] ?: 0L
            if (counter < last) {
                // Reboot: the counter restarts from 0. Add up the steps counted before the reboot.
                carry += last - baseline
                baseline = 0L
            }
            total = carry + (counter - baseline)
            // Steps hint from the watch face: move today's baseline so that today's total matches it.
            // Only today's baseline changes; the hour of this sample gets the difference.
            val extra = hintAdjustment(total, hint)
            if (extra > 0) {
                baseline -= extra
                total += extra
            }
            p[Keys.BASELINE] = baseline
            p[Keys.CARRY] = carry
            p[Keys.LAST_COUNTER] = counter
            p[Keys.DAILY] = total
            val hours = parseHours(p[Keys.HOURS])
            hours[now.hour] = total
            p[Keys.HOURS] = encodeHours(hours)
        }
        return total
    }

    suspend fun setGoal(goal: Int) {
        if (goal <= 0) return
        context.stepsStore.edit { it[Keys.GOAL] = goal }
    }

    private fun parseHours(raw: String?): LongArray {
        val parts = raw?.split(",")?.map { it.toLongOrNull() ?: -1L }
        return if (parts != null && parts.size == 24) parts.toLongArray() else LongArray(24) { -1L }
    }

    private fun encodeHours(hours: LongArray): String = hours.joinToString(",")
}

fun currentHour(): Int = LocalTime.now().hour

/** "6482" -> "6 482" */
fun formatSteps(n: Long): String {
    val s = n.toString()
    val sb = StringBuilder()
    for ((i, c) in s.withIndex()) {
        if (i > 0 && (s.length - i) % 3 == 0) sb.append(' ')
        sb.append(c)
    }
    return sb.toString()
}
