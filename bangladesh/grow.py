#!/usr/bin/env python3
"""Draws this repo's study streak as a map of Bangladesh (one SVG, no dependencies).

    python bangladesh/grow.py                 real history  -> bangladesh/out/bangladesh.svg
    python bangladesh/grow.py --demo 60       pretend you have studied for 60 days
"""
import argparse
import json
import math
import random
import re
import subprocess
from collections import defaultdict
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

from shapes import circ, cyl, flame, house, oval, tree
from sites import LABELS, SITES

# ------------------------------------------------------------------ settings
TIMEZONE = "Asia/Dhaka"          # a "day" starts and ends at midnight here
DAYS_PER_SITE = 5                # study days in a row that build one historical place
CHAPTERS = 19
IGNORED = ("bangladesh/", ".github/", "README.md", ".gitignore", "LICENSE")

# matches 05_decision_trees.ipynb, 05/, ch5/, chapter-05/, Chapter 5/ ...
CHAPTER_RE = re.compile(r"^(?:(?:ch|chap|chapter)[\s_.-]*0*(\d{1,2})|0*(\d{1,2})[\s_.-])(?!\d)", re.I)


def chapter_of(path):
    for part in path.split("/"):
        m = CHAPTER_RE.match(part) or re.match(r"^0*(\d{1,2})()$", part)
        if m:
            n = int(m.group(1) or m.group(2))
            if 1 <= n <= CHAPTERS:
                return n
    return None


# ------------------------------------------------------------------- history
def read_history():
    """{date: {"commits": n, "chapters": set}} for commits that hold real study work."""
    has_commits = subprocess.run(["git", "rev-parse", "--verify", "-q", "HEAD"],
                                 capture_output=True).returncode == 0
    if not has_commits:
        return {}
    log = subprocess.run(
        ["git", "-c", "core.quotepath=false", "log", "--no-merges", "--name-only",
         "--format=%x01%aI%x02%an"],
        capture_output=True, text=True, encoding="utf-8", check=True).stdout
    days = defaultdict(lambda: {"commits": 0, "chapters": set()})
    for entry in log.split("\x01")[1:]:
        head, *files = entry.splitlines()
        when, author = head.split("\x02")
        files = [f for f in files if f and not f.startswith(IGNORED)]
        if not files or author.endswith("[bot]"):
            continue
        day = datetime.fromisoformat(when).astimezone(ZoneInfo(TIMEZONE)).date()
        days[day]["commits"] += 1
        days[day]["chapters"] |= {c for c in map(chapter_of, files) if c}
    return dict(days)


