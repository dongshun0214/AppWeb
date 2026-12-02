"""Generate the decorative background pieces used by the AppWeb site.

Usage (from the repo root):  python3 tools/make_bg.py
Writes assets/bg/<app>/<piece>.svg   (pieces: tl, tr, bl, br = corners, ml, mr = desktop sides)
Everything here is original artwork drawn with plain SVG shapes.
"""
import math
import os
import random

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "bg")


def f(v):
    return f"{v:.1f}".rstrip("0").rstrip(".")


def svg(w, h, body, defs=""):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">'
        f"<defs>{defs}</defs>{body}</svg>"
    )


def save(app, piece, w, h, body, defs=""):
    d = os.path.join(OUT, app)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, piece + ".svg"), "w", encoding="utf-8") as fh:
        fh.write(svg(w, h, body, defs))


def smooth_closed(pts):
    n = len(pts)
    d = f"M{f(pts[0][0])} {f(pts[0][1])}"
    for i in range(n):
        p0, p1, p2, p3 = pts[(i - 1) % n], pts[i], pts[(i + 1) % n], pts[(i + 2) % n]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f" C{f(c1[0])} {f(c1[1])} {f(c2[0])} {f(c2[1])} {f(p2[0])} {f(p2[1])}"
    return d + "Z"


def blob(cx, cy, r, seed, fill, op=1, n=8, var=0.16, extra=""):
    rnd = random.Random(seed)
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n
        rr = r * (1 + rnd.uniform(-var, var))
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    return f'<path d="{smooth_closed(pts)}" fill="{fill}" fill-opacity="{op}" {extra}/>'


def circle(cx, cy, r, fill, op=1, extra=""):
    return f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{f(r)}" fill="{fill}" fill-opacity="{op}" {extra}/>'


# ---------------------------------------------------------------- GainLog
G_DEFS = (
    '<linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFE494"/>'
    '<stop offset="1" stop-color="#EBA82B"/></linearGradient>'
    '<linearGradient id="gs" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#F0B238"/>'
    '<stop offset=".45" stop-color="#FFE39A"/><stop offset="1" stop-color="#E29A1F"/></linearGradient>'
    '<linearGradient id="area" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4A8FE7" stop-opacity=".28"/>'
    '<stop offset="1" stop-color="#4A8FE7" stop-opacity="0"/></linearGradient>'
    '<filter id="sh" x="-30%" y="-30%" width="160%" height="170%"><feDropShadow dx="0" dy="8" stdDeviation="9" '
    'flood-color="#1d3f7a" flood-opacity=".16"/></filter>'
)
GOLD_D = "#C98412"


def coin(cx, cy, r, rot=0, sq=0.72, op=1):
    return (
        f'<g transform="translate({f(cx)} {f(cy)}) rotate({rot}) scale(1 {sq})" opacity="{op}">'
        f'<circle r="{f(r)}" fill="url(#g)" stroke="{GOLD_D}" stroke-width="{f(r * .07)}"/>'
        f'<circle r="{f(r * .76)}" fill="none" stroke="#FFF1BE" stroke-width="{f(r * .06)}"/>'
        f'<text y="{f(r * .36)}" text-anchor="middle" font-family="Arial,Helvetica,sans-serif" '
        f'font-weight="800" font-size="{f(r * 1.05)}" fill="{GOLD_D}">$</text></g>'
    )


def coin_stack(x, y, w, n):
    h = w * 0.17
    s = ""
    for i in range(n):
        top = y - (i + 1) * h
        s += (
            f'<rect x="{f(x - w / 2)}" y="{f(top)}" width="{f(w)}" height="{f(h)}" rx="{f(h * .42)}" '
            f'fill="url(#gs)" stroke="{GOLD_D}" stroke-width="2.4"/>'
        )
        for k in range(1, 7):
            xx = x - w / 2 + w * k / 7
            s += f'<line x1="{f(xx)}" y1="{f(top + h * .22)}" x2="{f(xx)}" y2="{f(top + h * .78)}" stroke="#C98412" stroke-opacity=".35" stroke-width="2"/>'
    s += coin(x, y - n * h - w * 0.02, w * 0.5, 0, 0.34)
    return s


