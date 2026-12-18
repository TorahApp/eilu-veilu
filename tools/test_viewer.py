"""The viewer's inline script parses: a syntax error there blanks every tab, and no other test loads the page.

Run from repo root: python3 -m unittest discover -s tools -p 'test_viewer.py'
"""
import re
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

from mapdata import DATA

VIEWER = DATA.parent / "index.html"


def inline_scripts(html):
    """The bodies of the page's <script> elements that have no src."""
    return re.findall(r"<script>(.*?)</script>", html, flags=re.S)


@unittest.skipUnless(shutil.which("node"), "node is not installed")
class InlineScript(unittest.TestCase):
    def test_inline_script_parses(self):
        scripts = inline_scripts(VIEWER.read_text())
        self.assertTrue(scripts)
        with tempfile.TemporaryDirectory() as tmp:
            for i, body in enumerate(scripts):
                path = Path(tmp) / f"inline{i}.js"
                path.write_text(body)
                out = subprocess.run(["node", "--check", str(path)], capture_output=True, text=True)
                self.assertEqual(out.returncode, 0, out.stderr)


if __name__ == "__main__":
    unittest.main()
