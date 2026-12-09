"""Requisiten 10.12.2026: Nasentropfen, Schal, Taschentuchbox, Rasierer, Haut-Querschnitt mit Haaren, Bleistift,
Bein, Lineal, Glühweintasse, Weihnachtsmarkt-Bude, Thermometer, Lichterkette.
Alle Funktionen: Ursprung = Mitte des Objekts (sofern nicht anders angegeben), s = Skalierung."""
import math, random, cairo
from anim import hexc, fill, fill_keep, stroke, rrect, text, W, H, INK, WHITE, YEL, RED, GREEN

OUT = "#1b1f3a"
CORAL = ("#ff8a7a", "#b8283f")          # Hook-Hintergrund Nase
BATH = ("#8fe3d6", "#1f6f78")           # Badezimmer-Mint
TILE = ("#d8f3ff", "#6aa8c9")
BURGUNDY = ("#7a1f3d", "#1e0612")       # Weihnachtsmarkt-Nacht
GLOW = ("#ffb25b", "#7a2a12")
FOREST = ("#2f7d5b", "#0b2a20")


def _lin(c, x0, y0, x1, y1, cols):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    g.add_color_stop_rgba(0, *hexc(cols[0])); g.add_color_stop_rgba(1, *hexc(cols[1])); return g


# ---------- Nase / Winter ----------
def nose_drip(c, x, y, s, t, amount=1.0, seed=1):
    """Laufende Nase: (x,y) = Nasenloch, Tropfen wächst und fällt periodisch."""
    if amount <= 0.01: return
    c.save(); c.translate(x, y); c.scale(s, s)
    ph = (t * 0.7 + seed * 0.37) % 1
    L = 20 + 60 * min(1, ph * 1.4) * amount
    c.move_to(-9, 0); c.curve_to(-10, L * 0.6, -16, L, 0, L + 14); c.curve_to(16, L, 10, L * 0.6, 9, 0); c.close_path()
    fill_keep(c, (0.65, 0.9, 1, 0.92)); stroke(c, hexc(OUT, 0.6), 3)
    c.arc(-3, L * 0.7, 4, 0, 2 * math.pi); fill(c, (1, 1, 1, 0.8))
    if ph > 0.72:
        k = (ph - 0.72) / 0.28
        yy = L + 30 + k * 260
        c.move_to(0, yy - 22); c.curve_to(14, yy - 2, 12, yy + 12, 0, yy + 12); c.curve_to(-12, yy + 12, -14, yy - 2, 0, yy - 22)
        fill(c, (0.65, 0.9, 1, amount * (1 - k)))
    c.restore()


