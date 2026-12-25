"""The historical places, in the order they are built. The drawings are simple, stylised miniatures."""
import math

from shapes import P, arch, arches, at, box, circ, cyl, dome, gable, line, oval, poly, pyramid, shade, turret

BRICK, DARK, STONE, CREAM = "#c06a45", "#6b3527", "#d8d3c6", "#f7ecd6"


def shadow(r=26):
    return oval(.5, .5, 0, r, "#000", ' opacity=".13"')


def shaheed_minar():
    def frame(x, w, h):
        lean = h * .22
        bars = "".join(f"M{x + k * w:.1f},0V{-(h - lean):.1f}L{x + k * w * .8:.1f},{-h:.1f}" for k in (-1, -.33, .33, 1))
        return f'<path d="{bars}M{x - w * .8:.1f},{-h:.1f}H{x + w * .8:.1f}" stroke="#fffdf6" stroke-width="2.3" fill="none" stroke-linejoin="round"/>'
    return (box(.02, .02, .98, .98, 0, 3, "#cf7a55") + box(.1, .1, .9, .9, 3, 6, "#d98c67")
            + at(.45, .45, 6, '<circle cy="-25" r="14" fill="#cf2e2e"/>' + frame(-26, 4, 21) + frame(26, 4, 21) + frame(-15, 5, 29) + frame(15, 5, 29) + frame(0, 8, 45)))


def martyrs_memorial():
    s = ""
    for i in range(6, -1, -1):
        w, h, c = 33 - 4.2 * i, 13 + 10.5 * i, ["#e9e4d8", "#d5cfc1"][i % 2]
        s += (f'<path d="M{-w},0Q{-w * .34:.1f},{-h * .36:.1f} 0,{-h}V0z" fill="{c}" stroke="#a39c8c" stroke-width=".7"/>'
              f'<path d="M{w},0Q{w * .34:.1f},{-h * .36:.1f} 0,{-h}V0z" fill="{shade(c, .8)}" stroke="#a39c8c" stroke-width=".7"/>')
    return oval(.5, .5, 0, 34, "#b9684a") + at(.5, .5, 1, s) + poly([P(.62, .98), P(.98, .62), P(1.12, .76), P(.76, 1.12)], "#6fb9c4")


def lalbagh():
    w, s = "#e6c9a0", ""
    s += turret(.12, .12, 0, 30, 4, w, "#d9b98c") + box(.12, .12, .88, .88, 0, 22, w) + box(.09, .09, .91, .91, 22, 24, "#d9b98c")
    s += arches(3, .16, .84, .88, 2, 16, DARK) + arches(3, .16, .84, .88, 2, 16, DARK, "r")
    s += cyl(.5, .5, 24, 29, 13, 13, w) + dome(.5, .5, 29, 13, "#a9713d", 1.05)
    return s + "".join(turret(x, y, 0, 30, 4, w, "#a9713d") for x, y in ((.88, .12), (.12, .88), (.88, .88)))


def ahsan_manzil():
    c, s = "#e58a8d", ""
    s += box(.0, .2, 1, .74, 0, 28, c) + box(-.02, .18, 1.02, .76, 13, 15, "#fbe3dc") + box(-.02, .18, 1.02, .76, 28, 30, "#fbe3dc")
    s += arches(7, .02, .98, .74, 16, 10, "#8f4350") + arches(7, .02, .98, .74, 2, 9, "#8f4350") + arches(3, .24, .72, 1, 16, 10, "#8f4350", "r")
    s += cyl(.5, .47, 30, 40, 12, 12, c) + dome(.5, .47, 40, 13, "#d9757b", 1.15)
    for i in range(5):
        s += box(.36, .74, .64, 1.08 - i * .07, i * 3, i * 3 + 3, "#fbe3dc")
    return s


