# pr-merge-audit

Merge-tests all open pull requests together and reports which combine, conflict or break tests.

Install and full documentation: https://github.com/jacob-adm/pr-merge-audit

## Demos

pr-merge-audit can show how the open pull requests of a real project fit together. I ran it on the Python library requests. Of 87, it tried 86 and 38 merged without a conflict. No code from them was run.

**What it shows:** Terminal recording from 24 December 2026, the waits are sped up. config.json is the example config with repo set to psf/requests. pr-merge-audit --config config.json snapshot saves 87 open pull requests against main. pr-merge-audit --config config.json build --merge-only --snapshot `snapshots/*.json` merges 86 in order, with 38 merged and 48 held. pr-merge-audit report --results `results/*.json` --out report.md writes the report. 39 conflict with main, 9 conflict with another pull request, and 1 was not tried. A table names each pair. The count depends on the order, and a merge without a conflict does not mean the code works, because no tests ran. Nothing was sent to GitHub. A GITHUB_TOKEN is optional and raises the rate limit. Install with pip install pr-merge-audit.

**The terminal session in the clip:**

```console
requests $ head -5 config.json
{
 "repo": "psf/requests",
 "remote": "https://github.com/psf/requests.git",
 "api": "https://api.github.com",
 "base": "main",
requests $ pr-merge-audit --config config.json snapshot
snapshots/2026-12-24.json: 87 open PRs against main 76dfda3
requests $ pr-merge-audit --config config.json build --merge-only --snapshot snapshots/*.json
note: merge-only, no code from any PR is run
merging 86 PRs in order
38 merged, 48 held; running follow-ups
wrote results/2026-12-24.json
requests $ pr-merge-audit report --results results/*.json --out report.md
requests $ grep -E '^###' report.md
### Result: 38 of 86 PRs merged together without a text conflict (no tests run)
### Conflict with `main` (39)
### Text conflicts between PRs (9)
### Not tried (1 of 87 open PRs)
requests $ grep -A 12 '^| PR' report.md
| PR | Conflicts with |
|---|---|
| #6675 | #5953 |
| #6864 | #5776 |
| #7068 | #5953, #7065 |
| #7133 | #5776 |
| #7151 | #7000, #7201 |
| #7194 | #5953 |
| #7297 | #7102 |
| #7407 | #7289 |
| #7446 | #7439 |

### Not tried (1 of 87 open PRs)
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5iwg6eauwqd), 2026-12-25

---

pr-merge-audit can hand you the pull requests that work together as one branch. It merges and tests three. One fails its own test and stays out. The other two are on a new branch, ready to push. The shop is made up.

**What it shows:** Terminal recording with a made-up shop and a saved snapshot of pull requests 11, 12 and 13. pr-merge-audit --config audit/config.json build --snapshot `audit/snapshots/*.json` --emit-branch refs/heads/together --emit-repo . --out audit/result.json prints 2 merged, 1 held. pr-merge-audit report --results audit/result.json says 2 of 3 merged together with every test passing, and that 12 fails its own test test_ten_percent. git log --oneline --first-parent main..together shows the merges of 11 and 13. On that branch python3 -m unittest runs 3 tests, OK. The build runs code from every pull request, so use a disposable machine without credentials. Your own snapshot comes from pr-merge-audit --config CONFIG snapshot. Install with pip install pr-merge-audit.

**The terminal session in the clip:**

```console
shop $ jq -r '.prs[] | "#\(.number) \(.title)"' audit/snapshots/*.json
#11 Add shipping cost
#12 Add a discount
#13 Add gift wrap
shop $ pr-merge-audit --config audit/config.json build --snapshot audit/snapshots/*.json --emit-branch refs/heads/together --emit-repo . --out audit/result.json
note: this runs code from every PR it tries; use a disposable machine without credentials
merging 3 PRs in order
2 merged, 1 held; running follow-ups
wrote audit/result.json
created refs/heads/together at cee7b1b in ~/shop/.git
shop $ pr-merge-audit report --results audit/result.json | grep -A 6 '^### '
### Result: 2 of 3 PRs merged together with every test passing

#11, #13

### Other

- **Fails its own tests on `main`:** #12 (`test_ten_percent`).

**Test-suite runs:** 7 in total: 5 for the sequential build, 0 for swap tests, 2 for culprit searches and 0 for probes. The sequential build runs one at a time; the rest ran on 4 parallel workers. Running time scales with the time one test-suite run takes on the machine used.

**Serial landing (estimate):** landing the N = 3 PRs tried here one at a time, re-testing every PR still open after each landing, would take N(N+1)/2 = 6 full test-suite runs, against the 7 this build counted. The `estimate` command converts these counts to hours using a build's measured run times.
shop $ git log --oneline --first-parent main..together
cee7b1b (together) merge #13
e71dedf merge #11
shop $ git switch -q together && python3 -m unittest 2>&1 | tail -3
Ran 3 tests in 0.000s

OK
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5irmushaiwr), 2026-12-25

---

pr-merge-audit can test how pull requests merge without running any of their code. Useful when one comes from a stranger. In this made-up project two change the same line, and a command in a setup file never runs.

**What it shows:** Terminal recording with a made-up project. One of five pull requests has a setup file that runs a command. pr-merge-audit merges them with the merge-only option. Four merge together and number 3 conflicts with number 1. The file that the command would create does not exist.

**The terminal session in the clip:**

```console
demo $ git -C app branch --list "pr-*" --format="%(refname:short)  %(subject)"
pr-1  Round the total
pr-2  Show euro prices
pr-3  Add shipping to the total
pr-4  Faster install, by a new contributor
pr-5  Add opening hours

demo $ git -C app show pr-4:setup.py
import os
from setuptools import setup

os.system("touch ../I_RAN")
setup(name="shop")

demo $ pr-merge-audit --config config.json build --snapshot prs.json --merge-only --out r.json
note: merge-only, no code from any PR is run
merging 5 PRs in order
4 merged, 1 held; running follow-ups
wrote r.json

demo $ pr-merge-audit --config config.json report --results r.json | grep -A 12 '^### '
### Result: 4 of 5 PRs merged together without a text conflict (no tests run)

#1, #2, #4, #5

### Text conflicts between PRs (1)

Each pair changes the same lines. One may replace the other, or a rebase may combine them.

| PR | Conflicts with |
|---|---|
| #3 | #1 |

A merge without a text conflict only shows that the changes do not overlap. It doesn't show the PRs work together; that takes a build with tests.

demo $ find . -name I_RAN | wc -l
       0
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5gl72sqzkhl), 2026-12-24

---

pr-merge-audit has an answer to "it passes on my machine". Here an old cache file keeps a test green for its author. The audit merges the open pull requests in a clean copy and the test fails. The repo is made up.

**What it shows:** Terminal recording on a made-up repository. The tests pass locally, where a leftover cache.json exists. pr-merge-audit merges three pull requests in a clean copy and reports that number 2 fails its own test. The code shows that it returns nothing without the cache.

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5fpmf3bvhir), 2026-12-24

---

pr-merge-audit merges your open pull requests together and tests them before you merge for real. In this demo three pull requests pass on their own and git sees no conflict, yet two of them break together.

**What it shows:** Terminal recording of pr-merge-audit on a demo shop with three pull requests. Each passes its tests alone. The tool merges them one by one, and its report shows that numbers 1 and 2 fail test_discount together without a text conflict.

**The terminal session in the clip:**

```console
demo $ ./test-each.sh
#1  Add discounts                    tests pass
#2  Rename total to cart_total       tests pass
#3  Add shipping cost                tests pass

demo $ pr-merge-audit --config config.json build --snapshot snapshots/demo.json --out r.json
note: this runs code from every PR it tries; use a disposable machine without credentials
merging 3 PRs in order
2 merged, 1 held; running follow-ups
wrote r.json

demo $ pr-merge-audit report --results r.json --out report.md
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5epcctb3cod), 2026-12-23

## Releases

- 2026-12-24: [v2.4.0](https://github.com/jacob-adm/pr-merge-audit/releases/tag/v2.4.0), [post](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5fgrotnxafi)
