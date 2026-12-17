#!/usr/bin/env python3
"""
Space-game GitHub profile generator.

Edit CONFIG below, then run:   python3 generate.py [nebula|solar|aurora ...]
Writes animated SVGs to assets/<theme>/ (default: nebula).
Everything is pure SVG + SMIL animation, so it plays inside a GitHub README
(no JavaScript, no external fonts, no pixel art).
"""
import html
import os
import random
import sys

CONFIG = {
    "name": "NAWAIL KHAN",
    "handle": "nawailkhan",
    "player_class": "CS Student · Vision & Embedded",
    "home": "IBA Karachi · Planet Earth",
    "level": 27,
    "xp": 72,                       # percent toward next level
    "xp_text": "7,240 / 10,000 XP",
    "stats": [                      # (label, value 0-100)
        ("CODE", 86), ("VISION", 90), ("EMBEDDED", 78), ("DESIGN", 96),
    ],
    "quests": [                     # (quest, percent complete)
        ("Lead NASA Space Apps (local)", 100),
        ("Agentic AI systems", 45),
        ("Applied cybersecurity", 60),
        ("Game dev side quest", 25),
    ],
    "orbits": [                     # inner -> outer
        {"name": "LANGUAGES", "skills": [("Python", "#3b82f6"), ("C++", "#38bdf8"), ("SQL", "#22d3ee")]},
        {"name": "VISION + AI", "skills": [("OpenCV", "#4ade80"), ("NumPy", "#818cf8"), ("scikit-learn", "#fb923c"), ("Pandas", "#e5e7eb")]},
        {"name": "MAKER BAY", "skills": [("Arduino", "#2dd4bf"), ("Linux", "#facc15"), ("Git", "#f87171"), ("Figma", "#f472b6"), ("Photoshop", "#60a5fa")]},
    ],
    "achievements": [               # (icon, title, description, unlocked)
        ("★", "Mission Lead", "NASA Space Apps lead", True),
        ("✦", "Creative Head", "IBA Animation Society", True),
        ("◈", "Design Wizard", "4+ years of design", True),
        ("⚑", "Rover Pilot", "Mars path planner", True),
        ("◉", "Face Finder", "Face recognition", True),
        ("⛨", "Firewall", "Intrusion detection", True),
        ("?", "???", "Keep exploring", False),
        ("?", "???", "Keep exploring", False),
    ],
}

THEMES = {
    "nebula": dict(a="#22d3ee", b="#a78bfa", c="#f472b6", bg1="#050816", bg2="#0b1030", bg3="#1a0b2e",
                   planet=("#f0abfc", "#7c3aed", "#1e1b4b")),
    "solar": dict(a="#fbbf24", b="#fb7185", c="#f97316", bg1="#0a0608", bg2="#1c0d12", bg3="#2a0f0a",
                  planet=("#fde68a", "#ea580c", "#431407")),
    "aurora": dict(a="#34d399", b="#22d3ee", c="#a3e635", bg1="#03100f", bg2="#062024", bg3="#0b1a2e",
                   planet=("#a7f3d0", "#0d9488", "#042f2e")),
}

FONT = "'Segoe UI','Helvetica Neue',Helvetica,Arial,sans-serif"
MONO = "'SFMono-Regular',Consolas,'Liberation Mono',Menlo,monospace"


def esc(s):
    return html.escape(str(s), quote=True)


def initials(name):
    return "".join(w[0] for w in name.split()[:2]).upper()


