import sys, os, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from anim import *
from body import person
from props import hand, glasses
from props2 import hair_dryer, radiator
from props3 import thermometer
from objects import snowflakes, big_x, beanie
from props4 import (FROST, EMBER, snowball, frost_overlay, tissue_section, fire, heat_pad, water_bowl, phone_sos, snow_ground)
from sceneutil import Timing, bump

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; rel = TM.rel; END = TM.end
KEYS = {"ERFRORENE", "HÄNDE", "SCHNEE", "EINREIBEN", "OMA", "WIRKLICH", "BITTE", "NICHT", "SCHÄDIGT", "HAUT", "GEWEBE",
        "ZUSÄTZLICH", "ERFRIERUNG", "EISKRISTALLE", "WEIß", "WEISS", "GRAU", "HART", "TAUB", "MYTHOS", "RUBBELN", "MASSIEREN",
        "FALLE", "HEIß", "HEISS", "FÖHN", "HEIZKISSEN", "FEUER", "VERBRENNEN", "WARME", "NASSE", "ACHSELN", "KÖRPERWARMES",
        "WASSER", "ARZT", "NOTFALL", "EINS-EINS-ZWEI", "SPEICHER", "JA", "NEIN"}
FROZEN = ("#eef3f8", "#9aa8b8")
SKIN = ("#f6c7a4", "#d9946a")
STEELN = ("#5b7aa0", "#121f36")
ROSE = ("#e86a7a", "#5a1426")
SAFE = ("#6fd3a8", "#0f4a3c")
WARMR = ("#ffc078", "#a8431f")
SIREN = ("#ff7a7a", "#6a0d1d")


def team_chip(c, u, start):
    if u < start: return
    chip(c, "HÄTTEST DU'S GEWUSST? JA ODER NEIN?", W / 2, 1840, 38, bg=WHITE, scale=pop(u, start), alpha=0.95)


def hook(c, u, d, t):
    snowflakes(c, t, n=50, seed=4)
    rub = math.sin(t * 9)
    hand(c, W / 2 - 40, 1350, 1.7, t, col=FROZEN)
    frost_overlay(c, W / 2 - 40, 1250, 200, t, 1.0)
    snowball(c, W / 2 + 60 + 90 * rub, 1240 + 30 * math.cos(t * 9), 95, t)
    for k in range(5):  # Schneekrümel
        ph = (t * 1.5 + k / 5) % 1
        c.arc(W / 2 + 60 + 90 * rub + (k - 2) * 30, 1300 + ph * 300, 9, 0, 2 * math.pi); fill(c, (1, 1, 1, 1 - ph))
    sc = 0.94 + 0.06 * ease_out(u / 0.4)
    c.save(); c.translate(W / 2, 600); c.scale(sc, sc)
    text(c, "ERFRORENE HÄNDE", 0, -66, 96, WHITE, outline=INK, ow=18)
    text(c, "MIT SCHNEE REIBEN?", 0, 56, 96, YEL, outline=INK, ow=18)
    c.restore()


def loop(c, u, d, t):
    to = rel("oma", "loop"); tw = rel("wirklich", "loop")
    snowflakes(c, t, n=25, seed=6, a=0.6)
    person(c, W / 2, 1950, 0.85, t, kind="woman", mood="happy", shirt=("#b8a0d6", "#6b4f8a"))
    beanie(c, W / 2, 1950 - 560 * 0.85 - 75 * 0.85, 0.87, col=("#ff8fa3", "#b8233a"))
    if u > to - 0.6:
        speech_bubble(c, W / 2, 820, 640, 140, "„REIB SCHNEE DRAUF!“", 50, scale=pop(u, to - 0.6), tail=(0, 1))
    chip(c, "SCHON MAL GEHÖRT?", W / 2, 640, 56, bg=WHITE, scale=pop(u, 0.0))
    if u > tw - 0.5:
        chip(c, "WAS PASSIERT WIRKLICH?", W / 2, 1000, 54, bg=YEL, scale=pop(u, tw - 0.5))


