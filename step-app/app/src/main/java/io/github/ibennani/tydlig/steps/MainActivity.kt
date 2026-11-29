package io.github.ibennani.tydlig.steps

import android.Manifest
import android.app.Application
import android.content.Intent
import android.content.pm.PackageManager
import android.hardware.SensorEvent
import android.hardware.SensorEventListener
import androidx.activity.viewModels
import java.time.Instant
import java.time.ZoneId
import java.time.format.DateTimeFormatter
import kotlinx.coroutines.flow.filterNotNull
import android.util.Log
import java.util.concurrent.ExecutionException
import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.BoxWithConstraints
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.aspectRatio
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.runtime.Composable
import androidx.compose.runtime.collectAsState
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.drawscope.Stroke
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.compose.ui.res.stringResource
import androidx.compose.ui.semantics.CustomAccessibilityAction
import androidx.compose.ui.semantics.LiveRegionMode
import androidx.compose.ui.semantics.ProgressBarRangeInfo
import androidx.compose.ui.semantics.clearAndSetSemantics
import androidx.compose.ui.semantics.contentDescription
import androidx.compose.ui.semantics.customActions
import androidx.compose.ui.semantics.heading
import androidx.compose.ui.semantics.liveRegion
import androidx.compose.ui.semantics.progressBarRangeInfo
import androidx.compose.ui.semantics.semantics
import androidx.compose.foundation.layout.sizeIn
import androidx.compose.ui.text.style.TextAlign
import androidx.core.content.ContextCompat
import androidx.health.services.client.HealthServices
import androidx.health.services.client.data.PassiveListenerConfig
import androidx.health.services.client.data.DataType
import androidx.lifecycle.AndroidViewModel
import androidx.lifecycle.viewModelScope
import androidx.lifecycle.lifecycleScope
import androidx.wear.compose.foundation.lazy.ScalingLazyColumn
import androidx.wear.compose.foundation.lazy.rememberScalingLazyListState
import androidx.wear.compose.material.Button
import androidx.wear.compose.material.ButtonDefaults
import androidx.wear.compose.material.MaterialTheme
import androidx.wear.compose.material.Text
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.delay
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.combine
import kotlinx.coroutines.flow.flow
import kotlinx.coroutines.flow.stateIn
import kotlinx.coroutines.launch
import java.util.Locale
import kotlin.math.min
import kotlin.math.roundToInt

private val Track = Color(0xFF282C34)
private val Green = Color(0xFF76CF8A)
private val Blue = Color(0xFF60C2FE)
private val Grey = Color(0xFFC8CDD7)
private val MutedText = Color(0xFFAAB0BE)
private val PastText = Color(0xFFD7DCE6)

data class UiState(val steps: StepsState, val hour: Int)

class StepsViewModel(app: Application) : AndroidViewModel(app) {
    private val repo = StepsRepository(app)
    private val hourTicker: Flow<Int> = flow {
        while (true) {
            emit(currentHour())
            delay(30_000)
        }
    }

    val ui = combine(repo.state, hourTicker) { s, h -> UiState(s, h) }
        .stateIn(viewModelScope, SharingStarted.Eagerly, UiState(StepsState(), currentHour()))

    private val liveCounter = MutableStateFlow<Long?>(null)

    init {
        // StateFlow conflates: the latest counter value is always saved.
        viewModelScope.launch(Dispatchers.IO) {
            liveCounter.filterNotNull().collect { repo.recordCounter(it, java.time.ZonedDateTime.now()) }
        }
    }

    fun onLiveCounter(counter: Long) {
        liveCounter.value = counter
    }

    fun setGoal(goal: Int) {
        viewModelScope.launch(Dispatchers.IO) { repo.setGoal(goal) }
    }
}

private const val TAG = "Steps"

class MainActivity : ComponentActivity() {

    private val permissionGranted = MutableStateFlow(false)
    private val vm: StepsViewModel by viewModels()

    private val liveListener = object : SensorEventListener {
        override fun onSensorChanged(event: SensorEvent) {
            vm.onLiveCounter(event.values[0].toLong())
        }
        override fun onAccuracyChanged(sensor: android.hardware.Sensor?, accuracy: Int) {}
    }

    override fun onResume() {
        super.onResume()
        StepSensors.registerLive(this, liveListener)
    }