def svg_open(w, h, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{esc(title)}"><title>{esc(title)}</title>')


def common_defs(t):
    return f'''
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t['bg1']}"/><stop offset=".55" stop-color="{t['bg2']}"/><stop offset="1" stop-color="{t['bg3']}"/></linearGradient>
<linearGradient id="shine" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="600" y2="0" spreadMethod="repeat"><stop offset="0" stop-color="{t['a']}"/><stop offset=".33" stop-color="{t['b']}"/><stop offset=".66" stop-color="{t['c']}"/><stop offset="1" stop-color="{t['a']}"/><animateTransform attributeName="gradientTransform" type="translate" from="0 0" to="600 0" dur="5s" repeatCount="indefinite"/></linearGradient>
<linearGradient id="edge" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{t['a']}"/><stop offset="1" stop-color="{t['b']}"/></linearGradient>
<linearGradient id="bar" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{t['a']}"/><stop offset=".6" stop-color="{t['b']}"/><stop offset="1" stop-color="{t['c']}"/></linearGradient>
<filter id="glow" x="-30%" y="-60%" width="160%" height="220%"><feGaussianBlur stdDeviation="3.5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="40"/></filter>
<radialGradient id="vig" cx="50%" cy="50%" r="75%"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".55"/></radialGradient>'''


def starfield(w, h, seed, drift=True, density=1.0):
    r = random.Random(seed)
    out = []
    layers = [(70, .5, 1.0, 180), (35, .9, 1.5, 100), (14, 1.4, 2.1, 55)]
    for n, rmin, rmax, dur in layers:
        stars = []
        for _ in range(int(n * density)):
            x, y = r.uniform(0, w), r.uniform(0, h)
            rad, op = r.uniform(rmin, rmax), r.uniform(.35, 1)
            col = r.choice(["#ffffff", "#ffffff", "#c7d2fe", "#a5f3fc", "#fbcfe8"])
            tw = ""
            if r.random() < .35:
                tw = (f'<animate attributeName="opacity" values="{op:.2f};.12;{op:.2f}" dur="{r.uniform(2, 5):.1f}s" '
                      f'begin="{r.uniform(0, 5):.1f}s" repeatCount="indefinite"/>')
            stars.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rad:.2f}" fill="{col}" opacity="{op:.2f}">{tw}</circle>')
        s = "".join(stars)
        if drift:
            out.append(f'<g><animateTransform attributeName="transform" type="translate" from="0 0" to="{-w} 0" '
                       f'dur="{dur}s" repeatCount="indefinite"/><g>{s}</g><g transform="translate({w} 0)">{s}</g></g>')
        else:
            out.append(f"<g>{s}</g>")
    return "".join(out)


def corners(w, h, color, inset=14, ln=26):
    i, L = inset, ln
    d = (f"M{i},{i + L} V{i} H{i + L} M{w - i - L},{i} H{w - i} V{i + L} "
         f"M{w - i},{h - i - L} V{h - i} H{w - i - L} M{i + L},{h - i} H{i} V{h - i - L}")
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="2" opacity=".7"/>'


