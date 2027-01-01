# devdrop

Installs one Android or iOS build on every attached phone, tablet, emulator and simulator.

Install and full documentation: https://github.com/jacob-adm/devdrop

## Demos

Your adb and xcrun tools do the installing; devdrop drives them to put one Android or iOS build on all ready devices at once. It is not yet tested on physical Android phones, tablets or iPads.

**What it shows:** Terminal recording of devdrop. One command installs and opens a demo app on three Android emulators, an iPhone simulator and an iPad simulator, and all five succeed. It ends with a screenshot of the app from each device.

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n62yyctu52pc), 2027-01-01

---

devdrop can test the bundle you would send to Google Play. It starts the emulator, builds and signs the APK for that phone, opens the app and keeps its log and a picture. Then it switches the phone off. The app is made up.

**What it shows:** Terminal recording, the waits are sped up. The Notes app is made up. devdrop devices --all --to android shows the emulator pixel_test, shutdown. devdrop boot --to pixel_test starts it. devdrop inspect notes.aab shows com.example.notes, version 2.0, target SDK 34, signing at install with bundletool. devdrop install notes.aab --to pixel_test --launch --logs logs --screenshot shots --ks upload.jks --ks-alias demo prints 1 ok and the paths of the log and the screenshot, which shows Notes 2.0. The log says opened, 0 notes on this phone. devdrop shutdown --to pixel_test switches it off. The keystore password was set beforehand. Needs the Android SDK and bundletool. Install from a clone of https://github.com/jacob-adm/devdrop with python3 -m pip install .

**The terminal session in the clip:**

```console
notes $ devdrop devices --all --to android
ID          NAME        PLATFORM  KIND      MAKER  MODEL  OS        STATE
pixel_test  pixel_test  android   emulator                (API 35)  shutdown
notes $ devdrop boot --to pixel_test
ok       pixel_test pixel_test  boot: running as emulator-5554  (4.1s)
1 ok, 0 skipped, 0 failed
notes $ devdrop inspect notes.aab | grep -E "^(type|id|version|target|signing)"
type:        aab
id:          com.example.notes
version:     2.0
target_sdk:  34
signing:     at install (bundletool)
notes $ devdrop install notes.aab --to pixel_test --launch --logs logs --screenshot shots --ks upload.jks --ks-alias demo
ok       emulator-5554 pixel_test  launch  (7.9s)
         log: logs/emulator-5554.log
         screenshot: shots/emulator-5554.png
1 ok, 0 skipped, 0 failed
notes $ grep -h ' I Notes ' logs/*.log | cut -c7-15,33-
19:31:32. Notes   : opened, 0 notes on this phone
notes $ devdrop shutdown --to pixel_test
ok       emulator-5554 pixel_test  shutdown  (4.1s)
1 ok, 0 skipped, 0 failed
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5iq4szjfdsw), 2026-12-25

---

devdrop can turn your test phones into a build step. It opens the app on each phone and writes a JUnit report that build servers can read. This made-up app crashes on Android 15 and 17, so the step fails. The fix passes.

**What it shows:** Terminal recording with a made-up app on three emulators. A short script runs devdrop. The app starts on Android 6 and crashes on 15 and 17, and the exit code is 1. The JUnit file lists one test per phone with two failures. A fixed version passes on all three.

**The terminal session in the clip:**

```console
demo $ cat ci.sh
#!/bin/sh
devdrop install "$1" --to emulator --launch --logs logs --junit report.xml

demo $ ./ci.sh orders-1.apk; echo "exit code $?"
failed   emulator-5584 android-17  running: app exited within 5s: android.os.RemoteException: Remote stack trace:  (5.4s)
         log: logs/emulator-5584.log
failed   emulator-5582 android-15  running: app exited within 5s: android.os.RemoteException: Remote stack trace:  (5.4s)
         log: logs/emulator-5582.log
ok       emulator-5580 android-6  launch  (5.5s)
         log: logs/emulator-5580.log