def scarf(c, x, y, s, t, col=("#ff4d6d", "#a3122f"), up=0.0):
    """Schal um den Hals einer person(); (x,y) = Halsmitte. up 0..1 zieht ihn über Mund und Nase (Kopfradius 150)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    h = 90 + 170 * up
    rrect(c, -170, -h + 40, 340, h, 60); c.set_source(_lin(c, 0, -h, 0, 40, col)); c.fill_preserve(); stroke(c, OUT, 9)
    for k in range(-3, 4):
        c.move_to(k * 46, -h + 50); c.line_to(k * 46, 30); c.set_line_width(5); c.set_source_rgba(1, 1, 1, .18); c.stroke()
    # herabhängendes Ende
    c.move_to(60, 20); c.line_to(150, 20); c.line_to(170 + 6 * math.sin(t * 2), 300); c.line_to(80 + 6 * math.sin(t * 2), 300); c.close_path()
    c.set_source(_lin(c, 0, 20, 0, 300, col)); c.fill_preserve(); stroke(c, OUT, 8)
    for k in range(5):
        c.move_to(85 + k * 18 + 6 * math.sin(t * 2), 300); c.line_to(85 + k * 18 + 6 * math.sin(t * 2), 340); stroke(c, col[1], 8)
    c.restore()


def tissue_box(c, x, y, s, t, pull=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -170, -90, 340, 180, 24); c.set_source(_lin(c, 0, -90, 0, 90, ("#7fd3ff", "#2a6fd6"))); c.fill_preserve(); stroke(c, OUT, 8)
    for k in range(4):
        c.arc(-110 + k * 75, 20, 16, 0, 2 * math.pi); fill(c, (1, 1, 1, .5))
    rrect(c, -80, -100, 160, 26, 13); fill(c, "#1d3f7a")
    w = 1 + 0.06 * math.sin(t * 3)
    c.move_to(-50, -90); c.curve_to(-80 * w, -200 - 90 * pull, 20, -230 - 120 * pull, 10 * w, -300 - 140 * pull)
    c.curve_to(60, -230 - 100 * pull, 90 * w, -180 - 60 * pull, 50, -90); c.close_path(); fill_keep(c, WHITE); stroke(c, OUT, 6)
    c.restore()


# ---------- Rasieren ----------
def razor(c, x, y, s, ang=0.0, col=("#5ad1ff", "#1c6fb8")):
    """Nassrasierer, Klingenkopf oben bei (0,-260)."""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    rrect(c, -34, -200, 68, 440, 34); c.set_source(_lin(c, -34, 0, 34, 0, col)); c.fill_preserve(); stroke(c, OUT, 8)
    for k in range(6):
        rrect(c, -22, 20 + k * 30, 44, 12, 6); fill(c, (1, 1, 1, .3))
    rrect(c, -150, -300, 300, 100, 30); c.set_source(_lin(c, 0, -300, 0, -200, ("#eef3f8", "#8a97ab"))); c.fill_preserve(); stroke(c, OUT, 8)
    for k in range(3):
        c.move_to(-130, -275 + k * 24); c.line_to(130, -275 + k * 24); c.set_line_width(5); c.set_source_rgba(*hexc("#4a5568")); c.stroke()
    rrect(c, -150, -225, 300, 22, 10); fill(c, "#7be3b0")
    c.restore()


def _hair(c, root_x, root_y, length, width, ang, col, cut_y=None, tip=True):
    """Ein Haar von der Wurzel (unten) nach oben, spitz zulaufend. cut_y: Schnitt auf dieser Höhe (stumpf)."""
    pts = 26; L = length
    if cut_y is not None:
        L = min(L, max(0, (root_y - cut_y) / max(0.2, math.cos(ang))))
    if L <= 2: return
    c.save(); c.translate(root_x, root_y); c.rotate(ang)
    left, right = [], []
    for i in range(pts + 1):
        f = i / pts; yy = -f * L
        full_f = (f * L) / length
        wv = width * (1 - full_f ** 1.6 * 0.95) if tip else width
        left.append((-wv / 2, yy)); right.append((wv / 2, yy))
    c.move_to(*left[0])
    for p in left[1:]: c.line_to(*p)
    for p in reversed(right): c.line_to(*p)
    c.close_path(); fill_keep(c, col); stroke(c, hexc(OUT, 0.55), 2)
    c.restore()


def skin_section(c, x, y, s, t, cut=0.0, regrow=0.0, root_glow=0.0, hair_col="#3a2414", n=3, stubble_angle=0.0, label=True):
    """Querschnitt Haut: Oberfläche bei y, Haare mit Wurzel (Follikel) darunter.
    cut 0..1: Haare über der Haut abgeschnitten (1 = komplett), regrow: Stoppeln wachsen mit stumpfer Kante nach."""
    c.save(); c.translate(x, y); c.scale(s, s)
    # Hautschichten
    rrect(c, -460, 0, 920, 520, 40); c.set_source(_lin(c, 0, 0, 0, 520, ("#f6c9a4", "#d98a6a"))); c.fill_preserve(); stroke(c, OUT, 9)
    c.rectangle(-455, 0, 910, 70); fill(c, (1, 0.85, 0.75, 0.6))
    c.move_to(-460, 0); c.line_to(460, 0); stroke(c, OUT, 9)
    rnd = random.Random(4)
    for k in range(18):
        c.arc(-420 + rnd.random() * 840, 120 + rnd.random() * 360, 6 + rnd.random() * 8, 0, 2 * math.pi); fill(c, (1, 1, 1, 0.12))
    xs = [-280, 0, 280][:n] if n == 3 else [-330 + 660 * i / (n - 1) for i in range(n)]
    for i, hx in enumerate(xs):
        ry = 360
        a = -0.18 + 0.18 * i + stubble_angle * 0
        # Follikel + Wurzel
        c.save(); c.translate(hx, ry)
        c.move_to(-34, -330); c.curve_to(-40, -120, -70, -10, -50, 40); c.curve_to(-20, 90, 20, 90, 50, 40); c.curve_to(70, -10, 40, -120, 34, -330)
        fill_keep(c, (0.95, 0.7, 0.6, 1)); stroke(c, hexc(OUT, 0.5), 4)
        c.arc(0, 25, 42, 0, 2 * math.pi); fill_keep(c, "#b86b4b"); stroke(c, hexc(OUT, 0.6), 4)
        if root_glow > 0.01:
            c.arc(0, 25, 60 + 10 * math.sin(t * 6), 0, 2 * math.pi); stroke(c, (0.47, 1, 0.6, root_glow), 8)
        c.restore()
        # Haar
        L_full = 760
        if cut < 0.01:
            _hair(c, hx, ry + 10, L_full, 30, a * 0.5, hair_col)
        else:
            stub = 380 + 60 * regrow  # Länge bis knapp über die Haut
            _hair(c, hx, ry + 10, L_full, 30, a * 0.5 + stubble_angle * (i - 1) * 0.0, hair_col, cut_y=-20 - 70 * regrow)
            # abgeschnittene Spitze fällt weg
            if cut < 0.999:
                c.save(); c.translate(0, -cut * 600); c.push_group()
                c.rectangle(-460, -900, 920, 880); c.clip()
                _hair(c, hx, ry + 10, L_full, 30, a * 0.5, hair_col)
                c.pop_group_to_source(); c.paint_with_alpha(1 - cut); c.restore()
    if label:
        text(c, "HAUT", -360, 60, 40, INK)
        text(c, "HAARWURZEL", 0, 490, 40, WHITE, outline=INK, ow=8)
    c.restore()


def pencil(c, x, y, s, ang=0.0, cut=0.0):
    """Bleistift, Spitze oben. cut 0..1: Spitze abgeschnitten (stumpfe Kante)."""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    rrect(c, -40, -100, 80, 420, 10); c.set_source(_lin(c, -40, 0, 40, 0, ("#ffd43b", "#e0a800"))); c.fill_preserve(); stroke(c, OUT, 7)
    rrect(c, -40, 300, 80, 60, 10); fill_keep(c, "#ff8fa3"); stroke(c, OUT, 7)
    top = -260 + 110 * cut
    wtop = 40 * (1 - (top + 260) / 160) if cut > 0 else 0
    wtop = 40 * (110 * cut / 160)
    c.move_to(-40, -100); c.line_to(-wtop, top); c.line_to(wtop, top); c.line_to(40, -100); c.close_path(); fill_keep(c, "#f3d3a3"); stroke(c, OUT, 7)
    if cut < 0.6:
        c.move_to(-14, -200); c.line_to(0, -260); c.line_to(14, -200); c.close_path(); fill(c, "#333333")
    c.restore()


def leg(c, x, y, s, t, hairy=1.0, shaved=False, col="#f6c9a4", seed=3):
    """Unterschenkel + Fuß von der Seite; (x,y) = Knie oben Mitte, Länge ≈ 700*s."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-80, 0); c.curve_to(-110, 200, -70, 450, -60, 600); c.line_to(-60, 640); c.curve_to(-60, 700, 0, 720, 180, 720)
    c.curve_to(230, 720, 230, 660, 180, 650); c.line_to(60, 620); c.curve_to(70, 420, 100, 220, 80, 0); c.close_path()
    fill_keep(c, col); stroke(c, OUT, 8)
    rnd = random.Random(seed)
    if hairy > 0.01:
        for k in range(40):
            yy = 40 + rnd.random() * 520; xx = -70 + rnd.random() * 140
            L = (26 if not shaved else 9) * hairy
            c.move_to(xx, yy); c.line_to(xx + L * 0.5, yy - L); c.set_line_width(4 if not shaved else 5)
            c.set_source_rgba(0.23, 0.14, 0.08, 0.85); c.stroke()
    c.restore()


