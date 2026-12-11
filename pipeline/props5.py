"""Requisiten 12.12.2026: Atemwolke, Wasserdampf/Tröpfchen, Staubkorn, Sonne, Wolke, Lippen-Nahaufnahme, Zunge,
Pflegestift, Fett-Döschen, Weihnachtsstern, Katze, Palme, Fensterbank.
Ursprung = Mitte des Objekts (sofern nicht anders angegeben), s = Skalierung."""
import math, random, cairo
from anim import hexc, fill, fill_keep, stroke, rrect, text, W, H, INK, WHITE, YEL, RED, GREEN

OUT = "#1b1f3a"
SUNRISE = ("#ffc48a", "#c2456a")      # Morgen-Pfirsich (Hook Atem)
ICEMORN = ("#b9e4ff", "#2b5d9c")
SUMMER = ("#ffe27a", "#f08a24")
BERRY = ("#e07ad6", "#3d0f4a")        # Beeren-Violett (Hook Lippen)
LIPRED = ("#ff8f9e", "#8a1530")
BALM = ("#9ff0c8", "#156b55")
PINE = ("#3f9a6a", "#0b2a1c")         # Tannengrün (Hook Weihnachtsstern)
HAWAII = ("#ffd27a", "#1f8fb0")
VET = ("#a9d8ff", "#2a4f8c")


def _lin(c, x0, y0, x1, y1, cols):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    g.add_color_stop_rgba(0, *hexc(cols[0])); g.add_color_stop_rgba(1, *hexc(cols[1])); return g


def _rad(x, y, r, cols):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, *(hexc(cols[0]) if isinstance(cols[0], str) else cols[0]))
    g.add_color_stop_rgba(1, *(hexc(cols[1]) if isinstance(cols[1], str) else cols[1])); return g


# ---------- Atem / Wolken ----------
def breath_puff(c, x, y, t, k=1.0, d=1, scale=1.0, seed=1, period=2.4):
    """Sichtbare Atemwolke ab Mundpunkt (x,y), strömt in Richtung d (1 = rechts). k = Sichtbarkeit 0..1."""
    if k <= 0.01: return
    rnd = random.Random(seed)
    for i in range(14):
        ph = (t / period + i / 14) % 1
        ox = d * (40 + ph * 330) * scale + rnd.uniform(-15, 15)
        oy = (-ph * 120 + math.sin(ph * 6 + i) * 25) * scale
        r = (26 + ph * 95 + rnd.uniform(0, 18)) * scale
        a = k * 0.9 * math.sin(math.pi * min(1, ph * 1.15)) if ph < 0.87 else 0
        g = cairo.RadialGradient(x + ox, y + oy, 0, x + ox, y + oy, r)
        g.add_color_stop_rgba(0, 1, 1, 1, a); g.add_color_stop_rgba(0.55, 1, 1, 1, a * 0.8); g.add_color_stop_rgba(1, 1, 1, 1, 0)
        c.arc(x + ox, y + oy, r, 0, 2 * math.pi); c.set_source(g); c.fill()


def cloud(c, x, y, s, col=WHITE, a=1.0, shade="#c9dcef"):
    if s <= 0.01: return
    c.save(); c.translate(x, y); c.scale(s, s)
    blobs = [(-120, 20, 80), (-50, -30, 100), (50, -45, 110), (130, 10, 80), (0, 30, 95)]
    for bx, by, br in blobs:
        c.arc(bx, by + 10, br, 0, 2 * math.pi); fill(c, hexc(shade, a))
    for bx, by, br in blobs:
        c.arc(bx, by, br, 0, 2 * math.pi); fill(c, hexc(col, a) if isinstance(col, str) else col)
    c.restore()


