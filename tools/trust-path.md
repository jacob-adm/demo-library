# trust-path

Maps which untrusted text (PR titles, issue bodies, fork code) can reach a secret or a publishing token in GitHub Actions.

Install and full documentation: https://github.com/jacob-adm/trust-path

## Demos

zizmor and poutine check more in GitHub Actions than trust-path does. What it adds is the path from outside text, like a pull request title, across workflows to a secret or AI agent. Run it beside them, not instead.

**What it shows:** Terminal recording of trust-path on a demo repository. A workflow puts the pull request title into a shell command beside a deploy token, and trust-path reports the path. After a fix that passes the title as data, it reports none.

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5yzjk6hwcjg), 2027-01-02

---

trust-path checks workflows on your own Gitea or Forgejo server too. This made-up project moved from GitHub and fixed a hole in the old folder. Gitea reads the new one, where any comment can still reach the deploy key.

**What it shows:** Terminal recording with a made-up project that has a GitHub and a Gitea workflow folder. With GitHub rules trust-path finds nothing. With Gitea rules it lists a path from an issue comment to the deploy key. After the fixed file is copied over, nothing is found.

**The terminal session in the clip:**

```console
demo $ ls .github/workflows .gitea/workflows
.gitea/workflows:
hello.yml

.github/workflows:
hello.yml

demo $ trust-path . && echo "nothing found"
nothing found

demo $ trust-path --forge gitea . | cut -f 1,2,5
issue_comment:github.event.comment.body	.gitea/workflows/hello.yml	permissions:default
issue_comment:github.event.comment.body	.gitea/workflows/hello.yml	secrets.DEPLOY_KEY

demo $ diff .gitea/workflows/hello.yml .github/workflows/hello.yml
9c9,10
<         run: ./reply.sh "${{ github.event.comment.body }}"
---
>           TEXT: ${{ github.event.comment.body }}
>         run: ./reply.sh "$TEXT"

demo $ cp .github/workflows/hello.yml .gitea/workflows/

demo $ trust-path --forge gitea . && echo "nothing found"
nothing found
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5gs2aicedv4), 2026-12-24

---

trust-path lets you be strict from today, even in an old repo. Save what it finds now as accepted and the check goes quiet. A branch that opens a new way to your secrets still fails. The old ones can wait for a calm day.

**What it shows:** Terminal recording on a made-up repository. trust-path lists two old findings. They are saved as a baseline and the next run reports nothing new. A branch with a new risky workflow is still reported.

**The terminal session in the clip:**

```console
demo $ trust-path .
issues:github.event.issue.title	.github/workflows/greet.yml	reply	step 1	permissions.contents:write	-
issues:github.event.issue.title	.github/workflows/greet.yml	reply	step 1	secrets.BOT_TOKEN	-

demo $ trust-path --json . > accepted.json; trust-path --baseline accepted.json . && echo "nothing new"
nothing new

demo $ trust-path --ref welcome --baseline accepted.json .
pull_request_target:github.event.pull_request.title	.github/workflows/welcome.yml	reply	step 1	permissions.contents:write	-
pull_request_target:github.event.pull_request.title	.github/workflows/welcome.yml	reply	step 1	secrets.BOT_TOKEN	-
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5fhlqjpngos), 2026-12-24

---

trust-path checks what strangers can reach through an AI agent in GitHub Actions. Here anyone who opens an issue starts an agent that holds an API key. Removing one setting limits that to people with write access.

**What it shows:** A terminal recording on a demo workflow where an AI agent sorts new issues. trust-path lists a write permission and two secrets the issue text can reach, with gate=anyone. After one setting is removed, the same paths show gate=write-access.

**The terminal session in the clip:**

```console
demo $ grep -A6 "uses:" .github/workflows/triage.yml
      - uses: anthropics/claude-code-action@v1
        with:
          prompt: Label issue ${{ github.event.issue.number }}.
          anthropic_api_key: ${{ secrets.ANTHROPIC_API_KEY }}
          github_token: ${{ secrets.GITHUB_TOKEN }}
          allowed_non_write_users: "*"

demo $ trust-path . | cut -f5,6
agent:anthropics/claude-code-action	gate=anyone; tools=action-default
permissions.issues:write	gate=anyone; tools=action-default
secrets.ANTHROPIC_API_KEY	gate=anyone; tools=action-default
secrets.GITHUB_TOKEN	gate=anyone; tools=action-default

demo $ sed -i '' '/allowed_non_write_users/d' .github/workflows/triage.yml

demo $ trust-path . | cut -f5,6
agent:anthropics/claude-code-action	gate=write-access; tools=action-default
permissions.issues:write	gate=write-access; tools=action-default
secrets.ANTHROPIC_API_KEY	gate=write-access; tools=action-default
secrets.GITHUB_TOKEN	gate=write-access; tools=action-default
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5etsy5ysdby), 2026-12-24

---

trust-path finds where text from strangers can reach a secret in GitHub Actions. In this demo anyone who opens a pull request could run code beside a deploy token, just through the title. A small fix closes that path.

**What it shows:** Terminal recording of trust-path on a demo repository. A workflow puts the pull request title into a shell command beside a deploy token, and trust-path reports the path. After a fix that passes the title as data, it reports none.

**The terminal session in the clip:**

```console
demo $ cat .github/workflows/triage.yml
name: triage
on:
  pull_request_target:
    types: [opened]
jobs:
  label:
    runs-on: ubuntu-latest
    permissions:
      contents: read
    steps:
      - run: echo "Triaging ${{ github.event.pull_request.title }}"
        env:
          TOKEN: ${{ secrets.DEPLOY_TOKEN }}

demo $ trust-path .; echo "exit $?"
pull_request_target:github.event.pull_request.title	.github/workflows/triage.yml	label	step 1	secrets.DEPLOY_TOKEN	-
exit 1
demo $ git apply ../fix.patch && git diff -U1
diff --git a/.github/workflows/triage.yml b/.github/workflows/triage.yml
index 4ed7698..daf5223 100644
--- a/.github/workflows/triage.yml
+++ b/.github/workflows/triage.yml
@@ -10,4 +10,5 @@ jobs:
     steps:
-      - run: echo "Triaging ${{ github.event.pull_request.title }}"
+      - run: echo "Triaging $TITLE"
         env:
+          TITLE: ${{ github.event.pull_request.title }}
           TOKEN: ${{ secrets.DEPLOY_TOKEN }}

demo $ trust-path .; echo "exit $?"
exit 0
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5ello6uznmr), 2026-12-23

## Releases

- 2026-12-24: [v0.15.0](https://github.com/jacob-adm/trust-path/releases/tag/v0.15.0), [post](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5gf47ktgwek)
