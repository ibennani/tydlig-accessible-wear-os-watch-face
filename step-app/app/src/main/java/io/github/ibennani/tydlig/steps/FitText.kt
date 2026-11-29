package io.github.ibennani.tydlig.steps

import androidx.compose.foundation.text.BasicText
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.text.AnnotatedString
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.rememberTextMeasurer
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.Constraints
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.sp
import kotlin.math.max

/** Smallest allowed share of the target size. */
const val MIN_FIT_RATIO = 0.7f

/**
 * Pure scaling logic (testable on the JVM): starts at [target] and shrinks by [step] until [fits] is true.
 * Never shrinks below [MIN_FIT_RATIO] * target. If the text does not fit at the floor, the floor is returned.
 */
fun fitSize(target: Float, step: Float, fits: (Float) -> Boolean): Float {
    val floor = target * MIN_FIT_RATIO
    var s = target
    while (s > floor && !fits(s)) {
        s = max(floor, s - step)
    }
    return s
}

/**
 * Text that shrinks (one line, never below 70 % of the target size) so that it fits in [maxWidth] x [maxHeight].
 * The system font scale ([LocalDensity]) affects the target size automatically because sp is used.
 */
@Composable
fun FitText(
    text: String,
    sizeSp: Float,
    color: Color,
    maxWidth: Dp,
    maxHeight: Dp,
    modifier: Modifier = Modifier,
    fontWeight: FontWeight? = null,
) {
    val measurer = rememberTextMeasurer()
    val density = LocalDensity.current
    val wPx = with(density) { maxWidth.roundToPx() }
    val hPx = with(density) { maxHeight.roundToPx() }
    val fitted = fitSize(sizeSp, step = 0.5f) { s ->
        val r = measurer.measure(
            text = AnnotatedString(text),
            style = TextStyle(fontSize = s.sp, fontWeight = fontWeight),
            maxLines = 1,
            softWrap = false,
            constraints = Constraints(maxWidth = wPx, maxHeight = hPx),
        )
        !r.didOverflowWidth && !r.didOverflowHeight
    }
    BasicText(
        text = text,
        modifier = modifier,
        style = TextStyle(color = color, fontSize = fitted.sp, fontWeight = fontWeight, textAlign = TextAlign.Center),
        maxLines = 1,
        softWrap = false,
        overflow = TextOverflow.Ellipsis,
    )
}
