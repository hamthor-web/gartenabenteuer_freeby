#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
SDK=${ANDROID_HOME:-${ANDROID_SDK_ROOT:-}}
BT=${BUILD_TOOLS:-"$SDK/build-tools/36.0.0"}
JAR=${ANDROID_JAR:-"$SDK/platforms/android-36/android.jar"}
JKS=${GARDEN_TEST_KEY:-"$HOME/.android/garten-test.jks"}
python3 build.py "$@"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
mkdir -p "$work/classes" "$work/dex"
"$BT/aapt2" compile --dir android/res -o "$work/res.zip"
"$BT/aapt2" link -I "$JAR" -A out/assets --manifest android/AndroidManifest.xml -o "$work/base.apk" "$work/res.zip"
java -m jdk.compiler/com.sun.tools.javac.Main -source 8 -target 8 -classpath "$JAR" -d "$work/classes" android/GardenActivity.java
"$BT/d8" --min-api 26 --lib "$JAR" --output "$work/dex" "$work"/classes/de/heikeamthor/gartenabenteuer/testblick/*.class
(cd "$work/dex"; zip -q -0 ../base.apk classes.dex)
"$BT/zipalign" -f -P 16 4 "$work/base.apk" "$work/aligned.apk"
if [[ ! -f "$JKS" ]]; then
 mkdir -p "$(dirname "$JKS")"
 (umask 077; keytool -genkeypair -keystore "$JKS" -storepass android -keypass android -alias debug -keyalg RSA -keysize 2048 -validity 3650 -dname 'CN=Garten Test')
fi
"$BT/apksigner" sign --ks "$JKS" --ks-pass pass:android --out out/Gartenabenteuer-Test.apk "$work/aligned.apk"
"$BT/apksigner" verify --verbose out/Gartenabenteuer-Test.apk
