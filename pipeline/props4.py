"""Requisiten 11.12.2026: Schnee-Landschaft, Schallwellen, Schnee unterm Mikroskop, Schaumstoff/Eierkarton, Regen,
Ohr, Plätzchen, Zuckerwürfel, Glas, Geschenk, Zahn, Feuer, Heizkissen, Wasserschüssel, Handy-Notruf, Eiskristalle.
Ursprung = Mitte des Objekts (sofern nicht anders angegeben), s = Skalierung."""
import math, random, cairo
from anim import hexc, fill, fill_keep, stroke, rrect, text, W, H, INK, WHITE, YEL, RED, GREEN

OUT = "#1b1f3a"
DUSK = ("#8b7fd1", "#221a55")        # Schnee-Abend lila
SNOWNIGHT = ("#3e5a9e", "#0a1330")
CANDY = ("#ffb0d0", "#c2306e")       # Plätzchen-Pink
COCOA = ("#c98a5a", "#3d1f10")
FROST = ("#9fd3ea", "#173d5e")       # Frost-Stahlblau
EMBER = ("#ff9a4a", "#5a1208")
CREAM = ("#fff1d6", "#e0a96a")


def _lin(c, x0, y0, x1, y1, cols):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    g.add_color_stop_rgba(0, *hexc(cols[0])); g.add_color_stop_rgba(1, *hexc(cols[1])); return g


# ---------- Schnee / Schall ----------
def snow_ground(c, y, t=0.0, depth=1.0, seed=3, col=("#ffffff", "#cfe3f5")):
    """Schneedecke ab Höhe y (Oberkante) bis zum Bildende, weiche Hügel. depth skaliert die Hügel."""
    rnd = random.Random(seed)
    c.move_to(-20, H + 20); c.line_to(-20, y)
    xs = list(range(-20, W + 120, 120))
    for i, x in enumerate(xs[1:]):
        h = (18 + rnd.random() * 30) * depth
        c.curve_to(x - 80, y - h, x - 40, y - h, x, y + rnd.random() * 8)
    c.line_to(W + 20, H + 20); c.close_path()
    c.set_source(_lin(c, 0, y - 40, 0, H, col)); c.fill_preserve(); stroke(c, hexc("#9fb9d6", 0.8), 5)
    for k in range(14):  # Glitzer
        gx = rnd.random() * W; gy = y + 30 + rnd.random() * (H - y - 40)
        a = 0.5 + 0.5 * math.sin(t * 3 + k * 1.7)
        c.arc(gx, gy, 3 + 2 * a, 0, 2 * math.pi); fill(c, (1, 1, 1, 0.5 * a))


def house(c, x, y, s, t=0.0, wall=("#e8a46a", "#b8673a"), roof="#7a2d35", snow=1.0, lit=1.0):
    """Haus, (x,y) = Mitte Bodenlinie."""
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -150, -230, 300, 230, 10); c.set_source(_lin(c, 0, -230, 0, 0, wall)); c.fill_preserve(); stroke(c, OUT, 8)
    c.move_to(-190, -220); c.line_to(0, -400); c.line_to(190, -220); c.close_path(); fill_keep(c, roof); stroke(c, OUT, 8)
    if snow > 0:
        c.move_to(-200, -214); c.line_to(0, -408); c.line_to(200, -214)
        c.curve_to(170, -190, 150, -215, 120, -200); c.curve_to(80, -185, 60, -215, 20, -200)
        c.curve_to(-30, -185, -60, -215, -100, -198); c.curve_to(-140, -185, -170, -205, -200, -214); c.close_path()
        fill_keep(c, (1, 1, 1, snow)); stroke(c, hexc("#9fb9d6", snow), 5)
    for wx in (-80, 80):
        rrect(c, wx - 42, -170, 84, 84, 8)
        g = 0.85 + 0.15 * math.sin(t * 2 + wx)
        fill_keep(c, (1, 0.85 * g, 0.4 * g, lit) if lit > 0 else "#2b3550"); stroke(c, OUT, 6)
        c.move_to(wx, -170); c.line_to(wx, -86); c.move_to(wx - 42, -128); c.line_to(wx + 42, -128); stroke(c, OUT, 4)
    rrect(c, -30, -95, 60, 95, 6); fill_keep(c, "#6b3a22"); stroke(c, OUT, 6)
    c.restore()


