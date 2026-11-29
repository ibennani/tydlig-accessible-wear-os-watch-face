package io.github.ibennani.tydlig.steps

import androidx.health.services.client.PassiveListenerService
import androidx.health.services.client.data.DataPointContainer
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.runBlocking

/** Receives passive daily updates from Health Services; used as a trigger to read the step counter. */
class StepsPassiveService : PassiveListenerService() {

    override fun onNewDataPointsReceived(dataPoints: DataPointContainer) {
        runBlocking(Dispatchers.IO) {
            // The Health Services callback is only a trigger to read the hardware counter.
            StepSensors.sampleAndRecord(applicationContext, "passive")
        }
    }
}
