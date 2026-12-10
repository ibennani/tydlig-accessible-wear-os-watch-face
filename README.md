# Tydlig – an accessible Wear OS watch face

**Tydlig** (Swedish for *clear*) is a digital watch face for Wear OS whose colors follow the
sun through the day, with a small companion app that shows your steps hour by hour. It is
built to be **easy to read** and **usable with the TalkBack screen reader**.

![Tydlig at night, at golden hour and at midday](docs/images/hero.png)

*Screenshots from the watch of the face at night, at golden hour and at midday (step goal reached: the
step count turns white). English labels and fixed sample values; the system battery icon and the
notification dot are removed. On a Swedish watch the labels are in Swedish.*

Made with **[wear-os-watch-builder](https://github.com/ibennani/wear-os-watch-builder)**, a
skill that lets Claude design, build and install watch faces and watch apps on a Wear OS
watch over Wi-Fi, without Android Studio or Watch Face Studio.

---

## Contents

- [Features](#features)
- [Colors that follow the sun](#colors-that-follow-the-sun)
- [The Steps app](#the-steps-app)
- [Accessibility](#accessibility)
- [Install](#install)
- [Build from source](#build-from-source)
- [Repository layout](#repository-layout)
- [Requirements and testing](#requirements-and-testing)
- [Known limitations](#known-limitations)
- [Credits and licenses](#credits-and-licenses)

---

## Features

| | |
|---|---|
| **Time** | Large bold 24-hour time; each digit sits in a fixed-width box, so the time does not jump sideways |
| **Seconds** | A seconds ring runs around the edge in a recessed groove, with a small sparkling star at its tip; the tip always moves, and at the full minute the old ring is eaten away clockwise from 12 in the first half second |
| **Date and week** | "Sun 29 Nov" and "Week 48" |
| **Steps** | Today's steps; the number turns **white** when your daily goal (from Samsung Health / the watch) is reached |
| **Battery** | Percentage plus a thin ring that fills with the charge; the color goes from blue via green, yellow and orange to red |
| **Heart rate** | Beats per minute, colored by zone (under 60, 60–79, … 180 and over) |
| **Weather** | Temperature and a multi-colored icon (sun, moon, partly cloudy, cloudy, rain, sleet, snow, thunder, fog) |
| **3D look** | A raised outer rim, a groove for the seconds ring and a slightly sunken dial, lit from the upper left |
| **Taps** | Hours/minutes open alarms, seconds open the timer, heart rate starts a measurement, weather opens the weather app |
| **Settings** | In the watch face editor: color (follows the sun, or a fixed white, yellow, turquoise, green, pink or orange); show or hide the seconds, the sparkle, the date, the week number, the steps, the battery, the heart rate and the weather; seconds ring smooth, ticking (saves battery) or off; 24- or 12-hour clock; always-on brightness normal, dimmed (saves battery) or bright. The defaults look exactly like the face did before these settings existed |
| **Languages** | 46 languages, chosen automatically from the watch's language: Albanian, Arabic, Bosnian, Bulgarian, Catalan, Chinese (Simplified), Chinese (Traditional), Croatian, Czech, Danish, Dutch, English, Estonian, Finnish, French, German, Greek, Hebrew, Hindi, Hungarian, Icelandic, Indonesian, Irish, Italian, Japanese, Korean, Latvian, Lithuanian, Macedonian, Malay, Maltese, Norwegian Bokmål, Polish, Portuguese (Portugal and Brazil), Romanian, Russian, Serbian, Slovak, Slovenian, Spanish, Swedish, Thai, Turkish, Ukrainian and Vietnamese. The date follows each language's own format, and the week and date lines get a font size that fits the longest weekday and month in that language |

The watch face is written directly in Google's
[Watch Face Format](https://developer.android.com/training/wearables/wff) (version 4). It has
no code: everything, including the sun calculation, is XML and expressions.

## Colors that follow the sun

![The watch face in eight phases of the day: night, nautical twilight, blue hour, dusk, sun on the horizon, golden hour, morning and the highest sun of the day](docs/images/day-cycle.png)

*Screenshots from the watch: the eight phases are shown at the same clock time (12:00), with English labels and fixed sample values; the system battery icon and the notification dot are removed. The background of each phase is the color the watch face calculates for that phase.*

The background, the seconds ring, the date, the seconds and the step count change color
smoothly through the day. All colors have the same darkness (or lightness), so the
contrast stays the same; only the hue changes.

**How it works** – the watch face computes the **height of the sun** itself, every time it
draws:

1. **How far north the sun is today** (the declination, −23° in December to +23° in June),
   from the date.
2. **Where the sun is on its daily path** (the hour angle, 15° per hour), from the exact UTC
   time and the longitude, with the small *equation of time* correction.
3. **The sun's height**: `asin(sin φ · sin δ + cos φ · cos δ · cos H)`.
4. **Today's highest and lowest sun**: `90° − |φ − δ|` and `|φ + δ| − 90°`.
5. The color is chosen by where the sun is between today's lowest and highest point:
   night → nautical twilight → blue hour → dusk → sun on the horizon → golden hour →
   morning/afternoon → highest sun. Below the horizon the real angles are used
   (−4°, −6°, −12°, −18°); they are compressed only when the sun does not get that low
   (summer nights in the far north), so **every day passes through all colors**.

**Where you are**: a watch face cannot read the GPS position. Tydlig uses the watch's
**time zone** instead and a table of about 40 cities (Stockholm, London, Madrid, Canary
Islands, Casablanca, New York, Bangkok, Tokyo, Sydney …). When you travel and the watch
changes time zone, the colors follow the sun there. Unknown time zones use 50° latitude
and the longitude implied by the UTC offset.

The background colour is calculated once a minute (it only changes with the minute), so
the sun calculation is not repeated for every frame. The seconds ring and the sparkle still
follow the seconds.

**Always-on display** (since version 1.0.2): only the time (HH:mm, 24 h) is shown, in grey on a
black background, in the same place as the normal time. The rest is hidden.

## The Steps app

![The Steps app: a ring toward the daily goal, steps hour by hour, and a blue ring when the goal is reached](docs/images/steps-app.png)

*Renders of the Steps app.* Since watch face 1.0.7 the step count on the watch face is no longer a tap area; open the Steps app from the app list. The Steps app is not on Google Play.

- A ring that fills toward your daily goal (green; **blue** when the goal is reached), the
  step count and the goal.
- Scroll down (finger or rotating bezel/crown) for **steps hour by hour** with bars; the
  current hour is highlighted.
- Tap "of 10 000" to change the goal in steps of 500, or set it with the deep link
  `tydlig://steps?goal=10000`.
- Optional `steps=N` in the same link sets today's count to N (only upward; the baseline for
  today moves, earlier hours are unchanged). Invalid or negative values are ignored.
- The steps come **live from the watch's hardware step counter** while the app is open.
  In the background the app samples the counter about once an hour for the hourly bars.

On the day it is installed, the app counts from the moment it was installed; from the next
day it matches the daily step count.

The app cannot read Samsung Health's step goal (Samsung does not share it with other apps),
so it keeps its own goal. Set it to the same value as in Samsung Health.

## Accessibility

Tydlig is designed so that it **looks the same for everyone** and still works for people
who use the **TalkBack** screen reader, cannot tell some colors apart, or have low vision.

What is built in:

- **Screen reader texts** for everything that carries information, read as whole
  sentences. **One focus per item**, with the value and what a double-tap does together:

  | TalkBack focus | Example (English) |
  |---|---|
  | Date and week | *"Sunday 29 November, week 48"* |
  | Time (one unit, not digit by digit) | *"17:24, opens alarm"* |
  | Seconds | *"Seconds, opens timer"* |
  | Steps | *"5241 steps of 10000"* – adds *", goal reached"* |
  | Battery | *"battery 69 percent"* – adds *", low"* under 20 % |
  | Heart rate | *"heart rate 81 beats per minute, tap to measure"* |
  | Weather | *"2 degrees, partly cloudy, opens weather"* or *"weather unavailable, opens weather"* |

  Verified on the watch (Swedish): all seven are exposed to the accessibility system with
  the values filled in.
- **Decoration is silent**: background, rim, tick marks, seconds ring, sparkle and battery
  ring have no screen reader text.
- **Reading order**: date → time → steps → battery → heart rate → weather.
- **Every tap area says what it does**, in the same focus as its value (see the table).
- **Color is never the only signal**: the meaning of the white step count and the battery
  and heart-rate colors is also said in words (and the numbers are always shown).
- **Contrast**: every text meets at least **7:1** against the background in all 33 color
  steps of the day (worst case 10.4:1 for the date); WCAG asks 4.5:1.
- **Flashing**: the sparkle is small and changes only slightly in brightness; it can be
  turned off in the watch face editor ("Sparkle (animated)").
- **Steps app**: TalkBack reads the ring as progress ("6 482 of 10 000 steps, 65 percent"),
  each hour as one item ("08 to 09, 1 430 steps"), the goal buttons as "Increase the goal
  by 500" / "Decrease …", and the text follows the watch's font size (it shrinks to fit
  inside the ring if needed).
- **Languages**: the labels and every TalkBack text are translated into all 46 languages, so TalkBack pronounces them correctly.

How this was done is described in the skill's
[accessibility guide](https://github.com/ibennani/wear-os-watch-builder/blob/main/wear-os-watch-builder/references/accessibility.md),
including the automatic check that was run on this watch face.

**Lessons learned** (also added to the skill's guide): on this watch, screen reader texts
on full-screen `Group` elements were **not** exposed; texts on parts with tight bounds
(for example an invisible `PartDraw` over the date) were. Combining the value and the tap
action into one text halves the number of swipes.

Status: see [Known limitations](#known-limitations). Feedback from TalkBack users is very
welcome – please open an issue.

## Install

You need a Wear OS 6 watch (for example a Samsung Galaxy Watch with Wear OS 6) with
**Developer options** and **Wireless debugging** turned on, and `adb` on your computer.
The skill's guide [Prepare your watch](https://github.com/ibennani/wear-os-watch-builder#prepare-your-watch-once)
explains this step by step.

1. Download `tydlig-watchface-*.apk` and `tydlig-steps-*.apk` from
   [Releases](https://github.com/ibennani/tydlig-accessible-wear-os-watch-face/releases).
2. Connect to the watch and install both:
   ```bash
   adb connect <watch-ip>:<connection-port>
   adb install -r tydlig-watchface-1.0.6.apk
   adb install -r tydlig-steps-1.0.1.apk
   ```
3. Choose Tydlig as your watch face. On Samsung watches, sideloaded watch faces may not
   appear in the picker; activate it once with
   ```bash
   adb shell am broadcast -a com.google.android.wearable.app.DEBUG_SURFACE \
     --es operation set-watchface --es watchFaceId se.bennani.tydlig
   ```
   After that it is among your favourites.
4. Open the Steps app once from the app list and allow **physical activity**.

Or let Claude do all of it with the
[wear-os-watch-builder](https://github.com/ibennani/wear-os-watch-builder) skill.

## Build from source

Requirements: Android SDK with build-tools 36.0.0 and platform `android-36`, JDK 17, and
your own signing key (a `.jks` keystore).

```bash
export ANDROID_SDK_ROOT=/path/to/Android/Sdk
export TYDLIG_KEYSTORE=/path/to/your-keystore.jks
export TYDLIG_KEY_ALIAS=your-key-alias
export TYDLIG_KEYSTORE_PASSWORD='your-password'

# Watch face (no code: validate, compile resources, link, sign)
cd watchface && ./build.sh                       # -> build/tydlig-watchface.apk

# Steps app (Kotlin, Jetpack Compose for Wear OS)
cd step-app && ./gradlew :app:assembleRelease     # -> app/build/outputs/apk/release/
```

An app signed with your key cannot update an app signed with another key; uninstall first
if you switch between the release APKs and your own builds.

The images in `watchface/res/drawable-nodpi/` (rim and shading, sparkle, weather icons)
are generated by `tools/gen_res.py` (Python, Pillow, NumPy).

## Repository layout

```
watchface/                  the watch face (Watch Face Format v4, no code)
├── AndroidManifest.xml
├── build.sh                builds and signs the APK
├── i18n/                   texts, date formats and the generator for all languages
│   ├── watchface.template.xml  the watch face with placeholders for the texts
│   ├── strings.py          labels and TalkBack texts per language
│   ├── dates.py            weekday and month names and date order per language (CLDR)
│   └── generate.py         writes res/raw*/ and res/values*/, picks font sizes (needs Pillow)
└── res/
    ├── raw*/watchface.xml  the whole watch face, one per language (generated)
    ├── values*/strings.xml   editor and screen reader texts, one per language (generated)
    ├── drawable-nodpi/     rim and shading, sparkle, weather icons, preview
    └── font/               Roboto Regular and Bold
step-app/                   the Steps app (Kotlin, Compose for Wear OS, Health Services)
tools/gen_res.py            generates the watch face images
docs/images/                pictures for this README
licenses/                   font license
```

## Requirements and testing

- **Wear OS 6** (API 36) for the watch face (Watch Face Format version 4). The Steps app
  runs on Wear OS 3 and later (API 30).
- Developed and tested on a **Samsung Galaxy Watch (SM-L705F), Wear OS 6**.
- Tested on that watch (Swedish), before version 1.0.5: the sun calculation and colors,
  the seconds ring, the battery ring, the step goal from Samsung Health, the tap on the
  steps opening the Steps app, the screen reader texts (exposed with values filled in),
  and the Steps app reading the hardware step counter.
- **Version 1.0.5 is verified on that watch** (Swedish). The author has looked at the
  layout and approved it: the seconds hand-over at 12, the tighter battery ring, and heart
  rate and weather moved outward. The screenshots in this README are real screenshots
  from the watch, except the Steps app picture, which is a render.
- **Not tested on the watch yet**: the 36 languages added in version 1.0.8 and the 8 added in 1.0.9 (their font sizes are calculated, not seen on a watch); the always-on display; the English variant (it has
  been shown on the watch only through a test package, and it is validated against the
  schema); the TalkBack spoken order.

## Known limitations

- **TalkBack**: all seven texts are verified to be exposed on the watch (Galaxy Watch,
  Wear OS 6, Swedish). The **spoken order** has not been verified yet: the accessibility
  tree lists them as time, date, seconds, battery, steps, weather, heart rate, which may
  be Samsung's own sorting. Numbers are read without a thousands separator ("5241").
- **Tap areas**: measured on the test watch (480 px, 340 dpi), all tap areas are a little
  below the recommended 48 × 48 dp in at least one direction: time about 119 × 45,
  seconds 45 × 45, heart rate 60 × 29 and weather 75 × 26 dp. The
  weather area is now narrower than that, about 60 × 26 dp (estimated from the layout, not
  measured again). The layout is dense, so larger areas would overlap each other.
- **Text size**: a watch face cannot follow the watch's font size setting; Tydlig uses
  large text from the start instead. The Steps app follows the setting.
- **Location** is estimated from the time zone (no GPS for watch faces), so places far
  apart in the same time zone get the same colors.
- **Steps app**: steps taken before the app was first opened on a day cannot be read
  ("counting from HH:MM"); the hourly bars can be a few minutes late because Android delays
  background alarms to save battery.
- **Weather "windy"** has no icon of its own.
- **Always-on display** shows only the time (see *Colors that follow the sun*). It is not
  tested on the watch yet.
- The release APKs are **signed with the author's key**.

## Credits and licenses

- Code, watch face and images: **MIT License** – see [LICENSE](LICENSE). © Ilias Bennani.
- Roboto font: **SIL Open Font License 1.1** – see [licenses/ROBOTO-OFL.txt](licenses/ROBOTO-OFL.txt).
- Built with [wear-os-watch-builder](https://github.com/ibennani/wear-os-watch-builder)
  and [Claude](https://claude.ai).
- Watch Face Format: Google, <https://developer.android.com/training/wearables/wff>.
