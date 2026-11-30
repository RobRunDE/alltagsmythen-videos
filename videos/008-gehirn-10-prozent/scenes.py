import sys, os, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from anim import *
from props import brain, ORANGE, SKY, MINT, DENIM
from objects import pie_percent, big_x
from body import person
from sceneutil import Timing, bump

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; rel = TM.rel; END = TM.end; ST = TM.st; SEGS = TM.segs
KEYS = {"STIMMT", "ZEHN", "PROZENT", "GEHIRNS", "GENIES", "HIRNSCANS", "SCAN", "ALLE", "SCHLÄFST", "ZWEI", "ZWANZIG",
        "ENERGIE", "TEUER", "PAUSE", "VERLETZUNGEN", "FÄHIGKEITEN", "ÜBERFLÜSSIG", "MYTHOS", "TEIL"}
VIOLET = ("#9d7bff", "#3b1f8f")
SCAN = ("#1e2f4a", "#070d18")


def hook(c, u, d, t):
    sc = 0.94 + 0.06 * ease_out(u / 0.4)
    c.save(); c.translate(W / 2, 560); c.scale(sc, sc)
    text(c, "NUR 10 %", 0, -60, 130, YEL, outline=INK, ow=20)
    text(c, "VOM GEHIRN?", 0, 70, 96, WHITE, outline=INK, ow=18)
    c.restore()
    tz = rel("zehn", "hook")
    n = 1 if u > tz else 0
    brain(c, W / 2, 1230, 330, t, n_lit=n if u > tz else 0, face="happy", scale=pop(u, 0.0))
    if u > tz:
        pie_percent(c, 850, 1580, 110, 0.10 * ease_out(prog(u, tz, 0.6)), col=YEL, scale=pop(u, tz - 0.1))


def loop(c, u, d, t):
    tg = rel("genies", "loop"); th = rel("hirnscans", "loop")
    a = 1 - ease_out(prog(u, th - 0.5, 0.4))
    if a > 0.02:
        c.save(); c.translate(W / 2, 1150); c.scale(a, a); c.translate(-W / 2, -1150)
        person(c, W / 2, 1640, 0.75, t, kind="man", mood="happy", shirt=("#7b5cff", "#3b1f8f"))
        brain(c, W / 2, 850, 150, t, n_lit=8, glow_col=YEL, face="happy")
        for i in range(5):
            sparkle(c, W / 2 - 260 + i * 130, 780 + 30 * math.sin(t * 4 + i), 26, a=pop(u, tg - 0.2 + i * 0.05))
        c.restore()
        chip(c, "HEIMLICHE GENIES?", W / 2, 1720, 58, scale=pop(u, tg - 0.2) * a)
    b = ease_out(prog(u, th - 0.4, 0.5))
    if b > 0.02:
        rrect(c, 140, 700, 800, 1000, 50); fill(c, (0.05, 0.08, 0.15, 0.85 * b))
        brain(c, W / 2, 1180, 300 * b, t, n_lit=0, glow_col="#ff5a3c")
        y = 760 + ((u - th) * 500) % 880
        c.rectangle(170, y, 740, 10); fill(c, (0.4, 1, 0.8, 0.6 * b))
        chip(c, "HIRNSCAN", W / 2, 1640, 56, bg=WHITE, scale=pop(u, th - 0.1))


def scan(c, u, d, t):
    rrect(c, 140, 640, 800, 980, 50); fill(c, (0.03, 0.05, 0.1, 0.9))
    ta = rel("alle", "scan"); ts = rel("schläfst", "scan")
    n = int(8 * ease_out(prog(u, ta - 1.0, 1.2)))
    sleep = ease_out(prog(u, ts - 0.4, 0.5))
    brain(c, W / 2, 1100, 310, t, n_lit=n, glow_col="#ff7a3c" if sleep < 0.5 else "#5ad1ff",
          face="sleep" if sleep > 0.5 else "happy", sleep=sleep)
    chip(c, "FAST ALLES AKTIV", W / 2, 1530, 58, bg=GREEN, icon=icon_check, scale=pop(u, ta - 0.1))
    if sleep > 0:
        c.arc(820, 760, 60, 0, 2 * math.pi); fill(c, (1, 0.9, 0.5, sleep))
        c.arc(845, 740, 55, 0, 2 * math.pi); fill(c, (0.03, 0.05, 0.1, sleep))
        chip(c, "AUCH IM SCHLAF", W / 2, 1740, 54, bg=WHITE, scale=pop(u, ts - 0.1))