def candles(x, y, n, seed, w=15, gap=13, hmax=120):
    rnd = random.Random(seed)
    s = ""
    v = hmax * 0.4
    for i in range(n):
        o = v
        v = max(24, min(hmax, v + rnd.uniform(-45, 55)))
        up = v >= o
        col = "#E5534B" if up else "#2FA36B"
        body_top, body_bot = y - max(o, v), y - min(o, v)
        cx = x + i * (w + gap)
        s += f'<line x1="{f(cx)}" y1="{f(body_top - rnd.uniform(8, 24))}" x2="{f(cx)}" y2="{f(body_bot + rnd.uniform(8, 24))}" stroke="{col}" stroke-width="3" stroke-linecap="round"/>'
        s += f'<rect x="{f(cx - w / 2)}" y="{f(body_top)}" width="{w}" height="{f(max(10, body_bot - body_top))}" rx="3" fill="{col}"/>'
    return f'<g opacity=".42">{s}</g>'


def spark(points, dots=True, base_y=None):
    d = "M" + " L".join(f"{f(x)} {f(y)}" for x, y in points)
    area = ""
    if base_y:
        area = f'<path d="{d} L{f(points[-1][0])} {base_y} L{f(points[0][0])} {base_y}Z" fill="url(#area)"/>'
    s = area + f'<path d="{d}" fill="none" stroke="#4A8FE7" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" stroke-opacity=".7"/>'
    if dots:
        for x, y in points[1:-1:2]:
            s += f'<circle cx="{f(x)}" cy="{f(y)}" r="8" fill="#fff" stroke="#4A8FE7" stroke-width="4" stroke-opacity=".8"/>'
    return s


def mini_card(x, y, w, h, rot, up=True):
    col = "#E5534B" if up else "#2FA36B"
    pts = [(w * .1, h * .78), (w * .28, h * .62), (w * .44, h * .7), (w * .62, h * .42), (w * .9, h * .28)]
    if not up:
        pts = [(a, h - b + h * .1) for a, b in pts]
    d = "M" + " L".join(f"{f(a)} {f(b)}" for a, b in pts)
    return (
        f'<g transform="translate({f(x)} {f(y)}) rotate({rot})" filter="url(#sh)">'
        f'<rect width="{w}" height="{h}" rx="22" fill="#fff"/>'
        f'<circle cx="30" cy="30" r="13" fill="#E6F0FF"/>'
        f'<rect x="52" y="20" width="{f(w * .34)}" height="9" rx="4.5" fill="#DDE6F4"/>'
        f'<rect x="52" y="35" width="{f(w * .22)}" height="7" rx="3.5" fill="#EBF0F8"/>'
        f'<rect x="{f(w - 62)}" y="22" width="44" height="20" rx="10" fill="{col}" fill-opacity=".14"/>'
        f'<path d="{d}" fill="none" stroke="{col}" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/></g>'
    )


def gainlog():
    # top-left
    b = circle(120, 110, 230, "#fff", 0.38)
    b += coin(120, 120, 74, -18) + coin(285, 62, 40, 14, 0.78) + coin(52, 318, 36, 25, 0.7)
    b += coin(352, 198, 26, -8, 0.8) + coin(210, 258, 20, 20, 0.8)
    save("gainlog", "tl", 600, 600, b, G_DEFS)
    # top-right
    b = circle(500, 90, 210, "#fff", 0.36)
    b += mini_card(300, 250, 200, 118, 7)
    b += coin(472, 126, 76, 16) + coin(318, 70, 36, -10, 0.8) + coin(566, 318, 40, -20, 0.7)
    b += coin(400, 440, 24, 12, 0.8)
    save("gainlog", "tr", 600, 600, b, G_DEFS)
    # bottom-left
    b = circle(100, 560, 250, "#fff", 0.34)
    b += spark([(30, 330), (130, 270), (220, 300), (320, 200), (440, 150)], True)
    b += candles(40, 585, 8, 11, hmax=150)
    b += coin_stack(190, 586, 118, 5) + coin(380, 540, 54, -12, 0.72) + coin(310, 420, 30, 10, 0.8)
    save("gainlog", "bl", 600, 600, b, G_DEFS)
    # bottom-right
    b = circle(520, 540, 250, "#fff", 0.34)
    b += candles(300, 585, 8, 5, hmax=130)
    b += coin_stack(430, 590, 124, 7) + coin_stack(556, 592, 96, 4) + coin_stack(318, 592, 86, 3)
    b += coin(250, 520, 52, 18, 0.72) + coin(366, 330, 34, -12, 0.8)
    b += mini_card(150, 330, 170, 100, -8, up=False)
    save("gainlog", "br", 600, 600, b, G_DEFS)
    # sides (desktop)
    b = coin(60, 120, 56, -14) + coin(190, 300, 30, 10, 0.8) + coin(40, 470, 40, 20, 0.7)
    b += spark([(20, 560), (80, 520), (150, 540), (230, 470)], True)
    save("gainlog", "ml", 300, 600, b, G_DEFS)
    b = coin(240, 90, 50, 14) + coin(110, 260, 34, -10, 0.78) + coin(250, 440, 58, 18, 0.7)
    b += candles(40, 580, 5, 21, hmax=110)
    save("gainlog", "mr", 300, 600, b, G_DEFS)


