"""build.py OUT [--allow-shrink]: write README.md and one page per tool from the public posts of the account.

Publishes nothing. Stops without writing when far fewer posts come back than OUT holds, unless --allow-shrink is given.
"""
import collections, json, os, pathlib, re, sys, urllib.error, urllib.parse, urllib.request
ACCOUNT = "jacob-adm.bsky.social"
OUT = pathlib.Path(sys.argv[1])
API = "https://public.api.bsky.app/xrpc/"

def get(name, **q):
    with urllib.request.urlopen(API + name + "?" + urllib.parse.urlencode(q), timeout=30) as r:
        return json.load(r)

def posts():
    cursor = ""
    while True:
        page = get("app.bsky.feed.getAuthorFeed", actor=ACCOUNT, limit=100, **({"cursor": cursor} if cursor else {}))
        for item in page["feed"]:
            if "reason" not in item and item["post"]["author"]["handle"] == ACCOUNT:
                yield item["post"]
        cursor = page.get("cursor", "")
        if not cursor or not page["feed"]:
            return

SPECIAL = re.compile(r"[*<>`|\\]")
COMMAND = re.compile(r"(.*: )?([a-z.~/$][\w./~$-]* .*[^.?!:])")  # a command, or a step that ends in one
def plain(text):
    """Markdown that shows the text as written: a command on its own line becomes a code block."""
    out = []
    for line in text.split("\n"):
        line = line.rstrip()
        if "`" in line or not SPECIAL.search(line):
            out.append("\\" + line if line.startswith("#") else line)
        elif (m := COMMAND.fullmatch(line)) and SPECIAL.search(m[2]) and not SPECIAL.search(m[1] or ""):
            out.append(((m[1].rstrip() + "\n") if m[1] else "") + "```sh\n" + m[2] + "\n```")
        else:
            out.append(" ".join(re.sub(r"^(.*?)([.,;:]*)$", r"`\1`\2", w) if SPECIAL.search(w) else w for w in line.split(" ")))
    return re.sub(r"\n{3,}", "\n\n", "\n".join(out)).strip()

RELEASE = re.compile(r"[\w-]+ v?\d+\.\d+(\.\d+)?\s")  # a release post starts with the name and the version
def body(text):
    """The post without its last lines of links and hashtags."""
    lines = text.rstrip().split("\n")
    while lines and (not lines[-1].strip() or re.fullmatch(r"(\s*(https?://\S+|github\.com/\S+|#[\w-]+))+\s*", lines[-1])):
        lines.pop()
    return "\n".join(lines)

def github(path):
    token = os.environ.get("GITHUB_TOKEN")
    req = urllib.request.Request("https://api.github.com/" + path, headers={"Authorization": "Bearer " + token} if token else {})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)

NOT_TOOLS = {"jacob-adm", "demo-library"}
repos = {x["name"].lower(): x for x in github("users/jacob-adm/repos?per_page=100") if not x["private"]}
names = {}
def current(name):
    """The name a linked repository has now, or "" when it is not a public tool. GitHub redirects a renamed one."""
    if name not in names:
        new = name if name in repos else ""
        if not new:
            try:
                new = github("repos/jacob-adm/" + name)["name"].lower()
            except urllib.error.HTTPError as err:
                if err.code != 404: raise
        names[name] = new if new in repos and new not in NOT_TOOLS else ""
    return names[name]

pages, other, seen, replies = collections.defaultdict(list), [], 0, 0
for post in posts():
    r = post["record"]
    if "reply" in r:
        replies += 1; continue
    seen += 1
    feats = [f for x in r.get("facets", []) for f in x["features"]]
    links = [m.lower() for f in feats if "uri" in f for m in re.findall(r"(?:github\.com/jacob-adm|jacob-adm\.github\.io)/([\w.-]+)", f["uri"])]
    tags = [f["tag"].lower() for f in feats if "tag" in f]
    e = r.get("embed", {})
    alt = [a for a in [e.get("alt", "")] + [i.get("alt", "") for i in e.get("images", [])] if a]
    entry = {"text": body(r["text"]), "alt": "\n\n".join(alt), "date": r["createdAt"][:10], "video": "video" in e.get("$type", ""),
             "url": f"https://bsky.app/profile/{ACCOUNT}/post/{post['uri'].split('/')[-1]}",
             "release": next((f["uri"] for f in feats if "/releases/tag/" in f.get("uri", "")), "") if RELEASE.match(r["text"]) else ""}
    tool = next(filter(None, map(current, links)), "") or next((t for t in tags if t in repos and t not in NOT_TOOLS), "")
    (pages[tool] if tool else other).append(entry)

with open(pathlib.Path(__file__).parent / "sessions.json", encoding="utf-8") as f: SESSIONS = json.load(f)