def sound_waves(c, x, y, t, r0=40, r1=420, damp=0.0, n=4, col=(1, 1, 1), ang=0.0, spread=0.9, w=10, speed=0.8):
    """Schallwellen als Bögen, die von (x,y) Richtung ang (rad) laufen. damp 0..1: Wellen verblassen früh (geschluckt)."""
    for k in range(n):
        ph = (t * speed + k / n) % 1
        r = r0 + (r1 - r0) * ph
        life = 1 - ph
        if damp > 0:
            life *= max(0.0, 1 - ph / max(0.05, 1 - 0.85 * damp)) if ph < 1 - 0.85 * damp else 0.0
        if life <= 0.01: continue
        c.arc(x, y, r, ang - spread / 2, ang + spread / 2)
        c.set_line_cap(1); stroke(c, (*col, 0.9 * life), w * (0.6 + 0.4 * life))
    c.set_line_cap(0)


def ear(c, x, y, s, t=0.0, col=("#f6c7a4", "#d9946a")):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-20, -150); c.curve_to(90, -190, 140, -60, 80, 20); c.curve_to(50, 60, 60, 120, 10, 150)
    c.curve_to(-40, 170, -70, 120, -50, 80); c.curve_to(-90, 20, -100, -120, -20, -150); c.close_path()
    c.set_source(_lin(c, 0, -150, 0, 150, col)); c.fill_preserve(); stroke(c, OUT, 8)
    c.move_to(-10, -100); c.curve_to(60, -120, 80, -40, 40, 10); c.curve_to(20, 40, 30, 70, 0, 90)
    stroke(c, hexc("#b86a45"), 8)
    c.arc(-5, 0, 22, 0, 2 * math.pi); fill(c, hexc("#8a4a2e", 0.8))
    c.restore()


def ice_crystal(c, x, y, r, ang=0.0, col=(1, 1, 1, 1), w=5):
    """Sechsarmiger Eiskristall mit Seitenästen."""
    c.save(); c.translate(x, y); c.rotate(ang); c.set_line_cap(1)
    for k in range(6):
        c.save(); c.rotate(k * math.pi / 3)
        c.move_to(0, 0); c.line_to(r, 0)
        for f in (0.45, 0.72):
            c.move_to(r * f, 0); c.line_to(r * f + r * 0.22, r * 0.2)
            c.move_to(r * f, 0); c.line_to(r * f + r * 0.22, -r * 0.2)
        c.restore()
    c.set_source_rgba(*col); c.set_line_width(w); c.stroke(); c.set_line_cap(0); c.restore()


