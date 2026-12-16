"""Requisiten 17.12.2026: großer Magen mit Gesicht, Darmrohr mit Muskelwelle, Putzkolonnen-Figur, GRRR-Schriftzug, Dudelsack,
Pizzastück, Apfel, Fäustling mit Schnee, Schneehaufen, Flocke mit Fangnetz, Kältekammer, Hund, Skyline, Streusalz,
offenes Fenster mit wehendem Vorhang, Oma, Nacken von hinten.
Ursprung = Mitte des Objekts (sofern nicht anders angegeben), s = Skalierung."""
import math, random, cairo
from anim import hexc, fill, fill_keep, stroke, rrect, text, clamp, W, H, INK, WHITE, YEL, RED, GREEN

OUT = "#1b1f3a"
LIME = ("#a6dd63", "#2c6a33")          # Frühstücks-Grün (Hook Magenknurren)
GUT = ("#ff9fb0", "#7d2340")
SNOWROSE = ("#ffc9e0", "#6a78cc")      # Rosa Wintermorgen (Hook Schnee essen)
ICE = ("#9fd4f5", "#2a5d94")
DRAFT = ("#8a7cf0", "#241a5c")         # Sturm-Violett (Hook Zugluft)
DUSTY = ("#b9c0cc", "#4a5366")
OLIVE = ("#d8c27a", "#6b5a24")


def _lin(x0, y0, x1, y1, cols):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    for k, col in enumerate(cols): g.add_color_stop_rgba(k / (len(cols) - 1), *(hexc(col) if isinstance(col, str) else col))
    return g


def _rad(x, y, r, cols):
    g = cairo.RadialGradient(x - r * .3, y - r * .35, r * .05, x, y, r * 1.1)
    for k, col in enumerate(cols): g.add_color_stop_rgba(k / (len(cols) - 1), *(hexc(col) if isinstance(col, str) else col))
    return g


def _face(c, x, y, r, t, mood="happy"):
    """Einfaches Gesicht. mood: happy | shock | grim | sleepy"""
    bl = .12 if (t % 3.1) < .12 else 1
    for sx in (-1, 1):
        if mood == "sleepy":
            c.arc(x + sx * r * .38, y, r * .13, .1 * math.pi, .9 * math.pi); c.set_line_cap(cairo.LINE_CAP_ROUND); stroke(c, INK, r * .07); continue
        c.save(); c.translate(x + sx * r * .38, y); c.scale(1, bl); c.arc(0, 0, r * (.22 if mood == "shock" else .17), 0, 2 * math.pi); fill_keep(c, WHITE); stroke(c, OUT, r * .04)
        c.arc(0, r * .02, r * .09, 0, 2 * math.pi); fill(c, INK); c.restore()
        if mood == "grim": c.move_to(x + sx * r * .62, y - r * .36); c.line_to(x + sx * r * .18, y - r * .2); c.set_line_cap(cairo.LINE_CAP_ROUND); stroke(c, INK, r * .08)
    if mood == "shock": c.save(); c.translate(x, y + r * .48); c.scale(1, 1.25); c.arc(0, 0, r * .16, 0, 2 * math.pi); c.restore(); fill(c, "#5a0f2c")
    elif mood == "grim": c.arc(x, y + r * .62, r * .24, 1.15 * math.pi, 1.85 * math.pi); stroke(c, INK, r * .08)
    else: c.arc(x, y + r * .24, r * .26, .15 * math.pi, .85 * math.pi); c.set_line_cap(cairo.LINE_CAP_ROUND); stroke(c, INK, r * .08)


# ---------- Bauch ----------
def _stom(c):
    c.move_to(-90, -330); c.curve_to(-80, -210, -70, -190, -20, -200); c.curve_to(190, -260, 330, -60, 270, 110)
    c.curve_to(210, 290, -30, 320, -190, 210); c.curve_to(-250, 170, -290, 190, -330, 240); c.line_to(-400, 170)
    c.curve_to(-340, 70, -260, 60, -190, 80); c.curve_to(-120, 100, -110, 10, -140, -70); c.curve_to(-170, -150, -175, -230, -180, -330); c.close_path()