1 ok, 0 skipped, 2 failed
exit code 1

demo $ grep -E "<testsuite |<testcase|<failure" report.xml | cut -c1-98
  <testsuite name="devdrop install" tests="3" failures="2" errors="0" skipped="0" time="16.3">
    <testcase name="android-6" classname="android.emulator" time="5.5">
    <testcase name="android-15" classname="android.emulator" time="5.4">
      <failure message="running: app exited within 5s: android.os.RemoteException: Remote stack tr
    <testcase name="android-17" classname="android.emulator" time="5.4">
      <failure message="running: app exited within 5s: android.os.RemoteException: Remote stack tr

demo $ ./ci.sh orders-2.apk; echo "exit code $?"
ok       emulator-5582 android-15  launch  (5.7s)
         log: logs/emulator-5582.log
ok       emulator-5580 android-6  launch  (5.8s)
         log: logs/emulator-5580.log
ok       emulator-5584 android-17  launch  (5.8s)
         log: logs/emulator-5584.log
3 ok, 0 skipped, 0 failed
exit code 0
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5gl64geuyw4), 2026-12-24

---

devdrop can open the same link on every test phone and take a picture of each. In this made-up shop the offer opens on all three emulators, but on Android 15 and 17 the navigation buttons cover the button you need.

**What it shows:** Terminal recording with a made-up shop app, then three phone screens. devdrop opens an offer link on Android 6, 15 and 17. On Android 6 the button Use my code is clear. On 15 and 17 the system navigation buttons lie on top of it.

**The terminal session in the clip:**

```console
demo $ devdrop devices --to emulator | cut -c1-96
ID             NAME        PLATFORM  KIND      MAKER    MODEL                        OS
emulator-5580  android-6   android   emulator  unknown  Android SDK built for arm64  6.0 (API 23
emulator-5582  android-15  android   emulator  Google   sdk_gphone64_arm64           15 (API 35)
emulator-5584  android-17  android   emulator  Google   sdk_gphone64_arm64           17 (API 37)

demo $ devdrop install shop.apk --to emulator --launch --url shop://offer/BOOTS20 --screenshot shots
ok       emulator-5582 android-15  launch  (3.6s)
         screenshot: shots/emulator-5582.png
ok       emulator-5584 android-17  launch  (3.9s)
         screenshot: shots/emulator-5584.png
ok       emulator-5580 android-6  launch  (3.9s)
         screenshot: shots/emulator-5580.png
3 ok, 0 skipped, 0 failed
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5gl64fzngef), 2026-12-24

---

devdrop can find the right build in a messy folder. Four files, and the client wants the 2.4.0 release. A short script prints the version, the build type and the signing key of each. The one called send-this is wrong.

**What it shows:** Terminal recording with made-up builds. A short script around devdrop inspect prints a line for each of four APK files. One is a debug build, one is version 2.3.1 and one is signed with another key.

**The terminal session in the clip:**

```console
demo $ ls *.apk
orders-final.apk	orders-final2.apk	orders-new.apk		orders-send-this.apk

demo $ tail -6 ../which.sh; sh ../which.sh *.apk
#!/bin/sh
# One line per build: version, debug or not, who signed it.
for f in "$@"; do
  devdrop inspect --json "$f" |
  jq -r --arg f "$f" '[$f, .version, (if .debuggable then "DEBUG" else "release" end), .cert_ids[0]] | @tsv'
done | column -t
orders-final.apk      2.4.0  DEBUG    83c6957f
orders-final2.apk     2.3.1  release  83c6957f
orders-new.apk        2.4.0  release  83c6957f
orders-send-this.apk  2.4.0  release  25ab8ffe
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5foflurofzb), 2026-12-24

---

devdrop can tell you if your app is ready for the 16 KB memory pages of newer Android phones. It names each library that is not. One line in a release script then stops the build. This made-up app fails and then passes.