def antwort(c, u, d, t):
    tb = rel("bitte", "antwort"); ts = rel("schädigt", "antwort")
    dmg = ease_out(prog(u, ts - 0.2, 1.4))
    tissue_section(c, W / 2, 1230, 1.25, t, crystals=0.3, damage=dmg)
    if u > ts - 0.6:
        snowball(c, 330 + 400 * math.sin(t * 6) * 0.5 + 200, 830, 80, t)
    chip(c, "BITTE NICHT!", W / 2, 620, 92, bg=RED, fg=WHITE, icon=icon_warn, scale=pop(u, tb - 0.25))
    if u > ts - 0.3:
        chip(c, "SCHÄDIGT HAUT + GEWEBE", W / 2, 1650, 56, bg=WHITE, scale=pop(u, ts - 0.3))


def warum(c, u, d, t):
    te = rel("eiskristalle", "warum"); th = rel("haut", "warum"); tw = rel("weiß", "warum"); tha = rel("hart", "warum"); tt = rel("taub", "warum")
    if u < th - 0.3:
        cr = ease_out(prog(u, te - 0.6, 1.4))
        tissue_section(c, W / 2, 1180, 1.25, t, crystals=cr)
        chip(c, "ERFRIERUNG", W / 2, 620, 76, bg=(0.6, 0.85, 1, 1), scale=pop(u, 0.0))
        if u > te - 0.3:
            chip(c, "EISKRISTALLE IM GEWEBE", W / 2, 1620, 54, bg=WHITE, scale=pop(u, te - 0.3))
        return
    k = ease_in_out(prog(u, tw - 0.4, 0.8))
    col = tuple("#%02x%02x%02x" % tuple(int(a + (b - a) * k) for a, b in zip(bytes.fromhex(s0[1:]), bytes.fromhex(s1[1:])))
                for s0, s1 in zip(SKIN, FROZEN))
    hand(c, W / 2, 1380, 1.8, t, col=col)
    frost_overlay(c, W / 2, 1250, 220, t, k)
    labs = [(tw, "WEISS / GRAU", 300, 700), (tha, "HART", 820, 860), (tt, "TAUB", 300, 1020)]
    for tt_, lab, x, y in labs:
        if u > tt_ - 0.3:
            chip(c, lab, x, y, 58, bg=WHITE, scale=pop(u, tt_ - 0.3))


def urteil(c, u, d, t):
    tm = rel("mythos", "urteil"); tr = rel("rubbeln", "urteil"); tma = rel("massieren", "urteil")
    snowflakes(c, t, n=30, seed=9, a=0.5)
    if u < tr - 0.5:
        snowball(c, W / 2, 1150, 200, t)
        big_x(c, W / 2, 1150, 260, a=min(1, max(0, (u - tm + 0.2) * 3)))
        stamp(c, "MYTHOS", W / 2, 1650, u, tm - 0.15, col=RED, size=170, ang=-8)
        return
    hand(c, 330, 1300, 1.1, t, col=FROZEN); hand(c, 760, 1300, 1.1, t, col=FROZEN, mirror=True)
    if u > tr - 0.3:
        chip(c, "NICHT RUBBELN", 330, 820, 54, bg=RED, fg=WHITE, icon=icon_x, scale=pop(u, tr - 0.3))
        big_x(c, 330, 1250, 150, a=min(1, (u - tr + 0.3) * 3))
    if u > tma - 0.3:
        chip(c, "NICHT MASSIEREN", 760, 960, 54, bg=RED, fg=WHITE, icon=icon_x, scale=pop(u, tma - 0.3))
        big_x(c, 760, 1250, 150, a=min(1, (u - tma + 0.3) * 3))