shown = set()
def section(entry):
    kind = "Video" if entry["video"] else "Post"
    s = plain(entry["text"]) + "\n"
    if entry["alt"]:
        alt = plain(entry["alt"])
        s += "\n**What it shows:**" + ("\n\n" if alt.startswith("```") else " ") + alt + "\n"
    run = SESSIONS.get(entry["url"].split("/")[-1])
    if run and run["session"] not in shown:
        shown.add(run["session"])
        fence = "```" if "```" not in run["session"] else "````"
        s += f"\n**The terminal session in the clip:**\n\n{fence}console\n{run['session']}\n{fence}\n"
    return s + f"\n[{kind} on Bluesky]({entry['url']}), {entry['date']}\n"

LINK = f"https://bsky.app/profile/{ACCOUNT}/post/"
before = sum(p.read_text(encoding="utf-8").count(LINK) for p in (OUT / "tools").glob("*.md"))
if not pages or (seen < 0.9 * before and "--allow-shrink" not in sys.argv):
    sys.exit(f"the pages hold {before} posts and only {seen} were found; nothing written")
OUT.mkdir(parents=True, exist_ok=True); (OUT / "tools").mkdir(exist_ok=True)
rows = []
for tool, entries in sorted(pages.items(), key=lambda kv: -len(kv[1])):
    repo = repos[tool]; demos = [e for e in entries if not e["release"]]; rel = [e for e in entries if e["release"]]
    t = f"# {repo['name']}\n\n{repo['description'] or ''}\n\nInstall and full documentation: {repo['html_url']}\n"
    if repo["name"] == "promptpro": t += ("\nIn the sessions, `promptpro` is a link to `promptpro-cli`, which comes with the app; "
        "the [manual](https://github.com/jacob-adm/promptpro/blob/main/docs/manual/command-line.md) shows how to set it up.\n")
    if demos: t += "\n## Demos\n\n" + "\n---\n\n".join(section(e) for e in demos)
    if rel: t += "\n## Releases\n\n" + "".join(f"- {e['date']}: [{e['release'].split('/')[-1]}]({e['release']}), [post]({e['url']})\n" for e in rel)
    (OUT / "tools" / f"{repo['name']}.md").write_text(t, encoding="utf-8")
    rows.append(f"| [{repo['name']}](tools/{repo['name']}.md) | {repo['description'] or ''} | {len(demos)} |")
t = ("# Demo library\n\nShort demos of my open-source tools, grouped by tool. Each demo has the text of the post, what the video shows "
     f"and a link to it on [Bluesky](https://bsky.app/profile/{ACCOUNT}).\n\nFor AI agents: open a tool's page to see what the tool is for and "
     "how it is used. Where a page shows a terminal session, it is what was typed in the clip and what the tool printed. "
     "The projects in the demos are mostly made up and their files are not included, so use the sessions as examples and read the tool's own documentation before you run anything.\n\n"
     "| Tool | What it does | Demos |\n|---|---|---|\n" + "\n".join(rows) + "\n"
     "\n## How this stays current\n\n"
     "The posts on Bluesky are the source and these pages are built from them.\n\n"
     "- **The job.** [A GitHub Actions job](.github/workflows/update.yml) runs [scripts/build.py](scripts/build.py) about once an hour, and can be started by hand right after a post. "
     "It reads the live posts and commits the pages if anything changed. A new post that links to one of the tools or carries its tag is added, and a deleted post is removed.\n"
     "- **Changed features.** When a feature changes, its demo is recorded again. The new post goes up first, then the outdated one is deleted. This is done by hand, and the job then updates the pages.\n"
     "- **Terminal sessions.** The job does not record these. They are kept in [scripts/sessions.json](scripts/sessions.json) and added by hand, so a new demo can appear before its session does.\n"
     "- **If something goes wrong.** When Bluesky or GitHub does not answer, or far fewer posts come back than the pages hold, the job stops and leaves the pages as they were.\n\n"
     "The job overwrites this file and the pages in `tools`, so changes to the wording belong in `scripts/build.py`. "
     "The [list of runs](https://github.com/jacob-adm/demo-library/actions/workflows/update.yml) shows when it last ran.\n"
     "\n## License\n\n[Apache License 2.0](LICENSE). Each tool has its own license in its repository.\n")
for old in (OUT / "tools").glob("*.md"):
    if old.stem.lower() not in pages: old.unlink()
(OUT / "README.md").write_text(t, encoding="utf-8")
print(f"{seen} posts, {replies} replies left out; on tool pages {sum(map(len, pages.values()))}, not about one public tool, left out: {len(other)}")
for e in other: print("  left out:", e["text"][:70].replace("\n", " "))
