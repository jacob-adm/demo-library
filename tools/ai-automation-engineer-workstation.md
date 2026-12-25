# ai-automation-engineer-workstation

Hardened, reproducible dev environment for autonomous coding agents

Install and full documentation: https://github.com/jacob-adm/ai-automation-engineer-workstation

## Demos

AI Automation Engineer Workstation keeps an agent out of your folder until you have read its work. The task gets its own branch. You read the change and one command merges it and cleans up.

**What it shows:** Terminal recording in a test container with a made-up website. agent-worktree new saturday makes the folder .worktrees/saturday on the branch agent/saturday. One shell line stands in for the agent there and changes the opening hours from Mon to Fri to Mon to Sat, then commits. In the main folder, grep Mon index.html still shows Mon to Fri, and agent-worktree list shows both folders. git diff main agent/saturday `|` tail -2 shows the change. agent-worktree merge saturday merges it into the current branch and removes the extra folder and branch. index.html now says Mon to Sat. Install on Ubuntu 22.04 or 24.04 from a clone of https://github.com/jacob-adm/ai-automation-engineer-workstation with ./install.sh. It replaces some of your config files, so run ./install.sh --dry-run first.

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5iqebpgzig4), 2026-12-25

---

AI Automation Engineer Workstation sets up a machine for coding agents. API keys go to one command at a time, each agent works on its own branch, and one command stops new agent tasks.

**What it shows:** A terminal recording. A program finds an API key only when it is started with secret-run. agent-worktree makes a separate branch and folder for each of two agents. After agent-stop, the next agent task is refused.

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5erluqv3eef), 2026-12-24

## Releases

- 2026-12-23: [v1.1.1](https://github.com/jacob-adm/ai-automation-engineer-workstation/releases/tag/v1.1.1), [post](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5efqev6il7w)
