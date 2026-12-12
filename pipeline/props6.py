"""Requisiten 13.12.2026: Gesicht mit Tränen/Wind, Tränen-Auge mit Drüse & Abfluss, Zitrone, Zitronenscheibe, Paprika,
Honigglas, Wasserkocher, Bratpfanne mit Öl/Flammen, Herd, Deckel, Wasserglas, Dampfwolke, Feuerball, Feuerlöscher (F),
Mehltüte, Spüle, Fondue-Topf.
Ursprung = Mitte des Objekts (sofern nicht anders angegeben), s = Skalierung."""
import math, random, cairo
from anim import hexc, fill, fill_keep, stroke, rrect, text, W, H, INK, WHITE, YEL, RED, GREEN

OUT = "#1b1f3a"
WINDY = ("#6fe0d6", "#0c4a5e")        # Wind-Türkis (Hook Augen)
FROSTPINK = ("#ffb3d1", "#5a2a7a")
LEMON = ("#ffe680", "#e0780a")        # Zitronen-Gelb (Hook heiße Zitrone)
TEA = ("#f7c58b", "#7a3b12")
SAGE = ("#bfe3b4", "#2f6b4a")
SMOKE = ("#5a5f6e", "#121318")        # Rauch-Grau (Hook Fettbrand)
KITCHEN = ("#ffd9a8", "#b5532a")
DANGER = ("#ff5a3c", "#3a0806")
SAFE = ("#7fe3a8", "#0f5a3a")
SKIN = ("#f6c7a4", "#d9946a")
TEARC = (0.55, 0.85, 1.0)


def _lin(c, x0, y0, x1, y1, cols):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    g.add_color_stop_rgba(0, *hexc(cols[0])); g.add_color_stop_rgba(1, *hexc(cols[1])); return g


def _rad(x, y, r, cols):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    for k, col in enumerate(cols):
        g.add_color_stop_rgba(k / (len(cols) - 1), *(hexc(col) if isinstance(col, str) else col))
    return g


def tear_drop(c, x, y, r, a=1.0):
    c.move_to(x, y - r * 1.9); c.curve_to(x + r * 0.2, y - r * 1.2, x + r, y - r * 0.6, x + r, y)
    c.arc(x, y, r, 0, math.pi); c.curve_to(x - r, y - r * 0.6, x - r * 0.2, y - r * 1.2, x, y - r * 1.9); c.close_path()
    c.set_source_rgba(*TEARC, 0.85 * a); c.fill_preserve(); c.set_source_rgba(0.1, 0.35, 0.6, 0.9 * a); c.set_line_width(max(2, r * 0.18)); c.stroke()
    c.arc(x - r * 0.35, y - r * 0.2, r * 0.25, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.8 * a); c.fill()


def wind_lines(c, t, a=1.0, y0=500, y1=1700, n=9, seed=3, speed=1.0, d=1):
    """Weiße Wind-Schwünge von links nach rechts (d=1)."""
    if a <= 0.01: return
    rnd = random.Random(seed)
    for i in range(n):
        y = rnd.uniform(y0, y1); ln = rnd.uniform(160, 360); ph = (t * 0.9 * speed + rnd.random()) % 1
        x = -400 + ph * (W + 800)
        if d < 0: x = W - x
        al = a * 0.7 * math.sin(math.pi * ph)
        c.move_to(x - ln / 2 * d, y); c.curve_to(x - ln / 6 * d, y - 30, x + ln / 6 * d, y + 30, x + ln / 2 * d, y)
        c.rel_curve_to(30 * d, -10, 30 * d, -50, 0, -50)
        c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(1, 1, 1, al); c.stroke()


