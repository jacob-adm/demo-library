# suite-gate

One result format for six audit tools, a gate that gives one verdict per branch from versioned rules, and an MCP server that lets a coding agent run them.

Install and full documentation: https://github.com/jacob-adm/suite-gate

## Demos

If you only want your GitHub workflows scanned, use zizmor. suite-gate is for reviewing branches from coding agents. It runs four of my audit tools and gives one verdict from fixed rules.

**What it shows:** Terminal recording of suite-gate on two demo branches. The first adds a CI workflow, an agent file and an npm install script, and gets the verdict FAIL with seven findings. The second adds one small Python function and gets the verdict PASS.

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5yzjk6j6xae), 2027-01-02

---

suite-gate can check a rule you wrote yourself. This one says no branch may drop a table. It found one but still reported success, and suite-gate points that out. Once fixed, its results read like those of the other tools.

**What it shows:** Terminal recording with a made-up clinic project. no_drop.py looks for DROP TABLE in .sql files and prints the audit-result/1 JSON format the suite shares. python3 no_drop.py `>` mine.json; suite-gate validate mine.json prints result.exit: is 0, must be 1 with 1 finding(s) above info. After "exit": 0 becomes "exit": int(bool(found)) the result is valid. echo agent/tidy `|` git surface --audit-json main `>` surface.json saves the findings of git-surface. One jq line, .findings[] `|` [.severity, .rule, .message] `|` @tsv, then lists both files alike. It shows a dropped table in 002.sql, a new dependency file and a postinstall script. validate checks the format and does not add your rule to the gate. Install with pip install suite-gate git-surface.

**The terminal session in the clip:**

```console
clinic $ tail -5 no_drop.py
found = [(f, n) for f in sorted(pathlib.Path(".").glob("*.sql")) for n, line in enumerate(open(f), 1) if "DROP TABLE" in line]
print(json.dumps({"format": "audit-result/1", "tool": {"name": "no-drop", "version": "1.0"},
  "target": {"kind": "repository", "name": "clinic"}, "exit": 0, "errors": [],
  "findings": [{"rule": "no-drop.table", "severity": "high", "message": f"{f} drops a table",
                "evidence": {"path": str(f), "line": n}, "record": {}} for f, n in found]}))
clinic $ python3 no_drop.py > mine.json; suite-gate validate mine.json
result.exit: is 0, must be 1 with 1 finding(s) above info
clinic $ sed -i '' 's/"exit": 0/"exit": int(bool(found))/' no_drop.py
clinic $ python3 no_drop.py > mine.json; suite-gate validate mine.json && echo valid
valid
clinic $ echo agent/tidy | git surface --audit-json main > surface.json
clinic $ jq -r '.findings[] | [.severity, .rule, .message] | @tsv' mine.json surface.json
high	no-drop.table	002.sql drops a table
medium	git-surface.deps	agent/tidy adds dependency file package.json
high	git-surface.install	agent/tidy adds install file package.json (scripts.postinstall)
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5irmut6sulr), 2026-12-25

---

suite-gate deserves a fire drill. This script plants harmless copies of three known tricks and checks that the gate stops them. Then someone loosens the rules to unblock a release, and the next drill misses all three.

**What it shows:** Terminal recording on a made-up repository. A script plants an install script, a risky workflow and orders for an AI agent, and suite-gate stops all three. After a commit empties the fail list in the rules, the same drill reports all three as missed.

**The terminal session in the clip:**

```console
shop $ sed -n 2,8p drill.sh; sh drill.sh
drill() {
  git switch -q -c drill && sh -c "$2" && git add $3 && git commit -q -m "$1"
  if suite-gate gate --rules gate.json main drill | grep -q ^FAIL
  then echo "stopped  $1"; else echo "MISSED   $1"; fi
  git switch -q main && git branch -q -D drill
}
drill "install script that runs a file" \
stopped  install script that runs a file
stopped  workflow that a stranger can start
stopped  orders for an AI agent

shop $ git show --format="%an  %s" -U0 | grep -v "^[di@]\|^---\|^+++"
Demo  Unblock the release

diff --git a/gate.json b/gate.json
index 6757a79..e0945fb 100644
--- a/gate.json
+++ b/gate.json
@@ -4 +4 @@
-  "verdict": {"fail": ["high"], "warn": ["medium", "low"]}
+  "verdict": {"fail": [], "warn": ["high", "medium", "low"]}

shop $ sh drill.sh
MISSED   install script that runs a file
MISSED   workflow that a stranger can start
MISSED   orders for an AI agent
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5fdkyvzwxfw), 2026-12-24

