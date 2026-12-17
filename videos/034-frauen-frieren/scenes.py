import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from anim import *
from sceneutil import Timing, bump
from body import person, head
from props import hand
from props2 import radiator
from props3 import thermometer
from props6 import wind_lines
from props8 import open_window
from objects import thermal_body, snowflakes
from props9 import HEATCOLD, REDWARM, LAB9, MELLOW, blanket_woman, biceps, puffer, climate_room, walker

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; rel = TM.rel; END = TM.end


def title(c, u, l1, l2, s1=100, s2=100, y=620, col2=YEL):
    sc = 0.94 + 0.06 * ease_out(u / 0.4)
    c.save(); c.translate(W / 2, y); c.scale(sc, sc)
    text(c, l1, 0, -58, s1, WHITE, outline=INK, ow=18); text(c, l2, 0, 58, s2, col2, outline=INK, ow=18); c.restore()


def ch(c, s, y, u, start, size=56, bg=YEL, fg=INK, icon=None, x=W / 2):
    if u > start: chip(c, s, x, y, size, bg=bg, fg=fg, icon=icon, scale=pop(u, start))


KEYS = {"DECKE", "FENSTER", "FRIEREN", "FRAUEN", "SCHNELLER", "KLISCHEE", "EINBILDUNG", "NICHT", "MITTE", "HÄNDE", "FÜßE", "FÜSSE", "WENIGER", "BLUT", "ANDERTHALB", "KÄLTER", "MUSKELN", "HEIZUNG", "MEHR", "VERRÜCKT", "SIEBZEHN",
        "GLEICH", "SPÄTER", "KÖRPERFETT", "JACKE", "GROß", "GROSS", "FETT", "JEIN", "EHER", "KÖRPER", "GESCHLECHT", "SIE", "ER", "FROSTBEULE"}
GOLD = ("#ffd98a", "#b8741c"); TEALB = ("#5fcfc4", "#0e4a55"); VIO = ("#9a86f0", "#2b1c66")


def team(c, u, start):
    ch(c, "WER FRIERT ZUERST: SIE ODER ER?", 470, u, start, 44, bg=WHITE)


def he(c, x, y, s, t, **kw): person(c, x, y, s, t, kind="man", **{"mood": "happy", "shirt": ("#ffb03a", "#c86a14"), **kw})
def she(c, x, y, s, t, **kw): person(c, x, y, s, t, kind="woman", **{"mood": "worried", "shirt": ("#ff7fa6", "#c2336a"), **kw})


def hook(c, u, d, t):
    tr = rel("reißt", "hook"); tf = rel("frieren", "hook")
    o = .25 + .75 * ease_out(prog(u, tr - .1, .35)); open_window(c, 760, 1060, 400, 400, t, open_=o, blow=1.4 * o); wind_lines(c, t, .9 * o, 850, 1600, 9, speed=1.6, d=-1); snowflakes(c, t * 1.5, 26)
    he(c, 800, 1640, .62, t + 1, hand_up=.9 * ease_out(prog(u, tr - .4, .4))); blanket_woman(c, 300, 1330, .82, t + 1, shiver=.5 + o)
    title(c, u, "FRIEREN FRAUEN", "WIRKLICH SCHNELLER?", 104, 90, y=640)


def teaser(c, u, d, t):
    ts = rel("schuld", "teaser")
    if u < ts - .4: blanket_woman(c, W / 2, 1150, 1.15, t, shiver=1); ch(c, "KEINE EINBILDUNG!", 640, u, rel("nicht", "teaser") - .4, 84, bg=GREEN, icon=icon_check)
    else:
        for j, (x, f) in enumerate(((300, she), (780, he))): f(c, x, 1530, .72, t, mood="shock")
        text(c, "?", W / 2, 1000, 330 * pop(u, ts - .4) + .5, YEL, outline=INK, ow=26); ch(c, "ABER WARUM DANN?", 640, u, ts - .3, 80, bg=WHITE)


