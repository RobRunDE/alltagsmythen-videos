import sys, os, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from anim import *
from props import goldfish, fishbowl, lever, pellets, clock, papers, magnifier, TEAL, OCEAN, MINT
from sceneutil import Timing, bump

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; rel = TM.rel; END = TM.end; ST = TM.st; SEGS = TM.segs
KEYS = {"STIMMT", "GOLDFISCHE", "VERGESSEN", "DREI", "SEKUNDEN", "ZWEI", "ZEHN", "FORSCHUNG", "STUDIE", "HEBEL",
        "FUTTER", "STUNDE", "UHRZEIT", "GEMERKT", "MINDESTENS", "MONATE", "MYTHOS", "GOLDFISCH-GEDÄCHTNIS", "MARKIER"}
CORAL = ("#ff8fa3", "#c2375a")


def hook(c, u, d, t):
    sc = 0.94 + 0.06 * ease_out(u / 0.4)
    c.save(); c.translate(W / 2, 560); c.scale(sc, sc)
    text(c, "3 SEKUNDEN", 0, -55, 104, YEL, outline=INK, ow=18)
    text(c, "GEDÄCHTNIS?", 0, 55, 96, WHITE, outline=INK, ow=18)
    c.restore()
    fishbowl(c, W / 2, 1230, 380, t)
    fx = W / 2 + 130 * math.sin(t * 1.3)
    goldfish(c, fx, 1290 + 20 * math.sin(t * 2.1), 0.85, t, face="think" if u > rel("vergessen", "hook") else "happy",
             flip=math.cos(t * 1.3) < 0)
    td = rel("drei", "hook")
    clock(c, 880, 880, 100, t, label="3", unit="SEK", sweep=prog(u, td, 0.8) * 0.05, scale=pop(u, td - 0.1))


def loop(c, u, d, t):
    for i, (lab, x, y, w) in enumerate((("2 SEK?", 260, 760, "zwei"), ("3 SEK?", 540, 680, "mal"), ("10 SEK?", 820, 760, "zehn"))):
        try: tt = rel(w, "loop")
        except KeyError: tt = 0.3
        chip(c, lab, x, y + 12 * math.sin(t * 3 + i), 52, bg=WHITE, scale=pop(u, tt - 0.15))
    tf = rel("forschung", "loop")
    a = ease_out(prog(u, tf - 0.6, 0.5))
    if a > 0:
        papers(c, 430, 1350, 1.3 * a + 0.001, n=4)
        magnifier(c, 640 + 60 * math.sin(t * 2), 1250, 120 * a)
    goldfish(c, 820, 1620, 0.55, t, face="think")
    chip(c, "WAS SAGT DIE FORSCHUNG?", W / 2, 1000, 50, scale=pop(u, tf - 0.2))


def tank(c, t):
    rrect(c, 70, 760, 940, 960, 40); fill(c, (0.35, 0.75, 1, 0.35))
    rrect(c, 70, 760, 940, 960, 40); stroke(c, (1, 1, 1, 0.8), 12)
    rrect(c, 82, 1640, 916, 70, 30); fill(c, "#e8c48a")
    for i in range(6):
        y = 1600 - ((t * 120 + i * 160) % 800)
        c.arc(200 + i * 30, y, 10, 0, 2 * math.pi); stroke(c, (1, 1, 1, 0.6), 4)


def hebel(c, u, d, t):
    tank(c, t)
    td = rel("drücken", "hebel"); tf = rel("futter", "hebel")
    go = ease_in_out(prog(u, td - 1.4, 1.2))
    down = bump(u, td - 0.2, td, td + 0.6)
    lever(c, 820, 1520, 0.9, down=down)
    goldfish(c, 300 + 380 * go, 1350 + 60 * go, 0.8, t, face="happy")
    pellets(c, 760, 860, u, start=tf - 0.1)
    chip(c, "STUDIE: HEBEL = FUTTER", W / 2, 640, 50, bg=WHITE, scale=pop(u, rel("studie", "hebel") - 0.15))


