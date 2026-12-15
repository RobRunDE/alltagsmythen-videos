import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from anim import *
from sceneutil import Timing, bump

from objects import snowflakes, big_x
from props3 import string_lights
from props4 import sugar_cube
from props7 import (ADVENT, SKINBG, CHOCO, NERVE, choc_piece, bar, advent_calendar, pore_section, pimple_face, pimple, sugar_curve)
from props5 import tally

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; rel = TM.rel; END = TM.end


def title(c, u, l1, l2, s1=100, s2=100, y=620, col2=YEL):
    sc = 0.94 + 0.06 * ease_out(u / 0.4)
    c.save(); c.translate(W / 2, y); c.scale(sc, sc)
    text(c, l1, 0, -58, s1, WHITE, outline=INK, ow=18); text(c, l2, 0, 58, s2, col2, outline=INK, ow=18); c.restore()


def ch(c, s, y, u, start, size=56, bg=YEL, fg=INK, icon=None, x=W / 2):
    if u > start: chip(c, s, x, y, size, bg=bg, fg=fg, icon=icon, scale=pop(u, start))


KEYS = {"TÜRCHEN", "SCHOKOLADE", "PICKEL", "ALLEIN", "UNSCHULDIG", "TALG", "HAUTZELLEN", "PORE", "BAKTERIEN", "ENTZÜNDET", "HORMONEN", "GENEN",
        "ERSATZRIEGEL", "UNTERSCHIED", "HAKEN", "ZUCKER", "BLUTZUCKER", "VERDÄCHTIG", "FETTIGES", "SÜSSES", "SÜßES", "ZUSAMMENHANG", "BEWEIS",
        "JEIN", "HAUTARZT", "NEUNZEHNHUNDERTNEUNUNDSECHZIG", "FRÜH", "JA", "NEIN", "AKNE"}
LILA = ("#b69cf0", "#43227a"); MINTY = ("#a6ecd2", "#1f7a68"); NIGHTR = ("#6b2346", "#1d0718")


def team(c, u, start):
    ch(c, "SCHON MAL EIN TÜRCHEN ZU FRÜH? JA / NEIN", 470, u, start, 38, bg=WHITE)


def hook(c, u, d, t):
    ts = rel("schokolade", "hook"); tp = rel("pickel", "hook"); snowflakes(c, t, n=26, seed=3, a=0.7)
    if u < tp - 0.7:
        op = ease_out(prog(u, 0.05, 0.8))
        advent_calendar(c, W / 2, 1290, 0.98, t, open_=op)
        if u > ts:
            q = ease_in_out(prog(u, ts, 0.8)); choc_piece(c, W / 2 + 180 * q, 1300 - 120 * q, 0.95 + 0.5 * q, t, face="innocent")
    else:
        pimple_face(c, W / 2, 1230, 2.1, t, k=ease_out(prog(u, tp - 0.6, 0.6)), mood="shock", look=(0.4, -1), smear=1)
    title(c, u, "MACHT SCHOKOLADE", "PICKEL?", 88, 150)


def teaser(c, u, d, t):
    tn = rel("nicht", "teaser"); ta = rel("unschuldig", "teaser")
    ang = 0.05 * math.sin(t * 3)
    choc_piece(c, W / 2, 1180, 2.3, t, face="innocent" if u < ta - 0.4 else "worried", ang=ang)
    ch(c, "ALLEIN? NEIN.", 640, u, tn - 0.5, 76, bg=GREEN, icon=icon_check)
    ch(c, "GANZ UNSCHULDIG? AUCH NICHT.", 1600, u, ta - 0.3, 50, bg=WHITE, icon=icon_warn)


def pore(c, u, d, t):
    tt = rel("talg", "pore"); th = rel("hautzellen", "pore"); tb = rel("bakterien", "pore"); te = rel("entzündet", "pore"); tg = rel("hormonen", "pore"); tn = rel("genen", "pore")
    if u < tg - 1.4:
        pore_section(c, W / 2, 1060, 1.0, t, sebum=ease_in_out(prog(u, tt - 0.3, 1.2)), plug=ease_out(prog(u, th - 0.5, 1.0)),
                     bact=ease_out(prog(u, tb - 0.3, 0.9)), inflame=ease_in_out(prog(u, te - 0.5, 0.9)))
        lab, st, bg = ("SO ENTSTEHT EIN PICKEL", 0.0, WHITE)
        if u > te - 0.4: lab, st, bg = "ENTZÜNDUNG!", te - 0.4, "#ff6b6b"
        elif u > tb - 0.3: lab, st, bg = "3. BAKTERIEN", tb - 0.3, "#7bdc5a"
        elif u > th - 0.4: lab, st, bg = "2. TOTE HAUTZELLEN", th - 0.4, "#e8c3ad"
        elif u > tt - 0.2: lab, st, bg = "1. TALG", tt - 0.2, YEL
        ch(c, lab, 640, u, st, 64, bg=bg)
    else:
        w = u - tg + 1.4
        pimple_face(c, W / 2, 1120, 1.75 * pop(w, 0) + 0.01, t, kind="man", k=1, n=5)
        ch(c, "WIE STARK? LIEGT VOR ALLEM AN:", 640, w, 0.0, 50, bg=WHITE)
        ch(c, "HORMONEN", 1500, u, tg - 0.2, 66, x=300); ch(c, "GENEN", 1500, u, tn - 0.2, 66, bg="#4dabf7", fg=WHITE, x=800)


