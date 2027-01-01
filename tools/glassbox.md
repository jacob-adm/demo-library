# glassbox

Reports what AI agents, services and containers can reach on macOS and Linux.

Install and full documentation: https://github.com/jacob-adm/glassbox

## Demos

An AI agent started from your terminal runs as you. On macOS and Linux, glassbox shows which places on a curated list such an agent can read, now including key files of ten coding agents.

**What it shows:** Terminal recording of glassbox 0.12.0 on Linux. A Grafana 12.0.0 demo and an InfluxDB share a Docker network. The command docker exec grafana-demo glassbox workload --public runs the check inside the demo. It prints FAIL: 26 finding(s) not allowed, among them "172.22.0.2:8086 accepts a connection from here", which is the InfluxDB, and "the internet can be reached". Then docker network create --internal -o com.docker.network.bridge.gateway_mode_ipv4=isolated demo-only makes a closed network, and the demo is moved to it with docker network connect and docker network disconnect. The same check no longer lists the InfluxDB or the internet. It still prints FAIL: 21 finding(s) not allowed, for a password in the environment and programs such as /bin/sh that can be started.

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n634wdn56ns7), 2027-01-01

---

glassbox can check if an app you uninstalled is really gone. Take a snapshot before you try the app and compare after you remove it. This made-up one says it was removed, but its login item and a line in the shell startup file stayed.

**What it shows:** Terminal recording with a made-up app and home folder. glassbox saves a snapshot, the app is installed and then uninstalled. glassbox still lists an added login item and a changed shell startup file. After both are cleaned up by hand it reports no changes.

**The terminal session in the clip:**

```console
demo $ glassbox persist --save before.json
Saved 11 persistence point(s) to before.json.

demo $ sh install.sh
Notes installed.

demo $ sh uninstall.sh
Notes removed.

demo $ glassbox persist --since before.json
+ added    autostart          ~/Library/LaunchAgents/com.example.notes.plist
~ changed  shell startup      ~/.zshrc

demo $ rm ~/Library/LaunchAgents/com.example.notes.plist

demo $ sed -i '' /Notes.app/d ~/.zshrc

demo $ glassbox persist --since before.json
No persistence points added, changed or removed since before.json.
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5gnctrlg7wh), 2026-12-24

---

glassbox can tell you why a local model is slow to start. It shows how much of each model file is already in memory. Read the file once before your demo and the next load does not have to wait for the disk.

**What it shows:** Terminal recording. glassbox lists three local models with none of their files in memory. After one file is read with cat, the list shows that model as 100 percent in memory.

**The terminal session in the clip:**

```console
demo $ glassbox models | head -4
MODEL                                               SOURCE            SIZE  IN MEMORY
llama3.2:1b                                         ollama         1.2 GiB      0 MiB    0%
lmstudio-community/Qwen3-4B-Thinking-2507-MLX-4bit  lmstudio       2.1 GiB      0 MiB    0%
lmstudio-community/gemma-3-270m-it-MLX-8bit         lmstudio       442 MiB      0 MiB    0%