def uhr(c, u, d, t):
    tank(c, t)
    ts = rel("stunde", "uhr"); tu = rel("uhrzeit", "uhr")
    clock(c, 280, 1000, 130, t, label="1", unit="STD/TAG", sweep=prog(u, ts - 0.2, 1.2) / 24 * 1.0 + 0.04, scale=pop(u, ts - 0.2))
    lever(c, 820, 1520, 0.9, down=bump((u % 1.6) / 1.6, 0.5, 0.6, 0.8) if u > tu else 0, lit=1.0 if u > tu else 0)
    goldfish(c, 640, 1380 + 15 * math.sin(t * 3), 0.8, t, face="happy" if u > tu else "think")
    if u > tu: pellets(c, 760, 860, (u - tu) % 1.6, start=0.2)
    chip(c, "MERKT SICH DIE UHRZEIT!", W / 2, 640, 54, scale=pop(u, tu - 0.2), icon=icon_check)


def monate(c, u, d, t):
    tm = rel("monate", "monate")
    calendar(c, W / 2, 880, 230, "3", "MONATE", top_col="#ff7a59", scale=pop(u, tm - 0.4))
    goldfish(c, W / 2, 1420, 1.0, t, face="happy")
    for i in range(5):
        sparkle(c, 200 + i * 170, 1220 + 40 * math.sin(t * 3 + i), 18, a=0.8)
    chip(c, "MINDESTENS 3 MONATE", W / 2, 1720, 58, bg=GREEN, icon=icon_check, scale=pop(u, rel("mindestens", "monate") - 0.1))


def urteil(c, u, d, t):
    s = pop(u, 0.0)
    if s > 0.01:
        c.save(); c.translate(540, 740); c.scale(s, s)
        rrect(c, -420, -150 + 12, 840, 300, 40); fill(c, (0, 0, 0, .3))
        rrect(c, -420, -150, 840, 300, 40); fill(c, WHITE)
        text(c, "Goldfische vergessen", 0, -45, 62, INK); text(c, "nach 3 Sekunden", 0, 45, 62, INK)
        c.restore()
    stamp(c, "MYTHOS", 560, 990, u, rel("mythos", "urteil") - 0.05, size=150)
    fishbowl(c, W / 2, 1430, 230, t)
    goldfish(c, W / 2 + 60 * math.sin(t * 1.5), 1470, 0.5, t, face="happy", flip=math.cos(t * 1.5) < 0)
    tm = rel("markier", "urteil")
    pulse = 1 + 0.04 * math.sin(max(0, u - tm) * 6)
    chip(c, "MARKIER DEIN GOLDFISCH-HIRN!", W / 2, 1760, 48, scale=pop(u, tm - 0.1) * pulse)


FN = {"hook": (hook, CORAL), "loop": (loop, NAVY), "hebel": (hebel, OCEAN), "uhr": (uhr, TEAL), "monate": (monate, MINT),
      "urteil": (urteil, CORAL)}


def sfx_events():
    ev = TM.whooshes()
    ev += [(TM.st["hook"][0] + 0.2, "bubbles"), (TM.at("drei", "hook") - 0.1, "tick_tock"), (TM.at("forschung", "loop") - 0.2, "page_flip"),
           (TM.at("drücken", "hebel") - 0.05, "pop_1"), (TM.at("futter", "hebel") - 0.1, "splash"),
           (TM.at("uhrzeit", "uhr") - 0.1, "ding_richtig"), (TM.at("monate", "monate") - 0.3, "level_up"),
           (TM.at("mythos", "urteil") + 0.15, "stempel"), (TM.at("mythos", "urteil") + 0.35, "buzzer_falsch")]
    return ev


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "video_noaudio.mp4")
    render(TM.scene_list(FN), WORDS, KEYS, TM.end, out, xfade=0.2)
