import sys, os, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from anim import *
from props import magnifier, ORANGE, SKY
from props2 import (virus, nose_closeup, hair_dryer, hygrometer, radiator, water_drips, wet_hair,
                    PETROL, ICE, OUT)
from objects import big_x, snowflakes
from body import person
from sceneutil import Timing, bump

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; rel = TM.rel; END = TM.end; ST = TM.st; SEGS = TM.segs
KEYS = {"STIMMT", "NASSEN", "HAAREN", "ERKÄLTET", "KÄLTE", "ALLEIN", "KRANK", "NEIN", "VIREN", "VIRUS", "BLUTGEFÄSSE", "NASE",
        "NASENSCHLEIMHAUT", "ERKÄLTUNGSVIREN", "SCHWÄCHER", "SPANNEND", "GEMESSEN", "VIRENABWEHR", "HEIZUNGSLUFT",
        "SCHLEIMHÄUTE", "JEIN", "FÖHN", "KOMMENTARE", "LEICHTER"}
DARK = ("#1d2440", "#070a16")
JEIN = "#ff9f1a"


def thermometer(c, x, y, s, frac, col=RED):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -34, -260, 68, 330, 34); fill_keep(c, WHITE); stroke(c, OUT, 8)
    c.arc(0, 110, 62, 0, 2 * math.pi); fill_keep(c, col); stroke(c, OUT, 8)
    h = 300 * max(0, min(1, frac))
    rrect(c, -16, 80 - h, 32, h + 30, 16); fill(c, col)
    for k in range(6):
        c.move_to(34, -220 + k * 50); c.line_to(10, -220 + k * 50); stroke(c, OUT, 5)
    c.restore()


def shivering_person(c, x, y, s, t, shake=1.0, wet=1.0, mood="worried"):
    dx = 5 * shake * math.sin(t * 40)
    person(c, x + dx, y, s, t, kind="man", mood=mood, shirt=("#5b7fc9", "#1b2c5c"))
    hy = y - 560 * s + 4 * math.sin(t * 2.2 + 1) * s
    wet_hair(c, x + dx, hy, s, a=wet)
    water_drips(c, x + dx, hy + 80 * s, 260 * s, t, a=wet)


def hook(c, u, d, t):
    snowflakes(c, t, n=40)
    sc = 0.95 + 0.05 * ease_out(u / 0.4)
    c.save(); c.translate(W / 2, 560); c.scale(sc, sc)
    text(c, "NASSE HAARE", 0, -65, 120, YEL, outline=INK, ow=20)
    text(c, "= ERKÄLTET?", 0, 70, 104, WHITE, outline=INK, ow=18)
    c.restore()
    shivering_person(c, W / 2, 1330, 0.62, t)
    te = rel("erkältet", "hook")
    if u > te - 0.2:
        thermometer(c, 860, 1250, 0.7, 0.9 * ease_out(prog(u, te - 0.2, 0.6)), col=RED)


def loop(c, u, d, t):
    snowflakes(c, t, n=60, seed=8)
    tk = rel("kälte", "loop"); tkr = rel("krank", "loop")
    gum_ball(c, W / 2 + 6 * math.sin(t * 38), 1150, 230, t, face="shock", col="#7fd3ff", col_d="#2a6fd6")
    for i in range(3):  # Zittern-Linien
        c.move_to(W / 2 - 300 - i * 30, 1050 + i * 70); c.rel_line_to(-40, 20); stroke(c, WHITE, 8)
        c.move_to(W / 2 + 300 + i * 30, 1050 + i * 70); c.rel_line_to(40, 20); stroke(c, WHITE, 8)
    chip(c, "KÄLTE ALLEIN?", W / 2, 740, 70, bg=WHITE, scale=pop(u, tk - 0.2))
    chip(c, "= KRANK?", W / 2, 1560, 70, bg=YEL, scale=pop(u, tkr - 0.2))