def vapor(c, x, y, w, h, t, n=40, cond=0.0, seed=3, dust=0.0):
    """Wasserdampf-Teilchen in Kasten (x,y = Mitte). cond 0 = unsichtbare blaue Molekül-Punkte, 1 = weiße Tröpfchen.
    dust > 0 zeigt braune Staubkerne in den Tröpfchen."""
    rnd = random.Random(seed)
    for i in range(n):
        bx = rnd.uniform(-w / 2, w / 2); by = rnd.uniform(-h / 2, h / 2)
        sp = rnd.uniform(0.6, 1.4); ph = rnd.uniform(0, 6.28)
        jit = (1 - cond) * 30 + 6
        px = x + bx + math.sin(t * 3 * sp + ph) * jit; py = y + by + math.cos(t * 2.6 * sp + ph) * jit
        # unsichtbarer Dampf: kleine, blasse Molekül-Punkte (H-O-H)
        if cond < 0.99:
            a = 0.85 * (1 - cond)
            c.arc(px, py, 9, 0, 2 * math.pi); fill(c, (0.55, 0.8, 1, a))
            for sx in (-1, 1):
                c.arc(px + sx * 11, py - 7, 5, 0, 2 * math.pi); fill(c, (1, 1, 1, a))
        if cond > 0.01:
            r = 6 + 20 * cond * rnd.uniform(0.7, 1.2)
            c.arc(px, py, r, 0, 2 * math.pi); c.set_source(_rad(px - r * .3, py - r * .3, r * 1.3, ((1, 1, 1, cond), (0.75, 0.88, 1, cond * 0.9)))); c.fill()
            c.arc(px - r * .35, py - r * .35, r * .25, 0, 2 * math.pi); fill(c, (1, 1, 1, cond))
            if dust > 0:
                c.arc(px + 1, py + 1, max(2, r * 0.22), 0, 2 * math.pi); fill(c, (0.45, 0.3, 0.15, dust))


def dust_grain(c, x, y, r, t, drop=0.0):
    """Staubkorn (Kondensationskeim), optional mit Wasserhülle drop 0..1."""
    if drop > 0:
        R = r * (1 + 2.2 * drop)
        c.arc(x, y, R, 0, 2 * math.pi); c.set_source(_rad(x - R * .3, y - R * .3, R * 1.4, ((1, 1, 1, 0.9 * drop), (0.6, 0.85, 1, 0.75 * drop)))); c.fill_preserve()
        stroke(c, (1, 1, 1, 0.9 * drop), 4)
    c.save(); c.translate(x, y); c.rotate(t * 0.5)
    c.move_to(r, 0)
    for k in range(1, 9):
        a = k * math.pi / 4.5; rr = r * (0.75 + 0.25 * math.sin(k * 2.3))
        c.line_to(rr * math.cos(a), rr * math.sin(a))
    c.close_path(); fill_keep(c, "#8a5a32"); stroke(c, "#4a2c14", 4); c.restore()


def sun(c, x, y, r, t, a=1.0):
    c.save(); c.translate(x, y); c.rotate(t * 0.3)
    for k in range(12):
        c.save(); c.rotate(k * math.pi / 6)
        c.move_to(-r * 0.16, r * 1.1); c.line_to(0, r * 1.55 + 10 * math.sin(t * 4 + k)); c.line_to(r * 0.16, r * 1.1); c.close_path()
        fill(c, hexc("#ffcf3b", a)); c.restore()
    c.restore()
    c.arc(x, y, r, 0, 2 * math.pi); c.set_source(_rad(x - r * .3, y - r * .3, r * 1.3, ("#fff39a", "#ffb21e"))); c.fill_preserve(); stroke(c, hexc("#e0801a", a), 8)
    for sx in (-1, 1):
        c.arc(x + sx * r * .32, y - r * .1, r * .09, 0, 2 * math.pi); fill(c, INK)
    c.arc(x, y + r * .15, r * .35, 0.15 * math.pi, 0.85 * math.pi); stroke(c, INK, 8)


def window_frame(c, x, y, w, h, t, snow=1.0, night=False):
    """Fenster mit Fensterbank, (x,y) = Mitte. Draußen Schnee."""
    rrect(c, x - w / 2, y - h / 2, w, h, 20); c.set_source(_lin(c, 0, y - h / 2, 0, y + h / 2, ("#24345f", "#0d1633") if night else ("#cfe8ff", "#8fb6e0"))); c.fill()
    rnd = random.Random(5)
    for i in range(int(30 * snow)):
        px = x - w / 2 + rnd.random() * w; py = y - h / 2 + ((rnd.random() * h + t * 60 * (0.6 + rnd.random())) % h)
        c.arc(px, py, 3 + rnd.random() * 4, 0, 2 * math.pi); fill(c, (1, 1, 1, 0.9))
    rrect(c, x - w / 2, y - h / 2, w, h, 20); stroke(c, "#f4efe6", 26)
    c.move_to(x, y - h / 2); c.line_to(x, y + h / 2); stroke(c, "#f4efe6", 18)
    c.move_to(x - w / 2, y); c.line_to(x + w / 2, y); stroke(c, "#f4efe6", 18)
    rrect(c, x - w / 2 - 60, y + h / 2 - 6, w + 120, 46, 12); fill_keep(c, "#f7f2ea"); stroke(c, OUT, 6)