def cold_face(c, x, y, s, t, tears=0.0, squint=0.0, red_nose=1.0, hat=("#ff5a6e", "#b8233a"), scarf=("#4dabf7", "#1c6fb8")):
    """Großes Gesicht mit Mütze und Schal; Tränen laufen über die Wangen (tears 0..1). (x,y) = Gesichtsmitte."""
    from objects import beanie
    c.save(); c.translate(x, y); c.scale(s, s)
    # Schal/Körper
    c.move_to(-330, 520); c.curve_to(-320, 330, -200, 260, 0, 260); c.curve_to(200, 260, 320, 330, 330, 520); c.close_path()
    c.set_source(_lin(c, 0, 260, 0, 520, scarf)); c.fill_preserve(); stroke(c, OUT, 9)
    # Gesicht
    c.save(); c.scale(1, 1.08); c.arc(0, 0, 240, 0, 2 * math.pi); c.restore()
    c.set_source(_lin(c, 0, -260, 0, 260, SKIN)); c.fill_preserve(); stroke(c, OUT, 9)
    # Ohren
    for sx in (-1, 1):
        c.save(); c.translate(sx * 238, 10); c.scale(0.55, 1); c.arc(0, 0, 60, 0, 2 * math.pi); c.restore(); fill_keep(c, "#f2a98a"); stroke(c, OUT, 7)
    # Wangen rot
    for sx in (-1, 1):
        c.arc(sx * 130, 80, 55, 0, 2 * math.pi); c.set_source_rgba(1, 0.35, 0.4, 0.35); c.fill()
    # Augen (zugekniffen bei squint)
    for sx in (-1, 1):
        ex = sx * 92
        op = max(0.12, 1 - squint * 0.85)
        c.save(); c.translate(ex, -20); c.scale(1, op); c.arc(0, 0, 46, 0, 2 * math.pi); c.restore(); fill_keep(c, WHITE); stroke(c, OUT, 6)
        c.save(); c.translate(ex, -20); c.scale(1, op); c.arc(0, 0, 22, 0, 2 * math.pi); c.restore(); fill(c, INK)
        # Augenbrauen
        c.move_to(ex - 50, -95 - 10 * squint * sx * 0); c.line_to(ex + 50, -95 + 18 * squint * (1 if sx < 0 else -1) * -1); stroke(c, "#6b3f1f", 12)
    # Tränen-Bäche
    if tears > 0.01:
        for sx in (-1, 1):
            ex = sx * 92 + sx * 30
            ln = 230 * min(1, tears * 1.3)
            c.move_to(ex, 15); c.curve_to(ex + sx * 10, 15 + ln * 0.4, ex - sx * 8, 15 + ln * 0.7, ex + sx * 5, 15 + ln)
            c.set_line_width(22); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*TEARC, 0.75); c.stroke()
            for k in range(3):
                ph = (t * 1.1 + k / 3 + (0.5 if sx > 0 else 0)) % 1
                if tears > 0.4:
                    tear_drop(c, ex + sx * 5, 15 + ln * ph + 30, 16 + 6 * tears, a=math.sin(math.pi * ph))
    # Nase
    c.arc(0, 50, 38, 0, 2 * math.pi); c.set_source_rgba(*hexc("#ff7b7b" if red_nose > 0.5 else "#f2a98a")); c.fill_preserve(); stroke(c, OUT, 6)
    # Mund (Grimasse)
    c.move_to(-60, 150); c.curve_to(-30, 125, 30, 175, 60, 145); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*hexc(OUT)); c.stroke()
    c.restore()
    beanie(c, x, y - 150 * s, 1.55 * s, col=hat)


