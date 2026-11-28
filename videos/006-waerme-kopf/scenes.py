import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from anim import *
from body import person
from props import magnifier, papers
from objects import beanie, snowflakes, thermal_body, cold_suit, pie_percent, ICE, WARM
from sceneutil import Timing, bump

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; rel = TM.rel; END = TM.end
KEYS = {"STIMMT", "KOPF", "HÄLFTE", "KÖRPERWÄRME", "MÜTZE", "FORSCHUNG", "ZEHN", "PROZENT", "HAUTFLÄCHE",
        "WÄRME", "FREI", "ARME", "BEINE", "MYTHOS", "MILITÄR-TESTS", "KÄLTEANZÜGEN", "KLEIDUNG", "SPEICHER", "WINTER"}
COCOA = ("#b98563", "#4a2618"); FROST = ("#9fb8ff", "#232f6b"); THERM = ("#2a1450", "#07031a")
COAT = ("#e2574c", "#9e2b24")


def man(c, x, y, s, t, mood="happy", hat=0.0, shiver=0.0, hat_col=("#ff5a6e", "#b8233a")):
    dx = shiver * 6 * math.sin(t * 40)
    person(c, x + dx, y, s, t, kind="man", mood=mood, shirt=COAT)
    if hat > 0.01:
        hy = y + (-560 - 95) * s - (1 - ease_out(hat)) * 500
        beanie(c, x + dx, hy, s * 1.02, col=hat_col)


def hook(c, u, d, t):
    snowflakes(c, t, n=45)
    sc = 0.95 + 0.05 * ease_out(u / 0.4)
    c.save(); c.translate(W / 2, 590); c.scale(sc, sc)
    text(c, "HÄLFTE DER WÄRME", 0, -55, 88, WHITE, outline=INK, ow=18)
    text(c, "ÜBER DEN KOPF?", 0, 50, 96, YEL, outline=INK, ow=18)
    c.restore()
    man(c, 400, 1370, 0.62, t, mood="worried", shiver=1.0)
    # aufsteigende Wärme über dem Kopf
    hx, hy = 400, 1370 - 560 * 0.62
    for k in range(3):
        ph = (t * 0.7 + k / 3) % 1
        c.move_to(hx - 60 + k * 60, hy - 120 - ph * 220)
        c.curve_to(hx - 90 + k * 60, hy - 170 - ph * 220, hx - 30 + k * 60, hy - 210 - ph * 220, hx - 60 + k * 60, hy - 260 - ph * 220)
        c.set_line_cap(cairo.LINE_CAP_ROUND); stroke(c, (1, .55, .2, 0.9 * (1 - ph)), 16)
    th = rel("hälfte", "hook")
    pie_percent(c, 840, 1060, 120, 0.5 * ease_out(prog(u, th, 0.6)), col="#ff7a2f", label="50 %?", scale=pop(u, th - 0.2))


def muetze(c, u, d, t):
    snowflakes(c, t, n=30, seed=9)
    tm, tf = rel("mütze", "muetze"), rel("forschung", "muetze")
    hat = prog(u, tm - 0.3, 0.45)
    man(c, 540 - 120 * prog(u, tf - 0.6, 0.6), 1400, 0.66, t, mood="happy" if hat >= 1 else "worried", hat=hat, shiver=1 - hat)
    speech_bubble(c, 540, 700, 640, 170, "IMMER MÜTZE AUF!", 64, scale=pop(u, tm - 0.4) * (1 - prog(u, tf - 0.5, 0.3)))
    s = pop(u, tf - 0.25)
    if s > 0.01:
        papers(c, 820, 1180, 1.2 * s, n=5)
        magnifier(c, 830 + 30 * math.sin(t * 2), 1080 + 20 * math.cos(t * 2.4), 110 * s)
        chip(c, "WAS SAGT DIE FORSCHUNG?", W / 2, 700, 52, scale=s)


def flaeche(c, u, d, t):
    tz = rel("zehn", "flaeche"); th = rel("hautfläche", "flaeche")
    # Körper-Umriss: Kopf leuchtet gelb, Rest weiß
    c.save(); c.translate(360, 1230); c.scale(0.95, 0.95)
    hl = ease_out(prog(u, 0.2, 0.5))
    for path, col in ((lambda: (rrect(c, -150, 160, 130, 470, 60), rrect(c, 20, 160, 130, 470, 60)), WHITE),
                      (lambda: (c.save(), c.translate(-215, -300), c.rotate(0.16), rrect(c, -60, 0, 120, 480, 60), c.restore(),
                                c.save(), c.translate(215, -300), c.rotate(-0.16), rrect(c, -60, 0, 120, 480, 60), c.restore()), WHITE),
                      (lambda: rrect(c, -190, -340, 380, 560, 90), WHITE), (lambda: rrect(c, -50, -430, 100, 110, 30), WHITE)):
        c.new_path(); path(); c.set_source_rgba(1, 1, 1, .85); c.fill_preserve(); stroke(c, "#1b1f3a", 7)
    c.new_path(); c.arc(0, -520, 110, 0, 2 * math.pi)
    c.set_source_rgba(*hexc(YEL)); c.fill_preserve(); stroke(c, "#1b1f3a", 7)
    if hl > 0:
        c.arc(0, -520, 110 + 30 * hl + 8 * math.sin(t * 6), 0, 2 * math.pi); c.set_line_width(10); c.set_source_rgba(*hexc(YEL, .6 * hl)); c.stroke()
    c.restore()
    pie_percent(c, 820, 900, 130, 0.1 * ease_out(prog(u, tz, 0.6)), col=YEL, label="≈ 10 %", scale=pop(u, tz - 0.2))
    chip(c, "NUR ~10 % DER HAUT", W / 2, 1740, 56, scale=pop(u, th - 0.2))