# ---------- Lippen ----------
def _lip_paths(c, s):
    # Oberlippe (mit Amorbogen)
    c.new_path()
    c.move_to(-300, 0); c.curve_to(-230, -70, -110, -120, -40, -95); c.curve_to(-15, -85, 0, -70, 0, -70)
    c.curve_to(0, -70, 15, -85, 40, -95); c.curve_to(110, -120, 230, -70, 300, 0)
    c.curve_to(200, -10, 80, -22, 0, -8); c.curve_to(-80, -22, -200, -10, -300, 0); c.close_path()


def _lower_path(c):
    c.new_path()
    c.move_to(-300, 0); c.curve_to(-200, 15, -80, 20, 0, 12); c.curve_to(80, 20, 200, 15, 300, 0)
    c.curve_to(230, 120, 100, 150, 0, 150); c.curve_to(-100, 150, -230, 120, -300, 0); c.close_path()


def lips(c, x, y, s, t, dry=0.0, crack=0.0, wet=0.0, tongue=-1.0, ring=0.0, balm=0.0, smile=0.0, seed=4):
    """Große Lippen-Nahaufnahme, (x,y) = Mundspalte Mitte, Breite ≈ 600*s.
    dry: blasser + Schüppchen, crack: Risse, wet: Glanz/Speichel, tongue: -1 aus, 0..1 = Zungen-Position links→rechts,
    ring: Rötung rund um den Mund (Ekzem), balm: glänzende Pflegeschicht."""
    if s <= 0.01: return
    c.save(); c.translate(x, y); c.scale(s, s)
    if ring > 0:
        c.save(); c.scale(1.25, 1.0); c.arc(0, 20, 300, 0, 2 * math.pi); c.restore()
        g = cairo.RadialGradient(0, 20, 150, 0, 20, 380)
        g.add_color_stop_rgba(0, 1, 0.25, 0.3, 0.55 * ring); g.add_color_stop_rgba(1, 1, 0.25, 0.3, 0); c.set_source(g); c.fill()
    base = (0.95 - 0.1 * dry, 0.45 + 0.12 * dry, 0.52 + 0.08 * dry)
    dark = (0.62 - 0.1 * dry, 0.12 + 0.15 * dry, 0.22 + 0.12 * dry)
    # Mundinneres (verhindert Lücke zwischen Ober- und Unterlippe)
    c.move_to(-295, 0); c.curve_to(-200, -14, -80, -26, 0, -12); c.curve_to(80, -26, 200, -14, 295, 0)
    c.curve_to(200, 22, 80, 28, 0, 20); c.curve_to(-80, 28, -200, 22, -295, 0); c.close_path(); fill(c, "#3a0b16")
    # Mundspalte
    c.move_to(-290, 0); c.curve_to(-150, 18 + smile * 25, 150, 18 + smile * 25, 290, 0); stroke(c, "#3a0b16", 14)
    for path in (_lip_paths, None):
        if path: path(c, s)
        else: _lower_path(c)
        g = cairo.LinearGradient(0, -120, 0, 150); g.add_color_stop_rgba(0, *base, 1); g.add_color_stop_rgba(1, *dark, 1)
        c.set_source(g); c.fill_preserve(); stroke(c, OUT, 8)
    # Zunge
    if tongue >= 0:
        tx = -220 + 440 * tongue
        c.save(); c.translate(tx, 40)
        c.move_to(-70, -30); c.curve_to(-80, 60, -40, 110, 0, 110); c.curve_to(40, 110, 80, 60, 70, -30); c.close_path()
        c.set_source(_lin(c, 0, -30, 0, 110, ("#ff8fa6", "#d9415f"))); c.fill_preserve(); stroke(c, OUT, 7)
        c.move_to(0, -10); c.line_to(0, 60); stroke(c, (0.7, 0.15, 0.3, 0.6), 5)
        c.restore()
    rnd = random.Random(seed)
    if dry > 0:  # Schüppchen
        for i in range(int(26 * dry)):
            px = rnd.uniform(-230, 230); py = rnd.choice([rnd.uniform(-75, -25), rnd.uniform(35, 120)])
            sz = rnd.uniform(8, 18)
            c.move_to(px, py); c.line_to(px + sz, py - sz * 0.4); c.line_to(px + sz * 0.6, py + sz * 0.5); c.close_path()
            fill(c, (1, 0.93, 0.93, 0.9 * dry))
        for i in range(int(18 * dry)):
            px = rnd.uniform(-240, 240)
            c.move_to(px, 40 + rnd.uniform(0, 20)); c.line_to(px + rnd.uniform(-6, 6), 40 + rnd.uniform(40, 80)); stroke(c, (0.55, 0.15, 0.25, 0.35 * dry), 3)
    if crack > 0:
        for i in range(7):
            px = -210 + i * 70 + rnd.uniform(-15, 15)
            c.move_to(px, 25); c.line_to(px + 8, 25 + 45 * crack); c.line_to(px - 4, 25 + 75 * crack); stroke(c, (0.5, 0.0, 0.1, 0.9), 6)
            if crack > 0.6:
                c.arc(px - 4, 25 + 75 * crack, 6, 0, 2 * math.pi); fill(c, (0.85, 0.05, 0.15, crack))
    if wet > 0 or balm > 0:
        gl = max(wet, balm)
        for (px, py, w_) in ((-120, -60, 90), (110, -62, 80), (-60, 75, 130), (90, 80, 90)):
            c.save(); c.translate(px, py); c.scale(1, 0.32); c.arc(0, 0, w_ / 2, 0, 2 * math.pi); c.restore(); fill(c, (1, 1, 1, 0.65 * gl))
    if balm > 0:
        _lip_paths(c, s); c.set_source_rgba(1, 1, 1, 0.12 * balm); c.fill()
        _lower_path(c); c.set_source_rgba(1, 1, 1, 0.12 * balm); c.fill()
    c.restore()


