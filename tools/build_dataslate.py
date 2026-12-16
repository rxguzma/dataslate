#!/usr/bin/env python3
"""Build a dataslate HTML file with the entry list (numbers + titles) filled in.

  python3 build_dataslate.py --repo OWNER/REPO --folder <campaign>/Dataslate \
      --name "PERSONAL DATASLATE" [--owner NAME] --out Dataslate_<campaign>.html [--branch main]

Lists the folder through the public GitHub API (no login) and reads line 1 of each NNN.txt
from raw.githubusercontent.com. The repo must be public.
Template: dataslate_template.html next to this script (override with --template).
"""
import argparse, json, os, re, sys, time, urllib.error, urllib.parse, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))

def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "dataslate-build"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8")

def js(s):
    return json.dumps(s, ensure_ascii=False).replace("</", "<\\/")

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--folder", required=True)
    ap.add_argument("--name", default="PERSONAL DATASLATE")
    ap.add_argument("--owner", default="")
    ap.add_argument("--out", required=True)
    ap.add_argument("--branch", default="main")
    ap.add_argument("--template", default=os.path.join(HERE, "dataslate_template.html"))
    a = ap.parse_args()

    folder = a.folder.strip("/")
    t = str(int(time.time() * 1000))
    try:
        listing = json.loads(get("https://api.github.com/repos/%s/contents/%s?ref=%s&t=%s" % (
            a.repo, urllib.parse.quote(folder), urllib.parse.quote(a.branch), t)))
    except urllib.error.HTTPError as e:
        if e.code == 404:
            listing = []  # folder empty or not created yet
        else:
            sys.exit("Could not list %s/%s: HTTP %s" % (a.repo, folder, e.code))
    if not isinstance(listing, list):
        sys.exit("%s is not a folder" % folder)

    entries = []
    for item in sorted(listing, key=lambda x: x["name"]):
        m = re.fullmatch(r"(\d{3,})\.txt", item["name"])
        if item.get("type") != "file" or not m:
            continue
        text = get("https://raw.githubusercontent.com/%s/%s/%s/%s?t=%s" % (
            a.repo, urllib.parse.quote(a.branch), urllib.parse.quote(folder), urllib.parse.quote(item["name"]), t))
        title = text.lstrip("\ufeff").splitlines()[0].strip() if text.strip() else ""
        entries.append((m.group(1), title))

    tpl = open(a.template, encoding="utf-8").read()
    s, e = tpl.index("/* ====="), tpl.index("CONFIG: END")
    block = tpl[s:e]
    for key, val in (("{{NAME}}", a.name), ("{{OWNER}}", a.owner), ("{{REPO}}", a.repo),
                     ("{{BRANCH}}", a.branch), ("{{FOLDER}}", folder)):
        if key not in block:
            sys.exit("template CONFIG is missing " + key)
        block = block.replace(key, js(val)[1:-1])
    if "/*ENTRIES*/" not in block:
        sys.exit("template CONFIG is missing /*ENTRIES*/")
    block = block.replace("/*ENTRIES*/\n", "".join("  {num: %s, title: %s},\n" % (js(n), js(tt)) for n, tt in entries))
    out = tpl[:s] + block + tpl[e:]
    if "{{" in out.split("CONFIG: END")[0]:
        sys.exit("unfilled placeholder left in CONFIG")
    with open(a.out, "w", encoding="utf-8") as f:
        f.write(out)
    print("wrote %s with %d entr%s" % (a.out, len(entries), "y" if len(entries) == 1 else "ies"))

if __name__ == "__main__":
    main()
