"""Find quotes that give the Rema's words as the Shulchan Arukh's, or the reverse.

Usage: python3 tools/check_glosses.py [docs/data/<principle> ...]   (default: every principle; exit 1 on any hit)

The text server that the other tools read drops the small type that marks the
Rema's glosses, and some glosses have no הגה before them. So this reads each
quoted seif from Sefaria's API, which keeps the small type, and looks at which
letters of the quote stand inside it. Texts are cached in `.cache/`.

It judges only position rows of `shulchan_arukh` and `rema` in their own words
(`according_to` self). A gloss that only explains a word, (פי' ...), is not
counted. Sefaria's marking is not perfect: a gloss after הגה may lack the small
type (Choshen Mishpat 211:7; `audit_claims.py` flags those), and some have no
mark at all (Yoreh De'ah 234:71). Read the seif before changing a row.
"""
import json
import re
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

from mapdata import load_principle, principle_dirs
from text import CACHE, PAUSE, TIMEOUT, USER_AGENT, write_atomic

API = "https://www.sefaria.org/api/v3/texts/"
SEIF = re.compile(r"(Shulchan Arukh, \D+) (\d+):(\d+)")
SMALL = re.compile(r"<small>(.*?)</small>", re.S)
EXPLAINS = re.compile(r"\(פי'[^)]*\)")
NOT_LETTER = re.compile(r"[^א-ת]")
JUDGED = {"shulchan_arukh": "a gloss", "rema": "the main text"}  # whose row: what its quote must not come from


def letters(text):
    return NOT_LETTER.sub("", re.sub(r"<[^>]*>", "", text))


def marked_letters(seif):
    """(letters, flags): the seif's Hebrew letters, and for each whether it stands in small type."""
    parts = SMALL.split(EXPLAINS.sub("", seif))  # odd parts are the small type
    pieces = [(letters(part), bool(i % 2)) for i, part in enumerate(parts)]
    return "".join(p for p, _ in pieces), [small for p, small in pieces for _ in p]


def misplaced(seif, quote, authority):
    """How many letters of `quote` stand in the other author's words; None if the quote is not in the seif."""
    whole, small = marked_letters(seif)
    wanted = letters(EXPLAINS.sub("", quote))
    start = whole.find(wanted)
    if start < 0 or not wanted:
        return None
    flags = small[start:start + len(wanted)]
    return flags.count(authority == "shulchan_arukh")


def siman(book, number):
    """Sefaria's Hebrew of one siman, a list of seifim with their markup."""
    path = CACHE / "sefaria" / book / f"{number}.json"
    if not path.exists():
        url = API + urllib.parse.quote(f"{book} {number}".replace(" ", "_")) + "?version=hebrew"
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": USER_AGENT}), timeout=TIMEOUT) as r:
            text = json.loads(r.read())["versions"][0]["text"]
        write_atomic(path, json.dumps(text, ensure_ascii=False).encode())
        time.sleep(PAUSE)
    return json.loads(path.read_text())


def own_words(positions):
    """(row, ref match) for every seif cited by a row of the Shulchan Arukh or the Rema in his own words."""
    return [(row, m) for row in positions if row["authority"] in JUDGED and row.get("according_to") == "self"
            for ref in row["refs"] if (m := SEIF.fullmatch(ref))]


def findings(positions, get_siman=siman):
    """[(row, ref, letters misplaced)], and how many quotes were found in their seif."""
    hits, checked = [], 0
    for row, ref in own_words(positions):
        seif = get_siman(ref[1], ref[2])[int(ref[3]) - 1]
        count = misplaced(seif, row["quote_he"], row["authority"])
        checked += count is not None
        if count:
            hits.append((row, ref[0], count))
    return hits, checked


def main(dirs):
    total = bad = 0
    for d in dirs:
        hits, checked = findings(load_principle(d)["positions"])
        total, bad = total + checked, bad + len(hits)
        for row, ref, count in hits:
            print(f"{d.name}: {row['id']} ({row['authority']}) quotes {JUDGED[row['authority']]}, "
                  f"{count} letters: {ref}: {row['quote_he']}")
    print(f"{total} quotes checked, {bad} to read")
    return bool(bad)


if __name__ == "__main__":
    sys.exit(main([Path(a) for a in sys.argv[1:]] or principle_dirs()))