def nebulas(t, spots):
    out = []
    for i, (x, y, rx, ry, col, op) in enumerate(spots):
        out.append(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{t[col]}" opacity="{op}" filter="url(#soft)">'
                   f'<animateTransform attributeName="transform" type="translate" values="0 0;{18 - i * 9} {6 + i * 4};0 0" '
                   f'dur="{14 + i * 5}s" repeatCount="indefinite"/></ellipse>')
    return "".join(out)


def frame(w, h, t, seed, drift=True, density=1.0, spots=None):
    return (f'<rect width="{w}" height="{h}" rx="18" fill="url(#bg)"/>'
            f'<g clip-path="url(#card)">{nebulas(t, spots or [])}{starfield(w, h, seed, drift, density)}</g>')


def card_clip(w, h):
    return f'<clipPath id="card"><rect width="{w}" height="{h}" rx="18"/></clipPath>'


def grow_bar(x, y, w_full, h, fill, begin, rx=None, dur=1.6):
    rx = h / 2 if rx is None else rx
    return (f'<rect x="{x}" y="{y}" width="0" height="{h}" rx="{rx}" fill="{fill}">'
            f'<animate attributeName="width" from="0" to="{w_full:.1f}" dur="{dur}s" begin="{begin}s" fill="freeze" '
            f'calcMode="spline" keyTimes="0;1" keySplines=".2 .8 .2 1"/></rect>')


# --------------------------------------------------------------------------- banner
def banner(c, t):
    W, H = 1200, 340
    px, py, pr = 1030, 265, 115
    pl = t["planet"]
    ship = f'''
<g><animateTransform attributeName="transform" type="translate" values="800 84;812 74;800 84;788 92;800 84" dur="7s" repeatCount="indefinite"/>
 <g><animateTransform attributeName="transform" type="rotate" values="-4;3;-4" dur="7s" repeatCount="indefinite"/>
  <g opacity=".6">{"".join(f'<line x1="{-60 - k * 18}" y1="{-14 + k * 9}" x2="{-110 - k * 30}" y2="{-14 + k * 9}" stroke="{t["a"]}" stroke-width="1.5" stroke-linecap="round"><animate attributeName="opacity" values="0;1;0" dur="{0.9 + k * .2:.1f}s" begin="{k * .25:.2f}s" repeatCount="indefinite"/></line>' for k in range(4))}</g>
  <g transform="translate(-40 0)"><ellipse cx="-14" cy="0" rx="26" ry="10" fill="{t['c']}" opacity=".45" filter="url(#glow)"/>
   <path d="M0,-8 Q-38,0 0,8 Z" fill="url(#flame)"><animateTransform attributeName="transform" type="scale" values="1 1;1.6 .85;.9 1;1.35 .95;1 1" dur=".35s" repeatCount="indefinite"/></path></g>
  <path d="M-6,-12 L-28,-36 L-40,-36 L-26,-9 Z" fill="{t['b']}"/>
  <path d="M-6,12 L-28,36 L-40,36 L-26,9 Z" fill="{t['b']}"/>
  <path d="M48,0 C32,-15 -10,-19 -36,-12 L-42,0 L-36,12 C-10,19 32,15 48,0 Z" fill="url(#hull)"/>
  <path d="M-30,3 L30,3 L36,0 L-32,0 Z" fill="{t['c']}" opacity=".9"/>
  <ellipse cx="18" cy="-5" rx="13" ry="6" fill="url(#cockpit)"/>
  <circle cx="-38" cy="-36" r="2.2" fill="{t['a']}"><animate attributeName="opacity" values="1;.1;1" dur="1s" repeatCount="indefinite"/></circle>
 </g>
</g>'''
    shooting = "".join(
        f'<g transform="rotate(18)"><line x1="0" y1="0" x2="150" y2="0" stroke="url(#trail)" stroke-width="2" stroke-linecap="round" opacity="0">'
        f'<animate attributeName="opacity" values="0;1;0;0" keyTimes="0;.04;.14;1" dur="{d}s" begin="{b}s" repeatCount="indefinite"/>'
        f'<animateTransform attributeName="transform" type="translate" values="{x0} {y0};{x0 + 800} {y0};{x0 + 800} {y0}" keyTimes="0;.14;1" dur="{d}s" begin="{b}s" repeatCount="indefinite"/></line></g>'
        for (x0, y0, d, b) in [(-100, -60, 7, 1.5), (200, -180, 9, 5), (-300, 40, 11, 8)])
    bands = "".join(
        f'<ellipse cx="0" cy="{y}" rx="170" ry="{ry}" fill="#fff" opacity="{op}"><animateTransform attributeName="transform" type="translate" values="-30 0;30 0;-30 0" dur="{d}s" repeatCount="indefinite"/></ellipse>'
        for (y, ry, op, d) in [(-60, 9, .08, 20), (-25, 14, .1, 26), (15, 7, .07, 18), (48, 12, .09, 30)])
    xp_w = 360 * c["xp"] / 100
    return f'''{svg_open(W, H, f"{c['name']} — space game banner")}
<defs>{common_defs(t)}{card_clip(W, H)}
<radialGradient id="planet" cx="32%" cy="28%" r="80%"><stop offset="0" stop-color="{pl[0]}"/><stop offset=".45" stop-color="{pl[1]}"/><stop offset="1" stop-color="{pl[2]}"/></radialGradient>
<radialGradient id="atmo"><stop offset=".75" stop-color="{t['b']}" stop-opacity="0"/><stop offset=".86" stop-color="{t['b']}" stop-opacity=".45"/><stop offset="1" stop-color="{t['b']}" stop-opacity="0"/></radialGradient>
<linearGradient id="ring" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{t['a']}" stop-opacity=".2"/><stop offset=".5" stop-color="{t['c']}" stop-opacity=".9"/><stop offset="1" stop-color="{t['a']}" stop-opacity=".2"/></linearGradient>
<linearGradient id="hull" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f1f5f9"/><stop offset=".55" stop-color="#94a3b8"/><stop offset="1" stop-color="#334155"/></linearGradient>
<linearGradient id="cockpit" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ecfeff"/><stop offset="1" stop-color="{t['a']}"/></linearGradient>
<linearGradient id="flame" x1="1" y1="0" x2="0" y2="0"><stop offset="0" stop-color="#fff"/><stop offset=".3" stop-color="{t['a']}"/><stop offset="1" stop-color="{t['c']}" stop-opacity="0"/></linearGradient>
<linearGradient id="trail" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff"/></linearGradient>
<clipPath id="pclip"><circle r="{pr}"/></clipPath>
</defs>
{frame(W, H, t, 1, spots=[(260, 120, 260, 90, "b", .28), (820, 260, 220, 110, "a", .16), (560, 40, 200, 60, "c", .14)])}
<g clip-path="url(#card)">
 {shooting}
 <g transform="translate({px} {py})">
  <circle r="{pr + 28}" fill="url(#atmo)"/>
  <g transform="rotate(-16)"><path d="M-205,0 A205 42 0 0 1 205 0" fill="none" stroke="url(#ring)" stroke-width="9" opacity=".75"/></g>
  <circle r="{pr}" fill="url(#planet)"/>
  <g clip-path="url(#pclip)">{bands}</g>
  <g transform="rotate(-16)"><path d="M-205,0 A205 42 0 0 0 205 0" fill="none" stroke="url(#ring)" stroke-width="9"/></g>
  <g><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="16s" repeatCount="indefinite"/><circle cx="0" cy="-168" r="11" fill="#e2e8f0"/><circle cx="3" cy="-171" r="3" fill="#94a3b8"/></g>
 </g>
 {ship}
</g>
<rect width="{W}" height="{H}" rx="18" fill="url(#vig)"/>
{corners(W, H, t['a'])}
<g font-family="{MONO}" font-size="15" letter-spacing="4" fill="{t['a']}">
 <circle cx="78" cy="90" r="5" fill="{t['c']}"><animate attributeName="opacity" values="1;.2;1" dur="1.4s" repeatCount="indefinite"/></circle>
 <text x="94" y="95">INCOMING TRANSMISSION</text>
</g>
<text x="70" y="168" font-family="{FONT}" font-size="56" font-weight="800" letter-spacing="1" fill="url(#shine)" filter="url(#glow)">HI, I'M {esc(c['name'])}</text>
<text x="72" y="210" font-family="{FONT}" font-size="21" fill="#cbd5e1">LVL {c['level']} <tspan fill="{t['a']}">◆</tspan> {esc(c['player_class'])}</text>
<rect x="72" y="232" width="360" height="10" rx="5" fill="#ffffff" opacity=".1"/>
{grow_bar(72, 232, xp_w, 10, "url(#bar)", .4)}
<text x="446" y="242" font-family="{MONO}" font-size="13" fill="#94a3b8">XP {c['xp']}%</text>
<text x="72" y="298" font-family="{MONO}" font-size="15" letter-spacing="3" fill="#e2e8f0">▶ PRESS <tspan fill="{t['c']}">★</tspan> TO FOLLOW<animate attributeName="opacity" values="1;0;1" keyTimes="0;.5;1" calcMode="discrete" dur="1.3s" repeatCount="indefinite"/></text>
</svg>'''


# --------------------------------------------------------------------------- player card
def chamfer(x, y, w, h, c):
    return f"M{x + c},{y} H{x + w} V{y + h - c} L{x + w - c},{y + h} H{x} V{y + c} Z"


def player_card(c, t):
    W, H = 1200, 420
    acc = [t["a"], t["b"], t["c"], "#fbbf24"]
    stats = []
    for i, (label, v) in enumerate(c["stats"]):
        y = 232 + i * 40
        col = acc[i % len(acc)]
        stats.append(
            f'<text x="380" y="{y + 10}" font-family="{MONO}" font-size="13" letter-spacing="2" fill="#94a3b8">{esc(label)}</text>'
            f'<rect x="490" y="{y}" width="230" height="10" rx="5" fill="#fff" opacity=".08"/>'
            + grow_bar(490, y, 230 * v / 100, 10, col, .6 + i * .25).replace("<rect ", '<rect filter="url(#glow)" ', 1)
            + f'<text x="732" y="{y + 10}" font-family="{MONO}" font-size="13" fill="{col}">{v}</text>')
    quests = []
    for i, (q, p) in enumerate(c["quests"]):
        y = 128 + i * 64
        done = p >= 100
        box = (f'<rect x="808" y="{y - 13}" width="16" height="16" rx="3" fill="{t["a"] if done else "none"}" stroke="{t["a"]}" stroke-width="1.5"/>'
               + (f'<path d="M811,{y - 5} l4,4 l7,-8" fill="none" stroke="#0b1022" stroke-width="2.2" stroke-linecap="round"/>' if done else ""))
        quests.append(
            box + f'<text x="836" y="{y}" font-family="{FONT}" font-size="16" fill="{"#64748b" if done else "#e2e8f0"}"'
            f'{" text-decoration=\"line-through\"" if done else ""}>{esc(q)}</text>'
            + (f'<text x="1150" y="{y}" font-family="{MONO}" font-size="11" letter-spacing="2" fill="#4ade80" text-anchor="end">CLEAR</text>' if done else
               f'<text x="1150" y="{y}" font-family="{MONO}" font-size="12" fill="#94a3b8" text-anchor="end">{p}%</text>')
            + f'<rect x="836" y="{y + 12}" width="314" height="5" rx="2.5" fill="#fff" opacity=".08"/>'
            + grow_bar(836, y + 12, 314 * p / 100, 5, "#4ade80" if done else "url(#bar)", 1 + i * .3))
    cx, cy = 190, 200
    return f'''{svg_open(W, H, f"{c['name']} — player card")}
<defs>{common_defs(t)}{card_clip(W, H)}
<radialGradient id="ava" cx="35%" cy="30%" r="80%"><stop offset="0" stop-color="{t['b']}"/><stop offset=".6" stop-color="#1e1b4b"/><stop offset="1" stop-color="#0b1022"/></radialGradient>
</defs>
{frame(W, H, t, 2, density=.7, spots=[(190, 200, 180, 140, "b", .22), (1000, 120, 240, 90, "a", .12)])}
{corners(W, H, t['a'])}
<text x="40" y="52" font-family="{MONO}" font-size="13" letter-spacing="4" fill="{t['a']}">◆ PLAYER 1</text>
<g transform="translate({cx} {cy})">
 <g><animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="24s" repeatCount="indefinite"/>
  <circle r="112" fill="none" stroke="{t['a']}" stroke-width="1.5" stroke-dasharray="3 9" opacity=".8"/>
  <circle cx="0" cy="-112" r="5" fill="{t['a']}" filter="url(#glow)"/></g>
 <g><animateTransform attributeName="transform" type="rotate" from="360" to="0" dur="14s" repeatCount="indefinite"/>
  <circle r="98" fill="none" stroke="url(#edge)" stroke-width="3" stroke-dasharray="70 30 10 30" stroke-linecap="round"/></g>
 <circle r="82" fill="url(#ava)" stroke="{t['b']}" stroke-width="2"/>
 <text y="20" text-anchor="middle" font-family="{FONT}" font-size="58" font-weight="800" fill="url(#shine)" filter="url(#glow)">{esc(initials(c['name']))}</text>
 <g transform="translate(0 140)">
  <path d="M-44,0 L-30,-20 H30 L44,0 L30,20 H-30 Z" fill="#0b1022" stroke="url(#edge)" stroke-width="2"/>
  <text y="6" text-anchor="middle" font-family="{MONO}" font-size="16" font-weight="700" fill="#fff">LV {c['level']}</text>
 </g>
</g>
<text x="380" y="98" font-family="{FONT}" font-size="34" font-weight="800" fill="#fff">{esc(c['name'])}</text>
<text x="380" y="128" font-family="{FONT}" font-size="17" fill="{t['a']}">{esc(c['player_class'])}</text>
<text x="380" y="152" font-family="{MONO}" font-size="12" letter-spacing="1" fill="#64748b">⌖ {esc(c['home'])}  ·  @{esc(c['handle'])}</text>
<rect x="380" y="176" width="358" height="14" rx="7" fill="#fff" opacity=".08"/>
{grow_bar(380, 176, 358 * c['xp'] / 100, 14, "url(#bar)", .3, dur=2)}
<rect x="380" y="176" width="40" height="14" fill="#fff" opacity="0"><animate attributeName="x" values="380;{380 + 358 * c['xp'] / 100 - 40:.0f};{380 + 358 * c['xp'] / 100 - 40:.0f}" keyTimes="0;.4;1" dur="4s" begin="2.4s" repeatCount="indefinite"/><animate attributeName="opacity" values="0;.35;0;0" keyTimes="0;.2;.4;1" dur="4s" begin="2.4s" repeatCount="indefinite"/></rect>
<text x="738" y="208" font-family="{MONO}" font-size="11" fill="#94a3b8" text-anchor="end">{esc(c['xp_text'])}</text>
{"".join(stats)}
<path d="{chamfer(790, 40, 380, 340, 22)}" fill="#0b1022" opacity=".72" stroke="url(#edge)" stroke-width="1.5"/>
<text x="808" y="76" font-family="{MONO}" font-size="13" letter-spacing="4" fill="{t['a']}">QUEST LOG</text>
<text x="1150" y="76" font-family="{MONO}" font-size="11" letter-spacing="2" fill="{t['c']}" text-anchor="end">● {sum(1 for _, p in c['quests'] if p < 100)} ACTIVE<animate attributeName="opacity" values="1;.35;1" dur="2s" repeatCount="indefinite"/></text>
<line x1="808" y1="90" x2="1150" y2="90" stroke="{t['a']}" opacity=".25"/>
{"".join(quests)}
</svg>'''


# --------------------------------------------------------------------------- skill galaxy
def skill_galaxy(c, t):
    W, H = 1200, 640
    cx, cy = 600, 320
    radii, durs, sizes = [125, 200, 275], [40, 65, 95], [21, 19, 17]
    orbit_cols = [t["a"], t["b"], t["c"]]
    parts, legend = [], []
    total = 0
    for oi, orb in enumerate(c["orbits"][:3]):
        R, d, pr = radii[oi], durs[oi], sizes[oi]
        sign = 1 if oi % 2 == 0 else -1
        n = len(orb["skills"])
        total += n
        parts.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{orbit_cols[oi]}" stroke-opacity=".28" stroke-dasharray="2 7"/>')
        planets = []
        for i, (name, col) in enumerate(orb["skills"]):
            import math
            a = math.radians(i * 360 / n + oi * 35 - 90)
            x, y = R * math.cos(a), R * math.sin(a)
            planets.append(
                f'<g transform="translate({x:.1f} {y:.1f})"><g>'
                f'<animateTransform attributeName="transform" type="rotate" from="0" to="{-sign * 360}" dur="{d}s" repeatCount="indefinite"/>'
                f'<circle r="{pr + 7}" fill="{col}" opacity=".18"/>'
                f'<circle r="{pr}" fill="{col}"/><circle r="{pr}" fill="url(#shade)"/>'
                f'<ellipse cx="{-pr * .35:.1f}" cy="{-pr * .4:.1f}" rx="{pr * .35:.1f}" ry="{pr * .22:.1f}" fill="#fff" opacity=".45"/>'
                f'<text y="{pr + 18}" text-anchor="middle" font-family="{FONT}" font-size="13" font-weight="600" fill="#e2e8f0" '
                f'stroke="#050816" stroke-width="4" paint-order="stroke" stroke-linejoin="round">{esc(name)}</text></g></g>')
        parts.append(f'<g transform="translate({cx} {cy})"><g>'
                     f'<animateTransform attributeName="transform" type="rotate" from="0" to="{sign * 360}" dur="{d}s" repeatCount="indefinite"/>'
                     f'{"".join(planets)}</g></g>')
        ly = 470 + oi * 34
        legend.append(f'<circle cx="952" cy="{ly - 4}" r="5" fill="{orbit_cols[oi]}"/>'
                      f'<text x="966" y="{ly}" font-family="{MONO}" font-size="12" letter-spacing="2" fill="#cbd5e1">SYSTEM {"I" * (oi + 1)} · {esc(orb["name"])}</text>')
    return f'''{svg_open(W, H, f"{c['name']} — skill galaxy")}
<defs>{common_defs(t)}{card_clip(W, H)}
<radialGradient id="sun"><stop offset="0" stop-color="#ffffff"/><stop offset=".35" stop-color="{t['a']}"/><stop offset="1" stop-color="{t['b']}" stop-opacity="0"/></radialGradient>
<radialGradient id="shade" cx="35%" cy="30%" r="75%"><stop offset=".4" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".6"/></radialGradient>
</defs>
{frame(W, H, t, 3, drift=False, density=1.3, spots=[(600, 320, 300, 200, "b", .2), (200, 520, 200, 100, "c", .12)])}
{corners(W, H, t['a'])}
<text x="44" y="70" font-family="{FONT}" font-size="30" font-weight="800" letter-spacing="2" fill="url(#shine)" filter="url(#glow)">SKILL GALAXY</text>
<text x="46" y="98" font-family="{MONO}" font-size="12" letter-spacing="3" fill="#94a3b8">TECH TREE · {len(c['orbits'][:3])} SYSTEMS · {total} WORLDS DISCOVERED</text>
{"".join(parts)}
<g transform="translate({cx} {cy})">
 <circle r="90" fill="url(#sun)" opacity=".5"><animate attributeName="r" values="80;100;80" dur="4s" repeatCount="indefinite"/><animate attributeName="opacity" values=".55;.25;.55" dur="4s" repeatCount="indefinite"/></circle>
 <circle r="46" fill="url(#sun)"/>
 <circle r="32" fill="#fff" opacity=".9"/>
 <text y="8" text-anchor="middle" font-family="{MONO}" font-size="22" font-weight="800" fill="#0b1022">&lt;/&gt;</text>
</g>
{"".join(legend)}
</svg>'''


# --------------------------------------------------------------------------- achievements
def hexpts(r):
    import math
    return " ".join(f"{r * math.cos(math.radians(60 * k - 90)):.1f},{r * math.sin(math.radians(60 * k - 90)):.1f}" for k in range(6))


def achievements(c, t):
    W, H = 1200, 320
    ach = c["achievements"][:8]
    n = len(ach)
    unlocked = sum(1 for a in ach if a[3])
    cols = [t["a"], t["b"], t["c"], "#fbbf24"]
    step = 1120 / n
    badges = []
    for i, (icon, title, desc, ok) in enumerate(ach):
        x = 40 + step / 2 + i * step
        col = cols[i % len(cols)] if ok else "#475569"
        begin = .3 + i * .15
        inner = (f'<polygon points="{hexpts(46)}" fill="{"url(#hexbg)" if ok else "#0f172a"}" stroke="{col}" stroke-width="2.5"'
                 f'{" filter=\"url(#glow)\"" if ok else ""}/>'
                 f'<polygon points="{hexpts(37)}" fill="none" stroke="{col}" stroke-opacity=".35"/>'
                 f'<text y="12" text-anchor="middle" font-family="{FONT}" font-size="32" font-weight="700" fill="{col}">{esc(icon)}</text>')
        if ok:
            inner += (f'<g clip-path="url(#hexclip)"><rect x="-90" y="-60" width="16" height="120" fill="#fff" opacity=".35" transform="skewX(-20)">'
                      f'<animate attributeName="x" values="-90;90;90" keyTimes="0;.18;1" dur="6s" begin="{2 + i * .45:.2f}s" repeatCount="indefinite"/></rect></g>')
        else:
            inner += '<g transform="translate(26 26)"><rect x="-8" y="-3" width="16" height="12" rx="2" fill="#475569"/><path d="M-5,-3 v-4 a5 5 0 0 1 10 0 v4" fill="none" stroke="#475569" stroke-width="2"/></g>'
        badges.append(
            f'<g transform="translate({x:.1f} 170)"><g transform="scale(0)">'
            f'<animateTransform attributeName="transform" type="scale" values="0;1.18;1" keyTimes="0;.7;1" dur=".6s" begin="{begin:.2f}s" fill="freeze"/>'
            f'{inner}</g>'
            f'<text y="78" text-anchor="middle" font-family="{FONT}" font-size="14" font-weight="700" fill="{"#f1f5f9" if ok else "#64748b"}">{esc(title)}</text>'
            f'<text y="96" text-anchor="middle" font-family="{FONT}" font-size="11.5" fill="#64748b">{esc(desc)}</text></g>')
    return f'''{svg_open(W, H, f"{c['name']} — achievements")}
<defs>{common_defs(t)}{card_clip(W, H)}
<radialGradient id="hexbg" cx="50%" cy="35%" r="70%"><stop offset="0" stop-color="#1e293b"/><stop offset="1" stop-color="#0b1022"/></radialGradient>
<clipPath id="hexclip"><polygon points="{hexpts(46)}"/></clipPath>
</defs>
{frame(W, H, t, 4, density=.6, spots=[(300, 160, 260, 80, "b", .16), (900, 160, 260, 80, "a", .12)])}
{corners(W, H, t['a'])}
<text x="44" y="62" font-family="{FONT}" font-size="26" font-weight="800" letter-spacing="2" fill="url(#shine)" filter="url(#glow)">ACHIEVEMENTS</text>
<text x="1156" y="54" font-family="{MONO}" font-size="12" letter-spacing="2" fill="#94a3b8" text-anchor="end">{unlocked} / {n} UNLOCKED</text>
<rect x="956" y="64" width="200" height="6" rx="3" fill="#fff" opacity=".08"/>
{grow_bar(956, 64, 200 * unlocked / n, 6, "url(#bar)", .2)}
{"".join(badges)}
</svg>'''


# --------------------------------------------------------------------------- footer
def footer(c, t):
    W, H = 1200, 230
    cx, cy = 600, 115
    r = random.Random(5)
    warp = []
    for _ in range(90):
        ang = r.uniform(0, 360)
        r0 = r.uniform(10, 90)
        ln = r.uniform(18, 70)
        d = r.uniform(1.0, 2.2)
        col = r.choice(["#fff", "#fff", t["a"], t["b"], t["c"]])
        warp.append(f'<g transform="translate({cx} {cy}) rotate({ang:.1f})"><line x1="0" y1="0" x2="{ln:.0f}" y2="0" stroke="{col}" stroke-width="{r.uniform(.8, 2):.1f}" stroke-linecap="round">'
                    f'<animateTransform attributeName="transform" type="translate" values="{r0:.0f} 0;700 0" dur="{d:.2f}s" begin="-{r.uniform(0, d):.2f}s" repeatCount="indefinite"/>'
                    f'<animate attributeName="opacity" values="0;1;1" keyTimes="0;.3;1" dur="{d:.2f}s" begin="-{r.uniform(0, d):.2f}s" repeatCount="indefinite"/></line></g>')
    digits = []
    for k in range(10):
        dgt = 9 - k
        a, b = k / 10, (k + 1) / 10
        if k == 0:
            vals, kt = "1;0", f"0;{b}"
        elif k == 9:
            vals, kt = "0;1", f"0;{a}"
        else:
            vals, kt = "0;1;0", f"0;{a};{b}"
        digits.append(f'<text x="{cx + 120}" y="{cy + 40}" font-family="{MONO}" font-size="18" font-weight="700" fill="{t["c"]}" opacity="{1 if k == 0 else 0}">{dgt}'
                      f'<animate attributeName="opacity" values="{vals}" keyTimes="{kt}" calcMode="discrete" dur="10s" repeatCount="indefinite"/></text>')
    digit_txt = "".join(digits)
    return f'''{svg_open(W, H, f"{c['name']} — thanks for visiting")}
<defs>{common_defs(t)}{card_clip(W, H)}
<radialGradient id="core"><stop offset="0" stop-color="#fff" stop-opacity=".9"/><stop offset=".3" stop-color="{t['a']}" stop-opacity=".35"/><stop offset="1" stop-color="{t['b']}" stop-opacity="0"/></radialGradient>
</defs>
<rect width="{W}" height="{H}" rx="18" fill="url(#bg)"/>
<g clip-path="url(#card)">{"".join(warp)}<circle cx="{cx}" cy="{cy}" r="120" fill="url(#core)" opacity=".5"/></g>
<rect width="{W}" height="{H}" rx="18" fill="url(#vig)"/>
{corners(W, H, t['a'])}
<text x="{cx}" y="{cy - 2}" text-anchor="middle" font-family="{FONT}" font-size="36" font-weight="800" letter-spacing="4" fill="url(#shine)" filter="url(#glow)" stroke="#050816" stroke-width="6" paint-order="stroke">THANKS FOR PLAYING</text>
<text x="{cx - 22}" y="{cy + 40}" text-anchor="end" font-family="{MONO}" font-size="16" letter-spacing="3" fill="#e2e8f0" stroke="#050816" stroke-width="5" paint-order="stroke">★ STAR A REPO · FOLLOW ·</text>
<text x="{cx - 8}" y="{cy + 40}" font-family="{MONO}" font-size="16" letter-spacing="3" fill="{t['c']}" stroke="#050816" stroke-width="5" paint-order="stroke">CONTINUE?</text>
{digit_txt}
</svg>'''


def main():
    root = os.path.dirname(os.path.abspath(__file__))
    themes = sys.argv[1:] or ["nebula"]
    for name in themes:
        t = THEMES[name]
        out = os.path.join(root, "assets", name)
        os.makedirs(out, exist_ok=True)
        for fname, fn in [("banner.svg", banner), ("player-card.svg", player_card), ("skill-galaxy.svg", skill_galaxy),
                          ("achievements.svg", achievements), ("footer.svg", footer)]:
            with open(os.path.join(out, fname), "w", encoding="utf-8") as f:
                f.write(fn(CONFIG, t))
        print(f"wrote assets/{name}/")


if __name__ == "__main__":
    main()