**What it shows:** Terminal recording with a made-up app. devdrop inspect says the app is not ready for 16 KB pages and names two libraries aligned to 4 KB. A second build with both libraries rebuilt is reported as ready.

**The terminal session in the clip:**

```console
demo $ devdrop inspect orders.apk | tail -4
page_size_compat: -
16k_pages:   NOT ready
             lib/arm64-v8a/libmaps.so: ELF aligned to 4 KB
             lib/arm64-v8a/libvideo.so: ELF aligned to 4 KB

demo $ devdrop inspect --json orders.apk | jq -e .page_16k.ready || echo "do not ship"
false
do not ship

demo $ devdrop inspect orders-fixed.apk | tail -1; devdrop inspect --json orders-fixed.apk | jq -e .page_16k.ready && echo "ship it"
16k_pages:   ready
true
ship it
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5fofluhaiij), 2026-12-24

---

devdrop can give every pull request its own phone. pr-merge-audit merges all three, the tests pass and git sees no conflict. On the fourth phone the total is gone. It is white text on a page that turned white.

**What it shows:** Terminal recording, then four Android emulator screens of a made-up till app. Three pull requests each look fine and show Total 9.60. The app with all three merged has a white page and the total cannot be seen.

**The terminal session in the clip:**

```console
demo $ cat merge.sh; sh merge.sh
pr-merge-audit --config config.json build --snapshot snapshots/2026-12-24.json \
  --emit-branch refs/heads/all --emit-repo app 2>&1 | grep merged
3 merged, 0 held; running follow-ups

demo $ cat wall.sh; sh wall.sh
one() {
  git -C app worktree add -q ../build-$1 $1 && build-$1/build.sh $PWD/$1.apk
  devdrop install $1.apk --to $2 --clean --launch --screenshot shots | grep phone
}
one pr-1 phone-1 & one pr-2 phone-2 & one pr-3 phone-3 & one all phone-4 & wait
ok       emulator-5582 phone-1  launch  (6.4s)
ok       emulator-5588 phone-4  launch  (6.6s)
ok       emulator-5584 phone-2  launch  (6.9s)
ok       emulator-5586 phone-3  launch  (8.2s)
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5fdkyvoy7xe), 2026-12-24

---

devdrop can wait at your test bench. Start it once with a new build, and every phone that connects gets the app and opens it. Here three Android emulators start one after another and nobody types a second command.

**What it shows:** Terminal recording. devdrop runs with the watch option and no phones attached. Android 15, Android 6 and Android 17 emulators connect in turn, and each one gets the app and opens it.

**The terminal session in the clip:**

```console
demo $ devdrop install hello.apk --to emulator --watch --launch --watch-timeout 50
watching for devices (Ctrl-C to stop)
ok       emulator-5582 android-15  launch  (2.9s)
ok       emulator-5580 android-6  launch  (1.2s)
ok       emulator-5584 android-17  launch  (3.4s)
3 ok, 0 skipped, 0 failed
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5fcwpj3zg4r), 2026-12-24

---

devdrop asks every test phone if it will take your build before it sends anything. Here three of four would refuse it. One is too old, one already has a newer version, and one has a copy signed with another key.

**What it shows:** Terminal recording. Four Android emulators are listed. A devdrop dry run skips three of them with a reason each, API level too low, newer version installed and different signing key, and says the fourth would install.

**The terminal session in the clip:**

```console
demo $ devdrop devices --to emulator
ID             NAME              PLATFORM  KIND      MAKER    MODEL                        OS            STATE
emulator-5580  android-6         android   emulator  unknown  Android SDK built for arm64  6.0 (API 23)  ready
emulator-5582  android-15        android   emulator  Google   sdk_gphone64_arm64           15 (API 35)   ready
emulator-5584  android-17        android   emulator  Google   sdk_gphone64_arm64           17 (API 37)   ready
emulator-5586  android-15-spare  android   emulator  Google   sdk_gphone64_arm64           15 (API 35)   ready