def eye_tears(c, x, y, s, t, gland=0.0, flood=0.0, duct=0.0, film=1.0, dry=0.0, overflow=0.0, label=True):
    """Auge frontal mit Tränendrüse (oben außen), Tränenpünktchen innen, Abfluss in die Nase (duct),
    Tränenfilm (film 0..1, dry = rissig), Flut aus der Drüse (flood) und Überlaufen über das Unterlid (overflow)."""
    from objects import eye
    c.save(); c.translate(x, y); c.scale(s, s)
    # Haut-Fläche
    rrect(c, -420, -300, 840, 640, 120); c.set_source(_lin(c, 0, -300, 0, 340, SKIN)); c.fill_preserve(); stroke(c, OUT, 8)
    # Nase rechts unten (Inneres = rechts)
    c.move_to(330, -60); c.curve_to(350, 80, 380, 220, 300, 300); c.curve_to(360, 320, 420, 300, 420, 260)
    stroke(c, "#c98a6a", 10)
    c.restore()
    eye(c, x, y, s * 1.0, t, open_=1.0 - 0.15 * dry, iris="#3f7fbf")
    c.save(); c.translate(x, y); c.scale(s, s)
    # Tränenfilm (glänzende Schicht) bzw. trockene Risse
    if film > 0.01:
        c.save(); c.scale(1, 0.6); c.arc(0, 0, 232, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(0.6, 0.9, 1.0, 0.28 * film); c.fill()
    if dry > 0.01:
        rnd = random.Random(7)
        for i in range(9):
            a = rnd.uniform(0, 2 * math.pi); r0 = rnd.uniform(130, 180)
            c.move_to(r0 * math.cos(a), r0 * math.sin(a) * 0.6)
            for j in range(3):
                r0 += 18; a += rnd.uniform(-0.15, 0.15)
                c.line_to(r0 * math.cos(a), r0 * math.sin(a) * 0.6)
            c.set_source_rgba(0.85, 0.2, 0.25, 0.7 * dry); c.set_line_width(5); c.stroke()
    # Tränendrüse oben außen (links)
    gx, gy = -230, -210
    pulse = 1 + 0.1 * gland * math.sin(t * 10)
    c.save(); c.translate(gx, gy); c.scale(pulse, pulse)
    c.save(); c.scale(1.4, 0.8); c.arc(0, 0, 60, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(*hexc("#ff9ec2", 0.25 + 0.75 * max(gland, 0.3 if label else 0))); c.fill_preserve(); stroke(c, OUT, 6)
    c.restore()
    if gland > 0.01:
        for k in range(3):
            c.arc(gx, gy, 90 + k * 30 + 20 * math.sin(t * 8), 3.6, 5.8); c.set_source_rgba(1, 0.4, 0.6, gland * (0.6 - k * 0.18)); c.set_line_width(6); c.stroke()
    # Flut: Tropfen von der Drüse über das Auge
    if flood > 0.01:
        rnd = random.Random(11)
        for i in range(int(6 + 18 * flood)):
            ph = (t * 0.9 + rnd.random()) % 1
            px = gx + 40 + ph * 360 + rnd.uniform(-30, 30)
            py = gy + 60 + ph * 240 + rnd.uniform(-20, 20)
            tear_drop(c, px, py, 13, a=flood * math.sin(math.pi * ph))
    # Tränenpünktchen innen + Kanal zur Nase
    px_, py_ = 240, 20
    c.arc(px_, py_, 12, 0, 2 * math.pi); fill(c, "#b0476a")
    if duct > 0.01:
        c.move_to(px_, py_); c.curve_to(300, 40, 320, 140, 330, 300 * min(1, duct * 1.2))
        c.set_line_width(26); c.set_source_rgba(1, 0.75, 0.82, 0.9); c.stroke_preserve()
        c.set_line_width(4); c.set_source_rgba(*hexc(OUT)); c.stroke()
        # fließende Tropfen im Kanal
        for k in range(4):
            ph = (t * 0.8 + k / 4) % 1
            tt = ph
            bx = (1 - tt) ** 3 * px_ + 3 * (1 - tt) ** 2 * tt * 300 + 3 * (1 - tt) * tt ** 2 * 320 + tt ** 3 * 330
            by = (1 - tt) ** 3 * py_ + 3 * (1 - tt) ** 2 * tt * 40 + 3 * (1 - tt) * tt ** 2 * 140 + tt ** 3 * 300
            c.arc(bx, by, 9, 0, 2 * math.pi); c.set_source_rgba(*TEARC, duct); c.fill()
    # Überlaufen über das Unterlid
    if overflow > 0.01:
        rnd = random.Random(5)
        for i in range(5):
            bx = -120 + i * 60
            ln = 300 * overflow
            c.move_to(bx, 140); c.line_to(bx + rnd.uniform(-10, 10), 140 + ln)
            c.set_line_width(16); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*TEARC, 0.7 * overflow); c.stroke()
            ph = (t * 1.3 + i * 0.21) % 1
            tear_drop(c, bx, 160 + ph * ln, 15, a=overflow * (1 - ph))
        # Pfütze am Lidrand
        c.save(); c.translate(0, 140); c.scale(1, 0.25); c.arc(0, 0, 210, 0, math.pi); c.restore()
        c.set_source_rgba(*TEARC, 0.6 * overflow); c.fill()
    c.restore()


def tear_layers(c, x, y, s, t, oil=1.0, mucus=1.0, k=1.0):
    """Querschnitt Tränenfilm: Öl (oben), Wasser, Schleim (unten). oil/mucus 0 = nur Wasser."""
    c.save(); c.translate(x, y); c.scale(s, s)
    layers = [("ÖL", "#ffd43b", oil, 60), ("WASSER", "#7fd3ff", 1.0, 150), ("SCHLEIM", "#c9a7ff", mucus, 60)]
    yy = -135
    for name, col, a, h in layers:
        if a > 0.01:
            wob = 6 * math.sin(t * 2 + yy)
            rrect(c, -300, yy + wob * 0.2, 600, h, 22); c.set_source_rgba(*hexc(col, a * k)); c.fill_preserve(); c.set_source_rgba(*hexc(OUT, a * k)); c.set_line_width(6); c.stroke()
            text(c, name, 0, yy + h / 2, 44 if h < 100 else 56, OUT if col != "#7fd3ff" else "#0b3a5c")
        yy += h + 10
    c.restore()


def glasses_wind(c, x, y, s, t, k=1.0):
    """Sonnenbrille als Schutzschild mit abprallendem Wind."""
    c.save(); c.translate(x, y); c.scale(s, s)
    for sx in (-1, 1):
        rrect(c, sx * 150 - 120, -80, 240, 160, 60); c.set_source(_lin(c, 0, -80, 0, 80, ("#3a3f55", "#0d0f1a"))); c.fill_preserve(); stroke(c, OUT, 10)
        c.move_to(sx * 150 - 80, -50); c.line_to(sx * 150 - 30, -50); c.set_source_rgba(1, 1, 1, 0.5); c.set_line_width(10); c.stroke()
    c.move_to(-30, -20); c.curve_to(-10, -40, 10, -40, 30, -20); stroke(c, OUT, 12)
    c.restore()


# ---------- Zitrone / Erkältung ----------
def lemon(c, x, y, s, t=0.0, face=None, ang=0.0):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.move_to(-210, 0); c.curve_to(-200, -150, 200, -150, 210, 0); c.curve_to(200, 150, -200, 150, -210, 0); c.close_path()
    c.set_source(_rad(-60, -50, 260, ("#fff3a0", "#ffd43b", "#f2a600"))); c.fill_preserve(); stroke(c, OUT, 9)
    for sx in (-1, 1):
        c.move_to(sx * 205, -15); c.curve_to(sx * 250, -10, sx * 250, 10, sx * 205, 15); fill_keep(c, "#ffc21a"); stroke(c, OUT, 7)
    c.move_to(20, -112); c.curve_to(60, -170, 140, -170, 160, -140); c.curve_to(110, -110, 60, -110, 20, -112); fill_keep(c, "#5cc96a"); stroke(c, OUT, 6)
    rnd = random.Random(3)
    for i in range(20):
        a = rnd.uniform(0, 2 * math.pi); r = rnd.uniform(0, 1)
        c.arc(math.cos(a) * 160 * r, math.sin(a) * 90 * r, 4, 0, 2 * math.pi); c.set_source_rgba(0.9, 0.6, 0, 0.35); c.fill()
    if face:
        bl = 0.1 if (t % 3.1) < 0.12 else 1
        for sx in (-1, 1):
            c.save(); c.translate(sx * 60, -20); c.scale(1, bl); c.arc(0, 0, 18, 0, 2 * math.pi); c.restore(); fill(c, INK)
        if face == "happy":
            c.arc(0, 25, 45, 0.2, math.pi - 0.2); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(*hexc(INK)); c.stroke()
        elif face == "sad":
            c.arc(0, 75, 40, math.pi + 0.3, 2 * math.pi - 0.3); c.set_line_width(10); c.set_source_rgba(*hexc(INK)); c.stroke()
        elif face == "sweat":
            c.arc(0, 40, 20, 0, 2 * math.pi); fill(c, INK)
            tear_drop(c, 130, -80 + (t * 60) % 60, 16)
    c.restore()


def lemon_slice(c, x, y, r, ang=0.0):
    c.save(); c.translate(x, y); c.rotate(ang)
    c.arc(0, 0, r, 0, 2 * math.pi); fill_keep(c, "#ffd43b"); stroke(c, OUT, max(3, r * 0.06))
    c.arc(0, 0, r * 0.86, 0, 2 * math.pi); fill(c, "#fff7c2")
    for k in range(8):
        a0 = k * math.pi / 4 + 0.06; a1 = (k + 1) * math.pi / 4 - 0.06
        c.move_to(0, 0); c.arc(0, 0, r * 0.78, a0, a1); c.close_path(); fill(c, "#ffe14d")
    c.restore()


def paprika(c, x, y, s, t=0.0, col=("#ff5a4a", "#b81d1d")):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(0, -150)
    c.curve_to(-120, -170, -190, -90, -170, 30); c.curve_to(-160, 140, -90, 180, -40, 150)
    c.curve_to(-15, 175, 15, 175, 40, 150); c.curve_to(90, 180, 160, 140, 170, 30); c.curve_to(190, -90, 120, -170, 0, -150); c.close_path()
    c.set_source(_rad(-60, -60, 260, (col[0], col[1]))); c.fill_preserve(); stroke(c, OUT, 9)
    c.move_to(-60, -100); c.curve_to(-90, -40, -90, 40, -70, 100); c.set_source_rgba(1, 1, 1, 0.35); c.set_line_width(16); c.stroke()
    c.move_to(-5, -150); c.curve_to(-10, -200, 20, -230, 50, -230); stroke(c, "#2f8f3a", 22)
    c.move_to(-50, -148); c.curve_to(-20, -175, 20, -175, 50, -148); fill_keep(c, "#3fae4a"); stroke(c, OUT, 6)
    c.restore()


def honey_jar(c, x, y, s, t=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -130, -120, 260, 260, 50); c.set_source(_lin(c, 0, -120, 0, 140, ("#ffc93b", "#d97a00"))); c.fill_preserve(); stroke(c, OUT, 9)
    rrect(c, -110, -170, 220, 60, 18); fill_keep(c, "#c0392b"); stroke(c, OUT, 7)
    rrect(c, -80, -40, 160, 90, 16); fill_keep(c, "#fff1d6"); stroke(c, OUT, 5)
    text(c, "HONIG", 0, 5, 40, OUT)
    c.move_to(-90, -100); c.line_to(-90, 100); c.set_source_rgba(1, 1, 1, 0.35); c.set_line_width(14); c.stroke()
    c.restore()


def kettle(c, x, y, s, t=0.0, boil=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-150, 160); c.line_to(-130, -100); c.curve_to(-120, -170, 120, -170, 130, -100); c.line_to(150, 160); c.close_path()
    c.set_source(_lin(c, -150, 0, 150, 0, ("#e9eef5", "#8a97ab"))); c.fill_preserve(); stroke(c, OUT, 9)
    c.move_to(-140, -40); c.curve_to(-230, -60, -240, -150, -200, -190); c.set_line_width(28); c.set_source_rgba(*hexc(OUT)); c.stroke()
    c.move_to(130, -20); c.line_to(230, -110); c.line_to(250, -90); c.line_to(150, 40); c.close_path(); fill_keep(c, "#c9d3e0"); stroke(c, OUT, 8)
    rrect(c, -50, -185, 100, 40, 14); fill_keep(c, OUT); stroke(c, OUT, 2)
    rrect(c, -170, 160, 340, 40, 12); fill_keep(c, "#3a3f4a"); stroke(c, OUT, 6)
    c.arc(-90, 120, 12, 0, 2 * math.pi); c.set_source_rgba(1, 0.3, 0.2, 0.6 + 0.4 * boil * (0.5 + 0.5 * math.sin(t * 6))); c.fill()
    if boil > 0.01:
        for k in range(6):
            ph = (t * 0.9 + k / 6) % 1
            c.arc(250 + ph * 120 + 20 * math.sin(ph * 9 + k), -110 - ph * 260, 22 + ph * 50, 0, 2 * math.pi)
            c.set_source_rgba(1, 1, 1, 0.55 * boil * (1 - ph)); c.fill()
    c.restore()


def blanket_person(c, x, y, s, t, mood="sick"):
    """Verschnupfte Person in Decke (Kopf + Deckenhügel). (x,y) = Kopfmitte."""
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-300, 600); c.curve_to(-310, 250, -230, 90, 0, 80); c.curve_to(230, 90, 310, 250, 300, 600); c.close_path()
    c.set_source(_lin(c, 0, 80, 0, 600, ("#8fd3ff", "#3a6fd6"))); c.fill_preserve(); stroke(c, OUT, 9)
    for k in range(4):
        c.move_to(-280 + k * 30, 300 + k * 80); c.line_to(280 - k * 30, 300 + k * 80); c.set_source_rgba(1, 1, 1, 0.3); c.set_line_width(12); c.stroke()
    c.arc(0, -60, 170, 0, 2 * math.pi); c.set_source(_lin(c, 0, -230, 0, 110, SKIN)); c.fill_preserve(); stroke(c, OUT, 9)
    c.arc(0, -90, 175, math.pi * 1.05, math.pi * 1.95); c.line_to(140, -150); c.curve_to(60, -200, -60, -200, -150, -150); c.close_path(); fill(c, "#6b3f1f")
    bl = 0.1 if (t % 2.9) < 0.12 else 1
    for sx in (-1, 1):
        if mood == "sick":
            c.move_to(sx * 60 - 25, -70); c.curve_to(sx * 60 - 10, -55 * bl - 30, sx * 60 + 10, -55 * bl - 30, sx * 60 + 25, -70); stroke(c, INK, 8)
        else:
            c.save(); c.translate(sx * 60, -70); c.scale(1, bl); c.arc(0, 0, 16, 0, 2 * math.pi); c.restore(); fill(c, INK)
    c.arc(0, -10, 30, 0, 2 * math.pi); fill_keep(c, "#ff7b7b" if mood == "sick" else "#f2a98a"); stroke(c, OUT, 5)
    if mood == "sick":
        c.move_to(-35, 50); c.curve_to(-10, 35, 10, 35, 35, 50); stroke(c, INK, 8)
        c.move_to(-30, 15); c.curve_to(-35, 35 + 15 * math.sin(t * 2), -25, 45, -20, 40); c.set_source_rgba(*TEARC, 0.8); c.set_line_width(10); c.stroke()
    else:
        c.arc(0, 30, 40, 0.2, math.pi - 0.2); stroke(c, INK, 8)
    c.restore()


