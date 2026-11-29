package io.github.ibennani.tydlig.steps

import org.junit.Assert.assertEquals
import org.junit.Assert.assertTrue
import org.junit.Test

/**
 * Model: a 6-character text, width = 6 * 0.6 * size * fontScale (px).
 * fitSize may only shrink the size, never below 70 % of the target.
 */
class FitSizeTest {
    private val target = 34f
    private val floor = target * MIN_FIT_RATIO

    private fun fitsIn(widthPx: Float, fontScale: Float): (Float) -> Boolean =
        { s -> 6 * 0.6f * s * fontScale <= widthPx }

    @Test
    fun fontScale10_keepsTargetWhenItFits() {
        val r = fitSize(target, 0.5f, fitsIn(220f, 1.0f))
        assertEquals(target, r, 0.0001f)
    }

    @Test
    fun fontScale13_keepsTargetWhenItFits() {
        val r = fitSize(target, 0.5f, fitsIn(220f, 1.3f))
        assertEquals(target, r, 0.0001f)
    }

    @Test
    fun fontScale20_shrinksToFitAndStaysAboveFloor() {
        val fits = fitsIn(220f, 2.0f)
        val r = fitSize(target, 0.5f, fits)
        assertTrue("ska krympa", r < target)
        assertTrue("ska ryms", fits(r))
        assertTrue("ej under golv ${floor}", r >= floor)
    }

    @Test
    fun neverBelowFloorForAnyScale() {
        for (f in listOf(1.0f, 1.3f, 2.0f, 2.5f)) {
            val r = fitSize(target, 0.5f, fitsIn(150f, f))
            assertTrue("fontScale $f: $r under golv $floor", r >= floor - 0.0001f)
        }
    }

    @Test
    fun returnsFloorWhenNothingFits() {
        val r = fitSize(target, 0.5f, fitsIn(10f, 2.0f))
        assertEquals(floor, r, 0.0001f)
    }
}
