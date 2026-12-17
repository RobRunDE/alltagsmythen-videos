"""Requisiten 18.12.2026: gähnende Person, Gähn-Bildschirm, Publikum, Sauerstoffflasche, Herz, Schnapsglas (Figur), Weinglas,
Espressotasse, Raclette-Grill, Käse, Magen-Dauer-Balken, Spaziergänger, Decken-Frau, Bizeps mit Heizung, Daunenjacke, Klimakammer.
Ursprung = Mitte des Objekts (sofern nicht anders angegeben), s = Skalierung."""
import math, cairo
from anim import hexc, fill, fill_keep, stroke, rrect, text, clamp, W, H, INK, WHITE, YEL, RED, GREEN, ease_in_out
from body import person, head, SKIN
from props8 import _face

OUT = "#1b1f3a"
MIDNIGHT = ("#4b62c9", "#12163f")      # Schlaf-Blau (Hook Gähnen)
MELLOW = ("#b7a4f2", "#3c2a75")
OXY = ("#8ee6e0", "#136070")
ROSE = ("#ff9fb8", "#8a1f4c")
CHEESE = ("#ffd166", "#b85a12")        # Käse-Gelb (Hook Raclette)
PUB = ("#c9855b", "#43210f")
LAB9 = ("#bfe7f5", "#2f6f92")
WALK = ("#a8e0b8", "#27694f")
HEATCOLD = ("#58b7e8", "#173a6b")      # Frost-Blau (Hook Frieren)
REDWARM = ("#ff9d76", "#9a2b2b")


def _lin(x0, y0, x1, y1, cols):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    for k, col in enumerate(cols): g.add_color_stop_rgba(k / (len(cols) - 1), *hexc(col))
    return g


# ---------- Gähnen ----------
def yawn_k(t, period=3.2, start=0.0):
    """Gähn-Verlauf 0..1 (auf, halten, zu), wiederholt alle period Sekunden."""
    u = (t - start) % period
    return ease_in_out(u / .7) if u < .7 else (1 if u < 1.7 else 1 - ease_in_out((u - 1.7) / .6))


def yawn_head(c, x, y, s, t, k, kind="man", skin="a", mood="happy", tear=1.0):
    """Kopf (body.head), k 0..1 = Gähnen: Augen zu, Mund riesig, Träne."""
    c.save(); c.translate(x, y); c.rotate(-.10 * k); c.scale(s, s)
    r = 150; sk = SKIN[skin][0]
    head(c, t if k < .25 else 1.0, kind, mood, 0, skin)
    if k > .04:
        if k > .25:
            for sx in (-1, 1):
                c.arc(sx * r * .36, -r * .02, r * .25, 0, 2 * math.pi); fill(c, sk)
                c.arc(sx * r * .36, -r * .1, r * .18, .12 * math.pi, .88 * math.pi); c.set_line_cap(cairo.LINE_CAP_ROUND); stroke(c, OUT, 9)
                for j in (-1, 0, 1):
                    c.move_to(sx * r * .66, -r * .02 + j * 12); c.line_to(sx * r * .76, -r * .02 + j * 20); stroke(c, SKIN[skin][1], 5)
        c.arc(0, r * .5, r * .34, 0, 2 * math.pi); fill(c, sk)
        c.save(); c.translate(0, r * (.46 + .06 * k)); c.scale(.22 + .06 * k, .06 + .36 * k); c.arc(0, 0, r, 0, 2 * math.pi); c.restore(); fill_keep(c, "#6b1222"); stroke(c, OUT, 7)
        if k > .5:
            c.save(); c.translate(0, r * (.46 + .06 * k + .22 * k)); c.scale(1, .6); c.arc(0, 0, r * .17, 0, 2 * math.pi); c.restore(); fill(c, "#ff6b81")
            rrect(c, -r * .13, r * (.16 + .3 * (1 - k)), r * .26, r * .07, 5); fill(c, WHITE)
            if tear:
                from anim import drop
                drop(c, r * .62, r * .2 + 14 * math.sin(t * 3), 11, "#8fd8ff")
    c.restore()


