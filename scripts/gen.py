#!/usr/bin/env python3
"""Generate the terminal-style SVG panels for the profile README.

Edit the DATA section below, then run:  python3 scripts/gen.py
SVGs are written to assets/. GitHub serves them as <img>, so they can use
CSS animations but no web fonts and no JavaScript.
"""
from pathlib import Path
from html import escape
import random

OUT = Path(__file__).resolve().parent.parent / "assets"

# ── DATA ────────────────────────────────────────────────────────────────────
HANDLE = "schaerfl"
HOST = "homelab"
TAGLINE = "homelab tinkerer // dockerizing everything // learning rust"

NEOFETCH = [
    ("role", "homelab tinkerer · self-hoster"),
    ("building", "self-hosted apps for my homelab"),
    ("learning", "rust · kubernetes"),
    ("homelab", "k3s · terraform · forgejo · cloudflare"),
    ("runs_on", "docker containers, mostly"),
    ("editor", "claude code + a terminal"),
    ("pet", "the cat in the avatar ^"),
    ("timezone", "UTC+01:00"),
]

PROJECTS = [  # public repos: linked cards under ~/projects
    dict(slug="unifi-os-server-docker", tag="docker", lang="Shell", color="#89e051",
         desc="UniFi OS Server as a multi-arch Docker container, built from the official Ubiquiti installer.",
         note="ghcr.io image"),
    dict(slug="questlog", tag="rust", lang="Rust", color="#dea584",
         desc="A todo manager that turns tasks into quests. Earn XP, level up. Local JSON, no cloud.",
         note="desktop app"),
    dict(slug="stockd", tag="self-hosted", lang="Go · TypeScript", color="#00add8",
         desc="Shared shopping lists and household stock. Mobile-first, one Go binary, runs on a Raspberry Pi.",
         note="ghcr.io image"),
]

WIP = [  # private repos: unlinked teaser cards under ~/wip
    dict(slug="skytale", tag="coming soon", lang="Rust", color="#dea584",
         desc="A password manager for AI agents. Agents can find, use and request secrets but never see the values.",
         note="private · building"),
]

# ── THEME ───────────────────────────────────────────────────────────────────
BG, PANEL, BORDER = "#0d1117", "#0a0d12", "#30363d"
TEXT, MUTED, DIM = "#e6edf3", "#8b949e", "#484f58"
GREEN, PINK = "#7ee787", "#ff7eb6"
FONT = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,'Liberation Mono',monospace"
W = 860

BASE_CSS = f"""
text{{font-family:{FONT};}}
.t{{fill:{TEXT}}} .m{{fill:{MUTED}}} .d{{fill:{DIM}}} .g{{fill:{GREEN}}} .p{{fill:{PINK}}}
.star{{fill:{TEXT};animation:tw 4s ease-in-out infinite}}
@keyframes tw{{0%,100%{{opacity:.15}}50%{{opacity:.8}}}}
.cur{{animation:bl 1.1s steps(1) infinite}}
@keyframes bl{{50%{{opacity:0}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
"""


def stars(n, w, h, seed, y0=34):
    rnd = random.Random(seed)
    out = []
    for _ in range(n):
        x, y = rnd.uniform(8, w - 8), rnd.uniform(y0, h - 8)
        r = rnd.choice([0.6, 0.7, 0.9, 1.1])
        out.append(f'<circle class="star" cx="{x:.1f}" cy="{y:.1f}" r="{r}" '
                   f'style="animation-delay:{rnd.uniform(0, 4):.2f}s"/>')
    return "".join(out)