def evaporation(c, x, y, w, t, a=1.0, n=8, seed=2):
    """Verdunstende Tröpfchen/Wellen steigen von Fläche (x,y Mitte, Breite w) auf."""
    rnd = random.Random(seed)
    for i in range(n):
        ph = (t * 0.7 + i / n) % 1
        px = x + rnd.uniform(-w / 2, w / 2) + math.sin(ph * 8 + i) * 18; py = y - ph * 260
        al = a * (1 - ph)
        c.move_to(px, py); c.curve_to(px - 14, py - 25, px + 14, py - 45, px, py - 70); stroke(c, (0.7, 0.9, 1, al), 7)
        c.arc(px, py + 8, 8 * (1 - ph) + 2, 0, 2 * math.pi); fill(c, (0.75, 0.9, 1, al))


def lip_balm(c, x, y, s, ang=0.0, open_=1.0, col=BALM):
    """Pflegestift (ohne Marke), (x,y) Mitte."""
    if s <= 0.01: return
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    rrect(c, -55, -40, 110, 240, 24); c.set_source(_lin(c, -55, 0, 55, 0, col)); c.fill_preserve(); stroke(c, OUT, 7)
    rrect(c, -55, 60, 110, 18, 6); fill(c, (1, 1, 1, 0.5))
    if open_ > 0:
        rrect(c, -40, -40 - 110 * open_, 80, 110 * open_ + 10, 30); c.set_source(_lin(c, -40, 0, 40, 0, ("#fff6d8", "#f0d38a"))); c.fill_preserve(); stroke(c, OUT, 6)
    else:
        rrect(c, -58, -150, 116, 120, 24); c.set_source(_lin(c, -58, 0, 58, 0, col)); c.fill_preserve(); stroke(c, OUT, 7)
    c.restore()


def salve_jar(c, x, y, s, label="FETT", t=0.0):
    if s <= 0.01: return
    c.save(); c.translate(x, y); c.scale(s, s)
    c.save(); c.scale(1, 0.32); c.arc(0, 260, 150, 0, 2 * math.pi); c.restore(); fill(c, (0, 0, 0, 0.18))
    rrect(c, -150, -40, 300, 120, 30); c.set_source(_lin(c, 0, -40, 0, 80, ("#ffffff", "#c9d6e6"))); c.fill_preserve(); stroke(c, OUT, 7)
    c.save(); c.scale(1, 0.32); c.arc(0, -125, 150, 0, 2 * math.pi); c.restore(); c.set_source(_lin(c, 0, -80, 0, -10, ("#fffbe8", "#f2e3a6"))); c.fill_preserve(); stroke(c, OUT, 6)
    c.save(); c.scale(1, 0.32); c.arc(-40, -140, 40, 0, 2 * math.pi); c.restore(); fill(c, (1, 1, 1, 0.8))
    text(c, label, 0, 25, 48, "#1f5aa6")
    c.restore()