    override fun onPause() {
        StepSensors.unregisterLive(this, liveListener)
        super.onPause()
    }

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        HourlyAlarm.schedule(this)
        handleGoalFromIntent(intent)
        handleStepsHintFromIntent(intent)
        permissionGranted.value = hasPermission()
        if (permissionGranted.value) registerPassiveListener()

        setContent {
            val granted by permissionGranted.collectAsState()
            val launcher = androidx.activity.compose.rememberLauncherForActivityResult(
                ActivityResultContracts.RequestPermission()
            ) { ok ->
                permissionGranted.value = ok
                if (ok) registerPassiveListener()
            }
            val vm: StepsViewModel = androidx.lifecycle.viewmodel.compose.viewModel()
            StepsApp(
                granted = granted,
                onRequestPermission = { launcher.launch(Manifest.permission.ACTIVITY_RECOGNITION) },
                vm = vm,
            )
        }
    }

    override fun onNewIntent(intent: Intent) {
        super.onNewIntent(intent)
        handleGoalFromIntent(intent)
        handleStepsHintFromIntent(intent)
    }

    private fun hasPermission(): Boolean =
        ContextCompat.checkSelfPermission(this, Manifest.permission.ACTIVITY_RECOGNITION) ==
            PackageManager.PERMISSION_GRANTED

    /** Registers StepsPassiveService for daily data. Requires ACTIVITY_RECOGNITION. */
    private fun registerPassiveListener() {
        val client = HealthServices.getClient(this).passiveMonitoringClient
        val config = PassiveListenerConfig.builder()
            .setDataTypes(setOf(DataType.STEPS_DAILY))
            .build()
        val future = client.setPassiveListenerServiceAsync(StepsPassiveService::class.java, config)
        future.addListener({
            try {
                future.get()
            } catch (e: ExecutionException) {
                Log.e(TAG, "setPassiveListenerServiceAsync failed", e.cause ?: e)
            } catch (e: InterruptedException) {
                Thread.currentThread().interrupt()
                Log.e(TAG, "setPassiveListenerServiceAsync was interrupted", e)
            }
        }, ContextCompat.getMainExecutor(this))
        // Ask Health Services to deliver pending passive data now.
        val flush = client.flushAsync()
        flush.addListener({
            try {
                flush.get()
            } catch (e: ExecutionException) {
                Log.e(TAG, "flushAsync failed", e.cause ?: e)
            } catch (e: InterruptedException) {
                Thread.currentThread().interrupt()
            }
        }, ContextCompat.getMainExecutor(this))
    }

    /** Today's steps from the steps hint in tydlig://steps?steps=N (invalid values are ignored). */
    private fun handleStepsHintFromIntent(intent: Intent?) {
        val hint = parseStepsHint(intent?.data?.getQueryParameter("steps")) ?: return
        lifecycleScope.launch(Dispatchers.IO) { StepSensors.sampleAndRecord(this@MainActivity, "hint", hint) }
    }

    /** Goal from the intent extra "goal" (Int) or from the deep link tydlig://steps?goal=NNNN. */
    private fun handleGoalFromIntent(intent: Intent?) {
        val fromExtra = intent?.getIntExtra("goal", -1) ?: -1
        val fromLink = intent?.data?.getQueryParameter("goal")?.toIntOrNull() ?: -1
        val goal = if (fromExtra > 0) fromExtra else fromLink
        if (goal > 0) {
            lifecycleScope.launch(Dispatchers.IO) { StepsRepository(this@MainActivity).setGoal(goal) }
        }
    }
}

@Composable
fun StepsApp(granted: Boolean, onRequestPermission: () -> Unit, vm: StepsViewModel) {
    MaterialTheme {
        Box(Modifier.fillMaxSize().background(Color.Black)) {
            if (!granted) {
                PermissionScreen(onRequestPermission)
            } else {
                StepsScreen(vm)
            }
        }
    }
}

@Composable
private fun PermissionScreen(onRequest: () -> Unit) {
    Column(
        Modifier.fillMaxSize().padding(16.dp),
        verticalArrangement = Arrangement.Center,
        horizontalAlignment = Alignment.CenterHorizontally,
    ) {
        Text(stringResource(R.string.perm_text), color = Grey, textAlign = TextAlign.Center, fontSize = 14.sp)
        Spacer(Modifier.height(10.dp))
        Button(onClick = onRequest, colors = ButtonDefaults.primaryButtonColors()) {
            Text(stringResource(R.string.perm_allow))
        }
    }
}