def curzon_hall():
    c, s = "#b9503a", ""
    s += box(.02, .3, .98, .76, 0, 24, c) + box(0, .28, 1, .78, 24, 26, "#f0d9b5") + box(.02, .3, .98, .76, 12, 13, "#f0d9b5")
    s += arches(8, .04, .96, .76, 1, 9, "#5b231c") + arches(8, .04, .96, .76, 14, 8, "#5b231c") + arches(3, .34, .72, .98, 14, 8, "#5b231c", "r")
    s += box(.36, .7, .64, .9, 0, 30, c) + arch(.42, .9, 0, .16, 22, "#5b231c")
    for x, y, z in ((.06, .34, 26), (.94, .34, 26), (.06, .72, 26), (.94, .72, 26), (.4, .84, 30), (.6, .84, 30)):
        s += cyl(x, y, z, z + 6, 3.2, 3.2, "#f0d9b5") + dome(x, y, z + 6, 4.2, c, 1)
    return s


def parliament():
    c, s = "#cfd2cf", oval(.5, .55, 0, 42, "#79bcc6")
    for x, y in ((.24, .24), (.76, .24), (.24, .76), (.76, .76)):
        s += cyl(x, y, 0, 27, 9, 9, c)
    s += box(.24, .24, .76, .76, 0, 32, c) + cyl(.5, .5, 32, 40, 14, 12, shade(c, 1.08))
    s += cyl(.24, .76, 0, 27, 9, 9, c) + cyl(.76, .76, 0, 27, 9, 9, c) + cyl(.76, .24, 0, 27, 9, 9, c)
    s += "".join(line((.24, .76, z), (.76, .76, z), "#fff", .8) + line((.76, .76, z), (.76, .24, z), "#eee", .8) for z in (9, 18, 27))
    return s + poly([P(.4, .77, 9), P(.6, .77, 9), P(.5, .77, 25)], "#4e5a5e") + circ(.77, .5, 16, 5, "#4e5a5e") + "".join(circ(x, .87, 13, 2.8, "#4e5a5e") for x in (.24, .76))


def panam_nagar():
    s = ""
    for i, (c, h) in enumerate((("#d9a066", 27), ("#b9c0a0", 22), ("#cf7f68", 31))):
        a, b = i * .33, i * .33 + .31
        s += box(a, .24, b, .74, 0, h, c) + box(a - .01, .22, b + .01, .76, h, h + 2, shade(c, .8)) + poly([P(a + .05, .74, h + 2), P(b - .05, .74, h + 2), P((a + b) / 2, .74, h + 9)], c)
        s += arches(2, a + .02, b - .02, .74, 1, 9, "#5b4035") + arches(2, a + .02, b - .02, .74, h * .52, 9, "#5b4035")
    return s + line((.05, .74, 27), (.02, .82, 14), "#5a8a48", 2.2) + circ(.03, .78, 26, 3, "#5a8a48")


def sixty_dome():
    s = turret(.02, .1, 0, 24, 5, BRICK, "#a9563a") + box(.02, .1, .98, .9, 0, 16, BRICK)
    s += arches(9, .04, .96, .9, 1, 11, DARK) + arches(6, .14, .86, .98, 1, 11, DARK, "r")
    s += "".join(dome(.13 + i * .125, .22 + j * .18, 16, 4.4, shade("#b8b0a0", 1 + .04 * ((i + j) % 2)), .9, False) for j in range(4) for i in range(7))
    return s + "".join(turret(x, y, 0, 24, 5, BRICK, "#a9563a") for x, y in ((.98, .1), (.02, .9), (.98, .9)))


def paharpur():
    c, s = "#b5683f", poly([P(-.1, -.1), P(1.1, -.1), P(1.1, 1.1), P(-.1, 1.1)], "#b08d55")
    s += box(-.1, -.1, 1.1, -.03, 0, 4, c) + box(-.1, -.1, -.03, 1.1, 0, 4, c)
    for a, b, z in ((.06, .26, 0), (.14, .31, 9), (.24, .36, 18)):
        s += box(b, a, 1 - b, 1 - a, z, z + 9, c) + box(a, b, 1 - a, 1 - b, z, z + 9, c)
    s += box(.38, .38, .62, .62, 27, 41, shade(c, .92)) + box(.44, .44, .56, .56, 41, 46, shade(c, .85))
    return s + box(1.03, -.1, 1.1, 1.1, 0, 4, c) + box(-.1, 1.03, 1.1, 1.1, 0, 4, c)