def flake_hand(c, x, y, s, t, pull=0.0):
    """Zwei Finger, die an einem Hautfetzen ziehen (pull 0..1)."""
    if s <= 0.01: return
    c.save(); c.translate(x, y); c.scale(s, s)
    for k, ang in ((-1, -0.35), (1, 0.35)):
        c.save(); c.translate(k * 26, -20 - 40 * pull); c.rotate(ang)
        rrect(c, -30, -260, 60, 260, 30); fill_keep(c, "#f6c7a4"); stroke(c, OUT, 7)
        rrect(c, -20, -250, 40, 50, 16); fill(c, (1, 1, 1, 0.55))
        c.restore()
    c.move_to(-12, -10 - 40 * pull); c.line_to(16, -14 - 40 * pull); c.line_to(6, 16 + 30 * pull); c.close_path(); fill(c, (1, 0.9, 0.9, 1))
    c.restore()


# ---------- Weihnachtsstern ----------
def _bract(c, length, width, col):
    c.move_to(0, 0); c.curve_to(width, -length * 0.3, width * 0.8, -length * 0.8, 0, -length)
    c.curve_to(-width * 0.8, -length * 0.8, -width, -length * 0.3, 0, 0); c.close_path()
    g = cairo.LinearGradient(0, 0, 0, -length); g.add_color_stop_rgba(0, *hexc(col[1])); g.add_color_stop_rgba(1, *hexc(col[0]))
    c.set_source(g); c.fill_preserve(); stroke(c, OUT, 5)
    c.move_to(0, -length * 0.05); c.line_to(0, -length * 0.85); stroke(c, (0.5, 0.05, 0.1, 0.45), 3)
    for f in (0.3, 0.5, 0.7):
        for sx in (-1, 1):
            c.move_to(0, -length * f); c.line_to(sx * width * 0.45, -length * (f + 0.12)); stroke(c, (0.5, 0.05, 0.1, 0.3), 2)


def poinsettia(c, x, y, s, t, pot=True, glow_flowers=0.0, sway=1.0, bract=("#ff4d5e", "#a3101f"), leaf=("#4caf6e", "#1f5e36"),
               sap=0.0, label_leaves=0.0):
    """Weihnachtsstern im Topf, (x,y) = Topfboden-Mitte. Höhe ≈ 700*s. glow_flowers hebt die echten Blüten hervor.
    sap 0..1: Milchsaft-Tropfen an einem abgebrochenen Stiel."""
    if s <= 0.01: return
    c.save(); c.translate(x, y); c.scale(s, s)
    if pot:
        c.move_to(-170, -260); c.line_to(170, -260); c.line_to(130, 0); c.line_to(-130, 0); c.close_path()
        c.set_source(_lin(c, -170, 0, 170, 0, ("#d96a3a", "#8a3418"))); c.fill_preserve(); stroke(c, OUT, 8)
        rrect(c, -190, -300, 380, 60, 14); c.set_source(_lin(c, -190, 0, 190, 0, ("#e8854f", "#a8461f"))); c.fill_preserve(); stroke(c, OUT, 8)
        # Schleife
        c.move_to(0, -200); c.curve_to(-90, -260, -90, -140, 0, -190); c.curve_to(90, -140, 90, -260, 0, -200); fill_keep(c, "#ffd43b"); stroke(c, OUT, 5)
    c.translate(0, -330)
    sw = math.sin(t * 1.4) * 0.03 * sway
    c.rotate(sw)
    # grüne Laubblätter (unten, groß)
    for k in range(7):
        a = -math.pi / 2 + (k - 3) * 0.48
        c.save(); c.rotate(a + math.pi / 2 + (0.6 if k == 3 else 0)); c.translate(0, 40)
        _bract(c, 300, 120, leaf); c.restore()
    # rote Hochblätter, zwei Kränze
    for ring_, (n, L, Wd, off) in enumerate(((8, 290, 105, 0.0), (7, 210, 80, 0.4))):
        for k in range(n):
            a = k * 2 * math.pi / n + off + ring_ * 0.1
            c.save(); c.rotate(a); _bract(c, L + 15 * math.sin(k * 1.7), Wd, bract); c.restore()
    if label_leaves > 0:
        c.save(); c.rotate(0.2); c.arc(0, -190, 150, 0, 2 * math.pi); stroke(c, hexc(YEL, label_leaves), 10); c.restore()
    # echte Blüten (Cyathien)
    gl = glow_flowers
    if gl > 0:
        c.arc(0, 0, 95 + 10 * math.sin(t * 5), 0, 2 * math.pi); c.set_source(_rad(0, 0, 110, ((1, 0.95, 0.3, 0.8 * gl), (1, 0.95, 0.3, 0)))); c.fill()
    rnd = random.Random(7)
    for k in range(9):
        a = k * 2 * math.pi / 9 + 0.3; rr = 0 if k == 0 else 40 + rnd.uniform(-8, 8)
        px, py = rr * math.cos(a), rr * math.sin(a)
        c.arc(px, py, 17, 0, 2 * math.pi); fill_keep(c, "#7cc24a"); stroke(c, OUT, 4)
        c.arc(px + 5, py - 5, 8, 0, 2 * math.pi); fill(c, "#ffd43b")
    if sap > 0:
        c.move_to(250, 180); c.line_to(330, 230); stroke(c, "#4a8a3c", 16)
        dy = 30 * sap + 10 * math.sin(t * 3)
        c.move_to(330, 236); c.curve_to(350, 250 + dy, 345, 275 + dy, 330, 282 + dy); c.curve_to(315, 275 + dy, 310, 250 + dy, 330, 236)
        fill_keep(c, WHITE); stroke(c, "#c9d6e6", 3)
    c.restore()