def snow_micro(c, x, y, R, t, wave=0.0, packed=0.0, seed=4):
    """Lupen-Kreis: Schnee unter der Lupe. Eiskristalle mit Luftlöchern (blau). packed 0..1 = zusammengesackt.
    wave 0..1: Schallwelle kommt von oben und verliert sich in den Hohlräumen."""
    c.save(); c.arc(x, y, R, 0, 2 * math.pi); c.clip()
    c.set_source(_lin(c, 0, y - R, 0, y + R, ("#2a5ea8", "#0e2450"))); c.paint()
    rnd = random.Random(seed)
    n = int(26 + 30 * packed)
    for i in range(n):
        px = x + (rnd.random() * 2 - 1) * R; py = y + (rnd.random() * 2 - 1) * R
        rr = (30 + rnd.random() * 26) * (1 + 0.35 * packed)
        ice_crystal(c, px, py, rr, rnd.random() * 3, col=(0.92, 0.97, 1, 1), w=6 + 5 * packed)
    # Luftblasen-Markierung
    if packed < 0.5:
        for i in range(8):
            px = x + (rnd.random() * 1.6 - 0.8) * R; py = y + (rnd.random() * 1.6 - 0.8) * R
            c.arc(px, py, 18 + 4 * math.sin(t * 2 + i), 0, 2 * math.pi); stroke(c, (0.6, 0.85, 1, 0.5 * (1 - 2 * packed)), 3)
    if wave > 0:
        # Zickzack-Schallwelle, die nach unten läuft und kleiner wird
        for k in range(3):
            ph = (t * 0.7 + k / 3) % 1
            yy = y - R + ph * 2 * R * (0.7 if packed < 0.5 else 1.0)
            amp = 40 * (1 - ph) ** (1.5 if packed < 0.5 else 0.3)
            a = (1 - ph) * wave if packed < 0.5 else wave * 0.9
            c.move_to(x - R * 0.8, yy)
            for j in range(1, 17):
                c.line_to(x - R * 0.8 + j * R * 0.1, yy + (amp if j % 2 else -amp))
            c.set_line_join(1); stroke(c, (1, 0.85, 0.2, a), 8)
    c.reset_clip(); c.restore()
    c.arc(x, y, R, 0, 2 * math.pi); stroke(c, OUT, 18); c.arc(x, y, R, 0, 2 * math.pi); stroke(c, "#e9eef5", 8)
    c.save(); c.translate(x + R * 0.72, y + R * 0.72); c.rotate(math.pi / 4)
    rrect(c, 0, -26, 240, 52, 24); fill_keep(c, "#6b4a2e"); stroke(c, OUT, 8); c.restore()