def mahasthangarh():
    c, s = "#b9713f", poly([P(0, 0), P(1, 0), P(1, 1), P(0, 1)], "#7fa850")
    s += box(0, .02, 1, .16, 0, 15, c) + cyl(.02, .1, 0, 20, 8, 7, c) + cyl(.5, .1, 0, 20, 8, 7, c) + cyl(.96, .1, 0, 20, 8, 7, c)
    s += box(.02, .1, .16, .96, 0, 13, c) + cyl(.1, .92, 0, 17, 8, 7, c)
    s += box(.4, .42, .86, .84, 0, 6, shade(c, .95)) + box(.48, .5, .78, .76, 6, 13, c) + box(.56, .56, .72, .7, 13, 19, shade(c, .95))
    return s


def kantajew():
    c, s = "#b8583a", box(-.02, -.02, 1.02, 1.02, 0, 4, "#cbb48c")
    for a, z, h, n in ((.1, 4, 20, 3), (.22, 26, 16, 3), (.34, 44, 14, 1)):
        s += box(a, a, 1 - a, 1 - a, z, z + h, c) + arches(n, a + .04, .96 - a, 1 - a, z + 1, h * .72, DARK) + arches(n, a + .04, .96 - a, 1 - a, z + 1, h * .72, DARK, "r")
        lo, hi = a - .03, 1.03 - a
        s += (f'<path d="M{P(lo, hi, z + h - 1)}Q{P(.5, hi, z + h + 6)} {P(hi, hi, z + h - 1)}Q{P(hi, .5, z + h + 6)} {P(hi, lo, z + h - 1)}L{P(lo, lo, z + h + 2)}z" fill="{shade(c, 1.15)}"/>')
    return s


def tajhat():
    c, s = "#f3efe4", ""
    s += box(0, .16, 1, .62, 0, 27, c) + box(-.02, .14, 1.02, .64, 13, 14, "#cfc6b2") + box(-.02, .14, 1.02, .64, 27, 29, "#cfc6b2")
    s += box(0, .5, .2, .8, 0, 27, c) + box(.8, .5, 1, .8, 0, 27, c)
    s += arches(4, .22, .78, .62, 15, 10, "#7b8794") + arches(4, .22, .78, .62, 2, 9, "#7b8794")
    s += "".join(arches(1, a, a + .2, .8, z, 9, "#7b8794") for a in (0, .8) for z in (2, 15)) + arches(2, .5, .8, 1, 15, 9, "#7b8794", "r")
    s += cyl(.5, .4, 29, 37, 10, 10, c) + dome(.5, .4, 37, 11, "#e0d8c4", 1.05)
    for i in range(5):
        s += box(.37, .62, .63, 1 - i * .075, i * 2.8, i * 2.8 + 2.8, "#ffffff")
    return s


def puthia():
    c = "#c4623c"

    def ratna(x, y, z, r, h):
        k = r / 32
        return box(x - k, y - k, x + k, y + k, z, z + h * .45, c) + arches(1, x - k, x + k, y + k, z, h * .4, DARK) + dome(x, y, z + h * .45, r * .95, shade(c, 1.1), h * .6 / r)
    s = box(.06, .06, .94, .94, 0, 5, "#d6b98a") + box(.14, .14, .86, .86, 5, 27, c)
    s += arches(3, .18, .82, .86, 6, 15, DARK) + arches(3, .18, .82, .86, 6, 15, DARK, "r") + box(.11, .11, .89, .89, 27, 29, shade(c, 1.12))
    return s + ratna(.22, .22, 29, 4.5, 17) + ratna(.78, .22, 29, 4.5, 17) + ratna(.5, .5, 29, 9, 36) + ratna(.22, .78, 29, 4.5, 17) + ratna(.78, .78, 29, 4.5, 17)


def choto_sona():
    c, s = "#8d8a80", ""
    s += turret(.02, .2, 0, 22, 4, c, c) + box(.02, .2, .98, .82, 0, 18, c) + box(0, .18, 1, .84, 18, 20, shade(c, .85))
    s += arches(5, .05, .95, .82, 1, 14, "#3b3733", fill=.52) + arches(3, .24, .78, .98, 1, 14, "#3b3733", "r", .5)
    s += "".join(dome(.14 + i * .18, .32 + j * .18, 20, 5.6, "#d2a441" if i == 2 else "#a19d91", .95, False) for j in range(3) for i in range(5))
    return s + "".join(turret(x, y, 0, 22, 4, c, c) for x, y in ((.98, .2), (.02, .82), (.98, .82)))


