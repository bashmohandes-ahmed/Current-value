#!/usr/bin/env python3
"""Static checks for index.html: structure, accessibility hooks and palette.

Run from the repository root:  python3 tests/validate.py
Exits non-zero and prints every failure it finds.
"""
import pathlib
import re
import sys

html = pathlib.Path(__file__).resolve().parent.parent.joinpath("index.html").read_text(encoding="utf-8")
failures = []

def check(condition, message):
    if not condition:
        failures.append(message)

check(html.lstrip().lower().startswith("<!doctype html>"), "missing <!DOCTYPE html>")
check(re.search(r"<title>.+</title>", html, re.S) is not None, "missing <title>")
check('name="viewport"' in html, "missing responsive viewport meta")
check(len(re.findall(r"<h1[ >]", html)) == 1, "page must have exactly one <h1>")
for needle in ['id="amount"', 'id="ratesTable"', 'function convert()', 'aria-live="polite"', 'for="amount"', 'name="viewport"']:
    check(needle in html, f"missing expected content: {needle}")
# Palette rule for this project: no blue or white page/card backgrounds.
check(not re.search(r"background(?:-color)?\s*:\s*(#fff\b|#ffffff\b|white\b|#2563eb\b|#0d1b2e\b)", html, re.I),
      "blue/white background found")
for href in re.findall(r'href="([^"]+)"', html):
    check(not href.startswith("http://"), f"insecure link: {href}")

if failures:
    print("Validation failed:")
    for failure in failures:
        print(" -", failure)
    sys.exit(1)
print("index.html validation passed.")