def waerme(c, u, d, t):
    tk, ta, tb = rel("kopf", "waerme"), rel("arme", "waerme"), rel("beine", "waerme")
    tf = rel("frei", "waerme")
    base = 0.25
    r0 = 0.35 * ease_out(prog(u, tf, 0.6))
    hv = base + r0 + 0.4 * ease_out(prog(u, tk - 0.1, 0.4))
    av = base + r0 + 0.4 * ease_out(prog(u, ta - 0.1, 0.4))
    lv = base + r0 + 0.4 * ease_out(prog(u, tb - 0.1, 0.4))
    thermal_body(c, 540, 1180, 0.95, t, head=hv, arms=av, legs=lv, torso=0.3, glow_waves=0.6)
    chip(c, "WÄRMEBILD", 200, 580, 44, bg=WHITE, scale=pop(u, 0.1))
    # Skala
    for i in range(40):
        from objects import heat_colour
        c.rectangle(960, 1500 - i * 18, 40, 18); c.set_source_rgba(*heat_colour(i / 39), 1); c.fill()
    text(c, "WARM", 980, 760, 30, WHITE, outline=INK, ow=6); text(c, "KALT", 980, 1540, 30, WHITE, outline=INK, ow=6)
    chip(c, "WO HAUT FREI IST", W / 2, 1720, 56, scale=pop(u, tf - 0.3))
    for tt, lab, x in ((tk, "KOPF", 300), (ta, "ARME", 540), (tb, "BEINE", 780)):
        chip(c, lab, x, 1590, 46, bg=GREEN, fg=INK, icon=icon_check, scale=pop(u, tt - 0.1))


def herkunft(c, u, d, t):
    tm, tk, tf = rel("militär-tests", "herkunft"), rel("kälteanzügen", "herkunft"), rel("frei", "herkunft")
    s = 0.85
    suit = ease_out(prog(u, tk - 0.4, 0.6))
    thermal_body(c, 560, 1250, s, t, head=1.0, arms=0.2, legs=0.2, torso=0.2, glow_waves=prog(u, tf - 0.5, 0.5))
    if suit > 0.01:
        c.push_group(); cold_suit(c, 560, 1250 + (1 - suit) * 900, s, t); c.pop_group_to_source(); c.paint_with_alpha(min(1, suit * 1.5))
    chip(c, "ALTE MILITÄR-TESTS", W / 2, 640, 56, bg=WHITE, scale=pop(u, tm - 0.1))
    if u > tf - 0.3:
        chip(c, "NUR DER KOPF WAR FREI", W / 2, 1760, 54, scale=pop(u, tf - 0.25))
        hx, hy = 560, 1250 - 520 * s
        c.arc(hx, hy, 140 + 10 * math.sin(t * 8), 0, 2 * math.pi); c.set_line_width(10); c.set_source_rgba(*hexc(YEL, .8)); c.stroke()


def urteil(c, u, d, t):
    snowflakes(c, t, n=25, seed=11, a=0.7)
    s = pop(u, 0.0)
    if s > 0.01:
        c.save(); c.translate(540, 680); c.scale(s, s)
        rrect(c, -430, -140 + 12, 860, 280, 40); fill(c, (0, 0, 0, .3))
        rrect(c, -430, -140, 860, 280, 40); fill(c, WHITE)
        text(c, "Hälfte der Wärme", 0, -42, 64, INK); text(c, "über den Kopf", 0, 46, 64, INK)
        c.restore()
    stamp(c, "MYTHOS", 560, 930, u, rel("mythos", "urteil") - 0.05, size=150)
    tmu = rel("mütze", "urteil")
    man(c, 330, 1560, 0.5, t, mood="happy", hat=prog(u, tmu - 0.35, 0.45), hat_col=("#4fb3ff", "#1f5fa8"))
    chip(c, "HILFT TROTZDEM", 760, 1250, 46, bg=GREEN, icon=icon_check, scale=pop(u, rel("hilft", "urteil") - 0.1))
    tsp = rel("speicher", "urteil")
    pulse = 1 + 0.04 * math.sin(max(0, u - tsp) * 6)
    chip(c, "SPEICHER DIR DAS!", 740, 1660, 50, scale=pop(u, tsp - 0.1) * pulse)


FN = {"hook": (hook, ICE), "muetze": (muetze, FROST), "flaeche": (flaeche, NAVY), "waerme": (waerme, THERM),
      "herkunft": (herkunft, ("#6d7a8f", "#1d2433")), "urteil": (urteil, COCOA)}


def sfx_events():
    ev = TM.whooshes()
    ev += [(0.0, "wind"), (TM.at("hälfte", "hook") - 0.1, "pop_1"), (TM.at("mütze", "muetze") - 0.2, "boing"),
           (TM.at("forschung", "muetze") - 0.1, "page_flip"), (TM.at("zehn", "flaeche") - 0.1, "pop_2"),
           (TM.at("kopf", "waerme") - 0.1, "sparkle"), (TM.at("kälteanzügen", "herkunft") - 0.3, "slide_whistle"),
           (TM.at("mythos", "urteil") + 0.15, "stempel"), (TM.at("mythos", "urteil") + 0.35, "buzzer_falsch")]
    return ev


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "video_noaudio.mp4")
    render(TM.scene_list(FN), WORDS, KEYS, TM.end, out, xfade=0.2)
