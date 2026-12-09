import sys, os, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from anim import *
from body import person
from props import ORANGE
from props3 import BURGUNDY, GLOW, FOREST, mug, string_lights, market_stall, thermometer, heat_arrows, scarf
from objects import snowflakes, thermal_body, beanie, big_x
from sceneutil import Timing, bump

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; rel = TM.rel; END = TM.end
KEYS = {"GLÜHWEIN", "WEIHNACHTSMARKT", "INNEN", "WARM", "WIRKLICH", "ALKOHOL", "BLUTGEFÄSSE", "BLUTGEFÄßE", "HAUT", "AUSSEN",
        "AUßEN", "FEHLT", "ORGANEN", "LUFT", "VERLOREN", "KÖRPERTEMPERATUR", "SINKT", "KÜHLST", "MYTHOS", "GEFÄHRLICH",
        "WÄRMEVERLUST", "UNBEMERKT", "LEBENSGEFÄHRLICH", "DRAUSSEN", "DRAUßEN", "KINDERPUNSCH", "APFELSAFT", "TEE", "TEIL"}
NIGHTICE = ("#5f8fd1", "#0b1e3d")
DARKRED = ("#4a2030", "#12060b")
WARMBG = ("#ffcf8a", "#c9562a")
SLATE = ("#4b5d8a", "#151b30")


def market_bg(c, t):
    snowflakes(c, t, n=30, seed=3, a=0.7)
    string_lights(c, 760, t)


def drinker(c, x, y, s, t, mood="happy", mug_col=("#ff6b5a", "#a81f2c"), lift=0.0, shirt=("#2f7d5b", "#164433")):
    person(c, x, y, s, t, kind="woman", mood=mood, shirt=shirt, hand_up=0.0)
    hx, hy = x, y - 560 * s + 4 * math.sin(t * 2.2 + 1) * s
    beanie(c, hx, hy - 78 * s, s * 1.02, col=("#ffd43b", "#d19a00"))
    scarf(c, x, y - 340 * s, s, t, col=("#d62839", "#7a0f1f"))
    mug(c, x + 215 * s, y + (-60 - 300 * lift) * s, 0.72 * s, t, col=mug_col)


def vessel(c, x, y, r_in, t, label=None):
    """Blutgefäß im Querschnitt mit fließenden Blutkörperchen."""
    c.arc(x, y, r_in + 26, 0, 2 * math.pi); fill_keep(c, "#ff9aa8"); stroke(c, INK, 8)
    c.arc(x, y, r_in, 0, 2 * math.pi); fill_keep(c, "#c81e3a"); stroke(c, "#7a0f1f", 5)
    rnd = random.Random(1)
    for k in range(int(4 + r_in / 12)):
        ang = rnd.random() * 6.28 + t * (0.5 + rnd.random()); rr = rnd.random() * r_in * 0.7
        c.save(); c.translate(x + math.cos(ang) * rr, y + math.sin(ang) * rr); c.scale(1, 0.6)
        c.arc(0, 0, max(8, r_in * 0.16), 0, 2 * math.pi); c.restore(); fill(c, "#ff5a6e")


def hook(c, u, d, t):
    market_bg(c, t)
    market_stall(c, 400, 1900, 0.95, t)
    mug(c, 800, 1400, 1.05, t)
    sc = 0.94 + 0.06 * ease_out(u / 0.4)
    c.save(); c.translate(W / 2, 540); c.scale(sc, sc)
    text(c, "GLÜHWEIN WÄRMT", 0, -62, 100, YEL, outline=INK, ow=18)
    text(c, "VON INNEN?", 0, 64, 110, WHITE, outline=INK, ow=18)
    c.restore()
    ti = rel("innen", "hook")
    if u > ti - 0.3:
        heat_arrows(c, 800, 1400, 200, t, a=pop(u, ti - 0.3), out=True, n=7, col=(1, .7, .3))


def loop(c, u, d, t):
    tw = rel("warm", "loop"); twr = rel("wirklich", "loop")
    market_bg(c, t)
    lift = bump(u, 0.2, 0.8, 2.6)
    drinker(c, W / 2, 1900, 0.8, t, mood="happy", lift=lift)
    if u > tw - 0.3:
        chip(c, "WIRD WARM!", W / 2, 940, 72, bg=(1, 0.6, 0.3, 1), icon=icon_check, scale=pop(u, tw - 0.3))
    if u > twr - 0.6:
        chip(c, "WAS PASSIERT WIRKLICH?", W / 2, 1080, 58, bg=WHITE, scale=pop(u, twr - 0.6))