# ---------------------------------------------------------------- GreenLog
SAGE, SAGE_L, DARK, MID = "#A9BFA3", "#CBD9C4", "#52775A", "#7FA07B"
PINK, PINK_D, TERRA, TERRA_D = "#E3B8AF", "#D7A196", "#C98F6E", "#B27555"
OUTL = "#3F5B45"
HEART_M = "M0 .55C-.35 .9-1.05 .75-1 .1C-.95-.45-.45-.85 0-1C.45-.85.95-.45 1 .1C1.05 .75.35 .9 0 .55Z"
HEART_P = "M0 .7C-.2 .95-1 .8-.95 .1C-.9-.4-.4-.8 0-1.1C.4-.8.9-.4.95 .1C1 .8.2 .95 0 .7Z"


def monstera(cx, cy, s, rot, fill, vo=0.5):
    slits = [(-0.06, -0.55, -0.62, -0.68), (-0.06, -0.2, -0.82, -0.3), (-0.06, 0.15, -0.88, 0.08)]
    sl = ""
    for x0, y0, x1, y1 in slits:
        for sg in (1, -1):
            sl += f'<line x1="{sg * x0}" y1="{y0}" x2="{sg * x1}" y2="{y1}"/>'
    return (
        f'<g transform="translate({f(cx)} {f(cy)}) rotate({rot}) scale({s})"><path d="{HEART_M}" fill="{fill}"/>'
        f'<g stroke="#fff" stroke-opacity="{vo}" stroke-width=".06" stroke-linecap="round" fill="none">'
        f'<line x1="0" y1=".55" x2="0" y2="-.85"/>{sl}</g></g>'
    )


def heart(cx, cy, s, rot, fill, dots=True):
    v = ""
    for sg in (1, -1):
        v += f'<line x1="0" y1=".25" x2="{sg * .55}" y2="-.05"/><line x1="0" y1="-.15" x2="{sg * .42}" y2="-.47"/>'
    d = ""
    if dots:
        for x, y in [(-.3, .35), (.34, .3), (-.2, -.25), (.18, -.55), (0, .05)]:
            d += f'<circle cx="{x}" cy="{y}" r=".05" fill="#EBD27E"/>'
    return (
        f'<g transform="translate({f(cx)} {f(cy)}) rotate({rot}) scale({s})"><path d="{HEART_P}" fill="{fill}"/>'
        f'<g stroke="#fff" stroke-opacity=".5" stroke-width=".035" stroke-linecap="round" fill="none">'
        f'<line x1="0" y1=".7" x2="0" y2="-.85"/>{v}</g>{d}</g>'
    )


def face(cx, cy, sc):
    return (
        f'<g transform="translate({f(cx)} {f(cy)}) scale({sc})">'
        f'<ellipse cx="-15" cy="0" rx="3.8" ry="4.8" fill="{OUTL}"/><ellipse cx="15" cy="0" rx="3.8" ry="4.8" fill="{OUTL}"/>'
        f'<ellipse cx="-27" cy="9" rx="8" ry="5" fill="#E89A92" fill-opacity=".75"/>'
        f'<ellipse cx="27" cy="9" rx="8" ry="5" fill="#E89A92" fill-opacity=".75"/>'
        f'<path d="M-5 7Q0 13 5 7" fill="none" stroke="{OUTL}" stroke-width="2.8" stroke-linecap="round"/></g>'
    )


def pot(cx, by, w, color, dark):
    h = w * 0.78
    rim = w * 0.2
    top = by - h + rim
    body = (
        f'<polygon points="{f(cx - w / 2)},{f(top)} {f(cx + w / 2)},{f(top)} {f(cx + w * .36)},{f(by)} {f(cx - w * .36)},{f(by)}" '
        f'fill="{color}" stroke="{color}" stroke-width="8" stroke-linejoin="round"/>'
    )
    r = f'<rect x="{f(cx - w * .56)}" y="{f(by - h)}" width="{f(w * 1.12)}" height="{f(rim)}" rx="{f(rim * .4)}" fill="{dark}"/>'
    return body + r + face(cx, top + (by - top) * 0.42, w / 105)