def foam_panel(c, x, y, s, t=0.0, kind="foam", n=4):
    """Schallschutz: kind 'foam' = Pyramiden-Schaumstoff (grau), 'egg' = Eierkarton (beige)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    base = ("#5a6170", "#2b2f3a") if kind == "foam" else ("#f0d9b0", "#b8915a")
    cell = 110; w = n * cell
    rrect(c, -w / 2 - 14, -w / 2 - 14, w + 28, w + 28, 16); c.set_source(_lin(c, 0, -w / 2, 0, w / 2, base)); c.fill_preserve(); stroke(c, OUT, 8)
    for i in range(n):
        for j in range(n):
            cx = -w / 2 + cell * (i + 0.5); cy = -w / 2 + cell * (j + 0.5)
            if kind == "foam":
                c.move_to(cx, cy - 45); c.line_to(cx + 45, cy); c.line_to(cx, cy + 45); c.line_to(cx - 45, cy); c.close_path()
                fill_keep(c, "#7b8394"); stroke(c, "#2b2f3a", 4)
                c.move_to(cx, cy - 45); c.line_to(cx, cy + 45); c.move_to(cx - 45, cy); c.line_to(cx + 45, cy); stroke(c, hexc("#2b2f3a", 0.5), 3)
            else:
                g = cairo.RadialGradient(cx - 12, cy - 12, 5, cx, cy, 50)
                g.add_color_stop_rgba(0, *hexc("#fff4dc")); g.add_color_stop_rgba(1, *hexc("#b8915a"))
                c.arc(cx, cy, 44, 0, 2 * math.pi); c.set_source(g); c.fill_preserve(); stroke(c, hexc("#8a6a3a"), 4)
    c.restore()


def raindrops(c, t, n=40, seed=2, a=0.8, y_ground=None):
    rnd = random.Random(seed)
    for k in range(n):
        x = rnd.random() * W; sp = 900 + rnd.random() * 500
        y = (rnd.random() * H + t * sp) % H
        if y_ground and y > y_ground:
            ph = (y - y_ground) / 120
            if ph < 1:
                c.save(); c.translate(x, y_ground); c.scale(1, 0.35); c.arc(0, 0, 20 + 40 * ph, math.pi, 2 * math.pi); c.restore()
                stroke(c, (0.75, 0.88, 1, a * (1 - ph)), 4)
            continue
        c.move_to(x, y); c.line_to(x - 6, y + 46); c.set_line_cap(1); stroke(c, (0.75, 0.88, 1, a), 5)
    c.set_line_cap(0)


def volume_meter(c, x, y, s, level, label="LAUT"):
    """Lautstärke-Balken (5 Segmente), level 0..1."""
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -70, -260, 140, 300, 22); fill_keep(c, "#1b1f3a"); stroke(c, WHITE, 6)
    cols = ["#3ddc84", "#8be04e", "#ffd43b", "#ff9a2e", "#ff4d4d"]
    for i in range(5):
        on = level * 5 > i + 0.15
        rrect(c, -46, -30 - i * 52, 92, 40, 8); fill(c, hexc(cols[i], 1 if on else 0.18))
    text(c, label, 0, 90, 40, WHITE, outline=INK, ow=8)
    c.restore()


# ---------- Plätzchen / Kinder ----------
def cookie(c, x, y, s, t=0.0, kind="star", icing="#ffffff", bite=0.0, ang=0.0):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    dough = ("#f6c77a", "#c98a3a")
    if kind == "star":
        c.move_to(0, -110)
        for k in range(1, 10):
            r = 110 if k % 2 == 0 else 52
            a = -math.pi / 2 + k * math.pi / 5
            c.line_to(r * math.cos(a), r * math.sin(a))
        c.close_path()
    elif kind == "heart":
        c.move_to(0, 90); c.curve_to(-140, -10, -90, -120, 0, -60); c.curve_to(90, -120, 140, -10, 0, 90); c.close_path()
    else:
        c.arc(0, 0, 95, 0, 2 * math.pi)
    c.set_source(_lin(c, 0, -110, 0, 110, dough)); c.fill_preserve(); stroke(c, OUT, 7)
    if kind == "round":
        c.arc(0, 0, 70, 0, 2 * math.pi); fill(c, hexc("#5a2e14"))
        for k in range(7):
            a = k * 0.9; c.arc(40 * math.cos(a), 40 * math.sin(a), 7, 0, 2 * math.pi); fill(c, ["#ff4d6d", "#ffd43b", "#3ddc84", "#4dabf7"][k % 4])
    else:
        c.arc(0, 0, 22, 0, 2 * math.pi); fill(c, icing)
        for k in range(5):
            a = -math.pi / 2 + k * 2 * math.pi / 5; c.arc(55 * math.cos(a), 55 * math.sin(a), 8, 0, 2 * math.pi); fill(c, "#ff4d6d")
    if bite > 0:
        c.set_operator(cairo.OPERATOR_CLEAR) if False else None
    c.restore()


def sugar_cube(c, x, y, s, t=0.0, face="grin", ang=0.0):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.move_to(-80, -40); c.line_to(-30, -90); c.line_to(90, -90); c.line_to(40, -40); c.close_path(); fill_keep(c, "#ffffff"); stroke(c, OUT, 7)
    c.move_to(40, -40); c.line_to(90, -90); c.line_to(90, 40); c.line_to(40, 90); c.close_path(); fill_keep(c, "#d9e4f0"); stroke(c, OUT, 7)
    rrect(c, -80, -40, 120, 130, 6); fill_keep(c, "#f4f8fc"); stroke(c, OUT, 7)
    rnd = random.Random(3)
    for k in range(14):
        c.rectangle(-70 + rnd.random() * 100, -30 + rnd.random() * 110, 6, 6); fill(c, hexc("#b9c8da", 0.8))
    bl = 0.15 if (t % 3.1) < 0.12 else 1
    for ex in (-45, 5):
        c.save(); c.translate(ex, 5); c.scale(1, bl); c.arc(0, 0, 11, 0, 2 * math.pi); c.restore(); fill(c, INK)
    if face == "grin":
        c.move_to(-50, 40); c.curve_to(-40, 70, 0, 70, 10, 40); stroke(c, INK, 6)
    elif face == "sad":
        c.move_to(-50, 62); c.curve_to(-40, 40, 0, 40, 10, 62); stroke(c, INK, 6)
    else:
        c.arc(-20, 50, 12, 0, 2 * math.pi); fill(c, INK)
    c.restore()


def drink_glass(c, x, y, s, t=0.0, liquid="#ff8fb8", label=None, straw=True, fill_lvl=0.75):
    c.save(); c.translate(x, y); c.scale(s, s)
    top, bot = -150, 150
    ly = bot - (bot - top) * fill_lvl
    c.move_to(-90 + 20 * (ly - top) / 300, ly); c.line_to(90 - 20 * (ly - top) / 300, ly); c.line_to(70, bot); c.line_to(-70, bot); c.close_path()
    fill(c, hexc(liquid, 0.9))
    for k in range(5):
        by = bot - ((t * 60 + k * 47) % (bot - ly)); bx = -40 + (k * 23) % 80
        c.arc(bx, by, 6, 0, 2 * math.pi); fill(c, (1, 1, 1, 0.6))
    if straw:
        c.move_to(30, bot - 40); c.line_to(70, top - 70); c.line_to(120, top - 90); c.set_line_cap(1); stroke(c, OUT, 22); c.move_to(30, bot - 40); c.line_to(70, top - 70); c.line_to(120, top - 90); stroke(c, "#ff4d6d", 14); c.set_line_cap(0)
    c.move_to(-90, top); c.line_to(90, top); c.line_to(70, bot); c.line_to(-70, bot); c.close_path(); fill_keep(c, (1, 1, 1, 0.18)); stroke(c, OUT, 8)
    c.move_to(-62, top + 30); c.line_to(-50, bot - 30); stroke(c, (1, 1, 1, 0.6), 8)
    if label:
        text(c, label, 0, 230, 40, WHITE, outline=INK, ow=8)
    c.restore()


def gift(c, x, y, s, col=("#4dabf7", "#1c6fb8"), ribbon="#ffd43b", t=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -100, -60, 200, 150, 10); c.set_source(_lin(c, 0, -60, 0, 90, col)); c.fill_preserve(); stroke(c, OUT, 7)
    rrect(c, -115, -100, 230, 50, 10); c.set_source(_lin(c, 0, -100, 0, -50, col)); c.fill_preserve(); stroke(c, OUT, 7)
    c.rectangle(-18, -100, 36, 190); fill_keep(c, ribbon); stroke(c, OUT, 5)
    for k in (-1, 1):
        c.save(); c.translate(k * 38, -118); c.rotate(k * 0.4); c.scale(1, 0.6); c.arc(0, 0, 38, 0, 2 * math.pi); c.restore(); fill_keep(c, ribbon); stroke(c, OUT, 5)
    c.restore()


def tooth(c, x, y, s, t=0.0, mood="sad", hole=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-90, -60); c.curve_to(-100, -150, -20, -140, 0, -110); c.curve_to(20, -140, 100, -150, 90, -60)
    c.curve_to(85, 20, 70, 60, 60, 140); c.curve_to(50, 170, 20, 160, 15, 120); c.curve_to(10, 80, -10, 80, -15, 120)
    c.curve_to(-20, 160, -50, 170, -60, 140); c.curve_to(-70, 60, -85, 20, -90, -60); c.close_path()
    fill_keep(c, "#ffffff"); stroke(c, OUT, 8)
    if hole > 0:
        c.arc(45, -70, 20 * hole, 0, 2 * math.pi); fill(c, hexc("#4a3020", hole))
    bl = 0.15 if (t % 2.9) < 0.12 else 1
    for ex in (-35, 25):
        c.save(); c.translate(ex, -40); c.scale(1, bl); c.arc(0, 0, 10, 0, 2 * math.pi); c.restore(); fill(c, INK)
    if mood == "sad":
        c.move_to(-30, 15); c.curve_to(-15, -5, 15, -5, 30, 15)
    else:
        c.move_to(-30, 0); c.curve_to(-15, 20, 15, 20, 30, 0)
    stroke(c, INK, 6); c.restore()


def running_kid(c, x, y, s, t, shirt=("#ff6b5a", "#c2332a"), hair="#5a3518", phase=0.0, arms_up=1.0, flip=False):
    """Kleines rennendes Kind in Seitenansicht-ähnlicher Strichoptik (Bodenlinie y)."""
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s)
    ph = t * 10 + phase
    bob = abs(math.sin(ph)) * 18
    c.translate(0, -bob)
    # Beine
    c.set_line_cap(1)
    for k in (0, math.pi):
        a = math.sin(ph + k) * 0.7
        c.move_to(0, -120); c.line_to(60 * math.sin(a), -60); c.line_to(60 * math.sin(a) + 30 * math.sin(a - 0.6), 0)
        stroke(c, OUT, 30); c.move_to(0, -120); c.line_to(60 * math.sin(a), -60); c.line_to(60 * math.sin(a) + 30 * math.sin(a - 0.6), 0); stroke(c, "#2b4c8a", 20)
    # Körper
    rrect(c, -50, -250, 100, 140, 40); c.set_source(_lin(c, 0, -250, 0, -110, shirt)); c.fill_preserve(); stroke(c, OUT, 7)
    # Arme (hoch, jubelnd)
    for k in (-1, 1):
        a = -1.9 * arms_up + 0.3 * math.sin(ph * 1.3 + k)
        ex = k * (40 + 90 * math.cos(a) * -1 * k * -1)
        c.move_to(k * 40, -230); c.line_to(k * 40 + k * 70 * abs(math.cos(a)), -230 + 90 * math.sin(a))
        stroke(c, OUT, 24); c.move_to(k * 40, -230); c.line_to(k * 40 + k * 70 * abs(math.cos(a)), -230 + 90 * math.sin(a)); stroke(c, "#f6c9a4", 16)
    c.set_line_cap(0)
    # Kopf
    c.arc(0, -310, 62, 0, 2 * math.pi); fill_keep(c, "#f6c9a4"); stroke(c, OUT, 7)
    c.arc(0, -318, 64, math.pi * 1.05, math.pi * 1.95); c.line_to(40, -340); c.curve_to(0, -360, -30, -350, -58, -330); c.close_path(); fill(c, hair)
    c.arc(-20, -305, 8, 0, 2 * math.pi); fill(c, INK); c.arc(22, -305, 8, 0, 2 * math.pi); fill(c, INK)
    c.arc(0, -282, 22, 0, math.pi); fill_keep(c, "#8a1f2c"); stroke(c, OUT, 4)
    c.restore()


def party_hat(c, x, y, s, col="#ff4d6d"):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-50, 0); c.line_to(0, -130); c.line_to(50, 0); c.close_path(); fill_keep(c, col); stroke(c, OUT, 6)
    for k in range(3):
        c.arc(-25 + k * 25, -30 - k * 30, 8, 0, 2 * math.pi); fill(c, YEL)
    c.arc(0, -135, 16, 0, 2 * math.pi); fill_keep(c, YEL); stroke(c, OUT, 4)
    c.restore()


def confetti(c, t, n=40, seed=5, a=1.0):
    rnd = random.Random(seed)
    cols = ["#ff4d6d", "#ffd43b", "#3ddc84", "#4dabf7", "#b197fc"]
    for k in range(n):
        x0 = rnd.random() * W; sp = 120 + rnd.random() * 160
        y = (rnd.random() * H + t * sp) % H; x = x0 + 30 * math.sin(t * 2 + k)
        c.save(); c.translate(x, y); c.rotate(t * 3 + k); c.rectangle(-10, -5, 20, 10); c.restore()
        fill(c, hexc(cols[k % 5], a))


# ---------- Erfrierung ----------
def frost_overlay(c, x, y, r, t, amount=1.0, seed=2):
    """Eiskristalle/Frost-Glitzer um (x,y)."""
    if amount <= 0.01: return
    rnd = random.Random(seed)
    for k in range(10):
        a = rnd.random() * 6.28; d = rnd.random() * r
        ice_crystal(c, x + math.cos(a) * d, y + math.sin(a) * d, 14 + rnd.random() * 16, rnd.random() + t * 0.2,
                    col=(0.85, 0.95, 1, 0.9 * amount), w=3)


def snowball(c, x, y, r, t=0.0):
    g = cairo.RadialGradient(x - r * 0.3, y - r * 0.3, r * 0.1, x, y, r)
    g.add_color_stop_rgba(0, 1, 1, 1, 1); g.add_color_stop_rgba(1, *hexc("#bcd6ee"))
    c.arc(x, y, r, 0, 2 * math.pi); c.set_source(g); c.fill_preserve(); stroke(c, OUT, 6)
    rnd = random.Random(1)
    for k in range(6):
        c.arc(x + (rnd.random() - 0.5) * r, y + (rnd.random() - 0.5) * r, 5, 0, 2 * math.pi); fill(c, (1, 1, 1, 0.8))


def tissue_section(c, x, y, s, t, crystals=0.0, damage=0.0, label=True):
    """Querschnitt Haut → Gewebe (Rechteck 700x520), Eiskristalle wachsen, damage = Risse (rot)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -350, -260, 700, 520, 30); c.save(); c.clip()
    c.set_source(_lin(c, 0, -260, 0, 260, ("#ffd6c2", "#e8806a"))); c.paint()
    c.rectangle(-350, -260, 700, 90); fill(c, hexc("#f3c2a6"))
    rnd = random.Random(7)
    cells = []
    for i in range(7):
        for j in range(4):
            cx = -300 + i * 100 + (j % 2) * 50; cy = -110 + j * 100
            cells.append((cx, cy))
            c.save(); c.translate(cx, cy); c.scale(1, 0.75); c.arc(0, 0, 40, 0, 2 * math.pi); c.restore()
            fill_keep(c, hexc("#ff9e8a", 0.9)); stroke(c, hexc("#b8473a", 0.7), 3)
            c.arc(cx, cy, 10, 0, 2 * math.pi); fill(c, hexc("#a83a4a", 0.8))
    if crystals > 0:
        for k, (cx, cy) in enumerate(cells):
            if rnd.random() < crystals:
                ice_crystal(c, cx + 50, cy + 40, 18 + 22 * crystals, k, col=(0.88, 0.97, 1, min(1, crystals * 1.5)), w=5)
    if damage > 0:
        for k in range(9):
            sx = -300 + rnd.random() * 600; sy = -250 + rnd.random() * 60
            c.move_to(sx, sy)
            for j in range(4):
                sx += (rnd.random() - 0.5) * 60; sy += 40 * damage
                c.line_to(sx, sy)
            stroke(c, hexc("#c81e3a", damage), 6)
    c.restore()
    rrect(c, -350, -260, 700, 520, 30); stroke(c, OUT, 10)
    if label:
        text(c, "HAUT", -270, -200, 34, INK)
        text(c, "GEWEBE", -240, 220, 34, INK)
    c.restore()