# ---------- Küche / Fettbrand ----------
def stove(c, x, y, s, t=0.0, on=1.0, knob_off=0.0):
    """Herdplatte von vorn/oben; (x,y) = Plattenmitte. knob_off: Drehknopf auf AUS (0..1)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -460, -40, 920, 420, 30); c.set_source(_lin(c, 0, -40, 0, 380, ("#e6e9ef", "#a7aebb"))); c.fill_preserve(); stroke(c, OUT, 9)
    rrect(c, -460, -60, 920, 70, 20); fill_keep(c, "#2b2f3a"); stroke(c, OUT, 7)
    c.save(); c.scale(1, 0.18); c.arc(0, -120, 230, 0, 2 * math.pi); c.restore()
    glow = on * (0.6 + 0.4 * math.sin(t * 3))
    c.set_source_rgba(1, 0.25 + 0.2 * (1 - on), 0.1, 0.35 + 0.6 * glow if on > 0.01 else 0.0); c.fill()
    for k, kx in enumerate((-300, -100, 100, 300)):
        c.arc(kx, 200, 55, 0, 2 * math.pi); fill_keep(c, WHITE); stroke(c, OUT, 7)
        ang = -0.9 if k != 1 else (-0.9 + 0.9 * knob_off) if True else 0
        if k == 1:
            ang = -0.9 * (1 - knob_off) - math.pi / 2 * 0 + 0.0
        c.save(); c.translate(kx, 200); c.rotate(ang if k == 1 else -0.9)
        rrect(c, -12, -50, 24, 60, 10); fill(c, OUT); c.restore()
    if knob_off > 0.01:
        text(c, "AUS", -100, 300, 40, GREEN if knob_off > 0.9 else OUT)
    c.restore()


def pan(c, x, y, s, t=0.0, oil=1.0, flame=0.0, smoke=0.0, lid=0.0, lid_lift=0.0, handle_dir=1):
    """Bratpfanne auf (x,y) (Bodenmitte), mit Öl, Flammen (flame 0..1), Rauch, Deckel (lid 0..1 = sichtbar/aufgesetzt)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    # Griff
    c.move_to(handle_dir * 250, -60); c.line_to(handle_dir * 560, -100); stroke(c, OUT, 46)
    c.move_to(handle_dir * 250, -60); c.line_to(handle_dir * 560, -100); stroke(c, "#3a2a1a", 30)
    # Pfanne
    c.move_to(-270, -90); c.line_to(-220, 0); c.curve_to(-200, 30, 200, 30, 220, 0); c.line_to(270, -90); c.close_path()
    c.set_source(_lin(c, 0, -90, 0, 30, ("#4a4f5c", "#15171d"))); c.fill_preserve(); stroke(c, OUT, 9)
    c.save(); c.translate(0, -90); c.scale(1, 0.2); c.arc(0, 0, 270, 0, 2 * math.pi); c.restore(); fill_keep(c, "#2b2f3a"); stroke(c, OUT, 8)
    if oil > 0.01:
        c.save(); c.translate(0, -88); c.scale(1, 0.17); c.arc(0, 0, 240, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(*hexc("#f2b230", oil)); c.fill()
        for k in range(5):
            bx = -160 + k * 80 + 10 * math.sin(t * 4 + k)
            c.arc(bx, -88 + 6 * math.sin(t * 7 + k), 8, 0, 2 * math.pi); c.set_source_rgba(1, 0.95, 0.6, 0.7 * oil); c.fill()
    if smoke > 0.01:
        for k in range(7):
            ph = (t * 0.5 + k / 7) % 1
            c.arc(-120 + k * 40 + 60 * math.sin(ph * 5 + k), -150 - ph * 600, 40 + ph * 90, 0, 2 * math.pi)
            c.set_source_rgba(0.55, 0.55, 0.6, 0.45 * smoke * (1 - ph)); c.fill()
    if flame > 0.01 and lid < 0.98:
        fh = flame * (1 - lid)
        for k, (col, sc_) in enumerate((("#ff3b1f", 1.0), ("#ff8a1f", 0.75), ("#ffd43b", 0.48))):
            for j in range(5):
                fx = -200 + j * 100
                f = 1 + 0.15 * math.sin(t * 11 + j * 1.7 + k)
                hgt = (220 + 90 * math.sin(t * 6 + j * 2.1)) * sc_ * fh * f
                wdt = 90 * sc_
                c.move_to(fx - wdt, -90); c.curve_to(fx - wdt, -90 - hgt * 0.6, fx - wdt * 0.2, -90 - hgt * 0.7, fx + 10 * math.sin(t * 9 + j), -90 - hgt)
                c.curve_to(fx + wdt * 0.3, -90 - hgt * 0.6, fx + wdt, -90 - hgt * 0.5, fx + wdt, -90); c.close_path(); fill(c, col)
    if lid > 0.01:
        ly = -100 - 400 * (1 - lid) - 80 * lid_lift
        c.save(); c.translate(0, ly)
        c.move_to(-285, 0); c.curve_to(-260, -120, 260, -120, 285, 0); c.close_path()
        c.set_source(_lin(c, 0, -110, 0, 0, ("#dfe5ee", "#8a97ab"))); c.fill_preserve(); stroke(c, OUT, 9)
        rrect(c, -50, -125, 100, 40, 16); fill_keep(c, OUT); stroke(c, OUT, 2)
        c.move_to(-200, -40); c.curve_to(-150, -80, -60, -90, 0, -92); c.set_source_rgba(1, 1, 1, 0.6); c.set_line_width(10); c.stroke()
        c.restore()
    c.restore()


def water_glass(c, x, y, s, tilt=0.0, fill_lvl=0.7, pour=0.0, t=0.0):
    """Wasserglas, (x,y) = Mitte. tilt in rad; pour: Wasserstrahl nach unten (0..1)."""
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s, s)
    c.move_to(-110, -170); c.line_to(110, -170); c.line_to(85, 170); c.line_to(-85, 170); c.close_path()
    c.set_source_rgba(0.85, 0.95, 1.0, 0.35); c.fill_preserve(); stroke(c, OUT, 8)
    if fill_lvl > 0.01:
        ytop = 170 - 340 * fill_lvl
        c.save(); c.rotate(-tilt)
        c.restore()
        wx = 110 - (110 - 85) * (ytop + 170) / 340
        c.move_to(-wx, ytop); c.line_to(wx, ytop); c.line_to(85, 170); c.line_to(-85, 170); c.close_path()
        c.set_source_rgba(0.3, 0.7, 1.0, 0.7); c.fill()
    c.move_to(-75, -140); c.line_to(-60, 140); c.set_source_rgba(1, 1, 1, 0.6); c.set_line_width(12); c.stroke()
    c.restore()
    if pour > 0.01:
        c.save(); c.translate(x, y); c.scale(s, s)
        c.move_to(110 * math.cos(tilt) + 170 * math.sin(tilt), -170 * math.cos(tilt) + 110 * math.sin(tilt))
        c.rel_curve_to(60, 20, 70, 200 * pour, 60, 420 * pour)
        c.set_line_width(36); c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_source_rgba(0.3, 0.7, 1.0, 0.85); c.stroke()
        c.restore()


