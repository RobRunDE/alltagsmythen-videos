import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from anim import *
from sceneutil import Timing, bump

from objects import big_x
from props import brain, hand
from props7 import (AQUA, RAISIN, NERVE, SKINBG, finger_big, wrinkly_hand, raisin, duck, bathtub, shower, sponge, marble,
                    tyre, nerve_route)
from props6 import SAGE, WINDY

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; rel = TM.rel; END = TM.end


def title(c, u, l1, l2, s1=100, s2=100, y=620, col2=YEL):
    sc = 0.94 + 0.06 * ease_out(u / 0.4)
    c.save(); c.translate(W / 2, y); c.scale(sc, sc)
    text(c, l1, 0, -58, s1, WHITE, outline=INK, ow=18); text(c, l2, 0, 58, s2, col2, outline=INK, ow=18); c.restore()


def ch(c, s, y, u, start, size=56, bg=YEL, fg=INK, icon=None, x=W / 2):
    if u > start: chip(c, s, x, y, size, bg=bg, fg=fg, icon=icon, scale=pop(u, start))


KEYS = {"FINGER", "ROSINEN", "WARUM", "SCHWAMM", "HALBE", "NERVENSYSTEM", "ADERN", "BLUTGEFÄSSE", "FALTEN", "ROSINE", "BEWEIS",
        "VERRÜCKT", "NERV", "GLATT", "TEST", "REIFENPROFIL", "MURMELN", "ZWÖLF", "PROZENT", "KEINEN", "GENAUSO", "BADEWANNE", "DUSCHE",
        "KOMMENTARE", "DURCHTRENNT"}
BATHPINK = ("#ffc2d4", "#b23a6b")


def team(c, u, start):
    ch(c, "TEAM BADEWANNE ODER TEAM DUSCHE?", 470, u, start, 42, bg=WHITE)


def bubbles(c, t, n=16, seed=2):
    import random
    r = random.Random(seed)
    for k in range(n):
        x, s, rr = r.random() * W, 40 + r.random() * 60, 12 + r.random() * 30
        y = H - ((r.random() * H + t * s) % H)
        c.arc(x + 14 * math.sin(t + k), y, rr, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.18); c.fill_preserve(); stroke(c, (1, 1, 1, 0.6), 4)


def hook(c, u, d, t):
    tr = rel("rosinen", "hook"); bubbles(c, t)
    if u < tr - 0.35:
        bathtub(c, W / 2, 1270, 1.0, t)
        duck(c, 800, 1235, 0.62, t)
    else:
        k = pop(u, tr - 0.35)
        finger_big(c, 350, 1330, 0.98 * k + 0.01, t, wrinkle=1, wet=1, face="shock")
        raisin(c, 815, 1230, 150 * k + 1, t)
        text(c, "=", 592, 1230, 110 * min(1, k) + 1, WHITE, outline=INK, ow=14)
    title(c, u, "WARUM WERDEN", "FINGER SCHRUMPELIG?", 96, 84)


def teaser(c, u, d, t):
    ts = rel("schwamm", "teaser"); th = rel("höchstens", "teaser")
    soak = ease_in_out(prog(u, 0.4, ts)); bubbles(c, t, 10, 5)
    finger_big(c, 300, 1330, 0.85, t, wrinkle=0.9, wet=1)
    sponge(c, 745, 1180, 0.95, t, soak)
    ch(c, "HAUT = SCHWAMM?", 640, u, 0.0, 66, bg=WHITE)
    ch(c, "HÖCHSTENS DIE HALBE WAHRHEIT", 1600, u, th - 0.2, 50, bg=WHITE, icon=icon_warn)
    if u > th - 0.2: big_x(c, 745, 1180, 170, a=clamp((u - th + 0.2) * 4))


ROUTE = [(330, 900), (300, 1010), (340, 1120), (470, 1180), (600, 1230), (690, 1330), (740, 1440)]


def nerven(c, u, d, t):
    tn = rel("nervensystem", "nerven"); ta = rel("adern", "nerven")
    k = ease_in_out(prog(u, 0.3, tn + 0.3))
    hand(c, 760, 1430, 1.35, t)
    nerve_route(c, ROUTE, t, k=max(0.05, k), w=18)
    brain(c, 330, 800, 190, t, lit=k)
    ch(c, "DEIN NERVENSYSTEM", 600, u, tn - 0.3, 62)
    if u > ta - 0.3:
        speech_bubble(c, 740, 860, 470, 220, "ADERN\nENGER!", 78, scale=pop(u, ta - 0.3), tail=(-1, 1))


