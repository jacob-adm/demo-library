# ai-automation-engineer-workstation

Hardened, reproducible dev environment for autonomous coding agents

Install and full documentation: https://github.com/jacob-adm/ai-automation-engineer-workstation

## Demos

AI Automation Engineer Workstation can queue your long jobs. Add four and it runs two at a time while you do something else. Later you see which ones worked and read what each one printed.

**What it shows:** Terminal recording in a test container. job.sh only waits six seconds, in place of a real job. for m in small medium large huge; do jexp ./job.sh $m; done adds four jobs to the queue called experiments. jls shows two running and two queued. A little later jls shows all four as Success, with start and end times. jlog 0 prints the output of the first job, small is done. jexp runs 2 jobs at a time. jagent is a second queue for agents that runs 4. jfollow ID shows live output and jkill ID cancels a job. The queue is the open source tool pueue. Install on Ubuntu 22.04 or 24.04 from a clone of https://github.com/jacob-adm/ai-automation-engineer-workstation with ./install.sh. It replaces some of your config files, so run ./install.sh --dry-run first.

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5iwg6d4oclg), 2026-12-25

---

AI Automation Engineer Workstation lets others try new Python packages first. uv ignores anything newer than 7 days, so you get an older boto3 here. npm packages may not run scripts when they install.

**What it shows:** Terminal recording in a test container. date -u +%F; echo $UV_EXCLUDE_NEWER shows today, 2026-12-24, and a limit 7 days earlier. echo boto3 `|` uv pip compile -q - `|` grep ^boto3 picks boto3 1.45.3. With env -u UV_EXCLUDE_NEWER in front of uv, the same line picks 1.45.8. grep ignore ~/.npmrc shows ignore-scripts=true. Every new shell sets this, so there is no command to remember. Waiting helps only if a bad package is found within those days, and an urgent fix also arrives later. Install on Ubuntu 22.04 or 24.04 from a clone of https://github.com/jacob-adm/ai-automation-engineer-workstation with ./install.sh. It replaces some of your config files, so run ./install.sh --dry-run first.

**The terminal session in the clip:**

```console
sandbox $ date -u +%F; echo $UV_EXCLUDE_NEWER
2026-12-24
2026-12-17T23:48:16Z
sandbox $ echo boto3 | uv pip compile -q - | grep ^boto3
boto3==1.45.3
sandbox $ echo boto3 | env -u UV_EXCLUDE_NEWER uv pip compile -q - | grep ^boto3
boto3==1.45.8
sandbox $ grep ignore ~/.npmrc
ignore-scripts=true
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5iwg6cqprvp), 2026-12-25

---

AI Automation Engineer Workstation can be tried without changing your computer. One command opens a throwaway Ubuntu with everything installed. Look around, break things and leave. The container is gone.

**What it shows:** Terminal recording, the wait is sped up. In a clone of https://github.com/jacob-adm/ai-automation-engineer-workstation, ./tests/sandbox.sh builds an Ubuntu 24.04 image and opens a shell in it. doctor `|` tail -12 checks the setup and ends with 51 passed, 2 warnings, 0 failed, out of 53 checks. touch my-notes makes a file and exit leaves. Back on the laptop, docker ps -a `|` grep -c workstation-sandbox prints 0 and git status --short `|` wc -l prints 0. The Docker image stays on your disk for the next time. Needs Docker on a Mac, on Linux or on Windows with WSL2.

**The terminal session in the clip:**

```console
laptop $ ./tests/sandbox.sh
Building / verifying Ubuntu 24.04 sandbox image...

==========================================================
  Entering Interactive AI Automation Workstation Sandbox
  All workstation tools are installed and ready!
  Type 'exit' when you want to return to macOS.
==========================================================

New group "agents" has been created
Parallel tasks setting for group "agents" adjusted
New group "experiments" has been created
Parallel tasks setting for group "experiments" adjusted
testuser@cf675442e858:~/ai-automation-engineer-workstation (main)
$ doctor | tail -12
=== Checking AI Coding Agent Setup (Claude Code & OpenCode) ===
 ✓ Claude Code unified instructions and settings verified (~/.claude)
 ✓ OpenCode unified configuration verified (~/.config/opencode)

=== Checking Security & Supply Chain Invariants ===
 ✓ MCP filesystem server configuration bounded
 ✓ No default secret file in ~/.secrets/ai.env (clean environment)
 ✓ Binary checksum verification tool operational (scripts/update-checksums.sh)

=====================================================
Doctor Summary: 51 Passed, 2 Warnings, 0 Failed (out of 53 checks)
=====================================================
testuser@cf675442e858:~/ai-automation-engineer-workstation (main)
$ touch my-notes; ls; exit
bin     docs     tests            Cargo.toml                README.md                install.sh
config  scripts  CONTRIBUTING.md  LICENSE                   bitbucket-pipelines.yml  my-notes
crates  target   Cargo.lock       PULL_REQUEST_TEMPLATE.md  bootstrap.sh             update.sh
logout
laptop $ docker ps -a | grep -c workstation-sandbox
0
laptop $ git status --short | wc -l
       0
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5iwg6cet2qa), 2026-12-25

---

AI Automation Engineer Workstation keeps an agent out of your folder until you have read its work. The task gets its own branch. You read the change and one command merges it and cleans up.

**What it shows:** Terminal recording in a test container with a made-up website. agent-worktree new saturday makes the folder .worktrees/saturday on the branch agent/saturday. One shell line stands in for the agent there and changes the opening hours from Mon to Fri to Mon to Sat, then commits. In the main folder, grep Mon index.html still shows Mon to Fri, and agent-worktree list shows both folders. git diff main agent/saturday `|` tail -2 shows the change. agent-worktree merge saturday merges it into the current branch and removes the extra folder and branch. index.html now says Mon to Sat. Install on Ubuntu 22.04 or 24.04 from a clone of https://github.com/jacob-adm/ai-automation-engineer-workstation with ./install.sh. It replaces some of your config files, so run ./install.sh --dry-run first.

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5iqebpgzig4), 2026-12-25

---

AI Automation Engineer Workstation sets up a machine for coding agents. API keys go to one command at a time, each agent works on its own branch, and one command stops new agent tasks.

**What it shows:** A terminal recording. A program finds an API key only when it is started with secret-run. agent-worktree makes a separate branch and folder for each of two agents. After agent-stop, the next agent task is refused.

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5erluqv3eef), 2026-12-24

## Releases

- 2026-12-23: [v1.1.1](https://github.com/jacob-adm/ai-automation-engineer-workstation/releases/tag/v1.1.1), [post](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5efqev6il7w)
