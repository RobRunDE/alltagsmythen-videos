import sys, os, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from anim import *
from props import hand, joint_closeup, papers, magnifier, ORANGE, MINT, DENIM
from sceneutil import Timing, bump

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; rel = TM.rel; END = TM.end; ST = TM.st; SEGS = TM.segs
KEYS = {"STIMMT", "FINGERN", "KNACKST", "ARTHROSE", "KNACKT", "GELENKEN", "FLÜSSIGKEIT", "GASBLASE", "KNACK",
        "SECHZIG", "JAHRE", "LINKEN", "RECHTE", "NIE", "KEINE", "KEINER", "STUDIE", "ZUSAMMENHANG", "MYTHOS", "KOMMENTARE"}


def burst(c, x, y, u, start, label="KNACK!", size=70, col=YEL):
    p = prog(u, start, 0.45)
    if p <= 0 or p >= 1: return
    a = 1 - p
    for i in range(8):
        ang = i / 8 * 2 * math.pi; r1 = 40 + 90 * p; r2 = r1 + 40
        c.move_to(x + math.cos(ang) * r1, y + math.sin(ang) * r1); c.line_to(x + math.cos(ang) * r2, y + math.sin(ang) * r2)
        stroke(c, hexc(col, a), 10)
    c.save(); c.translate(x, y - 10 - 40 * p); s = back(min(1, p * 2.5)); c.scale(s, s)
    text(c, label, 0, 0, size, col, outline=INK, ow=12); c.restore()


def hook(c, u, d, t):
    sc = 0.94 + 0.06 * ease_out(u / 0.4)
    c.save(); c.translate(W / 2, 560); c.scale(sc, sc)
    text(c, "FINGERKNACKEN", 0, -55, 84, WHITE, outline=INK, ow=18)
    text(c, "= ARTHROSE?", 0, 50, 96, YEL, outline=INK, ow=18)
    c.restore()
    tk = rel("knackst", "hook"); ta = rel("arthrose", "hook")
    pull = bump(u, tk - 0.3, tk - 0.05, tk + 0.25)
    xr = ease_out(prog(u, ta - 0.2, 0.4))
    glow = ("#ff3b47", 0.5 + 0.5 * math.sin(t * 8)) if u > ta else None
    hand(c, 320, 1330, 1.2, t, pull=pull, xray=xr, glow=glow)
    hand(c, 760, 1330, 1.2, t, pull=bump(u, tk - 0.1, tk + 0.15, tk + 0.45), mirror=True, xray=xr, glow=glow)
    burst(c, 330, 940, u, tk - 0.05); burst(c, 750, 940, u, tk + 0.2, "KNACK!")
    chip(c, "ARTHROSE?", W / 2, 1720, 60, bg=WHITE, icon=icon_warn, scale=pop(u, ta - 0.15))


def loop(c, u, d, t):
    hand(c, W / 2, 1250, 1.9, t, xray=1.0, pull=0.2 + 0.2 * math.sin(t * 3))
    s = pop(u, 0.1)
    if s > 0.01:
        c.save(); c.translate(860, 760 + 15 * math.sin(t * 4)); c.scale(s, s)
        text(c, "?", 0, 0, 220, YEL, outline=INK, ow=16); c.restore()
    chip(c, "WAS KNACKT DA?", W / 2, 640, 60, scale=pop(u, rel("knackt", "loop") - 0.2))


def blase(c, u, d, t):
    tz = rel("ziehst", "blase"); tg = rel("gasblase", "blase"); tk = rel("knack", "blase")
    gap = ease_in_out(prog(u, tz, 0.8))
    bub = ease_out(prog(u, tg - 0.5, 0.6))
    popp = prog(u, tk - 0.05, 0.5)
    joint_closeup(c, W / 2, 1150, 1.25, t, gap=gap, bubble=bub, pop_=popp)
    if gap > 0:  # Zugpfeile
        for sgn in (-1, 1):
            y = 1150 + sgn * (380 + 30 * gap)
            c.move_to(W / 2 + 230, y); c.line_to(W / 2 + 230, y + sgn * 80 * gap); stroke(c, YEL, 14)
            c.move_to(W / 2 + 200, y + sgn * 70 * gap); c.line_to(W / 2 + 230, y + sgn * 105 * gap); c.line_to(W / 2 + 260, y + sgn * 70 * gap)
            stroke(c, YEL, 14)
    chip(c, "GELENKFLÜSSIGKEIT", W / 2, 490, 50, bg=(0.45, 0.8, 1, 1), scale=pop(u, rel("flüssigkeit", "blase") - 0.2))
    chip(c, "GASBLASE", W / 2, 1770, 54, bg=WHITE, scale=pop(u, tg - 0.1))
    burst(c, W / 2, 1150, u, tk - 0.05, "KNACK!", 110)