def yawn_person(c, x, y, s, t, k, kind="man", shirt=("#2bb3a3", "#1d7f74"), skin="a", mood="happy", hand_=True, **kw):
    """person() mit Gähn-Kopf; Arm streckt sich beim Gähnen."""
    person(c, x, y, s, t, kind=kind, mood=mood, shirt=shirt, skin=skin, hand_up=(1.0 * k if hand_ else 0), **kw)
    yawn_head(c, x, y - 560 * s + 4 * s * math.sin(t * 2.2 + 1), s, t, k, kind, skin, mood)


def yawn_word(c, x, y, size, t, a=1.0):
    """GÄÄÄHN-Schriftzug, Buchstaben wellig."""
    if a <= .01: return
    c.save(); c.translate(x, y); c.rotate(-.08)
    for i, ch in enumerate("GÄÄÄHN"):
        z = size * (.8 + .3 * math.sin(math.pi * (i + .5) / 6)); text(c, ch, (i - 2.5) * size * .72, 14 * math.sin(t * 4 + i * .8), z, (1, 1, 1, a), outline=(.08, .08, .08, a), ow=size * .14)
    c.restore()


def yawn_screen(c, x, y, w, h, t, kind="woman", play=1.0):
    """Monitor mit Gähnvideo."""
    rrect(c, x - w / 2 - 22, y - h / 2 - 22, w + 44, h + 44, 34); fill_keep(c, "#23283d"); stroke(c, OUT, 10)
    c.save(); rrect(c, x - w / 2, y - h / 2, w, h, 18); c.clip(); c.set_source(_lin(0, y - h / 2, 0, y + h / 2, ("#ffcf7a", "#e0782a"))); c.paint()
    yawn_head(c, x, y + h * .06, h / 420, t, yawn_k(t, 2.8), kind)
    c.rectangle(x - w / 2, y + h / 2 - 16, w, 16); fill(c, (0, 0, 0, .35)); c.rectangle(x - w / 2, y + h / 2 - 16, w * clamp(play), 16); fill(c, RED); c.restore()
    c.rectangle(x - 26, y + h / 2 + 22, 52, 60); fill(c, "#23283d"); rrect(c, x - 130, y + h / 2 + 78, 260, 22, 11); fill(c, "#23283d")