@Composable
private fun StepsScreen(vm: StepsViewModel) {
    val ui by vm.ui.collectAsState()
    var showGoal by remember { mutableStateOf(false) }

    if (showGoal) {
        GoalScreen(goal = ui.steps.goal, onChange = { vm.setGoal(it) }, onDone = { showGoal = false })
        return
    }

    val hourly = hourlySteps(ui.steps.hours)
    val listState = rememberScalingLazyListState()

    ScalingLazyColumn(state = listState, modifier = Modifier.fillMaxSize()) {
        item { StepRing(ui.steps, onGoalClick = { showGoal = true }) }
        item {
            Text(
                stringResource(R.string.header_today, formatSteps(ui.steps.daily)),
                color = Grey, fontSize = 13.sp, textAlign = TextAlign.Center,
                modifier = Modifier.semantics { heading() },
            )
        }
        val first = hourly.indexOfFirst { it > 0 }
        if (ui.steps.daily == 0L || first < 0) {
            item { Text(stringResource(R.string.no_steps), color = MutedText, fontSize = 12.sp) }
        } else {
            val maxHour = (first..ui.hour).maxOfOrNull { hourly[it] } ?: 0L
            for (h in first..ui.hour) {
                item {
                    HourRow(
                        hour = h,
                        steps = hourly[h],
                        maxSteps = maxHour,
                        current = h == ui.hour,
                    )
                }
            }
        }
    }
}

@Composable
private fun StepRing(state: StepsState, onGoalClick: () -> Unit) {
    val baseline = state.baselineTime?.let {
        DateTimeFormatter.ofPattern("HH:mm").format(Instant.ofEpochMilli(it).atZone(ZoneId.systemDefault()))
    }
    val goal = state.goal.coerceAtLeast(1)
    val reached = state.daily >= goal
    val fraction = min(state.daily.toFloat() / goal.toFloat(), 1f)
    val percent = min(100L, Math.round(state.daily * 100.0 / goal))
    val reachedSuffix = if (reached) stringResource(R.string.ring_reached) else ""
    val baselineSuffix = if (baseline != null) stringResource(R.string.ring_baseline_desc, baseline) else ""
    val description = stringResource(
        R.string.ring_desc, formatSteps(state.daily), formatSteps(goal.toLong()), percent.toString(),
        reachedSuffix + baselineSuffix,
    )
    val changeGoal = stringResource(R.string.ring_change_goal)

    BoxWithConstraints(
        Modifier
            .fillMaxWidth(0.92f)
            .aspectRatio(1f)
            .semantics(mergeDescendants = true) {
                contentDescription = description
                progressBarRangeInfo = ProgressBarRangeInfo(
                    current = min(state.daily, goal.toLong()).toFloat(),
                    range = 0f..goal.toFloat(),
                )
                customActions = listOf(CustomAccessibilityAction(changeGoal) { onGoalClick(); true })
            },
        contentAlignment = Alignment.Center,
    ) {
        val strokeWidth = maxWidth * 0.05f
        Canvas(Modifier.fillMaxSize()) {
            val s = strokeWidth.toPx()
            val inset = s / 2
            val arcSize = Size(size.width - s, size.height - s)
            drawArc(
                color = Track, startAngle = -90f, sweepAngle = 360f, useCenter = false,
                topLeft = Offset(inset, inset), size = arcSize, style = Stroke(width = s),
            )
            if (fraction > 0f) {
                drawArc(
                    color = if (reached) Blue else Green, startAngle = -90f, sweepAngle = 360f * fraction,
                    useCenter = false, topLeft = Offset(inset, inset), size = arcSize, style = Stroke(width = s),
                )
            }
        }
        val lineW = maxWidth * 0.7f
        val h10 = maxWidth * 0.1f
        val h12 = maxWidth * 0.12f
        val h20 = maxWidth * 0.2f
        Column(horizontalAlignment = Alignment.CenterHorizontally) {
            FitText(stringResource(R.string.ring_steps), 12f, Grey, lineW, h10)
            FitText(formatSteps(state.daily), 34f, Color.White, lineW, h20, fontWeight = FontWeight.Bold)
            FitText(
                stringResource(R.string.ring_of, formatSteps(goal.toLong())),
                14f, MutedText, lineW, h12,
                modifier = Modifier.clickable(onClick = onGoalClick),
            )
            if (baseline != null) FitText(stringResource(R.string.ring_baseline, baseline), 10f, Grey, lineW, h10)
            Spacer(Modifier.height(4.dp))
            FitText(stringResource(R.string.ring_hint), 10f, Grey, lineW, h10)
            Text("▼", color = Grey, fontSize = 10.sp)
        }
    }
}