demo $ devdrop install orders.apk --dry-run
skipped  emulator-5580 android-6  preflight: API 23 < minSdk 29  (0.0s)
skipped  emulator-5584 android-17  preflight: installed app is signed with a different key; use --clean  (0.1s)
skipped  emulator-5582 android-15  preflight: installed app has a newer versionCode (40 > 31); use --clean  (0.1s)
ok       emulator-5586 android-15-spare  preflight: would install; nothing was sent (dry run)  (0.0s)
1 ok, 3 skipped, 0 failed
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5fcwpiprdmm), 2026-12-24

---

devdrop can find the commit that crashes your app on an old phone. Git picks a commit and devdrop opens it on every phone attached. This made-up shop app fails on Android 6 only. Four builds find the bad commit among 16.

**What it shows:** Terminal recording. git bisect runs devdrop on four Android emulators. Android 6 crashes with a NoClassDefFoundError while the others pass. Git names the first bad commit, which uses LocaleList, a class Android 6 does not have.

**The terminal session in the clip:**

```console
demo $ cat check.sh
#!/bin/sh
./build.sh || exit 125
devdrop install app.apk --clean --launch --logs logs --log-seconds 2

demo $ git bisect start HEAD v1.0; git bisect run ./check.sh
Already on 'main'
Bisecting: 7 revisions left to test after this (roughly 3 steps)
[b8381be14e10dcaf738559d4b1aaed028dbe687d] Show the delivery time
running './check.sh'
ok       emulator-5580 android-6  launch  (3.5s)
         log: logs/emulator-5580.log
ok       emulator-5586 android-15-spare  launch  (3.5s)
         log: logs/emulator-5586.log
ok       emulator-5582 android-15  launch  (3.7s)
         log: logs/emulator-5582.log
ok       emulator-5584 android-17  launch  (4.2s)
         log: logs/emulator-5584.log
4 ok, 0 skipped, 0 failed
Bisecting: 3 revisions left to test after this (roughly 2 steps)
[1df22825f734d62a364a4887c0e202d26d0c8e56] Show the loyalty points
running './check.sh'
failed   emulator-5580 android-6  running: app exited within 2s: java.lang.NoClassDefFoundError: Class not found using the boot class loader; no stack trace available  (3.3s)
         log: logs/emulator-5580.log
ok       emulator-5582 android-15  launch  (3.6s)
         log: logs/emulator-5582.log
ok       emulator-5584 android-17  launch  (4.0s)
         log: logs/emulator-5584.log
ok       emulator-5586 android-15-spare  launch  (4.6s)
         log: logs/emulator-5586.log
3 ok, 0 skipped, 1 failed
Bisecting: 1 revision left to test after this (roughly 1 step)
[b9eabc934397daa8e2c4ef7c3c3c36b8d511338c] Add a voucher line
running './check.sh'
failed   emulator-5580 android-6  running: app exited within 2s: java.lang.NoClassDefFoundError: Class not found using the boot class loader; no stack trace available  (3.0s)
         log: logs/emulator-5580.log
ok       emulator-5582 android-15  launch  (3.4s)
         log: logs/emulator-5582.log
ok       emulator-5586 android-15-spare  launch  (3.5s)
         log: logs/emulator-5586.log
ok       emulator-5584 android-17  launch  (3.8s)
         log: logs/emulator-5584.log
3 ok, 0 skipped, 1 failed
Bisecting: 0 revisions left to test after this (roughly 0 steps)
[46f6f5ab41f5dc149208cada307019b90843d23c] Show prices in the language of the phone
running './check.sh'
failed   emulator-5580 android-6  running: app exited within 2s: java.lang.NoClassDefFoundError: Class not found using the boot class loader; no stack trace available  (3.3s)
         log: logs/emulator-5580.log
ok       emulator-5582 android-15  launch  (3.6s)
         log: logs/emulator-5582.log
ok       emulator-5586 android-15-spare  launch  (3.7s)
         log: logs/emulator-5586.log
ok       emulator-5584 android-17  launch  (3.9s)
         log: logs/emulator-5584.log
3 ok, 0 skipped, 1 failed
46f6f5ab41f5dc149208cada307019b90843d23c is the first bad commit
commit 46f6f5ab41f5dc149208cada307019b90843d23c
Author: Demo <demo@example.com>
Date:   Wed Dec 23 23:58:52 2026 -0500

    Show prices in the language of the phone

 src/Main.java | 1 +
 1 file changed, 1 insertion(+)
bisect found first bad commit

demo $ git show -s --format="%h  %s" refs/bisect/bad; git show --format= -U0 refs/bisect/bad | tail -1
46f6f5a  Show prices in the language of the phone
+    l.addView(t("Language  "+android.os.LocaleList.getDefault().get(0).getDisplayLanguage(),18));
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5fcwpidjm6y), 2026-12-24

---

devdrop finds updates that crash for people who already have your app. Install the old version, then the new one over it. Here the new one is fine on a clean phone and crashes as an update. devdrop names the cause.

**What it shows:** A terminal recording beside an Android emulator's screen. Version 2.0 of a demo app installs and opens on a clean phone. Then 1.0 is installed and 2.0 goes over it. devdrop reports that the app exited with a ClassCastException and the phone is back on its home screen.

**The terminal session in the clip:**

```console
demo $ devdrop install notes-2.0.apk --clean --launch --logs logs/clean
ok       emulator-5580 demo_phone  launch  (5.6s)
         log: logs/clean/emulator-5580.log
