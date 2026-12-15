"""Requisiten 16.12.2026: große Fingerkuppe (glatt/schrumpelig, mit Adern), Schrumpel-Hand, Badewanne, Ente, Rosine,
Schwamm, Murmeln, Reifen, Nervenbahn, Adventskalender, Schokostück, Riegel, Poren-Querschnitt, Gesicht mit Pickel,
Blutzucker-Kurve, Heizkörper-Thermostat (Drehknopf), Ventil-Querschnitt, Vorhang, Wohnzimmer, Gaspedal.
Ursprung = Mitte des Objekts (sofern nicht anders angegeben), s = Skalierung."""
import math, random, cairo
from anim import hexc, fill, fill_keep, stroke, rrect, text, clamp, W, H, INK, WHITE, YEL, RED, GREEN

OUT = "#1b1f3a"
AQUA = ("#5fd9ee", "#0a5f8a")          # Bade-Aqua (Hook Schrumpelfinger)
RAISIN = ("#b98ad6", "#3a1850")
NERVE = ("#3b3f8f", "#0d1030")
ADVENT = ("#e2484f", "#5a0d1c")        # Advents-Rot (Hook Schokolade)
SKINBG = ("#ffd9b8", "#c9694a")
CHOCO = ("#b9774a", "#3a1a0c")
HEAT = ("#ffb13d", "#c23a12")          # Heizungs-Orange (Hook Thermostat)
ROOM = ("#8fb7d9", "#2d4a72")
MONEY = ("#57c98a", "#0d4a34")
SKIN = ("#f9d0ae", "#dd9a72")


def _lin(x0, y0, x1, y1, cols):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    for k, col in enumerate(cols):
        g.add_color_stop_rgba(k / (len(cols) - 1), *(hexc(col) if isinstance(col, str) else col))
    return g


# ---------- Finger ----------
def _finger_path(c, w=180, top=-380, bot=560, wr=0.0):
    c.new_path(); n = 40
    pts = [(-w, bot), (-w, top + w)]
    for i in range(n + 1):
        a = math.pi + math.pi * i / n
        r = w * (1 - 0.035 * wr * (1 + math.sin(i * 1.9)))
        pts.append((math.cos(a) * r, top + w + math.sin(a) * r * 1.12))
    pts += [(w, top + w), (w, bot)]
    c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path()


WR = [(-110, 150, 40), (-62, 265, 60), (-14, 300, 70), (36, 290, 62), (84, 245, 52), (124, 140, 36)]


def wrinkles(c, k, seed=0, col=(0.62, 0.32, 0.2), top=-330):
    """Längsfalten auf der Fingerkuppe (lokal wie finger_big), k = Stärke 0..1; seed ändert das Muster."""
    if k <= 0.01: return
    rnd = random.Random(seed); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i, (x, ln, off) in enumerate(WR):
        x += rnd.uniform(-8, 8) if seed else 0
        y0 = top + (70 if abs(x) > 90 else 30 + abs(x) * 0.5); a = rnd.uniform(10, 24) * (1 if i % 2 else -1)
        for dx, cc, lw in ((7, (1, 0.93, 0.85, 0.75 * k), 9), (0, (*col, 0.9 * k), 12 * (0.5 + 0.5 * k))):
            c.move_to(x + dx, y0); c.curve_to(x + a + dx, y0 + ln * .33, x - a + dx, y0 + ln * .66, x + a * .5 + dx, y0 + ln * (0.6 + 0.4 * k))
            stroke(c, cc, lw)
        if i in (1, 3, 4):  # Verzweigung
            c.move_to(x, y0 + ln * .45); c.curve_to(x + 14, y0 + ln * .5, x + 22, y0 + ln * .62, x + 22, y0 + ln * .74); stroke(c, (*col, 0.75 * k), 8)


