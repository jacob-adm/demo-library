# devdrop-agent-testers

devdrop and mobile-agent-testers run on the same Android apps, each alone and then together, with every run published

Install and full documentation: https://github.com/jacob-adm/devdrop-agent-testers

## Demos

devdrop finds crashes and an AI tester explains them. Here devdrop catches an app that crashes after an update and a short script turns that into a bug report. The AI tester reproduced it in my published study.

**What it shows:** Terminal recording. devdrop installs an old app version, then the update, which crashes. A script writes a bug report from the result. The last screen shows the saved report of an AI tester from 14 December, which starts with Reproduced yes.

**The terminal session in the clip:**

```console
demo $ devdrop install apks/update-old.apk --to android-15 --clean --launch --logs old --log-seconds 3
ok       emulator-5582 android-15  launch  (4.2s)
         log: old/emulator-5582.log
1 ok, 0 skipped, 0 failed

demo $ devdrop install apks/update-new.apk --to android-15 --launch --logs new --json > devdrop.json; grep reason devdrop.json
      "reason": "app exited within 5s: java.lang.NumberFormatException: For input string: \"hourly\"",

demo $ python3 -I feed.py devdrop.json bug_report.md && head -9 bug_report.md
bug_report.md written from devdrop's record for emulator-5582
# App closes at launch after updating to versionCode 2

Found by devdrop on Google sdk_gphone64_arm64, Android 15 (API 35).
Build: apks/update-new.apk, installed over the previous version (versionCode 1) that had been opened once.

## Steps
1. The new build is already installed over the previous version.
2. Open the app from the launcher.

demo $ head -7 agent-run/report.md | cut -c1-190
Reproduced: yes

## Summary
- Device: Pixel 8 profile emulator (sdk_gphone64_arm64), Android 15 (API 35), 1080x2400, font x1.0, dark, tr-TR.
- App: dev.devdrop.proof.update, versionCode 2 (2.0). Install and update times differ (13:46:46 and 13:47:06), so it was installed over an earlier install.
- Opening it from the launcher crashed it with `NumberFormatException: For input string: "hourly"`, as reported.
- It crashed again on a second launch, and Android showed "update-new sürekli olarak duruyor" (keeps stopping).
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5iw5p4r2npe), 2026-12-25

---

devdrop-agent-testers is my study of two ways to test a phone app. devdrop saw that this app runs and said ok. An AI tester used it and found that its only text cannot be seen. I built the app for the study.

**What it shows:** Terminal recording of published results, not a live run. jq '.results[] `|` {os_version, running, result}' devdrop.json shows Android 15, running true, result ok. devdrop checks that an app runs, not what it shows, and it saved a screenshot of the blank screen. The report of the AI tester, from mobile-agent-testers, lists as finding 1 that the only content, update 2.0, cannot be seen. Its saved screen file does contain the text update 2.0. In the same study devdrop caught a crash after an update that the tester did not see, because its emulator starts empty. The files are in study/together/D-hidden-text and study/testers/update-new in the repository. The study is independent and not affiliated with mobile-agent-testers.

**The terminal session in the clip:**

```console
study $ jq '.results[] | {os_version, running, result}' devdrop.json
{
  "os_version": "15",
  "running": true,
  "result": "ok"
}
study $ grep -A 4 '^### 1' report.md | cut -c1-170 | fold -sw 44
### 1. The screen's only content, "update
2.0", cannot be seen (blocker)
- **Screenshots:** 03, 04, 05, 06, 09
- **Steps:** Open "update-new" from the
home screen and wait for it to load.
- **Actual:** The body below the title bar
is completely blank. Tapping it (05),
swiping down (06) and reopening the app
(09) change nothing.
- **Expected:** "update 2.0" is readable
below the title bar.
study $ grep -o 'text="update 2[^"]*"' 03.xml
text="update 2.0"
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5irmustjmoc), 2026-12-25
