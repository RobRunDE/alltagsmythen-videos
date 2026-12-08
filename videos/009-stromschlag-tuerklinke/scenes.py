import sys, os, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from anim import *
from props import hand, ORANGE, MINT, SKY
from props2 import door, spark, bolt, shoe, electron, radiator, car, hygrometer, ELECTRIC, NIGHT_BLUE
from objects import big_x, snowflakes
from body import person
from sceneutil import Timing, bump

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; rel = TM.rel; END = TM.end; ST = TM.st; SEGS = TM.segs
KEYS = {"STROMSCHLAG", "ZACK", "WINTER", "SCHUHEN", "ELEKTRONEN", "AUF", "GUMMISOHLEN", "ISOLIEREN", "HÄNGEN", "FEUCHTE",
        "TROCKEN", "SCHLECHT", "VERRÜCKT", "ZEHNTAUSEND", "VOLT", "BLITZ", "GEFÄHRLICH", "HEIZKÖRPER", "BLECH", "MARKIER"}
YELLOWBG = ("#ffe27a", "#f0a91a")
CARPET = ("#c0587e", "#5c1838")
DARK = ("#141a33", "#05070f")


def reach_hand(c, x, y, s, t, ang=-math.pi / 2):
    c.save(); c.translate(x, y); c.rotate(ang); hand(c, 0, 0, s, t, point=True); c.restore()


def floor(c, y, col="#7a4a8c"):
    c.rectangle(0, y, W, H - y); fill(c, col)
    for k in range(0, W, 60):
        c.move_to(k, y + 10); c.line_to(k + 30, y + 40); stroke(c, (1, 1, 1, .08), 6)


def hook(c, u, d, t):
    tz = rel("zack", "hook"); ts = rel("stromschlag", "hook")
    shake = 14 * math.sin(u * 70) * bump(u, tz - 0.05, tz, tz + 0.5)
    c.save(); c.translate(shake, 0)
    sc = 0.95 + 0.05 * ease_out(u / 0.4)
    c.save(); c.translate(W / 2, 560); c.scale(sc, sc)
    text(c, "AUTSCH!", 0, -70, 140, YEL, outline=INK, ow=20)
    text(c, "WARUM DER SCHLAG?", 0, 70, 76, WHITE, outline=INK, ow=16)
    c.restore()
    door(c, 430, 1200, 0.55, handle_glow=bump(u, tz - 0.1, tz + 0.1, tz + 1.2))
    p = ease_in_out(prog(u, 0.6, max(0.3, tz - 0.7)))
    hx = 1000 - 280 * p
    reach_hand(c, hx, 1200, 0.85, t)
    if u > tz - 0.05:
        spark(c, 560 + 90, 1200, 170, t, a=bump(u, tz - 0.05, tz + 0.05, tz + 1.4), seed=2)
        bolt(c, 830, 930, 1.1, a=pop(u, tz))
        bolt(c, 300, 820, 0.8, a=pop(u, tz + 0.1))
    c.restore()
    flash = bump(u, tz - 0.03, tz, tz + 0.25)
    if flash > 0: c.rectangle(0, 0, W, H); fill(c, (1, 1, 1, 0.55 * flash))
    if u > ts - 0.1:
        chip(c, "KLEINER STROMSCHLAG", W / 2, 1720, 56, bg=YEL, scale=pop(u, ts - 0.1))


def loop(c, u, d, t):
    snowflakes(c, t, n=45)
    tw = rel("winter", "loop"); tsch = rel("schuhen", "loop")
    a = 1 - ease_out(prog(u, tsch - 0.6, 0.35))
    if a > 0.02:
        calendar(c, W / 2, 1020, 230 * a, "DEZ", "WINTER", top_col="#3d7bd9", scale=pop(u, 0.0))
        chip(c, "NUR IM WINTER?", W / 2, 1480, 64, bg=WHITE, scale=pop(u, tw - 0.2) * a)
    b = pop(u, tsch - 0.4)
    if b > 0.01:
        c.save(); c.translate(W / 2, 1150); c.scale(b, b)
        shoe(c, 0, 120, 1.4)
        c.restore()
        for i in range(3):
            text(c, "?", 280 + i * 260, 780 + 25 * math.sin(t * 4 + i), 110, YEL, outline=INK, ow=12)
        chip(c, "DIE SCHUHE?!", W / 2, 1520, 64, bg=YEL, scale=b)


