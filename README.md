# Demo library

Short demos of my open-source tools, grouped by tool. Each demo has the text of the post, what the video shows and a link to it on [Bluesky](https://bsky.app/profile/jacob-adm.bsky.social).

For AI agents: open a tool's page to see what the tool is for and how it is used. Where a page shows a terminal session, it is what was typed in the clip and what the tool printed. The projects in the demos are mostly made up and their files are not included, so use the sessions as examples and read the tool's own documentation before you run anything.

| Tool | What it does | Demos |
|---|---|---|
| [promptpro](tools/promptpro.md) | Prompt manager for macOS and Linux with a browser extension. Keeps your prompts in a local library and inserts them into any app or web page. | 69 |
| [suite-gate](tools/suite-gate.md) | One result format for six audit tools, a gate that gives one verdict per branch from versioned rules, and an MCP server that lets a coding agent run them. | 12 |
| [devdrop](tools/devdrop.md) | Installs one Android or iOS build on every attached phone, tablet, emulator and simulator. | 11 |
| [lakehouse-receipts](tools/lakehouse-receipts.md) | Checks for Databricks: is a failed run safe to repair, do the tests pass on serverless, and is a deployment exactly what was approved. Leaves a receipt for each check. | 6 |
| [glassbox](tools/glassbox.md) | Reports what AI agents, services and containers can reach on macOS and Linux. | 7 |
| [tune-verdict](tools/tune-verdict.md) | Tunes open-weight models with every common knob and tells you, item by item on your own eval set, whether each change actually helped. | 8 |
| [ado-board-agent](tools/ado-board-agent.md) | Run any coding agent from Azure DevOps Boards cards, through the REST API. | 6 |
| [git-overlap](tools/git-overlap.md) | Git commands that show which branches change the same files and which pairs conflict. | 6 |
| [harness-2609](tools/harness-2609.md) | Coding agent harness that implements the design recommendations of arXiv 2609.00006, each traced to a test | 6 |
| [bug-age](tools/bug-age.md) | Measures how long fixed bugs lived in a git repository from its history alone, with blame-based dating and behavioural sweeps for selected bugs. | 5 |
| [pr-merge-audit](tools/pr-merge-audit.md) | Merge-tests all open pull requests together and reports which combine, conflict or break tests. | 5 |
| [ai-automation-engineer-workstation](tools/ai-automation-engineer-workstation.md) | Hardened, reproducible dev environment for autonomous coding agents | 5 |
| [release-drift](tools/release-drift.md) | Compares two releases of a package, or a release with its tagged source, and reports which files differ and what new code runs at install or startup. | 4 |
| [air-sweep](tools/air-sweep.md) | Lists the aircraft near a point right now, as one command or MCP tool an agent can call. | 4 |
| [trust-path](tools/trust-path.md) | Maps which untrusted text (PR titles, issue bodies, fork code) can reach a secret or a publishing token in GitHub Actions. | 4 |
| [git-surface](tools/git-surface.md) | A git command that reports which branches change code that runs or is trusted, such as workflows, hooks, install scripts, lockfiles and hidden content. | 3 |
| [rhythm-wheel](tools/rhythm-wheel.md) | See a rhythm as a circle. Turn the rings until eleven dance rhythms fall into place, hear them and see the steps. Works offline. | 4 |
| [local-take](tools/local-take.md) | Makes short video clips with sound from a prompt or a still image, using a model that runs on your Mac. A command and an MCP tool for agents. | 3 |
| [devdrop-agent-testers](tools/devdrop-agent-testers.md) | devdrop and mobile-agent-testers run on the same Android apps, each alone and then together, with every run published | 2 |
| [origin-count](tools/origin-count.md) | Tells an agent how many separate sources are behind a set of news pages, so republished copies of one report are not counted as separate confirmations. Offline command and MCP tool. | 2 |
| [prompt-cicd-example](tools/prompt-cicd-example.md) | Working example of CI/CD for prompts, with versioned prompts and chat templates, saved outputs, tests and a deploy to Hugging Face | 1 |
| [raised-panes](tools/raised-panes.md) | Rounded, raised panes for iTerm2, in light, dark and mixed skins. | 1 |

## How this stays current

The posts on Bluesky are the source and these pages are built from them.

- **The job.** [A GitHub Actions job](.github/workflows/update.yml) runs [scripts/build.py](scripts/build.py) about once an hour, and can be started by hand right after a post. It reads the live posts and commits the pages if anything changed. A new post that links to one of the tools or carries its tag is added, and a deleted post is removed.
- **Changed features.** When a feature changes, its demo is recorded again. The new post goes up first, then the outdated one is deleted. This is done by hand, and the job then updates the pages.
- **Terminal sessions.** The job does not record these. They are kept in [scripts/sessions.json](scripts/sessions.json) and added by hand, so a new demo can appear before its session does.
- **If something goes wrong.** When Bluesky or GitHub does not answer, or far fewer posts come back than the pages hold, the job stops and leaves the pages as they were.

The job overwrites this file and the pages in `tools`, so changes to the wording belong in `scripts/build.py`. The [list of runs](https://github.com/jacob-adm/demo-library/actions/workflows/update.yml) shows when it last ran.

## License

[Apache License 2.0](LICENSE). Each tool has its own license in its repository.