def demo_history(n, today):
    rng, days = random.Random(4), {}
    for i in range(n):
        if rng.random() < 0.06 and i < n - 4:
            continue
        days[today - timedelta(days=n - 1 - i)] = {
            "commits": rng.choice([1, 1, 1, 2, 2, 3, 5]), "chapters": {min(19, 1 + i // 7)}}
    return days


def streaks(days, today):
    """(current, best, {date: position inside its streak}). Today not done yet is still alive."""
    pos = {}
    for d in sorted(days):
        pos[d] = pos.get(d - timedelta(days=1), 0) + 1
    current = pos.get(today) or pos.get(today - timedelta(days=1)) or 0
    return current, max(pos.values(), default=0), pos


def building(days, today):
    """(places finished, days done on the next one).

    Every DAYS_PER_SITE days in a row finish a place. Finished places stay for good;
    if a streak breaks, the unfinished one starts again.
    """
    current, _, pos = streaks(days, today)
    return sum(p % DAYS_PER_SITE == 0 for p in pos.values()), current % DAYS_PER_SITE


# ----------------------------------------------------------------------- map
W, H = 1200, 940
MAP = json.loads((Path(__file__).parent / "map.json").read_text())
KX, KY, X0, Y0 = 142.0, 131.0, 70, 74          # pixels per degree, and the top left corner
DHAKA = (23.79, 90.4)
CLOSE = (978, 536, 206, 178)                   # the round Dhaka close-up: centre and radii


def xy(lat, lon):
    return X0 + (lon - 88.0) * KX, Y0 + (26.64 - lat) * KY


def trace(points, dy=0, close=True):
    p = [xy(lat, lon) for lon, lat in points]
    return "M" + "L".join(f"{x:.1f},{y + dy:.1f}" for x, y in p) + ("z" if close else "")


def inside(x, y, ring):
    hit = False
    for (x1, y1), (x2, y2) in zip(ring, ring[1:] + ring[:1]):
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            hit = not hit
    return hit


def near(x, y, p, q, d):
    vx, vy = q[0] - p[0], q[1] - p[1]
    t = max(0, min(1, ((x - p[0]) * vx + (y - p[1]) * vy) / ((vx * vx + vy * vy) or 1)))
    return math.hypot(x - p[0] - t * vx, y - p[1] - t * vy) < d


def homesteads(n):
    """The first n village spots: on land, off the rivers, clear of the historical places."""
    ring = [xy(lat, lon) for lon, lat in MAP["land"][0]]
    segs = [(xy(a[1], a[0]), xy(b[1], b[0])) for _, r in MAP["rivers"] for a, b in zip(r, r[1:])]
    big = [xy(*pos) for *_, pos, _ in SITES if pos[0] != "dhaka"]
    rng, out, gap, misses = random.Random(1971), [], 30, 0
    while len(out) < n and gap > 7:
        x, y = rng.uniform(X0, X0 + 670), rng.uniform(Y0, Y0 + 790)
        dx, dy = xy(*DHAKA)
        ok = (inside(x, y, ring) and inside(x - 9, y + 4, ring) and inside(x + 9, y + 4, ring)
              and all(math.hypot(x - a, y - b) >= gap for a, b in out)
              and math.hypot(x - dx, y - dy) > 34
              and not any(abs(x - a) < 50 and -54 < y - b < 44 for a, b in big)
              and not any(near(x, y, p, q, 9) for p, q in segs))
        if ok:
            out.append((x, y))
            misses = 0
        else:
            misses += 1
            if misses > 1500:
                gap, misses = gap - 3, 0
    return out


# ------------------------------------------------------------------- drawing
def label(text, x, y, ink, halo, size=15):
    return (f'<text class="s" x="{x:.0f}" y="{y:.0f}" font-size="{size}" font-weight="600" text-anchor="middle" fill="{ink}" '
            f'stroke="{halo}" stroke-width="4" stroke-linejoin="round" paint-order="stroke">{text}</text>')


def shikha_anirban(streak):
    """The eternal flame. It never goes out: the streak only decides how tall it burns."""
    s = oval(.5, .5, 0, 46, "#b9604a") + cyl(.5, .5, 0, 4, 41, 41, "#e9dfcb") + cyl(.5, .5, 4, 8, 32, 32, "#f7efdf")
    s += oval(.5, .5, 8, 26, "#7fc3cb") + cyl(.5, .5, 8, 14, 15, 13, "#e9dfcb") + oval(.5, .5, 14, 9, "#5d4a3a")
    size = .85 if streak == 0 else min(3.2, 1.35 + streak * .06)
    return s + circ(.5, .5, 14 + 9 * size, 20 * size ** .7, "#ffc45c", ' opacity=".28" class="glow"') + flame(.5, .5, 13, size)


def place(draw, x, y, k, progress=1.0, n=0):
    """One historical place. While being built it rises out of its bamboo scaffolding."""
    body = draw()
    if progress < 1:
        top = 22 - 88 * progress
        poles = "".join(f'<path d="M{px},{14 - abs(px) * .3:.0f}V-52" />' for px in (-36, -18, 0, 18, 36))
        rails = "".join(f'<path d="M-40,{ry}H40"/>' for ry in (-8, -24, -40))
        body = (f'<clipPath id="up{n}"><rect x="-60" y="{top:.1f}" width="120" height="100"/></clipPath>'
                f'<ellipse cy="16" rx="38" ry="16" fill="#c9a86a"/><g clip-path="url(#up{n})">{body}</g>'
                f'<g stroke="#a9793a" stroke-width="1.7" fill="none" opacity=".9">{poles}{rails}</g>')
    return f'<g transform="translate({x:.1f},{y - 16 * k:.1f}) scale({k})">{body}</g>'


def render(days, today, demo=False):
    current, best, _ = streaks(days, today)
    built, step = building(days, today)
    built = min(built, len(SITES))
    if built == len(SITES):
        step = 0
    awake = current > 0
    ink, soft = ("#17423f", "#386460") if awake else ("#f5ecd8", "#b7c6d8")
    halo = "#e6f0cf" if awake else "#1d2f45"
    sea = ("#c4e6df", "#79c0c0") if awake else ("#223453", "#17223c")
    rng = random.Random(7)

    # country
    coast = "".join(trace(r) for r in MAP["land"])
    slab = "".join(f'<path d="{"".join(trace(r, d) for r in MAP["land"])}" fill="{c}"/>' for d, c in ((20, "#5ba7a8"), (13, "#8a6238"), (7, "#a97c49")))
    rivers = "".join(f'<path d="{trace(r, close=False)}" stroke-width="{7 if w == 3 else 3.2}"/>' for w, r in MAP["rivers"])
    land = (f'<g class="land">{slab}<path d="{coast}" fill="#9cc466" stroke="#e8d79f" stroke-width="2.5" stroke-linejoin="round"/>'
            f'<g clip-path="url(#bd)" fill="none" stroke="#74bfc6" stroke-linecap="round" stroke-linejoin="round">{rivers}</g></g>')

    # everything standing on the map, drawn from north to south
    items, names = [], ""
    study = sorted(days)
    for i, (x, y) in enumerate(homesteads(len(study))):
        n = days[study[i]]["commits"]
        size = 0 if n == 1 else 1 if n < 4 else 2
        roof = random.Random(study[i].toordinal()).randrange(4)
        items.append((y, f'<g transform="translate({x:.1f},{y - 7:.1f}) scale(.42)"><use href="#t{i % 2}"/><use href="#h{size}{roof}"/></g>'))
    close_items = []
    cx, cy, rx, ry = CLOSE
    for i, (name, _, _, pos, draw) in enumerate(SITES):
        city = pos[0] == "dhaka"
        x, y = (cx + pos[1], cy + pos[2]) if city else xy(*pos)
        k = .92 if city else .9
        if i < built:
            art = place(draw, x, y, k)
        elif i == built and step:
            art = place(draw, x, y, k, step / DAYS_PER_SITE, i)
        else:
            art = f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="none" stroke="{halo}" stroke-width="2.4" stroke-dasharray="3 2.6"/>'
        (close_items if city else items).append((y, art))
        if i < built or (i == built and step):
            short, shift = LABELS.get(name, (name, 0))
            names += label(short, x + shift, y + 34, ink, halo)
            if i == built:
                names += label(f"day {step} of {DAYS_PER_SITE}", x + shift, y + 50, ink, halo, 13)
    dx, dy = xy(*DHAKA)
    items.append((dy, f'<circle cx="{dx:.1f}" cy="{dy:.1f}" r="17" fill="{halo}" stroke="#c93a32" stroke-width="3"/>'
                      f'<g transform="translate({dx - 0:.1f},{dy - 5:.1f}) scale(.95)">{flame(.5, .5, 0, 1)}</g>'))
    close_items.append((cy, f'<g transform="translate({cx},{cy - 22}) scale(1.12)">{shikha_anirban(current)}</g>'))
    names += label("Shikha Anirban", cx, cy + 42, "#b3271f" if awake else "#ffb27a", halo, 17)
    items = "".join(a for _, a in sorted(items, key=lambda t: t[0]))
    close_items = "".join(a for _, a in sorted(close_items, key=lambda t: t[0]))
    disc = (f'<path d="M{dx + 16:.0f},{dy - 7:.0f}L{cx - 40},{cy - ry + 3}M{dx + 14:.0f},{dy + 11:.0f}L{cx - 130},{cy + ry - 42}" stroke="#c93a32" stroke-width="2" stroke-dasharray="2 6" stroke-linecap="round"/>'
            f'<g class="land"><ellipse cx="{cx}" cy="{cy + 16}" rx="{rx}" ry="{ry}" fill="#8a6238"/><ellipse cx="{cx}" cy="{cy + 8}" rx="{rx}" ry="{ry}" fill="#a97c49"/>'
            f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#a6cb70" stroke="#c93a32" stroke-width="3"/>'
            f'<path clip-path="url(#dk)" d="M{cx - rx},{cy + 62}q70,34 100,96t130,46" stroke="#74bfc6" stroke-width="15" fill="none"/></g>')

    # words
    if not days:
        note = "The flame is waiting for the first notebook."
    elif not awake:
        note = f"Quiet for {(today - max(days)).days} days. One commit brings dawn."
    elif today in days:
        note = "Studied today. The flame is well fed."
    else:
        note = "Not studied yet today. Keep the flame high."
    if built == len(SITES):
        goal = "All of the places are built."
    else:
        left = DAYS_PER_SITE - step
        goal = f"{left} more {'day' if left == 1 else 'days'} in a row: {SITES[built][0]}"
    done = len({c for d in days.values() for c in d["chapters"]})
    seen = {c for d in days.values() for c in d["chapters"]}
    tx = 772
    bar = "".join(f'<rect x="{tx + i * 21}" y="892" width="15" height="13" rx="3" fill="{"#c93a32" if i + 1 in seen else ink}" opacity="{1 if i + 1 in seen else .2}"/>' for i in range(CHAPTERS))
    stats = "".join(f'<text class="s" x="{x}" y="800" font-size="36" font-weight="700" fill="{ink}">{v}</text><text class="s" x="{x}" y="824" font-size="16" fill="{soft}">{t}</text>'
                    for x, v, t in ((tx, current, "day streak"), (tx + 112, best, "best"), (tx + 192, len(days), "days studied"), (tx + 306, f"{built}/{len(SITES)}", "places")))
    waves = "".join(f'<path class="wave" style="animation-delay:-{rng.random() * 6:.1f}s" d="M{a},{b}q6,-4 12,0t12,0"/>' for a, b in
                    [(rng.randrange(250, 640), rng.randrange(790, 920)) for _ in range(11)] + [(rng.randrange(20, 110), rng.randrange(480, 900)) for _ in range(5)])
    boat = ('<g class="float"><path d="M-30,-4Q0,12 30,-4L34,-12Q0,2 -34,-12z" fill="#5a3b2b"/><path d="M-13,-3Q-12,-18 1,-18T14,-3Q0,1 -13,-3z" fill="#d9b06a"/>'
            '<path d="M22,-6L26,-34" stroke="#5a3b2b" stroke-width="2"/></g>')
    stars = "" if awake else "".join(f'<circle cx="{rng.randrange(420, 1190)}" cy="{rng.randrange(8, 60)}" r="{rng.choice([1, 1.4, 2])}" fill="#fff" opacity=".7"/>' for _ in range(26))
    defs = ("".join(f'<g id="h{s}{r}">{house(s, r)}</g>' for s in range(3) for r in range(4))
            + f'<g id="t0">{tree(.02, .3, 1.1)}</g><g id="t1">{tree(.95, .1, .9, "#3f7d4c")}</g>')
    alt = f"Map of Bangladesh. Streak {current}, best {best}, {len(days)} days studied, {built} of {len(SITES)} historical places built, {done} of {CHAPTERS} chapters started."

    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{alt}">
<style>
svg{{--win:{"#ffd977" if awake else "#ffcf6b"}}}
.s{{font-family:ui-sans-serif,'Segoe UI',Helvetica,Arial,sans-serif}}
.b{{font-family:'Noto Serif Bengali','Noto Sans Bengali','Kohinoor Bangla','Bangla Sangam MN','Nirmala UI',Vrinda,serif}}
.fl{{animation:fl .9s ease-in-out infinite alternate}}.glow{{animation:gl 1.8s ease-in-out infinite alternate}}
.float{{animation:ft 5s ease-in-out infinite alternate}}.wave{{animation:wv 6s ease-in-out infinite}}
{"" if awake else ".land,.dim{filter:brightness(.55) saturate(.75)}"}
@keyframes fl{{from{{transform:scale(1,.9)}}to{{transform:scale(.93,1.08)}}}}
@keyframes gl{{to{{opacity:.12}}}}
@keyframes ft{{to{{transform:translateY(-6px)}}}}
@keyframes wv{{50%{{opacity:.15;transform:translateX(8px)}}}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
<defs>{defs}<linearGradient id="sea" x2="0" y2="1"><stop stop-color="{sea[0]}"/><stop offset="1" stop-color="{sea[1]}"/></linearGradient>
<clipPath id="card"><rect width="{W}" height="{H}" rx="20"/></clipPath><clipPath id="bd"><path d="{coast}"/></clipPath><clipPath id="dk"><ellipse cx="{cx}" cy="{cy}" rx="{rx - 1}" ry="{ry - 1}"/></clipPath></defs>
<g clip-path="url(#card)"><rect width="{W}" height="{H}" fill="url(#sea)"/>{stars}<g stroke="#fff" stroke-width="1.8" fill="none" opacity=".6">{waves}</g>
{land}<g class="dim">{items}</g>{disc}<g{"" if awake else ' class="night"'}>{close_items}</g>
<g transform="translate(455,872)">{boat}</g><g transform="translate(610,905) scale(-.75,.75)">{boat}</g>{names}
<text class="b" x="{tx}" y="96" font-size="58" font-weight="700" fill="{ink}">বাংলাদেশ</text>
<text class="s" x="{tx}" y="132" font-size="20" fill="{soft}">built one study streak at a time{" (demo)" if demo else ""}</text>
{stats}<text class="s" x="{tx}" y="866" font-size="18" font-weight="600" fill="{ink}">{goal}</text>{bar}
<text class="s" x="{tx}" y="926" font-size="15" fill="{soft}">{done} of {CHAPTERS} chapters started</text>
<text class="s" x="{tx}" y="166" font-size="18" font-weight="600" fill="{ink}">{note}</text></g></svg>
'''


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--demo", type=int, metavar="DAYS", help="draw a pretend history of this many days")
    ap.add_argument("--today", type=date.fromisoformat, help="pretend today is YYYY-MM-DD")
    ap.add_argument("--out", type=Path, default=Path(__file__).parent / "out" / "bangladesh.svg")
    a = ap.parse_args()
    today = a.today or datetime.now(ZoneInfo(TIMEZONE)).date()
    days = read_history() if a.demo is None else demo_history(a.demo, today)
    a.out.parent.mkdir(parents=True, exist_ok=True)
    a.out.write_text(render(days, today, a.demo is not None), encoding="utf-8")
    print(f"{len(days)} study days, streak {streaks(days, today)[0]} -> {a.out}")


if __name__ == "__main__":
    main()