def steam_burst(c, x, y, s, k, t=0.0, seed=4):
    """Explodierende Dampfwolke ab (x,y); k = Ausdehnung 0..1."""
    if k <= 0.01: return
    rnd = random.Random(seed)
    c.save(); c.translate(x, y); c.scale(s, s)
    for i in range(26):
        a = rnd.uniform(-math.pi, 0) if i % 3 else rnd.uniform(-math.pi * 0.9, -math.pi * 0.1)
        d = rnd.uniform(0.3, 1.0) * 520 * k
        r = rnd.uniform(50, 120) * (0.4 + k)
        c.arc(math.cos(a) * d * 0.9, math.sin(a) * d * 1.2, r, 0, 2 * math.pi)
        c.set_source_rgba(1, 1, 1, 0.75 * (1 - 0.5 * k)); c.fill()
    c.restore()


def fireball(c, x, y, s, k, t=0.0, seed=8):
    """Stichflamme / Fettexplosion: großer Feuerpilz nach oben; k = 0..1."""
    if k <= 0.01: return
    rnd = random.Random(seed)
    c.save(); c.translate(x, y); c.scale(s, s)
    hgt = 1100 * k
    for layer, (col, sc_) in enumerate((("#ff2a14", 1.0), ("#ff7a1a", 0.78), ("#ffc23b", 0.55), ("#fff3b0", 0.3))):
        for i in range(14):
            ph = i / 13
            yy = -ph * hgt
            r = (120 + 260 * math.sin(math.pi * min(1, ph * 1.1)) + 40 * math.sin(t * 9 + i)) * sc_ * (0.5 + 0.5 * k)
            xx = rnd.uniform(-60, 60) * k + 30 * math.sin(t * 7 + i + layer)
            c.arc(xx, yy, r, 0, 2 * math.pi); fill(c, col)
    # Funken / Fetttropfen
    for i in range(30):
        a = rnd.uniform(-math.pi * 0.95, -math.pi * 0.05); d = rnd.uniform(300, 800) * k
        c.arc(math.cos(a) * d, math.sin(a) * d * 1.1, rnd.uniform(8, 18), 0, 2 * math.pi); fill(c, "#ffd43b")
    c.restore()


