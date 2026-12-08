import sys, os, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from anim import *
from props import ORANGE, SKY, MINT
from props2 import lamp_post, tongue_contact, OUT
from objects import big_x, snowflakes, pie_percent
from sceneutil import Timing, bump

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; rel = TM.rel; END = TM.end; ST = TM.st; SEGS = TM.segs
KEYS = {"ZUNGE", "LATERNENPFAHL", "KLEBEN", "WIRKLICH", "METALL", "WÄRME", "SCHNELLER", "SPEICHEL", "GEFRIERT",
        "EISBRÜCKE", "FEST", "VERRÜCKT", "LABOR", "SCHWEINEZUNGEN", "SIEBENEINHALB", "HÄLFTE", "GEWEBE",
        "RUCKARTIG", "WARMES", "WASSER", "DRAUFHAUCHEN", "FREI", "SPEICHER", "FROST"}
FROST = ("#b9a6ff", "#3c2f8a")
NIGHT = ("#2c3e6b", "#0b1226")
LAB = ("#e8f4ff", "#7aa8d6")
WARMBG = ("#ffcf8a", "#d9662b")


def pole_kid(c, x_pole, base_y, s_pole, kx, ky, ks, t, mood="worried", tongue=1.0, wiggle=0.0):
    lamp_post(c, x_pole, base_y, s_pole, t, light=0.0)
    kid(c, kx + wiggle * 8 * math.sin(t * 25), ky, ks, t, mood=mood)
    if tongue > 0.01:
        mx, my = kx + wiggle * 8 * math.sin(t * 25), ky + 0.42 * ks
        x1 = x_pole - 36 * s_pole
        tx = mx + (x1 - mx) * tongue
        rrect(c, mx, my - 16, max(10, tx - mx), 32, 16); fill_keep(c, "#ff7f96"); stroke(c, OUT, 5)


def hook(c, u, d, t):
    snowflakes(c, t, n=45)
    sc = 0.95 + 0.05 * ease_out(u / 0.4)
    c.save(); c.translate(W / 2, 520); c.scale(sc, sc)
    text(c, "ZUNGE AM PFAHL", 0, -60, 104, YEL, outline=INK, ow=18)
    text(c, "FESTGEKLEBT?", 0, 62, 96, WHITE, outline=INK, ow=18)
    c.restore()
    tk = rel("kleben", "hook")
    pole_kid(c, 760, 1900, 0.8, 470, 1200, 190, t, tongue=ease_out(prog(u, 0.2, 0.6)), wiggle=bump(u, tk - 0.3, tk, tk + 1.0))
    if u > tk - 0.2:
        chip(c, "KLEBT FEST!", 330, 1560, 58, bg=YEL, icon=icon_warn, scale=pop(u, tk - 0.2))


def loop(c, u, d, t):
    tw = rel("weihnachtsfilm", "loop"); tr = rel("wirklich", "loop")
    s = pop(u, 0.0)
    c.save(); c.translate(W / 2, 1050); c.scale(s, s); c.translate(-W / 2, -1050)
    rrect(c, 140, 700, 800, 620, 40); fill_keep(c, "#20253a"); stroke(c, OUT, 12)
    rrect(c, 175, 735, 730, 550, 24); fill(c, NIGHT[0])
    c.save(); rrect(c, 175, 735, 730, 550, 24); c.clip()
    c.translate(540, 1010); c.scale(0.45, 0.45); c.translate(-540, -1010)
    pole_kid(c, 760, 1900, 0.8, 470, 1200, 190, t, tongue=1.0, wiggle=1.0)
    c.restore()
    for k in (-1, 1):
        c.move_to(540 + 120 * k, 1320); c.line_to(540 + 200 * k, 1420); stroke(c, OUT, 14)
    c.restore()
    chip(c, "NUR EIN FILMWITZ?", W / 2, 1560, 62, bg=WHITE, scale=pop(u, tw - 0.3))
    if u > tr - 0.2:
        chip(c, "PASSIERT WIRKLICH", W / 2, 1700, 62, bg=GREEN, icon=icon_check, scale=pop(u, tr - 0.2))


def metall(c, u, d, t):
    tw = rel("wärme", "metall"); ts = rel("schneller", "metall")
    tongue_contact(c, 540, 1080, 1.05, t, heat=ease_out(prog(u, tw - 0.3, 0.6)))
    chip(c, "METALL LEITET WÄRME", W / 2, 600, 58, bg=YEL, scale=pop(u, tw - 0.2))
    if u > ts - 0.3:
        chip(c, "WÄRME FLIESST AB", W / 2, 1620, 58, bg=(1, 0.55, 0.3, 1), scale=pop(u, ts - 0.3))
        chip(c, "SCHNELLER ALS NACHSCHUB", W / 2, 1760, 52, bg=WHITE, scale=pop(u, ts + 0.6))