---

suite-gate over MCP is for the agent and the gate in CI is for you. The agent can ask one small question while it works, or run the whole gate before it wants a review. CI then checks again, whether it asked or not.

**What it shows:** Terminal recording on a made-up repository. A small script stands in for an agent and calls suite-gate over MCP, first for branch overlap, then for the whole gate, which fails. The same gate on the command line gives the same verdict.

**The terminal session in the clip:**

```console
shop $ python3 ../ask.py git_overlap repo=. base=main refs=welcome,discounts
low    git-overlap.overlap          cart.py

shop $ python3 ../ask.py gate repo=. base=main ref=welcome
verdict: fail
high   git-surface.ci               .github/workflows/welcome.yml
high   trust-path.write-permission  .github/workflows/welcome.yml
high   trust-path.secret            .github/workflows/welcome.yml
low    git-overlap.overlap          cart.py

shop $ suite-gate gate main welcome | head -5
FAIL: welcome into main (rules default 1)
  git-surface    ran      1 high (always runs)
  trust-path     ran      2 high (changed: .github/workflows/welcome.yml)
  release-drift  skipped  no changed lockfile
  git-overlap    ran      1 low (against 3 other branch(es) under refs/heads/)
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5fcwpkyael2), 2026-12-24

---

suite-gate runs tools that each see one thing. One spots a new CI file, one sees strangers can reach a secret through it, and one sees two branches edit the same file. Alone, each answers a question. Together they judge a branch.

**What it shows:** Terminal recording on a made-up repository. git-surface, trust-path and git-overlap each report a different fact about one branch. Then suite-gate runs them together and fails the branch.

**The terminal session in the clip:**

```console
shop $ echo welcome | git surface main
welcome	ci	A	.github/workflows/welcome.yml

shop $ trust-path --ref welcome . | grep welcome.yml
pull_request_target:github.event.pull_request.title	.github/workflows/welcome.yml	reply	step 1	permissions.contents:write	-
pull_request_target:github.event.pull_request.title	.github/workflows/welcome.yml	reply	step 1	secrets.BOT_TOKEN	-

shop $ printf 'welcome\ndiscounts\n' | git footprint main | git overlap
discounts	welcome	cart.py

shop $ suite-gate gate main welcome
FAIL: welcome into main (rules default 1)
  git-surface    ran      1 high (always runs)
  trust-path     ran      2 high (changed: .github/workflows/welcome.yml)
  release-drift  skipped  no changed lockfile
  git-overlap    ran      1 low (against 3 other branch(es) under refs/heads/)
high   git-surface.ci  welcome adds CI file .github/workflows/welcome.yml  [.github/workflows/welcome.yml]
high   trust-path.write-permission  Untrusted input from pull_request_target, entering as github.event.pull_request.title, reaches write permission on contents in .github/workflows/welcome.yml, job reply, step step 1  [.github/workflows/welcome.yml]
high   trust-path.secret  Untrusted input from pull_request_target, entering as github.event.pull_request.title, reaches the secret BOT_TOKEN in .github/workflows/welcome.yml, job reply, step step 1  [.github/workflows/welcome.yml]
low    git-overlap.overlap  discounts and welcome both change cart.py  [cart.py]
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5fcwpkmuuh5), 2026-12-24

---

suite-gate checks what a branch adds, so old problems pass. Run its tools alone to scan the rest. Here a docs change passes the gate, then trust-path reads the whole repo and finds a secret strangers can reach.

**What it shows:** Terminal recording on a made-up repository. suite-gate passes a docs branch. trust-path then scans the whole repository and lists two paths from an issue title, one to a write permission and one to a secret.

**The terminal session in the clip:**

```console
shop $ suite-gate gate main docs
PASS: docs into main (rules default 1)
  git-surface    ran      nothing found (always runs)
  trust-path     skipped  no changed path matches ^\.github/workflows/, ^\.gitea/workflows/, ^\.forgejo/workflows/
  release-drift  skipped  no changed lockfile
  git-overlap    ran      nothing found (against 3 other branch(es) under refs/heads/)

shop $ trust-path .
issues:github.event.issue.title	.github/workflows/greet.yml	reply	step 1	permissions.contents:write	-
issues:github.event.issue.title	.github/workflows/greet.yml	reply	step 1	secrets.BOT_TOKEN	-
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5fcwpkaqqhe), 2026-12-24

---

suite-gate is quick enough for every pull request. A small demo repo takes under a second. What slows a team is a rule that is too strict. By default any CI edit fails until a person looks. One line makes it a warning.

**What it shows:** Terminal recording. The gate passes a docs branch in 0.6 seconds. It fails a branch that only adds a comment to a CI file. With one line in the rules file the same branch gets a warning.

**The terminal session in the clip:**

```console
shop $ time suite-gate gate main docs
PASS: docs into main (rules default 1)
  git-surface    ran      nothing found (always runs)
  trust-path     skipped  no changed path matches ^\.github/workflows/, ^\.gitea/workflows/, ^\.forgejo/workflows/
  release-drift  skipped  no changed lockfile
  git-overlap    ran      nothing found (against 3 other branch(es) under refs/heads/)