def haende(c, u, d, t):
    tm = rel("mitte", "haende"); th = rel("hände", "haende"); tf = rel("frauenhände", "haende"); ta = rel("anderthalb", "haende")
    if u < tf - .25:
        k = ease_in_out(prog(u, .4, th - .1)); thermal_body(c, W / 2, 1290, .86, t, head=.85, torso=.95, arms=.8 - .72 * k, legs=.8 - .72 * k); snowflakes(c, t, 30)
        ch(c, "ERST DIE MITTE WARM HALTEN", 620, u, tm - .5, 58) if u < th - .2 else ch(c, "HÄNDE + FÜSSE: WENIGER BLUT", 620, u, th - .2, 56, bg="#6fd0ff")
        if u > th:
            for j in range(4): ph = (t * .9 + j / 4) % 1; a = 1 - ph; [(c.arc(W / 2 + sx * (300 - 190 * ph), 1420 - 260 * ph, 13, 0, 2 * math.pi), fill(c, (1, .25, .25, a))) for sx in (-1, 1)]
    else:
        hand(c, 300, 1240, 1.45, t, col=("#f6b08a", "#c9683f")); hand(c, 780, 1240, 1.45, t, mirror=True, col=("#9fd3f5", "#3f80b8"))
        ch(c, "ER", 1580, u, tf - .2, 80, x=300); ch(c, "SIE", 1580, u, tf - .1, 80, bg="#6fd0ff", x=780)
        ch(c, "FRAUENHÄNDE IM SCHNITT", 620, u, tf - .1, 60, bg=WHITE); ch(c, "RUND 1,5 °C KÄLTER", 740, u, ta - .2, 78, bg="#6fd0ff")


def muskeln(c, u, d, t):
    tz = rel("heizung", "muskeln"); tm = rel("männer", "muskeln"); tx = rel("mehr", "muskeln")
    if u < rel("davon", "muskeln") - .35:
        biceps(c, W / 2 + 40, 1210, 1.1, t, heat=ease_out(prog(u, .2, .7)))
        k = pop(u, tz - .35)
        if k > .01: radiator(c, W / 2, 1620, .95 * k, 1, t)
        ch(c, "MUSKELN = HEIZUNG", 640, u, rel("muskeln", "muskeln") - .1, 80)
    else:
        k = ease_out(prog(u, tm - .4, .8)); she(c, 290, 1440, .62, t); he(c, 790, 1440, .62, t)
        for x, z in ((290, .42), (790, .42 + .24 * k)): c.arc(x, 1560, 560 * z * .72, 0, 2 * math.pi); fill_keep(c, "#3a1440"); stroke(c, WHITE, 8); biceps(c, x + 18 * z, 1620, z, t, heat=z * 1.5, skin="a")
        ch(c, "IM SCHNITT MEHR MUSKELN", 640, u, tx - .9, 62)


def loop2(c, u, d, t):
    s = 1 + .05 * math.sin(t * 10)
    for j in range(14): a = j * math.pi / 7 + t * .5; c.move_to(W / 2, 1200); c.line_to(W / 2 + 1500 * math.cos(a), 1200 + 1500 * math.sin(a)); c.line_to(W / 2 + 1500 * math.cos(a + .22), 1200 + 1500 * math.sin(a + .22)); c.close_path(); fill(c, (1, 1, 1, .10))
    he(c, W / 2, 1620, .95 * s, t, mood="shock"); title(c, u, "KLARER FALL?" if u < rel("nein", "loop2") - .1 else "NEIN! JETZT WIRD'S", "" if u < rel("nein", "loop2") - .1 else "VERRÜCKT!", 110 if u < rel("nein", "loop2") - .1 else 92, 150, y=700)


def studie(c, u, d, t):
    tw = rel("warm", "studie"); t7 = rel("siebzehn", "studie"); tg = rel("gleich", "studie"); tk = rel("körper", "studie"); ts = rel("später", "studie")
    temp = 24 + 7 * ease_in_out(prog(u, tw - .8, .7)) - 14 * ease_in_out(prog(u, t7 - .9, 1.1)) if u < tk - .2 else 24 - 2.1 * ease_in_out(prog(u, tk, ts - tk + .4))
    climate_room(c, t, temp, y1=2040)
    cold = u > t7 - .3; sh = 5 * math.sin(t * 45) * (cold and u < tk)
    she(c, 320 + sh, 1500, .56, t, mood="worried" if cold else "happy"); he(c, 760 - sh, 1500, .56, t, mood="worried" if cold else "happy")
    if cold and u < tk: snowflakes(c, t, 24)
    if u < tw - .8: ch(c, "EXPERIMENT IN DEN USA", 620, u, .1, 68, bg=WHITE)
    elif u < tg - 1.2: ch(c, "VON WARM BIS 17 GRAD", 620, u, tw - .7, 68)
    elif u < tk - .2: ch(c, "BEIDE FRIEREN FAST GLEICH!", 620, u, tg - .6, 62)
    else:
        ch(c, "FRAUEN-KÖRPER HEIZT", 600, u, tk - .1, 62, bg=WHITE); ch(c, "SOGAR SPÄTER NACH", 712, u, ts - .5, 68)
        for x, lab, on in ((320, "AB CA. 22 °C", ts - .2), (760, "AB CA. 23 °C", ts - .6)): ch(c, lab, 1680, u, on, 50, bg="#ffb03a", x=x)
    team(c, u, tw)