def reibung(c, u, d, t):
    tsch = rel("schritt", "reibung"); te = rel("elektronen", "reibung"); tk = rel("körper", "reibung")
    split = tk - 0.5
    if u < split:
        floor(c, 1300, "#b44b74")
        for k in range(0, W, 40):
            c.move_to(k, 1300); c.line_to(k + 10, 1280); stroke(c, "#d97aa0", 6)
        x = W / 2 + 260 * math.sin((u - tsch) * 3.2) if u > tsch else W / 2
        shoe(c, x, 1300, 1.3, lift=12 * abs(math.sin(u * 6.4)))
        rng = random.Random(4)
        n = int(10 * ease_out(prog(u, te - 1.2, 1.4)))
        for i in range(n):
            ph = ((u * 0.9) + i * 0.13) % 1
            ex = x - 220 + rng.random() * 440; ey = 1320 - ph * 200
            electron(c, ex, ey, 22, a=1 - ph * 0.4)
        chip(c, "REIBUNG", W / 2, 760, 70, bg=WHITE, scale=pop(u, 0.1))
        if u > te - 0.3:
            electron(c, W / 2 - 230, 990, 46, a=pop(u, te - 0.3))
            chip(c, "ELEKTRONEN", W / 2 + 70, 990, 56, bg=YEL, scale=pop(u, te - 0.2))
    else:
        uu = u - split
        floor(c, 1660, "#b44b74")
        person(c, W / 2, 1300, 0.55, t, kind="man", mood="happy", shirt=("#ffb347", "#d1531f"))
        n = int(14 * ease_out(prog(uu, 0, 1.2)))
        for i in range(n):
            ang = i * 2 * math.pi / 14 + t * 0.9
            ex = W / 2 + 330 * math.cos(ang); ey = 1180 + 470 * math.sin(ang)
            electron(c, ex, ey, 26)
        chip(c, "AUFGELADEN!", W / 2, 640, 72, bg=YEL, icon=icon_warn, scale=pop(uu, 0.1))


def gummi(c, u, d, t):
    tg = rel("gummisohlen", "gummi"); ta = rel("abfließen", "gummi"); th = rel("hängen", "gummi")
    floor(c, 1450, "#5b4a8c")
    shoe(c, W / 2, 1450, 1.6, sole="#2b2b2b", label="GUMMI")
    chip(c, "ISOLIERT", W / 2, 700, 76, bg=WHITE, scale=pop(u, tg + 0.3))
    # Elektronen wollen in den Boden – prallen ab
    for i in range(6):
        ph = ((u * 0.8) + i / 6) % 1
        ex = W / 2 - 250 + i * 100
        yy = 1000 + 380 * (1 - abs(1 - 2 * ph))
        electron(c, ex, yy, 26)
    if u > ta - 0.3:
        big_x(c, W / 2, 1600, 70, a=min(1, (u - ta + 0.3) * 3))
        text(c, "BODEN", W / 2, 1760, 54, WHITE, outline=INK, ow=10)
    if u > th - 0.4:
        chip(c, "BLEIBT AN DIR HÄNGEN", W / 2, 880, 54, bg=YEL, scale=pop(u, th - 0.4))