def viren(c, u, d, t):
    tn = rel("nein", "viren"); tv = rel("viren", "viren"); to = rel("ohne", "viren")
    split = to - 0.3
    if u < split:
        s = pop(u, tn - 0.15)
        if s > 0.01:
            c.save(); c.translate(W / 2, 700); c.scale(s, s); text(c, "NEIN!", 0, 0, 160, RED, outline=INK, ow=20); c.restore()
        virus(c, W / 2, 1200, 210 * pop(u, tv - 0.2), t)
        chip(c, "AUSLÖSER: VIREN", W / 2, 1600, 64, bg=YEL, scale=pop(u, tv))
    else:
        uu = u - split
        snowflakes(c, t, n=40, seed=3)
        person(c, W / 2, 1300, 0.6, t, kind="woman", mood="happy", shirt=("#ff9cc0", "#d23f78"))
        virus(c, 850, 760, 90, t, a=1.0)
        big_x(c, 850, 760, 120, a=min(1, uu * 3))
        chip(c, "OHNE VIRUS:", W / 2, 1660, 60, bg=WHITE, scale=pop(uu, 0.0))
        chip(c, "KEINE ERKÄLTUNG", W / 2, 1790, 60, bg=GREEN, icon=icon_check, scale=pop(uu, 0.4))


def vessel(c, y, width, label, t, col=(0.9, 0.12, 0.2)):
    c.move_to(140, y); c.curve_to(400, y - 30, 680, y + 30, 940, y)
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_width(width + 16); c.set_source_rgba(0.45, 0.05, 0.12, 1); c.stroke()
    c.move_to(140, y); c.curve_to(400, y - 30, 680, y + 30, 940, y)
    c.set_line_width(width); c.set_source_rgba(*col, 1); c.stroke()
    n = int(4 + width / 12)
    for k in range(n):
        ph = (t * 0.35 * (width / 80 + 0.3) + k / n) % 1
        x = 140 + 800 * ph; yy = y + 30 * math.sin(ph * math.pi * 2) * 0.3
        c.arc(x, yy, min(18, width * 0.28), 0, 2 * math.pi); fill(c, (1, 0.5, 0.55, 0.9))
    text(c, label, W / 2, y - width / 2 - 60, 48, WHITE, outline=INK, ow=10)


def aber(c, u, d, t):
    tk = rel("kopf", "aber"); tv = rel("verengen", "aber"); tn = rel("nase", "aber")
    if u < tk - 0.3:
        chip(c, "ABER …", W / 2, 1000, 90, bg=YEL, scale=pop(u, 0.0))
        return
    uu = u - (tk - 0.3)
    shivering_person(c, 270, 1480, 0.42, t, shake=0.5)
    thermometer(c, 840, 1420, 0.6, 0.7 - 0.5 * ease_out(prog(uu, 0.2, 1.0)), col="#4fc3ff")
    w = 100 - 62 * ease_in_out(prog(u, tv - 0.2, 0.9))
    vessel(c, 900, w, "BLUTGEFÄSS", t)
    chip(c, "VERENGT SICH", W / 2, 1100, 60, bg=WHITE, scale=pop(u, tv))
    if u > tn - 0.3:
        chip(c, "AUCH IN DER NASE", W / 2, 1800, 58, bg=YEL, scale=pop(u, tn - 0.3))


def nase(c, u, d, t):
    tn = rel("nasenschleimhaut", "nase"); te = rel("erkältungsviren", "nase"); ts = rel("schwächer", "nase")
    blood = 1 - 0.75 * ease_in_out(prog(u, tn, 1.2))
    shield = 1 - 0.8 * ease_in_out(prog(u, ts - 0.4, 0.6))
    nose_closeup(c, 600, 1150, 1.25, t, blood=blood, shield=shield)
    chip(c, "NASENSCHLEIMHAUT", W / 2, 640, 60, bg=WHITE, scale=pop(u, tn - 0.2))
    if u > te - 0.4:
        for i in range(3):
            p = ease_out(prog(u, te - 0.4 + i * 0.25, 1.0))
            virus(c, 90 + 150 * p + i * 60, 900 + i * 170 - 60 * p, 50, t, seed=i)
        chip(c, "EINGANGSTOR FÜR VIREN", W / 2, 1700, 54, bg=YEL, scale=pop(u, te - 0.2))
    if u > ts - 0.4:
        chip(c, "ABWEHR SCHWÄCHER", W / 2, 1830, 56, bg=RED, fg=WHITE, icon=icon_warn, scale=pop(u, ts - 0.3))