def pilea(cx, by, w):
    top = by - w * 0.78
    leaves = [(-60, -50, 30), (0, -92, 34), (58, -56, 31), (-28, -135, 26), (34, -138, 27), (-92, -98, 22), (92, -104, 22)]
    s = ""
    for dx, dy, r in leaves:
        s += f'<line x1="{f(cx)}" y1="{f(top)}" x2="{f(cx + dx)}" y2="{f(top + dy)}" stroke="{MID}" stroke-width="5" stroke-linecap="round"/>'
    for dx, dy, r in leaves:
        s += circle(cx + dx, top + dy, r, MID) + circle(cx + dx, top + dy, r * 0.8, "#93B28D") + circle(cx + dx, top + dy, 3.6, "#E2EBDA")
    return s + pot(cx, by, w, TERRA, TERRA_D)


def succulent(cx, by, w):
    top = by - w * 0.78
    s = ""
    for ring, (n, rx, ry, col, off) in enumerate([(9, 17, 40, MID, 0), (8, 14, 32, SAGE, 20), (6, 11, 22, "#C5D7BE", 5)]):
        for i in range(n):
            a = 360 * i / n + off
            s += f'<ellipse cx="{f(cx)}" cy="{f(top - ry * .8)}" rx="{rx}" ry="{ry}" fill="{col}" stroke="#fff" stroke-opacity=".35" stroke-width="2" transform="rotate({f(a)} {f(cx)} {f(top - 8)})"/>'
    return s + pot(cx, by, w, PINK, PINK_D)


def sprout(cx, by, s=1.0):
    return (
        f'<g transform="translate({f(cx)} {f(by)}) scale({s})">'
        f'<ellipse cx="0" cy="-8" rx="46" ry="14" fill="#B58664"/><ellipse cx="0" cy="-11" rx="38" ry="9" fill="#9B7352"/>'
        f'<path d="M0 -14C-2 -44 4 -62 14 -78" fill="none" stroke="{OUTL}" stroke-width="5" stroke-linecap="round"/>'
        f'<path d="M3 -52C-12 -80-44 -84-62 -68C-52 -50-24 -42 3 -52Z" fill="{DARK}"/>'
        f'<path d="M11 -66C20 -96 52 -108 76 -96C70 -72 40 -58 11 -66Z" fill="{MID}"/></g>'
    )


def antler(cx, by, s=1.0):
    fr = [
        "M-18 -108C-44 -140-58 -170-48 -206M-44 -150C-70 -158-82 -176-80 -196",
        "M0 -112C-4 -150 8 -178 0 -222M2 -170C26 -184 36 -204 34 -226",
        "M20 -106C52 -134 70 -160 66 -196M52 -142C78 -146 92 -160 96 -184",
    ]
    p = "".join(f'<path d="{d}" fill="none" stroke="{MID}" stroke-width="17" stroke-linecap="round" stroke-linejoin="round"/>' for d in fr)
    return (
        f'<g transform="translate({f(cx)} {f(by)}) scale({s})">{p}'
        + blob(0, -52, 64, 7, SAGE, 1, 9, 0.07).replace("<path", '<path stroke="#8FAA8A" stroke-width="5"')
        + face(0, -42, 1.0)
        + "</g>"
    )


def greenlog():
    # top-left
    b = blob(120, 130, 300, 3, SAGE, 0.95, 9, 0.1)
    b += circle(330, 300, 118, SAGE_L, 0.75) + circle(60, 330, 46, PINK, 0.8)
    b += monstera(170, 160, 200, -24, DARK) + heart(400, 72, 70, 42, MID) + circle(70, 60, 9, "#EBD27E") + circle(430, 210, 11, "#EBD27E", 0.9)
    save("greenlog", "tl", 600, 600, b)
    # top-right
    b = blob(480, 150, 200, 9, PINK, 0.8, 9, 0.12) + circle(300, 330, 70, SAGE_L, 0.8)
    b += f'<path d="M330 210C390 170 430 140 520 100M440 160C470 190 520 190 560 170" fill="none" stroke="{OUTL}" stroke-width="5" stroke-linecap="round"/>'
    b += heart(440, 170, 126, 24, DARK) + heart(540, 88, 82, -28, MID) + heart(330, 215, 66, 66, SAGE) + heart(560, 230, 58, 108, "#6C8F6C")
    save("greenlog", "tr", 600, 600, b)
    # bottom-left
    b = blob(150, 470, 180, 21, PINK, 0.78, 9, 0.12) + circle(430, 360, 54, SAGE_L, 0.8)
    b += antler(130, 596, 1.15) + succulent(330, 598, 96) + sprout(470, 596, 1.1)
    save("greenlog", "bl", 600, 600, b)
    # bottom-right
    b = blob(440, 480, 200, 33, PINK, 0.78, 9, 0.12) + circle(170, 400, 60, SAGE_L, 0.8)
    b += monstera(565, 360, 150, 22, MID, 0.45) + pilea(430, 598, 124) + sprout(250, 596, 1.0)
    save("greenlog", "br", 600, 600, b)
    # sides
    b = blob(10, 250, 150, 5, SAGE, 0.9, 8, 0.1) + heart(70, 120, 70, -20, DARK) + heart(130, 370, 56, 30, MID)
    b += f'<path d="M0 330C60 350 90 400 110 470" fill="none" stroke="{OUTL}" stroke-width="5" stroke-linecap="round"/>' + heart(112, 490, 62, 160, "#6C8F6C")
    save("greenlog", "ml", 300, 600, b)
    b = blob(290, 360, 150, 8, PINK, 0.8, 8, 0.1) + monstera(230, 170, 120, 18, MID, 0.45) + heart(190, 470, 62, -24, DARK)
    b += circle(80, 330, 38, SAGE_L, 0.8)
    save("greenlog", "mr", 300, 600, b)