def loop2(c, u, d, t):
    tf = rel("falle", "loop2"); tt = rel("taub", "loop2"); th = rel("heiß", "loop2")
    chip(c, "ZWEITE FALLE", W / 2, 620, 80, bg=RED, fg=WHITE, icon=icon_warn, scale=pop(u, tf - 0.4) * (1 + 0.03 * math.sin(u * 10)))
    hand(c, 420, 1400, 1.4, t, col=FROZEN)
    frost_overlay(c, 420, 1300, 180, t, 0.7)
    fr = 0.2 + 0.75 * ease_in_out(prog(u, th - 1.0, 1.2))
    thermometer(c, 860, 1300, 1.3, fr, col=(0.4 + 0.6 * fr, 0.4, 1 - fr, 1))
    if u > tt - 0.3:
        chip(c, "HAUT IST TAUB", 420, 900, 56, bg=WHITE, scale=pop(u, tt - 0.3))
    if u > th - 0.4:
        speech_bubble(c, 420, 1040, 420, 110, "ZU HEISS? ???", 44, scale=pop(u, th - 0.4), tail=(0, 1))


def hitze(c, u, d, t):
    tf = rel("föhn", "hitze"); th = rel("heizkissen", "hitze"); tfe = rel("feuer", "hitze"); tv = rel("verbrennen", "hitze")
    items = [(tf, 260, 1050), (th, 790, 1050), (tfe, W / 2, 1520)]
    if u > tf - 0.3:
        hair_dryer(c, 260, 1050, 0.75 * pop(u, tf - 0.3), t, on=1.0)
    if u > th - 0.3:
        heat_pad(c, 790, 1050, 0.7 * pop(u, th - 0.3), t)
    if u > tfe - 0.3:
        fire(c, W / 2, 1650, 0.85 * pop(u, tfe - 0.3), t)
    for tt_, x, y in items:
        if u > tt_ + 0.25:
            big_x(c, x, y if y < 1500 else 1520, 170, a=min(1, (u - tt_ - 0.25) * 4))
    chip(c, "KEINE DIREKTE HITZE", W / 2, 620, 62, bg=YEL, scale=pop(u, 0.0))
    if u > tv - 0.4:
        chip(c, "VERBRENNUNG – OHNE ES ZU SPÜREN", W / 2, 760, 44, bg=RED, fg=WHITE, icon=icon_warn, scale=pop(u, tv - 0.4))
    team_chip(c, u, 1.0)


def tipp(c, u, d, t):
    tw = rel("warme", "tipp"); tn = rel("nasse", "tipp"); ta = rel("achseln", "tipp"); tk = rel("körperwarmes", "tipp")
    if u < ta - 0.4:
        radiator(c, 820, 1350, 0.9, warm=1.0, t=t)
        person(c, 380, 1950, 0.78, t, kind="man", mood="happy", shirt=("#ffb347", "#d1531f"))
        chip(c, "AB INS WARME", W / 2, 640, 70, bg=GREEN, fg=WHITE, icon=icon_check, scale=pop(u, tw - 0.4))
        if u > tn - 0.3:
            chip(c, "NASSE SACHEN AUS", W / 2, 780, 56, bg=WHITE, icon=icon_check, scale=pop(u, tn - 0.3))
        return
    uu = u - (ta - 0.4)
    if u < tk - 0.3:
        person(c, W / 2, 1950, 0.85, t, kind="man", mood="happy", shirt=("#ffb347", "#d1531f"))
        for k in (-1, 1):
            c.arc(W / 2 + k * 230, 1950 - 0.85 * 330, 55 + 8 * math.sin(t * 4), 0, 2 * math.pi); stroke(c, (1, 0.85, 0.3, 0.9), 10)
        chip(c, "FINGER IN DIE ACHSELN", W / 2, 680, 60, bg=WHITE, icon=icon_check, scale=pop(uu, 0.0))
    else:
        water_bowl(c, W / 2, 1400, 1.3, t, label="CA. 37 °C")
        hand(c, W / 2, 1180 + 60 * ease_out(prog(u, tk, 0.8)), 1.0, t, col=SKIN)
        chip(c, "KÖRPERWARMES WASSER", W / 2, 680, 60, bg=WHITE, icon=icon_check, scale=pop(u, tk - 0.3))
        chip(c, "NICHT HEISS!", W / 2, 1750, 52, bg=YEL, scale=pop(u, tk + 0.6))


