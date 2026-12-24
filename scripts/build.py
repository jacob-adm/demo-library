"""build.py OUT: write README.md and one page per tool from the public posts of the account. Publishes nothing."""
import collections, json, os, pathlib, re, sys, urllib.parse, urllib.request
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
def plain(text):
    """Markdown that shows the text as written: a command on its own line becomes a code block."""
    out = []
    for line in text.split("\n"):
        line = line.rstrip()
        if SPECIAL.search(line) and not line.endswith((".", "?", "!", ":")):
            out.append("```sh\n" + line + "\n```")
        else:
            out.append(" ".join(re.sub(r"^(.*?)([.,;:]*)$", r"`\1`\2", w) if SPECIAL.search(w) and "`" not in w else w for w in line.split(" ")))
    return re.sub(r"\n{3,}", "\n\n", "\n".join(out)).strip()

def body(text):
    """The post without its last lines of links and hashtags."""
    lines = text.rstrip().split("\n")
    while lines and (not lines[-1].strip() or re.fullmatch(r"(\s*(https?://\S+|github\.com/\S+|#[\w-]+))+\s*", lines[-1])):
        lines.pop()
    return "\n".join(lines)

def public_repos():
    token = os.environ.get("GITHUB_TOKEN")
    req = urllib.request.Request("https://api.github.com/users/jacob-adm/repos?per_page=100",
                                 headers={"Authorization": "Bearer " + token} if token else {})
    with urllib.request.urlopen(req, timeout=30) as r:
        return {x["name"].lower(): {"name": x["name"], "description": x["description"] or "", "url": x["html_url"]}
                for x in json.load(r) if not x["private"]}

repos = public_repos()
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
             "release": next((f["uri"] for f in feats if "/releases/tag/" in f.get("uri", "")), "")}
    tool = next((t for t in links + tags if t in repos and t != "jacob-adm"), "")
    (pages[tool] if tool else other).append(entry)

with open(pathlib.Path(__file__).parent / "sessions.json", encoding="utf-8") as f: SESSIONS = json.load(f)

shown = set()
def section(entry):
    kind = "Video" if entry["video"] else "Post"
    s = plain(entry["text"]) + "\n"
    if entry["alt"]:
        s += "\n**What it shows:** " + plain(entry["alt"]).replace("**What it shows:** ```", "```") + "\n"
    run = SESSIONS.get(entry["url"].split("/")[-1])
    if run and run["session"] not in shown:
        shown.add(run["session"])
        fence = "```" if "```" not in run["session"] else "````"
        s += f"\n**The terminal session in the clip:**\n\n{fence}console\n{run['session']}\n{fence}\n"
    return s + f"\n[{kind} on Bluesky]({entry['url']}), {entry['date']}\n"

if not pages: sys.exit("no posts found; nothing written")
OUT.mkdir(parents=True, exist_ok=True); (OUT / "tools").mkdir(exist_ok=True)
rows = []
for tool, entries in sorted(pages.items(), key=lambda kv: -len(kv[1])):
    repo = repos[tool]; demos = [e for e in entries if not e["release"]]; rel = [e for e in entries if e["release"]]
    t = f"# {repo['name']}\n\n{repo['description']}\n\nInstall and full documentation: {repo['url']}\n"
    if repo["name"] == "promptpro": t += ("\nIn the sessions, `promptpro` is a link to `promptpro-cli`, which comes with the app; "
        "the [manual](https://github.com/jacob-adm/promptpro/blob/main/docs/manual/command-line.md) shows how to set it up.\n")
    if demos: t += "\n## Demos\n\n" + "\n---\n\n".join(section(e) for e in demos)
    if rel: t += "\n## Releases\n\n" + "".join(f"- {e['date']}: [{e['release'].split('/')[-1]}]({e['release']}), [post]({e['url']})\n" for e in rel)
    (OUT / "tools" / f"{repo['name']}.md").write_text(t, encoding="utf-8")
    rows.append(f"| [{repo['name']}](tools/{repo['name']}.md) | {repo['description']} | {len(demos)} |")
t = ("# Demo library\n\nShort demos of my open-source tools, grouped by tool. Each entry has the text of the post, what the video shows, "
     f"and a link to it on [Bluesky](https://bsky.app/profile/{ACCOUNT}).\n\nFor AI agents: open a tool's page to see what the tool is for and "
     "how it is used. Where a page shows a terminal session, it is what was typed in the clip and what the tool printed. "
     "The projects in the demos are mostly made up and their files are not included, so use the sessions as examples and read the tool's own documentation before you run anything.\n\n"
     "| Tool | What it does | Demos |\n|---|---|---|\n" + "\n".join(rows) + "\n"
     "\nA scheduled job rebuilds these pages from the posts once a day.\n"
     "\n## License\n\n[Apache License 2.0](LICENSE). Each tool has its own license in its repository.\n")
(OUT / "README.md").write_text(t, encoding="utf-8")
print(f"{seen} posts, {replies} replies left out; on tool pages {sum(map(len, pages.values()))}, not about one public tool, left out: {len(other)}")
for e in other: print("  left out:", e["text"][:70].replace("\n", " "))
