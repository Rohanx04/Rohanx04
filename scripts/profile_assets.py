"""Draws the hand-made profile SVGs: header, 2026 card and project cards.

Run from the repository root: python3 scripts/profile_assets.py .
Edit the numbers and card text in this file, then run it again.
"""
import os
import sys
import textwrap
from xml.sax.saxutils import escape

ROOT = sys.argv[1]
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
BG0, BG1, BG2 = "#0f2027", "#203a43", "#2c5364"
PANEL, ACC, TXT, MUTED, DIM = "#16323c", "#00c2ff", "#ffffff", "#9fb6c4", "#5d7a88"


def write(path, svg):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w") as f:
        f.write(svg.strip() + "\n")


def t(x, y, s, size=13, fill=TXT, weight="400", anchor="start", extra=""):
    return (f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" {extra}>{escape(s)}</text>')


# --------------------------------------------------------------- header
def header():
    lines = [
        ("$ tachyel ship --everywhere", MUTED, 0.6),
        ("  ✓ web      ✓ desktop", "#4be38a", 1.6),
        ("  ✓ ios      ✓ android", "#4be38a", 2.4),
        ("  ✓ crm      ✓ automation", "#4be38a", 3.2),
        ("→ software that runs itself", ACC, 4.2),
    ]
    term = []
    for i, (s, c, b) in enumerate(lines):
        y = 82 + i * 21
        term.append(
            f'<g opacity="0">{t(578, y, s, 12.5, c, extra='xml:space="preserve"')}'
            f'<animate attributeName="opacity" values="0;0;1;1;0" keyTimes="0;{b/9:.3f};{(b+0.3)/9:.3f};0.93;1" dur="9s" repeatCount="indefinite"/></g>')
    return f'''
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 230" width="900" height="230" role="img" aria-label="Rohan — Systems Engineer, Founder of Tachyel Technologies">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{BG0}"><animate attributeName="stop-color" values="{BG0};#16323c;{BG0}" dur="12s" repeatCount="indefinite"/></stop>
      <stop offset="50%" stop-color="{BG1}"><animate attributeName="stop-color" values="{BG1};{BG2};{BG1}" dur="12s" repeatCount="indefinite"/></stop>
      <stop offset="100%" stop-color="{BG2}"><animate attributeName="stop-color" values="{BG2};#1b4a5a;{BG2}" dur="12s" repeatCount="indefinite"/></stop>
    </linearGradient>
    <linearGradient id="sheen" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="{ACC}" stop-opacity="0"/>
      <stop offset="50%" stop-color="{ACC}" stop-opacity="0.14"/>
      <stop offset="100%" stop-color="{ACC}" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="name" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="100%" stop-color="#7fe3ff"/>
    </linearGradient>
    <pattern id="grid" width="30" height="30" patternUnits="userSpaceOnUse">
      <path d="M30 0H0V30" fill="none" stroke="#7fdbff" stroke-opacity="0.07"/>
    </pattern>
    <clipPath id="clip"><rect width="900" height="230" rx="14"/></clipPath>
  </defs>
  <g clip-path="url(#clip)">
    <rect width="900" height="230" fill="url(#bg)"/>
    <rect width="900" height="230" fill="url(#grid)"/>
    <rect width="300" height="230" fill="url(#sheen)"><animate attributeName="x" values="-300;900" dur="7s" repeatCount="indefinite"/></rect>
    <g fill="{ACC}">
      <circle cx="80" cy="40" r="2.5" opacity="0.5"><animate attributeName="cy" values="40;190;40" dur="14s" repeatCount="indefinite"/></circle>
      <circle cx="520" cy="200" r="1.8" opacity="0.4"><animate attributeName="cy" values="200;40;200" dur="17s" repeatCount="indefinite"/></circle>
      <circle cx="480" cy="30" r="1.5" opacity="0.3"><animate attributeName="opacity" values="0.3;0.8;0.3" dur="4s" repeatCount="indefinite"/></circle>
    </g>

    <rect x="56" y="58" width="4" height="110" rx="2" fill="{ACC}">
      <animate attributeName="height" values="110;50;110" dur="5s" repeatCount="indefinite"/>
      <animate attributeName="y" values="58;88;58" dur="5s" repeatCount="indefinite"/>
    </rect>
    <text x="82" y="96" font-family="{MONO}" font-size="44" font-weight="700" fill="url(#name)" letter-spacing="1.5">Rohan</text>
    {t(82, 128, "SYSTEMS ENGINEER", 17, ACC, extra='letter-spacing="3.2"')}
    {t(82, 152, "Founder · Tachyel Technologies", 13, "#c9d6de")}
    <text x="82" y="180" font-family="{MONO}" font-size="12.5" fill="{MUTED}">automation<tspan fill="#4d6b7a"> · </tspan>backend<tspan fill="#4d6b7a"> · </tspan>desktop<tspan fill="#4d6b7a"> · </tspan>mobile<tspan fill="#4d6b7a"> · </tspan>platforms</text>
    <rect x="82" y="192" width="9" height="15" fill="{ACC}"><animate attributeName="opacity" values="1;1;0;0" dur="1.1s" repeatCount="indefinite"/></rect>

    <!-- terminal panel -->
    <rect x="556" y="34" width="312" height="166" rx="10" fill="#0b171c" fill-opacity="0.72" stroke="{ACC}" stroke-opacity="0.25"/>
    <circle cx="574" cy="50" r="4" fill="#ff5f57"/><circle cx="588" cy="50" r="4" fill="#febc2e"/><circle cx="602" cy="50" r="4" fill="#28c840"/>
    {t(852, 54, "~/tachyel", 11, "#3d5866", anchor="end")}
    {"".join(term)}
    <rect x="0" y="226" width="900" height="4" fill="{ACC}" opacity="0.5"/>
  </g>
</svg>'''


# --------------------------------------------------------------- year card
def wrapped():
    tiles = [
        ("2,464", "commits"),
        ("206", "active days"),
        ("38", "repos touched"),
        ("61", "best day"),
        ("18", "day best streak"),
        ("30", "PRs opened"),
    ]
    months = "JFMAMJJASOND"
    active = [3, 9, 25, 21, 12, 21, 21, 20, 22, 14, 17, 21]
    weight = [9, 20, 52, 33, 21, 41, 42, 32, 45, 29, 34, 55]
    shipped = ["Startup Kingdom iOS + Android", "Salon suite", "Presenter",
               "CSPM Songs", "RailSphere", "Bhavai", "Furnishield iOS", "CodeNotch"]

    out = []
    tw, gap, x0 = 133, 10, 30
    for i, (big, small) in enumerate(tiles):
        x = x0 + i * (tw + gap)
        d = 0.15 * i
        out.append(f'''<g opacity="0"><animate attributeName="opacity" from="0" to="1" begin="{d:.2f}s" dur="0.6s" fill="freeze"/>
      <rect x="{x}" y="78" width="{tw}" height="74" rx="9" fill="{PANEL}"/>
      <rect x="{x}" y="78" width="3" height="74" rx="1.5" fill="{ACC}"/>
      {t(x + 16, 114, big, 24, TXT, "700")}
      {t(x + 16, 136, small, 11.5, MUTED)}</g>''')

    # monthly chart
    cx, cy, ch, bw, bg = 30, 196, 92, 46, 25.5
    peak = max(weight)
    out.append(t(30, 186, "activity by month · number = active days", 11.5, DIM))
    for i, (m, a, w) in enumerate(zip(months, active, weight)):
        h = max(4, round(ch * w / peak))
        x = cx + i * (bw + bg) + 6
        y = cy + 10 + ch - h
        hot = w == peak
        fill = ACC if hot else "#2f6f86"
        out.append(f'''<rect x="{x}" y="{cy + 10 + ch}" width="{bw}" height="0" rx="4" fill="{fill}">
      <animate attributeName="height" from="0" to="{h}" begin="{0.9 + i*0.06:.2f}s" dur="0.7s" fill="freeze"/>
      <animate attributeName="y" from="{cy + 10 + ch}" to="{y}" begin="{0.9 + i*0.06:.2f}s" dur="0.7s" fill="freeze"/></rect>
    {t(x + bw/2, y - 6, str(a), 11, TXT if hot else MUTED, anchor="middle")}
    {t(x + bw/2, cy + ch + 28, m, 11.5, DIM, anchor="middle")}''')

    # shipped chips
    out.append(t(30, 344, "started or shipped this year", 11.5, DIM))
    x, y = 30, 358
    for s in shipped:
        w = len(s) * 7.3 + 22
        if x + w > 870:
            x, y = 30, y + 32
        out.append(f'<rect x="{x}" y="{y}" width="{w:.0f}" height="24" rx="12" fill="{PANEL}" stroke="{ACC}" stroke-opacity="0.35"/>'
                   + t(x + 11, y + 16, s, 12, "#c9d6de"))
        x += w + 8
    height = y + 24 + 26
    return f'''
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 {height}" width="900" height="{height}" role="img" aria-label="2026 year in code: 2,464 commits, 206 active days, 38 repositories touched">
  <defs><clipPath id="wc"><rect width="900" height="{height}" rx="14"/></clipPath>
    <linearGradient id="wbg" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="{BG0}"/><stop offset="100%" stop-color="#132a33"/></linearGradient></defs>
  <g clip-path="url(#wc)">
    <rect width="900" height="{height}" fill="url(#wbg)"/>
    <rect width="4" height="{height}" fill="{ACC}"/>
    {t(30, 40, "2026 · YEAR IN CODE", 18, TXT, "700", extra='letter-spacing="2"')}
    {t(30, 61, "a rolling year of commits across public and private work · Dec 2025 – Dec 2026", 11.5, DIM)}
    {t(870, 40, "wrapped", 12, ACC, anchor="end")}
    {"".join(out)}
  </g>
</svg>'''


# --------------------------------------------------------------- project cards
CARDS = [
    ("startupkingdom", "Startup Kingdom", "iOS + Android", "#4be38a",
     "Members' app for startupkingdom.net: founders show what they've built, investors swipe and invite them for coffee, freelancers find work.",
     ["Swift", "SwiftUI", "Kotlin", "Compose"]),
    ("salon", "Salon Suite", "white-label SaaS", "#4be38a",
     "Offline-first salon & spa management for Indian salons: desktop app, phone companion, booking pages, GST billing, loyalty and payroll.",
     ["TypeScript", "Rust", "Tauri", "PostgreSQL"]),
    ("presenter", "Presenter", "desktop", "#4be38a",
     "One app to run a church service: songs, scripture and media on room and stage screens, stream scenes, recording and phone control.",
     ["TypeScript", "Node.js", "FFmpeg", "6 languages"]),
    ("codenotch", "CodeNotch", "open source · MIT", ACC,
     "Always-on-top Windows HUD for AI coding assistants: usage limits, reset times, and which agent is waiting for your approval.",
     ["Rust", "Tauri v2", "React"]),
    ("railsphere", "RailSphere", "platform", "#febc2e",
     "Indian Railways intelligence at zero API cost: offline timetables, live train tracking on an OpenStreetMap map, railfan gallery.",
     ["Next.js", "FastAPI", "Redis", "PostgreSQL"]),
    ("cspm-songs", "CSPM Songs", "Android", "#4be38a",
     "Telugu devotional songbook and player: 45 songs with offline lyrics, transliteration, playlists and lock-screen playback.",
     ["Kotlin", "Compose", "Media3", "Cloudflare R2"]),
    ("furnishield", "Furnishield", "web + iOS", "#4be38a",
     "Storefront, CRM and accounts portal, plus an iPhone and iPad app for managers and supervisors in the field.",
     ["PHP", "MySQL", "JavaScript", "Capacitor"]),
    ("bhavai", "Bhavai", "storefront", "#4be38a",
     "Couture storefront and atelier workspace: pieces, orders, bookings, clients, promo codes and fabric inventory.",
     ["Next.js", "TypeScript", "Tailwind", "MySQL"]),
]


def card(name, tag, dot, desc, chips):
    W, H = 440, 172
    lines = textwrap.wrap(desc, 52)[:3]
    body = "".join(t(24, 76 + i * 19, ln, 12, MUTED) for i, ln in enumerate(lines))
    x, cs = 24, []
    for c in chips:
        w = len(c) * 6.9 + 18
        cs.append(f'<rect x="{x:.0f}" y="{H-40}" width="{w:.0f}" height="22" rx="11" fill="#0b171c" stroke="{ACC}" stroke-opacity="0.3"/>'
                  + t(x + 9, H - 25, c, 11.5, "#c9d6de"))
        x += w + 6
    return f'''
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{escape(name)}: {escape(desc)}">
  <defs><clipPath id="c"><rect width="{W}" height="{H}" rx="12"/></clipPath>
    <linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="{PANEL}"/><stop offset="100%" stop-color="{BG0}"/></linearGradient>
    <linearGradient id="s" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stop-color="{ACC}" stop-opacity="0"/><stop offset="50%" stop-color="{ACC}" stop-opacity="0.10"/><stop offset="100%" stop-color="{ACC}" stop-opacity="0"/></linearGradient></defs>
  <g clip-path="url(#c)">
    <rect width="{W}" height="{H}" fill="url(#g)"/>
    <rect width="160" height="{H}" fill="url(#s)"><animate attributeName="x" values="-160;{W};{W}" keyTimes="0;0.5;1" dur="8s" repeatCount="indefinite"/></rect>
    <rect width="{W}" height="3" fill="{ACC}" opacity="0.7"/>
    <rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="12" fill="none" stroke="{ACC}" stroke-opacity="0.18"/>
    {t(24, 44, name, 19, TXT, "700")}
    <circle cx="{W-24}" cy="38" r="4.5" fill="{dot}"><animate attributeName="opacity" values="1;0.35;1" dur="2.4s" repeatCount="indefinite"/></circle>
    {t(W-36, 42, tag, 11.5, MUTED, anchor="end")}
    {body}
    {"".join(cs)}
  </g>
</svg>'''


write("assets/header.svg", header())
write("assets/wrapped-2026.svg", wrapped())
for slug, *rest in CARDS:
    write(f"assets/cards/{slug}.svg", card(*rest))
print("ok")