def kuthibari():
    c, s = "#d08a4e", ""
    s += box(.08, .1, .92, .82, 0, 14, c) + box(.05, .07, .95, .85, 14, 16, CREAM) + box(.14, .16, .86, .76, 16, 29, c) + box(.1, .12, .9, .8, 29, 31, CREAM)
    s += arches(6, .1, .9, .82, 1, 10, "#7a4327") + arches(4, .16, .84, .76, 17, 9, "#7a4327") + arches(4, .16, .72, .86, 17, 9, "#7a4327", "r") + arches(4, .12, .8, .92, 1, 10, "#7a4327", "r")
    s += box(.32, .3, .68, .62, 31, 39, c) + pyramid(.26, .24, .74, .68, 39, 17, "#a8432f")
    wave = " ".join(f"Q{P(.0 + i * .12 + .06, 1.02, 11 if i % 2 else 5)} {P((i + 1) * .12, 1.02, 7)}" for i in range(8))
    return s + f'<path d="M{P(0, 1.02, 0)}L{P(0, 1.02, 7)}{wave}L{P(.96, 1.02, 0)}z" fill="{CREAM}"/>'


def mujibnagar():
    walls = []
    for i in range(11):                       # walls rising round a half circle, like a sun
        a = math.pi * (1 - i / 10)
        x, y, h = math.cos(a), math.sin(a), 13 + 25 * math.sin(a) ** .8
        fx, fy = 32 * x, -13 * y
        walls.append((-y, f'<path d="M{fx * .5:.1f},{fy * .5:.1f}L{fx:.1f},{fy:.1f}V{fy - h:.1f}z" fill="{["#eee6d6", "#d9cfbb"][i % 2]}" stroke="#b7ab93" stroke-width=".6"/>'))
    walls = "".join(w for _, w in sorted(walls))
    return oval(.5, .5, 0, 38, "#c9b48a") + oval(.5, .5, 2, 33, "#dcc9a2") + at(.5, .5, 3, walls) + oval(.5, .56, 4, 14, "#c93a32")


def shalban_vihara():
    c, s = "#bd7146", poly([P(-.08, -.08), P(1.08, -.08), P(1.08, 1.08), P(-.08, 1.08)], "#86ad54")
    s += box(-.08, -.08, 1.08, .06, 0, 6, c) + box(-.08, -.08, .06, 1.08, 0, 6, c)
    s += box(.3, .4, .7, .6, 0, 9, c) + box(.4, .3, .6, .7, 0, 9, c) + box(.43, .43, .57, .57, 9, 17, shade(c, .9))
    s += box(.94, -.08, 1.08, 1.08, 0, 6, c) + box(-.08, .94, 1.08, 1.08, 0, 6, c)
    for i in range(9):
        t = -.02 + i * .12
        s += poly([P(t, 1.0, 6), P(t + .07, 1.0, 6), P(t + .07, 1.05, 6), P(t, 1.05, 6)], DARK) + poly([P(1.0, t, 6), P(1.05, t, 6), P(1.05, t + .07, 6), P(1.0, t + .07, 6)], DARK)
    return s


def keane_bridge():
    s = poly([P(.2, -.1), P(.72, -.1), P(.72, 1.1), P(.2, 1.1)], "#6fb9c4")
    red, top = "#c43f33", [(-.12, 9), (.12, 26), (.8, 26), (1.04, 9)]
    for y, w in ((.36, 1.4), (.6, 2.2)):
        s += "".join(line((a[0], y, a[1]), (b[0], y, b[1]), red, w) for a, b in zip(top, top[1:]))
        for i in range(5):
            x = .12 + i * .17
            s += line((x, y, 9), (x, y, 26), red, w * .7) + (line((x, y, 26), (x + .17, y, 9), red, w * .6) if i < 4 else "")
        if y < .5:
            s += box(-.12, .36, 1.04, .6, 6, 9, "#8e8b85") + "".join(line((x, .36, 26), (x, .6, 26), red, 1.2) for x in (.12, .46, .8))
    s += box(.3, .44, .36, .52, 0, 6, STONE) + box(.6, .44, .66, .52, 0, 6, STONE)
    return s + box(-.1, .84, .1, 1.04, 0, 30, "#cf8a5d") + circ(0, 1.04, 23, 3.6, "#fff", ' stroke="#6b3527"') + pyramid(-.14, .8, .14, 1.08, 30, 11, "#a83d30")


