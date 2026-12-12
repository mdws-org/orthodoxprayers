#!/usr/bin/env python3
"""Write the link preview tags into the head of every page.

A shared link shows the image and text its Open Graph and Twitter card tags
name. Every page gets the same image (CARD) and its own title, description
and address, each read from what the page already says: the <h1>, the meta
description and the canonical link. The tags go directly after the <title>
line. A page that already has them gets them rewritten, so running this twice
changes nothing.

No dependencies; run from anywhere:
    python3 scripts/add_card_tags.py
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from check_precache import ROOT, page_routes  # noqa: E402

CARD = "https://orthodoxprayers.net/card-1.png"
CARD_ALT = "The title Orthodox Prayers under a red cross set between two rules, with the line: Morning, Evening, Psalter."
TAG = re.compile(r'<meta (property="og:|name="twitter:)')


def is_card_tag(line):
    return bool(TAG.search(line))


def one(pattern, text, page):
    found = re.findall(pattern, text)
    assert len(found) == 1, f"{page}: expected one match for {pattern}, found {len(found)}"
    return found[0]


def card_tags(text, page):
    title = one(r"<h1[^>]*>(.*?)</h1>", text, page)
    assert "<" not in title and '"' not in title, f"{page}: the <h1> holds markup or a quote"
    description = one(r'<meta name="description" content="([^"]*)" />', text, page)
    url = one(r'<link rel="canonical" href="([^"]*)" />', text, page)
    return [
        '<meta property="og:type" content="website" />',
        '<meta property="og:site_name" content="Orthodox Prayers" />',
        f'<meta property="og:title" content="{title}" />',
        f'<meta property="og:description" content="{description}" />',
        f'<meta property="og:url" content="{url}" />',
        f'<meta property="og:image" content="{CARD}" />',
        '<meta property="og:image:width" content="2400" />',
        '<meta property="og:image:height" content="1260" />',
        f'<meta property="og:image:alt" content="{CARD_ALT}" />',
        '<meta name="twitter:card" content="summary_large_image" />',
        f'<meta name="twitter:image" content="{CARD}" />',
    ]


def with_card_tags(text, page):
    lines = [l for l in text.split("\n") if not is_card_tag(l)]
    at = [i for i, l in enumerate(lines) if "<title>" in l]
    assert len(at) == 1, f"{page}: expected one <title> line"
    indent = lines[at[0]][: len(lines[at[0]]) - len(lines[at[0]].lstrip())]
    lines[at[0] + 1 : at[0] + 1] = [indent + tag for tag in card_tags(text, page)]
    return "\n".join(lines)


def main():
    for route in page_routes():
        page = ROOT / route[1:] / "index.html"
        text = page.read_text()
        new = with_card_tags(text, page.relative_to(ROOT))
        if new != text:
            page.write_text(new)
            print(route)


if __name__ == "__main__":
    main()
