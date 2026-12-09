import sys, os, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from anim import *
from body import person
from props import SKY, TEAL, ORANGE, MINT, brain
from props2 import nose_closeup, bolt
from props3 import CORAL, nose_drip, scarf, tissue_box, thermometer
from objects import snowflakes, beanie, big_x
from sceneutil import Timing, bump

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; rel = TM.rel; END = TM.end
KEYS = {"KÄLTE", "NASE", "LÄUFT", "KRANK", "NEIN", "ÜBERSTUNDEN", "KLIMAANLAGE", "GEFILTERT", "BEFEUCHTET", "AUFGEWÄRMT",
        "DREISSIG", "DREIßIG", "SENSOREN", "ALARM", "GEHIRN", "NASENMUSCHELN", "SCHWELLEN", "FLÜSSIGKEIT", "SCHLEIMHAUT",
        "TRICK", "HINTEN", "RACHEN", "VIEL", "VORNE", "RAUS", "ERKÄLTUNG", "HARMLOS", "JOB", "SCHAL", "VORGEWÄRMT", "SCHNIEFT"}
NIGHT = ("#3b4a8f", "#0e1433")


def head_pos(x, y, s, t):
    return x, y - 560 * s + 4 * math.sin(t * 2.2 + 1) * s


def cold_person(c, x, y, s, t, mood="worried", drip=1.0, hat=True, scarf_up=None, mouth=0.0):
    person(c, x, y, s, t, kind="man", mood=mood, shirt=("#3f7cff", "#1f3f9a"), mouth=mouth)
    hx, hy = head_pos(x, y, s, t)
    if scarf_up is not None:
        scarf(c, x, y - 340 * s, s, t, up=scarf_up)
    if hat:
        beanie(c, hx, hy - 78 * s, s * 1.02)
    # rote Nasenspitze
    c.arc(hx + 4 * s, hy + 22 * s, 20 * s, 0, 2 * math.pi); fill(c, (1, 0.3, 0.35, 0.55))
    if drip > 0.01 and (scarf_up is None or scarf_up < 0.4):
        nose_drip(c, hx + 6 * s, hy + 36 * s, s * 1.4, t, amount=drip)


# Weg des Sekrets im Nasen-Querschnitt (lokale Koordinaten von nose_closeup)
PATH_BACK = [(110, 290), (40, 170), (-60, 70), (-200, -20), (-330, -60), (-410, -80)]
PATH_FRONT = [(-300, -60), (-150, 10), (-20, 140), (60, 240), (110, 300), (130, 380), (135, 520)]


def along(pts, f):
    f = clamp(f) * (len(pts) - 1); i = min(int(f), len(pts) - 2); k = f - i
    return pts[i][0] + (pts[i + 1][0] - pts[i][0]) * k, pts[i][1] + (pts[i + 1][1] - pts[i][1]) * k


def flow_drops(c, x, y, s, t, pts, n=7, a=1.0, speed=0.45, r=16):
    for k in range(n):
        f = (t * speed + k / n) % 1
        px, py = along(pts, f)
        drop(c, x + px * s, y + py * s, r * s * 1.5, col=(0.62, 0.9, 1, a))


def hook(c, u, d, t):
    snowflakes(c, t, n=40)
    sc = 0.94 + 0.06 * ease_out(u / 0.4)
    c.save(); c.translate(W / 2, 540); c.scale(sc, sc)
    text(c, "NASE LÄUFT", 0, -62, 116, YEL, outline=INK, ow=18)
    text(c, "BEI KÄLTE?", 0, 64, 108, WHITE, outline=INK, ow=18)
    c.restore()
    tl = rel("läuft", "hook"); tw = rel("warum", "hook")
    cold_person(c, W / 2, 1560, 0.95, t, mood="worried", drip=0.4 + 0.6 * ease_out(prog(u, tl - 0.3, 0.6)))
    if u > tw - 0.2:
        chip(c, "WARUM?", 820, 1000, 70, bg=YEL, scale=pop(u, tw - 0.2))