def big_stomach(c, x, y, s, t, full=0.0, mood="happy", shake=0.0):
    """Großer Magen mit Gesicht; full 0..1 = Füllstand (Essensbrei), shake 0..1 = knurrt."""
    c.save(); c.translate(x + shake * 12 * math.sin(t * 50), y); c.scale(s * (1 + .035 * shake * math.sin(t * 23)), s * (1 - .035 * shake * math.sin(t * 23)))
    _stom(c); c.set_source(_lin(0, -330, 0, 300, ("#ffd0dd", "#ff86a8"))); c.fill_preserve(); stroke(c, "#b5184f", 16)
    if full > .01:
        c.save(); _stom(c); c.clip(); top = 300 - 440 * full
        c.move_to(-420, 400)
        for k in range(22): xx = -420 + k * 40; c.line_to(xx, top + 12 * math.sin(k * .9 + t * 2.4))
        c.line_to(440, 400); c.close_path(); fill(c, "#e2a24b")
        rnd = random.Random(4)
        for k in range(22):
            px, py = -300 + rnd.random() * 600, top + 40 + rnd.random() * 300
            c.arc(px, py, 14 + rnd.random() * 18, 0, 2 * math.pi); fill(c, rnd.choice(("#c9402e", "#7fb03f", "#f4dc7b", "#8a5428")))
        c.restore()
    _stom(c); stroke(c, "#b5184f", 12)
    _face(c, 70, 0, 150, t, mood); c.restore()


def growl(c, x, y, s, t, word="GRRRR", col=YEL):
    """Wackelnder Comic-Schriftzug."""
    if s <= .01: return
    c.save(); c.translate(x, y); c.scale(s, s)
    n = len(word)
    for k, ch in enumerate(word):
        c.save(); c.translate((k - (n - 1) / 2) * 92, 12 * math.sin(t * 22 + k * 1.7)); c.rotate(.12 * math.sin(t * 17 + k)); text(c, ch, 0, 0, 120 + 8 * k, col, outline=INK, ow=20); c.restore()
    c.restore()


def cleaner(c, x, y, s, t, col=("#7ad7ff", "#1c74c4"), sweep=1.0, sleep=False):
    """Putzkolonnen-Figur: runde Figur mit Kappe und Besen. (x,y) = Füße."""
    c.save(); c.translate(x, y - (0 if sleep else 10 * abs(math.sin(t * 7)))); c.scale(s, s)
    a = 0 if sleep else .28 * math.sin(t * 7) * sweep
    for sx in (-1, 1): rrect(c, sx * 38 - 26, -24, 52, 28, 14); fill(c, OUT)
    c.save(); c.translate(105, -110); c.rotate(a)
    c.move_to(0, -150); c.line_to(0, 70); c.set_line_cap(cairo.LINE_CAP_ROUND); stroke(c, OUT, 26); c.move_to(0, -150); c.line_to(0, 70); stroke(c, "#c98b52", 14)
    c.move_to(-34, 60); c.line_to(34, 60); c.line_to(58, 120); c.line_to(-58, 120); c.close_path(); fill_keep(c, YEL); stroke(c, OUT, 8)
    for k in (-1, 0, 1): c.move_to(k * 14, 72); c.line_to(k * 26, 116); stroke(c, "#c98b1a", 5)
    c.restore()
    c.arc(0, -110, 92, 0, 2 * math.pi); c.set_source(_rad(0, -110, 92, ("#e4f7ff", *col))); c.fill_preserve(); stroke(c, OUT, 9)
    _face(c, 0, -115, 80, t, "sleepy" if sleep else "happy")
    c.arc(0, -150, 78, math.pi, 2 * math.pi); c.close_path(); fill_keep(c, RED); stroke(c, OUT, 8); rrect(c, -20, -166, 120, 24, 12); fill_keep(c, "#c2232e"); stroke(c, OUT, 6)
    c.move_to(84, -100); c.line_to(108, -92); stroke(c, OUT, 18)
    c.restore()