# ---------- Tiere / Orte ----------
def cat(c, x, y, s, t, mood="happy", col=("#ffb067", "#c4651e"), flip=False, chew=0.0):
    """Sitzende Katze, (x,y) = Boden-Mitte. mood: happy/sick/curious."""
    if s <= 0.01: return
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s)
    tail = math.sin(t * 2.5) * 0.3
    c.move_to(120, -30); c.curve_to(260, -40, 270 + 40 * tail, -220, 200 + 60 * tail, -300); stroke(c, OUT, 44)
    c.move_to(120, -30); c.curve_to(260, -40, 270 + 40 * tail, -220, 200 + 60 * tail, -300); stroke(c, col[1], 30)
    c.save(); c.scale(1, 1.15); c.arc(0, -150, 160, 0, 2 * math.pi); c.restore()
    c.set_source(_lin(c, 0, -330, 0, 0, col)); c.fill_preserve(); stroke(c, OUT, 8)
    c.save(); c.scale(1, 0.8); c.arc(0, -150, 80, 0, 2 * math.pi); c.restore(); fill(c, (1, 0.95, 0.85, 0.9))
    for sx in (-1, 1):
        c.save(); c.scale(1, 0.6); c.arc(sx * 70, -10, 50, 0, 2 * math.pi); c.restore(); fill_keep(c, col[0]); stroke(c, OUT, 6)
    # Kopf
    hy = -380
    for sx in (-1, 1):
        c.move_to(sx * 50, hy - 90); c.line_to(sx * 120, hy - 190); c.line_to(sx * 135, hy - 60); c.close_path()
        fill_keep(c, col[0]); stroke(c, OUT, 7)
        c.move_to(sx * 70, hy - 100); c.line_to(sx * 115, hy - 160); c.line_to(sx * 118, hy - 85); c.close_path(); fill(c, "#ff9fb0")
    c.save(); c.scale(1.15, 1); c.arc(0, hy, 125, 0, 2 * math.pi); c.restore()
    c.set_source(_lin(c, 0, hy - 125, 0, hy + 125, col)); c.fill_preserve(); stroke(c, OUT, 8)
    for k in (-1, 0, 1):  # Streifen
        c.move_to(k * 30, hy - 120); c.line_to(k * 22, hy - 75); stroke(c, col[1], 10)
    bl = 0.12 if (t % 3.1) < 0.12 else 1.0
    for sx in (-1, 1):
        if mood == "sick":
            c.move_to(sx * 75, hy - 15); c.line_to(sx * 35, hy - 5); stroke(c, INK, 8)
        else:
            c.save(); c.translate(sx * 52, hy - 10); c.scale(1, bl)
            c.save(); c.scale(0.8, 1); c.arc(0, 0, 26, 0, 2 * math.pi); c.restore(); fill_keep(c, "#c6ef6b"); stroke(c, OUT, 4)
            c.save(); c.scale(0.3, 1); c.arc(0, 0, 22, 0, 2 * math.pi); c.restore(); fill(c, INK)
            c.restore()
    c.move_to(-14, hy + 30); c.line_to(14, hy + 30); c.line_to(0, hy + 46); c.close_path(); fill(c, "#ff7a94")
    if mood == "sick":
        c.move_to(-35, hy + 80); c.curve_to(-15, hy + 62, 15, hy + 62, 35, hy + 80); stroke(c, INK, 6)
        c.save(); c.scale(1.15, 1); c.arc(0, hy, 125, 0, 2 * math.pi); c.restore(); c.set_source_rgba(0.5, 0.85, 0.4, 0.25); c.fill()
    else:
        m = 10 * chew * abs(math.sin(t * 10))
        c.move_to(0, hy + 46); c.curve_to(-10, hy + 66 + m, -35, hy + 66 + m, -40, hy + 52); stroke(c, INK, 5)
        c.move_to(0, hy + 46); c.curve_to(10, hy + 66 + m, 35, hy + 66 + m, 40, hy + 52); stroke(c, INK, 5)
    for sx in (-1, 1):
        for k in (-1, 0, 1):
            c.move_to(sx * 60, hy + 40 + k * 12); c.line_to(sx * 170, hy + 30 + k * 26); stroke(c, (1, 1, 1, 0.9), 4)
    c.restore()