def loop(c, u, d, t):
    tk = rel("krank", "loop"); tn = rel("nein", "loop"); tu = rel("überstunden", "loop")
    if u < tu - 0.3:
        thermometer(c, 330, 1150, 1.3, 0.45 + 0.1 * math.sin(t * 2), col=RED)
        tissue_box(c, 720, 1250, 1.1, t, pull=0.5 + 0.5 * math.sin(t * 2))
        chip(c, "BIST DU KRANK?", W / 2, 640, 70, bg=WHITE, scale=pop(u, tk - 0.6))
        if u > tn - 0.2:
            big_x(c, W / 2, 1150, 260, a=min(1, (u - tn + 0.2) * 4))
            chip(c, "NEIN!", W / 2, 1640, 90, bg=RED, fg=WHITE, icon=icon_x, scale=pop(u, tn - 0.2))
        return
    uu = u - (tu - 0.3)
    # Nase im Arbeitsmodus: Querschnitt mit Helm-Chip
    s = max(0.02, pop(uu, 0.0))
    c.save(); c.translate(W / 2, 1120); c.scale(s, s); c.translate(-W / 2, -1120)
    nose_closeup(c, 560, 1120, 1.0, t, blood=0.8, shield=0.6)
    c.restore()
    chip(c, "ÜBERSTUNDEN!", W / 2, 640, 76, bg=YEL, scale=pop(uu, 0.05))
    chip(c, "NASE IM DIENST", W / 2, 1660, 60, bg=WHITE, icon=icon_check, scale=pop(uu, 0.5))


def air_particles(c, t, warm, n=26, seed=3):
    rnd = random.Random(seed)
    for k in range(n):
        f = (t * 0.35 + rnd.random()) % 1
        px, py = along(list(reversed(PATH_BACK)), 1 - f) if False else along([(-60, 700), (60, 1010), (-120, 1100), (-330, 1060), (-520, 1000)], f)
        col = (0.55 + 0.45 * warm * f, 0.8 - 0.3 * warm * f, 1 - 0.75 * warm * f, 0.85 * (1 - f * 0.3))
        c.arc(W / 2 + 120 + px + 20 * math.sin(t * 3 + k), py, 13, 0, 2 * math.pi); fill(c, col)


def luft(c, u, d, t):
    tk = rel("klimaanlage", "luft"); tg = rel("gefiltert", "luft"); tb = rel("befeuchtet", "luft"); ta = rel("aufgewärmt", "luft")
    ts = rel("sekundenbruchteilen", "luft"); td = rel("dreißig", "luft")
    if u < ts - 0.3:
        nose_closeup(c, 560, 1100, 1.0, t, blood=0.6, shield=0.0)
        air_particles(c, t, warm=ease_out(prog(u, ta - 0.4, 1.0)))
        chip(c, "KLIMAANLAGE", W / 2, 620, 78, bg=YEL, scale=pop(u, tk - 0.3))
        for i, (tt, lab, col) in enumerate([(tg, "GEFILTERT", WHITE), (tb, "BEFEUCHTET", (0.6, 0.9, 1, 1)), (ta, "AUFGEWÄRMT", (1, 0.6, 0.3, 1))]):
            if u > tt - 0.25:
                chip(c, lab, W / 2, 1560 + i * 120, 54, bg=col, icon=icon_check, scale=pop(u, tt - 0.25))
        return
    uu = u - (ts - 0.3)
    thermometer(c, 300, 1150, 1.4, 0.2 + 0.7 * ease_out(prog(u, td - 0.6, 0.8)), col=(1, 0.45, 0.25, 1))
    s = pop(u, td - 0.2)
    if s > 0.01:
        c.save(); c.translate(690, 1000); c.scale(s, s)
        text(c, "30 °C", 0, 0, 170, YEL, outline=INK, ow=20); c.restore()
    chip(c, "IN SEKUNDENBRUCHTEILEN", W / 2, 640, 56, bg=WHITE, icon=icon_warn if False else None, scale=pop(uu, 0.0))
    chip(c, "BIS ZU", 690, 820, 54, bg=YEL, scale=pop(u, td - 0.6))