def window(w, h, title, body, css="", right=""):
    """A macOS-ish terminal window frame."""
    right_txt = (f'<text x="{w - 14}" y="20" font-size="10" text-anchor="end" class="p">{escape(right)}</text>'
                 if right else "")
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<style>{BASE_CSS}{css}</style>
<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="8" fill="{PANEL}" stroke="{BORDER}"/>
<path d="M.5 30.5H{w - .5}" stroke="{BORDER}"/>
<g fill="none" stroke="{MUTED}"><circle cx="16" cy="15.5" r="4.5"/><circle cx="31" cy="15.5" r="4.5"/><circle cx="46" cy="15.5" r="4.5"/></g>
<text x="{w / 2}" y="20" font-size="10" text-anchor="middle" class="m">{escape(title)}</text>
{right_txt}
{body}
</svg>
'''


def prompt(x, y, size=14):
    return (f'<tspan class="p">{HANDLE}@{HOST}</tspan><tspan class="m">:</tspan>'
            f'<tspan class="g">~</tspan><tspan class="m">$</tspan>')


# ── HERO ────────────────────────────────────────────────────────────────────
def hero():
    h = 250
    # a little server rack with blinking LEDs, the homelab "logo"
    rx, ry = 680, 62
    rack = [f'<rect x="{rx}" y="{ry}" width="120" height="150" rx="6" fill="none" stroke="{MUTED}"/>']
    rnd = random.Random(7)
    for i in range(5):
        y = ry + 12 + i * 27
        rack.append(f'<rect x="{rx + 10}" y="{y}" width="100" height="20" rx="3" fill="none" stroke="{DIM}"/>')
        for j in range(4):
            rack.append(f'<rect x="{rx + 50 + j * 7}" y="{y + 8}" width="4" height="4" fill="{DIM}"/>')
        for j, c in enumerate([GREEN, GREEN, PINK]):
            d, dur = rnd.uniform(0, 2), rnd.choice([0.7, 1.3, 2.1, 0.45])
            rack.append(f'<circle cx="{rx + 18 + j * 9}" cy="{y + 10}" r="2.2" fill="{c}" '
                        f'class="led" style="animation-duration:{dur}s;animation-delay:{d:.2f}s"/>')
    rack.append(f'<text x="{rx + 60}" y="{ry + 172}" font-size="9" text-anchor="middle" class="d">'
                f'[ rack: all systems nominal ]</text>')
    css = f"""
.led{{animation:led 1s steps(2) infinite}}
@keyframes led{{50%{{opacity:.15}}}}
.type{{animation:type 1.6s steps(7) .3s both}}
@keyframes type{{from{{width:0}}to{{width:64px}}}}
.fade{{animation:fade .6s ease-out both}}
@keyframes fade{{from{{opacity:0;transform:translateY(4px)}}to{{opacity:1}}}}
"""
    PX = round(40 + (len(HANDLE) + len(HOST) + 5) * 14 * 0.602)  # monospace ≈ 0.6em per char
    body = f'''
{stars(70, W, h, 1)}
<clipPath id="c"><rect class="type" x="{PX - 2}" y="56" height="22" width="64"/></clipPath>
<text x="40" y="72" font-size="14">{prompt(40, 72)}</text>
<text x="{PX}" y="72" font-size="14" class="t" clip-path="url(#c)">whoami</text>
<g class="fade" style="animation-delay:2s">
  <text x="40" y="124" font-size="42" font-weight="700" class="t">{HANDLE}</text>
  <text x="40" y="154" font-size="13" class="m">{escape(TAGLINE)}</text>
  <text x="40" y="200" font-size="14">{prompt(40, 200)}</text>
  <rect x="{PX}" y="188" width="9" height="16" fill="{TEXT}" class="cur"/>
