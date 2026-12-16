#!/usr/bin/env python3
"""Build a dataslate HTML file with separate indexes for notes and people.

  python3 build_dataslate.py --repo OWNER/REPO --folder <campaign>/Dataslate \
      --name "PERSONAL DATASLATE" [--owner NAME] [--id PATH] --out Dataslate_<campaign>.html [--branch main]

Lists the folder through the public GitHub API (no login) and reads lines 1-2
(title, location) of each CC.EE.txt and People-Name.txt. The repo must be public.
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
    ap.add_argument("--id", default=None, help="optional override: ID card .b64 path relative to --folder (default: auto-detect the first ID-* folder)")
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

    def read_header(fname):
        text = get("https://raw.githubusercontent.com/%s/%s/%s/%s?t=%s" % (
            a.repo, urllib.parse.quote(a.branch), urllib.parse.quote(folder), urllib.parse.quote(fname), t))
        lines = text.lstrip("\ufeff").replace("\r\n", "\n").split("\n")
        title = lines[0].strip() if lines else ""
        location = lines[1].strip() if len(lines) > 1 else ""
        return title, location

    entries, people = [], []
    for item in listing:
        if item.get("type") != "file":
            continue
        fname = item["name"]
        if re.fullmatch(r"\d{2,}\.\d{2,}\.txt", fname):
            entries.append((fname[:-4], *read_header(fname)))
            continue
        person = re.fullmatch(r"People-([^/]+)\.txt", fname)
        if person and person.group(1).strip():
            title, location = read_header(fname)
            people.append((fname[:-4], title or person.group(1).replace("-", " "), location))
    entries.sort(key=lambda entry: tuple(map(int, entry[0].split("."))))
    people.sort(key=lambda person: (person[1].casefold(), person[0]))

    def list_dir(path):
        try:
            d = json.loads(get("https://api.github.com/repos/%s/contents/%s?ref=%s&t=%s" % (
                a.repo, urllib.parse.quote(path), urllib.parse.quote(a.branch), t)))
            return d if isinstance(d, list) else []
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return []
            sys.exit("Could not list %s/%s: HTTP %s" % (a.repo, path, e.code))

    if a.id is not None:
        id_path = a.id.strip().lstrip("/")
    else:
        id_path = ""
        id_dirs = sorted(x["name"] for x in listing if isinstance(x, dict) and x.get("type") == "dir" and x["name"].startswith("ID-")) if isinstance(listing, list) else []
        if id_dirs:
            b64s = sorted(x["name"] for x in list_dir(folder + "/" + id_dirs[0]) if x.get("type") == "file" and x["name"].lower().endswith(".b64"))
            if b64s:
                id_path = id_dirs[0] + "/" + b64s[0]

    tpl = open(a.template, encoding="utf-8").read()
    s, e = tpl.index("/* ====="), tpl.index("CONFIG: END")
    block = tpl[s:e]
    for key, val in (("{{NAME}}", a.name), ("{{OWNER}}", a.owner), ("{{REPO}}", a.repo),
                     ("{{BRANCH}}", a.branch), ("{{FOLDER}}", folder), ("{{ID}}", id_path)):
        if key not in block:
            sys.exit("template CONFIG is missing " + key)
        block = block.replace(key, js(val)[1:-1])
    if "/*ENTRIES*/" not in block:
        sys.exit("template CONFIG is missing /*ENTRIES*/")
    if people and "/*PEOPLE*/" not in block:
        sys.exit("template CONFIG is missing /*PEOPLE*/")
    block = block.replace("/*ENTRIES*/\n", "".join("  {num: %s, title: %s, location: %s},\n" % (js(n), js(tt), js(loc)) for n, tt, loc in entries))
    block = block.replace("/*PEOPLE*/\n", "".join("  {stem: %s, title: %s, location: %s},\n" % (js(stem), js(tt), js(loc)) for stem, tt, loc in people))
    out = tpl[:s] + block + tpl[e:]
    if "{{" in out.split("CONFIG: END")[0]:
        sys.exit("unfilled placeholder left in CONFIG")
    with open(a.out, "w", encoding="utf-8") as f:
        f.write(out)
    print("wrote %s with %d notes and %d profiles, ID: %s" % (a.out, len(entries), len(people), id_path or "none"))

if __name__ == "__main__":
    main()
