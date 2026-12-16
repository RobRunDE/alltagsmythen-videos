import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from anim import *
from sceneutil import Timing, bump
from body import person
from objects import big_x, beanie, snowflakes
from props import clock
from props2 import car
from props3 import thermometer
from props4 import snow_ground, snowball, frost_overlay
from props6 import water_glass
from props8 import (SNOWROSE, ICE, DUSTY, snow_pile, mitten_snow, flake_net, cold_chamber, dog, skyline, salt_bag)

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; rel = TM.rel; END = TM.end


def title(c, u, l1, l2, s1=100, s2=100, y=620, col2=YEL):
    sc = 0.94 + 0.06 * ease_out(u / 0.4)
    c.save(); c.translate(W / 2, y); c.scale(sc, sc)
    text(c, l1, 0, -58, s1, WHITE, outline=INK, ow=18); text(c, l2, 0, 58, s2, col2, outline=INK, ow=18); c.restore()


def ch(c, s, y, u, start, size=56, bg=YEL, fg=INK, icon=None, x=W / 2):
    if u > start: chip(c, s, x, y, size, bg=bg, fg=fg, icon=icon, scale=pop(u, start))


KEYS = {"KIND", "SCHNEE", "HARMLOS", "JEDER", "SAUBER", "NETZ", "SCHMUTZ", "LABOR", "AUTOABGASEN", "EINER", "STUNDE", "SCHADSTOFFE", "FRISCHEM", "SAUBEREM",
        "ENTWARNUNG", "JEIN", "WELCHEN", "GELBEN", "STRASSE", "STRAßE", "ABGASE", "STREUSALZ", "ERBRECHEN", "DURCHFALL", "GROSSSTADT", "GROßSTADT", "KLEINEN", "KINDERN",
        "DURST", "MINERALSTOFFE", "KÜHLEN", "FRISCH", "WEISS", "WEIß", "JA", "NEIN"}
DUSK = ("#7c8fd8", "#1d2559"); LABM = ("#7fd8d0", "#175a68"); MINTY = ("#8fe0b0", "#1c6a52"); COLDB = ("#5fa8e8", "#123a78"); CITY = ("#f2a38a", "#4a2a5e")


def team(c, u, start):
    ch(c, "SCHNEE PROBIERT: JA ODER NEIN?", 470, u, start, 44, bg=WHITE)


def hook(c, u, d, t):
    th = rel("harmlos", "hook"); tj = rel("jeder", "hook")
    snow_ground(c, 1560, t); snowflakes(c, t, 36)
    person(c, 400, 1490, 0.86, t + 1, kind="kid", mood="happy", mouth=0.55 + 0.4 * abs(math.sin(t * 3)), look=(1, 0.4), shirt=("#4dabf7", "#1c5fa8")); beanie(c, 400, 950, 0.82, col=("#ffd43b", "#e08a12"))
    k = ease_in_out(prog(u, 0.0, 1.0)); mitten_snow(c, 830 - 130 * k, 1290 + 10 * math.sin(t * 3), 0.85, t)
    if u > tj - 0.3:
        c.save(); c.translate(W / 2, 1590); c.rotate(-0.08); chip(c, "ABER NICHT JEDER!", 0, 0, 86, bg=RED, fg=WHITE, scale=pop(u, tj - 0.3)); c.restore()
    elif u > th - 0.4: ch(c, "EIN BISSCHEN: MEIST HARMLOS", 1590, u, th - 0.4, 52, bg=GREEN, icon=icon_check)
    title(c, u, "SCHNEE ESSEN:", "GEFÄHRLICH?", 108, 124)


def netz(c, u, d, t):
    tf = rel("fallen", "netz"); tn = rel("netz", "netz"); ts = rel("schmutz", "netz")
    q = prog(u, tf - 0.3, 3.0)
    for k in range(40):
        a = (k * 2.399); r0 = 260 + (k * 97) % 420; z = ease_in_out(prog(u, ts - 0.9 + (k % 8) * 0.12, 0.9))
        x, y = W / 2 + r0 * math.cos(a) * (1 - 0.7 * z), 1150 + r0 * 1.1 * math.sin(a) * (1 - 0.7 * z) - ((t * 90 * (1 - z)) % 60)
        c.arc(x, y, 8 + k % 9, 0, 2 * math.pi); fill_keep(c, "#4a4038"); stroke(c, "#a89a8a", 3)
    flake_net(c, W / 2, 1150 + 14 * math.sin(t * 2), 330, t, caught=ease_out(prog(u, ts - 0.4, 1.4)), net=ease_out(prog(u, tn - 0.6, 0.6)))
    if u < tn - 0.6: ch(c, "SAUBER? VON WEGEN!", 620, u, 0.4, 70, bg=WHITE)
    else: ch(c, "FLOCKE = FANGNETZ", 620, u, tn - 0.5, 74)
    ch(c, "FEINSTAUB & ABGASE", 1620, u, ts - 0.1, 62, bg="#4a4038", fg=WHITE)