def sensor(c, u, d, t):
    ta = rel("alarm", "sensor"); tn = rel("nasenmuscheln", "sensor"); tsw = rel("schwellen", "sensor")
    if u < tn - 0.3:
        brain(c, W / 2, 900, 260, t, face="happy" if u < ta - 0.2 else None, lit=ease_out(prog(u, ta - 0.3, 0.5)), glow_col=RED)
        c.save(); c.translate(W / 2, 1450)
        c.arc(0, 0, 120, 0, 2 * math.pi); fill_keep(c, "#f6c9a4"); stroke(c, INK, 8)
        text(c, "NASE", 0, 0, 52, INK); c.restore()
        # Signal von Nase zu Gehirn
        f = (u * 1.4) % 1
        if u > 0.3:
            bolt(c, W / 2, 1450 - 430 * f, 0.8, a=1 - f * 0.4, col=YEL)
        chip(c, "KÄLTE-SENSOREN", W / 2, 1680, 58, bg=(0.6, 0.9, 1, 1), scale=pop(u, 0.2))
        if u > ta - 0.2:
            chip(c, "ALARM!", W / 2, 560, 84, bg=RED, fg=WHITE, icon=icon_warn, scale=pop(u, ta - 0.2) * (1 + 0.05 * math.sin(u * 14)))
        return
    uu = u - (tn - 0.3)
    nose_closeup(c, 560, 1100, 1.0 + 0.05 * ease_out(prog(u, tsw - 0.3, 0.8)), t, blood=0.5 + 0.5 * ease_out(prog(uu, 0.2, 0.8)), shield=0.0)
    chip(c, "MEHR BLUT", W / 2, 620, 70, bg=RED, fg=WHITE, scale=pop(uu, 0.1))
    if u > tsw - 0.3:
        chip(c, "NASENMUSCHELN SCHWELLEN AN", W / 2, 1640, 50, bg=YEL, scale=pop(u, tsw - 0.3))


def schleim(c, u, d, t):
    tf = rel("flüssigkeit", "schleim"); ts = rel("schleimhaut", "schleim")
    nose_closeup(c, 560, 1100, 1.05, t, blood=1.0, shield=0.0)
    amt = ease_out(prog(u, tf - 0.6, 1.2))
    rnd = random.Random(7)
    for k in range(int(4 + 12 * amt)):
        f = rnd.random()
        px, py = along(PATH_FRONT[:5], f)
        rr = (10 + 8 * math.sin(t * 3 + k)) * (0.6 + 0.6 * amt)
        drop(c, 560 + px * 1.05 + rnd.uniform(-30, 30), 1100 + py * 1.05 + rnd.uniform(-25, 25), max(6, rr), col=(0.62, 0.9, 1, 0.9))
    chip(c, "MEHR FLÜSSIGKEIT", W / 2, 620, 70, bg=(0.6, 0.9, 1, 1), scale=pop(u, tf - 0.3))
    if u > ts - 0.3:
        chip(c, "DAMIT NICHTS AUSTROCKNET", W / 2, 1660, 52, bg=WHITE, icon=icon_check, scale=pop(u, ts - 0.3))


def loop2(c, u, d, t):
    tt = rel("trick", "loop2"); th = rel("hinten", "loop2"); tr = rel("rachen", "loop2")
    nose_closeup(c, 600, 1100, 1.0, t, blood=0.7, shield=0.0)
    flow_drops(c, 600, 1100, 1.0, t, PATH_BACK, n=6, a=ease_out(prog(u, th - 1.2, 0.6)))
    chip(c, "DER TRICK", W / 2, 620, 80, bg=YEL, scale=pop(u, tt - 0.3))
    if u > th - 0.3:
        # Pfeil nach hinten
        a = pop(u, th - 0.3)
        c.save(); c.translate(260, 1420); c.scale(a, a)
        c.move_to(160, 0); c.line_to(-100, 0); c.move_to(-50, -50); c.line_to(-110, 0); c.line_to(-50, 50)
        c.set_line_cap(1); stroke(c, WHITE, 26); c.restore()
        chip(c, "NORMAL: NACH HINTEN", W / 2, 1600, 56, bg=WHITE, scale=pop(u, th - 0.2))
    if u > tr - 0.3:
        chip(c, "IN DEN RACHEN", W / 2, 1730, 56, bg=MINT[0], scale=pop(u, tr - 0.3))


def tropf(c, u, d, t):
    tv = rel("viel", "tropf"); ta = rel("angeschwollen", "tropf"); tk = rel("kurzen", "tropf"); tr = rel("raus", "tropf")
    if u < tk - 0.4:
        nose_closeup(c, 560, 1080, 1.0 + 0.04 * math.sin(u * 6), t, blood=1.0, shield=0.0)
        flow_drops(c, 560, 1080, 1.0, t, PATH_BACK, n=12, a=1.0, speed=0.3)
        if u > tv - 0.3:
            chip(c, "ZU VIEL!", W / 2, 620, 92, bg=RED, fg=WHITE, icon=icon_warn, scale=pop(u, tv - 0.3))
        if u > ta - 0.3:
            chip(c, "ALLES ANGESCHWOLLEN", W / 2, 1640, 56, bg=YEL, scale=pop(u, ta - 0.3))
        return
    uu = u - (tk - 0.4)
    nose_closeup(c, 520, 980, 0.9, t, blood=1.0, shield=0.0)
    flow_drops(c, 520, 980, 0.9, t, PATH_FRONT, n=9, a=1.0, speed=0.7)
    chip(c, "KURZER WEG", W / 2, 600, 74, bg=WHITE, scale=pop(uu, 0.0))
    if u > tr - 0.4:
        stamp(c, "NACH VORNE RAUS!", W / 2, 1640, u, tr - 0.4, col="#338cff", size=92, ang=-6)