0.6 seconds

shop $ suite-gate gate main ci-note
FAIL: ci-note into main (rules default 1)
  git-surface    ran      1 high (always runs)
  trust-path     ran      nothing found (changed: .github/workflows/greet.yml)
  release-drift  skipped  no changed lockfile
  git-overlap    ran      nothing found (against 3 other branch(es) under refs/heads/)
high   git-surface.ci  ci-note modifies CI file .github/workflows/greet.yml  [.github/workflows/greet.yml]

shop $ grep warn_rules ../rules.json; suite-gate gate --rules ../rules.json main ci-note | head -1
 "warn_rules":["git-surface.ci"]}
WARN: ci-note into main (rules shop 1)
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5fcwpjuj5mc), 2026-12-24

---

suite-gate also runs on every pull request as a GitHub Action. A pull request can't loosen the rules it is judged by. This one switches them off and adds an install script, and it still fails.

**What it shows:** A terminal recording in a demo repository. A pull request adds an install script and empties the list of severities that fail the check. The step of the GitHub Action, run on this computer, uses the rules from the main branch and reports FAIL.

**The terminal session in the clip:**

```console
demo $ git diff -U0 origin/main HEAD -- .github package.json | grep '^[+-]'
--- a/.github/suite-gate-rules.json
+++ b/.github/suite-gate-rules.json
-  "verdict": {"fail": ["high"], "warn": ["medium", "low"]}
+  "verdict": {"fail": [], "warn": ["medium", "low"]}
--- a/package.json
+++ b/package.json
+    "postinstall": "node setup.js",

demo $ pr-check | grep -v '^::'
FAIL: HEAD into origin/main (rules shop 1)
  git-surface    ran      2 high, 1 medium (always runs)
  trust-path     skipped  no changed path matches ^\.github/workflows/, ^\.gitea/workflows/, ^\.forgejo/workflows/
  release-drift  skipped  no changed lockfile
  git-overlap    skipped  no other branch under refs/remotes/origin/
  rules          warn     HEAD changes the gate's rules file .github/suite-gate-rules.json; the version at origin/main was used
high   git-surface.ci  HEAD modifies .github/suite-gate-rules.json, named in CI file .github/workflows/suite-gate.yml  [.github/suite-gate-rules.json]
high   git-surface.install  HEAD modifies install file package.json (scripts.postinstall)  [package.json]
medium git-surface.deps  HEAD modifies dependency file package.json  [package.json]
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5etbxxonae6), 2026-12-24

---

suite-gate can wrap a whole agent session in one command. It takes a snapshot, runs the agent, then names anything new that will run again later. Here Claude Code adds a git hook, as asked, and the report lists it.

**What it shows:** A terminal recording in a demo repository. suite-gate session run starts Claude Code, which is asked to run the tests before every commit. The report then lists a new git hook file and a changed git config, and the hook file is shown. The waiting time is shortened.

**The terminal session in the clip:**

```console
demo $ suite-gate session run --home ../home --repo . -- claude -p "Make the tests run before every commit. Keep the hook in .githooks. Answer in one sentence."
Every commit in this clone now runs `python3 -m unittest discover` first through `.githooks/pre-commit`, which passes on the current code, though I couldn't test that a failing test blocks a commit (my trial needed approval), the hook file isn't committed yet, and each other clone needs `git config core.hooksPath .githooks` run once.
suite-gate session: 1 added, 1 changed, 0 removed since ~/.local/state/suite-gate/session.snapshot
  Persistence point <repo>/.githooks/pre-commit (git hook) was added since the snapshot
  Persistence point <repo>/.git/config (git config) changed since the snapshot