def luft(c, u, d, t):
    tf = rel("feuchte", "luft"); th = rel("heizungsluft", "luft"); ts = rel("schlecht", "luft")
    dry = ease_in_out(prog(u, th - 0.3, 0.9))
    val = 0.85 - 0.7 * dry
    hygrometer(c, W / 2, 900, 230, val, "LUFT", scale=pop(u, 0.0))
    text(c, "FEUCHT", W / 2 + 280, 600, 60, (0.6, 0.9, 1, 1 - dry * 0.7), outline=INK, ow=10)
    text(c, "TROCKEN", W / 2 - 280, 600, 60, (1, 0.7, 0.4, 0.3 + 0.7 * dry), outline=INK, ow=10)
    if dry < 0.99:
        # Wassertröpfchen holen Elektronen ab
        rng = random.Random(7)
        for i in range(9):
            ph = ((u * 0.5) + i / 9) % 1
            x = 120 + rng.random() * 840; y = 1700 - ph * 520
            drop(c, x, y, 18, col=(0.55, 0.85, 1, (1 - dry) * (1 - ph)))
            electron(c, x + 30, y + 10, 14, a=(1 - dry) * (1 - ph))
        chip(c, "NIMMT LADUNG MIT", W / 2, 1290, 56, bg=WHITE, scale=pop(u, tf + 0.6) * (1 - dry))
    if dry > 0.01:
        radiator(c, W / 2, 1540, 0.75 * dry, warm=dry, t=t)
        chip(c, "HEIZUNGSLUFT = TROCKEN", W / 2, 1290, 54, bg=(1, 0.62, 0.25, 1), scale=pop(u, th) * dry)
    if u > ts - 0.3:
        chip(c, "LEITET SCHLECHT", W / 2, 1800, 62, bg=RED, fg=WHITE, icon=icon_x, scale=pop(u, ts - 0.3))


def loop2(c, u, d, t):
    tsp = rel("spannung", "loop2")
    for i in range(6):
        a = t * 1.3 + i * 1.05
        bolt(c, W / 2 + 340 * math.cos(a), 1150 + 300 * math.sin(a), 0.7, a=0.9)
    s = max(0.001, pop(u, tsp - 0.3) * (1 + 0.05 * math.sin(t * 6)))
    c.save(); c.translate(W / 2, 1150); c.scale(s, s)
    text(c, "? VOLT", 0, 0, 190, YEL, outline=INK, ow=24); c.restore()
    chip(c, "WIE VIEL SPANNUNG?", W / 2, 1640, 60, bg=WHITE, scale=pop(u, 0.15))


def volt(c, u, d, t):
    tz = rel("zehntausend", "volt"); tb = rel("dunkeln", "volt"); tg = rel("gefährlich", "volt")
    if u < tb - 0.4:
        p = ease_out(prog(u, 0.0, max(0.5, tz + 0.6)))
        n = int(round(p * 10000 / 100) * 100)
        text(c, f"{n:,}".replace(",", ".") + " V", W / 2, 1000, 150, YEL, outline=INK, ow=20)
        if u > tz:
            text(c, "UND MEHR!", W / 2, 1180, 80, WHITE, outline=INK, ow=14)
        for i in range(10):
            rrect(c, 160 + i * 78, 1550 - 30 * i * p, 60, 30 * i * p + 20, 10); fill(c, YEL if i < 7 else RED)
        chip(c, "MEHRERE 10.000 VOLT", W / 2, 1780, 56, bg=WHITE, scale=pop(u, tz))
    else:
        uu = u - (tb - 0.4)
        c.rectangle(0, 0, W, H); fill(c, (0.02, 0.02, 0.06, 0.85))
        door(c, 430, 1150, 0.55)
        c.rectangle(0, 0, W, H); fill(c, (0.02, 0.02, 0.06, 0.55))
        reach_hand(c, 780, 1150, 0.85, t)
        fl = 0.5 + 0.5 * math.sin(uu * 9)
        spark(c, 650, 1150, 150, t, a=0.6 + 0.4 * fl, seed=5)
        chip(c, "IM DUNKELN: MINI-BLITZ", W / 2, 640, 54, bg=YEL, scale=pop(uu, 0.1))
        if u > tg - 0.3:
            chip(c, "UNGEFÄHRLICH", W / 2, 1720, 68, bg=GREEN, fg=INK, icon=icon_check, scale=pop(u, tg - 0.3))


