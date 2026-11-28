import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from anim import *
from props import magnifier, DENIM
from objects import jeans_front, pocket_watch, coin, earbud, big_x, WARM, DENIM2
from sceneutil import Timing, bump

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; rel = TM.rel; END = TM.end
KEYS = {"WINZIGE", "TASCHE", "JEANS", "WOFÜR", "MÜNZEN", "KOPFHÖRER", "NOPE", "ALLERERSTEN",
        "ACHTZEHNHUNDERTDREIUNDSIEBZIG", "TASCHENUHR", "WATCH", "POCKET", "FOLG"}
GOLD = ("#f7d774", "#a86a12")


def hook(c, u, d, t):
    sc = 0.95 + 0.05 * ease_out(u / 0.4)
    c.save(); c.translate(W / 2, 600); c.scale(sc, sc)
    text(c, "WOFÜR IST", 0, -60, 100, WHITE, outline=INK, ow=18)
    text(c, "DIESE TASCHE?", 0, 50, 100, YEL, outline=INK, ow=18)
    c.restore()
    z = 1.0 + 0.25 * ease_in_out(prog(u, 0.6, 2.5))
    px, py = jeans_front(c, 470 - 120 * (z - 1) * 2, 1280, 0.95 * z, t, glow=prog(u, rel("tasche", "hook"), 0.4))
    mx = px + 30 + 25 * math.sin(t * 1.8); my = py + 20 + 18 * math.cos(t * 2.3)
    magnifier(c, mx, my, 125 * pop(u, rel("wofür", "hook") - 0.2) + 0.001)
    if u > rel("eigentlich", "hook") - 0.1:
        chip(c, "???", px + 10, py - 230, 60, bg=WHITE, scale=pop(u, rel("eigentlich", "hook") - 0.1))


def raten(c, u, d, t):
    tm, tk, tn = rel("münzen", "raten"), rel("kopfhörer", "raten"), rel("nope", "raten")
    jeans_front(c, 540, 1420, 0.8, t, glow=0.6)
    s1 = pop(u, tm - 0.1)
    if s1 > 0.01:
        for i, (x, y) in enumerate(((330, 900), (450, 820), (380, 1010))):
            coin(c, x, y - 15 * math.sin(t * 3 + i), 55 * s1, t + i, "1")
        chip(c, "MÜNZEN?", 380, 680, 52, bg=WHITE, scale=s1)
    s2 = pop(u, tk - 0.1)
    if s2 > 0.01:
        earbud(c, 700, 900 - 10 * math.sin(t * 3), 1.1 * s2, ang=0.35)
        earbud(c, 820, 930 - 10 * math.sin(t * 3 + 1), 1.1 * s2, ang=-0.3)
        chip(c, "KOPFHÖRER?", 760, 680, 52, bg=WHITE, scale=s2)
    a = prog(u, tn - 0.05, 0.2)
    big_x(c, 400, 880, 150 * (0.6 + 0.4 * back(a)), a)
    big_x(c, 760, 880, 150 * (0.6 + 0.4 * back(a)), a)


def antwort(c, u, d, t):
    ta, tj = rel("allerersten", "antwort"), rel("achtzehnhundertdreiundsiebzig", "antwort")
    # alte Jeans in Sepia-Rahmen
    s = pop(u, 0.0)
    if s > 0.01:
        c.save(); c.translate(540, 1250); c.scale(s, s); c.rotate(-0.04)
        rrect(c, -360, -400 + 14, 720, 800, 30); fill(c, (0, 0, 0, .3))
        rrect(c, -360, -400, 720, 800, 30); fill(c, "#f3e3c3")
        rrect(c, -320, -360, 640, 640, 18); fill(c, "#d7bf8f")
        c.restore()
        jeans_front(c, 540, 1240, 0.62 * s, t, glow=0.0)
        c.save(); c.translate(540, 1250); c.scale(s, s); c.rotate(-0.04)
        rrect(c, -320, -360, 640, 640, 18); c.set_source_rgba(0.55, 0.38, 0.15, 0.35); c.fill()
        text(c, "DIE ERSTEN JEANS", 0, 330, 44, "#5a3d14")
        c.restore()
    calendar(c, 790, 780, 160, "1873", "SEIT", top_col="#c2185b", scale=pop(u, tj - 0.15))
    chip(c, "SCHON AUF DEN ALLERERSTEN", W / 2, 1740, 46, scale=pop(u, ta - 0.2))


def uhr(c, u, d, t):
    tu, tw = rel("taschenuhr", "uhr"), rel("watch", "uhr")
    w = ease_out(prog(u, tu - 0.35, 0.7))
    jeans_front(c, 330, 1420, 1.25, t, glow=0.4 * (1 - w), watch=w)
    stamp(c, "TASCHENUHR!", 540, 640, u, tu, col=GREEN, size=110, ang=-6)
    if u > tw - 0.3:
        chip(c, "„WATCH POCKET“", W / 2, 1740, 60, scale=pop(u, tw - 0.2))
        chip(c, "= UHRENTASCHE", W / 2, 1600, 46, bg=WHITE, scale=pop(u, tw + 0.3))
    for i in range(3):
        a = bump(u, tu + 0.1 * i, tu + 0.4 + 0.1 * i, tu + 1.4)
        if a > 0: sparkle(c, 640 + 90 * i, 900 - 50 * i, 40 * a)


def cta(c, u, d, t):
    pocket_watch(c, 540, 980, 1.5 * pop(u, 0.0) + 0.001, t * 2, chain=1.0)
    gum_ball(c, 250, 1350, 120, t, face="happy", squish=0.05 * math.sin(t * 6), col="#7aa7ff", col_d="#2e4fa3")
    tf = rel("folg", "cta")
    pulse = 1 + 0.05 * math.sin(max(0, u - tf) * 7)
    chip(c, "FOLG FÜR MEHR ALLTAGSRÄTSEL", W / 2, 1640, 46, scale=pop(u, tf - 0.15) * pulse)
    chip(c, "JETZT WEISST DU'S!", W / 2, 640, 62, bg=WHITE, scale=pop(u, 0.05))


FN = {"hook": (hook, DENIM2), "raten": (raten, PLUM), "antwort": (antwort, ("#c9a36a", "#5a3a17")),
      "uhr": (uhr, GOLD), "cta": (cta, DENIM)}


def sfx_events():
    ev = TM.whooshes()
    ev += [(TM.at("tasche", "hook"), "sparkle"), (TM.at("münzen", "raten") - 0.05, "cash"),
           (TM.at("kopfhörer", "raten") - 0.05, "pop_1"), (TM.at("nope", "raten"), "buzzer_falsch"),
           (TM.at("achtzehnhundertdreiundsiebzig", "antwort") - 0.1, "page_flip"),
           (TM.at("taschenuhr", "uhr") - 0.3, "tick_tock"), (TM.at("taschenuhr", "uhr"), "ding_richtig"),
           (TM.at("folg", "cta") - 0.1, "level_up")]
    return ev


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "video_noaudio.mp4")
    render(TM.scene_list(FN), WORDS, KEYS, TM.end, out, xfade=0.2)