def shashi_lodge():
    c, s = "#ecc76a", ""
    s += box(0, .16, 1, .66, 0, 20, c) + box(-.02, .14, 1.02, .68, 20, 23, CREAM) + arches(8, .02, .98, .66, 1, 14, "#8d6a37") + arches(4, .18, .64, 1, 1, 14, "#8d6a37", "r")
    s += box(.36, .56, .64, .78, 0, 25, c) + arches(2, .38, .62, .78, 1, 16, "#8d6a37") + poly([P(.34, .78, 25), P(.66, .78, 25), P(.5, .78, 34)], CREAM)
    return s + oval(.62, 1.0, 0, 9, "#d8d0bd") + oval(.62, 1.0, 1, 7, "#6fb9c4") + line((.62, 1.0, 1), (.62, 1.0, 13), "#fff", 2.4) + circ(.62, 1.0, 15, 1.9, "#fff")


def chandanpura():
    w, s = "#fbf6ea", ""
    cols = ["#3e9a8f", "#d9574a", "#e8b23c", "#3f77b5", "#8a5aa5"]
    s += turret(.08, .08, 0, 46, 3.4, w, cols[0]) + box(.08, .08, .92, .92, 0, 18, w) + box(.05, .05, .95, .95, 18, 20, cols[2])
    s += arches(4, .12, .88, .92, 1, 13, cols[0]) + arches(4, .12, .88, .92, 1, 13, cols[3], "r")
    for i, (x, y) in enumerate(((.24, .24), (.5, .2), (.76, .24), (.2, .5), (.8, .5))):
        s += dome(x, y, 20, 5.5, cols[i % 5], 1.1)
    s += cyl(.5, .5, 20, 28, 11, 11, w) + dome(.5, .5, 28, 12, "#2f8f84", 1.1)
    for i, (x, y) in enumerate(((.24, .76), (.5, .8), (.76, .76))):
        s += dome(x, y, 20, 5.5, cols[(i + 1) % 5], 1.1)
    return s + "".join(turret(x, y, 0, 46, 3.4, w, k) for x, y, k in ((.92, .08, cols[1]), (.08, .92, cols[3]), (.92, .92, cols[4])))


def ramu():
    s, wood = shadow(), "#8a4b2c"
    for a, z in ((.08, 6), (.2, 21), (.32, 34)):
        s += box(a, a - .04, .86 - a * .6, .84 - a, z - (6 if z == 6 else 3), z + 8, wood)
        s += pyramid(a - .08, a - .12, .94 - a * .6, .92 - a, z + 8, 10, "#a83d30")
    g = "#e2b13c"
    s += cyl(.88, .88, 0, 4, 13, 13, "#f7ecd6") + cyl(.88, .88, 4, 9, 11, 9, g) + dome(.88, .88, 9, 9, g, 1.2, False) + at(.88, .88, 18, f'<path d="M-3.4,0L0,-22L3.4,0z" fill="{shade(g, 1.08)}"/>')
    return s


def oxford_mission():
    c, s = "#b8472f", ""
    s += box(.06, .04, .24, .22, 0, 50, c) + arches(1, .08, .22, .22, 34, 11, DARK) + arches(1, .08, .22, .24, 34, 11, DARK, "r") + pyramid(.03, .01, .27, .25, 50, 13, "#7c3425")
    s += box(.1, .3, 1, .84, 0, 15, c) + box(.18, .38, .94, .76, 15, 27, c) + gable(.18, .38, .94, .76, 27, 13, "#8f3a29", c)
    s += arches(7, .12, .98, .84, 1, 11, "#f3dcb6") + arches(7, .2, .92, .76, 17, 7, "#f3dcb6") + arches(3, .34, .8, 1, 1, 11, "#f3dcb6", "r")
    return s + line((.94, .57, 40), (.94, .57, 48), "#f7ecd6", 1.6) + line((.94, .61, 45), (.94, .53, 45), "#f7ecd6", 1.6)