</g>
{"".join(rack)}
'''
    return window(W, h, f"{HANDLE}@{HOST}: ~", body, css)


# ── ABOUT (neofetch) ────────────────────────────────────────────────────────
CAT = [
    ("      /\\_____/\\", ""),
    ("     /  o   o  \\", ""),
    ("    ( ==  ^  == )", ""),
    ("     )   \\_/   (", ""),
    ("    (    ", "(_)", "    )"),
    ("   ( (  )   (  ) )", ""),
    ("  (__(__)___(__)__)", ""),
]


def about():
    h = 70 + max(len(NEOFETCH), 9) * 20 + 50
    cat = []
    for i, parts in enumerate(CAT):
        y = 92 + i * 20
        if len(parts) == 3:  # the tongue line
            a, tongue, b = parts
            cat.append(f'<text x="44" y="{y}" font-size="14" xml:space="preserve" class="g">{escape(a)}'
                       f'<tspan class="p">{tongue}</tspan>{escape(b)}</text>')
        else:
            cat.append(f'<text x="44" y="{y}" font-size="14" xml:space="preserve" class="g">{escape(parts[0])}</text>')

    x = 330
    keyw = max(len(k) for k, _ in NEOFETCH) + 1
    lines = [f'<text x="{x}" y="72" font-size="14" font-weight="700"><tspan class="p">{HANDLE}</tspan>'
             f'<tspan class="m">@</tspan><tspan class="g">{HOST}</tspan></text>',
             f'<path d="M{x} 82.5h{8.4 * (len(HANDLE) + len(HOST) + 1)}" stroke="{DIM}"/>']
    for i, (k, v) in enumerate(NEOFETCH):
        y = 106 + i * 20
        lines.append(f'<text x="{x}" y="{y}" font-size="12.5" xml:space="preserve">'
                     f'<tspan class="p">{escape(k + ":"):<{keyw + 1}}</tspan><tspan class="t">{escape(v)}</tspan></text>')
    py = 106 + len(NEOFETCH) * 20
    swatch = ["#0d1117", "#21262d", "#30363d", "#484f58", "#8b949e", "#e6edf3", "#7ee787", "#56d364", "#ff7eb6", "#f778ba"]
    for i, c in enumerate(swatch):
        lines.append(f'<rect x="{x + i * 20}" y="{py - 4}" width="20" height="12" fill="{c}"/>')
    body = f'''
{stars(60, W, h, 2)}
<text x="24" y="56" font-size="12"><tspan class="p">$</tspan><tspan class="t"> neofetch --about</tspan></text>
{"".join(cat)}
{"".join(lines)}
<text x="24" y="{h - 18}" font-size="12" class="p">$</text>
<rect x="36" y="{h - 29}" width="8" height="14" fill="{TEXT}" class="cur"/>
'''
    return window(W, h, f"{HANDLE}@{HOST}: ~/about", body)


# ── PROJECT CARDS ───────────────────────────────────────────────────────────
def wrap(text, width):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        if len(cur) + len(w_) + 1 > width:
            lines.append(cur)
            cur = w_
        else:
            cur = f"{cur} {w_}".strip()
    return lines + [cur]


def card(p, folder="projects"):
    w, h = 420, 140
    desc = "".join(f'<text x="18" y="{82 + i * 15}" font-size="11" class="m">{escape(l)}</text>'
                   for i, l in enumerate(wrap(p["desc"], 54)[:3]))
    name = p["slug"]
    size = 17 if len(name) < 20 else 15
    body = f'''
{stars(18, w, h, sum(map(ord, name)))}
<text x="18" y="60" font-size="{size}" font-weight="700"><tspan class="p">❯</tspan><tspan class="t"> {escape(name)}</tspan></text>
<circle cx="22" cy="{h - 17}" r="4" fill="{p["color"]}"/>
<text x="32" y="{h - 13}" font-size="10" class="m">{escape(p["lang"])}</text>
<text x="{w - 18}" y="{h - 13}" font-size="10" text-anchor="end" class="d">{escape(p["note"])}</text>
{desc}
'''
    return window(w, h, f"~/{folder}/{name}", body, right=p["tag"])


def main():
    OUT.mkdir(exist_ok=True)
    for old in OUT.glob("*.svg"):  # drop cards for removed projects
        old.unlink()
    (OUT / "hero.svg").write_text(hero())
    (OUT / "about.svg").write_text(about())
    for p in PROJECTS:
        (OUT / f"project-{p['slug']}.svg").write_text(card(p))
    for p in WIP:
        (OUT / f"wip-{p['slug']}.svg").write_text(card(p, "wip"))
    print("wrote", ", ".join(sorted(f.name for f in OUT.glob("*.svg"))))


if __name__ == "__main__":
    main()