def fire(c, x, y, s, t):
    c.save(); c.translate(x, y); c.scale(s, s)
    for k in range(3):
        c.save(); c.translate(-50 + k * 50, 0); c.rotate(-0.4 + k * 0.4)
        rrect(c, -90, -18, 180, 36, 16); fill_keep(c, "#7a4a2a"); stroke(c, OUT, 5); c.restore()
    for k, (col, sc_) in enumerate((("#ff4d2e", 1.0), ("#ff9a2e", 0.72), ("#ffd43b", 0.45))):
        f = 1 + 0.08 * math.sin(t * 9 + k)
        c.save(); c.scale(sc_ * f, sc_ * (1 + 0.1 * math.sin(t * 7 + k)))
        c.move_to(-110, -10); c.curve_to(-130, -120, -40, -150, -30, -260); c.curve_to(10, -180, 40, -200, 50, -300)
        c.curve_to(90, -200, 140, -130, 110, -10); c.close_path(); c.restore(); fill(c, col)
    c.restore()


def heat_pad(c, x, y, s, t, on=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -200, -130, 400, 260, 40); c.set_source(_lin(c, 0, -130, 0, 130, ("#ff8a7a", "#c2332a"))); c.fill_preserve(); stroke(c, OUT, 8)
    for k in range(4):
        c.move_to(-170, -80 + k * 55)
        for j in range(8):
            c.line_to(-170 + (j + 1) * 42, -80 + k * 55 + (14 if j % 2 == 0 else -14))
        stroke(c, hexc("#ffd43b", 0.5 + 0.5 * on * (0.5 + 0.5 * math.sin(t * 4 + k))), 5)
    c.move_to(200, 0); c.curve_to(280, 0, 260, 120, 340, 130); stroke(c, OUT, 10)
    c.restore()