def gut_wave(c, y, t, amp=1.0, r=150, junk=1.0, air=0.0, speed=230):
    """Darmrohr quer über das Bild mit laufender Muskelwelle; junk = Reste, air = Luftblasen und Flüssigkeit."""
    period = 620; ph = (t * speed) % period
    def rad(xx):
        d = ((xx - ph + period / 2) % period) - period / 2
        return r * (1 - .52 * amp * math.exp(-(d / 95) ** 2))
    c.new_path()
    for k in range(0, 57): c.line_to(k * 20 - 20, y - rad(k * 20 - 20))
    for k in range(56, -1, -1): c.line_to(k * 20 - 20, y + rad(k * 20 - 20))
    c.close_path(); p = c.copy_path(); c.set_source(_lin(0, y - r, 0, y + r, ("#ffb3c4", "#ffe0e6", "#ff9ab2"))); c.fill_preserve(); stroke(c, "#b5184f", 40); c.append_path(p); stroke(c, "#ff7fa0", 24)
    c.save(); c.append_path(p); c.clip()
    if air > .01:
        c.rectangle(0, y + r * .1, W, r); fill(c, (.35, .72, .95, .55 * air))
        for k in range(16):
            xx = (k * 173 + t * speed * (.9 + .02 * k)) % (W + 80) - 40; c.arc(xx, y - 30 + 90 * math.sin(k * 2.3 + t * 3) * .7, 16 + (k * 7) % 22, 0, 2 * math.pi); fill_keep(c, (1, 1, 1, .55 * air)); stroke(c, (.2, .5, .8, .8 * air), 4)
    if junk > .01:
        for k in range(14):
            xx = (k * 211 + t * speed) % (W + 80) - 40; yy = y + 55 * math.sin(k * 1.9 + t * 1.5); c.save(); c.translate(xx, yy); c.rotate(k + t)
            rrect(c, -20, -14, 40, 28, 9); fill_keep(c, ("#c9402e", "#7fb03f", "#e2a24b", "#8a5428")[k % 4]); stroke(c, OUT, 4); c.restore()
    c.restore()
    return lambda xx: rad(xx), ph


def bagpipe(c, x, y, s, t, blow=1.0):
    """Dudelsack mit Karo-Muster."""
    c.save(); c.translate(x, y); c.scale(s, s); b = 1 + .05 * blow * math.sin(t * 9)
    for dx, l, a in ((-90, 330, -.28), (0, 390, -.05), (90, 300, .2)):
        c.save(); c.translate(dx, -70); c.rotate(a); rrect(c, -17, -l, 34, l, 12); fill_keep(c, "#4a2a18"); stroke(c, OUT, 7)
        for q in (.35, .7): rrect(c, -24, -l * q, 48, 22, 8); fill_keep(c, "#f2e6c8"); stroke(c, OUT, 5)
        rrect(c, -30, -l - 14, 60, 34, 10); fill_keep(c, "#f2e6c8"); stroke(c, OUT, 6); c.restore()
    c.save(); c.translate(150, 130); c.rotate(-.5); rrect(c, -16, 0, 32, 300, 12); fill_keep(c, "#4a2a18"); stroke(c, OUT, 7)
    for k in range(5): c.arc(0, 60 + k * 42, 7, 0, 2 * math.pi); fill(c, "#f2e6c8")
    c.restore()
    c.save(); c.scale(b, b); c.rotate(-.15); c.scale(1, .68); c.arc(0, 0, 240, 0, 2 * math.pi); c.restore(); fill_keep(c, "#c2232e"); p = c.copy_path(); c.save(); c.clip()
    for k in range(-5, 6):
        c.move_to(k * 70, -260); c.line_to(k * 70 + 40, 260); stroke(c, (.05, .2, .15, .55), 24); c.move_to(-280, k * 60); c.line_to(280, k * 60 - 30); stroke(c, (.05, .2, .15, .45), 20); c.move_to(-280, k * 60 + 28); c.line_to(280, k * 60 - 2); stroke(c, (1, .85, .3, .7), 4)
    c.restore(); c.append_path(p); stroke(c, OUT, 10); c.restore()


def pizza(c, x, y, s, t=0.0, ang=0.0):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.move_to(-170, -150); c.curve_to(-60, -200, 60, -200, 170, -150); c.line_to(0, 230); c.close_path(); c.set_line_join(cairo.LINE_JOIN_ROUND); fill_keep(c, "#ffd05a"); stroke(c, OUT, 12)
    c.move_to(-175, -150); c.curve_to(-60, -205, 60, -205, 175, -150); c.set_line_cap(cairo.LINE_CAP_ROUND); stroke(c, OUT, 66); c.move_to(-175, -150); c.curve_to(-60, -205, 60, -205, 175, -150); stroke(c, "#d18a3c", 48)
    for px, py in ((-65, -70), (55, -60), (0, 60)): c.arc(px, py, 38, 0, 2 * math.pi); fill_keep(c, "#d8352c"); stroke(c, "#8f1a15", 6)
    for px, py in ((-10, -100), (20, 5), (-35, 20)): c.arc(px, py, 10, 0, 2 * math.pi); fill(c, "#4b9b3c")
    c.restore()


