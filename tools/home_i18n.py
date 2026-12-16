"""Translations of the home page (docs/index.html), read from home_i18n.txt.

home_i18n.txt holds blocks of three lines separated by a blank line: the English text exactly as
it is in docs/index.html (everything between two tags, inline tags included, or a whole alt /
aria-label / content value, or a JSON-LD string), then Spanish, then Portuguese. Lines that
start with # are comments. Texts that are the same in every language need no block.
"""
import pathlib

COLUMNS = ("en", "es", "pt")


def _load():
    rows, block = [], []
    text = (pathlib.Path(__file__).with_name("home_i18n.txt")).read_text()
    for n, line in enumerate(text.split("\n") + [""], start=1):
        if line.startswith("#"):
            continue
        if line.strip():
            block.append(line)
            continue
        if block:
            if len(block) != len(COLUMNS):
                raise SystemExit("home_i18n.txt: the block ending at line %d has %d lines, expected %d" % (n - 1, len(block), len(COLUMNS)))
            rows.append(tuple(block))
            block = []
    return rows


HOME = _load()
