"""Cross-references for a segment: which other texts cite or comment on it.

TorahLM's links endpoint does not answer scripts, so this reads Sefaria's public
links API with `with_text=0`: refs and titles only, never a translation. Each
answer is trimmed to the fields below and cached under .cache/links/.

bucket() sorts a link into the groups the coverage and upgrade reports use. A
commentary or code is filed by the year Sefaria gives: before RISHONIM_BEFORE with
the Rishonim, Geonim included (Halakhot Gedolot, Rabbeinu Gershom, Rav Nissim
Gaon), and up to ACHARONIM_BEFORE with the Acharonim; later works are modern and
left out. An undated one is filed only when its title is known (RISHON_TITLES,
ACHARON_TITLES); undated_dropped() lists the rest so a report can say what it left out.
"""
import json
import re
import time
import urllib.parse
import urllib.request
from functools import cache

from text import CACHE, TIMEOUT, TRACTATES, USER_AGENT, loc_key, write_atomic

API = "https://www.sefaria.org/api/links/"
CACHE_DIR = CACHE / "links"
FIELDS = ("ref", "anchorRef", "category", "index_title", "compDate")
PAUSE = 0.3  # seconds between uncached requests, to stay polite to the API
RISHONIM_BEFORE = 1500  # a commentary or code written before this year is filed with the Rishonim, Geonim included
ACHARONIM_BEFORE = 1900  # later than this is modern, left out of every bucket
# Undated works known by name, matched on the whole collective title or before ' on '. A dated link is filed by its
# date instead (Rosh David is an Acharon). Only these Tosafot are Rishonim: an unknown 'Tosafot X' is not assumed one.
RISHON_TITLES = re.compile(
    r"^(?:(?:Chidushei|Chiddushei|Hilkhot) )?(?:Ha)?(?:Rashi|Ramban|Rashba|Ritva|Ran|Rosh|Rif|Meiri|Rabbeinu Chananel"
    r"|Ra'?avad|Ra'ah|Tosafot(?: (?:HaRosh|HaRid|Rid|Yeshanim|Rabbeinu Peretz|Ri HaZaken|Shantz|Tukh))?"
    r"|Sefer HaMakhria|Leket Yosher|Shibbolei HaLeket|Piskei Recanati)(?: on |$)")
ACHARON_TITLES = re.compile(
    r"^(?:Lechem Mishneh|Yam shel Shelomoh|Gevurat Ari|Mareh HaPanim|Sheyarei Korban|Korban HaEdah|Penei Moshe"
    r"|Sirilio|Arukh LaNer|Chiddushei HaRadal|Peri Megadim|Tziyyun LeNefesh Chayyah|Megalleh Amukkot"
    r"|Noam Yerushalmi|Ahavat Chesed)(?: on |$)")
COMMENTARY = {"Commentary", "Quoting Commentary"}
HALAKHAH = {"Halakhah"}  # Tur, SMaG, Or Zarua... (Tanakh, Mishnah, Responsa, Reference and the like are never filed)
FILED = COMMENTARY | HALAKHAH  # the categories filed by date or title
BUCKETS = ("bavli_parallels", "tosafot", "rishonim", "rambam", "shulchan_arukh", "acharonim")
RANGE = re.compile(r"^(.+) ([\w:]+)-([\w:]+)$")  # 'Gittin 25a:14-15' (end relative to the start), 'Gittin 25a:15-25b:1'


def collective_title(row):
    """The English collective title of a commentary ('Rashba'), required on every link."""
    title = (row.get("collectiveTitle") or {}).get("en")
    if not title:
        raise ValueError(f"link {row.get('ref')} (on {row.get('anchorRef')}) has no collectiveTitle")
    return title