# (name, Bangla name, district, position, drawing)
# position is (lat, lon) on the big map, or ("dhaka", x, y) in the round Dhaka close-up
SITES = [
    ("Shaheed Minar", "কেন্দ্রীয় শহীদ মিনার", "Dhaka", ("dhaka", -118, 40), shaheed_minar),
    ("Martyrs' Memorial", "জাতীয় স্মৃতিসৌধ", "Savar, Dhaka", ("dhaka", -84, -62), martyrs_memorial),
    ("Sixty Dome Mosque", "ষাট গম্বুজ মসজিদ", "Bagerhat", (22.674, 89.742), sixty_dome),
    ("Lalbagh Fort", "লালবাগ কেল্লা", "Dhaka", ("dhaka", -62, 118), lalbagh),
    ("Paharpur", "পাহাড়পুর বৌদ্ধবিহার", "Naogaon", (25.031, 88.92), paharpur),
    ("Mujibnagar Memorial", "মুজিবনগর স্মৃতিসৌধ", "Meherpur", (23.64, 88.62), mujibnagar),
    ("Ahsan Manzil", "আহসান মঞ্জিল", "Dhaka", ("dhaka", 44, 122), ahsan_manzil),
    ("Kantajew Temple", "কান্তজীউ মন্দির", "Dinajpur", (25.79, 88.667), kantajew),
    ("Shalban Vihara", "শালবন বিহার", "Cumilla", (23.426, 91.137), shalban_vihara),
    ("Curzon Hall", "কার্জন হল", "Dhaka", ("dhaka", 118, 44), curzon_hall),
    ("Keane Bridge", "ক্বীন ব্রিজ", "Sylhet", (24.888, 91.868), keane_bridge),
    ("Mahasthangarh", "মহাস্থানগড়", "Bogura", (24.961, 89.44), mahasthangarh),
    ("Chandanpura Mosque", "চন্দনপুরা মসজিদ", "Chattogram", (22.352, 91.838), chandanpura),
    ("Parliament House", "জাতীয় সংসদ ভবন", "Dhaka", ("dhaka", 84, -58), parliament),
    ("Puthia Temples", "পুঠিয়া মন্দির", "Rajshahi", (24.33, 88.8), puthia),
    ("Tajhat Palace", "তাজহাট জমিদার বাড়ি", "Rangpur", (25.725, 89.28), tajhat),
    ("Shashi Lodge", "শশী লজ", "Mymensingh", (24.765, 90.405), shashi_lodge),
    ("Oxford Mission", "অক্সফোর্ড মিশন গির্জা", "Barishal", (22.695, 90.362), oxford_mission),
    ("Choto Sona Mosque", "ছোট সোনা মসজিদ", "Chapainawabganj", (24.79, 88.2), choto_sona),
    ("Shilaidaha Kuthibari", "শিলাইদহ কুঠিবাড়ি", "Kushtia", (23.92, 89.22), kuthibari),
    ("Ramu Monasteries", "রামু বৌদ্ধবিহার", "Cox's Bazar", (21.43, 92.1), ramu),
    ("Panam Nagar", "পানাম নগর", "Sonargaon, Narayanganj", ("dhaka", 150, -40), panam_nagar),
]

# shorter names and small shifts so the labels on the crowded side of the map stay apart: (text, dx)
LABELS = {
    "Kantajew Temple": ("Kantajew", -8), "Tajhat Palace": ("Tajhat", 10), "Paharpur": ("Paharpur", -12),
    "Mahasthangarh": ("Mahasthangarh", 18), "Puthia Temples": ("Puthia", -6), "Choto Sona Mosque": ("Choto Sona", 4),
    "Shilaidaha Kuthibari": ("Shilaidaha", 14), "Mujibnagar Memorial": ("Mujibnagar", -4),
    "Sixty Dome Mosque": ("Sixty Dome", -10), "Oxford Mission": ("Oxford Mission", 16),
    "Parliament House": ("Parliament", -6), "Panam Nagar": ("Panam Nagar", 4),
}
