package io.github.ibennani.tydlig.steps

import android.app.AlarmManager
import android.app.PendingIntent
import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent
import android.hardware.Sensor
import android.hardware.SensorEvent
import android.hardware.SensorEventListener
import android.hardware.SensorManager
import android.util.Log
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.launch
import kotlinx.coroutines.withTimeoutOrNull
import kotlin.coroutines.resume
import kotlinx.coroutines.suspendCancellableCoroutine
import java.time.ZonedDateTime
import java.time.temporal.ChronoUnit

private const val TAG = "Steps"

object StepSensors {
    private fun manager(ctx: Context): SensorManager = ctx.getSystemService(SensorManager::class.java)

    fun stepCounter(ctx: Context): Sensor? = manager(ctx).getDefaultSensor(Sensor.TYPE_STEP_COUNTER)

    /** Live updates while the app is visible: SENSOR_DELAY_FASTEST with maxReportLatencyUs=0. */
    fun registerLive(ctx: Context, listener: SensorEventListener): Boolean {
        val sensor = stepCounter(ctx) ?: return false
        return manager(ctx).registerListener(listener, sensor, SensorManager.SENSOR_DELAY_FASTEST, 0)
    }

    fun unregisterLive(ctx: Context, listener: SensorEventListener) {
        manager(ctx).unregisterListener(listener)
    }

    /** Reads the hardware counter once: register, take the first event, unregister. Returns null on timeout. */
    suspend fun readCounterOnce(ctx: Context, timeoutMs: Long = 8_000L): Long? {
        val sm = manager(ctx)
        val sensor = stepCounter(ctx) ?: return null
        return withTimeoutOrNull(timeoutMs) {
            suspendCancellableCoroutine { cont ->
                val listener = object : SensorEventListener {
                    override fun onSensorChanged(event: SensorEvent) {
                        sm.unregisterListener(this)
                        if (cont.isActive) cont.resume(event.values[0].toLong())
                    }
                    override fun onAccuracyChanged(sensor: Sensor?, accuracy: Int) {}
                }
                cont.invokeOnCancellation { sm.unregisterListener(listener) }
                sm.registerListener(listener, sensor, SensorManager.SENSOR_DELAY_FASTEST, 0)
            }
        }
    }

    /** Reads the counter and saves it to the data store. Returns today's steps, or null. */
    suspend fun sampleAndRecord(ctx: Context, source: String, hint: Long? = null): Long? {
        val counter = readCounterOnce(ctx)
        if (counter == null) {
            Log.w(TAG, "sampling ($source): no sensor event before the timeout")
            return null
        }
        val total = StepsRepository(ctx).recordCounter(counter, ZonedDateTime.now(), hint)
        return total
    }
}

/** Inexact hourly alarm (setAndAllowWhileIdle, no special permission needed). */
object HourlyAlarm {
    private const val REQUEST = 4721

    fun schedule(ctx: Context) {
        val am = ctx.getSystemService(AlarmManager::class.java)
        val next = ZonedDateTime.now().truncatedTo(ChronoUnit.HOURS).plusHours(1)
        val pi = PendingIntent.getBroadcast(
            ctx, REQUEST, Intent(ctx, HourlySampleReceiver::class.java),
            PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE,
        )
        am.setAndAllowWhileIdle(AlarmManager.RTC, next.toInstant().toEpochMilli(), pi)
    }
}

class HourlySampleReceiver : BroadcastReceiver() {
    override fun onReceive(context: Context, intent: Intent) {
        val app = context.applicationContext
        val pending = goAsync()
        CoroutineScope(Dispatchers.IO).launch {
            try {
                StepSensors.sampleAndRecord(app, "hourly")
            } finally {
                HourlyAlarm.schedule(app)
                pending.finish()
            }
        }
    }
}

class BootReceiver : BroadcastReceiver() {
    override fun onReceive(context: Context, intent: Intent) {
        if (intent.action != Intent.ACTION_BOOT_COMPLETED) return
        val app = context.applicationContext
        val pending = goAsync()
        CoroutineScope(Dispatchers.IO).launch {
            try {
                StepSensors.sampleAndRecord(app, "boot")
            } finally {
                HourlyAlarm.schedule(app)
                pending.finish()
            }
        }
    }
}
