"""Scan the repo's files for things that must not reach a public repo.

Usage: python3 tools/privacy_check.py   (exit 1 on any hit)
It reads the working-tree contents of every tracked or not-ignored file, not
the staged blobs, so run it on the tree you are about to commit. This is the
automated half of the privacy review in AGENTS.md; a person or agent still
reads the diff, commit messages and PR text.

Names that must stay out of the repo can't be listed in it, so extra patterns
(one regex per line) are read from `.privacy_patterns`, which is gitignored.
Lines in this file that define patterns carry PATTERN_MARK and are not scanned.

Binary files (a NUL byte in the first 8 KB, git's own test) are not scanned as
text, since compressed bytes match the patterns by chance. Only a PNG's text
chunks (tEXt, iTXt, zTXt: where tools write paths, usernames and software
names) are scanned; any other binary file is listed so a person looks at it.
"""
import re
import struct
import subprocess
import sys
import zlib
from pathlib import Path

PATTERN_MARK = "privacy-check: pattern"
SELF = "tools/privacy_check.py"
ROOT = Path(__file__).resolve().parent.parent
LOCAL_PATTERNS = ROOT / ".privacy_patterns"
PATTERNS = {
    "absolute home path": re.compile(r"/home/\w+|/Users/\w+|(?<![\w.])~/\w"),  # privacy-check: pattern
    "email address": re.compile(r"[\w.+-]+@(?!users\.noreply\.github\.com)[\w-]+\.[\w.]+"),  # privacy-check: pattern
    "IP address or localhost port": re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b|localhost:\d+"),  # privacy-check: pattern
    "credential-looking string": re.compile(  # privacy-check: pattern
        r"(?i)(api[_-]?key|secret|token|password)\s*[:=]\s*\S+|gh[pousr]_\w{20,}|sk-\w{20,}"),  # privacy-check: pattern
}


def local_patterns():
    if not LOCAL_PATTERNS.exists():
        return {}
    lines = [l.strip() for l in LOCAL_PATTERNS.read_text().splitlines()]
    return {f"local pattern {l}": re.compile(l) for l in lines if l and not l.startswith("#")}


def repo_files():
    out = subprocess.run(["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
                         capture_output=True, text=True, check=True, cwd=ROOT).stdout
    return [f for f in out.split("\0") if f and (ROOT / f).is_file()]


PNG_TEXT_CHUNKS = {b"tEXt", b"iTXt", b"zTXt"}


def is_binary(path):
    return b"\0" in (ROOT / path).read_bytes()[:8192]


def png_chunks(data):
    pos = 8
    while pos + 8 <= len(data):
        length, kind = struct.unpack(">I4s", data[pos:pos + 8])
        yield kind, data[pos + 8:pos + 8 + length]
        pos += 12 + length


def chunk_text(kind, body):
    if kind != b"zTXt":
        return body
    keyword, rest = body.split(b"\0", 1)
    return keyword + b" " + zlib.decompress(rest[1:])


def png_text(data):
    texts = [chunk_text(k, b) for k, b in png_chunks(data) if k in PNG_TEXT_CHUNKS]
    return "\n".join(t.replace(b"\0", b" ").decode("latin-1") for t in texts)


def file_text(path):
    data = (ROOT / path).read_bytes()
    if not is_binary(path):
        return data.decode(errors="ignore")
    return png_text(data) if path.endswith(".png") else ""


def scanned_lines(path):
    lines = enumerate(file_text(path).splitlines(), 1)
    return [(n, l) for n, l in lines if not (path == SELF and PATTERN_MARK in l)]


def scan(path, patterns):
    for lineno, line in scanned_lines(path):
        for name, pattern in patterns.items():
            if pattern.search(line):
                yield f"{path}:{lineno}: {name}: {line.strip()[:120]}"


if __name__ == "__main__":
    patterns = PATTERNS | local_patterns()
    files = repo_files()
    hits = [h for f in files for h in scan(f, patterns)]
    unscanned = [f for f in files if is_binary(f) and not f.endswith(".png")]
    for f in unscanned:
        print(f"not scanned (binary, check by hand): {f}")
    print("\n".join(hits) or f"OK: no private-looking strings ({len(patterns)} patterns)")
    sys.exit(1 if hits else 0)
