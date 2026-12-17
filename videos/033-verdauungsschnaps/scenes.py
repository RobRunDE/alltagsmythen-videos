import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from anim import *
from sceneutil import Timing, bump
from body import person, head
from objects import big_x
from props2 import car
from props4 import snow_ground, house
from props6 import fondue_pot
from props7 import living_room
from props8 import big_stomach, _face
from props9 import CHEESE, PUB, LAB9, WALK, ROSE, shot_glass, wine_glass, cup, cheese, potato, raclette, duration_bars, walker

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; rel = TM.rel; END = TM.end


def title(c, u, l1, l2, s1=100, s2=100, y=620, col2=YEL):
    sc = 0.94 + 0.06 * ease_out(u / 0.4)
    c.save(); c.translate(W / 2, y); c.scale(sc, sc)
    text(c, l1, 0, -58, s1, WHITE, outline=INK, ow=18); text(c, l2, 0, 58, s2, col2, outline=INK, ow=18); c.restore()


def ch(c, s, y, u, start, size=56, bg=YEL, fg=INK, icon=None, x=W / 2):
    if u > start: chip(c, s, x, y, size, bg=bg, fg=fg, icon=icon, scale=pop(u, start))


KEYS = {"RACLETTE", "KÄSE", "KARTOFFELN", "PLATZT", "SCHNAPS", "MAGEN", "ANDERES", "ZÜRICH", "ZWANZIG", "KÄSEFONDUE", "WEIßWEIN", "WEISSWEIN", "KIRSCHSCHNAPS", "TEE", "WASSER", "ALKOHOL", "ANDERTHALBMAL", "MYTHOS", "NICHT",
        "BREMST", "WARUM", "GUT", "ENTSPANNT", "WARM", "DRUCK", "LANGSAMER", "KRÄUTERLIKÖR", "NICHTS", "ESPRESSO", "SPAZIERGANG", "SCHNELLER", "JACKE", "FLASCHE"}
WARMB = ("#ff9a6b", "#7d2a2a"); NIGHTB = ("#5b6fd0", "#161c4a")


def team(c, u, start):
    ch(c, "TEAM SCHNAPS ODER SPAZIERGANG?", 470, u, start, 44, bg=WHITE)


def flakes(c, t, n=36):
    from objects import snowflakes
    snowflakes(c, t, n)


def hook(c, u, d, t):
    tk = rel("käse", "hook"); tq = rel("kartoffeln", "hook"); tp = rel("platzt", "hook"); ts = rel("schnaps", "hook")
    if u < tp - .4:
        raclette(c, W / 2, 1330, 1.28, t); cheese(c, 260, 950, .85 * pop(u, tk - .25) + .001, t, "happy"); potato(c, 760, 960, 1.05 * pop(u, tq - .2) + .001, .2); potato(c, 900, 1010, .8 * pop(u, tq) + .001, -.3)
    elif u < ts - .9:
        person(c, W / 2, 1500, .95, t, kind="man", mood="shock", shirt=("#4dabf7", "#1c6fb8")); r = 250 * (1 + .05 * math.sin(t * 9)) * pop(u, tp - .4)
        c.save(); c.translate(W / 2, 1590); c.scale(1, .86); c.arc(0, 0, r, 0, 2 * math.pi); c.restore(); fill_keep(c, "#3f97e0"); stroke(c, INK, 10); c.arc(W / 2, 1640, 12, 0, 2 * math.pi); fill(c, INK); ch(c, "PLATZ-ALARM!", 1500, u, tp - .1, 70, bg=RED, fg=WHITE)
    else:
        k = pop(u, ts - .9); shot_glass(c, W / 2, 1290, 1.45 * k, t, face="happy", arms=.6 + .4 * math.sin(t * 7)); ch(c, "„ICH RÄUM AUF!“", 1690, u, ts, 80, bg=WHITE)
    title(c, u, "SCHNAPS NACH DEM ESSEN:", "HILFT DAS?", 72, 138, y=650)