def studie(c, u, d, t):
    tj = rel("neunzehnhundertneunundsechzig", "studie"); te = rel("ersatzriegel", "studie"); tk = rel("kein", "studie")
    bar(c, 290, 1180, 0.95 * pop(u, 0.2) + 0.01, t and "SCHOKO")
    if u > te - 0.4: bar(c, 790, 1180, 0.95 * pop(u, te - 0.4) + 0.01, "ERSATZ", cols=("#e8c48e", "#b98a4e"), wrap="#4d7bd6")
    if u > te - 0.4: text(c, "VS" if u < tk - 0.2 else "=", 540, 1160, 110, WHITE, outline=INK, ow=14)
    ch(c, "EXPERIMENT VON 1969", 640, u, tj - 0.1, 64, bg=WHITE)
    ch(c, "KEIN UNTERSCHIED!", 1600, u, tk - 0.2, 74, bg=GREEN, icon=icon_check)
    team(c, u, te)


def loop2(c, u, d, t):
    title(c, u, "ABER: DIE SACHE", "HAT EINEN HAKEN", 96, 96, y=800)
    c.save(); c.translate(W / 2, 1230 + 14 * math.sin(t * 4)); c.rotate(0.08 * math.sin(t * 3))
    for col, w in ((INK, 74), ("#dfe6f0", 50)):
        c.move_to(40, -230); c.line_to(40, 90); c.curve_to(40, 260, -190, 260, -190, 90); c.line_to(-190, 50); c.set_line_cap(cairo.LINE_CAP_ROUND); stroke(c, col, w)
    c.restore()


def zucker(c, u, d, t):
    tf = rel("fett", "zucker"); tv = rel("verdächtig", "zucker"); tb = rel("blutzucker", "zucker"); ta = rel("talg", "zucker")
    if u < tb - 0.7:
        if u < tv - 1.4:
            bar(c, 290, 1200, 0.85, "SCHOKO"); bar(c, 790, 1200, 0.85, "ERSATZ", cols=("#e8c48e", "#b98a4e"), wrap="#4d7bd6")
            for j, x in enumerate((290, 790)):
                for k in range(3):
                    st = tf - 0.3 + k * 0.15 + j * 0.1
                    if u > st: sugar_cube(c, x - 130 + k * 130, 940, 0.55 * pop(u, st) + 0.01, t)
            ch(c, "ÄHNLICH VIEL FETT + ZUCKER", 640, u, tf - 0.6, 54)
        else:
            s = pop(u, tv - 1.4); sugar_cube(c, W / 2, 1200, 2.3 * s + 0.01, t)
            for sx in (-1, 1):  # Scheinwerfer
                c.move_to(W / 2 + sx * 520, 760); c.line_to(W / 2 + sx * 60 - 260, 1500); c.line_to(W / 2 + sx * 60 + 260, 1500); c.close_path(); fill(c, (1, 1, .7, .14))
            ch(c, "HAUPTVERDÄCHTIGER: ZUCKER", 640, u, tv - 0.5, 54, bg=RED, fg=WHITE, icon=icon_warn)
    else:
        sugar_curve(c, W / 2, 930, 0.95, t, k=ease_in_out(prog(u, tb - 0.5, 1.9)))
        pore_section(c, W / 2, 1400, 0.52, t, sebum=ease_in_out(prog(u, ta - 0.8, 1.2)), label=False)
        ch(c, "BLUTZUCKER HOCH", 590, u, tb - 0.5, 54, bg=WHITE); ch(c, "HAUT KANN MEHR TALG PRODUZIEREN", 1300, u, ta - 0.5, 46)
    team(c, u, 0.5) if u < tb - 0.7 else None


