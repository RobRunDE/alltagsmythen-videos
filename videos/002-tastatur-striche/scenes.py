import sys, os, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from anim import *
from props import keyboard, key_pos, hand, DENIM, TEAL
from sceneutil import Timing, bump

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; rel = TM.rel; END = TM.end; ST = TM.st; SEGS = TM.segs
KEYS = {"TASTATUR", "STRICHE", "F", "J", "ZUFALL", "ZEIGEFINGER", "GRUNDPOSITION", "BLIND", "ZEHN", "FINGERN",
        "FÜNF", "ZIFFERNBLOCK", "FOLG"}


def hook(c, u, d, t):
    sc = 0.94 + 0.06 * ease_out(u / 0.4)
    c.save(); c.translate(W / 2, 560); c.scale(sc, sc)
    text(c, "WOFÜR SIND", 0, -55, 80, WHITE, outline=INK, ow=18)
    text(c, "DIESE STRICHE?", 0, 45, 92, YEL, outline=INK, ow=18)
    c.restore()
    tz = rel("striche", "hook")
    z = ease_in_out(prog(u, tz - 0.6, 1.0))
    s = 0.86 + 0.9 * z
    fx, fy = key_pos(0, 0, 1, "F"); jx, jy = key_pos(0, 0, 1, "J")
    mx = (fx + jx) / 2
    keyboard(c, W / 2 - mx * s * z, 1250 - fy * s * z + 60 * z, s, t, hi="FJ", glow=bump(u, tz, tz + 0.2, d), bars=1.0)
    ts = rel("spürst", "hook")
    p = ease_in_out(prog(u, ts - 0.3, 0.8))
    if z < 0.5:
        hx = 900 + (W / 2 - mx * s * z + fx * s - 900) * p
        hy = 1700 + (1250 + fy * s - 1700 + 230) * p
        hand(c, hx, hy, 0.85, t, point=True)
    for i, (x, y) in enumerate(((140, 800), (950, 820))):
        sparkle(c, x, y, 22 + 6 * math.sin(t * 3 + i), a=0.8)


def frage(c, u, d, t):
    s = 1.75
    fx, fy = key_pos(0, 0, 1, "F"); jx, jy = key_pos(0, 0, 1, "J")
    mx = (fx + jx) / 2
    tf = rel("f", "frage"); tj = rel("j", "frage")
    hi = ("F" if u > tf - 0.1 else "") + ("J" if u > tj - 0.1 else "")
    keyboard(c, W / 2 - mx * s, 1150, s, t, hi=hi, glow=1.0)
    for k, tt in ((fx, tf), (jx, tj)):
        a = pop(u, tt - 0.1)
        if a > 0.01:
            x = W / 2 + (k - mx) * s; y = 1150 + fy * s + 120
            c.save(); c.translate(x, y + 20 * math.sin(t * 5)); c.scale(a, a)
            c.move_to(0, -40); c.line_to(-34, 20); c.line_to(34, 20); c.close_path(); fill(c, YEL); c.restore()
    chip(c, "KEIN ZUFALL!", W / 2, 1640, 60, bg=WHITE, scale=pop(u, rel("zufall", "frage") - 0.2))


def antwort(c, u, d, t):
    s = 0.92; ky = 1180
    keyboard(c, W / 2, ky, s, t, hi="ASDFJKLÖ", glow=prog(u, rel("grundposition", "antwort") - 0.1, 0.3))
    tz = rel("zeigefinger", "antwort")
    p = ease_out(prog(u, tz - 0.5, 0.7))
    fx, fy = key_pos(W / 2, ky, s, "F"); jx, jy = key_pos(W / 2, ky, s, "J")
    for x, mir in ((fx, False), (jx, True)):
        hand(c, x + (-30 if not mir else 30), fy + 230 + 500 * (1 - p), 0.7, t, point=True, mirror=mir)
    chip(c, "ZEIGEFINGER HIER", W / 2, 640, 54, scale=pop(u, tz - 0.1), icon=icon_check)
    chip(c, "GRUNDPOSITION", W / 2, 760, 48, bg=WHITE, scale=pop(u, rel("grundposition", "antwort") - 0.15))
    to = rel("ohne", "antwort")
    a = pop(u, to - 0.1)
    if a > 0.01:  # durchgestrichenes Auge
        c.save(); c.translate(W / 2, 1640); c.scale(a, a)
        c.move_to(-110, 0); c.curve_to(-50, -70, 50, -70, 110, 0); c.curve_to(50, 70, -50, 70, -110, 0); fill(c, WHITE)
        c.arc(0, 0, 34, 0, 2 * math.pi); fill(c, INK)
        c.move_to(-100, -70); c.line_to(100, 70); stroke(c, RED, 18)
        c.restore()