def labor(c, u, d, t):
    ta = rel("autoabgasen", "labor"); te = rel("einer", "labor"); tm = rel("mehr", "labor")
    cold_chamber(c, 585, 1180, 1.12, t, gas=ease_out(prog(u, ta - 0.3, 0.8)), dirt=ease_in_out(prog(u, te, tm - te + 0.4)))
    if u < te - 0.3: ch(c, "IM LABOR GETESTET", 620, u, 0.2, 68, bg=WHITE); ch(c, "ABGASE REIN", 760, u, ta - 0.2, 56, bg="#4a4038", fg=WHITE)
    else:
        clock(c, 230, 800, 120, t, label="1", sweep=ease_in_out(prog(u, te - 0.2, 1.0)), unit="STD", scale=pop(u, te - 0.3))
        ch(c, "VIEL MEHR SCHADSTOFFE", 620, u, tm - 0.5, 64, bg=RED, fg=WHITE, icon=icon_warn)


def hand_(c, u, d, t):
    tf = rel("frischem", "hand"); te = rel("entwarnung", "hand")
    snowflakes(c, t, 26); mitten_snow(c, W / 2, 1230, 1.6, t)
    for k in range(5): sparkle(c, 260 + k * 140, 860 + 60 * math.sin(k * 2), 34 * (0.6 + 0.4 * math.sin(t * 5 + k)), WHITE)
    if u < te - 0.4: ch(c, "KLEINE MENGE, FRISCH & SAUBER", 620, u, tf - 1.0, 54, bg=WHITE)
    else: ch(c, "MEIST UNPROBLEMATISCH", 620, u, te - 0.4, 60, bg=GREEN, icon=icon_check)


def urteil(c, u, d, t):
    snowball(c, W / 2, 1300, 250, t); snowflakes(c, t, 30)
    for sx in (-1, 1): c.arc(W / 2 + sx * 80, 1270, 22, 0, 2 * math.pi); fill(c, INK)
    c.arc(W / 2, 1320, 70, 0.15 * math.pi, 0.85 * math.pi); c.set_line_cap(cairo.LINE_CAP_ROUND); stroke(c, INK, 16)
    stamp(c, "JEIN", W / 2, 820, u, rel("jein", "urteil") - 0.15, col="#ff9f1a", size=210, ang=-9)


def loop2(c, u, d, t):
    for x, k, n in ((200, "clean", 0), (540, "yellow", 1), (880, "dirty", 2)): snow_pile(c, x, 1300 + 12 * math.sin(t * 4 + n), 0.62 * pop(u, 0.06 * n) + 0.01, t, k); text(c, "?", x, 1020, 130, YEL, outline=INK, ow=16)
    title(c, u, "WELCHEN LÄSST", "DU LIEGEN?", 108, 124, y=740)


def tabu(c, u, d, t):
    tg = rel("gelben", "tabu"); ts = rel("straße", "tabu"); ta = rel("abgase", "tabu"); tz = rel("streusalz", "tabu"); te = rel("erbrechen", "tabu")
    if u < ts - 0.8:
        snow_ground(c, 1480, t, 0.4); snow_pile(c, 700, 1500, 1.15, t, "yellow"); dog(c, 290, 1500, 0.85, t, flip=True)
        ch(c, "GELB? NIEMALS!", 640, u, tg - 0.2, 84); 
        if u > tg + 0.2: big_x(c, 700, 1340, 170, a=clamp((u - tg - 0.2) * 5))
    elif u < te - 1.2:
        c.rectangle(0, 1440, W, H); fill(c, "#3d4350")
        for k in range(6): rrect(c, (k * 260 - t * 420) % 1560 - 240, 1580, 140, 22, 8); fill(c, WHITE)
        snow_pile(c, 250, 1440, 0.95, t, "dirty"); snow_pile(c, 830, 1440, 0.95, t, "dirty"); car(c, 560, 1560, 1.0, t)
        for k in range(7): ph = (t * 0.8 + k / 7) % 1; c.arc(330 - ph * 280, 1500 - ph * 130, 20 + 60 * ph, 0, 2 * math.pi); fill(c, (0.2, 0.2, 0.22, 0.5 * (1 - ph)))
        if u < tz - 0.2: ch(c, "AN DER STRASSE: TABU", 620, u, ts - 0.6, 66, bg=RED, fg=WHITE, icon=icon_x)
        else: ch(c, "ABGASE + STREUSALZ", 620, u, tz - 0.2, 68, bg=WHITE)
        if u > tz - 0.2: salt_bag(c, W / 2, 980, 0.95 * pop(u, tz - 0.2) + 0.01, t)
    else:
        person(c, W / 2, 1430, 0.95, t, kind="kid", mood="worried", xray=1, organ_kw={"stomach_hi": 0.6 + 0.4 * math.sin(t * 8), "glow_colon": 0.6 + 0.4 * math.sin(t * 8 + 2)})
        salt_bag(c, 160, 960, 0.6, t); ch(c, "SALZ KANN AUF DEN BAUCH SCHLAGEN", 620, u, 0, 44, bg=RED, fg=WHITE, icon=icon_warn)
    team(c, u, 0.8)