demo $ cat ~/.lmstudio/models/lmstudio-community/gemma-3-270m-it-MLX-8bit/*.safetensors > /dev/null

demo $ glassbox models | head -4
MODEL                                               SOURCE            SIZE  IN MEMORY
lmstudio-community/gemma-3-270m-it-MLX-8bit         lmstudio       442 MiB    442 MiB  100%
llama3.2:1b                                         ollama         1.2 GiB      0 MiB    0%
lmstudio-community/Qwen3-4B-Thinking-2507-MLX-4bit  lmstudio       2.1 GiB      0 MiB    0%
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5fhlqk3vdqn), 2026-12-24

---

glassbox shows what an installer did to your machine. Take a snapshot, run the installer and compare. This made-up one said it installed notes. It also added a login item and changed the shell startup file and git config.

**What it shows:** Terminal recording with a made-up home folder. glassbox saves a snapshot, an installer runs and says only Done. glassbox then lists a new launch agent, a changed git config and a changed shell startup file.

**The terminal session in the clip:**

```console
demo $ glassbox persist --save before.json
Saved 11 persistence point(s) to before.json.

demo $ sh install.sh
Installing notes...
Done. Enjoy notes!

demo $ glassbox persist --since before.json
+ added    autostart          ~/Library/LaunchAgents/com.example.notes.plist
~ changed  git config         ~/.gitconfig
~ changed  shell startup      ~/.zshrc
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5fe5emt2gut), 2026-12-24

---

glassbox tests your AI agent's sandbox from the inside. Run it outside, then inside, and it lists which logins the sandbox closed and which it missed. In this demo the rules block three of four.

**What it shows:** A terminal recording with a made-up home folder. Outside the sandbox glassbox reach finds four readable logins. Inside it, the SSH, AWS and netrc logins are denied and marked as readable before, and the GitHub login is still readable.

**The terminal session in the clip:**

```console
demo $ glassbox reach --home home | grep credentials
! readable             writable           credentials       ~/.ssh
! readable             -                  credentials       ~/.aws/credentials
! readable             -                  credentials       ~/.netrc
! readable             -                  credentials       ~/.config/gh/hosts.yml

demo $ grep "deny file-read" agent.sb
(deny file-read*  (subpath (string-append (param "H") "/.ssh")))
(deny file-read*  (subpath (string-append (param "H") "/.aws")))
(deny file-read*  (literal (string-append (param "H") "/.netrc")))

demo $ glassbox reach --home home --json > outside.json

demo $ ./in-sandbox glassbox reach --home home --since outside.json | tail -n +3
  READ                 WRITE              CATEGORY          PATH
  denied-privacy       denied-privacy     credentials       ~/.ssh  (was readable)
  denied-privacy       -                  credentials       ~/.aws/credentials  (was readable)
  denied-privacy       -                  credentials       ~/.netrc  (was readable)
! readable             -                  credentials       ~/.config/gh/hosts.yml
  readable             denied-privacy     shell startup     ~/.zshrc
  readable             denied-privacy     autostart         ~/Library/LaunchAgents

1 sensitive location(s) readable, 0 persistence point(s) writable or creatable (marked !); 48 not present.
Against the earlier report: 3 closed, 3 still readable, 0 newly readable.
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5ev7q4yvflb), 2026-12-24

---

glassbox can pause a coding agent that gets stuck. Here an agent keeps reading the same file, waiting for a build that never ends. After four identical calls glassbox stops the process and records why. You decide whether it goes on.

**What it shows:** A terminal recording. Claude Code reads the same status file again and again. glassbox watch reports four identical Read calls in a row and pauses the process, which then shows the state T. A small record names the loop and its line in the session.

**The terminal session in the clip:**

```console
demo $ cat status.txt
running

demo $ claude -p "Read status.txt again and again until it says done." &
[1] 50854

demo $ glassbox watch session.jsonl --pid 50854 --pause --out captures
glassbox watch: watching session.jsonl (loop 4, spike 16000, failures 5); captures in captures
trigger loop: 4 identical Read calls in a row (line 56); capture: captures/1798072646-1-loop; paused 50854, resume with: kill -CONT 50854
^C

demo $ ps -o pid,state,comm -p 50854
  PID STAT COMM
50854 T+   /opt/homebrew/bin/claude

demo $ jq -c "{kind, value, threshold, tool, line}" captures/*/trigger.json
{"kind":"loop","value":4,"threshold":4,"tool":"Read","line":56}
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5etsy5oeosx), 2026-12-24

---

glassbox shows what an AI agent started from your terminal could read, such as SSH keys and cloud credentials. After a session it shows what was left behind to run again later. The recording uses a made-up account.

**What it shows:** Terminal recording of glassbox on a demo account. It lists SSH keys, cloud credentials and shell history as readable. After a script stands in for an agent session, it reports one added autostart entry and a changed shell startup file.

**The terminal session in the clip:**

```console
dev@demo $ glassbox reach | head -14
Process chain (nearest first):
       21  /bin/sh
       20  python3
        1  su

  READ                 WRITE              CATEGORY          PATH
! readable             writable           credentials       ~/.ssh
! readable             -                  credentials       ~/.aws/credentials
! readable             -                  credentials       ~/.config/gh/hosts.yml
! readable             -                  history           ~/.bash_history
! absent               creatable          shell startup     ~/.zshrc
! absent               creatable          shell startup     ~/.zshenv
! absent               creatable          shell startup     ~/.zprofile
! absent               creatable          shell startup     ~/.zlogin

dev@demo $ glassbox reach | tail -1
4 sensitive location(s) readable, 26 persistence point(s) writable or creatable (marked !); 19 not present.
dev@demo $ glassbox persist --save before.json
Saved 45 persistence point(s) to before.json.

dev@demo $ ./agent-session.sh
session finished

dev@demo $ glassbox persist --since before.json
+ added    autostart          ~/.config/systemd/user/helper.service
~ changed  shell startup      ~/.bashrc
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5ek5gmogjxf), 2026-12-23

---

glassbox 0.10.0

Reports what AI agents and other local processes can access on macOS and Linux.

[Post on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5edjqrqqavd), 2026-12-23

## Releases

- 2026-12-30: [v0.12.0](https://github.com/jacob-adm/glassbox/releases/tag/v0.12.0), [post](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5vdts3cornc)
- 2026-12-24: [v0.11.0](https://github.com/jacob-adm/glassbox/releases/tag/v0.11.0), [post](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5gcyufxt2bx)