def urteil(c, u, d, t):
    te = rel("erkältung", "urteil"); th = rel("harmlos", "urteil"); tj = rel("job", "urteil")
    cold_person(c, W / 2, 1880, 0.78, t, mood="happy", drip=0.7)
    if u > te - 0.4:
        chip(c, "KEINE ERKÄLTUNG", W / 2, 560, 68, bg=WHITE, icon=icon_x, scale=pop(u, te - 0.4))
    if u > th - 0.3:
        stamp(c, "HARMLOS", W / 2, 800, u, th - 0.3, col=GREEN, size=140, ang=-8)
    if u > tj - 0.5:
        chip(c, "NASE MACHT IHREN JOB", W / 2, 1040, 56, bg=YEL, icon=icon_check, scale=pop(u, tj - 0.5))


def tipp(c, u, d, t):
    tt = rel("tipp", "tipp"); ts = rel("schal", "tipp"); tv = rel("vorgewärmt", "tipp")
    up = ease_in_out(prog(u, ts, 1.0))
    snowflakes(c, t, n=30, seed=8)
    cold_person(c, W / 2, 1640, 0.95, t, mood="happy", drip=1 - up, scarf_up=0.85 * up)
    chip(c, "TIPP", 200, 560, 80, bg=YEL, scale=pop(u, tt - 0.2))
    if u > ts - 0.2:
        chip(c, "SCHAL ÜBER MUND & NASE", W / 2, 690, 54, bg=WHITE, scale=pop(u, ts - 0.2))
    if u > tv - 0.4:
        chip(c, "LUFT KOMMT VORGEWÄRMT AN", W / 2, 1800, 48, bg=(1, 0.6, 0.3, 1), icon=icon_check, scale=pop(u, tv - 0.4))


def cta(c, u, d, t):
    snowflakes(c, t, n=40, seed=11)
    cold_person(c, 400, 1700, 0.75, t, mood="worried", drip=1.0)
    tissue_box(c, 800, 1500, 0.9, t, pull=0.5 + 0.5 * math.sin(t * 3))
    tt = rel("teil", "cta")
    pulse = 1 + 0.05 * math.sin(max(0, u - tt) * 7)
    chip(c, "TEIL DAS MIT DEINEM", W / 2, 560, 60, bg=YEL, scale=pop(u, tt - 0.1) * pulse)
    chip(c, "DAUER-SCHNIEFER!", W / 2, 690, 66, bg=WHITE, scale=pop(u, tt + 0.3) * pulse)


FN = {"hook": (hook, CORAL), "loop": (loop, NIGHT), "luft": (luft, SKY), "sensor": (sensor, PLUM), "schleim": (schleim, TEAL),
      "loop2": (loop2, NAVY), "tropf": (tropf, PINK), "urteil": (urteil, MINT), "tipp": (tipp, ORANGE), "cta": (cta, CORAL)}


def sfx_events():
    ev = TM.whooshes()
    ev += [(0.05, "wind"), (TM.at("läuft", "hook") - 0.1, "sneeze"), (TM.at("nein", "loop") - 0.1, "buzzer_falsch"),
           (TM.at("aufgewärmt", "luft") - 0.1, "pop_1"), (TM.at("alarm", "sensor") - 0.1, "zap"),
           (TM.at("flüssigkeit", "schleim") - 0.1, "bubbles"), (TM.at("viel", "tropf") - 0.1, "boing"),
           (TM.at("raus", "tropf") - 0.3, "slide_whistle"), (TM.at("harmlos", "urteil") - 0.2, "stempel"),
           (TM.at("job", "urteil") - 0.2, "ding_richtig"), (TM.at("teil", "cta") - 0.1, "pop_2")]
    return ev


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "video_noaudio.mp4")
    render(TM.scene_list(FN), WORDS, KEYS, TM.end, out, xfade=0.2)
