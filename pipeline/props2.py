"""Winter-/Strom-/Erkältungs-Requisiten (09.12.2026): Tür mit Klinke, Funke, Schuh mit Sohle, Elektron,
Heizkörper, Auto, Virus, Nasen-Querschnitt, Föhn, Hygrometer, Wassertropfen-Haare.
Alle Funktionen: Ursprung = Mitte des Objekts, s = Skalierung."""
import math, random, cairo
from anim import hexc, fill, fill_keep, stroke, rrect, text, W, H, INK, WHITE, YEL, RED, GREEN

OUT = "#1b1f3a"
STEEL = ("#e9eef5", "#8a97ab")
ELECTRIC = ("#2a3d8f", "#090f2e")
ICE = ("#6fd6e8", "#11546e")
PETROL = ("#2fb5a8", "#0a3b46")
NIGHT_BLUE = ("#3d4fa8", "#0c1236")


def _grad(c, x0, y0, x1, y1, cols):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    g.add_color_stop_rgba(0, *hexc(cols[0])); g.add_color_stop_rgba(1, *hexc(cols[1])); return g


def door(c, x, y, s, handle_glow=0.0, col=("#c98b52", "#8a5428")):
    """Holztür mit Metallklinke. (x,y) = Drehpunkt der Klinke; Tür x -420..280 (lokal)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -420, -900, 700, 1800, 24); c.set_source(_grad(c, -420, -900, 280, 900, col)); c.fill_preserve(); stroke(c, OUT, 10)
    for yy in (-820, 120):
        rrect(c, -360, yy, 580, 620, 18); c.set_line_width(10); c.set_source_rgba(0, 0, 0, .15); c.stroke()
    # Rosette + Klinke
    rrect(c, -40, -70, 80, 200, 30); c.set_source(_grad(c, -40, -70, 40, 130, STEEL)); c.fill_preserve(); stroke(c, OUT, 7)
    if handle_glow > 0.01:
        for k in (3, 2, 1):
            rrect(c, -40 - k * 14, -25 - k * 14, 250 + k * 28, 50 + k * 28, 25 + k * 14); fill(c, hexc("#8fe3ff", 0.12 * handle_glow))
    rrect(c, -30, -25, 230, 50, 25); c.set_source(_grad(c, 0, -25, 0, 25, STEEL)); c.fill_preserve(); stroke(c, OUT, 7)
    c.arc(0, 0, 32, 0, 2 * math.pi); c.set_source(_grad(c, -30, -30, 30, 30, STEEL)); c.fill_preserve(); stroke(c, OUT, 6)
    c.arc(0, 70, 12, 0, 2 * math.pi); fill(c, OUT)
    c.restore()


def spark(c, x, y, r, t, a=1.0, col="#bff4ff", seed=1):
    """Elektrischer Funke: zackige Blitze sternförmig + Glühen."""
    if a <= 0.01: return
    rnd = random.Random(seed + int(t * 20))
    g = cairo.RadialGradient(x, y, 0, x, y, r * 1.2)
    g.add_color_stop_rgba(0, 1, 1, 1, 0.9 * a); g.add_color_stop_rgba(0.35, *hexc(col, 0.55 * a)); g.add_color_stop_rgba(1, *hexc(col, 0))
    c.arc(x, y, r * 1.2, 0, 2 * math.pi); c.set_source(g); c.fill()
    for k in range(7):
        ang = k * 2 * math.pi / 7 + rnd.uniform(-0.3, 0.3)
        c.move_to(x, y); L = r * rnd.uniform(0.6, 1.1); n = 4
        for i in range(1, n + 1):
            d = L * i / n; off = rnd.uniform(-0.18, 0.18) * L
            c.line_to(x + d * math.cos(ang) - off * math.sin(ang), y + d * math.sin(ang) + off * math.cos(ang))
        c.set_line_join(cairo.LINE_JOIN_ROUND); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.set_line_width(r * 0.09); c.set_source_rgba(*hexc(col, a)); c.stroke_preserve()
        c.set_line_width(r * 0.035); c.set_source_rgba(1, 1, 1, a); c.stroke()


def bolt(c, x, y, s, a=1.0, col=YEL):
    """Großer Comic-Blitz."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(20, -100); c.line_to(-45, 10); c.line_to(0, 10); c.line_to(-25, 100); c.line_to(50, -20); c.line_to(5, -20); c.line_to(35, -100); c.close_path()
    c.set_line_join(cairo.LINE_JOIN_ROUND); fill_keep(c, hexc(col, a)); stroke(c, hexc(OUT, a), 6)
    c.restore()