def haut(c, u, d, t):
    ta = rel("alkohol", "haut"); tb = rel("blutgefäße", "haut"); tau = rel("außen", "haut"); tw = rel("warm", "haut")
    if u < tau - 0.4:
        w = ease_in_out(prog(u, tb - 0.1, 1.2))
        vessel(c, W / 2, 1120, 70 + 120 * w, t)
        chip(c, "ALKOHOL", W / 2, 600, 78, bg=YEL, scale=pop(u, ta - 0.3))
        if u > tb - 0.2:
            chip(c, "GEFÄSSE IN DER HAUT WEITEN SICH", W / 2, 1600, 46, bg=WHITE, scale=pop(u, tb - 0.2))
            for k in (-1, 1):
                ax = W / 2 + k * (230 + 120 * w)
                c.move_to(ax, 1120); c.line_to(ax + k * 60, 1120); c.move_to(ax + k * 35, 1095); c.line_to(ax + k * 62, 1120); c.line_to(ax + k * 35, 1145)
                c.set_line_cap(1); stroke(c, (1, 1, 1, w), 12)
        return
    uu = u - (tau - 0.4)
    k = ease_out(prog(uu, 0.0, 1.0))
    thermal_body(c, W / 2, 1250, 0.85, t, head=0.6 + 0.3 * k, arms=0.4 + 0.5 * k, legs=0.35 + 0.5 * k, torso=0.85, glow_waves=0.6 * k)
    chip(c, "WARMES BLUT NACH AUSSEN", W / 2, 560, 54, bg=(1, 0.6, 0.3, 1), scale=pop(uu, 0.0))
    if u > tw - 0.4:
        chip(c, "FÜHLT SICH KURZ WARM AN", W / 2, 1830, 52, bg=WHITE, scale=pop(u, tw - 0.4))


def kern(c, u, d, t):
    tf = rel("fehlt", "kern"); to = rel("organen", "kern"); tl = rel("luft", "kern")
    cool = ease_in_out(prog(u, tf - 0.4, 3.0))
    thermal_body(c, W / 2, 1250, 0.85, t, head=0.85 - 0.25 * cool, arms=0.85 - 0.4 * cool, legs=0.8 - 0.4 * cool, torso=0.9 - 0.5 * cool)
    if u > to - 0.5:
        # Wärme wandert von innen (Organe) nach außen
        for kk in range(5):
            ph = (t * 0.8 + kk / 5) % 1
            c.arc(W / 2, 1120, 30 + ph * 170, 0, 2 * math.pi); stroke(c, (1, 0.6, 0.2, 0.6 * (1 - ph)), 8)
    if u > tl - 0.5:
        heat_arrows(c, W / 2, 1150, 300, t, a=pop(u, tl - 0.5), out=True, n=10, col=(1, .55, .25))
    chip(c, "WÄRME FEHLT INNEN", W / 2, 560, 62, bg=(0.6, 0.8, 1, 1), scale=pop(u, tf - 0.3))
    if u > to - 0.3:
        chip(c, "VON DEN ORGANEN ABGEZOGEN", W / 2, 1810, 48, bg=WHITE, scale=pop(u, to - 0.3))
    if u > tl - 0.3:
        chip(c, "AB AN DIE KALTE LUFT", W / 2, 690, 54, bg=YEL, scale=pop(u, tl - 0.3))


def urteil(c, u, d, t):
    ts = rel("sinkt", "urteil"); tk = rel("kühlst", "urteil"); tm = rel("mythos", "urteil")
    snowflakes(c, t, n=25, seed=6)
    fr = 0.75 - 0.4 * ease_in_out(prog(u, ts - 0.8, 1.6))
    thermometer(c, 300, 1250, 1.5, fr, col=(0.35 + 0.65 * fr, 0.5, 1 - fr, 1))
    for k in range(3):
        ph = (t * 0.9 + k / 3) % 1
        c.move_to(300 + 120, 900 + ph * 240); c.line_to(300 + 120, 960 + ph * 240); c.move_to(300 + 100, 940 + ph * 240); c.line_to(420, 965 + ph * 240); c.line_to(440, 940 + ph * 240)
        c.set_line_cap(1); stroke(c, (0.6, 0.85, 1, 1 - ph), 10)
    chip(c, "KÖRPERTEMPERATUR", 700, 900, 50, bg=WHITE, scale=pop(u, 0.4))
    if u > ts - 0.3:
        chip(c, "SINKT", 700, 1030, 70, bg=(0.6, 0.85, 1, 1), scale=pop(u, ts - 0.3))
    if u > tk - 0.3:
        chip(c, "DU KÜHLST AUS", 700, 1180, 56, bg=YEL, scale=pop(u, tk - 0.3))
    stamp(c, "MYTHOS", W / 2, 1650, u, tm - 0.15, col=RED, size=160, ang=-8)


def loop2(c, u, d, t):
    tg = rel("gefährlich", "loop2"); tw = rel("wärmeverlust", "loop2")
    snowflakes(c, t, n=50, seed=2)
    drinker(c, W / 2, 1800, 0.85, t, mood="happy", lift=0.0)
    if u > tg - 0.3:
        chip(c, "ACHTUNG", W / 2, 600, 84, bg=RED, fg=WHITE, icon=icon_warn, scale=pop(u, tg - 0.3))
    if u > tw - 0.4:
        speech_bubble(c, W / 2, 860, 640, 130, "„MIR IST DOCH WARM!“", 50, scale=pop(u, tw - 0.4))