def apple(c, x, y, s, bite=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.push_group(); c.move_to(0, -90); c.curve_to(80, -160, 190, -90, 160, 40); c.curve_to(130, 160, 60, 180, 0, 150); c.curve_to(-60, 180, -130, 160, -160, 40); c.curve_to(-190, -90, -80, -160, 0, -90); c.close_path()
    c.set_source(_rad(0, 20, 180, ("#ff9a8a", "#e8323c", "#a3121f"))); c.fill_preserve(); stroke(c, OUT, 10)
    c.move_to(0, -90); c.curve_to(0, -130, 10, -150, 30, -175); c.set_line_cap(cairo.LINE_CAP_ROUND); stroke(c, "#5c3a1c", 16)
    c.move_to(20, -130); c.curve_to(60, -190, 120, -180, 140, -160); c.curve_to(110, -120, 60, -110, 20, -130); fill_keep(c, "#5fbf4a"); stroke(c, OUT, 7)
    if bite > .01:
        c.set_operator(cairo.OPERATOR_CLEAR)
        for dx, dy in ((170, -40), (185, 20), (160, 75)): c.arc(dx, dy, 52 * bite, 0, 2 * math.pi); c.fill()
        c.set_operator(cairo.OPERATOR_OVER)
    c.pop_group_to_source(); c.paint(); c.restore()


# ---------- Schnee essen ----------
def snow_pile(c, x, y, s, t=0.0, kind="clean"):
    """Schneehaufen, (x,y) = Boden-Mitte. kind: clean | yellow | dirty."""
    c.save(); c.translate(x, y); c.scale(s, s)
    top = {"clean": "#ffffff", "yellow": "#ffffff", "dirty": "#c9ccd1"}[kind]; low = {"clean": "#cfe3f5", "yellow": "#dfe9f2", "dirty": "#7c828c"}[kind]
    def path(): c.move_to(-260, 0); c.curve_to(-250, -110, -170, -120, -140, -170); c.curve_to(-90, -270, 60, -290, 110, -190); c.curve_to(180, -170, 250, -110, 260, 0); c.close_path()
    path(); c.set_source(_lin(0, -260, 0, 0, (top, low))); c.fill_preserve(); stroke(c, OUT, 9)
    c.save(); path(); c.clip()
    if kind == "yellow":
        for dx, dy, r in ((10, -150, 80), (60, -90, 60), (-30, -70, 46)): c.save(); c.translate(dx, dy); c.scale(1, .7); c.arc(0, 0, r, 0, 2 * math.pi); c.restore(); fill(c, (1, .82, .1, .75))
    rnd = random.Random(3)
    if kind == "dirty":
        for k in range(46): c.arc(-250 + rnd.random() * 500, -rnd.random() * 240, 4 + rnd.random() * 11, 0, 2 * math.pi); fill(c, rnd.choice(("#3a3d44", "#5c4a38", "#8a8f99")))
    c.restore(); c.restore()


def mitten_snow(c, x, y, s, t, col=("#ff5a6e", "#b8233a"), sparkle_=1.0):
    """Fäustling von vorn mit einer Handvoll Schnee."""
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -110, 170, 220, 110, 30); fill_keep(c, WHITE); stroke(c, OUT, 9)
    for k in range(5): c.move_to(-80 + k * 40, 180); c.line_to(-80 + k * 40, 270); stroke(c, "#c9d6e6", 8)
    c.save(); c.translate(-150, 40); c.rotate(-.6); rrect(c, -50, -110, 100, 200, 50); fill_keep(c, col[0]); stroke(c, OUT, 9); c.restore()
    c.move_to(-135, 180); c.curve_to(-190, -20, -170, -90, -120, -110); c.line_to(150, -110); c.curve_to(200, -60, 190, 60, 135, 180); c.close_path(); c.set_source(_lin(0, -110, 0, 180, col)); c.fill_preserve(); stroke(c, OUT, 9)
    for dx, dy, r in ((-85, -110, 80), (0, -165, 105), (90, -115, 85), (10, -95, 95)): c.arc(dx, dy, r, 0, 2 * math.pi); fill_keep(c, WHITE); stroke(c, OUT, 9)
    for dx, dy, r in ((-85, -110, 78), (0, -165, 103), (90, -115, 83), (10, -95, 93)): c.arc(dx, dy, r, 0, 2 * math.pi); fill(c, "#f5faff")
    c.arc(-20, -200, 34, 0, 2 * math.pi); fill(c, (1, 1, 1, 1)); c.save(); c.translate(20, -60); c.scale(1, .4); c.arc(0, 0, 120, 0, 2 * math.pi); c.restore(); fill(c, (.7, .83, .95, .5))
    c.restore()