def finger_big(c, x, y, s, t, wrinkle=0.0, vessels=0.0, narrow=0.0, seed=0, face=None, wet=0.0, cols=SKIN):
    """Große Fingerkuppe (Innenseite), Spitze oben bei (0,-380). vessels 0..1 = Adern sichtbar, narrow 0..1 = verengt."""
    c.save(); c.translate(x, y); c.scale(s, s)
    _finger_path(c, wr=wrinkle); c.set_source(_lin(-180, 0, 180, 0, (cols[1], cols[0], cols[0], cols[1]))); c.fill_preserve(); stroke(c, OUT, 10)
    if vessels > 0.01:
        c.save(); _finger_path(c, w=168, top=-368); c.clip(); c.push_group()
        c.rectangle(-200, -400, 400, 980); fill(c, (0.32, 0.05, 0.1, 0.55))
        w = 34 * (1 - 0.68 * narrow)
        tree = [[(-70, 600), (-80, 300), (-95, 60), (-70, -130), (-20, -270)], [(70, 600), (80, 300), (95, 60), (70, -130), (20, -270)],
                [(-88, 180), (-30, 100), (10, 20), (0, -120)], [(90, 120), (50, 20), (40, -90), (60, -190)], [(-92, 20), (-125, -60), (-120, -160)],
                [(93, 20), (128, -60), (118, -160)], [(-70, -130), (-30, -170), (20, -180)]]
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
        for lay, (cc, mul) in enumerate((("#7d0f1f", 1.35), ("#ff4c5c", 1.0), ("#ffa3a8", 0.3))):
            for i, p in enumerate(tree):
                ww = w * (1.15 if i < 2 else 0.75) * mul
                c.move_to(*p[0])
                for (x0, y0), (x1, y1) in zip(p, p[1:]): c.curve_to(x0, y0 - (y0 - y1) * .5, x1, y1 + (y0 - y1) * .5, x1, y1)
                stroke(c, cc, ww)
        for k in range(10):  # Blutkörperchen
            ph = (t * (0.5 - 0.3 * narrow) + k / 10) % 1; sx = -1 if k % 2 else 1
            c.arc(sx * (80 + 12 * math.sin(ph * 3)), 560 - ph * 620, 9 - 4 * narrow, 0, 2 * math.pi); fill(c, "#fff0f0")
        c.pop_group_to_source(); c.paint_with_alpha(vessels); c.restore()
    wrinkles(c, wrinkle, seed)
    for yy in (190, 205):  # Gelenkfalte
        c.move_to(-120, yy); c.curve_to(-40, yy + 18, 40, yy + 18, 120, yy); stroke(c, (0.62, 0.32, 0.2, 0.55 * (1 - vessels)), 6)
    if wet > 0.01:
        rnd = random.Random(6)
        for k in range(12):
            px, py = rnd.uniform(-140, 140), rnd.uniform(-260, 480); yy = py + (t * 40 + k * 30) % 60
            c.arc(px, yy, rnd.uniform(8, 16), 0, 2 * math.pi); fill(c, (0.6, 0.88, 1, 0.8 * wet))
            c.arc(px - 4, yy - 4, 4, 0, 2 * math.pi); fill(c, (1, 1, 1, 0.9 * wet))
    if face:
        fy = 330
        for sx in (-1, 1):
            bl = 0.12 if (t % 3) < 0.12 else 1
            c.save(); c.translate(sx * 62, fy); c.scale(1, bl); c.arc(0, 0, 30, 0, 2 * math.pi); c.restore(); fill_keep(c, WHITE); stroke(c, OUT, 5)
            c.arc(sx * 62, fy - 4, 14, 0, 2 * math.pi); fill(c, INK)
        if face == "shock":
            c.save(); c.translate(0, fy + 80); c.scale(1, 1.2); c.arc(0, 0, 22, 0, 2 * math.pi); c.restore(); fill(c, "#6b1222")
        else:
            c.arc(0, fy + 45, 36, .15 * math.pi, .85 * math.pi); stroke(c, OUT, 8)
    c.restore()


def wrinkly_hand(c, x, y, s, t, wrinkle=1.0, mirror=False):
    """props.hand + Falten auf allen Fingerkuppen."""
    from props import hand
    hand(c, x, y, s, t, mirror=mirror)
    c.save(); c.translate(x, y); c.scale(-s if mirror else s, s); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for fx, w, L, ang in ((-78, 34, 150, -8), (-28, 36, 175, -2), (24, 35, 168, 3), (72, 32, 140, 9)):
        c.save(); c.translate(fx, -60); c.rotate(math.radians(ang))
        for k, dx in enumerate((-9, -3, 3, 9)):
            y0 = -L + (9 if abs(dx) < 5 else 14); ln = 34 + (k % 2) * 8
            c.move_to(dx, y0); c.curve_to(dx + 3, y0 + ln * .3, dx - 3, y0 + ln * .6, dx + 1, y0 + ln); stroke(c, (0.6, 0.3, 0.2, 0.85 * wrinkle), 2.6)
        c.restore()
    c.save(); c.translate(-105, 40); c.rotate(math.radians(-40))
    for dx in (-9, 0, 9):
        c.move_to(dx, -108); c.curve_to(dx + 3, -95, dx - 3, -85, dx, -74); stroke(c, (0.6, 0.3, 0.2, 0.85 * wrinkle), 2.6)
    c.restore(); c.restore()


