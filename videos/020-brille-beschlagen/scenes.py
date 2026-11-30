import sys, os, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from anim import *
from props import glasses, steam_dots, clock, ORANGE, DENIM
from objects import snowflakes, ICE
from sceneutil import Timing, bump

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; rel = TM.rel; END = TM.end; ST = TM.st; SEGS = TM.segs
KEYS = {"KÄLTE", "BRILLE", "WEISS", "WARUM", "WARME", "WASSERDAMPF", "EISKALT", "SCHLAGARTIG", "KALTE", "WENIGER",
        "MILLIONEN", "TRÖPFCHEN", "BESCHLAG", "WARM", "VERDUNSTEN", "SPEICHER"}
COZY = ("#ffb36b", "#c9572a")


def hook(c, u, d, t):
    snowflakes(c, t, n=35, a=0.8)
    sc = 0.94 + 0.06 * ease_out(u / 0.4)
    c.save(); c.translate(W / 2, 560); c.scale(sc, sc)
    text(c, "WARUM BESCHLÄGT", 0, -55, 84, WHITE, outline=INK, ow=18)
    text(c, "DIE BRILLE?", 0, 50, 100, YEL, outline=INK, ow=18)
    c.restore()
    tz = rel("zack", "hook")
    fog = ease_out(prog(u, tz - 0.1, 0.5))
    shake = 8 * bump(u, tz - 0.1, tz, tz + 0.3) * math.sin(t * 60)
    glasses(c, W / 2 + shake, 1180, 1.25, t, fog=fog)
    if fog > 0.5:
        chip(c, "KOMPLETT WEISS!", W / 2, 1520, 56, bg=WHITE, scale=pop(u, tz + 0.3))


def luft(c, u, d, t):
    steam_dots(c, 0, 450, W, 1450, t, n=60, a=0.8)
    s = pop(u, 0.1)
    if s > 0.01:  # Heizkörper
        c.save(); c.translate(W / 2, 1450); c.scale(s, s)
        for i in range(7):
            rrect(c, -330 + i * 95, -170, 80, 340, 30); fill(c, WHITE)
            rrect(c, -330 + i * 95, -170, 80, 340, 30); stroke(c, "#d9dde6", 6)
        c.restore()
        for i in range(3):
            c.move_to(W / 2 - 200 + i * 200, 1220 - 20 * math.sin(t * 3 + i))
            c.curve_to(W / 2 - 240 + i * 200, 1150, W / 2 - 160 + i * 200, 1100, W / 2 - 200 + i * 200, 1030)
            stroke(c, (1, 1, 1, 0.7), 12)
    chip(c, "WARME LUFT = VIEL WASSERDAMPF", W / 2, 640, 46, bg=WHITE, scale=pop(u, rel("wasserdampf", "luft") - 0.3))


def kalt(c, u, d, t):
    te = rel("eiskalt", "kalt"); ts = rel("schlagartig", "kalt")
    glasses(c, W / 2, 1150, 1.2, t, fog=0)
    a = prog(u, te - 0.2, 0.4)
    if a > 0:
        for r in (520, 580):
            c.save(); c.translate(W / 2, 1150); c.scale(1, 0.55)
            c.arc(0, 0, r + 15 * math.sin(t * 3), 0, 2 * math.pi); stroke(c, (0.6, 0.85, 1, 0.5 * a), 10); c.restore()
        snowflakes(c, t, n=14, seed=9, a=0.7 * a)
    chip(c, "BRILLE: EISKALT", W / 2, 640, 56, bg=(0.75, 0.9, 1, 1), scale=pop(u, te - 0.15))
    if u > ts - 0.2:  # Dampf strömt zum Glas
        rnd = random.Random(4)
        for i in range(26):
            p = ((t * 0.6 + rnd.random()) % 1.0)
            sx = rnd.choice((-1, 1)) * (700 - 400 * p); sy = 1150 + rnd.uniform(-300, 300) * (1 - p)
            col = (0.8 + 0.2 * (1 - p), 0.95, 1, 0.7)
            c.arc(W / 2 + sx, sy, 7, 0, 2 * math.pi); fill(c, col)
    chip(c, "LUFT KÜHLT SCHLAGARTIG AB", W / 2, 1640, 48, scale=pop(u, ts - 0.15))


def tropfen(c, u, d, t):
    tw = rel("weniger", "tropfen"); tm = rel("millionen", "tropfen"); tb = rel("beschlag", "tropfen")
    rrect(c, 90, 600, 900, 900, 260); fill(c, (0.85, 0.95, 1, 0.3))
    rrect(c, 90, 600, 900, 900, 260); stroke(c, "#2b2f3a", 34)
    g = prog(u, tm - 0.4, 2.2)
    rnd = random.Random(11)
    for i in range(int(260 * g)):
        px = rnd.uniform(170, 910); py = rnd.uniform(680, 1420); r = rnd.uniform(5, 22)
        c.arc(px, py, r, 0, 2 * math.pi); fill(c, (1, 1, 1, 0.8))
        c.arc(px - r * .3, py - r * .3, r * .3, 0, 2 * math.pi); fill(c, (1, 1, 1, 1))
    chip(c, "KALTE LUFT HÄLT WENIGER WASSER", W / 2, 520, 44, bg=WHITE, scale=pop(u, tw - 0.2))
    chip(c, "MILLIONEN TRÖPFCHEN", W / 2, 1640, 52, scale=pop(u, tm - 0.1))
    chip(c, "= BESCHLAG", W / 2, 1760, 60, bg=(0.75, 0.9, 1, 1), scale=pop(u, tb - 0.15))


def weg(c, u, d, t):
    tv = rel("verdunsten", "weg"); tsp = rel("speicher", "weg")
    fog = 1 - ease_in_out(prog(u, 0.3, max(0.5, tv + 0.6)))
    glasses(c, W / 2, 1050, 1.15, t, fog=fog)
    clock(c, 860, 1450, 110, t, label="", unit="", sweep=prog(u, 0.2, tv + 0.6), scale=pop(u, 0.2))
    chip(c, "GLAS WIRD WARM", 360, 1450, 46, bg=COZY[0], scale=pop(u, rel("warm", "weg") - 0.1))
    pulse = 1 + 0.04 * math.sin(max(0, u - tsp) * 6)
    chip(c, "SPEICHER DIR DAS", W / 2, 1700, 58, scale=pop(u, tsp - 0.1) * pulse, icon=icon_check)


FN = {"hook": (hook, ICE), "luft": (luft, COZY), "kalt": (kalt, DENIM), "tropfen": (tropfen, NAVY), "weg": (weg, COZY)}


def sfx_events():
    ev = TM.whooshes()
    ev += [(TM.at("zack", "hook") - 0.05, "pop_1"), (TM.st["hook"][0] + 0.2, "wind"), (TM.at("eiskalt", "kalt") - 0.1, "zap"),
           (TM.at("millionen", "tropfen") - 0.2, "sparkle"), (TM.at("beschlag", "tropfen") - 0.1, "ding_richtig"),
           (TM.at("speicher", "weg") - 0.1, "level_up")]
    return ev


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "video_noaudio.mp4")
    render(TM.scene_list(FN), WORDS, KEYS, TM.end, out, xfade=0.2)