def water_bowl(c, x, y, s, t, label="37 °C"):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.save(); c.scale(1, 0.32); c.arc(0, 0, 260, 0, 2 * math.pi); c.restore(); fill_keep(c, hexc("#7fd3ff")); stroke(c, OUT, 8)
    for k in range(3):
        ph = (t * 0.6 + k / 3) % 1
        c.save(); c.scale(1, 0.32); c.arc(0, 0, 60 + 180 * ph, 0, 2 * math.pi); c.restore(); stroke(c, (1, 1, 1, 0.6 * (1 - ph)), 4)
    c.move_to(-260, 0); c.curve_to(-250, 170, 250, 170, 260, 0); c.save(); c.scale(1, 0.32); c.arc_negative(0, 0, 260, 0, math.pi); c.restore()
    c.set_source(_lin(c, 0, 0, 0, 170, ("#ffffff", "#b8c6d6"))); c.fill_preserve(); stroke(c, OUT, 8)
    for k in range(3):  # Dampf leicht
        ph = (t * 0.5 + k / 3) % 1
        sx = -80 + k * 80
        c.move_to(sx, -20 - ph * 150); c.curve_to(sx + 20, -50 - ph * 150, sx - 20, -80 - ph * 150, sx, -110 - ph * 150)
        c.set_line_cap(1); stroke(c, (1, 1, 1, 0.45 * (1 - ph)), 8); c.set_line_cap(0)
    if label:
        rrect(c, -90, 70, 180, 64, 30); fill_keep(c, YEL); stroke(c, OUT, 5)
        text(c, label, 0, 113, 40, INK)
    c.restore()


def phone_sos(c, x, y, s, t, num="112"):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -130, -250, 260, 500, 40); fill_keep(c, "#1b1f3a"); stroke(c, OUT, 8)
    rrect(c, -110, -215, 220, 410, 22); c.set_source(_lin(c, 0, -215, 0, 195, ("#ff6b6b", "#b8283f"))); c.fill()
    text(c, num, 0, -40, 110, WHITE, outline=INK, ow=10)
    pul = 0.5 + 0.5 * math.sin(t * 6)
    c.arc(0, 110, 50 + 6 * pul, 0, 2 * math.pi); fill_keep(c, "#3ddc84"); stroke(c, WHITE, 5)
    c.save(); c.translate(0, 110); c.rotate(-0.6)
    rrect(c, -30, -10, 60, 20, 10); fill(c, WHITE); c.restore()
    for k in range(3):
        ph = (t * 0.9 + k / 3) % 1
        c.arc(0, -40, 160 + ph * 140, -0.6, 0.6); stroke(c, (1, 1, 1, 0.7 * (1 - ph)), 8)
        c.arc(0, -40, 160 + ph * 140, math.pi - 0.6, math.pi + 0.6); stroke(c, (1, 1, 1, 0.7 * (1 - ph)), 8)
    c.restore()