def energie(c, u, d, t):
    t2 = rel("zwei", "energie"); t20 = rel("zwanzig", "energie"); tt = rel("teuer", "energie")
    person(c, 300, 1700, 0.7, t, kind="man", mood="happy", shirt=("#ff9cc0", "#d23f78"))
    c.arc(300, 1010, 150, 0, 2 * math.pi); fill(c, (1, 1, 1, 0.25 * pop(u, t2 - 0.5)))
    brain(c, 300, 1010, 110, t, n_lit=8, scale=pop(u, t2 - 0.5))
    pie_percent(c, 770, 900, 140, 0.02 * ease_out(prog(u, t2, 0.5)), col=YEL, label="GEWICHT", scale=pop(u, t2 - 0.2))
    pie_percent(c, 770, 1350, 140, 0.20 * ease_out(prog(u, t20, 0.8)), col=RED, label="ENERGIE", scale=pop(u, t20 - 0.2))
    text(c, "2 %", 770, 900, 70, INK) if u > t2 + 0.3 else None
    text(c, "20 %", 770, 1350, 70, INK) if u > t20 + 0.5 else None
    if u > tt - 0.2:
        chip(c, "TEUER FÜR „PAUSE“!", W / 2, 1720, 56, bg=YEL, icon=icon_warn, scale=pop(u, tt - 0.2))


def schaden(c, u, d, t):
    tv = rel("verletzungen", "schaden"); tf = rel("fähigkeiten", "schaden"); tu = rel("überflüssig", "schaden")
    brain(c, W / 2, 1000, 280, t, n_lit=8, face="sweat", bandage=pop(u, tv - 0.1))
    for i, (lab, x) in enumerate((("SPRECHEN", 200), ("BEWEGEN", 530), ("SEHEN", 840))):
        s = pop(u, tf - 0.2 + i * 0.15)
        chip(c, lab, x, 1440, 40, bg=WHITE, scale=s)
        if u > tf + 0.4 + i * 0.15:
            big_x(c, x + 95, 1380, 34, a=min(1, (u - tf - 0.4 - i * 0.15) * 3))
    chip(c, "NICHTS ÜBERFLÜSSIG", W / 2, 1700, 56, bg=GREEN, icon=icon_check, scale=pop(u, tu - 0.3))


def urteil(c, u, d, t):
    s = pop(u, 0.0)
    if s > 0.01:
        c.save(); c.translate(540, 740); c.scale(s, s)
        rrect(c, -420, -150 + 12, 840, 300, 40); fill(c, (0, 0, 0, .3))
        rrect(c, -420, -150, 840, 300, 40); fill(c, WHITE)
        text(c, "Wir nutzen nur", 0, -45, 62, INK); text(c, "10 % vom Gehirn", 0, 45, 62, INK)
        c.restore()
    stamp(c, "MYTHOS", 560, 990, u, rel("mythos", "urteil") - 0.05, size=150)
    brain(c, W / 2, 1400, 210, t, n_lit=8, face="happy")
    tt = rel("teil", "urteil")
    pulse = 1 + 0.04 * math.sin(max(0, u - tt) * 6)
    chip(c, "TEIL DAS MIT EINEM 10-%-FAN", W / 2, 1760, 46, scale=pop(u, tt - 0.1) * pulse)


FN = {"hook": (hook, VIOLET), "loop": (loop, ORANGE), "scan": (scan, SCAN), "energie": (energie, SKY),
      "schaden": (schaden, DENIM), "urteil": (urteil, VIOLET)}


def sfx_events():
    ev = TM.whooshes()
    ev += [(TM.at("zehn", "hook") - 0.1, "pop_1"), (TM.at("hirnscans", "loop") - 0.2, "ding_richtig"),
           (TM.at("alle", "scan") - 0.3, "level_up"), (TM.at("zwanzig", "energie") - 0.1, "pop_1"),
           (TM.at("verletzungen", "schaden") - 0.1, "buzzer_falsch"),
           (TM.at("mythos", "urteil") + 0.15, "stempel"), (TM.at("mythos", "urteil") + 0.35, "buzzer_falsch")]
    return ev


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "video_noaudio.mp4")
    render(TM.scene_list(FN), WORDS, KEYS, TM.end, out, xfade=0.2)
