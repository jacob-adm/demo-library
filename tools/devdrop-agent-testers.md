# devdrop-agent-testers

devdrop and mobile-agent-testers run on the same Android apps, each alone and then together, with every run published

Install and full documentation: https://github.com/jacob-adm/devdrop-agent-testers

## Demos

devdrop finds crashes and an AI tester explains them. Here devdrop catches an app that crashes after an update and a short script turns that into a bug report. The AI tester reproduced it in our published study.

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

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5fcwpjibd2u), 2026-12-24