def stadt(c, u, d, t):
    tk = rel("kindern", "stadt"); tg = rel("ganz", "stadt")
    skyline(c, 1440, t); snow_ground(c, 1440, t, 0.4); snowflakes(c, t, 36)
    person(c, W / 2, 1500, 0.6, t, kind="kid", mood="worried" if u > tg else "happy", shirt=("#ff6b5a", "#c2332a")); beanie(c, W / 2, 1118, 0.58)
    if u < tg - 0.4: ch(c, "GROSSSTADT + KLEINE KINDER", 620, u, 0.1, 56, bg=WHITE)
    else: ch(c, "LIEBER GAR NICHT", 620, u, tg - 0.3, 76, bg=RED, fg=WHITE, icon=icon_x)
    team(c, u, 0.0)


def durst(c, u, d, t):
    tv = rel("vergiss", "durst"); tm = rel("mineralstoffe", "durst"); tk = rel("kühlen", "durst")
    if u < tk - 0.9:
        water_glass(c, 290, 1180, 1.15, t=t); snowball(c, 790, 1200, 170, t); text(c, "≠" if u > tv else "=", 545, 1190, 150, YEL, outline=INK, ow=18)
        ch(c, "SCHNEE GEGEN DURST?", 620, u, 0.0, 66, bg=WHITE)
        if u > tv: big_x(c, 790, 1200, 170, a=clamp((u - tv) * 5))
        ch(c, "KEINE MINERALSTOFFE", 1540, u, tm - 0.7, 66, bg=RED, fg=WHITE)
    else:
        person(c, 430, 1440, 0.9, t, kind="man", mood="worried", shirt=("#8fc8ff", "#2f6fc0")); frost_overlay(c, 430, 1350, 330, t, 1)
        thermometer(c, 900, 1150, 1.25, 0.62 - 0.4 * ease_in_out(prog(u, tk - 0.6, 1.4)), col="#4dabf7"); ch(c, "VIEL SCHNEE KÜHLT DICH AUS", 620, u, tk - 0.8, 56, bg="#bfe6ff")


def cta(c, u, d, t):
    tf = rel("frisch", "cta"); tw = rel("weiß", "cta"); ts = rel("weit", "cta"); td = rel("probiert", "cta")
    if u < rel("und", "cta") + 99 and u < TM.wt("du", TM.st["cta"][0]) - TM.st["cta"][0] - 0.5:
        snow_ground(c, 1500, t); snowflakes(c, t, 40); snow_pile(c, W / 2, 1480, 1.3, t)
        ch(c, "FRISCH", 640, u, tf - 0.2, 76, bg=GREEN, icon=icon_check); ch(c, "WEISS", 780, u, tw - 0.2, 76, bg=GREEN, icon=icon_check); ch(c, "WEIT WEG VON DER STRASSE", 920, u, ts - 0.2, 58, bg=GREEN, icon=icon_check); return
    tj = rel("ja", "cta"); tn = rel("nein", "cta"); snowflakes(c, t, 30)
    title(c, 1, "SCHNEE PROBIERT?", "JA ODER NEIN?", 92, 112, y=650)
    person(c, 290, 1550, 0.62, t, kind="kid", mood="happy", shirt=("#4dabf7", "#1c5fa8")); beanie(c, 290, 1158, 0.6, col=("#ffd43b", "#e08a12"))
    person(c, 790, 1550, 0.62, t, kind="woman", mood="serious", shirt=("#ff7fa6", "#c2336a"))
    ch(c, "JA", 870, u, tj - 0.2, 96, bg=GREEN, x=290); ch(c, "NEIN", 870, u, tn - 0.2, 96, bg=RED, fg=WHITE, x=790)


FN = {"hook": (hook, SNOWROSE), "netz": (netz, DUSK), "labor": (labor, LABM), "hand": (hand_, MINTY), "urteil": (urteil, PLUM), "loop2": (loop2, DUSK), "tabu": (tabu, DUSTY),
      "stadt": (stadt, CITY), "durst": (durst, COLDB), "cta": (cta, SNOWROSE)}


def sfx_events():
    return TM.whooshes()[:5] + [(TM.at("jeder", "hook") - 0.2, "stempel"), (TM.at("netz", "netz") - 0.4, "pop_1"), (TM.at("stunde", "labor") - 0.3, "tick_tock"), (TM.at("entwarnung", "hand") - 0.2, "ding_richtig"),
            (TM.at("jein", "urteil") - 0.1, "stempel"), (TM.at("gelben", "tabu") + 0.1, "buzzer_falsch"), (TM.at("durchfall", "tabu"), "stomach_growl"), (TM.at("ja", "cta") - 0.2, "pop_2")]


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "video_noaudio.mp4")
    render(TM.scene_list(FN), WORDS, KEYS, TM.end, out, xfade=0.2)