def flake_net(c, x, y, r, t, caught=0.0, net=1.0):
    """Schneeflocke mit Fangnetz und eingefangenen Schmutzteilchen (caught 0..1)."""
    from props4 import ice_crystal
    c.save(); c.translate(x, y); c.rotate(.12 * math.sin(t * 1.4))
    if net > .01:
        for q in (.35, .62, .9):
            for k in range(7): c.line_to(r * q * math.cos(k * math.pi / 3), r * q * math.sin(k * math.pi / 3))
            stroke(c, (1, 1, 1, .75 * net), 5)
    c.set_line_cap(cairo.LINE_CAP_ROUND); ice_crystal(c, 0, 0, r, 0, (1, 1, 1, 1), 14)
    rnd = random.Random(9); n = int(22 * caught)
    for k in range(22):
        a, d, rr = rnd.random() * 6.28, r * (.2 + .7 * rnd.random()), 9 + rnd.random() * 13
        if k < n: c.arc(d * math.cos(a), d * math.sin(a), rr, 0, 2 * math.pi); fill_keep(c, "#4a4038"); stroke(c, "#8a7a6a", 4)
    c.restore()


def cold_chamber(c, x, y, s, t, gas=0.0, dirt=0.0):
    """Kältekammer aus Glas mit Schnee; Auspuffrohr links bläst Abgase hinein."""
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -330, -300, 660, 600, 40); c.set_source(_lin(0, -300, 0, 300, ((.85, .96, 1, .45), (.6, .82, 1, .35)))); c.fill()
    c.save(); rrect(c, -330, -300, 660, 600, 40); c.clip()
    for k in range(16):
        ph = (t * .28 + k / 16) % 1; c.arc(-330 + ph * 640, 20 + 130 * math.sin(k * 2.1 + t) - 60 * ph, 34 + 60 * ph, 0, 2 * math.pi); fill(c, (.25, .25, .28, .42 * gas * (1 - ph)))
    c.move_to(-340, 310); c.line_to(-340, 130); c.curve_to(-200, 60, -100, 150, 20, 100); c.curve_to(140, 50, 240, 130, 340, 90); c.line_to(340, 310); c.close_path(); fill_keep(c, WHITE); stroke(c, "#b7d2ea", 6)
    rnd = random.Random(6)
    for k in range(int(60 * dirt)): c.arc(-310 + rnd.random() * 620, 150 + rnd.random() * 140, 5 + rnd.random() * 9, 0, 2 * math.pi); fill(c, "#4a4038")
    c.restore(); rrect(c, -330, -300, 660, 600, 40); stroke(c, OUT, 16); rrect(c, -318, -288, 636, 576, 34); stroke(c, (1, 1, 1, .6), 6)
    c.move_to(-240, -250); c.line_to(-290, -120); c.set_line_cap(cairo.LINE_CAP_ROUND); stroke(c, (1, 1, 1, .7), 16)
    rrect(c, -480, 0, 180, 64, 20); c.set_source(_lin(0, 0, 0, 64, ("#e5e9f0", "#7d8798"))); c.fill_preserve(); stroke(c, OUT, 9)
    rrect(c, -350, 300, 700, 44, 12); fill_keep(c, "#39415a"); stroke(c, OUT, 8); c.restore()


def dog(c, x, y, s, t, flip=False):
    """Dackelartiger Hund von der Seite, (x,y) = Boden-Mitte."""
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s)
    c.move_to(-150, -130); c.curve_to(-210, -170, -220, -210 + 25 * math.sin(t * 12), -200, -240); c.set_line_cap(cairo.LINE_CAP_ROUND); stroke(c, OUT, 34); c.move_to(-150, -130); c.curve_to(-210, -170, -220, -210 + 25 * math.sin(t * 12), -200, -240); stroke(c, "#b06a35", 20)
    for dx in (-130, -70, 80, 130): rrect(c, dx - 20, -80, 40, 82, 16); fill_keep(c, "#8f5226"); stroke(c, OUT, 8)
    rrect(c, -180, -170, 350, 120, 60); fill_keep(c, "#b06a35"); stroke(c, OUT, 9)
    c.arc(190, -210, 72, 0, 2 * math.pi); fill_keep(c, "#b06a35"); stroke(c, OUT, 9); rrect(c, 200, -222, 120, 64, 30); fill_keep(c, "#d99a63"); stroke(c, OUT, 8)
    c.arc(316, -204, 18, 0, 2 * math.pi); fill(c, INK); c.arc(214, -232, 11, 0, 2 * math.pi); fill(c, INK)
    c.save(); c.translate(150, -240); c.rotate(.25); rrect(c, -30, 0, 58, 120, 29); fill_keep(c, "#7a4420"); stroke(c, OUT, 8); c.restore()
    rrect(c, 108, -158, 70, 22, 10); fill_keep(c, RED); stroke(c, OUT, 5); c.restore()


