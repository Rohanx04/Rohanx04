#!/usr/bin/env python3
"""Rebuild assets/languages.svg from every repository the token can see.

Counts the primary language of each repository owned by the profile user
(forks and archived repositories left out) and draws the same card the
README has always used. Needs a token that can list private repositories:
a classic PAT with the `repo` scope, passed as GH_TOKEN.

    GH_TOKEN=... python3 scripts/languages.py
"""
import collections
import datetime
import json
import os
import sys
import urllib.request
from xml.sax.saxutils import escape

USER = os.environ.get("PROFILE_USER", "Rohanx04")
OUT = os.path.join(os.path.dirname(__file__), "..", "assets", "languages.svg")
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
LIMIT = 9

# GitHub linguist colours for the languages this profile is likely to show.
COLOURS = {
    "HTML": "#e34c26", "JavaScript": "#f1e05a", "Python": "#3572A5",
    "TypeScript": "#3178c6", "Kotlin": "#A97BFF", "Swift": "#F05138",
    "PHP": "#4F5D95", "Rust": "#dea584", "Batchfile": "#C1F12E",
    "CSS": "#563d7c", "Go": "#00ADD8", "Java": "#b07219", "C": "#555555",
    "C++": "#f34b7d", "C#": "#178600", "Shell": "#89e051", "Dart": "#00B4AB",
    "Vue": "#41b883", "Svelte": "#ff3e00", "Lua": "#000080", "Ruby": "#701516",
}


def repos(token):
    page, found = 1, []
    while True:
        req = urllib.request.Request(
            f"https://api.github.com/user/repos?affiliation=owner&per_page=100&page={page}",
            headers={"Authorization": f"Bearer {token}",
                     "Accept": "application/vnd.github+json",
                     "User-Agent": "profile-languages-card"})
        with urllib.request.urlopen(req, timeout=30) as r:
            batch = json.load(r)
        if not batch:
            return found
        found += [x for x in batch
                  if x["owner"]["login"].lower() == USER.lower()
                  and not x["fork"] and not x["archived"]]
        page += 1


def card(counts, total):
    rows = counts.most_common(LIMIT)
    height = 84 + 28 * len(rows) + 16
    peak = rows[0][1]
    month = datetime.date.today().strftime("%B %Y")
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 {height}" width="900" height="{height}" role="img" aria-label="Repositories by primary language">',
        f'  <defs><clipPath id="lc"><rect width="900" height="{height}" rx="14"/></clipPath></defs>',
        '  <g clip-path="url(#lc)">',
        f'    <rect width="900" height="{height}" fill="#0f2027"/>',
        f'    <rect x="0" y="0" width="4" height="{height}" fill="#00c2ff"/>',
        f'    <text x="30" y="36" font-family="{MONO}" font-size="16" font-weight="700" fill="#ffffff">Repositories by primary language</text>',
        f'    <text x="30" y="57" font-family="{MONO}" font-size="11.5" fill="#5d7a88">across {total} repositories &#183; updated {month}</text>',
    ]
    for i, (lang, n) in enumerate(rows):
        y = 78 + 28 * i
        w = max(8, round(520 * n / peak))
        colour = COLOURS.get(lang, "#7f96a3")
        label = f"{n} repo{'s' if n != 1 else ''} &#183; {100 * n / total:.1f}%"
        out += [
            "  <g>",
            f'    <text x="30" y="{y + 13}" font-family="{MONO}" font-size="13" fill="#c9d6de">{escape(lang)}</text>',
            f'    <rect x="150" y="{y}" width="520" height="17" rx="4" fill="#16323c"/>',
            f'    <rect x="150" y="{y}" width="{w}" height="17" rx="4" fill="{colour}">',
            f'      <animate attributeName="width" from="0" to="{w}" dur="1.1s" begin="{0.08 * i:.2f}s" fill="freeze"/>',
            "    </rect>",
            f'    <text x="686" y="{y + 13}" font-family="{MONO}" font-size="12" fill="#7f96a3">{label}</text>',
            "  </g>",
        ]
    out += ["  </g>", "</svg>", ""]
    return "\n".join(out)


def main():
    token = os.environ.get("GH_TOKEN")
    if not token:
        sys.exit("GH_TOKEN is not set; nothing to do.")
    found = repos(token)
    counts = collections.Counter(r["language"] for r in found if r["language"])
    if not counts:
        sys.exit("No repositories with a language were found; leaving the card as it is.")
    with open(OUT, "w") as f:
        f.write(card(counts, sum(counts.values())))
    print(f"{len(found)} repositories, {len(counts)} languages")


if __name__ == "__main__":
    main()
