import sys, os, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from anim import *
from body import person
from props import pool, pool_edge, ring, plate, papers, magnifier, bottle, zigzag, TEAL, SKY, OCEAN, ORANGE
from sceneutil import Timing, bump

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; rel = TM.rel; END = TM.end; ST = TM.st; SEGS = TM.segs
KEYS = {"STIMMT", "ESSEN", "DREISSIG", "MINUTEN", "SCHWIMMEN", "KRAMPF", "UNTER", "DRAN", "FÜNFZIG", "JAHRE",
        "FORSCHUNG", "ERTRINKEN", "NICHT", "SEITENSTECHEN", "GEFÄHRLICH", "ALKOHOL", "MYTHOS", "TEIL"}
KID = ("#ff7a59", "#d1492a")


def clock(c, x, y, r, t, label="30", sweep=1.0, scale=1.0):
    if scale <= 0.01: return
    c.save(); c.translate(x, y); c.scale(scale, scale)
    c.arc(0, 10, r, 0, 2 * math.pi); fill(c, (0, 0, 0, .25))
    c.arc(0, 0, r, 0, 2 * math.pi); fill(c, WHITE)
    c.move_to(0, 0); c.arc(0, 0, r * .86, -math.pi / 2, -math.pi / 2 + math.pi * sweep); c.close_path(); fill(c, hexc(YEL, .9))
    c.arc(0, 0, r, 0, 2 * math.pi); stroke(c, INK, r * .1)
    text(c, label, 0, 0, r * .62, INK); text(c, "MIN", 0, r * .5, r * .26, INK)
    c.restore()


def hook(c, u, d, t):
    sc = 0.94 + 0.06 * ease_out(u / 0.4)
    c.save(); c.translate(W / 2, 560); c.scale(sc, sc)
    text(c, "30 MINUTEN", 0, -55, 96, YEL, outline=INK, ow=18)
    text(c, "WARTEN?", 0, 50, 96, WHITE, outline=INK, ow=18)
    c.restore()
    pool(c, 1480, t)
    pool_edge(c, 1480, 0, 640)
    person(c, 320, 1180, 0.5, t, kind="kid", mood="worried" if u > rel("warten", "hook") else "happy",
           shirt=KID, look=(1, 0))
    plate(c, 820, 1100, 0.75, t, full=1.0 - 0.6 * prog(u, rel("essen", "hook"), 0.8))
    td = rel("dreißig", "hook")
    clock(c, 820, 840, 110, t, "30", sweep=prog(u, td, 1.4), scale=pop(u, td - 0.1))
    ring(c, 880, 1600, 70, t)


def angst(c, u, d, t):
    tk = rel("krampf", "angst"); tu = rel("unter", "angst")
    sink = ease_in_out(prog(u, tu - 0.1, 0.8)) * (1 - prog(u, rel("dran", "angst") - 0.3, 0.6))
    person(c, 540, 1180 + 140 * sink + 12 * math.sin(t * 3), 0.6, t, kind="kid", mood="shock" if u > tk - 0.2 else "worried",
           shirt=KID)
    pool(c, 1180, t)
    if u > tk - 0.1:
        for i, (x, y) in enumerate(((380, 1020), (700, 980))):
            zigzag(c, x, y + 8 * math.sin(t * 10 + i), 1.2, a=1.0)
    chip(c, "KRAMPF?", W / 2, 640, 62, bg=WHITE, icon=icon_warn, scale=pop(u, tk - 0.15))
    chip(c, "WAS IST DRAN?", W / 2, 1740, 58, scale=pop(u, rel("dran", "angst") - 0.3))


def check(c, u, d, t):
    tf = rel("fünfzig", "check"); tfo = rel("forschung", "check")
    papers(c, 430, 1260, 1.5, n=1 + int(7 * prog(u, 0.2, 2.5)))
    mx = 620 + 120 * math.sin(t * 1.6); my = 1150 + 60 * math.cos(t * 2.1)
    magnifier(c, mx, my, 120 * pop(u, 0.3))
    calendar(c, 850, 760, 110, "50", "JAHRE", top_col="#2a6fd6", scale=pop(u, tf - 0.1))
    chip(c, "ROTES KREUZ (USA)", W / 2, 560, 50, bg=WHITE, scale=pop(u, rel("kreuz", "check") - 0.2))
    chip(c, "50 JAHRE FORSCHUNG", W / 2, 1720, 56, scale=pop(u, tfo - 0.15))