def ruler(c, x, y, s, ang=0.0):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    rrect(c, -300, -40, 600, 80, 10); fill_keep(c, "#ffe08a"); stroke(c, OUT, 6)
    for k in range(31):
        h = 30 if k % 5 == 0 else 16
        c.move_to(-280 + k * 18.6, -40); c.line_to(-280 + k * 18.6, -40 + h); stroke(c, OUT, 3)
    c.restore()


# ---------- Glühwein / Weihnachtsmarkt ----------
def mug(c, x, y, s, t, col=("#ff6b5a", "#a81f2c"), drink="#7a0f2a", steam=1.0, star=True, tilt=0.0):
    """Henkeltasse (Weihnachtsmarkt-Becher); (x,y) = Mitte."""
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s, s)
    c.arc(130, 0, 70, -1.2, 1.2); c.set_line_width(34); c.set_source_rgba(*hexc(col[1])); c.stroke()
    c.arc(130, 0, 70, -1.2, 1.2); c.set_line_width(14); c.set_source_rgba(*hexc(col[0])); c.stroke()
    c.move_to(-130, -150); c.line_to(130, -150); c.line_to(110, 160); c.curve_to(105, 190, 80, 200, 60, 200)
    c.line_to(-60, 200); c.curve_to(-80, 200, -105, 190, -110, 160); c.close_path()
    c.set_source(_lin(c, -130, 0, 130, 0, col)); c.fill_preserve(); stroke(c, OUT, 9)
    c.save(); c.translate(0, -150); c.scale(1, 0.22); c.arc(0, 0, 130, 0, 2 * math.pi); c.restore(); fill_keep(c, drink); stroke(c, OUT, 7)
    if star:
        c.save(); c.translate(0, 30)
        for k in range(10):
            r = 52 if k % 2 == 0 else 22; a = -math.pi / 2 + k * math.pi / 5
            (c.move_to if k == 0 else c.line_to)(r * math.cos(a), r * math.sin(a))
        c.close_path(); fill_keep(c, YEL); stroke(c, OUT, 5); c.restore()
    if steam > 0.01:
        for k in range(3):
            ph = (t * 0.7 + k / 3) % 1
            xx = -60 + k * 60
            c.move_to(xx, -180 - ph * 160); c.rel_curve_to(25, -30, -25, -60, 0, -90)
            c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(1, 1, 1, 0.55 * steam * (1 - ph)); c.stroke()
    c.restore()


