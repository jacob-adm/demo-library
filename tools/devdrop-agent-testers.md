# devdrop-agent-testers

devdrop and mobile-agent-testers run on the same Android apps, each alone and then together, with every run published

Install and full documentation: https://github.com/jacob-adm/devdrop-agent-testers

## Demos

devdrop finds crashes and an AI tester explains them. Here devdrop catches an app that crashes after an update and a short script turns that into a bug report. The AI tester reproduced it in my published study.

**What it shows:** Terminal recording. devdrop installs an old app version, then the update, which crashes. A script writes a bug report from the result. The last screen shows the saved report of an AI tester from 14 December, which starts with Reproduced yes.

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5iw5p4r2npe), 2026-12-25

---

devdrop-agent-testers is my study of two ways to test a phone app. devdrop saw that this app runs and said ok. An AI tester used it and found that its only text cannot be seen. I built the app for the study.

**What it shows:** Terminal recording of published results, not a live run. jq '.results[] `|` {os_version, running, result}' devdrop.json shows Android 15, running true, result ok. devdrop checks that an app runs, not what it shows, and it saved a screenshot of the blank screen. The report of the AI tester, from mobile-agent-testers, lists as finding 1 that the only content, update 2.0, cannot be seen. Its saved screen file does contain the text update 2.0. In the same study devdrop caught a crash after an update that the tester did not see, because its emulator starts empty. The files are in study/together/D-hidden-text and study/testers/update-new in the repository. The study is independent and not affiliated with mobile-agent-testers.

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5irmustjmoc), 2026-12-25