def numpad(c, x, y, s, t, glow=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -170, -230 + 14, 340, 480, 34); fill(c, (0, 0, 0, .3))
    rrect(c, -170, -230, 340, 480, 34); fill(c, "#2b2f3a")
    labels = ["7", "8", "9", "4", "5", "6", "1", "2", "3"]
    for i, l in enumerate(labels):
        kx = -150 + (i % 3) * 102; ky = -210 + (i // 3) * 102
        lit = l == "5" and glow > 0
        rrect(c, kx, ky + 6, 94, 90, 14); fill(c, "#1b1e26")
        rrect(c, kx, ky, 94, 86, 14); fill(c, YEL if lit else "#f3f4f8")
        text(c, l, kx + 47, ky + 40, 44, INK)
        if l == "5": rrect(c, kx + 30, ky + 68, 34, 7, 3.5); fill(c, INK)
    rrect(c, -150, 102 + 6, 196, 90, 14); fill(c, "#1b1e26"); rrect(c, -150, 102, 196, 86, 14); fill(c, "#f3f4f8")
    text(c, "0", -52, 142, 44, INK)
    c.restore()


def blind(c, u, d, t):
    tf = rel("fünf", "blind")
    shift = ease_in_out(prog(u, tf - 0.7, 0.6))
    s = 0.8 - 0.15 * shift; ky = 1120
    press = None
    if u < tf - 0.7:
        rnd = random.Random(int(t * 9)); press = rnd.choice("ASDFGHJKLQWERTZUIOP")
    keyboard(c, W / 2 - 260 * shift, ky, s, t, press=press)
    if shift > 0:
        numpad(c, W - 220 + 400 * (1 - shift), ky - 10, 0.95, t, glow=prog(u, tf - 0.1, 0.2))
    tb = rel("blind", "blind")
    chip(c, "BLIND TIPPEN", W / 2, 620, 58, scale=pop(u, tb - 0.15), icon=icon_check)
    chip(c, "10 FINGER", W / 2, 1580, 52, bg=WHITE, scale=pop(u, rel("zehn", "blind") - 0.15) * (1 - shift))
    chip(c, "AUCH AUF DER 5!", W / 2, 1640, 56, bg=WHITE, scale=pop(u, tf - 0.15))


def cta(c, u, d, t):
    s = pop(u, 0.0)
    if s > 0.01:
        c.save(); c.translate(540, 720); c.scale(s, s)
        rrect(c, -400, -130 + 12, 800, 260, 40); fill(c, (0, 0, 0, .3))
        rrect(c, -400, -130, 800, 260, 40); fill(c, WHITE)
        text(c, "F + J = Startpunkt", 0, -40, 60, INK); text(c, "für die Zeigefinger", 0, 45, 52, "#555555")
        c.restore()
    gum_ball(c, 540, 1180, 130, t, face="happy", squish=0.05 * math.sin(t * 6), col="#5b8def", col_d="#2b54b8")
    tf = rel("folg", "cta")
    pulse = 1 + 0.04 * math.sin(max(0, u - tf) * 6)
    chip(c, "FOLG FÜR MEHR", W / 2, 1560, 58, scale=pop(u, tf - 0.1) * pulse, icon=icon_check)


FN = {"hook": (hook, PLUM), "frage": (frage, DENIM), "antwort": (antwort, NAVY), "blind": (blind, TEAL), "cta": (cta, PLUM)}


def sfx_events():
    ev = TM.whooshes()
    ev += [(TM.at("striche", "hook") - 0.1, "sparkle"), (TM.at("f", "frage") - 0.1, "pop_1"), (TM.at("j", "frage") - 0.1, "pop_2"),
           (TM.at("zufall", "frage") - 0.1, "ding_richtig"), (TM.at("zeigefinger", "antwort") - 0.1, "pop_1"),
           (TM.st["blind"][0] + 0.1, "typing"), (TM.at("fünf", "blind") - 0.1, "ding_richtig"), (TM.at("folg", "cta") - 0.1, "level_up")]
    return ev


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "video_noaudio.mp4")
    render(TM.scene_list(FN), WORDS, KEYS, TM.end, out, xfade=0.2)