def ergebnis(c, u, d, t):
    pool(c, 1150, t)
    x = 200 + (u / max(d, 1)) * 600
    person(c, x, 1100 + 10 * math.sin(t * 3), 0.45, t, kind="kid", mood="happy", shirt=KID)
    pool(c, 1170, t)
    ring(c, x, 1175 + 10 * math.sin(t * 3), 110, t)
    tn = rel("nicht", "ergebnis")
    chip(c, "KEIN GRÖSSERES RISIKO", W / 2, 600, 54, bg=GREEN, icon=icon_check, scale=pop(u, tn - 0.2))
    chip(c, "ERTRINKEN? NICHT WAHRSCHEINLICHER", W / 2, 1720, 38, bg=WHITE, scale=pop(u, rel("ertrinken", "ergebnis") - 0.1))


def aber(c, u, d, t):
    tr = rel("riesigen", "aber"); ts = rel("seitenstechen", "aber")
    person(c, 360, 1330, 0.72, t, kind="man", mood="worried" if u > ts - 0.2 else "happy", shirt=("#2bb3a3", "#1d7f74"))
    plate(c, 820, 1180, 0.95 * pop(u, tr - 0.2) + 0.001, t, full=1.0)
    if u > ts - 0.1:
        zigzag(c, 430, 1290 + 6 * math.sin(t * 12), 1.4, a=0.6 + 0.4 * math.sin(t * 10))
    chip(c, "RIESIGE PORTION", 800, 900, 46, bg=WHITE, scale=pop(u, tr - 0.1))
    chip(c, "HÖCHSTENS SEITENSTECHEN", W / 2, 1720, 50, scale=pop(u, ts - 0.15))


def warnung(c, u, d, t):
    ta = rel("alkohol", "warnung"); tg = rel("gefährlich", "warnung")
    pool(c, 1420, t, col=("#3aa6c9", "#0d4f73"))
    bottle(c, 420, 1150, 1.6 * pop(u, ta - 0.15) + 0.001, ang=-0.12)
    s = pop(u, tg - 0.15)
    if s > 0.01:
        c.save(); c.translate(780, 1000); c.scale(s, s); icon_warn(c, 0, 0, 120); c.restore()
    chip(c, "WIRKLICH GEFÄHRLICH", W / 2, 620, 54, bg=WHITE, icon=icon_warn, scale=pop(u, tg - 0.1))
    chip(c, "ALKOHOL VOR DEM SCHWIMMEN", W / 2, 1720, 48, bg=RED, fg=WHITE, scale=pop(u, ta - 0.1))


def urteil(c, u, d, t):
    s = pop(u, 0.0)
    if s > 0.01:
        c.save(); c.translate(540, 740); c.scale(s, s)
        rrect(c, -420, -150 + 12, 840, 300, 40); fill(c, (0, 0, 0, .3))
        rrect(c, -420, -150, 840, 300, 40); fill(c, WHITE)
        text(c, "Nach dem Essen", 0, -45, 64, INK); text(c, "30 Min. warten", 0, 45, 64, INK)
        c.restore()
    tmy = rel("mythos", "urteil")
    stamp(c, "MYTHOS", 560, 990, u, tmy - 0.05, size=150)
    pool(c, 1520, t)
    ring(c, 540, 1500 + 8 * math.sin(t * 3), 90, t)
    tw = rel("teil", "urteil")
    pulse = 1 + 0.04 * math.sin(max(0, u - tw) * 6)
    chip(c, "TEIL DAS MIT JEMANDEM!", W / 2, 1300, 54, scale=pop(u, tw - 0.1) * pulse)


FN = {"hook": (hook, TEAL), "angst": (angst, OCEAN), "check": (check, NAVY), "ergebnis": (ergebnis, SKY),
      "aber": (aber, ORANGE), "warnung": (warnung, PLUM), "urteil": (urteil, TEAL)}


def sfx_events():
    ev = TM.whooshes()
    ev += [(TM.at("dreißig", "hook") - 0.1, "tick_tock"), (TM.at("krampf", "angst") - 0.1, "zap"),
           (TM.at("unter", "angst"), "splash"), (TM.at("fünfzig", "check") - 0.1, "page_flip"),
           (TM.at("nicht", "ergebnis") - 0.1, "ding_richtig"), (TM.at("seitenstechen", "aber") - 0.1, "pop_1"),
           (TM.at("gefährlich", "warnung") - 0.1, "impact"), (TM.at("mythos", "urteil") + 0.15, "stempel"),
           (TM.at("mythos", "urteil") + 0.35, "buzzer_falsch")]
    return ev


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "video_noaudio.mp4")
    render(TM.scene_list(FN), WORDS, KEYS, TM.end, out, xfade=0.2)