def eis(c, u, d, t):
    tg = rel("gefriert", "eis"); te = rel("eisbrücke", "eis"); tf = rel("fest", "eis")
    ice = ease_in_out(prog(u, tg - 0.3, 1.2))
    snowflakes(c, t, n=int(30 * ice), seed=9, a=0.8)
    tongue_contact(c, 540, 1080, 1.05, t, heat=0.4 * (1 - ice), ice=ice)
    chip(c, "SPEICHEL GEFRIERT", W / 2, 600, 58, bg=WHITE, scale=pop(u, tg - 0.2))
    if u > te - 0.3:
        c.save(); c.translate(610, 1080)
        c.arc(0, 0, 150, 0, 2 * math.pi); stroke(c, (1, 1, 1, 0.9 * pop(u, te - 0.3)), 10)
        c.restore()
        chip(c, "EISBRÜCKE", 610, 1300, 60, bg=(0.6, 0.9, 1, 1), scale=pop(u, te - 0.2))
    if u > tf - 0.3:
        stamp(c, "FEST!", W / 2, 1650, u, tf - 0.2, col=RED, size=120, ang=-8)


def beaker(c, x, y, s, t, fill_col=(0.4, 0.85, 1, 0.8)):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-60, -200); c.line_to(-60, -60); c.line_to(-170, 160); c.curve_to(-180, 190, -160, 210, -130, 210)
    c.line_to(130, 210); c.curve_to(160, 210, 180, 190, 170, 160); c.line_to(60, -60); c.line_to(60, -200); c.close_path()
    fill_keep(c, (1, 1, 1, 0.35)); stroke(c, OUT, 9)
    c.move_to(-118, 60); c.line_to(118, 60); c.line_to(170, 160); c.curve_to(180, 190, 160, 210, 130, 210)
    c.line_to(-130, 210); c.curve_to(-160, 210, -180, 190, -170, 160); c.close_path(); fill(c, fill_col)
    for k in range(5):
        ph = (t * 0.8 + k / 5) % 1
        c.arc(-60 + k * 30, 190 - ph * 160, 10, 0, 2 * math.pi); fill(c, (1, 1, 1, 0.8 * (1 - ph)))
    rrect(c, -80, -220, 160, 30, 12); fill_keep(c, (1, 1, 1, 0.6)); stroke(c, OUT, 7)
    c.restore()


def loop2(c, u, d, t):
    tl = rel("labor", "loop2"); ts = rel("schweinezungen", "loop2")
    beaker(c, 300, 1120, 1.2, t)
    beaker(c, 780, 1180, 0.9, t + 1, fill_col=(1, 0.6, 0.75, 0.8))
    chip(c, "LABORTEST", W / 2, 650, 70, bg=YEL, scale=pop(u, tl - 0.2))
    if u > ts - 0.3:
        chip(c, "MIT SCHWEINEZUNGEN!", W / 2, 1600, 60, bg=(1, 0.6, 0.75, 1), scale=pop(u, ts - 0.3))


def thermo(c, x, y, s, frac, col="#4fc3ff"):
    c.save(); c.translate(x, y); c.scale(s, s)
    rrect(c, -34, -260, 68, 330, 34); fill_keep(c, WHITE); stroke(c, OUT, 8)
    c.arc(0, 110, 62, 0, 2 * math.pi); fill_keep(c, col); stroke(c, OUT, 8)
    h = 300 * max(0, min(1, frac)); rrect(c, -16, 80 - h, 32, h + 30, 16); fill(c, col)
    c.restore()


def labor(c, u, d, t):
    tm = rel("minus", "labor"); th = rel("hälfte", "labor"); tg = rel("gewebe", "labor")
    split = th - 1.0
    if u < split:
        thermo(c, 270, 1100, 1.3, 0.75 - 0.5 * ease_out(prog(u, tm - 0.4, 1.0)))
        s = pop(u, tm)
        if s > 0.01:
            c.save(); c.translate(680, 1000); c.scale(s, s)
            text(c, "−7,5 °C", 0, 0, 150, WHITE, outline=INK, ow=20); c.restore()
        chip(c, "AM STÄRKSTEN KLEBRIG", 680, 1220, 46, bg=YEL, scale=pop(u, tm + 0.5))
    else:
        uu = u - split
        pie_percent(c, W / 2, 1050, 280, 0.54 * ease_out(prog(uu, 0.3, 1.0)), col=RED, scale=pop(uu, 0.0))
        chip(c, "MEHR ALS DIE HÄLFTE", W / 2, 620, 60, bg=WHITE, scale=pop(uu, 0.1))
        if u > tg - 0.3:
            chip(c, "GEWEBE RISS AB", W / 2, 1540, 62, bg=RED, fg=WHITE, icon=icon_warn, scale=pop(u, tg - 0.3))