def shoe(c, x, y, s, sole="#2b2b2b", upper=("#ff6b5a", "#c2332a"), lift=0.0, label=None):
    """Sneaker von der Seite, Spitze nach rechts; (x,y) = Mitte der Sohle unten."""
    c.save(); c.translate(x, y - lift); c.scale(s, s)
    c.move_to(-200, -30); c.curve_to(-210, -170, -120, -190, -60, -180); c.curve_to(0, -120, 60, -110, 150, -90)
    c.curve_to(220, -75, 235, -40, 230, -30); c.close_path()
    c.set_source(_grad(c, 0, -190, 0, -30, upper)); c.fill_preserve(); stroke(c, OUT, 8)
    for k in range(3):
        c.move_to(-30 + k * 40, -150 + k * 12); c.line_to(10 + k * 40, -140 + k * 12); c.set_line_cap(cairo.LINE_CAP_ROUND); stroke(c, WHITE, 8)
    rrect(c, -215, -40, 455, 52, 22); fill_keep(c, sole); stroke(c, OUT, 7)
    for k in range(-190, 220, 36):
        c.rectangle(k, 2, 18, 10); fill(c, hexc("#000000", 0.25))
    if label:
        text(c, label, 10, -14, 30, WHITE)
    c.restore()


def electron(c, x, y, r, sign="-", a=1.0):
    col = "#4fc3ff" if sign == "-" else "#ff6b6b"
    g = cairo.RadialGradient(x - r * .3, y - r * .3, r * .1, x, y, r)
    g.add_color_stop_rgba(0, 1, 1, 1, a); g.add_color_stop_rgba(1, *hexc(col, a))
    c.arc(x, y, r, 0, 2 * math.pi); c.set_source(g); c.fill_preserve(); stroke(c, hexc(OUT, a), max(2, r * .12))
    c.move_to(x - r * .45, y); c.line_to(x + r * .45, y)
    if sign == "+": c.move_to(x, y - r * .45); c.line_to(x, y + r * .45)
    c.set_line_cap(cairo.LINE_CAP_ROUND); stroke(c, hexc(OUT, a), max(2, r * .18))


def radiator(c, x, y, s, warm=1.0, t=0.0):
    """Heizkörper mit Rippen; (x,y) = Mitte."""
    c.save(); c.translate(x, y); c.scale(s, s)
    n = 7
    for i in range(n):
        xx = -280 + i * 80
        rrect(c, xx, -170, 64, 340, 30); c.set_source(_grad(c, xx, 0, xx + 64, 0, ("#ffffff", "#c9cfd8"))); c.fill_preserve(); stroke(c, OUT, 6)
    rrect(c, -300, -150, 600, 30, 14); fill_keep(c, "#dfe4ea"); stroke(c, OUT, 6)
    rrect(c, -300, 120, 600, 30, 14); fill_keep(c, "#dfe4ea"); stroke(c, OUT, 6)
    c.arc(330, 120, 26, 0, 2 * math.pi); fill_keep(c, "#ff7a3c"); stroke(c, OUT, 6)
    for k in range(4):  # Wärmewellen
        ph = (t * 0.7 + k / 4) % 1
        xx = -210 + k * 140
        c.move_to(xx, -200 - ph * 160)
        for j in range(4):
            c.rel_curve_to(25, -15, -25, -30, 0, -45)
        c.set_line_width(10); c.set_source_rgba(1, .55, .25, warm * (1 - ph) * 0.8); c.stroke()
    c.restore()