def raisin(c, x, y, r, t, face=True):
    """Rosinen-Figur."""
    c.save(); c.translate(x, y); c.scale(r, r)
    c.new_path()
    for i in range(60):
        a = i / 60 * 2 * math.pi; q = 1 + 0.07 * math.sin(a * 9) + 0.04 * math.sin(a * 5 + 1)
        (c.line_to if i else c.move_to)(math.cos(a) * q, math.sin(a) * q * 0.86)
    c.close_path(); c.set_source(_lin(-1, -1, 1, 1, ("#9a63b5", "#3f1a52"))); c.fill_preserve(); stroke(c, OUT, 0.06)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(7):
        xx = -0.72 + i * 0.24
        for y0, y1 in ((-0.68 + abs(xx) * .4, -0.28), (0.5, 0.72 - abs(xx) * .3)):
            if y1 > y0: c.move_to(xx, y0); c.curve_to(xx + .08, y0 + .1, xx - .08, y1 - .1, xx + .02, y1); stroke(c, (0.16, 0.05, 0.22, .7), .05)
    if face:
        for sx in (-1, 1):
            c.arc(sx * .3, 0, .18, 0, 2 * math.pi); fill(c, WHITE); c.arc(sx * .3 + .03 * math.sin(t * 2), .02, .09, 0, 2 * math.pi); fill(c, INK)
        c.arc(0, .18, .2, .15 * math.pi, .85 * math.pi); stroke(c, "#1a0822", .07)
    c.restore()


def duck(c, x, y, s, t):
    c.save(); c.translate(x, y + 6 * math.sin(t * 2)); c.rotate(0.05 * math.sin(t * 1.7)); c.scale(s, s)
    c.move_to(-110, 0); c.curve_to(-150, -60, -130, -80, -120, -70); c.curve_to(-60, -30, 60, -40, 100, -10); c.curve_to(120, 70, -80, 80, -110, 0); c.close_path()
    fill_keep(c, "#ffd43b"); stroke(c, OUT, 7)
    c.arc(62, -70, 58, 0, 2 * math.pi); fill_keep(c, "#ffd43b"); stroke(c, OUT, 7)
    c.move_to(112, -78); c.line_to(162, -62); c.line_to(112, -44); c.close_path(); fill_keep(c, "#ff8c1a"); stroke(c, OUT, 6)
    c.arc(80, -84, 10, 0, 2 * math.pi); fill(c, INK)
    c.restore()


def bathtub(c, x, y, s, t, kind="man", foam=1.0):
    """Badewanne mit Person (Kopf) und hochgestreckter Schrumpel-Hand. (x,y) = Wannenrand Mitte."""
    from body import head
    c.save(); c.translate(x, y); c.scale(s, s)
    c.save(); c.translate(-210, -175); c.scale(1.0, 1.0); head(c, t + 1, kind, "shock" if kind == "man" else "happy", look=(1, -0.6)); c.restore()
    wrinkly_hand(c, 190, -190, 1.05, t)
    c.save(); rrect(c, 130, -30, 120, 120, 20); fill(c, SKIN[0]); c.restore()
    if foam > 0:
        rnd = random.Random(3)
        for k in range(34):
            r = rnd.uniform(26, 58); px = -400 + k * 24.5; py = -18 + rnd.uniform(-18, 22) + 4 * math.sin(t * 1.5 + k)
            c.arc(px, py, r, 0, 2 * math.pi); fill_keep(c, (0.97, 0.99, 1, 0.97)); stroke(c, (0.6, 0.8, 0.95, .6), 3)
    c.move_to(-440, 10); c.line_to(440, 10); c.curve_to(430, 300, 340, 360, 240, 360); c.line_to(-240, 360); c.curve_to(-340, 360, -430, 300, -440, 10); c.close_path()
    c.set_source(_lin(0, 0, 0, 360, ("#ffffff", "#c8d6e8"))); c.fill_preserve(); stroke(c, OUT, 10)
    rrect(c, -480, -14, 960, 52, 26); fill_keep(c, WHITE); stroke(c, OUT, 9)
    for sx in (-1, 1):
        c.arc(sx * 270, 385, 36, 0, 2 * math.pi); fill_keep(c, "#d9a441"); stroke(c, OUT, 8)
    c.restore()