# ---------------------------------------------------------------- PokeLog
ROSE, ROSE_L, PKPINK = "#C98E93", "#EBCBD0", "#E0639F"
MAUVE, SLATE, BLUE = "#A790BA", "#7C80A3", "#AEB8D6"
PSAGE, FOREST, FOREST_D, CREAM, YEL = "#A8BFA0", "#6E9777", "#4F7A5E", "#FFF8EE", "#F3D77A"
FLAGS = ["#F2B8C0", "#F7DCA0", "#BFD8C0", "#B9C6E6", "#D6C3E4"]


def bunting(p0, p1, p2, n, fw=46, fh=58, seed=1):
    def P(t):
        return (
            (1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0],
            (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1],
        )

    s = f'<path d="M{p0[0]} {p0[1]} Q{p1[0]} {p1[1]} {p2[0]} {p2[1]}" fill="none" stroke="#8C7B73" stroke-width="3.5" stroke-linecap="round"/>'
    for i in range(1, n):
        t = i / n
        x, y = P(t)
        x2, y2 = P(t + 0.01)
        ang = math.degrees(math.atan2(y2 - y, x2 - x))
        s += (
            f'<g transform="translate({f(x)} {f(y)}) rotate({f(ang)})"><path d="M{-fw / 2} 0L{fw / 2} 0L0 {fh}Z" '
            f'fill="{FLAGS[(i + seed) % len(FLAGS)]}" stroke="#fff" stroke-opacity=".6" stroke-width="3" stroke-linejoin="round"/></g>'
        )
    return s


def daisy(cx, cy, r, rot=0):
    s = f'<g transform="translate({f(cx)} {f(cy)}) rotate({rot})">'
    for i in range(8):
        s += f'<ellipse cx="0" cy="{f(-r * .62)}" rx="{f(r * .26)}" ry="{f(r * .5)}" fill="#fff" stroke="#E8D9D2" stroke-width="2" transform="rotate({i * 45})"/>'
    return s + f'<circle r="{f(r * .26)}" fill="{YEL}"/></g>'


def grass(x, y, s=1.0, col=FOREST):
    return (
        f'<g transform="translate({f(x)} {f(y)}) scale({s})" fill="none" stroke="{col}" stroke-width="6" stroke-linecap="round">'
        f'<path d="M0 0C-4-20-14-34-26-42"/><path d="M8 0C8-24 6-40 2-56"/><path d="M16 0C20-18 30-30 42-36"/></g>'
    )


def orbit(cx, cy, rx, ry, rot, dot_t=0.1, col=SLATE):
    a = 2 * math.pi * dot_t
    dx, dy = rx * math.cos(a), ry * math.sin(a)
    return (
        f'<g transform="translate({f(cx)} {f(cy)}) rotate({rot})"><ellipse rx="{rx}" ry="{ry}" fill="none" stroke="{col}" stroke-opacity=".55" stroke-width="2.5"/>'
        f'<circle cx="{f(dx)}" cy="{f(dy)}" r="11" fill="{col}" fill-opacity=".85"/></g>'
    )


