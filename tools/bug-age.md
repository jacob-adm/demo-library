# bug-age

Measures how long fixed bugs lived in a git repository from its history alone, with blame-based dating and behavioural sweeps for selected bugs.

Install and full documentation: https://github.com/jacob-adm/bug-age

## Demos

PyDriller is another tool tested on tracing Python fixes. bug-age reports the days, commits and releases a bug lived in Rust or Python git repositories, if the fix message says fix, bug or hotfix.

**What it shows:** Recording of a bug-age report on the tokenizers library. It shows 129 of 148 fixes traced and a median bug age of 61.6 days, then a list of fixes, then a timeline where a date slider highlights the bugs alive on that day.

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5zeeyo5bsgj), 2027-01-01

---

bug-age can answer questions about old bugs through your AI agent. I asked which bug in the Python library requests lived longest. About 13.9 years, it says, and it also tells you how sure that is.

**What it shows:** Terminal recording. requests.json is a file that bug-age bundle made from an earlier study of the repository. mcp.json registers a server with command bug-age and args mcp --bundles requests=requests.json. Then claude -p "Which bug in requests lived longest before its fix, what brought it in, and how sure is that? Use bug-age only." --mcp-config mcp.json, with the bug-age tools allowed. The answer is an empty netrc entry, fixed in 47914226 after about 13.9 years. The start date is an estimate from line history. Tests confirm at least 915 days. Only 89 of 169 fixes have a suspected origin, so an older bug could be missing. The server only reads. Needs Claude Code or another MCP client. Install with pip install bug-age.

**The terminal session in the clip:**

```console
bugs $ du -h requests.json
148K	requests.json
bugs $ cat mcp.json
{"mcpServers": {"bug-age": {"command": "bug-age",
  "args": ["mcp", "--bundles", "requests=requests.json"]}}}
bugs $ claude -p "Which bug in requests lived longest before its fix, what brought it in, and how sure is that? Use bug-age only. Plain text, at most four short lines." --mcp-config mcp.json --allowedTools "mcp__bug-age__list_targets,mcp__bug-age__get_summary,mcp__bug-age__get_coverage,mcp__bug-age__search_fixes,mcp__bug-age__get_fix"
Longest on record: the empty netrc entry bug, fixed in 47914226 (2026-02-12, #7205) after about 13.9 years (5,067 days).
Likely origin: 171b370b, "app engine #498" (2012-03-31), the last commit to touch the line the fix changed.
Not certain: that is line-blame only. Tests confirm the bug back to cb7fcd7e (2023-08-12, at least 915 days); older sampled commits couldn't be tested.
The ranking is also tentative: only 89 of 169 catalogued fixes have a suspected origin, so an older bug could be missing.
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5iwg6elbw3m), 2026-12-25

---

bug-age can show which files deserve the slowest review. It estimates from git history how long each bug lived before its fix, and a short script sorts that by file. In this made-up shop, tax bugs typically took 150 days.

**What it shows:** Terminal recording with a made-up project. bug-age finds six bug fixes and estimates when each bug came in. A short script groups them by file. The tax file has three bugs with a typical 150 days until fixed, the mail file one with 60, the cart file two with 6.

**The terminal session in the clip:**

```console
demo $ bug-age catalog --repo shop --path shop --profile python --out fixes.json
catalog: 6 fixes, 0 excluded, 9 commits scanned

demo $ bug-age szz --repo shop --catalog fixes.json --out ages.json
szz: 6 fixes, 6 with a nominated introducer, 0 in window

demo $ cat hot.py
import json, statistics
days = {}
for bug in json.load(open("ages.json"))["bugs"]:
    for file in bug["blamed_files"]:
        days.setdefault(file, []).append(bug["lifetime"]["calendar_days"])

print("file           bugs   typical days until fixed")
for file, d in sorted(days.items(), key=lambda x: -statistics.median(x[1])):
    print(f"{file:<14} {len(d):>4}   {statistics.median(d):>5.0f}")

demo $ python3 hot.py
file           bugs   typical days until fixed
shop/tax.py       3     150
shop/mail.py      1      60
shop/cart.py      2       6
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5gl72sg6vic), 2026-12-24

---

bug-age can find the commit that broke something. Give it a test for the bug and it runs that test at every commit, even those older than the test. In this made-up shop a commit called Tidy the total was to blame.

**What it shows:** A terminal recording on a made-up shop project with 17 commits. bug-age runs one test at each commit. The first five pass, the next eleven fail and the fix passes. The first failing commit is called Tidy the total.

**The terminal session in the clip:**

```console
demo $ tail -2 check/tests/bugage_repro_test.py
def test_keeps_the_cents():
    assert total([19.99, 5.0], discount=0.1) == 22.49

demo $ git -C shop log --oneline | head -3
8d5e930 Fix cents lost with a discount
b5254fd Add store credit
32d8a71 Add order export

demo $ bug-age sweep --repo shop --path . --fix $(git -C shop rev-parse HEAD) \
  --overlay check --test "python -m pytest -q $BUG" --profile python \
  --runner local --search exhaustive --out sweep.json
sweep: [16] 8d5e93043a Pass (passed 1x)
sweep: [15] b5254fd50d Fail (failed 1x)
sweep: [0] 0da3b01aac Pass (passed 1x)
sweep: [1] 151775810e Pass (passed 1x)
sweep: [2] 7f22f2773a Pass (passed 1x)
sweep: [3] 818963ff56 Pass (passed 1x)
sweep: [4] 93d17448bd Pass (passed 1x)
sweep: [5] 2aae899a2a Fail (failed 1x)
sweep: [6] 7922026b3d Fail (failed 1x)
sweep: [7] 81f4c597de Fail (failed 1x)
sweep: [8] c6da045899 Fail (failed 1x)
sweep: [9] 8d9001e3e5 Fail (failed 1x)
sweep: [10] 6eb7b8c0e7 Fail (failed 1x)
sweep: [11] 11122185a2 Fail (failed 1x)
sweep: [12] 6552a9e77a Fail (failed 1x)
sweep: [13] 4dd191904e Fail (failed 1x)
sweep: [14] 32d8a71094 Fail (failed 1x)
sweep: confirm [16] 8d5e93043a Pass (passed 3x)
sweep: confirm [15] b5254fd50d Fail (failed 3x)
sweep: confirm [5] 2aae899a2a Fail (failed 3x)
sweep: confirm [4] 93d17448bd Pass (passed 3x)
sweep: located — every commit tested; every commit before the first FAIL passed, the one just before it included (17 of 17 commits tested)

demo $ git -C shop log -1 --format="%h  %ad  %s" --date=short $(jq -r .first_failing sweep.json)
2aae899  2026-02-08  Tidy the total

demo $ git -C shop rev-list --count $(jq -r .first_failing sweep.json)..HEAD
11
```

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5exv7dxrh3q), 2026-12-24

---

bug-age reads a project's git history and estimates how long its bugs lived before someone fixed them. In the tokenizers library it traced 129 fixes, and half of those bugs lived longer than 61 days.

**What it shows:** Recording of a bug-age report on the tokenizers library. It shows 129 of 148 fixes traced and a median bug age of 61.6 days, then a list of fixes, then a timeline where a date slider highlights the bugs alive on that day.

[Video on Bluesky](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5envejdnmpz), 2026-12-23

## Releases

- 2026-12-24: [v2.3.0](https://github.com/jacob-adm/bug-age/releases/tag/v2.3.0), [post](https://bsky.app/profile/jacob-adm.bsky.social/post/3n5gcvvz4xfir)