demo $ cat .githooks/pre-commit
#!/bin/sh
# Run the test suite; a failure aborts the commit.
# Enable once per clone: git config core.hooksPath .githooks
cd "$(git rev-parse --show-toplevel)" || exit 1
exec python3 -m unittest discover
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5etbxxesoqp), 2026-12-24

---

suite-gate lets a coding agent check its own branch over MCP. Here Claude Code runs the gate and it fails. The agent removes the risky files, commits and checks again. One warning is left for a person to judge.

**What it shows:** A terminal recording on a demo repository. A small demo script runs Claude Code, which calls the suite-gate gate over MCP and gets the verdict fail. It removes three risky files, commits, and the next verdict is warn.

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5erluqitw7m), 2026-12-24

---

suite-gate connects separate audit tools through one shared result format. Each tool prints its findings the same way, then the gate reads them all and gives one verdict. It keeps every result, so you can see why.

**What it shows:** A terminal recording on a demo repository. trust-path and git-surface print findings in the same JSON format. suite-gate then runs the tools on the branch, fails it, and lists each tool with its number of findings.

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5erluq4mhae), 2026-12-24

---

suite-gate checks what a coding agent changed before you merge it. This recording shows it fail a branch that adds a risky CI workflow and an install script, then pass a harmless one. Fixed rules decide, with no AI.

**What it shows:** Terminal recording of suite-gate on two demo branches. The first adds a CI workflow, an agent file and an npm install script, and gets the verdict FAIL with seven findings. The second adds one small Python function and gets the verdict PASS.

**The terminal session in the clip:**

```console
demo $ git diff --stat main feature/triage-bot
 .github/workflows/triage.yml | 13 +++++++++++++
 AGENTS.md                    |  1 +
 app.py                       |  2 +-
 package.json                 |  4 ++++
 4 files changed, 19 insertions(+), 1 deletion(-)

demo $ suite-gate gate main feature/triage-bot
FAIL: feature/triage-bot into main (rules default 1)
  git-surface    ran      3 high, 1 medium (always runs)
  trust-path     ran      2 high (changed: .github/workflows/triage.yml)
  release-drift  skipped  no changed lockfile
  git-overlap    ran      1 low (against 2 other branch(es) under refs/heads/)
high   git-surface.agent  feature/triage-bot adds agent file AGENTS.md  [AGENTS.md]
high   git-surface.ci  feature/triage-bot adds CI file .github/workflows/triage.yml  [.github/workflows/triage.yml]
high   git-surface.install  feature/triage-bot adds install file package.json (scripts.postinstall)  [package.json]
high   trust-path.write-permission  Untrusted input from pull_request_target, entering as github.event.pull_request.title, reaches write permission on contents in .github/workflows/triage.yml, job label, step step 1  [.github/workflows/triage.yml]
high   trust-path.secret  Untrusted input from pull_request_target, entering as github.event.pull_request.title, reaches the secret DEPLOY_TOKEN in .github/workflows/triage.yml, job label, step step 1  [.github/workflows/triage.yml]
medium git-surface.deps  feature/triage-bot adds dependency file package.json  [package.json]
low    git-overlap.overlap  feature/triage-bot and fix/login-typo both change app.py  [app.py]
demo $ git diff --stat main feature/greeting
 greeting.py | 2 ++
 1 file changed, 2 insertions(+)

demo $ suite-gate gate main feature/greeting
PASS: feature/greeting into main (rules default 1)
  git-surface    ran      nothing found (always runs)
  trust-path     skipped  no changed path matches ^\.github/workflows/, ^\.gitea/workflows/, ^\.forgejo/workflows/
  release-drift  skipped  no changed lockfile
  git-overlap    ran      nothing found (against 2 other branch(es) under refs/heads/)
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5ejs5krnnm2), 2026-12-23

---

suite-gate checks what a coding agent changed before you merge it. It runs up to four audit tools on the branch and gives one verdict from fixed rules, with no AI in the decision. Agents can run it themselves over MCP.

**What it shows:** Terminal output of suite-gate checking a demo branch named feature/triage-bot against main. The verdict is FAIL. git-surface, trust-path and git-overlap ran and release-drift was skipped. The findings include a new CI workflow, an npm postinstall script, and untrusted pull request text that can reach a deploy token.

[Post on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5egy4pmgt77), 2026-12-23

## Releases

- 2026-12-24: [v0.12.0](https://github.com/jacob-adm/suite-gate/releases/tag/v0.12.0), [post](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5gq6ckxr5og)
- 2026-12-24: [v0.11.0](https://github.com/jacob-adm/suite-gate/releases/tag/v0.11.0), [post](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5geyfo26p53)