def experiment(c, u, d, t):
    ts = rel("sechzig", "experiment"); tl = rel("linken", "experiment"); tr = rel("rechte", "experiment")
    calendar(c, W / 2, 720, 120, "60", "JAHRE", top_col="#7c4dff", scale=pop(u, ts - 0.1))
    period = 0.9; ph = (u % period) / period
    pull = bump(ph, 0.0, 0.25, 0.5) if u > tl - 0.2 else 0
    hand(c, 300, 1350, 1.05, t, pull=pull)
    if u > tl: burst(c, 300, 1050, u, tl + period * math.floor((u - tl) / period), "KNACK!", 56)
    hand(c, 780, 1350, 1.05, t, mirror=True, col=("#f6c7a4", "#d9946a"))
    chip(c, "LINKS: KNACK", 300, 1690, 46, scale=pop(u, tl - 0.15))
    chip(c, "RECHTS: NIE", 780, 1690, 46, bg=WHITE, icon=icon_x, scale=pop(u, tr - 0.15))


def ergebnis(c, u, d, t):
    tk = rel("keine", "ergebnis"); tst = rel("studie", "ergebnis")
    g = ("#2fd27a", 0.6 + 0.4 * math.sin(t * 5)) if u > tk - 0.2 else None
    shift = ease_in_out(prog(u, tst - 0.5, 0.6))
    for x, mir in ((300, False), (780, True)):
        hand(c, x, 1300 - 120 * shift, 1.05 - 0.25 * shift, t, xray=1.0, glow=g, mirror=mir)
    chip(c, "KEINE ARTHROSE", W / 2, 640, 58, bg=GREEN, fg=INK, icon=icon_check, scale=pop(u, tk - 0.1))
    if shift > 0:
        papers(c, 420, 1650, 0.8 * shift, n=5)
        magnifier(c, 620, 1590, 90 * shift)
    chip(c, "STUDIE: KEIN ZUSAMMENHANG", W / 2, 1830, 44, bg=WHITE, icon=icon_check, scale=pop(u, rel("zusammenhang", "ergebnis") - 0.2))


def urteil(c, u, d, t):
    s = pop(u, 0.0)
    if s > 0.01:
        c.save(); c.translate(540, 740); c.scale(s, s)
        rrect(c, -420, -150 + 12, 840, 300, 40); fill(c, (0, 0, 0, .3))
        rrect(c, -420, -150, 840, 300, 40); fill(c, WHITE)
        text(c, "Fingerknacken", 0, -45, 66, INK); text(c, "macht Arthrose", 0, 45, 66, INK)
        c.restore()
    tmy = rel("mythos", "urteil")
    stamp(c, "MYTHOS", 560, 990, u, tmy - 0.05, size=150)
    tw = rel("knackst", "urteil")
    hand(c, W / 2, 1420, 0.9, t, pull=bump((u % 1.2) / 1.2, 0, 0.2, 0.45) if u > tw else 0)
    if u > tw: burst(c, W / 2, 1150, u, tw + 1.2 * math.floor((u - tw) / 1.2), "KNACK!", 50)
    pulse = 1 + 0.04 * math.sin(max(0, u - tw) * 6)
    chip(c, "KNACKST DU AUCH?", W / 2, 1760, 56, scale=pop(u, tw - 0.1) * pulse)


FN = {"hook": (hook, ORANGE), "loop": (loop, NAVY), "blase": (blase, DENIM), "experiment": (experiment, PLUM),
      "ergebnis": (ergebnis, MINT), "urteil": (urteil, ORANGE)}


def sfx_events():
    ev = TM.whooshes()
    ev += [(TM.at("knackst", "hook") - 0.05, "knuckle_crack"), (TM.at("arthrose", "hook") - 0.1, "pop_1"),
           (TM.at("gasblase", "blase") - 0.4, "bubbles"), (TM.at("knack", "blase") - 0.05, "knuckle_crack"),
           (TM.at("sechzig", "experiment") - 0.1, "pop_2"), (TM.at("linken", "experiment"), "knuckle_crack"),
           (TM.at("keine", "ergebnis") - 0.1, "ding_richtig"), (TM.at("mythos", "urteil") + 0.15, "stempel"),
           (TM.at("mythos", "urteil") + 0.35, "buzzer_falsch")]
    return ev


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "video_noaudio.mp4")
    render(TM.scene_list(FN), WORDS, KEYS, TM.end, out, xfade=0.2)