def shower(c, x, y, s, t):
    """Duschkopf mit Strahlen, (x,y) = Duschkopf Mitte."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(0, -30); c.curve_to(0, -160, 190, -160, 190, -60); c.line_to(190, 520); stroke(c, OUT, 40)
    c.move_to(0, -30); c.curve_to(0, -160, 190, -160, 190, -60); c.line_to(190, 520); stroke(c, "#cfd8e3", 24)
    for k in range(7):
        for j in range(5):
            ph = (t * 1.5 + j / 5 + k * 0.13) % 1; px = (k - 3) * 30 * (1 + ph * .5)
            c.move_to(px, 40 + ph * 470); c.line_to(px * 1.04, 40 + ph * 470 + 46); c.set_line_cap(cairo.LINE_CAP_ROUND); stroke(c, (0.75, 0.94, 1, 0.9), 9)
    c.move_to(-120, 30); c.curve_to(-110, -40, 110, -40, 120, 30); c.close_path(); fill_keep(c, "#e9eef5"); stroke(c, OUT, 9)
    c.restore()


def sponge(c, x, y, s, t, soak=0.0):
    c.save(); c.translate(x, y); c.scale(s * (1 + .12 * soak), s * (1 + .12 * soak))
    rrect(c, -210, -130, 420, 260, 46); c.set_source(_lin(0, -130, 0, 130, ("#ffe27a", "#f0a93a"))); c.fill_preserve(); stroke(c, OUT, 10)
    rnd = random.Random(2)
    for _ in range(26):
        c.arc(rnd.uniform(-180, 180), rnd.uniform(-100, 100), rnd.uniform(8, 22), 0, 2 * math.pi); fill(c, (0.75, 0.45, 0.1, 0.45))
    for k in range(int(6 * soak)):
        ph = (t * .8 + k / 6) % 1; c.arc(-170 + k * 68, 140 + ph * 140, 14, 0, 2 * math.pi); fill(c, (0.55, 0.85, 1, 1 - ph))
    c.restore()


def marble(c, x, y, r, col=("#7ad7ff", "#1560b0"), wet=True, t=0):
    g = cairo.RadialGradient(x - r * .35, y - r * .4, r * .1, x, y, r); g.add_color_stop_rgba(0, 1, 1, 1, 1); g.add_color_stop_rgba(.35, *hexc(col[0])); g.add_color_stop_rgba(1, *hexc(col[1]))
    c.arc(x, y, r, 0, 2 * math.pi); c.set_source(g); c.fill_preserve(); stroke(c, OUT, 5)
    c.move_to(x - r * .5, y + r * .4); c.curve_to(x, y - r * .4, x + r * .2, y + r * .6, x + r * .6, y - r * .2); stroke(c, (1, 1, 1, .6), r * .16)
    if wet:
        c.arc(x + r * .55, y + r * .75, r * .16, 0, 2 * math.pi); fill(c, (0.65, 0.9, 1, .95))


def tyre(c, x, y, s, t, spin=1.0):
    """Reifen von vorn (Lauffläche mit Profil)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -150, -330, 300, 660, 110); fill_keep(c, "#2a2d35"); stroke(c, OUT, 10)
    c.save(); rrect(c, -150, -330, 300, 660, 110); c.clip(); off = (t * 160 * spin) % 110
    for k in range(-5, 6):
        yy = k * 110 + off
        for sx in (-1, 1):
            c.move_to(sx * 18, yy); c.line_to(sx * 150, yy - 62); stroke(c, "#0f1014", 24)
    for xx in (-60, 0, 60): c.move_to(xx, -340); c.line_to(xx, 340); stroke(c, "#0f1014", 14)
    c.restore(); c.restore()


def nerve_route(c, pts, t, k=1.0, cut=None, col="#ffe45c", w=16):
    """Nervenbahn entlang Punkten mit laufenden Impulsen. cut 0..1 = Stelle der Durchtrennung (Impulse stoppen dort)."""
    cum = [0.0]
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]): cum.append(cum[-1] + math.hypot(x1 - x0, y1 - y0))
    def at(f):
        L = clamp(f) * cum[-1]
        for i in range(1, len(cum)):
            if cum[i] >= L:
                q = (L - cum[i - 1]) / max(1e-6, cum[i] - cum[i - 1]); return (pts[i - 1][0] + (pts[i][0] - pts[i - 1][0]) * q, pts[i - 1][1] + (pts[i][1] - pts[i - 1][1]) * q)
        return pts[-1]
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    def seg(a, b, cc, ww):
        if b <= a: return
        for i in range(41):
            (c.line_to if i else c.move_to)(*at(a + (b - a) * i / 40))
        stroke(c, cc, ww)
    parts = [(0, k)] if cut is None else [(0, min(k, cut - .035)), (cut + .035, k)]
    for a, b in parts: seg(a, b, OUT, w + 12)
    for i, (a, b) in enumerate(parts): seg(a, b, col if i == 0 else "#9aa0b5", w)
    for j in range(6):
        f = (t * .45 + j / 6) % 1
        if f < k and (cut is None or f < cut - .04):
            px, py = at(f); c.arc(px, py, w * 1.5, 0, 2 * math.pi); fill(c, (1, 1, 1, .45)); c.arc(px, py, w * .85, 0, 2 * math.pi); fill(c, WHITE)
    return at(cut) if cut is not None else at(k)


# ---------- Advent / Schokolade ----------
def choc_piece(c, x, y, s, t=0, face=None, ang=0.0, shape="star"):
    if s <= 0.01: return
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    def p():
        c.new_path()
        if shape == "star":
            for i in range(10):
                a = -math.pi / 2 + i * math.pi / 5; r = 130 if i % 2 == 0 else 82
                (c.line_to if i else c.move_to)(math.cos(a) * r, math.sin(a) * r)
            c.close_path()
        else: rrect(c, -120, -95, 240, 190, 26)
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.save(); c.translate(0, 12); p(); stroke(c, (0, 0, 0, .3), 36); c.restore()
    p(); stroke(c, OUT, 46); p(); stroke(c, "#7a4222", 30); p(); c.set_source(_lin(0, -130, 0, 130, ("#a5643a", "#6a3618"))); c.fill()
    c.save(); c.scale(.72, .72); p(); stroke(c, (1, .8, .6, .28), 8); c.restore()
    if face:
        for sx in (-1, 1):
            c.arc(sx * 36, -12, 20, 0, 2 * math.pi); fill(c, WHITE); c.arc(sx * 36 + 3, -10, 10, 0, 2 * math.pi); fill(c, INK)
        if face == "innocent": c.arc(0, 18, 22, .1 * math.pi, .9 * math.pi); stroke(c, WHITE, 8)
        elif face == "worried": c.arc(0, 48, 20, 1.15 * math.pi, 1.85 * math.pi); stroke(c, WHITE, 8)
    c.restore()


