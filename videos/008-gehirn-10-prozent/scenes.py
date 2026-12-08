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
        "ENERGIE", "TEUER", "PAUSE", "VERLETZUNGEN", "FÄHIGKEITEN", "ÜBERFLÜSSIG", "MYTHOS", "TEIL", "ZAHL", "BRUCHTEIL", "NIE", "ANGEDICHTET", "EINSTEIN", "NIRGENDS", "KONZENTRIERST", "KAUM"}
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
    for i, (lab, x) in enumerate((("SPRECHEN", 200), ("BEWEGEN", 530), ("ERKENNEN", 840))):
        s = pop(u, tf - 0.2 + i * 0.15)
        chip(c, lab, x, 1440, 40, bg=WHITE, scale=s)
        if u > tf + 0.4 + i * 0.15:
            big_x(c, x + 95, 1380, 34, a=min(1, (u - tf - 0.4 - i * 0.15) * 3))
    chip(c, "NICHTS ÜBERFLÜSSIG", W / 2, 1700, 56, bg=GREEN, icon=icon_check, scale=pop(u, tu - 0.3))


def loop2(c, u, d, t):
    tz = rel("zahl", "loop2")
    for i in range(6):
        a = t * 1.5 + i * 1.05
        text(c, "?", W / 2 + 330 * math.cos(a), 1150 + 260 * math.sin(a), 90, (1, 1, 1, 0.8), outline=INK, ow=10)
    c.save(); c.translate(W / 2, 1150); s = max(0.001, pop(u, tz - 0.3) * (1 + 0.05 * math.sin(t * 5))); c.scale(s, s)
    text(c, "10 %", 0, 0, 220, YEL, outline=INK, ow=24); c.restore()
    chip(c, "WOHER KOMMT DAS?", W / 2, 1620, 60, bg=WHITE, scale=pop(u, 0.2))


def ursprung(c, u, d, t):
    tb = rel("bruchteil", "ursprung"); tn = rel("nie", "ursprung"); ta = rel("angedichtet", "ursprung")
    # altes Buch
    c.save(); c.translate(W / 2, 1060); c.rotate(-0.06)
    rrect(c, -300, -200 + 14, 600, 400, 24); fill(c, (0, 0, 0, .3))
    rrect(c, -300, -200, 600, 400, 24); fill(c, "#8b5a2b")
    rrect(c, -280, -185, 560, 370, 16); fill(c, "#f4e6c3")
    c.move_to(0, -185); c.line_to(0, 185); stroke(c, "#c9b07a", 6)
    for i in range(6):
        c.move_to(-250, -120 + i * 45); c.line_to(-40, -120 + i * 45); stroke(c, "#bfa77a", 6)
        c.move_to(40, -120 + i * 45); c.line_to(250, -120 + i * 45); stroke(c, "#bfa77a", 6)
    c.restore()
    calendar(c, 230, 760, 110, "1908", "UM", top_col="#8b5a2b", scale=pop(u, 0.1))
    chip(c, "„NUR EIN BRUCHTEIL“", W / 2, 1360, 54, bg=WHITE, scale=pop(u, tb - 0.2))
    if u > tn - 0.1:
        c.save(); c.translate(820, 780); c.scale(max(0.001, pop(u, tn - 0.1)), max(0.001, pop(u, tn - 0.1)))
        text(c, "10 %", 0, 0, 110, WHITE, outline=INK, ow=14); c.restore()
        big_x(c, 820, 780, 110, a=min(1, (u - tn) * 3))
    chip(c, "SPÄTER ERFUNDEN", W / 2, 1560, 58, bg=RED, fg=WHITE, icon=icon_x, scale=pop(u, ta - 0.2))


def einstein(c, u, d, t):
    tb = rel("belegt", "einstein")
    # anonymer Wissenschaftler (keine echte Person)
    person(c, W / 2, 1700, 0.75, t, kind="man", mood="happy", shirt=("#ffffff", "#bbbbbb"))
    speech_bubble(c, W / 2 + 80, 820, 520, 220, "„10 %!“", 90, scale=pop(u, 0.2))
    chip(c, "ZITAT NICHT BELEGT", W / 2, 1150, 58, bg=YEL, icon=icon_warn, scale=pop(u, tb - 0.2))


def denken(c, u, d, t):
    tk = rel("konzentrierst", "denken"); tm = rel("kaum", "denken"); ts = rel("sowieso", "denken")
    brain(c, W / 2, 1000, 260, t, n_lit=8, face="happy")
    # Energie-Balken: Ruhe vs. Konzentration
    for i, (lab, v, x) in enumerate((("RUHE", 0.80, 340), ("KONZENTRIERT", 0.86, 740))):
        s = ease_out(prog(u, tk - 0.2 + i * 0.4, 0.7))
        rrect(c, x - 70, 1700 - 380 * v * s, 140, 380 * v * s, 20); fill(c, YEL if i == 0 else "#ff9f43")
        text(c, lab, x, 1750, 40, WHITE, outline=INK, ow=8)
    chip(c, "KAUM MEHR ENERGIE", W / 2, 680, 56, bg=WHITE, scale=pop(u, tm - 0.2))
    chip(c, "ARBEITET IMMER", W / 2, 1360, 56, bg=GREEN, icon=icon_check, scale=pop(u, ts - 0.2))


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
      "schaden": (schaden, DENIM), "loop2": (loop2, ORANGE), "ursprung": (ursprung, ("#c9a26b", "#4a2f14")),
      "einstein": (einstein, MINT), "denken": (denken, SCAN), "urteil": (urteil, VIOLET)}


def sfx_events():
    ev = TM.whooshes()
    ev += [(TM.at("zehn", "hook") - 0.1, "pop_1"), (TM.at("hirnscans", "loop") - 0.2, "ding_richtig"),
           (TM.at("alle", "scan") - 0.3, "level_up"), (TM.at("zwanzig", "energie") - 0.1, "pop_1"),
           (TM.at("verletzungen", "schaden") - 0.1, "buzzer_falsch"),
           (TM.at("zahl", "loop2") - 0.3, "riser"), (TM.at("bruchteil", "ursprung") - 0.2, "page_flip"),
           (TM.at("angedichtet", "ursprung") - 0.1, "scratch"), (TM.at("belegt", "einstein") - 0.1, "fail_trombone"),
           (TM.at("mythos", "urteil") + 0.15, "stempel"), (TM.at("mythos", "urteil") + 0.35, "buzzer_falsch")]
    return ev


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "video_noaudio.mp4")
    render(TM.scene_list(FN), WORDS, KEYS, TM.end, out, xfade=0.2)