def crown(cx, cy, r):
    s = blob(cx, cy, r, 4, FOREST, 0.95, 8, 0.1)
    s += blob(cx - r * 0.45, cy + r * 0.2, r * 0.6, 5, PSAGE, 0.95, 7, 0.1) + blob(cx + r * 0.4, cy - r * 0.25, r * 0.5, 6, "#8DB095", 0.9, 7, 0.1)
    for dx, dy in [(-.2, -.4), (.35, .25), (-.5, .1), (.1, .45)]:
        s += circle(cx + dx * r, cy + dy * r, r * 0.07, "#fff", 0.55)
    return s


def birdhouse(x, y, s=1.0):
    return (
        f'<g transform="translate({f(x)} {f(y)}) scale({s})"><line x1="0" y1="-60" x2="0" y2="0" stroke="#8C7B73" stroke-width="3"/>'
        f'<rect x="-26" y="0" width="52" height="46" rx="5" fill="#E7C9A5"/><path d="M-36 4L0 -26L36 4Z" fill="#C98E93" stroke="#C98E93" stroke-width="6" stroke-linejoin="round"/>'
        f'<circle cx="0" cy="22" r="8" fill="#6B574C"/></g>'
    )


def gingham(x, y, w, h, rot, uid):
    pat = (
        f'<pattern id="{uid}" width="44" height="44" patternUnits="userSpaceOnUse">'
        f'<rect width="44" height="44" fill="{CREAM}"/><rect width="22" height="44" fill="{ROSE}" fill-opacity=".4"/>'
        f'<rect width="44" height="22" fill="{ROSE}" fill-opacity=".4"/></pattern>'
    )
    s = (
        f'<g transform="translate({f(x)} {f(y)}) rotate({rot})"><rect width="{w}" height="{h}" rx="26" fill="url(#{uid})" stroke="#fff" stroke-width="6"/>'
        f'<rect width="{w}" height="{h}" rx="26" fill="none" stroke="{ROSE}" stroke-opacity=".5" stroke-width="2"/></g>'
    )
    return pat, s


def pokelog():
    # top-left
    b = circle(170, 170, 210, ROSE, 0.85) + circle(120, 340, 128, ROSE_L, 0.9) + circle(330, 60, 26, ROSE, 0.7) + circle(60, 520, 18, MAUVE, 0.6)
    b += orbit(250, 230, 250, 74, -28, 0.16)
    b += bunting((-20, 36), (240, 150), (470, 40), 8, seed=0) + daisy(420, 260, 44, 12) + daisy(300, 400, 28, -20)
    save("pokelog", "tl", 600, 600, b)
    # top-right
    b = blob(520, 120, 250, 2, "#DCE4EC", 0.55, 8, 0.1) + crown(470, 130, 150) + crown(590, 250, 100)
    b += '<rect x="548" y="240" width="24" height="230" rx="10" fill="url(#trunk)"/>'
    b += bunting((-10, 70), (180, 190), (400, 90), 6, 40, 50, 2) + birdhouse(330, 230, 0.95) + circle(250, 400, 22, MAUVE, 0.55) + daisy(430, 400, 32, 8)
    trunk = '<linearGradient id="trunk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9A7F70" stop-opacity=".6"/><stop offset="1" stop-color="#9A7F70" stop-opacity="0"/></linearGradient>'
    save("pokelog", "tr", 600, 600, b, trunk)
    # bottom-left
    pat, g = gingham(30, 380, 360, 200, -9, "gp1")
    b = circle(80, 540, 160, MAUVE, 0.5) + g + daisy(110, 420, 30, 8) + daisy(350, 360, 26, 30) + daisy(430, 520, 34, -6)
    b += grass(20, 598, 1.2) + grass(470, 598, 1.0) + grass(220, 598, 0.9, PSAGE) + circle(470, 360, 20, ROSE, 0.7)
    save("pokelog", "bl", 600, 600, b, pat)
    # bottom-right
    b = blob(500, 540, 230, 12, SLATE, 0.78, 8, 0.1) + circle(300, 560, 112, MAUVE, 0.7) + circle(540, 330, 64, BLUE, 0.7)
    b += orbit(400, 420, 230, 66, -20, 0.62) + daisy(180, 500, 36, 0) + daisy(250, 380, 22, 20) + circle(120, 330, 16, ROSE, 0.7)
    save("pokelog", "br", 600, 600, b)
    # sides
    b = circle(30, 150, 120, ROSE_L, 0.8) + daisy(150, 330, 38, 12) + grass(70, 590, 1.1) + circle(200, 90, 20, MAUVE, 0.6)
    b += orbit(60, 480, 150, 44, 28, 0.3)
    save("pokelog", "ml", 300, 600, b)
    b = circle(270, 460, 130, BLUE, 0.7) + daisy(120, 120, 40, 0) + daisy(220, 280, 24, 30) + grass(230, 590, 1.0, PSAGE)
    b += circle(60, 360, 22, ROSE, 0.7)
    save("pokelog", "mr", 300, 600, b)


