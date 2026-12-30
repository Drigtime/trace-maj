#!/bin/bash
# Ubuntu : apt install aapt apksigner zipalign dalvik-exchange libandroid-23-java, plus un JDK
set -e; cd "$(dirname "$0")"; W=${1:-../www}; J=/usr/lib/android-sdk/platforms/android-23/android.jar
rm -rf assets obj; mkdir -p assets obj; cp -r $W/. assets/; rm -f assets/sw.js assets/manifest.webmanifest; cp $W/icon-512.png res/mipmap-xxxhdpi/icon.png
javac --release 8 -nowarn -cp $J -d obj src/fr/trace/patinage/Main.java 2>&1 | grep -v -i -E 'warning|JAVA_TOOL' || true
(cd obj && dalvik-exchange --dex --min-sdk-version=23 --output=classes.dex .)
aapt package -f -M AndroidManifest.xml -S res -A assets -I $J -F obj/a.apk
(cd obj && aapt add a.apk classes.dex >/dev/null)
zipalign -f -p 4 obj/a.apk obj/b.apk
# cle.jks et cle.mdp (son mot de passe) se gardent à part, jamais dans un dépôt
M=$(cat cle.mdp)
[ -f cle.jks ] || keytool -genkeypair -keystore cle.jks -storepass "$M" -keypass "$M" -alias trace -keyalg RSA -keysize 2048 -validity 10000 -dname "CN=Trace" 2>/dev/null
apksigner sign --ks cle.jks --ks-pass file:cle.mdp --out ../trace-0.36.apk obj/b.apk
apksigner verify --verbose --min-sdk-version 23 ../trace-0.36.apk | head -5; aapt dump badging ../trace-0.36.apk | head -5