@Composable
private fun HourRow(hour: Int, steps: Long, maxSteps: Long, current: Boolean) {
    val from = String.format(Locale.US, "%02d", hour)
    val to = String.format(Locale.US, "%02d", (hour + 1) % 24)
    val textColor = if (current) Color.White else PastText
    val barColor = if (current) Blue else Green
    val fraction = if (maxSteps > 0) steps.toFloat() / maxSteps.toFloat() else 0f
    val description = if (current) {
        stringResource(R.string.hour_row_current, from, to, formatSteps(steps))
    } else {
        stringResource(R.string.hour_row, from, to, formatSteps(steps))
    }

    Column(
        Modifier
            .fillMaxWidth()
            .padding(horizontal = 16.dp, vertical = 3.dp)
            .clearAndSetSemantics { contentDescription = description },
    ) {
        Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.SpaceBetween) {
            Text("$from–$to", color = textColor, fontSize = 13.sp, fontWeight = if (current) FontWeight.Bold else FontWeight.Normal, modifier = Modifier.weight(1f))
            Text(formatSteps(steps), color = textColor, fontSize = 13.sp, fontWeight = if (current) FontWeight.Bold else FontWeight.Normal)
        }
        Box(
            Modifier.fillMaxWidth().height(6.dp).clip(RoundedCornerShape(3.dp)).background(Track)
        ) {
            if (fraction > 0f) {
                Box(Modifier.fillMaxWidth(fraction).height(6.dp).clip(RoundedCornerShape(3.dp)).background(barColor))
            }
        }
    }
}

@Composable
private fun GoalScreen(goal: Int, onChange: (Int) -> Unit, onDone: () -> Unit) {
    val minusDesc = stringResource(R.string.goal_down)
    val plusDesc = stringResource(R.string.goal_up)
    val valueDesc = stringResource(R.string.goal_value, formatSteps(goal.toLong()))
    Column(
        Modifier.fillMaxSize().padding(12.dp),
        verticalArrangement = Arrangement.Center,
        horizontalAlignment = Alignment.CenterHorizontally,
    ) {
        Text(stringResource(R.string.goal_title), color = Grey, fontSize = 13.sp, modifier = Modifier.semantics { heading() })
        Spacer(Modifier.height(6.dp))
        Row(verticalAlignment = Alignment.CenterVertically) {
            Button(
                onClick = { if (goal - GOAL_STEP >= GOAL_STEP) onChange(goal - GOAL_STEP) },
                modifier = Modifier.sizeIn(minWidth = 48.dp, minHeight = 48.dp)
                    .semantics { contentDescription = minusDesc },
            ) { Text("−") }
            Spacer(Modifier.width(10.dp))
            Text(
                formatSteps(goal.toLong()),
                color = Color.White, fontWeight = FontWeight.Bold, fontSize = 22.sp,
                modifier = Modifier.semantics {
                    liveRegion = LiveRegionMode.Polite
                    contentDescription = valueDesc
                },
            )
            Spacer(Modifier.width(10.dp))
            Button(
                onClick = { onChange(goal + GOAL_STEP) },
                modifier = Modifier.sizeIn(minWidth = 48.dp, minHeight = 48.dp)
                    .semantics { contentDescription = plusDesc },
            ) { Text("+") }
        }
        Spacer(Modifier.height(10.dp))
        Button(onClick = onDone, modifier = Modifier.sizeIn(minWidth = 48.dp, minHeight = 48.dp)) {
            Text(stringResource(R.string.btn_done))
        }
    }
}
