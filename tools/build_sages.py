"""Write docs/data/sages.json: registry details for every `sage` slug the maps use.

Usage: python3 tools/build_sages.py
Source: the sage registry in Shaun Regenbaum's talmud.dev project, which is
built from Sefaria's person topics. The file is read at the branch's current
commit, and that commit is recorded in `source`. Only the fields the viewer
shows are kept; a missing name fails the run.
"""
import json
import urllib.request
from pathlib import Path

REPO = "Shaun-Regenbaum/talmud"
BRANCH = "staging"
PATH = "packages/talmud/src/lib/data/rabbi-places.json"
USER_AGENT = "eilu-veilu (+https://github.com/TorahApp/eilu-veilu)"
TIMEOUT = 30
DOCS = Path(__file__).resolve().parent.parent / "docs" / "data"
REQUIRED = {"canonical": "name", "canonicalHe": "he"}
OPTIONAL = {"generation": "generation", "region": "region", "places": "places"}


def get_json(url):
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
        return json.load(response)


def used_slugs():
    maps = DOCS.glob("*/map.json")
    return sorted({a["sage"] for m in maps for a in json.loads(m.read_text())["authorities"] if a.get("sage")})


def head_commit():
    return get_json(f"https://api.github.com/repos/{REPO}/commits/{BRANCH}")["sha"]


def sage_entry(slug, rabbi):
    missing = [old for old in REQUIRED if not rabbi.get(old)]
    if missing:
        raise ValueError(f"sage {slug}: registry entry lacks {missing}")
    entry = {new: rabbi[old] for old, new in REQUIRED.items()}
    return entry | {new: rabbi.get(old) for old, new in OPTIONAL.items()}


def main():
    commit = head_commit()
    url = f"https://raw.githubusercontent.com/{REPO}/{commit}/{PATH}"
    rabbis = get_json(url)["rabbis"]
    sages = {s: sage_entry(s, rabbis[s]) for s in used_slugs()}
    out = {"source": {"repo": REPO, "path": PATH, "commit": commit, "url": url}, "sages": sages}
    (DOCS / "sages.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n")
    print(f"{len(sages)} sages at {commit[:12]}")


if __name__ == "__main__":
    main()