def bar(c, x, y, s, label, cols=("#8a4b26", "#5a2c12"), wrap="#e2484f"):
    """Riegel mit neutraler Verpackung und Beschriftung."""
    if s <= 0.01: return
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -190, -330, 380, 600, 22); c.set_source(_lin(0, -330, 0, 270, cols)); c.fill_preserve(); stroke(c, OUT, 10)
    for r in range(4):
        for q in range(3):
            rrect(c, -172 + q * 118, -312 + r * 84, 108, 74, 12); fill(c, (1, 1, 1, .13))
    c.move_to(-205, 10)
    for k in range(11): c.line_to(-205 + k * 41, 10 + (18 if k % 2 else -8))
    c.line_to(205, 290); c.line_to(-205, 290); c.close_path(); fill_keep(c, wrap); stroke(c, OUT, 10)
    for i, ln in enumerate(label.split("\n")): text(c, ln, 0, 130 + i * 62, 54, WHITE, outline=INK, ow=8)
    c.restore()


def advent_calendar(c, x, y, s, t, open_=0.0, door_no=16):
    """Adventskalender als verschneites Haus, 4x5 Türchen, das mittlere große Türchen (door_no) geht auf (open_ 0..1) und zeigt Schokolade."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-400, -330); c.line_to(0, -600); c.line_to(400, -330); c.close_path(); fill_keep(c, "#7a2d35"); stroke(c, OUT, 10)
    c.move_to(-420, -318); c.line_to(0, -604); c.line_to(420, -318); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND); stroke(c, WHITE, 40)
    rrect(c, -370, -330, 740, 830, 20); c.set_source(_lin(0, -330, 0, 500, ("#2f8a5c", "#14553a"))); c.fill_preserve(); stroke(c, OUT, 10)
    cols = ["#ffd43b", "#ff8a7a", "#9fd3ea", "#ffffff", "#ffb35c"]; nums = [3, 11, 7, 20, 9, 14, 1, 22, 5, 18, 12, 24, 8, 2, 17, 6]
    cells = [(q, r) for r in range(5) for q in range(4) if not (1 <= q <= 2 and 1 <= r <= 2)]
    for i, (q, r) in enumerate(cells):
        px, py = -345 + q * 176, -305 + r * 160
        rrect(c, px, py, 162, 146, 12); fill_keep(c, cols[(i * 3 + r) % 5]); stroke(c, OUT, 5); text(c, str(nums[i]), px + 81, py + 73, 60, INK)
    px, py, w, h = -169, -145, 338, 306
    rrect(c, px, py, w, h, 14); fill_keep(c, "#2a120a"); stroke(c, OUT, 8)
    if open_ > 0.05: choc_piece(c, 0, 8, 0.95 * min(1, open_ * 1.3), t)
    k = 1 - 1.55 * clamp(open_)  # Tür klappt nach links
    c.save(); c.translate(px, py); sk = 0.16 * math.sin(math.pi * clamp(open_) * .7)
    c.move_to(0, 0); c.line_to(w * k, -h * sk); c.line_to(w * k, h + h * sk); c.line_to(0, h); c.close_path()
    fill_keep(c, "#fff3d6" if k < 0 else "#e2484f"); stroke(c, OUT, 8); c.restore()
    if k > 0.35:
        c.save(); c.translate(px + w * k / 2, py + h / 2); c.scale(k, 1); text(c, str(door_no), 0, 0, 170, WHITE, outline=INK, ow=14); c.restore()
    c.restore()


def pimple(c, x, y, r, k=1.0):
    if k <= 0.01: return
    r *= k
    c.arc(x, y, r * 1.7, 0, 2 * math.pi); fill(c, (1, .2, .2, .28)); c.arc(x, y, r, 0, 2 * math.pi); c.set_source(_lin(x, y - r, x, y + r, ("#ff6b6b", "#d42a3a"))); c.fill_preserve(); stroke(c, "#8e1526", r * .12)
    c.arc(x, y - r * .1, r * .42, 0, 2 * math.pi); fill(c, "#fff4c9"); c.arc(x - r * .4, y - r * .45, r * .16, 0, 2 * math.pi); fill(c, (1, 1, 1, .8))


def pore_section(c, x, y, s, t, sebum=0.0, plug=0.0, bact=0.0, inflame=0.0, label=True):
    """Haut-Querschnitt mit einer großen Pore: Talgdrüse, Talg (gelb), Pfropf aus Hautzellen, Bakterien, Entzündung/Beule."""
    c.save(); c.translate(x, y); c.scale(s, s)
    b = 120 * inflame
    def surf():
        c.move_to(-450, 0); c.line_to(-210, 0); c.curve_to(-150, 0, -120, -b, -48, -b); c.line_to(-48, -b)
    def surf_r():
        c.line_to(48, -b); c.curve_to(120, -b, 150, 0, 210, 0); c.line_to(450, 0)
    surf(); surf_r(); c.line_to(450, 620); c.line_to(-450, 620); c.close_path(); c.set_source(_lin(0, -b, 0, 620, ("#ffd0b0", "#f2a988", "#d97a66"))); c.fill_preserve(); stroke(c, OUT, 10)
    c.move_to(-448, 95); c.curve_to(-200, 110, -120, 70 - b, -60, 70 - b); stroke(c, (.75, .35, .25, .5), 7)
    c.move_to(448, 95); c.curve_to(200, 110, 120, 70 - b, 60, 70 - b); stroke(c, (.75, .35, .25, .5), 7)
    if inflame > 0.01:
        p = .85 + .15 * math.sin(t * 6)
        for r, a in ((330, .18), (250, .25), (170, .3)): c.arc(0, 150, r, 0, 2 * math.pi); fill(c, (1, .08, .12, a * inflame * p))
    def canal():
        c.new_path(); c.move_to(-46, -b); c.curve_to(-46, 120, -90, 160, -80, 300); c.curve_to(-70, 470, 70, 470, 80, 300); c.curve_to(90, 160, 46, 120, 46, -b); c.close_path()
    # Talgdrüse links/rechts
    for sx in (-1, 1):
        for dx, dy, r in ((130, 260, 56), (190, 220, 50), (190, 300, 52), (240, 265, 44)):
            c.arc(sx * dx, dy, r, 0, 2 * math.pi); fill_keep(c, "#ffdf7a"); stroke(c, "#b5802a", 6)
        c.move_to(sx * 70, 262); c.line_to(sx * 130, 262); stroke(c, "#ffdf7a", 34)
    canal(); fill_keep(c, "#7d3a34"); stroke(c, OUT, 8)
    c.save(); canal(); c.clip()
    h = 470 - (470 + b) * sebum
    c.rectangle(-120, h, 240, 800); c.set_source(_lin(0, h, 0, 470, ("#fff0a8", "#f5c542"))); c.fill()
    for k in range(7):
        ph = (t * .35 + k / 7) % 1; yy = 440 - ph * (440 - h)
        c.arc(34 * math.sin(k * 2.3), yy, 13, 0, 2 * math.pi); fill(c, (1, 1, .85, .8 * min(1, sebum * 2)))
    if plug > 0.01:  # abgestorbene Hautzellen
        rnd = random.Random(5)
        for k in range(int(26 * plug)):
            c.save(); c.translate(rnd.uniform(-42, 42), -b + 12 + rnd.uniform(0, 110) - 60 * (1 - plug)); c.rotate(rnd.uniform(0, 3)); rrect(c, -20, -10, 40, 20, 8); fill_keep(c, "#c9a08c"); stroke(c, "#7a5140", 3); c.restore()
    c.restore()
    for k in range(int(9 * bact + .5)):  # Bakterien
        a = k * 2.4 + t * .6; px, py = 44 * math.cos(a), 270 + 95 * math.sin(a * 1.3)
        c.save(); c.translate(px, py); c.rotate(a); rrect(c, -28, -13, 56, 26, 13); fill_keep(c, "#7bdc5a"); stroke(c, "#235c18", 5); c.arc(12, -2, 4, 0, 2 * math.pi); fill(c, INK); c.restore()
    if inflame > .5: c.arc(0, -b + 4, 44, math.pi, 2 * math.pi); fill_keep(c, "#fff4c9"); stroke(c, "#b5802a", 6)
    if label:
        text(c, "TALGDRÜSE", -290, 400, 42, WHITE, outline=INK, ow=9)
        text(c, "PORE", 190, 70, 42, WHITE, outline=INK, ow=9)
    c.restore()


def pimple_face(c, x, y, s, t, k=1.0, kind="woman", mood="worried", n=1, look=(0, 0), smear=0.0):
    """Großer Kopf (body.head) mit Pickeln; k = Wachstum."""
    from body import head
    c.save(); c.translate(x, y); c.scale(s, s); head(c, t, kind, mood, look=look)
    for i, (px, py, r) in enumerate(((58, -74, 17), (-92, 62, 12), (96, 70, 11), (-20, 108, 9), (-60, -80, 10))[:n]): pimple(c, px, py, r, clamp(k * 1.6 - i * .15))
    if smear > 0: c.arc(52, 92, 12 * smear, 0, 2 * math.pi); fill(c, "#6a3618"); c.arc(-40, 98, 8 * smear, 0, 2 * math.pi); fill(c, "#6a3618")
    c.restore()


def sugar_curve(c, x, y, s, t, k=1.0):
    """Blutzucker-Kurve mit Spitze, k = Fortschritt 0..1. (x,y) = Mitte."""
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -400, -280, 800, 560, 40); fill_keep(c, (1, 1, 1, .95)); stroke(c, OUT, 9)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(-340, -220); c.line_to(-340, 210); c.line_to(350, 210); stroke(c, "#9aa3b5", 9)
    f = lambda q: 130 - 300 * math.exp(-((q - .52) / .15) ** 2) + 30 * math.exp(-((q - .85) / .08) ** 2)
    n = max(2, int(80 * k))
    for i in range(n): (c.line_to if i else c.move_to)(-330 + 660 * i / 79, f(i / 79))
    stroke(c, RED, 20); e = (n - 1) / 79; c.arc(-330 + 660 * e, f(e), 22, 0, 2 * math.pi); fill_keep(c, WHITE); stroke(c, RED, 10)
    text(c, "BLUTZUCKER", -310, -235, 44, INK, align="l"); c.restore()


# ---------- Heizung ----------
DIAL = ["*", "1", "2", "3", "4", "5"]


def thermostat(c, x, y, s, t, val=3.0, hi=None, glow=0.0, face=None):
    """Großer Thermostat-Drehknopf von vorn. val 0..5 = eingestellte Stufe (steht oben an der Marke). hi: Stufe hervorheben."""
    c.save(); c.translate(x, y); c.scale(s, s)
    if glow > 0.01:
        for r, a in ((400, .12), (360, .18)): c.arc(0, 0, r, 0, 2 * math.pi); fill(c, (1, .75, .2, a * glow))
    c.arc(0, 14, 312, 0, 2 * math.pi); fill(c, (0, 0, 0, .3))
    c.arc(0, 0, 310, 0, 2 * math.pi); c.set_source(_lin(-200, -300, 200, 300, ("#ffffff", "#cdd5e0"))); c.fill_preserve(); stroke(c, OUT, 11)
    rot = -val * math.radians(52)
    c.save(); c.rotate(rot)
    for i in range(36):  # Griffrillen
        a = i / 36 * 2 * math.pi; c.move_to(math.cos(a) * 286, math.sin(a) * 286); c.line_to(math.cos(a) * 308, math.sin(a) * 308); stroke(c, "#9aa6b8", 8)
    for i, lab in enumerate(DIAL):
        a = math.radians(52) * i
        c.save(); c.rotate(a); c.translate(0, -222)
        on = abs(val - i) < .4 or hi == i
        if on: c.arc(0, 0, 54, 0, 2 * math.pi); fill(c, hexc(("#4dabf7", "#4dabf7", "#36c5a0", GREEN, "#ff9f1a", RED)[i]))
        if lab == "*":
            for j in range(3):
                q = j * math.pi / 3; c.move_to(-30 * math.cos(q), -30 * math.sin(q)); c.line_to(30 * math.cos(q), 30 * math.sin(q)); c.set_line_cap(cairo.LINE_CAP_ROUND); stroke(c, WHITE if on else "#2b5d9c", 9)
        else: text(c, lab, 0, 0, 84, WHITE if on else INK)
        c.restore()
        if i < 5:
            for j in (1, 2, 3):
                c.save(); c.rotate(a + math.radians(13) * j); c.move_to(0, -240); c.line_to(0, -212); stroke(c, "#8a94a6", 7); c.restore()
    c.restore()
    c.arc(0, 0, 138, 0, 2 * math.pi); c.set_source(_lin(0, -138, 0, 138, ("#eef2f8", "#b9c3d1"))); c.fill_preserve(); stroke(c, OUT, 8)
    if face:
        for sx in (-1, 1):
            bl = .12 if (t % 3.1) < .12 else 1
            c.save(); c.translate(sx * 46, -14); c.scale(1, bl); c.arc(0, 0, 24, 0, 2 * math.pi); c.restore(); fill_keep(c, WHITE); stroke(c, OUT, 5); c.arc(sx * 46, -12, 11, 0, 2 * math.pi); fill(c, INK)
        if face == "sweat": c.save(); c.translate(0, 56); c.scale(1.3, .8); c.arc(0, 0, 22, 0, 2 * math.pi); c.restore(); fill(c, "#6b1222")
        else: c.arc(0, 26, 34, .15 * math.pi, .85 * math.pi); c.set_line_cap(cairo.LINE_CAP_ROUND); stroke(c, OUT, 9)
    c.move_to(0, -300); c.line_to(-34, -366); c.line_to(34, -366); c.close_path(); fill_keep(c, RED); stroke(c, OUT, 7)
    c.restore()


def valve(c, x, y, s, t, open_=1.0, expand=0.0, label=None):
    """Querschnitt Thermostat: oben Fühler mit Dehnstoff (expand 0..1 = warm, dehnt sich aus), Stift drückt Ventilteller auf das Rohr.
    open_ 1 = heißes Wasser fließt nach rechts in den Heizkörper, 0 = zu."""
    c.save(); c.translate(x, y); c.scale(s, s)
    # Rohr
    rrect(c, -460, 150, 920, 180, 30); fill_keep(c, "#8c97aa"); stroke(c, OUT, 10)
    c.rectangle(-452, 180, 904, 120); fill(c, "#2b3346")
    c.rectangle(-452, 180, 412, 120); fill(c, "#ff5a3c")
    if open_ > .02:
        h = 120 * open_; c.rectangle(-42, 300 - h, 494, h); fill(c, "#ff5a3c")
        for k in range(9):
            ph = (t * .7 + k / 9) % 1; c.arc(-440 + 880 * ph, 300 - (60 if ph < .45 else h * .5) + 10 * math.sin(k * 3), 10 + 4 * (k % 2), 0, 2 * math.pi); fill(c, (1, .9, .6, .9))
    # Kopfgehäuse
    rrect(c, -190, -390, 380, 400, 60); c.set_source(_lin(-190, 0, 190, 0, ("#ffffff", "#c3ccd9"))); c.fill_preserve(); stroke(c, OUT, 10)
    rrect(c, -60, 0, 120, 160, 14); fill_keep(c, "#b5bfce"); stroke(c, OUT, 9)
    hh = 110 + 130 * expand
    rrect(c, -130, -350, 260, hh, 30); c.set_source(_lin(0, -350, 0, -350 + hh, ("#ffd27a", "#ff7a3c") if expand > .5 else ("#bfe9ff", "#4dabf7"))); c.fill_preserve(); stroke(c, OUT, 8)
    for k in range(8):
        c.arc(-95 + (k % 4) * 63 + 6 * math.sin(t * (3 + 6 * expand) + k), -350 + hh * (.32 if k < 4 else .7), 10, 0, 2 * math.pi); fill(c, (1, 1, 1, .8))
    py = 180 + 108 * (1 - open_)  # Teller-Unterkante
    c.move_to(0, -350 + hh); c.line_to(0, py - 10); stroke(c, OUT, 34); c.move_to(0, -350 + hh); c.line_to(0, py - 10); stroke(c, "#e9eef5", 18)
    rrect(c, -44, py - 16, 88, 28 + (300 - py - 12) * (1 - open_), 8); fill_keep(c, "#ffd43b"); stroke(c, OUT, 7)
    if label: text(c, label, 0, 400, 50, WHITE, outline=INK, ow=10)
    c.restore()


def curtain(c, x, y, w, h, t, k=1.0, col=("#c2417a", "#7a1f4d")):
    """Vorhang-Bahn, (x,y) = linke obere Ecke; k = wie weit zugezogen (Breite)."""
    ww = w * k
    if ww < 4: return
    c.new_path(); c.move_to(x, y); c.line_to(x + ww, y)
    n = 12
    for i in range(n + 1): c.line_to(x + ww - ww * i / n, y + h + 12 * math.sin(i * 1.6 + t * 1.5))
    c.close_path(); c.set_source(_lin(x, 0, x + ww, 0, (col[0], col[1], col[0], col[1], col[0], col[1], col[0]))); c.fill_preserve(); stroke(c, OUT, 8)
    c.move_to(x - 30, y); c.line_to(x + w + 30, y); c.set_line_cap(cairo.LINE_CAP_ROUND); stroke(c, OUT, 30); c.move_to(x - 30, y); c.line_to(x + w + 30, y); stroke(c, "#d9a441", 18)


def living_room(c, t, warm=0.0, floor=1560):
    """Wohnzimmer-Kulisse: Fenster mit Schnee, Bodenlinie, Warm-Tönung (warm 0..1)."""
    from props5 import window_frame
    c.rectangle(0, floor, W, H - floor); c.set_source(_lin(0, floor, 0, H, ("#a8744a", "#5c3a22"))); c.fill()
    c.move_to(0, floor); c.line_to(W, floor); stroke(c, OUT, 10)
    window_frame(c, W / 2, 900, 560, 420, t)
    if warm > .01: c.rectangle(0, 0, W, H); fill(c, (1, .45, .1, .3 * warm))


def pedal(c, x, y, s, press=0.0):
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(.25 + .25 * press)
    rrect(c, -95, -230, 190, 420, 34); fill_keep(c, "#3a3f4d"); stroke(c, OUT, 12)
    for k in range(6): rrect(c, -68, -195 + k * 62, 136, 28, 12); fill(c, "#aab3c4")
    c.restore()


def door_tag(c, x, y, s, label, temp, col):
    """Schild: Stufe = Temperatur."""
    if s <= .01: return
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -210, -150, 420, 310, 46); fill(c, (0, 0, 0, .28)); rrect(c, -210, -162, 420, 310, 46); fill_keep(c, WHITE); stroke(c, OUT, 9)
    c.arc(0, -70, 70, 0, 2 * math.pi); fill(c, col); text(c, label, 0, -70, 100, WHITE); text(c, temp, 0, 76, 88, INK); c.restore()
