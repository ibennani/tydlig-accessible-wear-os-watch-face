package io.github.ibennani.tydlig.steps

import org.junit.Assert.assertEquals
import org.junit.Assert.assertNull
import org.junit.Test

class StepsHintTest {
    @Test
    fun missingOrInvalidHintIsIgnored() {
        assertNull(parseStepsHint(null))
        assertNull(parseStepsHint(""))
        assertNull(parseStepsHint("abc"))
        assertNull(parseStepsHint("12.5"))
        assertNull(parseStepsHint("-5"))
        assertNull(parseStepsHint("${MAX_STEPS_HINT + 1}"))
    }

    @Test
    fun validHintIsParsed() {
        assertEquals(0L, parseStepsHint("0"))
        assertEquals(5241L, parseStepsHint("5241"))
        assertEquals(5241L, parseStepsHint(" 5241 "))
        assertEquals(MAX_STEPS_HINT, parseStepsHint("$MAX_STEPS_HINT"))
    }

    @Test
    fun adjustmentReachesHintOnlyWhenHigher() {
        assertEquals(0L, hintAdjustment(0L, null))
        assertEquals(5241L, hintAdjustment(0L, 5241L))
        assertEquals(1000L, hintAdjustment(4241L, 5241L))
        assertEquals(0L, hintAdjustment(5241L, 5241L))
        assertEquals(0L, hintAdjustment(6000L, 5241L))
    }
}