def string_lights(c, y, t, x0=-20, x1=W + 20, sag=70, n=14, seed=2):
    c.move_to(x0, y); c.curve_to(x0 + (x1 - x0) * 0.3, y + sag, x0 + (x1 - x0) * 0.7, y + sag, x1, y)
    c.set_line_width(4); c.set_source_rgba(0.1, 0.1, 0.1, 0.8); c.stroke()
    cols = [(1, .85, .3), (1, .4, .35), (.5, 1, .6), (.5, .8, 1)]
    for k in range(n):
        f = (k + 0.5) / n; xx = x0 + (x1 - x0) * f
        yy = y + sag * 4 * f * (1 - f) * 0.75 + 14
        tw = 0.6 + 0.4 * math.sin(t * 4 + k * 1.7)
        col = cols[(k + seed) % 4]
        g = cairo.RadialGradient(xx, yy, 2, xx, yy, 34)
        g.add_color_stop_rgba(0, *col, 0.9 * tw); g.add_color_stop_rgba(1, *col, 0)
        c.arc(xx, yy, 34, 0, 2 * math.pi); c.set_source(g); c.fill()
        c.arc(xx, yy, 10, 0, 2 * math.pi); c.set_source_rgba(*col, 1); c.fill()


def market_stall(c, x, y, s, t, roof=("#d62839", "#8a1020"), sign="GLÜHWEIN"):
    """Holzbude mit Dach; (x,y) = Boden Mitte, Breite ≈ 700*s."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.rectangle(-330, -520, 660, 520); c.set_source(_lin(c, 0, -520, 0, 0, ("#a8693b", "#6a3a1c"))); c.fill_preserve(); stroke(c, OUT, 9)
    for k in range(1, 8):
        c.move_to(-330 + k * 82, -520); c.line_to(-330 + k * 82, 0); c.set_line_width(4); c.set_source_rgba(0, 0, 0, .18); c.stroke()
    c.rectangle(-280, -460, 560, 250); fill_keep(c, "#2a1208"); stroke(c, OUT, 7)
    g = cairo.RadialGradient(0, -340, 10, 0, -340, 300); g.add_color_stop_rgba(0, 1, .8, .4, .7); g.add_color_stop_rgba(1, 1, .6, .2, 0)
    c.rectangle(-280, -460, 560, 250); c.set_source(g); c.fill()
    rrect(c, -350, -220, 700, 50, 10); fill_keep(c, "#c58a52"); stroke(c, OUT, 7)
    c.move_to(-400, -500); c.line_to(0, -760); c.line_to(400, -500); c.close_path()
    c.set_source(_lin(c, 0, -760, 0, -500, roof)); c.fill_preserve(); stroke(c, OUT, 9)
    c.move_to(-400, -500); c.line_to(0, -760); c.line_to(400, -500); c.set_line_width(22); c.set_source_rgba(1, 1, 1, .9); c.stroke()
    rrect(c, -210, -640, 420, 90, 16); fill_keep(c, "#fff4dc"); stroke(c, OUT, 6)
    text(c, sign, 0, -595, 56, "#8a1020")
    for k in range(3):
        mug(c, -170 + k * 170, -270, 0.32, t + k, steam=0.7)
    c.restore()


def thermometer(c, x, y, s, frac, col="#ff4d4d", label=None):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -34, -300, 68, 370, 34); fill_keep(c, WHITE); stroke(c, OUT, 8)
    for k in range(7):
        c.move_to(34, -260 + k * 45); c.line_to(60, -260 + k * 45); stroke(c, OUT, 5)
    c.arc(0, 110, 62, 0, 2 * math.pi); fill_keep(c, col); stroke(c, OUT, 8)
    h = 340 * max(0, min(1, frac)); rrect(c, -16, 80 - h, 32, h + 30, 16); fill(c, col)
    if label: text(c, label, 0, 230, 54, WHITE, outline=INK, ow=10)
    c.restore()


def heat_arrows(c, x, y, r, t, a=1.0, out=True, n=8, col=(1, .5, .2)):
    """Pfeile radial nach außen (out) bzw. innen; Wärmeabgabe."""
    if a <= 0.01: return
    for k in range(n):
        ang = k * 2 * math.pi / n + 0.2
        ph = (t * 0.9 + k * 0.13) % 1
        d = r + (ph if out else 1 - ph) * 120
        px, py = x + d * math.cos(ang), y + d * math.sin(ang)
        c.save(); c.translate(px, py); c.rotate(ang if out else ang + math.pi)
        c.move_to(-26, 0); c.line_to(26, 0); c.move_to(10, -16); c.line_to(26, 0); c.line_to(10, 16)
        c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*col, a * (1 - ph * 0.7)); c.stroke()
        c.restore()