def extinguisher(c, x, y, s, t=0.0, label="F", spray=0.0):
    """Feuerlöscher mit großem Brandklassen-Buchstaben; (x,y) = Mitte."""
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -110, -230, 220, 480, 90); c.set_source(_lin(c, -110, 0, 110, 0, ("#ff5a4a", "#a8141a"))); c.fill_preserve(); stroke(c, OUT, 9)
    rrect(c, -40, -300, 80, 80, 14); fill_keep(c, "#2b2f3a"); stroke(c, OUT, 6)
    c.move_to(40, -270); c.line_to(150, -300); c.line_to(160, -270); c.line_to(40, -240); fill_keep(c, "#2b2f3a"); stroke(c, OUT, 6)
    c.move_to(-40, -260); c.curve_to(-170, -260, -200, -60, -160, 80); stroke(c, OUT, 22)
    rrect(c, -80, -110, 160, 200, 20); fill_keep(c, WHITE); stroke(c, OUT, 6)
    c.save(); c.translate(0, -10)
    rrect(c, -55, -70, 110, 140, 16); fill_keep(c, "#2b2f3a"); stroke(c, OUT, 4)
    text(c, label, 0, 2, 110, YEL)
    c.restore()
    c.move_to(-70, -200); c.line_to(-70, 200); c.set_source_rgba(1, 1, 1, 0.3); c.set_line_width(18); c.stroke()
    c.restore()
    if spray > 0.01:
        c.save(); c.translate(x, y); c.scale(s, s)
        for i in range(16):
            ph = (t * 1.5 + i / 16) % 1
            c.arc(-160 - ph * 380 * spray, 90 + ph * 120 + 40 * math.sin(i * 2.3), 20 + 50 * ph, 0, 2 * math.pi)
            c.set_source_rgba(1, 1, 1, 0.6 * spray * (1 - ph)); c.fill()
        c.restore()