def tipps(c, u, d, t):
    th = rel("heizkörper", "tipps"); ta = rel("auto", "tipps"); tb = rel("blech", "tipps"); tbo = rel("boden", "tipps")
    split = ta - 0.9
    chip(c, "TIPP", W / 2, 560, 70, bg=YEL, scale=pop(u, 0.0))
    if u < split:
        radiator(c, W / 2, 1150, 1.0, warm=0.6, t=t)
        p = ease_in_out(prog(u, th - 0.8, 0.8))
        reach_hand(c, W / 2 + 30, 820 - 250 * (1 - p), 0.8, t, ang=math.pi)
        if p > 0.95:
            for i in range(5):
                ph = ((u * 1.2) + i / 5) % 1
                electron(c, W / 2 + 30 + 60 * math.sin(i), 900 + ph * 260, 18, a=1 - ph)
        chip(c, "HEIZKÖRPER ANFASSEN", W / 2, 1560, 60, bg=WHITE, icon=icon_check, scale=pop(u, th - 0.1))
    else:
        uu = u - split
        c.rectangle(0, 1450, W, H - 1450); fill(c, "#3a3f55")
        for k in range(0, W, 160):
            rrect(c, k + 20, 1520, 90, 16, 8); fill(c, (1, 1, 1, .5))
        car(c, W / 2, 1450, 1.15, t=0)
        pb = ease_out(prog(u, tb - 0.6, 0.5))
        reach_hand(c, 1010 - 120 * pb, 1260, 0.7, t)
        if u > tb:
            c.arc(880, 1260, 30 + 20 * math.sin(t * 8), 0, 2 * math.pi); fill(c, (0.5, 0.9, 1, 0.5))
        c.save(); c.translate(W / 2, 760)
        chip(c, "1. BLECH ANFASSEN", 0, 0, 56, bg=GREEN, icon=icon_check, scale=pop(u, tb - 0.2))
        chip(c, "2. AUF DEN BODEN", 0, 120, 56, bg=WHITE, scale=pop(u, tbo - 0.2))
        c.restore()


def cta(c, u, d, t):
    tm = rel("markier", "cta")
    person(c, W / 2, 1280, 0.6, t, kind="woman", mood="shock", shirt=("#7be3b0", "#167a5a"))
    spark(c, W / 2 + 250, 1080, 110, t, a=0.5 + 0.5 * abs(math.sin(t * 5)), seed=9)
    for i in range(10):
        ang = i * 0.628 + t * 1.2
        electron(c, W / 2 + 300 * math.cos(ang), 980 + 380 * math.sin(ang), 20)
    pulse = 1 + 0.05 * math.sin(max(0, u - tm) * 7)
    chip(c, "MARKIER DIE PERSON!", W / 2, 1800, 62, bg=YEL, scale=pop(u, tm - 0.15) * pulse)
    chip(c, "WEN ERWISCHT'S STÄNDIG?", W / 2, 620, 52, bg=WHITE, scale=pop(u, 0.1))


FN = {"hook": (hook, ELECTRIC), "loop": (loop, NIGHT_BLUE), "reibung": (reibung, CARPET), "gummi": (gummi, ORANGE),
      "luft": (luft, SKY), "loop2": (loop2, DARK), "volt": (volt, YELLOWBG), "tipps": (tipps, MINT), "cta": (cta, ELECTRIC)}


def sfx_events():
    ev = TM.whooshes()
    ev += [(TM.at("zack", "hook") - 0.05, "zap"), (TM.at("stromschlag", "hook") - 0.1, "pop_1"),
           (TM.at("winter", "loop") - 0.2, "wind"), (TM.at("schuhen", "loop") - 0.3, "boing"),
           (TM.at("schritt", "reibung"), "footsteps"), (TM.at("elektronen", "reibung") - 0.2, "sparkle"),
           (TM.at("abfließen", "gummi") - 0.1, "buzzer_falsch"), (TM.at("spannung", "loop2") - 0.4, "riser"),
           (TM.at("volt", "volt") - 0.1, "impact"), (TM.at("blitz", "volt") - 0.2, "zap"),
           (TM.at("gefährlich", "volt"), "ding_richtig"), (TM.at("markier", "cta") - 0.1, "pop_1")]
    return ev


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "video_noaudio.mp4")
    render(TM.scene_list(FN), WORDS, KEYS, TM.end, out, xfade=0.2)