def skyline(c, y, t, lit=1.0, seed=8, col="#3a4468"):
    """Hochhaus-Silhouette über die ganze Breite, Boden bei y."""
    rnd = random.Random(seed); x = -20
    while x < W:
        w, h = 110 + rnd.random() * 90, 260 + rnd.random() * 380
        c.rectangle(x, y - h, w, h); fill_keep(c, col); stroke(c, OUT, 7); c.rectangle(x - 4, y - h - 16, w + 8, 22); fill(c, WHITE)
        for a in range(int(w // 42)):
            for b in range(int(h // 62) - 1):
                if rnd.random() < .6: c.rectangle(x + 16 + a * 40, y - h + 30 + b * 60, 22, 32); fill(c, (1, .85, .4, .9 * lit))
        x += w + 6


def salt_bag(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s); c.move_to(-120, -150); c.line_to(120, -150); c.curve_to(150, 0, 150, 100, 130, 170); c.line_to(-130, 170); c.curve_to(-150, 100, -150, 0, -120, -150); c.close_path()
    fill_keep(c, "#4dabf7"); stroke(c, OUT, 10); rrect(c, -125, -185, 250, 50, 14); fill_keep(c, "#1c6fb8"); stroke(c, OUT, 8); text(c, "STREU-", 0, -30, 58, WHITE); text(c, "SALZ", 0, 40, 72, WHITE)
    for k in range(9): c.save(); c.translate(-180 + k * 45, 190 + 10 * math.sin(k * 3)); c.rotate(k); c.rectangle(-9, -9, 18, 18); fill_keep(c, WHITE); stroke(c, "#8fb0cc", 3); c.restore()
    c.restore()


# ---------- Zugluft ----------
def open_window(c, x, y, w, h, t, open_=1.0, blow=1.0, night=False):
    """Fenster mit nach innen offenen Flügeln (open_ 0..1) und wehenden Gardinen. (x,y) = Mitte."""
    from props5 import window_frame
    if open_ < .03: window_frame(c, x, y, w, h, t, night=night)
    else:
        rrect(c, x - w / 2, y - h / 2, w, h, 16); c.set_source(_lin(0, y - h / 2, 0, y + h / 2, ("#cfe8ff", "#7fa9dc"))); c.fill(); rnd = random.Random(5)
        for i in range(34):
            px = x - w / 2 + (rnd.random() * w + t * 70) % w; py = y - h / 2 + (rnd.random() * h + t * 90 * (.6 + rnd.random())) % h; c.arc(px, py, 4 + rnd.random() * 5, 0, 2 * math.pi); fill(c, WHITE)
        rrect(c, x - w / 2, y - h / 2, w, h, 16); stroke(c, "#f4efe6", 26)
        rrect(c, x - w / 2 - 60, y + h / 2 - 6, w + 120, 46, 12); fill_keep(c, "#f7f2ea"); stroke(c, OUT, 6)
        for sx in (-1, 1):
            e = x + sx * w / 2; k = w * .5 * (1 - 1.35 * open_); sk = 46 * open_
            c.move_to(e, y - h / 2); c.line_to(e - sx * k, y - h / 2 - sk); c.line_to(e - sx * k, y + h / 2 + sk); c.line_to(e, y + h / 2); c.close_path(); fill_keep(c, (.86, .95, 1, .5)); c.set_line_join(cairo.LINE_JOIN_ROUND); stroke(c, OUT, 26); 
            c.move_to(e, y - h / 2); c.line_to(e - sx * k, y - h / 2 - sk); c.line_to(e - sx * k, y + h / 2 + sk); c.line_to(e, y + h / 2); c.close_path(); stroke(c, "#f4efe6", 16)
    top = y - h / 2 - 70
    for sx in (-1, 1):
        x0 = x + sx * (w / 2 + 130); c.new_path(); c.move_to(x0 + sx * 40, top); c.line_to(x0 - sx * 110, top); n = 14
        for k in range(n + 1):
            q = k / n; c.line_to(x0 - sx * (110 - 60 * q) + blow * q * (sx * 10 + 46 * math.sin(t * 5 - q * 5 + sx)), top + (h + 190) * q)
        for k in range(n, -1, -1):
            q = k / n; c.line_to(x0 + sx * 40 + blow * q * 34 * math.sin(t * 5 - q * 5 + sx + .6), top + (h + 190) * q)
        c.close_path(); c.set_source(_lin(x0 - 110, 0, x0 + 110, 0, ("#ffe3a1", "#f0b54a", "#ffe3a1", "#f0b54a"))); c.fill_preserve(); stroke(c, OUT, 7)
    c.move_to(x - w / 2 - 190, top); c.line_to(x + w / 2 + 190, top); c.set_line_cap(cairo.LINE_CAP_ROUND); stroke(c, OUT, 28); c.move_to(x - w / 2 - 190, top); c.line_to(x + w / 2 + 190, top); stroke(c, "#b07a3a", 16)


def granny(c, x, y, s, t, mood="grim", talk=0.0, scarf_=False, point=0.0):
    """Oma mit Dutt, Brille, Strickjacke; (x,y) = Kopfmitte. mood wie _face. point 0..1 = Zeigefinger hoch."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-330, 640); c.curve_to(-320, 300, -230, 190, 0, 180); c.curve_to(230, 190, 320, 300, 330, 640); c.close_path(); c.set_source(_lin(0, 180, 0, 640, ("#c05a9a", "#7a2a66"))); c.fill_preserve(); stroke(c, OUT, 10)
    c.move_to(0, 200); c.line_to(0, 640); stroke(c, OUT, 6)
    for k in range(4): c.arc(26, 290 + k * 95, 14, 0, 2 * math.pi); fill_keep(c, "#ffe08a"); stroke(c, OUT, 4)
    if point > .01:
        c.save(); c.translate(260, 330); c.rotate(-.1 + .12 * math.sin(t * 9)); rrect(c, -50, -250 * point, 100, 270 * point + 40, 50); fill_keep(c, "#a03f82"); stroke(c, OUT, 9)
        rrect(c, -16, -400 * point, 34, 130, 17); fill_keep(c, "#f6c9a4"); stroke(c, OUT, 7); c.arc(0, -270 * point, 52, 0, 2 * math.pi); fill_keep(c, "#f6c9a4"); stroke(c, OUT, 8); c.restore()
    rrect(c, -55, 120, 110, 90, 30); fill_keep(c, "#e9b78f"); stroke(c, OUT, 8)
    c.arc(0, -205, 78, 0, 2 * math.pi); fill_keep(c, "#e3e6ee"); stroke(c, OUT, 9); c.arc(0, -205, 40, .3, 5); stroke(c, "#b9bfcc", 8)
    c.arc(0, -20, 188, 0, 2 * math.pi); fill_keep(c, "#e3e6ee"); stroke(c, OUT, 9)
    c.save(); c.scale(1, 1.03); c.arc(0, 10, 160, 0, 2 * math.pi); c.restore(); fill_keep(c, "#f6c9a4"); stroke(c, OUT, 8)
    c.save(); c.arc(0, 10, 164, 0, 2 * math.pi); c.clip(); c.move_to(-180, -40); c.curve_to(-120, -60, -60, -100, 0, -130); c.curve_to(60, -100, 120, -60, 180, -40); c.line_to(180, -200); c.line_to(-180, -200); c.close_path(); fill_keep(c, "#e3e6ee"); stroke(c, OUT, 6); c.restore()
    for sx in (-1, 1):
        c.arc(sx * 66, 0, 48, 0, 2 * math.pi); fill_keep(c, (1, 1, 1, .85)); stroke(c, "#c2232e", 10)
        bl = .12 if (t % 3.4) < .12 else 1; c.save(); c.translate(sx * 62, 4); c.scale(1, bl); c.arc(0, 0, 17, 0, 2 * math.pi); c.restore(); fill(c, INK)
        br = 16 if mood == "grim" else -8; c.move_to(sx * 108, -66 - br * .4); c.line_to(sx * 34, -66 + br); c.set_line_cap(cairo.LINE_CAP_ROUND); stroke(c, "#9aa1b0", 12)
        c.arc(sx * 104, 72, 24, 0, 2 * math.pi); fill(c, (1, .4, .4, .35))
        for k in (0, 1): c.move_to(sx * (116 + k * 8), 22 + k * 14); c.line_to(sx * (136 + k * 4), 14 + k * 20); stroke(c, "#d89f78", 4)
    c.move_to(-20, 0); c.line_to(20, 0); stroke(c, "#c2232e", 10); c.move_to(-6, 36); c.curve_to(0, 56, 16, 56, 18, 44); stroke(c, "#c98c62", 7)
    if talk > .02: c.save(); c.translate(0, 104); c.scale(1, .3 + .8 * talk * abs(math.sin(t * 11))); c.arc(0, 0, 34, 0, 2 * math.pi); c.restore(); fill_keep(c, "#6b1222"); stroke(c, OUT, 6)
    elif mood == "grim": c.arc(0, 130, 36, 1.2 * math.pi, 1.8 * math.pi); stroke(c, OUT, 8)
    else: c.arc(0, 76, 44, .15 * math.pi, .85 * math.pi); stroke(c, OUT, 8)
    c.restore()


def neck_back(c, x, y, s, t, cool=0.0, tense=0.0, sweat=0.0):
    """Nacken und Schultern von hinten; cool = kalter Fleck, tense = angespannte Muskeln, sweat = Schweißtropfen. (x,y) = Nackenmitte."""
    from anim import drop
    from props import zigzag
    c.save(); c.translate(x, y); c.scale(s, s)
    def body(): c.move_to(-470, 520); c.curve_to(-460, 200, -330, 150, -190, 110); c.curve_to(-120, 80, -125, 0, -125, -120); c.line_to(125, -120); c.curve_to(125, 0, 120, 80, 190, 110); c.curve_to(330, 150, 460, 200, 470, 520); c.close_path()
    body(); c.set_source(_lin(0, -100, 0, 520, ("#f9d0ae", "#e3a882"))); c.fill_preserve(); stroke(c, OUT, 11)
    c.save(); body(); c.clip()
    for sx in (-1, 1):
        for k in range(3):
            c.move_to(sx * (28 + k * 30), -110); c.curve_to(sx * (34 + k * 34), 60, sx * (90 + k * 60), 130, sx * (250 + k * 60), 190 + k * 60)
            c.set_source_rgba(.86, .2 + .12 * (1 - tense), .2, .12 + .6 * tense); c.set_line_width(24 + 6 * tense * math.sin(t * 20 + k)); c.set_line_cap(cairo.LINE_CAP_ROUND); c.stroke()
    if cool > .01:
        g = cairo.RadialGradient(0, 40, 10, 0, 40, 300); g.add_color_stop_rgba(0, .2, .55, 1, .75 * cool); g.add_color_stop_rgba(1, .2, .55, 1, 0); c.set_source(g); c.paint()
    c.move_to(-480, 530); c.line_to(-470, 400); c.curve_to(-250, 330, -120, 420, 0, 420); c.curve_to(120, 420, 250, 330, 470, 400); c.line_to(480, 530); c.close_path(); fill_keep(c, "#2bb3a3"); stroke(c, OUT, 9); c.restore()
    for sx in (-1, 1): c.arc(sx * 212, -270, 42, 0, 2 * math.pi); fill_keep(c, "#f6c9a4"); stroke(c, OUT, 9)
    c.save(); c.translate(0, -290); c.scale(1, 1.05); c.arc(0, 0, 210, 0, 2 * math.pi); c.restore(); fill_keep(c, "#4a2c17"); stroke(c, OUT, 10)
    for k in range(7): c.move_to(-120 + k * 40, -420 + abs(k - 3) * 10); c.curve_to(-130 + k * 43, -320, -130 + k * 43, -220, -110 + k * 37, -120); stroke(c, "#6b4224", 7)
    for k in range(6):
        if sweat > .01: ph = (t * .5 + k / 6) % 1; drop(c, (-95 + k * 38), -50 + ph * 190, 13 * sweat, col="#8fd8ff")
    if tense > .5:
        for sx in (-1, 1): zigzag(c, sx * 300, 20, .9 + .1 * math.sin(t * 14), clamp(tense * 2 - 1), RED)
    c.restore()
