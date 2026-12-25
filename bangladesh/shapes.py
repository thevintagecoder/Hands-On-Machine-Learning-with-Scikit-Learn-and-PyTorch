"""Small isometric building blocks. One tile is the unit square; z is height in pixels."""

TW, TH = 32, 16                  # half width / half height of one tile


def P(x, y, z=0):
    return f"{(x - y) * TW:.1f},{(x + y) * TH - z:.1f}"


def poly(pts, fill, extra=""):
    return f'<path d="M{" ".join(pts)}z" fill="{fill}"{extra}/>'


def shade(color, f):
    rgb = [int(color[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{max(0, min(255, round(c * f))):02x}" for c in rgb)


def box(x0, y0, x1, y1, z0, z1, c, top=None):
    return (poly([P(x0, y1, z0), P(x1, y1, z0), P(x1, y1, z1), P(x0, y1, z1)], c)
            + poly([P(x1, y1, z0), P(x1, y0, z0), P(x1, y0, z1), P(x1, y1, z1)], shade(c, .78))
            + poly([P(x0, y0, z1), P(x1, y0, z1), P(x1, y1, z1), P(x0, y1, z1)], top or shade(c, 1.1)))


def gable(x0, y0, x1, y1, z, h, c, wall):
    m, o = (y0 + y1) / 2, .05
    return (poly([P(x1, y0, z), P(x1, y1, z), P(x1, m, z + h)], shade(wall, .78))
            + poly([P(x0 - o, y0 - o, z - 1), P(x1 + o, y0 - o, z - 1), P(x1 + o, m, z + h), P(x0 - o, m, z + h)], shade(c, .7))
            + poly([P(x0 - o, y1 + o, z - 2), P(x1 + o, y1 + o, z - 2), P(x1 + o, m, z + h), P(x0 - o, m, z + h)], c))


def pyramid(x0, y0, x1, y1, z, h, c):
    a = P((x0 + x1) / 2, (y0 + y1) / 2, z + h)
    return poly([P(x0, y1, z), P(x1, y1, z), a], c) + poly([P(x1, y1, z), P(x1, y0, z), a], shade(c, .75))


def circ(x, y, z, r, c, extra=""):
    cx, cy = P(x, y, z).split(",")
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{c}"{extra}/>'


def oval(x, y, z, r, c, extra=""):
    cx, cy = P(x, y, z).split(",")
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r / 2:.1f}" fill="{c}"{extra}/>'


def line(a, b, c, w=1.5, extra=""):
    return f'<path d="M{P(*a)}L{P(*b)}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" fill="none"{extra}/>'


def cyl(x, y, z0, z1, r0, r1, c):
    """Upright round tower, r0 at the foot and r1 at the top."""
    cx, b = map(float, P(x, y, z0).split(","))
    t = b - (z1 - z0)
    body = f"M{cx - r0:.1f},{b:.1f}A{r0},{r0 / 2} 0 0 0 {cx + r0:.1f},{b:.1f}L{cx + r1:.1f},{t:.1f}H{cx - r1:.1f}z"
    side = f"M{cx + r0 * .2:.1f},{b + r0 / 2 - .2:.1f}A{r0},{r0 / 2} 0 0 0 {cx + r0:.1f},{b:.1f}L{cx + r1:.1f},{t:.1f}H{cx + r1 * .2:.1f}z"
    return (f'<path d="{body}" fill="{c}"/><path d="{side}" fill="{shade(c, .8)}"/>' + oval(x, y, z1, r1, shade(c, 1.1)))


def flame(x, y, z, s):
    cx, cy = P(x, y, z).split(",")
    drop = "M0,0C-7,-1 -6,-9 0,-17C6,-9 7,-1 0,0z"
    return (f'<g transform="translate({cx},{cy}) scale({s:.2f})"><g class="fl">'
            f'<path d="{drop}" fill="#f0772b"/><path d="{drop}" fill="#ffd45c" transform="scale(.55)"/></g></g>')


def tree(x, y, s=1.0, c="#4f8a4a"):
    return (oval(x, y, 0, 7 * s, "#000", ' opacity=".14"') + line((x, y, 0), (x, y, 11 * s), "#7a5436", 2.4 * s)
            + circ(x, y, 17 * s, 8 * s, shade(c, .85)) + circ(x, y, 20 * s, 6 * s, c)
            + circ(x - .04, y + .04, 22 * s, 3 * s, shade(c, 1.2)))


def palm(x, y, s=1.0):
    cx, cy = P(x, y, 30 * s).split(",")
    leaves = "".join(f'<path d="M0,0Q{dx * .6:.0f},{dy - 7} {dx},{dy}Q{dx * .5:.0f},{dy - 2} 0,0z" fill="{c}"/>'
                     for dx, dy, c in [(-14, 6, "#3f7d4c"), (14, 6, "#3f7d4c"), (-11, -3, "#5a9c58"), (12, -3, "#5a9c58"), (2, 11, "#4c8d50")])
    return (oval(x, y, 0, 6 * s, "#000", ' opacity=".14"') + line((x, y, 0), (x, y, 30 * s), "#8a6442", 2.6 * s)
            + f'<g transform="translate({cx},{cy}) scale({s})">{leaves}</g>')


WALL, WIN = "#f4e3c3", "#5d6f86"
ROOFS = ["#c8553d", "#2f7f86", "#dd9a34", "#7b4b73"]


def window(x, y, z, face="l"):
    a, b = (.09, 0) if face == "l" else (0, -.09)
    return poly([P(x, y, z), P(x + a, y + b, z), P(x + a, y + b, z + 6), P(x, y, z + 6)], "var(--win)")


def house(size, roof):
    c, w = ROOFS[roof], WALL if roof % 2 else "#ecd2ac"
    if size == 0:                                   # cottage: 1 commit that day
        return (box(.22, .28, .74, .72, 0, 13, w) + gable(.22, .28, .74, .72, 13, 13, c, w)
                + poly([P(.32, .72), P(.42, .72), P(.42, .72, 9), P(.32, .72, 9)], "#7a5436") + window(.55, .72, 4))
    if size == 1:                                   # house: 2-3 commits
        return (box(.16, .22, .82, .74, 0, 20, w) + gable(.16, .22, .82, .74, 20, 15, c, w)
                + poly([P(.42, .74), P(.54, .74), P(.54, .74, 11), P(.42, .74, 11)], "#7a5436")
                + window(.24, .74, 8) + window(.64, .74, 8) + window(.82, .53, 8, "r"))
    return (box(.14, .18, .84, .78, 0, 34, w) + box(.12, .16, .86, .80, 16, 18, shade(c, .9))   # manor: 4+
            + box(.14, .18, .84, .78, 18, 34, w) + pyramid(.08, .12, .90, .84, 34, 22, c)
            + poly([P(.42, .78), P(.55, .78), P(.55, .78, 11), P(.42, .78, 11)], "#7a5436")
            + "".join(window(x, .78, z) for x in (.22, .66) for z in (6, 23)) + window(.44, .78, 23)
            + window(.84, .6, 23, "r") + window(.84, .38, 23, "r"))


def at(x, y, z, inner):
    cx, cy = P(x, y, z).split(",")
    return f'<g transform="translate({cx},{cy})">{inner}</g>'


def dome(x, y, z, r, c, h=1.0, tip=True):
    top = r * h
    s = (f'<path d="M{-r},0C{-r * 1.05:.1f},{-top * .75:.1f} {-r * .35:.1f},{-top:.1f} 0,{-top * 1.08:.1f}C{r * .35:.1f},{-top:.1f} {r * 1.05:.1f},{-top * .75:.1f} {r},0A{r},{r / 2} 0 0 1 {-r},0z" fill="{c}"/>'
         f'<path d="M{r * .15:.1f},{-top * 1.05:.1f}C{r * .5:.1f},{-top * .95:.1f} {r * 1.05:.1f},{-top * .7:.1f} {r},0A{r},{r / 2} 0 0 1 {r * .35:.1f},{r * .47:.1f}C{r * .6:.1f},{-top * .4:.1f} {r * .45:.1f},{-top * .8:.1f} {r * .15:.1f},{-top * 1.05:.1f}z" fill="{shade(c, .8)}"/>')
    if tip:
        s += f'<path d="M0,{-top:.1f}v{-max(3, r * .5):.1f}" stroke="#d9a62e" stroke-width="{max(1, r * .12):.1f}"/>'
    return at(x, y, z, s)


def arch(x, y, z, w, h, c, face="l"):
    """Pointed opening on the left (y = const) or right (x = const) face."""
    q = (lambda t, k: P(x + t * w, y, z + k * h)) if face == "l" else (lambda t, k: P(x, y - t * w, z + k * h))
    return poly([q(0, 0), q(1, 0), q(1, .62), q(.82, .87), q(.5, 1), q(.18, .87), q(0, .62)], c)


def arches(n, a, b, fixed, z, h, c, face="l", fill=.6):
    """n arches evenly spaced between a and b along one face."""
    step = (b - a) / n
    s = ""
    for i in range(n):
        t = a + step * (i + (1 - fill) / 2)
        s += arch(t, fixed, z, step * fill, h, c) if face == "l" else arch(fixed, a + b - t, z, step * fill, h, c, "r")
    return s


def turret(x, y, z0, z1, r, c, cap):
    return cyl(x, y, z0, z1, r, r * .85, c) + dome(x, y, z1, r, cap, 1.1)
