# Tydlig: accessible Wear OS watch face and Steps app

Two projects for Wear OS (Galaxy Watch, Android 16 / API 36):

- **watchface/**: the *Tydlig* watch face (Watch Face Format v4). It is resource-only and
  includes screen reader (TalkBack) descriptions for the date, time, steps, battery, heart
  rate, weather and touch zones. English by default, Swedish in `res/raw-sv/` and `res/values-sv/`.
- **step-app/**: the *Steps* app (Kotlin, Jetpack Compose for Wear OS). It reads the watch's step
  counter, shows today's steps, hour-by-hour steps and a daily goal. Reachable from the watch face
  via the step zone. English by default, Swedish in `res/values-sv/`.

Package names: `io.github.ibennani.tydlig` (watch face) and `io.github.ibennani.tydlig.steps` (app).

## Build

Requirements: Android SDK with build-tools 36.0.0 and platform android-36, JDK 17, and a
signing keystore of your own.

```sh
export ANDROID_SDK_ROOT=/path/to/Android/Sdk
export TYDLIG_KEYSTORE=/path/to/your-keystore.jks
export TYDLIG_KEY_ALIAS=your-key-alias
export TYDLIG_KEYSTORE_PASSWORD='your-password'   # or read it from a file in your shell

# Watch face
cd watchface && ./build.sh          # writes build/tydlig-watchface.apk

# Steps app
cd step-app && ./gradlew :app:assembleRelease    # writes app/build/outputs/apk/release/app-release.apk
```

The app build fails with a clear message if the `TYDLIG_*` variables are missing for a release build.
Debug builds do not need a keystore.

## Install

```sh
adb install -r tydlig-watchface-1.0.0.apk
adb install -r app-release.apk
```

Then set the watch face from the watch's watch face picker, or with
`am broadcast -a com.google.android.wearable.app.DEBUG_SURFACE --es operation set-watchface --es watchFaceId io.github.ibennani.tydlig`.

## Deep links

- `tydlig://steps?goal=10000` sets the daily goal (also available as the Int intent extra `goal`).

## Notes

- The step counter is the hardware sensor (`TYPE_STEP_COUNTER`). Steps before the first start of the day
  cannot be recovered, so the app shows "counting from HH:MM".
- Health Services passive updates are used only as a trigger to read the hardware counter.
- Hourly samples use an inexact alarm (`setAndAllowWhileIdle`), so hour boundaries can be a few minutes late.