def gefahr(c, u, d, t):
    tu = rel("unbemerkt", "gefahr"); tl = rel("lebensgefährlich", "gefahr"); td = rel("draußen", "gefahr")
    cool = ease_in_out(prog(u, tu - 0.5, 4.0))
    snowflakes(c, t, n=int(30 + 50 * cool), seed=5)
    thermal_body(c, W / 2, 1250, 0.85, t, head=0.6 - 0.4 * cool, arms=0.45 - 0.35 * cool, legs=0.4 - 0.32 * cool, torso=0.55 - 0.4 * cool)
    chip(c, "UNBEMERKT AUSKÜHLEN", W / 2, 560, 60, bg=(0.6, 0.85, 1, 1), scale=pop(u, tu - 0.3))
    if u > tl - 0.3:
        chip(c, "LEBENSGEFÄHRLICH", W / 2, 690, 64, bg=RED, fg=WHITE, icon=icon_warn, scale=pop(u, tl - 0.3) * (1 + 0.03 * math.sin(u * 10)))
    if u > td - 0.5:
        chip(c, "VOR ALLEM: LANGE DRAUSSEN", W / 2, 1830, 50, bg=WHITE, scale=pop(u, td - 0.5))


def tipp(c, u, d, t):
    tk = rel("kinderpunsch", "tipp"); ta = rel("apfelsaft", "tipp"); tt = rel("tee", "tipp"); tz = rel("zieh", "tipp")
    chip(c, "LIEBER OHNE ALKOHOL", W / 2, 560, 62, bg=YEL, icon=icon_check, scale=pop(u, 0.4))
    if u < tz - 0.4:
        if u < tk - 0.3:
            mug(c, W / 2, 1150, 1.1, t)
            big_x(c, W / 2, 1150, 230, a=min(1, u * 3))
            chip(c, "KEIN GLÜHWEIN ZUM AUFWÄRMEN", W / 2, 1600, 50, bg=WHITE, scale=pop(u, 0.2))
            return
        items = [(tk, "KINDERPUNSCH", ("#ff6b5a", "#a81f2c"), "#9e1b32", 290, 1000), (ta, "APFELSAFT", ("#ffd43b", "#d19a00"), "#e88a1a", 790, 1000),
                 (tt, "TEE", ("#7be3b0", "#167a5a"), "#8a5a2b", 540, 1480)]
        for tt_, lab, col, drink, x, y in items:
            s = pop(u, tt_ - 0.3)
            if s > 0.01:
                mug(c, x, y, 0.7 * s, t, col=col, drink=drink, star=(lab == "KINDERPUNSCH"))
                text(c, lab, x, y + 220, 50, WHITE, outline=INK, ow=10)
        if u > ta - 0.3:
            chip(c, "MIT ZIMT", 790, 1310, 42, bg=WHITE, scale=pop(u, ta + 0.4))
        return
    uu = u - (tz - 0.4)
    drinker(c, W / 2, 1820, 0.85, t, mood="happy", mug_col=("#7be3b0", "#167a5a"))
    chip(c, "UND WARM ANZIEHEN", W / 2, 720, 60, bg=WHITE, icon=icon_check, scale=pop(uu, 0.0))


def cta(c, u, d, t):
    market_bg(c, t)
    market_stall(c, W / 2, 1950, 1.05, t, sign="PUNSCH")
    tt = rel("teil", "cta")
    pulse = 1 + 0.05 * math.sin(max(0, u - tt) * 7)
    chip(c, "TEIL DAS MIT DEINER", W / 2, 560, 60, bg=YEL, scale=pop(u, tt - 0.1) * pulse)
    chip(c, "WEIHNACHTSMARKT-CREW!", W / 2, 690, 60, bg=WHITE, scale=pop(u, tt + 0.4) * pulse)


FN = {"hook": (hook, BURGUNDY), "loop": (loop, GLOW), "haut": (haut, DARKRED), "kern": (kern, SLATE), "urteil": (urteil, NIGHTICE),
      "loop2": (loop2, PLUM), "gefahr": (gefahr, NAVY), "tipp": (tipp, WARMBG), "cta": (cta, BURGUNDY)}


def sfx_events():
    ev = TM.whooshes()
    ev += [(0.05, "glass_clink"), (TM.at("warm", "loop") - 0.2, "sparkle"), (TM.at("blutgefäße", "haut") - 0.1, "heartbeat"),
           (TM.at("luft", "kern") - 0.2, "wind"), (TM.at("mythos", "urteil") - 0.15, "stempel"),
           (TM.at("mythos", "urteil") + 0.25, "buzzer_falsch"), (TM.at("gefährlich", "loop2") - 0.2, "impact"),
           (TM.at("lebensgefährlich", "gefahr") - 0.2, "heartbeat"), (TM.at("kinderpunsch", "tipp") - 0.2, "pop_1"),
           (TM.at("tee", "tipp") - 0.1, "pop_2"), (TM.at("teil", "cta") - 0.1, "ding_richtig")]
    return ev


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "video_noaudio.mp4")
    render(TM.scene_list(FN), WORDS, KEYS, TM.end, out, xfade=0.2)
