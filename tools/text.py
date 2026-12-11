"""Read segments (Hebrew/Aramaic only, no nikud or markup) of the Bavli, and of any other book the API lays out
by daf or chapter (the codes and their commentaries).

By default the text comes from the public TorahLM API (torahlm.org) and is
cached under .cache/. Set BAVLI_DATA_DIR to a local folder in the same per-daf
JSON layout (<Tractate>/r/<daf>.json) to read from disk instead. There, a
missing tractate is an error and a missing daf is simply absent. That folder holds
only the Bavli: with BAVLI_DATA_DIR set, a ref to any other book (a code or a
commentary) raises FileNotFoundError, so the codes checks need the API.
"""
import json
import os
import re
import urllib.parse
import urllib.request
from functools import cache
from pathlib import Path

API = "https://torahlm.org/json/book/"
USER_AGENT = "eilu-veilu (+https://github.com/TorahApp/eilu-veilu)"
TIMEOUT = 30
CACHE = Path(__file__).resolve().parent.parent / ".cache"
TRACTATES = [
    "Berakhot", "Shabbat", "Eruvin", "Pesachim", "Yoma", "Sukkah", "Beitzah",
    "Rosh Hashanah", "Taanit", "Megillah", "Moed Katan", "Chagigah", "Yevamot",
    "Ketubot", "Nedarim", "Nazir", "Sotah", "Gittin", "Kiddushin", "Bava Kamma",
    "Bava Metzia", "Bava Batra", "Sanhedrin", "Makkot", "Shevuot",
    "Avodah Zarah", "Horayot", "Zevachim", "Menachot", "Chullin", "Bekhorot",
    "Arakhin", "Temurah", "Keritot", "Meilah", "Tamid", "Niddah",
]
NIKUD = re.compile(r"[֑-ׇ]")
MARKUP = re.compile(r"<[^>]+>|\*\*")


AMUD = re.compile(r"(\d+)([ab])")


def loc_key(loc):
    """A place as numbers, for ordering: '25b:3' -> (51, 3) (an amud counts two per daf), '9:19:1' -> (9, 19, 1)."""
    return tuple(int(a[1]) * 2 + (a[2] == "b") if (a := AMUD.fullmatch(part)) else int(part) for part in loc.split(":"))


def plain(text):
    return MARKUP.sub("", NIKUD.sub("", text))


def local_dir():
    return Path(os.environ["BAVLI_DATA_DIR"]) if "BAVLI_DATA_DIR" in os.environ else None


def local_tractate_dir(tractate):
    """<BAVLI_DATA_DIR>/<tractate>/r, which must exist and hold daf files."""
    path = local_dir() / tractate / "r"
    if not any(path.glob("*.json")):
        raise FileNotFoundError(f"no daf files for {tractate} in {path}")
    return path


def download(path):
    """The API's JSON for `path`, parsed and checked before anything is cached."""
    url = API + urllib.parse.quote(path) + "?lang=he"
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
        body = response.read()
    if "data" not in json.loads(body):
        raise ValueError(f"no 'data' in the response for {url}")
    return body


def write_atomic(path, body):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_bytes(body)
    os.replace(tmp, path)


def fetch_json(path, cache_file):
    if not cache_file.exists():
        write_atomic(cache_file, download(path))
    return json.loads(cache_file.read_text())["data"]


def dafs(tractate):
    if local_dir():
        names = local_tractate_dir(tractate).glob("*.json")
        return sorted((p.stem for p in names), key=lambda d: (int(d[:-1]), d[-1]))
    toc = fetch_json(tractate, CACHE / tractate / "toc.json")["toc"]
    return [ref for section in toc for ref in section["refs"]]


@cache
def daf_segments(tractate, daf):
    """{'37b:11': hebrew, ...} for one amud."""
    if local_dir():
        path = local_tractate_dir(tractate) / f"{daf}.json"
        raw = json.loads(path.read_text())["segments"] if path.exists() else {}
        return {loc: plain(" ".join(filter(None, s.get("he", [])))) for loc, s in raw.items()}
    data = fetch_json(f"{tractate}/r/{daf}", CACHE / tractate / f"{daf}.json")
    return {s["ref"]: plain(" ".join(filter(None, s.get("he", [])))) for s in data["segments"]}


def parent_segments(ref):
    """(book, loc, {loc: hebrew}) for the amud or chapter holding `ref` ('Beitzah 37b:11', 'Shulchan Arukh, ... 209:4')."""
    book, loc = ref.rsplit(" ", 1)
    return book, loc, daf_segments(book, loc.split(":")[0])


def segment_hebrew(ref):
    """Hebrew of 'Beitzah 37b:11' (or any segment ref), or None if the ref doesn't exist."""
    _, loc, segments = parent_segments(ref)
    return segments.get(loc)


def segment_window(ref, before=1, after=3):
    """[(ref, hebrew)] for `ref` and up to `before`/`after` neighbours on the same amud or chapter."""
    book, loc, segments = parent_segments(ref)
    locs = list(segments)
    i = locs.index(loc)
    return [(f"{book} {k}", segments[k]) for k in locs[max(0, i - before):i + after + 1]]