def arzt(c, u, d, t):
    ta = rel("arzt", "arzt"); tn = rel("notfall", "arzt")
    chip(c, "ERFRIERUNG = ARZT", W / 2, 640, 70, bg=WHITE, scale=pop(u, 0.0))
    if u < tn - 0.5:
        s_ = max(0.01, pop(u, 0.1)); c.save(); c.translate(W / 2, 1200); c.scale(s_, s_)
        c.arc(0, 0, 260, 0, 2 * math.pi); fill_keep(c, WHITE); stroke(c, INK, 12)
        rrect(c, -55, -180, 110, 360, 16); fill(c, RED); rrect(c, -180, -55, 360, 110, 16); fill(c, RED); c.restore()
    if u > tn - 0.5:
        phone_sos(c, W / 2, 1250, max(0.01, 1.3 * pop(u, tn - 0.5)), t, num="112")
        chip(c, "IM NOTFALL", W / 2, 1700, 56, bg=RED, fg=WHITE, scale=pop(u, tn - 0.3))


def cta(c, u, d, t):
    ts = rel("speicher", "cta"); tj = rel("ja", "cta"); tn = rel("nein", "cta")
    snowflakes(c, t, n=45, seed=3)
    snow_ground(c, 1650, t, depth=0.8)
    hand(c, W / 2, 1420, 1.2, t, col=SKIN)
    chip(c, "SPEICHER DIR DAS!", W / 2, 620, 70, bg=YEL, scale=pop(u, ts - 0.1))
    chip(c, "FÜR DEN NÄCHSTEN WINTERAUSFLUG", W / 2, 750, 42, bg=WHITE, scale=pop(u, ts + 0.4))
    pulse = 1 + 0.05 * math.sin(max(0, u - tj) * 7)
    if u > tj - 0.8:
        chip(c, "HÄTTEST DU'S GEWUSST?", W / 2, 900, 54, bg=WHITE, scale=pop(u, tj - 0.8))
    if u > tj - 0.2:
        chip(c, "JA", 380, 1040, 70, bg=GREEN, fg=WHITE, icon=icon_check, scale=pop(u, tj - 0.2) * pulse)
    if u > tn - 0.2:
        chip(c, "NEIN", 720, 1040, 70, bg=RED, fg=WHITE, icon=icon_x, scale=pop(u, tn - 0.2) * pulse)


FN = {"hook": (hook, FROST), "loop": (loop, STEELN), "antwort": (antwort, ROSE), "warum": (warum, FROST), "urteil": (urteil, NAVY),
      "loop2": (loop2, PLUM), "hitze": (hitze, EMBER), "tipp": (tipp, WARMR), "arzt": (arzt, SIREN), "cta": (cta, STEELN)}


def sfx_events():
    ev = TM.whooshes()
    ev += [(0.05, "wind"), (TM.at("oma", "loop") - 0.2, "pop_1"), (TM.at("bitte", "antwort") - 0.2, "impact"),
           (TM.at("eiskristalle", "warum") - 0.2, "sparkle"), (TM.at("mythos", "urteil") - 0.15, "stempel"),
           (TM.at("mythos", "urteil") + 0.25, "buzzer_falsch"), (TM.at("falle", "loop2") - 0.2, "heartbeat"),
           (TM.at("föhn", "hitze") - 0.1, "pop_2"), (TM.at("feuer", "hitze") - 0.1, "pop_1"),
           (TM.at("warme", "tipp") - 0.2, "ding_richtig"), (TM.at("notfall", "arzt") - 0.2, "phone_buzz")]
    return ev


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "video_noaudio.mp4")
    render(TM.scene_list(FN), WORDS, KEYS, TM.end, out, xfade=0.2)