def download(ref):
    """Sefaria's links for `ref`, trimmed to FIELDS plus `title` (the commentary's collective title)."""
    url = API + urllib.parse.quote(ref) + "?with_text=0"
    request = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(request, timeout=TIMEOUT) as response:
        rows = json.loads(response.read())
    if not isinstance(rows, list):
        raise ValueError(f"expected a list of links from {url}, got {str(rows)[:200]}")
    time.sleep(PAUSE)
    trimmed = [{k: r.get(k) for k in FIELDS} | {"title": collective_title(r)} for r in rows]
    return json.dumps(trimmed, ensure_ascii=False, indent=1).encode()


def cache_path(ref):
    """.cache/links/<book>/<daf or chapter>/<segment>.json, like text.py's <book>/<daf> layout (no ':' in names)."""
    book, loc = ref.rsplit(" ", 1)
    *parents, last = loc.split(":")
    return CACHE_DIR.joinpath(book, *parents, f"{last}.json")


@cache
def segment_links(ref):
    """[{ref, anchorRef, category, index_title, compDate, title}] for one segment ref, cached."""
    path = cache_path(ref)
    if not path.exists():
        write_atomic(path, download(ref))
    return json.loads(path.read_text())


def year(link):
    """The year Sefaria gives for when the work was written, or None."""
    return link["compDate"][0] if link.get("compDate") else None


def filed_by(link, after, before, titles):
    """A commentary or code written in [after, before), or undated with a title in `titles`."""
    if link["category"] not in FILED:
        return False
    y = year(link)
    return after <= y < before if y is not None else bool(titles.match(link["title"]))


def rishon(link):
    """A commentary or code written before RISHONIM_BEFORE (Geonim included), or undated by a known Rishon."""
    return filed_by(link, float("-inf"), RISHONIM_BEFORE, RISHON_TITLES)


def acharon(link):
    """A commentary or code written from RISHONIM_BEFORE up to ACHARONIM_BEFORE, or undated by a known Acharon."""
    return filed_by(link, RISHONIM_BEFORE, ACHARONIM_BEFORE, ACHARON_TITLES)


def bucket(link):
    """Which report group a link belongs to, or None for one no report lists (Tanakh, Mishnah, Midrash, responsa,
    reference works, essays, modern works). Tosafot Yom Tov and the like are filed by date, with the Acharonim."""
    title, halakhah = link.get("index_title") or "", link["category"] in HALAKHAH
    if link["category"] == "Talmud" and title in TRACTATES:
        return "bavli_parallels"
    if halakhah and title.startswith("Mishneh Torah, "):
        return "rambam"
    if halakhah and title.startswith("Shulchan Arukh, "):
        return "shulchan_arukh"
    if rishon(link):
        return "tosafot" if title.startswith("Tosafot") else "rishonim"
    return "acharonim" if acharon(link) else None


def bounds(ref):
    """(book, first, last) place keys of a ref or range: 'Yoma 55b:6-56b:1' -> ('Yoma', (111, 6), (113, 1)); a range
    end gives only the parts that change ('Gittin 25a:14-15'); a ref is its own first and last ('Eruvin 37b')."""
    run = RANGE.match(ref)
    book, start, end = run.groups() if run else (*ref.rsplit(" ", 1), None)
    first = start.split(":")
    last = first[:len(first) - len(end.split(":"))] + end.split(":") if end else first
    return book, loc_key(":".join(first)), loc_key(":".join(last))


def covers(ref, cited):
    """Does the hit `ref` (a segment, a range, or a whole amud or chapter) take in the segment `cited`?"""
    book, first, last = bounds(ref)
    cited_book, at, _ = bounds(cited)
    return book == cited_book and first <= at[:len(first)] and at[:len(last)] <= last


def undated_dropped(ref):
    """Undated commentaries and codes on `ref` that no bucket takes: titles the report cannot place by name."""
    return [l for l in segment_links(ref) if l["category"] in FILED and year(l) is None and bucket(l) is None]


def bucketed_links(ref, buckets=BUCKETS):
    """(bucket, link) for each link of `ref` that falls in one of `buckets`."""
    return [(b, l) for l in segment_links(ref) if (b := bucket(l)) in buckets]