def palm(c, x, y, s, t):
    """Palme, (x,y) = Fuß."""
    if s <= 0.01: return
    c.save(); c.translate(x, y); c.scale(s, s)
    sw = math.sin(t * 1.2) * 10
    c.move_to(-30, 0); c.curve_to(-20, -250, 30 + sw, -450, 50 + sw, -620); c.line_to(90 + sw, -615)
    c.curve_to(70 + sw, -450, 30, -250, 40, 0); c.close_path(); c.set_source(_lin(c, -30, 0, 40, 0, ("#b07a45", "#6a4422"))); c.fill_preserve(); stroke(c, OUT, 7)
    cx, cy = 70 + sw, -630
    for k in range(7):
        a = -math.pi + k * math.pi / 6 + math.sin(t * 1.5 + k) * 0.06
        ex, ey = cx + 300 * math.cos(a), cy + 300 * math.sin(a) * 0.6 + 120
        c.move_to(cx, cy); c.curve_to(cx + 150 * math.cos(a), cy - 120, ex - 30 * math.cos(a), ey - 80, ex, ey)
        c.curve_to(ex - 60 * math.cos(a), ey - 40, cx + 120 * math.cos(a), cy - 40, cx, cy); fill_keep(c, "#3fbf6a"); stroke(c, OUT, 6)
    for k in range(3):
        c.arc(cx - 25 + k * 25, cy + 20, 20, 0, 2 * math.pi); fill_keep(c, "#7a4a22"); stroke(c, OUT, 4)
    c.restore()


def question_paper(c, x, y, s, t, title="1919", ang=-0.06):
    """Vergilbter Zeitungs-/Akten-Zettel mit großem Fragezeichen-Stempel."""
    if s <= 0.01: return
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    rrect(c, -230, -300, 460, 600, 14); c.set_source(_lin(c, 0, -300, 0, 300, ("#fbf1d4", "#e3cf98"))); c.fill_preserve(); stroke(c, OUT, 7)
    text(c, title, 0, -220, 90, "#5a3b18")
    for k in range(8):
        w_ = 340 if k % 3 else 260
        rrect(c, -w_ / 2, -120 + k * 42, w_, 16, 8); fill(c, (0.35, 0.25, 0.1, 0.35))
    c.restore()


def tally(c, x, y, n_shown, t, cols=12, rows=6, size=46):
    """Raster aus kleinen Personen-Icons (alle gesund), n_shown = wie viele bereits sichtbar."""
    for i in range(min(n_shown, cols * rows)):
        r_, k = divmod(i, cols)
        px = x + (k - (cols - 1) / 2) * size * 1.5; py = y + (r_ - (rows - 1) / 2) * size * 1.9
        c.arc(px, py - size * 0.45, size * 0.32, 0, 2 * math.pi); fill(c, WHITE)
        rrect(c, px - size * 0.4, py - size * 0.1, size * 0.8, size * 0.75, size * 0.3); fill(c, WHITE)