def grund(c, u, d, t):
    tk = rel("körperfett", "grund"); tj = rel("jacke", "grund"); te = rel("entscheidend", "grund"); tg = rel("groß", "grund"); tm = rel("muskeln", "grund"); tf = rel("fett", "grund")
    if u < te - .25:
        snowflakes(c, t, 34); puffer(c, W / 2, 1200, 1.35 * pop(u, tk - .3) * (1 + .015 * math.sin(t * 5)), t); ch(c, "KÖRPERFETT HÄLT WARM", 640, u, tk - .2, 70, bg=WHITE); ch(c, "WIE EINE JACKE", 1660, u, tj - .3, 78)
    else:
        for x, s, kd, sh, sk in ((170, .40, "woman", ("#ff7fa6", "#c2336a"), "a"), (410, .56, "man", ("#ffb03a", "#c86a14"), "c"), (670, .48, "woman", ("#9b6bf0", "#5a35a8"), "b"), (910, .42, "man", ("#4dabf7", "#1c6fb8"), "a")): person(c, x, 1560 - 760 * s + 120, s, t + x, kind=kd, mood="happy", shirt=sh, skin=sk)
        c.rectangle(0, 1676, W, 300); fill(c, "#7a4f18")
        ch(c, "WAS WIRKLICH ZÄHLT:", 590, u, te - .1, 58, bg=WHITE); ch(c, "GRÖSSE", 720, u, tg - .2, 62, x=210, bg="#8fe3ff"); ch(c, "MUSKELN", 720, u, tm - .2, 62, x=540, bg="#ff9d76"); ch(c, "FETT", 720, u, tf - .2, 62, x=855)
    team(c, u, 0)


def urteil(c, u, d, t):
    ti = rel("schnitt", "urteil"); ta = rel("aber", "urteil"); tg = rel("geschlecht", "urteil")
    she(c, 290, 1560, .68, t, mood="happy"); he(c, 790, 1560, .68, t); stamp(c, "JEIN", W / 2, 760, u, rel("jein", "urteil") - .15, col="#ff9f1a", size=200, ang=-8)
    if u < ta - .2: ch(c, "IM SCHNITT: FRAUEN EHER", 1640, u, ti - .2, 66, bg="#6fd0ff")
    else: ch(c, "ABER: DEIN KÖRPER ZÄHLT!", 1640, u, ta, 66)


def cta(c, u, d, t):
    ts = rel("sie", "cta"); te = rel("er", "cta"); tm = rel("markier", "cta")
    if u < tm - .3:
        blanket_woman(c, 290, 1180, .72, t, shiver=1 if u > ts else .2); blanket_woman(c, 790, 1180, .72, t, shiver=1 if u > te else .2, kind="man", col=("#ffcf6b", "#c2741a"))
        ch(c, "WER FRIERT BEI EUCH ZUERST?", 620, u, 0.0, 58, bg=WHITE); ch(c, "SIE", 1660, u, ts - .2, 100, bg="#ff9fb8", x=290); ch(c, "ER", 1660, u, te - .2, 100, x=790)
    else:
        blanket_woman(c, W / 2, 1160, 1.2, t, shiver=1.4, mood="shock"); snowflakes(c, t, 40); ch(c, "MARKIER DIE", 600, u, tm - .2, 72, bg=WHITE); ch(c, "GRÖSSTE FROSTBEULE!", 720, u, tm + .2, 78, bg="#6fd0ff")


FN = {"hook": (hook, HEATCOLD), "teaser": (teaser, MELLOW), "haende": (haende, NAVY), "muskeln": (muskeln, REDWARM), "loop2": (loop2, VIO), "studie": (studie, TEALB), "grund": (grund, GOLD), "urteil": (urteil, PLUM), "cta": (cta, HEATCOLD)}


def sfx_events():
    return TM.whooshes()[:5] + [(0.0, "whoosh_2"), (TM.at("reißt", "hook"), "wind"), (TM.at("anderthalb", "haende") - .1, "pop_1"), (TM.at("heizung", "muskeln") - .3, "pop_2"), (TM.at("verrückt", "loop2") - .1, "impact"),
            (TM.at("gleich", "studie") - .3, "crowd_gasp"), (TM.at("jein", "urteil") - .1, "stempel"), (TM.at("sie", "cta") - .1, "pop_1"), (TM.at("er", "cta") - .1, "pop_2")]


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "video_noaudio.mp4")
    render(TM.scene_list(FN), WORDS, KEYS, TM.end, out, xfade=0.2)