def loop2(c, u, d, t):
    tg = rel("gemessen", "loop2")
    for i in range(6):
        a = t * 1.3 + i * 1.05
        virus(c, W / 2 + 360 * math.cos(a), 1150 + 320 * math.sin(a), 46, t, seed=i)
    mx = W / 2 + 60 * math.sin(t * 2)
    magnifier(c, mx, 1120, 190)
    text(c, "?", mx, 1120, 170, YEL, outline=INK, ow=16)
    chip(c, "GEMESSEN!", W / 2, 1640, 70, bg=YEL, scale=pop(u, tg - 0.2))


def studie(c, u, d, t):
    tn = rel("nase", "studie"); tv = rel("virenabwehr", "studie"); ts = rel("schwächer", "studie")
    chip(c, "STUDIE AUS DEN USA", W / 2, 600, 60, bg=WHITE, scale=pop(u, 0.0))
    cold = ease_in_out(prog(u, tn - 0.2, 1.4))
    # Gesicht im Profil (vereinfacht): Kopf mit Nase + Thermometer
    c.save(); c.translate(380, 1050)
    c.arc(0, 0, 220, 0, 2 * math.pi); fill_keep(c, "#f3c39f"); stroke(c, OUT, 10)
    c.move_to(200, -60); c.curve_to(300, 20, 320, 70, 210, 90); fill_keep(c, (0.95 - 0.4 * cold, 0.76 + 0.1 * cold, 0.62 + 0.35 * cold, 1)); stroke(c, OUT, 9)
    c.arc(80, -40, 22, 0, 2 * math.pi); fill(c, INK)
    c.move_to(-220, -40); c.curve_to(-200, -260, 150, -280, 200, -110); c.curve_to(60, -160, -100, -120, -220, -40); fill(c, "#3a2414")
    c.restore()
    snowflakes(c, t, n=int(40 * cold), seed=5, a=0.9 * cold)
    thermometer(c, 860, 1000, 0.75, 0.8 - 0.45 * cold, col=RED if cold < 0.5 else "#4fc3ff")
    text(c, "NASE KÜHLT AB", 860, 1230, 40, WHITE, outline=INK, ow=8) if cold > 0.3 else None
    # Abwehr-Balken
    if u > tv - 0.5:
        a = pop(u, tv - 0.5)
        lvl = 1 - 0.55 * ease_in_out(prog(u, ts - 0.3, 0.8))
        c.save(); c.translate(W / 2, 1560); c.scale(a, a)
        text(c, "VIRENABWEHR IN DER NASE", 0, -90, 46, WHITE, outline=INK, ow=10)
        rrect(c, -400, -40, 800, 80, 40); fill_keep(c, (1, 1, 1, .25)); stroke(c, OUT, 6)
        rrect(c, -400, -40, 800 * lvl, 80, 40); fill(c, GREEN if lvl > 0.7 else JEIN)
        c.restore()
        if u > ts - 0.1:
            chip(c, "DEUTLICH SCHWÄCHER", W / 2, 1760, 56, bg=RED, fg=WHITE, scale=pop(u, ts - 0.1))


def winter(c, u, d, t):
    th = rel("heizungsluft", "winter"); ts = rel("schleimhäute", "winter"); tv = rel("viren", "winter")
    radiator(c, 300, 1500, 0.6, warm=1.0, t=t)
    hygrometer(c, 300, 900, 170, 0.15, "LUFT", scale=pop(u, 0.1))
    chip(c, "TROCKENE HEIZUNGSLUFT", W / 2, 620, 56, bg=WHITE, scale=pop(u, th - 0.2))
    dry = ease_in_out(prog(u, ts - 0.4, 0.9))
    c.save(); c.translate(0, 0)
    nose_closeup(c, 800, 1150, 0.55, t, blood=0.6, dry=dry, shield=1 - 0.7 * dry)
    c.restore()
    if u > ts - 0.2:
        chip(c, "SCHLEIMHÄUTE TROCKNEN AUS", W / 2, 1720, 50, bg=YEL, scale=pop(u, ts - 0.2))
    if u > tv - 0.3:
        for i in range(3):
            virus(c, 620 + i * 140, 1380 + 20 * math.sin(t * 3 + i), 50 * pop(u, tv - 0.3 + i * 0.1), t, seed=i + 3)
        chip(c, "LEICHTES SPIEL FÜR VIREN", W / 2, 1840, 50, bg=RED, fg=WHITE, scale=pop(u, tv))