1 ok, 0 skipped, 0 failed

demo $ devdrop install notes-1.0.apk --clean --launch --logs logs/old
ok       emulator-5580 demo_phone  launch  (5.9s)
         log: logs/old/emulator-5580.log
1 ok, 0 skipped, 0 failed

demo $ devdrop install notes-2.0.apk --launch --logs logs/new
failed   emulator-5580 demo_phone  running: app exited within 5s: java.lang.ClassCastException: java.lang.String cannot be cast to java.lang.Integer  (5.7s)
         log: logs/new/emulator-5580.log
0 ok, 0 skipped, 1 failed
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5ey7usetlym), 2026-12-24

---

devdrop installs your app on every phone, tablet, emulator and simulator you have attached, all at once. Here one command installs and opens a demo app on five virtual devices, Android and iOS together.

**What it shows:** Terminal recording of devdrop. One command installs and opens a demo app on three Android emulators, an iPhone simulator and an iPad simulator, and all five succeed. It ends with a screenshot of the app from each device.

**The terminal session in the clip:**

```console
demo $ ls -d demo.*
demo.apk	demo.app

demo $ devdrop install demo.apk demo.app --to emulator,simulator --launch --screenshot shots
ok       emulator-5582 android-15  [demo.apk]  launch  (4.8s)
         screenshot: shots/emulator-5582.png
ok       emulator-5580 android-6  [demo.apk]  launch  (5.0s)
         screenshot: shots/emulator-5580.png
ok       emulator-5584 android-17  [demo.apk]  launch  (5.2s)
         screenshot: shots/emulator-5584.png
ok       102C3B5A-36FD-4FFC-BB19-9486F740CABE ipad  [demo.app]  launch  (6.1s)
         screenshot: shots/102C3B5A-36FD-4FFC-BB19-9486F740CABE.png
ok       E1D28DF6-1379-4C13-9209-826EC058FB4B iphone  [demo.app]  launch  (6.1s)
         screenshot: shots/E1D28DF6-1379-4C13-9209-826EC058FB4B.png
5 ok, 0 skipped, 0 failed
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5eoqqsypfqz), 2026-12-23

## Releases

- 2026-12-24: [v0.6.0](https://github.com/jacob-adm/devdrop/releases/tag/v0.6.0), [post](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5gpttrnyu2o)