def flour_bag(c, x, y, s, t=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-140, 200); c.line_to(-150, -150); c.line_to(-120, -200); c.line_to(120, -200); c.line_to(150, -150); c.line_to(140, 200); c.close_path()
    c.set_source(_lin(c, 0, -200, 0, 200, ("#fffaf0", "#e6d6b8"))); c.fill_preserve(); stroke(c, OUT, 8)
    c.move_to(-120, -200); c.line_to(-100, -160); c.line_to(-60, -200); c.line_to(-20, -160); c.line_to(20, -200); c.line_to(60, -160); c.line_to(100, -200); stroke(c, OUT, 5)
    text(c, "MEHL", 0, 30, 70, "#8a5a2a")
    c.restore()


def sink(c, x, y, s, t=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -260, -40, 520, 220, 30); c.set_source(_lin(c, 0, -40, 0, 180, ("#e9eef5", "#8a97ab"))); c.fill_preserve(); stroke(c, OUT, 9)
    rrect(c, -220, -10, 440, 140, 24); fill_keep(c, "#6b7689"); stroke(c, OUT, 6)
    c.move_to(150, -40); c.line_to(150, -200); c.curve_to(150, -260, 40, -260, 40, -200); c.line_to(40, -160); stroke(c, OUT, 30)
    c.move_to(150, -40); c.line_to(150, -200); c.curve_to(150, -260, 40, -260, 40, -200); c.line_to(40, -160); stroke(c, "#c9d3e0", 18)
    c.restore()