def urteil(c, u, d, t):
    tj = rel("jein", "urteil"); tk = rel("kälte", "urteil"); tl = rel("leichter", "urteil")
    s = pop(u, 0.0)
    if s > 0.01:
        c.save(); c.translate(540, 700); c.scale(s, s)
        rrect(c, -420, -150 + 12, 840, 300, 40); fill(c, (0, 0, 0, .3))
        rrect(c, -420, -150, 840, 300, 40); fill(c, WHITE)
        text(c, "Nasse Haare", 0, -45, 64, INK); text(c, "= erkältet?", 0, 45, 64, INK)
        c.restore()
    stamp(c, "JEIN", 560, 980, u, tj - 0.05, col=JEIN, size=170)
    chip(c, "KÄLTE MACHT NICHT KRANK", W / 2, 1340, 52, bg=WHITE, icon=icon_check, scale=pop(u, tk - 0.1))
    chip(c, "ABER: VIREN HABEN'S LEICHTER", W / 2, 1490, 48, bg=YEL, icon=icon_warn, scale=pop(u, tl - 0.4))
    virus(c, W / 2, 1700, 80 * pop(u, tl - 0.3), t)


def cta(c, u, d, t):
    tf = rel("föhn", "cta"); tn = rel("nasse", "cta"); tk = rel("kommentare", "cta")
    c.rectangle(W / 2 - 4, 520, 8, 1200); fill(c, (1, 1, 1, .6))
    # links: Team Föhn
    person(c, 270, 1300, 0.42, t, kind="woman", mood="happy", shirt=("#ff9cc0", "#d23f78"))
    hair_dryer(c, 120, 980, 0.45, t, on=1.0, ang=0.35)
    chip(c, "TEAM FÖHN", 270, 700, 54, bg=YEL, scale=pop(u, tf - 0.2) * (1 + 0.04 * math.sin(t * 6)))
    # rechts: Team nasse Haare
    shivering_person(c, 810, 1300, 0.42, t, shake=0.6)
    chip(c, "TEAM NASS", 810, 700, 54, bg=(0.6, 0.85, 1, 1), scale=pop(u, tn - 0.2) * (1 + 0.04 * math.sin(t * 6 + 1)))
    text(c, "VS", W / 2, 1100, 90, WHITE, outline=INK, ow=14)
    chip(c, "SCHREIB'S IN DIE KOMMENTARE!", W / 2, 1830, 48, bg=WHITE, scale=pop(u, tk - 0.6))


FN = {"hook": (hook, PETROL), "loop": (loop, ICE), "viren": (viren, PLUM), "aber": (aber, NAVY), "nase": (nase, PINK),
      "loop2": (loop2, DARK), "studie": (studie, SKY), "winter": (winter, ORANGE), "urteil": (urteil, PETROL),
      "cta": (cta, ICE)}


def sfx_events():
    ev = TM.whooshes()
    ev += [(0.05, "wind"), (TM.at("erkältet", "hook") - 0.1, "sneeze"), (TM.at("nein", "viren") - 0.1, "buzzer_falsch"),
           (TM.at("viren", "viren") - 0.2, "pop_1"), (TM.at("verengen", "aber") - 0.1, "heartbeat"),
           (TM.at("schwächer", "nase") - 0.2, "fail_trombone"), (TM.at("gemessen", "loop2") - 0.3, "riser"),
           (TM.at("virenabwehr", "studie") - 0.3, "pop_2"), (TM.at("jein", "urteil") + 0.1, "stempel"),
           (TM.at("föhn", "cta") - 0.1, "pop_1")]
    return ev


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "video_noaudio.mp4")
    render(TM.scene_list(FN), WORDS, KEYS, TM.end, out, xfade=0.2)