def tipp(c, u, d, t):
    tr = rel("ruckartig", "tipp"); tw = rel("warmes", "tipp"); th = rel("draufhauchen", "tipp"); tf = rel("frei", "tipp")
    if u < tw - 0.4:
        pole_kid(c, 760, 1900, 0.8, 470, 1150, 190, t, mood="worried", tongue=1.0)
        if u > tr - 0.3:
            big_x(c, 300, 820, 120, a=min(1, (u - tr + 0.3) * 3))
            chip(c, "NICHT ZIEHEN!", W / 2, 620, 76, bg=RED, fg=WHITE, icon=icon_x, scale=pop(u, tr - 0.3))
        return
    uu = u - (tw - 0.4)
    warm = ease_in_out(prog(u, tw, 1.5))
    free = ease_out(prog(u, tf - 0.6, 0.6))
    c.save(); c.translate(-180 * free, 0)
    tongue_contact(c, 540, 1150, 0.95, t, ice=1 - warm, warm=warm * (1 - free))
    c.restore()
    # Becher mit warmem Wasser
    c.save(); c.translate(740, 700); c.rotate(0.6 * ease_out(prog(uu, 0.1, 0.4)))
    rrect(c, -80, -100, 160, 200, 26); fill_keep(c, "#ff7a59"); stroke(c, OUT, 8)
    c.arc(95, 0, 45, -1.3, 1.3); stroke(c, OUT, 12)
    c.restore()
    for k in range(4):
        ph = (t * 1.3 + k / 4) % 1
        c.move_to(640 + k * 20, 600 - ph * 60); c.rel_curve_to(15, -20, -15, -40, 0, -60)
        c.set_line_width(7); c.set_source_rgba(1, 1, 1, 0.6 * (1 - ph)); c.stroke()
    chip(c, "WARMES WASSER", W / 2, 1600, 60, bg=(1, 0.55, 0.3, 1), scale=pop(u, tw - 0.1))
    if u > th - 0.3:
        chip(c, "ODER WARM HAUCHEN", W / 2, 1740, 56, bg=WHITE, scale=pop(u, th - 0.3))
    if u > tf - 0.3:
        chip(c, "FREI!", 280, 600, 70, bg=GREEN, icon=icon_check, scale=pop(u, tf - 0.3))


def cta(c, u, d, t):
    snowflakes(c, t, n=40)
    kid(c, W / 2, 1050, 260, t, mood="happy")
    ts = rel("speicher", "cta")
    pulse = 1 + 0.05 * math.sin(max(0, u - ts) * 7)
    chip(c, "SPEICHER DIR DAS!", W / 2, 1650, 68, bg=YEL, scale=pop(u, ts - 0.1) * pulse)


FN = {"hook": (hook, FROST), "loop": (loop, ORANGE), "metall": (metall, SKY), "eis": (eis, NIGHT),
      "loop2": (loop2, LAB), "labor": (labor, PLUM), "tipp": (tipp, WARMBG), "cta": (cta, FROST)}


def sfx_events():
    ev = TM.whooshes()
    ev += [(0.05, "wind"), (TM.at("kleben", "hook") - 0.2, "boing"), (TM.at("wirklich", "loop") - 0.2, "ding_richtig"),
           (TM.at("gefriert", "eis") - 0.1, "sparkle"), (TM.at("fest", "eis") - 0.1, "stempel"),
           (TM.at("labor", "loop2") - 0.3, "bubbles"), (TM.at("minus", "labor") - 0.1, "impact"),
           (TM.at("ruckartig", "tipp") - 0.1, "buzzer_falsch"), (TM.at("warmes", "tipp") - 0.1, "splash"),
           (TM.at("frei", "tipp") - 0.1, "level_up"), (TM.at("speicher", "cta") - 0.1, "pop_1")]
    return ev


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "video_noaudio.mp4")
    render(TM.scene_list(FN), WORDS, KEYS, TM.end, out, xfade=0.2)