def falten(c, u, d, t):
    tz = rel("zusammen", "falten"); tf = rel("falten", "falten"); tr = rel("rosine", "falten")
    nar = ease_in_out(prog(u, tz - 1.2, 1.3)); wr = ease_in_out(prog(u, tf - 1.3, 1.5))
    if u < tr - 0.5:
        finger_big(c, W / 2, 1290, 1.25 - 0.05 * wr, t, vessels=1 - 0.55 * wr, narrow=nar, wrinkle=wr)
        for sx in (-1, 1):  # Pfeile nach innen
            if nar > 0.05 and wr < 0.9:
                x = W / 2 + sx * (400 - 70 * nar + 10 * math.sin(t * 6))
                c.move_to(x, 1130); c.line_to(x - sx * 70, 1130); c.set_line_cap(cairo.LINE_CAP_ROUND); stroke(c, YEL, 20)
                c.move_to(x - sx * 110, 1130); c.line_to(x - sx * 60, 1095); c.line_to(x - sx * 60, 1165); c.close_path(); fill(c, YEL)
        if u < tz - 0.4: ch(c, "BLUTGEFÄSSE IM FINGER", 620, u, 0.1, 58, bg=WHITE)
        elif u < tf - 0.6: ch(c, "ADERN ZIEHEN SICH ZUSAMMEN", 620, u, tz - 0.4, 54, bg=RED, fg=WHITE)
        else: ch(c, "HAUT LEGT SICH IN FALTEN", 620, u, tf - 0.6, 56)
    else:
        raisin(c, W / 2, 1150, 300 * pop(u, tr - 0.5) + 1, t)
        ch(c, "FERTIG IST DIE ROSINE", 640, u, tr - 0.4, 62)
    team(c, u, tr) if u > tr else None


def loop2(c, u, d, t):
    title(c, u, "DER BEWEIS", "IST VERRÜCKT", 120, 120, y=800)
    finger_big(c, W / 2, 1500, 0.8, t, wrinkle=0.5 + 0.5 * math.sin(t * 5), face="shock")


def beweis(c, u, d, t):
    td = rel("durchtrennt", "beweis"); tg = rel("glatt", "beweis"); tt = rel("test", "beweis")
    cut = u > td - 0.15; g = ease_in_out(prog(u, td, 0.6))
    pts = [(540, 760), (540, 860), (500, 930), (330, 960), (285, 1010), (285, 1060)]
    finger_big(c, 285, 1390, 0.82, t, wrinkle=1 - g if cut else 1, wet=1)
    finger_big(c, 795, 1390, 0.82, t, wrinkle=1, wet=1)
    nerve_route(c, [(540, 730), (740, 860), (795, 960), (795, 1050)], t, w=16)
    p = nerve_route(c, [(540, 730), (340, 860), (285, 960), (285, 1050)], t, cut=0.5 if cut else None, w=16)
    if cut:
        zx, zy = p; sparkle(c, zx, zy, 60 + 14 * math.sin(t * 12), col=RED)
    ch(c, "NERV DURCHTRENNT", 850, u, td - 0.2, 40, bg=RED, fg=WHITE, x=250)
    ch(c, "NERV OK", 850, u, td - 0.2, 40, bg=GREEN, fg=INK, x=850)
    ch(c, "BLEIBT GLATT", 1560, u, tg - 0.25, 48, x=285); ch(c, "SCHRUMPELT", 1560, u, tg - 0.1, 48, bg=WHITE, x=795)
    ch(c, "DARAUS WURDE EIN TEST FÜR ÄRZTE", 620, u, tt - 0.9, 50, icon=icon_check)
    if u < tt - 0.9: ch(c, "INS WASSER GEHALTEN:", 620, u, 0.0, 56, bg=WHITE)
    team(c, u, 0.4)


