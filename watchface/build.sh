#!/bin/sh
# Builds and signs the Tydlig watch face (WFF v4, resources only).
#
# Required environment variables:
#   TYDLIG_KEYSTORE           path to the signing keystore (.jks)
#   TYDLIG_KEYSTORE_PASSWORD  keystore and key password
#   TYDLIG_KEY_ALIAS          alias of the signing key
# Optional:
#   ANDROID_SDK_ROOT          Android SDK location (default: $HOME/Android/Sdk)
#   BUILD_TOOLS_VERSION       default 36.0.0
#   JAVA_HOME                 JDK 17 (optional, used if set)
set -eu

fail() { echo "error: $1" >&2; exit 1; }

[ -n "${TYDLIG_KEYSTORE:-}" ] || fail "TYDLIG_KEYSTORE is not set (path to your .jks keystore)"
[ -f "$TYDLIG_KEYSTORE" ] || fail "keystore not found: $TYDLIG_KEYSTORE"
[ -n "${TYDLIG_KEYSTORE_PASSWORD:-}" ] || fail "TYDLIG_KEYSTORE_PASSWORD is not set"
[ -n "${TYDLIG_KEY_ALIAS:-}" ] || fail "TYDLIG_KEY_ALIAS is not set"

HERE=$(cd "$(dirname "$0")" && pwd)
SDK=${ANDROID_SDK_ROOT:-$HOME/Android/Sdk}
BT_VERSION=${BUILD_TOOLS_VERSION:-36.0.0}
BT="$SDK/build-tools/$BT_VERSION"
JAR="$SDK/platforms/android-36/android.jar"
[ -d "$BT" ] || fail "build-tools $BT_VERSION not found in $SDK (set ANDROID_SDK_ROOT or BUILD_TOOLS_VERSION)"
[ -f "$JAR" ] || fail "android-36 platform not found: $JAR"
if [ -n "${JAVA_HOME:-}" ]; then PATH="$JAVA_HOME/bin:$PATH"; export PATH; fi

OUT="$HERE/build"
rm -rf "$OUT" && mkdir -p "$OUT"

"$BT/aapt2" compile --dir "$HERE/res" -o "$OUT/res.zip"
"$BT/aapt2" link -I "$JAR" --manifest "$HERE/AndroidManifest.xml" -o "$OUT/unsigned.apk" "$OUT/res.zip"
"$BT/zipalign" -p -f 4 "$OUT/unsigned.apk" "$OUT/aligned.apk"
"$BT/apksigner" sign --ks "$TYDLIG_KEYSTORE" --ks-key-alias "$TYDLIG_KEY_ALIAS" \
    --ks-pass "pass:$TYDLIG_KEYSTORE_PASSWORD" --key-pass "pass:$TYDLIG_KEYSTORE_PASSWORD" \
    --out "$OUT/tydlig-watchface.apk" "$OUT/aligned.apk"
"$BT/apksigner" verify --min-sdk-version 36 "$OUT/tydlig-watchface.apk"
echo "OK: $OUT/tydlig-watchface.apk"