def crowd(c, t, y0, n_yawn, rows=3, cols=3, s=.62, start=0.0):
    """Kopf-Raster; die ersten n_yawn (in fester Mischreihenfolge) gähnen."""
    order = [4, 0, 8, 2, 6, 1, 7, 3, 5]; kinds = ["man", "woman", "kid"]; skins = ["a", "b", "a", "c", "a", "b"]
    for i in range(rows * cols):
        x = W * (i % cols + .5) / cols; y = y0 + (i // cols) * 330 * s / .62
        act = order.index(i) < n_yawn; k = max(yawn_k(t + i * .37, 3.0), .35) if act else 0
        if act: c.arc(x, y, 190 * s, 0, 2 * math.pi); fill(c, hexc(YEL, .55))
        yawn_head(c, x, y, s, t + i * .5, k, kinds[(i * 2 + i // 3) % 2], skins[i % 6], tear=0)


def oxygen_tank(c, x, y, s, t, label="O₂"):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -110, -230, 220, 520, 100); c.set_source(_lin(-110, 0, 110, 0, ("#7fe0ff", "#1f7fb8"))); c.fill_preserve(); stroke(c, OUT, 11)
    rrect(c, -40, -300, 80, 80, 16); fill_keep(c, "#c9d3e0"); stroke(c, OUT, 9); rrect(c, -80, -330, 160, 40, 20); fill_keep(c, RED); stroke(c, OUT, 9)
    rrect(c, -82, -190, 26, 400, 13); fill(c, (1, 1, 1, .35)); text(c, "O", -18, 20, 130, WHITE, outline=OUT, ow=12); text(c, "2", 52, 62, 70, WHITE, outline=OUT, ow=10)
    c.restore()


def heart(c, x, y, r, col="#ff4d6d", a=1.0):
    c.move_to(x, y + r * .95); c.curve_to(x - r * 1.5, y - r * .05, x - r * .85, y - r * 1.15, x, y - r * .4); c.curve_to(x + r * .85, y - r * 1.15, x + r * 1.5, y - r * .05, x, y + r * .95); c.close_path()
    fill_keep(c, hexc(col, a)); stroke(c, hexc(OUT, a), r * .08)


# ---------- Essen & Trinken ----------
def shot_glass(c, x, y, s, t=0.0, lvl=.75, face=None, col="#ffe9a8", ang=0.0, arms=0.0):
    """Schnapsglas, optional mit Gesicht; arms 0..1 = kleine Arme (Stopp-Geste)."""
    if s <= .01: return
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if arms > .01:
        for sx in (-1, 1):
            c.move_to(sx * 120, 30); c.curve_to(sx * 200, 40, sx * 220, -40, sx * 215, -130 * arms); stroke(c, OUT, 24); c.arc(sx * 215, -145 * arms, 34, 0, 2 * math.pi); fill_keep(c, WHITE); stroke(c, OUT, 9)
    def glass(): c.move_to(-150, -200); c.line_to(150, -200); c.line_to(112, 200); c.line_to(-112, 200); c.close_path()
    glass(); fill(c, (1, 1, 1, .42))
    c.save(); glass(); c.clip(); yy = 150 - 320 * lvl; c.move_to(-200, yy + 8 * math.sin(t * 4)); c.curve_to(-60, yy - 14, 60, yy + 14, 200, yy - 8 * math.sin(t * 4)); c.line_to(200, 155); c.line_to(-200, 155); c.close_path(); fill(c, hexc(col, .95)); c.restore()
    glass(); stroke(c, OUT, 12); c.move_to(-112, -160); c.line_to(-92, 110); stroke(c, (1, 1, 1, .8), 14)
    if face: _face(c, 0, 10, 105, t, face)
    c.restore()


def wine_glass(c, x, y, s, t=0.0, col="#f6e27a"):
    if s <= .01: return
    c.save(); c.translate(x, y); c.scale(s, s); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(0, 60); c.line_to(0, 230); stroke(c, OUT, 24); c.move_to(0, 60); c.line_to(0, 230); stroke(c, WHITE, 10); c.save(); c.translate(0, 235); c.scale(1, .22); c.arc(0, 0, 95, 0, 2 * math.pi); c.restore(); fill_keep(c, WHITE); stroke(c, OUT, 9)
    def bowl(): c.move_to(-95, -210); c.curve_to(-130, -20, -80, 70, 0, 70); c.curve_to(80, 70, 130, -20, 95, -210); c.close_path()
    bowl(); fill(c, (1, 1, 1, .45)); c.save(); bowl(); c.clip(); c.rectangle(-150, -90 + 5 * math.sin(t * 3), 300, 200); fill(c, col); c.restore(); bowl(); stroke(c, OUT, 11); c.restore()


def cup(c, x, y, s, t=0.0, drink="#3b1d10", label=None, saucer=True):
    """Tasse von der Seite (Espresso/Tee)."""
    if s <= .01: return
    c.save(); c.translate(x, y); c.scale(s, s); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if saucer: c.save(); c.translate(0, 120); c.scale(1, .2); c.arc(0, 0, 210, 0, 2 * math.pi); c.restore(); fill_keep(c, "#eef3fb"); stroke(c, OUT, 9)
    c.arc(140, 0, 55, -math.pi / 2, math.pi / 2); stroke(c, OUT, 34); c.arc(140, 0, 55, -math.pi / 2, math.pi / 2); stroke(c, WHITE, 16)
    c.move_to(-140, -90); c.line_to(140, -90); c.curve_to(140, 60, 90, 115, 0, 115); c.curve_to(-90, 115, -140, 60, -140, -90); c.close_path(); fill_keep(c, WHITE); stroke(c, OUT, 10)
    c.save(); c.translate(0, -90); c.scale(1, .2); c.arc(0, 0, 140, 0, 2 * math.pi); c.restore(); fill_keep(c, drink); stroke(c, OUT, 9)
    if label: text(c, label, 0, 15, 56, INK)
    for k in (-1, 0, 1):
        c.new_path()
        for j in range(12): c.line_to(k * 55 + 14 * math.sin(j * .7 + t * 4 + k), -125 - j * 11)
        stroke(c, (1, 1, 1, .55), 12)
    c.restore()


def cheese(c, x, y, s, t=0.0, face=None):
    if s <= .01: return
    c.save(); c.translate(x, y); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.move_to(-190, 20); c.line_to(150, -130); c.curve_to(190, -90, 200, -30, 195, 20); c.close_path(); fill_keep(c, "#ffe27a"); stroke(c, OUT, 10)
    rrect(c, -190, 20, 385, 130, 12); fill_keep(c, "#ffc93b"); stroke(c, OUT, 10)
    for hx, hy, r in ((-120, 100, 24), (130, 70, 30), (60, 120, 16), (100, -50, 18), (20, -30, 13)): c.arc(hx, hy, r, 0, 2 * math.pi); fill(c, "#e09a1c")
    if face: _face(c, 0, 72, 70, t, face)
    c.restore()


def potato(c, x, y, s, ang=0.0):
    if s <= .01: return
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s); c.save(); c.scale(1.35, 1); c.arc(0, 0, 80, 0, 2 * math.pi); c.restore(); fill_keep(c, "#e3b56a"); stroke(c, OUT, 9)
    for a, b in ((-50, -15), (20, -35), (45, 20), (-15, 30)): c.arc(a, b, 7, 0, 2 * math.pi); fill(c, "#a8793a")
    c.restore()


def raclette(c, x, y, s, t=0.0):
    """Raclette-Grill mit Pfännchen, Käse schmilzt und blubbert. (x,y) = Mitte."""
    c.save(); c.translate(x, y); c.scale(s, s)
    for sx in (-1, 1): rrect(c, sx * 250 - 22, 90, 44, 130, 14); fill(c, OUT)
    rrect(c, -340, -120, 680, 66, 24); fill_keep(c, "#4a5068"); stroke(c, OUT, 11); rrect(c, -340, 80, 680, 44, 18); fill_keep(c, "#4a5068"); stroke(c, OUT, 11)
    c.rectangle(-310, -54, 620, 134); fill(c, "#3a1410")
    for k in range(5): c.move_to(-300, -40); c.line_to(300, -40); stroke(c, (1, .35 + .1 * math.sin(t * 6), .1, .35), 24 - k * 4)
    for i, px in enumerate((-205, 0, 205)):
        rrect(c, px - 85, 40, 170, 34, 12); fill_keep(c, "#23283d"); stroke(c, OUT, 6); rrect(c, px - 20, 60, 40, 110, 16); fill_keep(c, "#b5683a"); stroke(c, OUT, 7)
        c.move_to(px - 78, 42); c.curve_to(px - 70, -2 + 5 * math.sin(t * 5 + i), px + 70, -2 - 5 * math.sin(t * 5 + i), px + 78, 42); c.close_path(); fill(c, "#ffd34d")
        for j in range(3):
            b = (t * 1.3 + j * .33 + i * .2) % 1; c.arc(px - 40 + j * 40, 20, 9 * math.sin(b * math.pi), 0, 2 * math.pi); fill(c, "#fff0b0")
    for i, (px, col) in enumerate(((-220, "#ff6b5a"), (-90, "#5ec45a"), (60, "#e3b56a"), (200, "#ff6b5a"))):  # Grillgut oben
        c.save(); c.translate(px, -140); c.scale(1, .5); c.arc(0, 0, 54, 0, 2 * math.pi); c.restore(); fill_keep(c, col); stroke(c, OUT, 7)
    for k in range(4):
        c.new_path()
        for j in range(12): c.line_to(-210 + k * 140 + 16 * math.sin(j * .7 + t * 4 + k), -190 - j * 13)
        stroke(c, (1, 1, 1, .4), 14)
    c.restore()


def duration_bars(c, x, y, s, k1, k2, l1="TEE + WASSER", l2="WEIN + SCHNAPS"):
    """Zwei Balken: Zeit bis der Magen halb leer ist (361 vs. 560 Min. ≈ 1 : 1,55)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    for i, (lab, full, k, col) in enumerate(((l1, 520, k1, "#2fd27a"), (l2, 806, k2, "#ff3b47"))):
        yy = i * 230; text(c, lab, -420, yy - 70, 50, WHITE, align="l", outline=INK, ow=10)
        rrect(c, -420, yy - 30, 850, 92, 30); fill(c, (0, 0, 0, .28))
        if k > .02: rrect(c, -420, yy - 30, max(60, full * k), 92, 30); fill_keep(c, col); stroke(c, OUT, 8)
    c.restore()


# ---------- Spaziergang ----------
def walker(c, x, y, s, t, kind="man", jacket=("#ff7a3d", "#c2441a"), scarf_="#ffd43b", mood="happy", skin="a", go=1.0):
    """Gehende Figur nach rechts, (x,y) = Boden unter der Figur, Höhe ≈ 760*s."""
    c.save(); c.translate(x, y); c.scale(s, s); ph = t * 5.2 * go; c.translate(0, -10 * abs(math.sin(ph))); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    def limb(x0, y0, L1, L2, a1, a2, w, col, end):
        x1, y1 = x0 + L1 * math.sin(a1), y0 + L1 * math.cos(a1); x2, y2 = x1 + L2 * math.sin(a2), y1 + L2 * math.cos(a2)
        for ww, cc in ((w + 18, OUT), (w, col)): c.move_to(x0, y0); c.line_to(x1, y1); c.line_to(x2, y2); stroke(c, cc, ww)
        if end == "shoe": rrect(c, x2 - 36, y2 - 8, 100, 44, 20); fill_keep(c, "#5b3420"); stroke(c, OUT, 8)
        else: c.arc(x2, y2, 30, 0, 2 * math.pi); fill_keep(c, "#4dabf7"); stroke(c, OUT, 8)
    s1, s2 = math.sin(ph), math.sin(ph + math.pi)
    limb(0, -430, 110, 110, -.6 * s1, -.6 * s1 + .35, 46, jacket[1], "mitt")
    limb(0, -230, 105, 100, .55 * s2, .55 * s2 - .5 * max(0, -s2 + .2), 58, "#26355e", "shoe"); limb(0, -230, 105, 100, .55 * s1, .55 * s1 - .5 * max(0, -s1 + .2), 58, "#34497f", "shoe")
    rrect(c, -105, -480, 210, 290, 80); c.set_source(_lin(0, -480, 0, -190, jacket)); c.fill_preserve(); stroke(c, OUT, 10)
    limb(0, -430, 110, 110, -.6 * s2, -.6 * s2 + .35, 46, jacket[0], "mitt")
    c.save(); c.translate(10, -600); c.rotate(.03 * math.sin(ph * 2)); c.scale(.88, .88); head(c, t, kind, mood, 0, skin, look=(.7, 0)); c.restore()
    rrect(c, -88, -498, 186, 52, 26); fill_keep(c, scarf_); stroke(c, OUT, 8); c.move_to(-80, -470); c.curve_to(-150, -480 + 14 * math.sin(t * 7), -190, -440, -230, -460 + 20 * math.sin(t * 6)); stroke(c, OUT, 44); c.move_to(-80, -470); c.curve_to(-150, -480 + 14 * math.sin(t * 7), -190, -440, -230, -460 + 20 * math.sin(t * 6)); stroke(c, scarf_, 28)
    c.restore()


# ---------- Frieren ----------
def blanket_woman(c, x, y, s, t, shiver=1.0, kind="woman", mood="worried", col=("#ff9fb8", "#b83a6a"), skin="a"):
    """Person in Kuscheldecke, zittert. (x,y) = Kopfmitte."""
    c.save(); c.translate(x + 5 * shiver * math.sin(t * 42), y); c.scale(s, s)
    c.move_to(-330, 640); c.curve_to(-340, 280, -260, 70, 0, 60); c.curve_to(260, 70, 340, 280, 330, 640); c.close_path(); c.set_source(_lin(0, 60, 0, 640, col)); c.fill_preserve(); stroke(c, OUT, 11)
    c.save(); c.move_to(-330, 640); c.curve_to(-340, 280, -260, 70, 0, 60); c.curve_to(260, 70, 340, 280, 330, 640); c.close_path(); c.clip()
    for k in range(-5, 6): c.move_to(k * 90 - 200, 0); c.line_to(k * 90 + 200, 700); stroke(c, (1, 1, 1, .22), 14); c.move_to(k * 90 + 200, 0); c.line_to(k * 90 - 200, 700); stroke(c, (1, 1, 1, .22), 14)
    c.restore(); c.move_to(0, 130); c.curve_to(-30, 300, -60, 480, -40, 640); stroke(c, OUT, 9)
    for sx in (-1, 1): c.arc(sx * 34, 170, 36, 0, 2 * math.pi); fill_keep(c, SKIN[skin][0]); stroke(c, OUT, 8)
    c.translate(0, -40); head(c, t, kind, mood, 0, skin); c.restore()


def biceps(c, x, y, s, t, heat=1.0, skin="b"):
    """Angespannter Arm mit glühendem Muskel. (x,y) = Ellbogen-Bereich Mitte."""
    sk, skd = SKIN[skin]; b = 1 + .06 * math.sin(t * 6)
    c.save(); c.translate(x, y); c.scale(s, s); c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.move_to(-330, 190); c.line_to(-330, 20); c.curve_to(-230, -20, -190, -150 * b, -40, -150 * b); c.curve_to(50, -150 * b, 80, -60, 95, -20)
    c.curve_to(100, -110, 95, -200, 100, -270); c.line_to(215, -270); c.curve_to(250, -120, 270, 40, 225, 130); c.curve_to(180, 220, 40, 230, -330, 190); c.close_path()
    c.set_source(_lin(0, -200, 0, 200, (sk, skd))); c.fill_preserve(); stroke(c, OUT, 12)
    rrect(c, 72, -400, 172, 160, 60); fill_keep(c, sk); stroke(c, OUT, 12)
    for k in range(3): c.move_to(112 + k * 42, -398); c.line_to(112 + k * 42, -330); stroke(c, OUT, 8)
    g = cairo.RadialGradient(-60, -40, 10, -60, -40, 190); g.add_color_stop_rgba(0, 1, .25, .1, .95 * heat); g.add_color_stop_rgba(1, 1, .6, .1, 0); c.set_source(g); c.arc(-60, -40, 190, 0, 2 * math.pi); c.fill()
    c.restore()
    for k in range(4):
        c.new_path()
        for j in range(12): c.line_to(x + (-200 + k * 85 + 14 * math.sin(j * .8 + t * 5 + k)) * s, y + (-190 - j * 13) * s)
        c.set_line_cap(cairo.LINE_CAP_ROUND); stroke(c, (1, .75, .3, .75 * heat), 14 * s)


def puffer(c, x, y, s, t=0.0, col=("#ffd43b", "#e08a1a")):
    """Daunenjacke."""
    if s <= .01: return
    c.save(); c.translate(x, y); c.scale(s, s)
    for sx in (-1, 1):
        c.save(); c.translate(sx * 190, -190); c.rotate(-sx * .22)
        for k in range(5): rrect(c, -68, k * 84, 136, 94, 40); c.set_source(_lin(0, 0, 0, 440, col)); c.fill_preserve(); stroke(c, OUT, 9)
        c.restore()
    for k in range(5): rrect(c, -215, -220 + k * 96, 430, 108, 46); c.set_source(_lin(0, -220, 0, 280, col)); c.fill_preserve(); stroke(c, OUT, 10)
    rrect(c, -120, -290, 240, 90, 44); fill_keep(c, col[1]); stroke(c, OUT, 10); c.move_to(0, -220); c.line_to(0, 268); stroke(c, OUT, 9); c.restore()


def climate_room(c, t, temp, y0=800, y1=1620):
    """Klimakammer-Kulisse: temp in °C färbt den Raum und die Anzeige."""
    k = clamp((temp - 17) / 14); col = (.35 + .6 * k, .62 + .02 * k, 1 - .65 * k, .55)
    rrect(c, 70, y0, W - 140, y1 - y0, 40); fill_keep(c, col); stroke(c, OUT, 12); c.rectangle(76, y1 - 90, W - 152, 84); fill(c, (0, 0, 0, .18))
    rrect(c, W / 2 - 190, y0 + 34, 380, 130, 28); fill_keep(c, "#10142e"); stroke(c, OUT, 8); text(c, f"{temp:.0f} °C", W / 2, y0 + 99, 92, "#7fe0ff" if k < .45 else "#ffb03a")