def car(c, x, y, s, t=0.0, col=("#4aa3ff", "#1d5fb8")):
    """Kleines Auto von der Seite, fährt nach rechts; (x,y) = Mitte unten (Straße)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-380, -70); c.line_to(-380, -170); c.curve_to(-370, -200, -300, -210, -240, -210)
    c.line_to(-150, -320); c.curve_to(-120, -345, 120, -345, 160, -320); c.line_to(260, -215)
    c.curve_to(350, -205, 390, -180, 390, -120); c.line_to(390, -70); c.close_path()
    c.set_source(_grad(c, 0, -340, 0, -70, col)); c.fill_preserve(); stroke(c, OUT, 9)
    for (a_, b_) in ((-215, -20), (5, 220)):
        c.move_to(a_ + 25, -210); c.line_to(a_ + 70 if a_ < 0 else a_, -300); c.line_to(b_ - (0 if a_ < 0 else 50), -300); c.line_to(b_, -210); c.close_path()
        fill_keep(c, "#cfeeff"); stroke(c, OUT, 7)
    c.move_to(0, -210); c.line_to(0, -90); stroke(c, hexc(OUT, .5), 5)
    rrect(c, -60, -175, 50, 14, 7); fill(c, OUT)
    for wx in (-230, 240):
        c.save(); c.translate(wx, -70); c.rotate(t * 3)
        c.arc(0, 0, 78, 0, 2 * math.pi); fill_keep(c, "#2b2b2b"); stroke(c, OUT, 8)
        c.arc(0, 0, 38, 0, 2 * math.pi); fill(c, "#c9cfd8")
        for k in range(5):
            c.move_to(0, 0); c.line_to(34 * math.cos(k * 1.256), 34 * math.sin(k * 1.256)); stroke(c, "#7d8796", 6)
        c.restore()
    c.arc(375, -140, 20, 0, 2 * math.pi); fill(c, "#fff3a0")
    c.restore()


def virus(c, x, y, r, t=0.0, col=("#9be15d", "#3f9b2f"), face="grin", a=1.0, seed=0):
    """Freundlich-fieses Virus mit Stacheln und Gesicht."""
    if a <= 0.01 or r <= 0.5: return
    c.push_group()
    wob = 1 + 0.04 * math.sin(t * 5 + seed)
    for k in range(12):
        ang = k * math.pi / 6 + 0.15 * math.sin(t * 2 + seed)
        x1, y1 = x + r * 0.9 * math.cos(ang), y + r * 0.9 * math.sin(ang)
        x2, y2 = x + r * 1.35 * wob * math.cos(ang), y + r * 1.35 * wob * math.sin(ang)
        c.move_to(x1, y1); c.line_to(x2, y2); c.set_line_cap(cairo.LINE_CAP_ROUND); stroke(c, col[1], r * .14)
        c.arc(x2, y2, r * .16, 0, 2 * math.pi); fill_keep(c, col[0]); stroke(c, OUT, max(2, r * .05))
    g = cairo.RadialGradient(x - r * .35, y - r * .35, r * .1, x, y, r)
    g.add_color_stop_rgba(0, *hexc("#e8ffd2")); g.add_color_stop_rgba(1, *hexc(col[0]))
    c.arc(x, y, r, 0, 2 * math.pi); c.set_source(g); c.fill_preserve(); stroke(c, OUT, max(3, r * .07))
    for sx in (-1, 1):
        c.arc(x + sx * r * .33, y - r * .1, r * .13, 0, 2 * math.pi); fill(c, WHITE)
        c.arc(x + sx * r * .3, y - r * .07, r * .07, 0, 2 * math.pi); fill(c, OUT)
        c.move_to(x + sx * r * .55, y - r * .38); c.line_to(x + sx * r * .15, y - r * .26); c.set_line_cap(cairo.LINE_CAP_ROUND); stroke(c, OUT, r * .08)
    if face == "grin":
        c.arc(x, y + r * .2, r * .32, 0.1 * math.pi, 0.9 * math.pi); fill_keep(c, "#2a1a1a"); stroke(c, OUT, r * .05)
    else:
        c.arc(x, y + r * .45, r * .22, 1.15 * math.pi, 1.85 * math.pi); stroke(c, OUT, r * .07)
    c.pop_group_to_source(); c.paint_with_alpha(a)


def nose_closeup(c, x, y, s, t, blood=1.0, dry=0.0, shield=1.0):
    """Nasen-Querschnitt mit Schleimhaut (rosa) und Blutgefäßen; blood 0..1 = Durchblutung, shield = Abwehrschild."""
    c.save(); c.translate(x, y); c.scale(s, s)
    # Haut-Silhouette (Profil nach rechts)
    c.move_to(-420, -500); c.curve_to(-300, -480, -80, -420, 40, -180); c.curve_to(140, 20, 260, 160, 280, 240)
    c.curve_to(290, 300, 220, 330, 150, 320); c.curve_to(100, 360, 40, 380, -20, 360); c.line_to(-420, 360); c.close_path()
    fill_keep(c, "#f3c39f"); stroke(c, OUT, 10)
    # Nasengang
    c.move_to(-420, -200); c.curve_to(-200, -170, -40, -40, 40, 120); c.curve_to(80, 210, 120, 260, 170, 300)
    c.line_to(60, 320); c.curve_to(20, 270, -40, 200, -120, 120); c.curve_to(-220, 30, -330, 0, -420, 0); c.close_path()
    pink = (0.97 - 0.15 * (1 - blood), 0.55 + 0.25 * (1 - blood) + 0.1 * dry, 0.62 + 0.2 * (1 - blood))
    c.set_source_rgba(*pink, 1); c.fill_preserve(); stroke(c, "#b04866", 8)
    # Blutgefäße
    rnd = random.Random(3)
    for k in range(7):
        px = -380 + k * 60; py = -120 + k * 40
        w = 4 + 10 * blood
        c.move_to(px, py)
        c.curve_to(px + 30, py + 20 + 8 * math.sin(t * 3 + k), px + 60, py + 50, px + 90, py + 30 + rnd.uniform(-10, 10))
        c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(w); c.set_source_rgba(0.85, 0.1, 0.2, 0.35 + 0.6 * blood); c.stroke()
        if blood > 0.3:  # fließende Blutkörperchen
            ph = (t * 0.9 + k * 0.17) % 1
            c.arc(px + 90 * ph, py + 30 * ph + 15 * math.sin(ph * 3), 5 + 3 * blood, 0, 2 * math.pi); fill(c, (1, 0.3, 0.35, blood))
    if dry > 0.01:
        for k in range(10):
            px = -350 + k * 45; py = -90 + k * 38
            c.move_to(px, py); c.line_to(px + 18, py + 12); c.line_to(px + 6, py + 26)
            c.set_line_width(4); c.set_source_rgba(0.55, 0.35, 0.25, dry); c.stroke()
    if shield > 0.01:
        c.move_to(-420, -230); c.curve_to(-200, -200, -10, -60, 75, 120)
        c.set_line_width(14); c.set_dash([28, 18]); c.set_source_rgba(0.35, 0.9, 1, 0.8 * shield); c.stroke(); c.set_dash([])
    c.restore()


def hair_dryer(c, x, y, s, t, on=1.0, ang=0.0):
    """Föhn, bläst nach rechts; (x,y) = Mitte Gehäuse."""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    rrect(c, -60, 40, 90, 240, 40); fill_keep(c, "#7b5cff"); stroke(c, OUT, 8)
    rrect(c, -200, -90, 330, 170, 85); c.set_source(_grad(c, 0, -90, 0, 80, ("#a68bff", "#5a3fd1"))); c.fill_preserve(); stroke(c, OUT, 8)
    rrect(c, 110, -70, 110, 130, 30); fill_keep(c, "#3b2a8f"); stroke(c, OUT, 8)
    c.arc(-150, -5, 55, 0, 2 * math.pi); fill_keep(c, "#e9e5ff"); stroke(c, OUT, 6)
    for k in range(6):
        c.save(); c.translate(-150, -5); c.rotate(k * 1.047 + t * 20 * on); c.move_to(0, 0); c.line_to(40, 0); stroke(c, OUT, 6); c.restore()
    if on > 0.01:
        for k in range(4):
            ph = (t * 1.6 + k / 4) % 1
            yy = -45 + k * 30
            c.move_to(240 + ph * 120, yy); c.rel_curve_to(30, -15, 60, 15, 90, 0)
            c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(1, .6, .3, on * (1 - ph)); c.stroke()
    c.restore()


def hygrometer(c, x, y, r, val, label="LUFT", scale=1.0):
    """Rundes Messgerät 0..1 (trocken→feucht)."""
    if scale <= 0.01: return
    c.save(); c.translate(x, y); c.scale(scale, scale)
    c.arc(0, 10, r, 0, 2 * math.pi); fill(c, (0, 0, 0, .25))
    c.arc(0, 0, r, 0, 2 * math.pi); fill_keep(c, WHITE); stroke(c, OUT, 8)
    a0, a1 = math.pi * 0.8, math.pi * 2.2
    for i in range(30):
        f = i / 29; ang = a0 + (a1 - a0) * f
        col = (1 - f) * 1.0, 0.45 + 0.3 * f, 0.2 + 0.75 * f
        c.arc(0, 0, r * .78, ang, ang + (a1 - a0) / 29 + 0.01); c.set_line_width(r * .14); c.set_source_rgba(*col, 1); c.stroke()
    ang = a0 + (a1 - a0) * max(0, min(1, val))
    c.move_to(0, 0); c.line_to(r * .62 * math.cos(ang), r * .62 * math.sin(ang)); c.set_line_cap(cairo.LINE_CAP_ROUND); stroke(c, OUT, r * .07)
    c.arc(0, 0, r * .09, 0, 2 * math.pi); fill(c, OUT)
    text(c, label, 0, r * .48, r * .2, INK)
    c.restore()


def water_drips(c, x, y, w, t, n=7, seed=2, a=1.0):
    """Tropfen, die von nassen Haaren fallen (Bereich x±w/2 ab y)."""
    rnd = random.Random(seed)
    for k in range(n):
        x0 = x - w / 2 + rnd.random() * w; sp = 0.6 + rnd.random() * 0.6; off = rnd.random()
        ph = (t * sp + off) % 1
        yy = y + ph * 220; r = 11 + rnd.random() * 6
        c.move_to(x0, yy - r * 1.6); c.curve_to(x0 + r * 1.1, yy - r * .2, x0 + r, yy + r, x0, yy + r)
        c.curve_to(x0 - r, yy + r, x0 - r * 1.1, yy - r * .2, x0, yy - r * 1.6); c.close_path()
        fill_keep(c, (0.55, 0.85, 1, a * (1 - ph * 0.6))); stroke(c, hexc(OUT, a * .6 * (1 - ph)), 3)


def wet_hair(c, x, y, s, a=1.0):
    """Nasse Strähnen über den Kopf einer person() legen: (x,y) = Kopfmitte, s = person-Skalierung."""
    if a <= 0.01: return
    c.save(); c.translate(x, y); c.scale(s, s)
    for k in range(-4, 5):
        c.move_to(k * 30, -150); c.curve_to(k * 38, -110, k * 44 + 10, -60, k * 40, -20 + abs(k) * 8)
        c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(0.12, 0.08, 0.05, a); c.stroke()
        c.move_to(k * 30 + 4, -140); c.curve_to(k * 38 + 4, -110, k * 44 + 12, -70, k * 40 + 4, -40)
        c.set_line_width(4); c.set_source_rgba(0.6, 0.85, 1, 0.7 * a); c.stroke()
    c.restore()


def lamp_post(c, x, y, s, t=0.0, frost=1.0, light=1.0):
    """Laternenpfahl aus Metall; (x,y) = Fußpunkt, Höhe ≈ 1500*s."""
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -90, -40, 180, 60, 20); fill_keep(c, "#3b4252"); stroke(c, OUT, 8)
    rrect(c, -38, -1300, 76, 1270, 30); c.set_source(_grad(c, -38, 0, 38, 0, ("#c9d3e0", "#5d6b80"))); c.fill_preserve(); stroke(c, OUT, 8)
    c.move_to(0, -1290); c.curve_to(0, -1420, 120, -1460, 200, -1440); c.set_line_width(40); c.set_source_rgba(*hexc("#5d6b80")); c.stroke()
    c.move_to(130, -1460); c.line_to(270, -1460); c.line_to(300, -1380); c.line_to(100, -1380); c.close_path(); fill_keep(c, "#3b4252"); stroke(c, OUT, 7)
    if light > 0.01:
        g = cairo.RadialGradient(200, -1370, 10, 200, -1370, 260)
        g.add_color_stop_rgba(0, 1, 0.92, 0.6, 0.8 * light); g.add_color_stop_rgba(1, 1, 0.9, 0.5, 0)
        c.arc(200, -1370, 260, 0, 2 * math.pi); c.set_source(g); c.fill()
    if frost > 0.01:
        rnd = random.Random(5)
        for k in range(26):
            yy = -1250 + rnd.random() * 1180; xx = rnd.choice((-1, 1)) * (34 + rnd.random() * 6)
            c.arc(xx, yy, 5 + rnd.random() * 6, 0, 2 * math.pi); fill(c, (1, 1, 1, 0.7 * frost))
    c.restore()


def tongue_contact(c, x, y, s, t, heat=0.0, ice=0.0, warm=0.0):
    """Nahaufnahme: Zunge (links, rosa) trifft Metall (rechts). heat = Wärmepfeile ins Metall, ice = Eisbrücke 0..1,
    warm = Auftauen (Wassertropfen)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    # Metall
    c.rectangle(80, -420, 380, 840); c.set_source(_grad(c, 80, 0, 460, 0, ("#dfe6ef", "#7b889c"))); c.fill_preserve(); stroke(c, OUT, 8)
    for k in range(6):
        c.move_to(110 + k * 60, -400); c.line_to(150 + k * 60, 400); c.set_line_width(6); c.set_source_rgba(1, 1, 1, .18); c.stroke()
    text(c, "METALL", 270, -340, 46, INK)
    # Zunge
    c.move_to(-460, -300); c.curve_to(-200, -330, 0, -260, 40, -120); c.curve_to(70, -20, 70, 60, 40, 140)
    c.curve_to(0, 270, -200, 320, -460, 300); c.close_path()
    g = cairo.LinearGradient(-460, 0, 60, 0); g.add_color_stop_rgba(0, *hexc("#e0566f")); g.add_color_stop_rgba(1, *hexc("#ff8fa3"))
    c.set_source(g); c.fill_preserve(); stroke(c, OUT, 8)
    for k in range(14):
        rnd = random.Random(k)
        c.arc(-400 + rnd.random() * 380, -220 + rnd.random() * 440, 8, 0, 2 * math.pi); fill(c, (1, 1, 1, .22))
    text(c, "ZUNGE", -230, 0, 50, WHITE, outline=INK, ow=8)
    # Speichel-/Eisschicht im Spalt
    c.rectangle(52, -200, 30, 400)
    col = (0.55 + 0.4 * ice, 0.85 + 0.12 * ice, 1, 0.55 + 0.45 * ice)
    fill_keep(c, col); stroke(c, hexc(OUT, 0.4), 3)
    if ice > 0.01:
        rnd = random.Random(2)
        for k in range(int(12 * ice)):
            yy = -190 + rnd.random() * 380
            c.save(); c.translate(67, yy); c.rotate(rnd.random() * 3)
            for j in range(3):
                c.rotate(math.pi / 3); c.move_to(-16, 0); c.line_to(16, 0)
            c.set_line_width(4); c.set_source_rgba(1, 1, 1, ice); c.stroke(); c.restore()
    # Wärmepfeile Zunge -> Metall
    if heat > 0.01:
        for k in range(4):
            ph = (t * 1.2 + k / 4) % 1
            yy = -150 + k * 100; xx = -120 + ph * 420
            c.move_to(xx, yy); c.line_to(xx + 60, yy); c.line_to(xx + 45, yy - 16); c.move_to(xx + 60, yy); c.line_to(xx + 45, yy + 16)
            c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(1, 0.45, 0.2, heat * (1 - ph * 0.6)); c.stroke()
    if warm > 0.01:
        for k in range(6):
            ph = (t * 0.8 + k / 6) % 1
            c.arc(67 + 10 * math.sin(k), -260 + ph * 520, 13, 0, 2 * math.pi); fill(c, (0.5, 0.8, 1, warm * (1 - ph)))
    c.restore()