def fondue_pot(c, x, y, s, t=0.0, flame=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    # Rechaud
    c.move_to(-160, 220); c.line_to(-120, 60); c.line_to(120, 60); c.line_to(160, 220); stroke(c, OUT, 14)
    if flame > 0.01:
        for k, (col, sc_) in enumerate((("#4dabf7", 1.0), ("#ffd43b", 0.5))):
            c.save(); c.translate(0, 190); c.scale(sc_, sc_ * (1 + 0.15 * math.sin(t * 9)))
            c.move_to(-40, 0); c.curve_to(-40, -60, -5, -80, 0, -110); c.curve_to(5, -80, 40, -60, 40, 0); c.close_path(); c.restore(); fill(c, col)
    # Topf
    c.move_to(-200, -150); c.line_to(200, -150); c.curve_to(200, 40, 150, 70, 0, 70); c.curve_to(-150, 70, -200, 40, -200, -150); c.close_path()
    c.set_source(_lin(c, -200, 0, 200, 0, ("#ff6b5a", "#a81f2c"))); c.fill_preserve(); stroke(c, OUT, 9)
    c.save(); c.translate(0, -150); c.scale(1, 0.2); c.arc(0, 0, 200, 0, 2 * math.pi); c.restore(); fill_keep(c, "#f2b230"); stroke(c, OUT, 7)
    # Gabeln
    for k, ang in enumerate((-0.5, -0.15, 0.25, 0.55)):
        c.save(); c.translate(0, -160); c.rotate(ang)
        c.move_to(0, 0); c.line_to(0, -330); stroke(c, "#c9d3e0", 10)
        c.arc(0, -340, 16, 0, 2 * math.pi); fill(c, ["#ff4d6d", "#4dabf7", "#2fd27a", "#ffd43b"][k])
        c.restore()
    c.restore()