# ---------------------------------------------------------------- PxRuler
G1, G2, G3, G4 = "#6F7378", "#9A9EA3", "#C5C8CC", "#DADCDF"
PXY, PXPINK, PXRED, PXBLUE = "#F6E94A", "#F458A6", "#E5322D", "#4A7BD6"
MONO = "ui-monospace,Menlo,Consolas,monospace"


def ruler_top(x, y, length, step=20):
    s = f'<rect x="{x}" y="{y}" width="{length}" height="46" fill="#fff" fill-opacity=".55" stroke="{G1}" stroke-width="3"/>'
    for i in range(0, length // step + 1):
        major = i % 5 == 0
        tx = x + i * step
        s += f'<line x1="{tx}" y1="{y}" x2="{tx}" y2="{y + (26 if major else 14)}" stroke="{G1}" stroke-width="{3 if major else 2}"/>'
    s += f'<text x="{x + 8}" y="{y - 10}" font-family="{MONO}" font-size="20" fill="{G1}">0px</text>'
    s += f'<text x="{x + 5 * step * 4}" y="{y - 10}" font-family="{MONO}" font-size="20" fill="{G1}">100px</text>'
    return s


def ruler_left(x, y, length, step=20):
    s = f'<rect x="{x}" y="{y}" width="46" height="{length}" fill="#fff" fill-opacity=".55" stroke="{G1}" stroke-width="3"/>'
    for i in range(0, length // step + 1):
        major = i % 5 == 0
        ty = y + i * step
        s += f'<line x1="{x}" y1="{ty}" x2="{x + (26 if major else 14)}" y2="{ty}" stroke="{G1}" stroke-width="{3 if major else 2}"/>'
    return s


def tag(x, y, text, w=76, fill=PXY):
    return (
        f'<rect x="{x}" y="{y}" width="{w}" height="36" rx="15" fill="{fill}" stroke="#2B2D31" stroke-opacity=".25" stroke-width="2"/>'
        f'<text x="{x + w / 2}" y="{y + 25}" text-anchor="middle" font-family="{MONO}" font-size="20" font-weight="700" fill="#2B2D31">{text}</text>'
    )


def setsquare(x, y, s=1.0, rot=0):
    ticks = "".join(
        f'<line x1="{20 + i * 22}" y1="0" x2="{20 + i * 22}" y2="{14 if i % 2 else 22}" stroke="#fff" stroke-opacity=".8" stroke-width="3"/>'
        for i in range(0, 16)
    )
    return (
        f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
        f'<polygon points="0,0 380,0 0,330" fill="{G1}" fill-opacity=".85"/>'
        f'<polygon points="52,52 250,52 52,222" fill="{G3}" fill-opacity=".75"/>{ticks}'
        f'<polygon points="70,68 110,68 70,92" fill="#fff"/></g>'
    )


def dots(x, y, cols=3, rows=2, gap=32, r=9):
    return "".join(f'<circle cx="{x + c * gap}" cy="{y + r_ * gap}" r="{r}" fill="{G1}" fill-opacity=".8"/>' for c in range(cols) for r_ in range(rows))


def toolbar(x, y):
    h = 360
    s = f'<rect x="{x}" y="{y}" width="66" height="{h}" rx="33" fill="#3B3F45" fill-opacity=".78"/>'
    s += f'<circle cx="{x + 33}" cy="{y + 44}" r="23" fill="#fff" fill-opacity=".22"/>'
    st = 'fill="none" stroke="#fff" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round"'
    cx = x + 33
    s += f'<path d="M{cx - 8} {y + 32}L{cx - 8} {y + 56}L{cx - 2} {y + 50}L{cx + 4} {y + 62}L{cx + 8} {y + 60}L{cx + 2} {y + 48}L{cx + 10} {y + 48}Z" {st}/>'
    s += f'<path d="M{cx - 9} {y + 128}L{cx - 9} {y + 108}M{cx - 3} {y + 128}L{cx - 3} {y + 102}M{cx + 3} {y + 128}L{cx + 3} {y + 104}M{cx + 9} {y + 128}L{cx + 9} {y + 112}" {st}/>'
    s += f'<path d="M{cx - 11} {y + 128}Q{cx - 13} {y + 140} {cx} {y + 142}Q{cx + 13} {y + 140} {cx + 11} {y + 128}" {st}/>'
    s += f'<rect x="{cx - 11}" y="{y + 194}" width="22" height="16" rx="3" {st}/><path d="M{cx - 6} {y + 194}L{cx - 6} {y + 187}Q{cx} {y + 178} {cx + 6} {y + 187}L{cx + 6} {y + 194}" {st}/>'
    s += f'<circle cx="{cx - 2}" cy="{y + 258}" r="11" {st}/><line x1="{cx + 6}" y1="{y + 266}" x2="{cx + 14}" y2="{y + 274}" {st}/><line x1="{cx - 7}" y1="{y + 258}" x2="{cx + 3}" y2="{y + 258}" {st}/><line x1="{cx - 2}" y1="{y + 253}" x2="{cx - 2}" y2="{y + 263}" {st}/>'
    s += f'<circle cx="{cx}" cy="{y + 318}" r="13" {st}/><line x1="{cx - 6}" y1="{y + 312}" x2="{cx + 6}" y2="{y + 324}" {st}/><line x1="{cx + 6}" y1="{y + 312}" x2="{cx - 6}" y2="{y + 324}" {st}/>'
    return s


def pxruler():
    # top-left
    b = ruler_top(0, 52, 440) + ruler_left(0, 52, 440) + setsquare(90, 110, 0.95, 0) + dots(420, 300) + f'<text x="60" y="540" font-family="{MONO}" font-size="20" fill="{G1}" fill-opacity=".8">0px</text>'
    save("pxruler", "tl", 600, 600, b)
    # top-right
    b = f'<polygon points="170,70 470,70 320,330" fill="{G3}" fill-opacity=".7"/>' + dots(420, 380, 3, 2, 34) + dots(130, 120, 3, 2, 30, 8)
    b += "".join(f'<line x1="{480 + i * 26}" y1="0" x2="{600 + 0}" y2="{120 - i * 26}" stroke="{G1}" stroke-width="3"/>' for i in range(0, 4))
    b += f'<polygon points="600,0 600,150 450,0" fill="{G2}" fill-opacity=".55"/>'
    save("pxruler", "tr", 600, 600, b)
    # bottom-left
    b = toolbar(54, 214) + ruler_top(150, 520, 440) + f'<text x="150" y="580" font-family="{MONO}" font-size="20" fill="{G1}">0px</text>'
    b += f'<polygon points="0,600 0,470 130,600" fill="{G2}" fill-opacity=".6"/>'
    b += dots(300, 330, 3, 2, 30, 8)
    save("pxruler", "bl", 600, 600, b)
    # bottom-right
    b = '<rect x="478" y="90" width="76" height="420" fill="none" stroke="#4A7BD6" stroke-width="3" stroke-dasharray="9 7" rx="10"/>'
    for i, t in enumerate(["#24", "#44", "#64", "#84", "#104"]):
        b += tag(478, 104 + i * 76, t)
    b += (
        f'<rect x="300" y="330" width="74" height="74" rx="8" fill="{PXPINK}" stroke="{PXRED}" stroke-width="4"/>'
        + tag(296, 420, "#37", 82, "#F9C3DE")
        + f'<rect x="236" y="262" width="168" height="40" rx="20" fill="#F7F0A8" stroke="#2B2D31" stroke-opacity=".2" stroke-width="2"/>'
        + f'<text x="320" y="289" text-anchor="middle" font-family="{MONO}" font-size="20" fill="#2B2D31">to edge 180px</text>'
    )
    b += f'<polygon points="600,600 600,430 430,600" fill="{G1}" fill-opacity=".85"/><polygon points="600,600 600,520 520,600" fill="{G4}"/>'
    b += "".join(f'<line x1="{60 + i * 24}" y1="600" x2="{300 + i * 24}" y2="{360 - 0}" stroke="{G1}" stroke-width="3" stroke-opacity=".7"/>' for i in range(0, 0))
    save("pxruler", "br", 600, 600, b)
    # sides
    b = ruler_left(0, 40, 500) + "".join(f'<text x="58" y="{80 + i * 100}" font-family="{MONO}" font-size="18" fill="{G1}">{i * 100}px</text>' for i in range(0, 5)) + dots(120, 540, 3, 2, 30, 8)
    save("pxruler", "ml", 300, 600, b)
    b = f'<polygon points="30,90 250,90 140,300" fill="{G3}" fill-opacity=".7"/>' + tag(120, 400, "#12") + tag(120, 470, "#32") + dots(70, 140, 3, 2, 30, 8)
    save("pxruler", "mr", 300, 600, b)


if __name__ == "__main__":
    gainlog()
    greenlog()
    pokelog()
    pxruler()
    print("done")