def wozu(c, u, d, t):
    tr = rel("reifenprofil", "wozu"); ts = rel("studie", "wozu"); tz = rel("zwölf", "wozu"); ta = rel("andere", "wozu")
    if u < ts - 0.4:
        finger_big(c, 300, 1330, 0.95, t, wrinkle=1, wet=0.6)
        if u > tr - 0.5:
            s = pop(u, tr - 0.5); tyre(c, 775, 1230, 1.1 * s + 0.01, t)
            text(c, "=", 540, 1230, 120, WHITE, outline=INK, ow=14)
        ch(c, "WOZU DAS GANZE?", 620, u, 0.0, 62, bg=WHITE) if u < tr - 0.5 else ch(c, "WIE EIN REIFENPROFIL?", 620, u, tr - 0.5, 60)
        return
    if u < ta - 0.2:
        v = u - ts + 0.4
        for row, (lab, sp, w) in enumerate((("SCHRUMPELIG", 1.12, 1), ("GLATT", 1.0, 0))):
            y = 960 + row * 400
            rrect(c, 70, y - 150, 940, 330, 40); fill(c, (1, 1, 1, 0.16))
            q = min(1, (v * 0.17 * sp) % 1.05)
            hx = 200 + 640 * q
            for k in range(5): marble(c, 190 + k * 60, y + 118, 26, t=t)
            marble(c, hx + 8, y + 42, 34, ("#ffb0d0", "#c2306e"))
            (wrinkly_hand if w else hand)(c, hx + 70, y + 70, 0.62, t)
            text(c, lab, 110, y - 110, 46, YEL if w else WHITE, align="l", outline=INK, ow=8)
        ch(c, "NASSE MURMELN GREIFEN", 640, u, ts - 0.3, 56, bg=WHITE)
        ch(c, "12 % SCHNELLER", 1645, u, tz - 0.25, 76)
    else:
        w = u - ta + 0.2
        wrinkly_hand(c, 300, 1250, 1.5 * pop(w, 0) + 0.01, t); hand(c, 780, 1250, 1.5 * pop(w, 0.1) + 0.01, t, mirror=True)
        text(c, "=", 545, 1230, 170, WHITE, outline=INK, ow=16)
        ch(c, "ANDERE TESTS: KEIN VORTEIL", 640, w, 0.0, 54, bg=WHITE, icon=icon_warn)
        ch(c, "DIE FORSCHUNG STREITET NOCH", 1600, w, 0.9, 50, bg=WHITE)
    team(c, u, ts)


def bonus(c, u, d, t):
    tg = rel("genauso", "bonus"); bubbles(c, t, 10, 8)
    k = pop(u, 0.0); finger_big(c, 290, 1330, 0.88 * k + 0.01, t, wrinkle=1, seed=0)
    if u > 1.2: finger_big(c, 790, 1330, 0.88 * pop(u, 1.2) + 0.01, t, wrinkle=ease_out(prog(u, 1.3, 1.4)), wet=1)
    ch(c, "LETZTES BAD", 850, u, 0.1, 46, bg=WHITE, x=290); ch(c, "NÄCHSTES BAD", 850, u, 1.2, 46, bg=WHITE, x=790)
    ch(c, "FAST DASSELBE MUSTER!", 630, u, tg - 0.3, 62)


def cta(c, u, d, t):
    tb = rel("badewanne", "cta"); td = rel("dusche", "cta"); tk = rel("kommentare", "cta"); bubbles(c, t, 16, 9)
    pulse = 1 + 0.04 * math.sin(t * 6)
    bathtub(c, 310, 1330, 0.6, t, kind="woman"); shower(c, 780, 1000, 0.95, t)
    if u > tb - 0.4: chip(c, "TEAM WANNE", 300, 800, 54, bg=YEL, scale=pop(u, tb - 0.4) * pulse)
    if u > td - 0.5: chip(c, "TEAM DUSCHE", 790, 800, 54, bg="#4dabf7", fg=WHITE, scale=pop(u, td - 0.5) * pulse)
    ch(c, "UND DU?", 620, u, 0.0, 72, bg=WHITE)
    ch(c, "SCHREIB'S IN DIE KOMMENTARE!", 1640, u, tk - 0.6, 52, bg=WHITE)


FN = {"hook": (hook, AQUA), "teaser": (teaser, BATHPINK), "nerven": (nerven, NERVE), "falten": (falten, SKINBG), "loop2": (loop2, RAISIN),
      "beweis": (beweis, WINDY), "wozu": (wozu, SAGE), "bonus": (bonus, BATHPINK), "cta": (cta, AQUA)}


def sfx_events():
    return TM.whooshes()[:6] + [(0.1, "bubbles"), (TM.at("rosinen", "hook") - 0.35, "boing"), (TM.at("höchstens", "teaser") - 0.2, "buzzer_falsch"),
            (TM.at("adern", "nerven") - 0.3, "zap"), (TM.at("durchtrennt", "beweis") - 0.1, "impact"), (TM.at("zwölf", "wozu") - 0.2, "ding_richtig"),
            (TM.at("dusche", "cta") - 0.3, "pop_1")]


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "video_noaudio.mp4")
    render(TM.scene_list(FN), WORDS, KEYS, TM.end, out, xfade=0.2)