def gross(c, u, d, t):
    tf = rel("fettiges", "gross"); to = rel("öfter", "gross"); tz = rel("zusammenhang", "gross"); tb = rel("beweis", "gross")
    tally(c, W / 2, 1120, int(72 * ease_out(prog(u, 0.2, 2.0))), t, size=50)
    if u > to - 0.4:
        for i in range(72):
            if (i * 7) % 5 < 2:
                r_, k = divmod(i, 12); pimple(c, W / 2 + (k - 5.5) * 75, 1120 + (r_ - 2.5) * 95 - 24, 10, pop(u, to - 0.4 + (i % 9) * 0.05))
    ch(c, "FAST 25.000 BEFRAGTE", 640, u, 0.1, 62, bg=WHITE)
    if u < tz - 0.4: ch(c, "TÄGLICH FETTIG + SÜSS: ÖFTER AKNE", 1560, u, tf - 0.3, 48)
    else: ch(c, "ZUSAMMENHANG, KEIN BEWEIS", 1560, u, tz - 0.4, 56, bg=WHITE, icon=icon_warn)


def urteil(c, u, d, t):
    choc_piece(c, W / 2, 1330, 2.0, t, face="innocent")
    stamp(c, "JEIN", W / 2, 900, u, rel("jein", "urteil") - 0.15, col="#ff9f1a", size=260, ang=-9)


def tipp(c, u, d, t):
    tg = rel("pickel-garant", "tipp"); th = rel("hautarzt", "tipp"); ta = rel("akne", "tipp")
    if u < ta - 0.9:
        snowflakes(c, t, n=20, seed=8, a=0.6)
        advent_calendar(c, W / 2, 1290, 0.95, t, open_=ease_out(prog(u, 0.1, 0.6)))
        ch(c, "1 TÜRCHEN AM TAG? ENTSPANN DICH!", 630, u, 0.2, 48, bg=GREEN, icon=icon_check)
    else:
        w = u - ta + 0.9
        from body import person
        person(c, W / 2, 1370, 0.82, t, kind="woman", mood="happy", shirt=("#ffffff", "#cfe0ee"))
        c.arc(W / 2 + 90, 1320, 46, 0, 2 * math.pi); stroke(c, "#4d7bd6", 14)
        c.move_to(W / 2 + 90, 1274); c.curve_to(W / 2 + 80, 1170, W / 2 - 90, 1170, W / 2 - 90, 1130); stroke(c, "#4d7bd6", 12)
        ch(c, "HARTNÄCKIGE AKNE?", 600, w, 0.0, 60, bg=WHITE); ch(c, "AB ZUM HAUTARZT", 1600, u, th - 0.3, 68, icon=icon_check)


def cta(c, u, d, t):
    tf = rel("früh", "cta"); tj = rel("ja", "cta"); tn = rel("nein", "cta"); snowflakes(c, t, n=26, seed=3, a=0.7)
    advent_calendar(c, W / 2, 1330, 0.82, t, open_=0.5 + 0.5 * math.sin(t * 2.5), door_no=24)
    ch(c, "TÜRCHEN ZU FRÜH AUFGEMACHT?", 600, u, 0.6, 52, bg=WHITE)
    if u > tj - 0.2: chip(c, "JA", 330, 730, 84, bg=GREEN, scale=pop(u, tj - 0.2))
    if u > tn - 0.2: chip(c, "NEIN", 750, 730, 84, bg=RED, fg=WHITE, scale=pop(u, tn - 0.2))


FN = {"hook": (hook, ADVENT), "teaser": (teaser, LILA), "pore": (pore, NERVE), "studie": (studie, MINTY), "loop2": (loop2, NIGHTR),
      "zucker": (zucker, CHOCO), "gross": (gross, LILA), "urteil": (urteil, PLUM), "tipp": (tipp, MINTY), "cta": (cta, ADVENT)}


def sfx_events():
    return TM.whooshes()[:5] + [(0.1, "door_creak"), (TM.at("pickel", "hook") - 0.5, "boing"), (TM.at("bakterien", "pore") - 0.2, "bubbles"),
            (TM.at("kein", "studie") - 0.2, "ding_richtig"), (TM.at("verdächtig", "zucker") - 0.5, "impact"),
            (TM.at("zusammenhang", "gross") - 0.4, "pop_1"), (TM.at("jein", "urteil") - 0.1, "stempel"), (TM.at("ja", "cta") - 0.2, "pop_2")]


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "video_noaudio.mp4")
    render(TM.scene_list(FN), WORDS, KEYS, TM.end, out, xfade=0.2)