def teaser(c, u, d, t):
    ta = rel("ganz", "teaser")
    big_stomach(c, W / 2, 1180, 1.25, t, full=.85, mood="shock" if u > ta else "happy", shake=.5 * (u > ta))
    k = ease_in_out(prog(u, .1, 1.0)); shot_glass(c, 590, 690, .5, t, lvl=.75 * (1 - k), ang=-.3 - 1.6 * k)
    if .45 < k < .999: c.move_to(492, 725); c.curve_to(440, 730, 430, 760, 428, 1050); c.set_line_cap(cairo.LINE_CAP_ROUND); stroke(c, "#ffe9a8", 22)
    ch(c, "IM MAGEN PASSIERT WAS ANDERES!", 1660, u, ta - .5, 56)


def studie(c, u, d, t):
    tz = rel("zwanzig", "studie"); tm = rel("mal", "studie"); tk = rel("kirschschnaps", "studie"); tt = rel("tee", "studie"); tw = rel("wasser", "studie")
    if u < tm - .25:
        fondue_pot(c, W / 2, 1360, 1.3, t); ch(c, "STUDIE AUS ZÜRICH", 620, u, .25, 72, bg=WHITE); ch(c, "20 LEUTE, KÄSEFONDUE", 740, u, tz - .2, 64)
        for j in range(20):
            if u > tz - .2 + j * .04: x, y = 125 + (j % 10) * 92, 1730 + (j // 10) * 95; c.arc(x, y - 24, 22, 0, 2 * math.pi); fill(c, WHITE); c.arc(x, y + 42, 34, math.pi, 2 * math.pi); fill(c, WHITE)
        return
    rrect(c, 50, 760, 470, 830, 50); fill(c, (1, .23, .28, .42)); wine_glass(c, 200, 1080, 1.0 * pop(u, rel("weißwein", "studie") - .25), t); shot_glass(c, 390, 1190, .5 * pop(u, tk - .25), t, col="#fff5d6"); ch(c, "WEIN + SCHNAPS", 1480, u, rel("weißwein", "studie") - .2, 46, bg=WHITE, x=285)
    if u > tt - .4:
        rrect(c, 560, 760, 470, 830, 50); fill(c, (.18, .82, .48, .42)); cup(c, 690, 1130, .6 * pop(u, tt - .25), t, drink="#9a4a1a")
        from props6 import water_glass
        k = pop(u, tw - .25)
        if k > .01: water_glass(c, 935, 1180, .68 * k, t=t)
        ch(c, "TEE + WASSER", 1480, u, tt - .2, 46, bg=WHITE, x=795)
    ch(c, "WER VERDAUT SCHNELLER?", 640, u, tm - .1, 64)


def ergebnis(c, u, d, t):
    ta = rel("alkohol", "ergebnis"); tm = rel("anderthalbmal", "ergebnis"); th = rel("halb", "ergebnis")
    big_stomach(c, W / 2, 1480, .78, t, full=1 - .5 * ease_in_out(prog(u, ta - .2, d - ta - .2)), mood="sleepy")
    duration_bars(c, W / 2, 800, 1.0, ease_out(prog(u, .1, ta + .2)), ease_in_out(prog(u, ta - .1, tm - ta + .7)))
    ch(c, "BIS DER MAGEN HALB LEER IST", 610, u, 0.0, 54, bg=WHITE); ch(c, "1,5-MAL SO LANG!", 1180, u, tm + .2, 84)


def urteil(c, u, d, t):
    tb = rel("bremst", "urteil"); shot_glass(c, W / 2, 1330, 1.35, t, face="grim" if u > rel("räumt", "urteil") - .2 else "shock", arms=.9, lvl=.7)
    stamp(c, "MYTHOS", W / 2, 800, u, rel("mythos", "urteil") - .15, col=RED, size=176, ang=-9)
    ch(c, "ER BREMST EHER!", 1690, u, tb - .25, 84, bg=YEL)


def loop2(c, u, d, t):
    person(c, W / 2, 1560, 1.0, t, kind="man", mood="happy", shirt=("#ffb03a", "#c86a14"), xray=1, organ_kw={"stomach_hi": .6 + .4 * math.sin(t * 6)}); title(c, u, "WARUM FÜHLT ER SICH", "DANN SO GUT AN?", 80, 104, y=690)


def warum(c, u, d, t):
    tm = rel("muskeln", "warum"); tw = rel("warm", "warum"); td = rel("druck", "warum"); ta = rel("aber", "warum"); tl = rel("langsamer", "warum")
    if u < ta - .25:
        g = 1 + .10 * ease_in_out(prog(u, tm - .2, .8)); k = ease_out(prog(u, tw - .3, .6)); rg = cairo.RadialGradient(W / 2, 1180, 50, W / 2, 1180, 520); rg.add_color_stop_rgba(0, 1, .5, .1, .8 * k); rg.add_color_stop_rgba(1, 1, .5, .1, 0); c.set_source(rg); c.paint()
        big_stomach(c, W / 2, 1180, 1.12 * g, t, full=.8, mood="happy" if u < tw else "sleepy")
        if u < tw - .4: ch(c, "ALKOHOL ENTSPANNT DEN MAGEN", 620, u, rel("entspannt", "warum") - .2, 56)
        elif u < td - .35: ch(c, "WOHLIG WARM", 620, u, tw - .3, 84, bg="#ffb03a")
        else: ch(c, "DRUCK LÄSST KURZ NACH", 620, u, td - .3, 68, bg=GREEN, icon=icon_check)
    else:
        big_stomach(c, W / 2, 1130, 1.1, t, full=.85, mood="sleepy")
        for j in range(3): ph = (t * .5 + j / 3) % 1; text(c, "Z", 760 + 70 * ph + j * 20, 900 - 190 * ph, 70 + 50 * ph, (1, 1, 1, 1 - ph), outline=(.08, .08, .08, 1 - ph), ow=10)
        ch(c, "ABER: ER SCHIEBT LANGSAMER", 620, u, ta - .1, 58, bg=RED, fg=WHITE, icon=icon_warn)
        c.move_to(250, 1620); c.line_to(250 + 560, 1620); stroke(c, (1, 1, 1, .35), 26); x = 250 + 130 * ((u - ta) / max(.5, d - ta)); c.set_line_cap(cairo.LINE_CAP_ROUND); c.move_to(250, 1620); c.line_to(x, 1620); stroke(c, YEL, 26); text(c, "WEITER GEHT'S … IRGENDWANN", W / 2, 1690, 44, WHITE, outline=INK, ow=10)
    team(c, u, .6)


def tipp(c, u, d, t):
    tk = rel("kräuterlikör", "tipp"); t1 = rel("nichts", "tipp"); te = rel("espresso", "tipp"); t2 = TM.wt("nichts", TM.at("espresso", "tipp")) - TM.st["tipp"][0]; tn = rel("nur", "tipp"); ts = rel("spaziergang", "tipp")
    if u < tn - .2:
        if u < tk - .35: big_stomach(c, W / 2, 1220, 1.15, t, full=.8, mood="shock"); ch(c, "WAS HILFT WIRKLICH?", 640, u, 0.0, 76); return
        shot_glass(c, 290, 1120, .95 * pop(u, tk - .3), t, col="#6a8f2a", face="happy" if u < t1 else "grim"); ch(c, "KRÄUTERLIKÖR", 1440, u, tk - .2, 52, bg=WHITE, x=290)
        if u > t1 - .1: big_x(c, 290, 1120, 170, a=clamp((u - t1 + .1) * 6))
        cup(c, 780, 1150, 1.05 * pop(u, te - .3), t); ch(c, "ESPRESSO", 1440, u, te - .2, 52, bg=WHITE, x=790)
        if u > t2 - .1: big_x(c, 780, 1120, 170, a=clamp((u - t2 + .1) * 6))
        ch(c, "IM TEST: KEIN EFFEKT", 640, u, t1 - .1, 66, bg=RED, fg=WHITE)
    elif u < ts - .5:
        big_stomach(c, W / 2, 1290, 1.15, t, full=.85 - .6 * ease_in_out(prog(u, tn, ts - tn)), mood="happy"); ch(c, "NUR EINS MACHTE IHN", 620, u, tn - .1, 66, bg=WHITE); ch(c, "SCHNELLER LEER …", 735, u, tn + .5, 72)
    else: street(c, u, t); ch(c, "EIN SPAZIERGANG!", 640, u, ts - .3, 92, bg=GREEN)
    team(c, u, tk)


def street(c, u, t):
    off = (t * 150) % 1500
    for j, x in enumerate((0, 500, 1000, 1500)): house(c, (x - off + 400) % 2000 - 300, 1480, .85 + .1 * (j % 2), t, wall=(("#e8a46a", "#b8673a"), ("#7fb0e0", "#3f6fa8"), ("#e07a8a", "#a33a50"), ("#a8d08a", "#5f8f45"))[j])
    c.rectangle(0, 1480, W, H); fill(c, "#e8f2fb"); c.rectangle(0, 1600, W, H); fill(c, "#b9cbe0"); flakes(c, t)
    walker(c, 360, 1700, .95, t, "man"); walker(c, 740, 1710, .95, t + .3, "woman", jacket=("#9b6bf0", "#5a35a8"), scarf_="#ff9fb8")


def cta(c, u, d, t):
    tb = rel("bist", "cta"); ts = rel("schnaps", "cta"); tw = rel("spaziergang", "cta"); tp = rel("schick", "cta")
    if u < tb - .3: street(c, u, t); ch(c, "JACKE AN UND LOS!", 640, u, 0.0, 84)
    elif u < tp - .3:
        shot_glass(c, 280, 1180, .95 * (1 + .04 * math.sin(t * 8)), t, face="happy", arms=1); walker(c, 800, 1480, .9, t, "woman", jacket=("#9b6bf0", "#5a35a8"), scarf_="#ff9fb8")
        ch(c, "WELCHES TEAM BIST DU?", 640, u, tb - .2, 68, bg=WHITE); ch(c, "SCHNAPS", 1590, u, ts - .2, 78, x=280); ch(c, "SPAZIERGANG", 1590, u, tw - .2, 66, bg=GREEN, x=780)
    else:
        person(c, 400, 1540, .7, t, kind="man", mood="happy", shirt=("#ff6b5a", "#a81f2c"), hand_up=.85)
        from props import bottle
        bottle(c, 955, 1060 + 8 * math.sin(t * 6), 1.2, .12); ch(c, "SCHICK DAS DEM", 620, u, tp - .2, 70, bg=WHITE); ch(c, "FLASCHEN-HOLER!", 735, u, tp + .3, 80)


FN = {"hook": (hook, CHEESE), "teaser": (teaser, WARMB), "studie": (studie, LAB9), "ergebnis": (ergebnis, NIGHTB), "urteil": (urteil, PLUM), "loop2": (loop2, PUB), "warum": (warum, ROSE), "tipp": (tipp, WALK), "cta": (cta, WALK)}


def sfx_events():
    return TM.whooshes()[:5] + [(0.0, "pop_1"), (TM.at("platzt", "hook") - .3, "boing"), (TM.at("schnaps", "hook") - .8, "glass_clink"), (TM.at("in", "teaser"), "gulp"), (TM.at("anderthalbmal", "ergebnis") + .1, "pop_2"),
            (TM.at("mythos", "urteil") - .1, "stempel"), (TM.at("nichts", "tipp") - .05, "buzzer_falsch"), (TM.at("spaziergang", "tipp") - .2, "ding_richtig"), (TM.at("schnaps", "cta") - .1, "pop_1")]


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "video_noaudio.mp4")
    render(TM.scene_list(FN), WORDS, KEYS, TM.end, out, xfade=0.2)
