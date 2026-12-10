import sys, os, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from anim import *
from props2 import car
from objects import snowflakes, pie_percent, big_x
from props4 import (DUSK, SNOWNIGHT, snow_ground, house, sound_waves, ear, snow_micro, foam_panel, raindrops,
                    volume_meter)
from sceneutil import Timing, bump

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; rel = TM.rel; END = TM.end
KEYS = {"STILL", "STILL.", "SCHNEE", "RAUSCHEN", "ECHO", "LEISER", "WARUM", "SCHLUCKT", "SCHALL", "NEUNZIG", "PROZENT", "LUFT",
        "HOHLRÄUME", "SCHALLWELLEN", "VERLIEREN", "SCHAUMSTOFF", "EIERKARTONS", "LEISE", "LAUTLOS", "REGEN", "EWIG",
        "ZUSAMMEN", "LUFTLÖCHER", "LAUTER", "SCHNEE-STILLE", "JA", "NEIN", "KOMMENTARE"}
LILAC = ("#b7a6ff", "#3a2a8a")
ICEBLUE = ("#7fc8f0", "#123a6a")
RAINGREY = ("#7d8aa3", "#232a3a")
TEAL2 = ("#58c9c0", "#0c3b45")


def town(c, t, snow=1.0, lit=1.0):
    house(c, 230, 1560, 0.95, t, wall=("#e8a46a", "#b8673a"), roof="#7a2d35", snow=snow, lit=lit)
    house(c, 560, 1600, 1.15, t, wall=("#9fc5e8", "#4a7aa8"), roof="#2d3e7a", snow=snow, lit=lit)
    house(c, 880, 1560, 0.9, t, wall=("#f2d27a", "#c29a2a"), roof="#5a2d6b", snow=snow, lit=lit)


def team_chip(c, u, start):
    """Kommentar-Frage als Overlay ab ~60 % (Learning 09.12.)."""
    if u < start: return
    s = pop(u, start)
    chip(c, "SCHNEE-STILLE: TEAM JA ODER NEIN?", W / 2, 1830, 40, bg=WHITE, scale=s, alpha=0.95)


def hook(c, u, d, t):
    snowflakes(c, t, n=45, seed=3)
    town(c, t)
    snow_ground(c, 1590, t, depth=1.0)
    ts = rel("still", "hook")
    lvl = 0.95 - 0.85 * ease_in_out(prog(u, ts - 0.6, 1.0))
    volume_meter(c, 930, 1100, 0.85, lvl, label="LAUT")
    # Wellen eines Autos, die verstummen
    car(c, 180, 1720, 0.55, t)
    sound_waves(c, 300, 1650, t, r0=40, r1=320, damp=0.2 + 0.8 * ease_in_out(prog(u, ts - 0.8, 1.0)), ang=-0.6, spread=1.0, n=4)
    sc = 0.94 + 0.06 * ease_out(u / 0.4)
    c.save(); c.translate(W / 2, 640); c.scale(sc, sc)
    text(c, "WARUM IST ES BEI", 0, -70, 84, WHITE, outline=INK, ow=16)
    text(c, "SCHNEE SO STILL?", 0, 50, 104, YEL, outline=INK, ow=18)
    c.restore()


def loop(c, u, d, t):
    tr = rel("rauschen", "loop"); te = rel("echo", "loop"); tl = rel("leiser", "loop")
    snowflakes(c, t, n=25, seed=8, a=0.6)
    ear(c, W / 2, 1150, 1.6, t)
    damp = ease_in_out(prog(u, tl - 0.4, 1.0))
    sound_waves(c, W / 2 - 330, 1150, t, r0=60, r1=300, damp=damp, ang=math.pi, spread=1.2, n=3)
    if u > tr - 0.3:
        chip(c, "KEIN RAUSCHEN", 300, 760, 50, bg=WHITE, icon=icon_x, scale=pop(u, tr - 0.3))
    if u > te - 0.3:
        chip(c, "KEIN ECHO", 800, 880, 50, bg=WHITE, icon=icon_x, scale=pop(u, te - 0.3))
    if u > tl - 0.4:
        # Lautstärke-Regler wird runtergedreht
        cx, cy = W / 2, 1680
        c.arc(cx, cy, 90, 0, 2 * math.pi); fill_keep(c, "#2b2f3a"); stroke(c, WHITE, 8)
        a = -0.6 * math.pi + 1.2 * math.pi * (1 - damp) - 0.5 * math.pi
        c.move_to(cx, cy); c.line_to(cx + 70 * math.cos(a), cy + 70 * math.sin(a)); c.set_line_cap(1); stroke(c, YEL, 14)
        text(c, "LEISER", cx, cy + 150, 46, WHITE, outline=INK, ow=8)


def antwort(c, u, d, t):
    tsch = rel("schluckt", "antwort")
    snowflakes(c, t, n=30, seed=5)
    snow_ground(c, 1350, t, depth=1.4, seed=6)
    k = ease_in_out(prog(u, tsch - 0.3, 0.8))
    sound_waves(c, 180, 1000, t, r0=40, r1=700, damp=k, ang=0.55, spread=0.7, n=5, col=(1, 0.85, 0.2), w=14)
    # Pfeile verschwinden in den Schnee
    if u > tsch:
        for i in range(4):
            ph = (t * 0.9 + i / 4) % 1
            x = 420 + i * 150; y = 1300 + ph * 160
            c.arc(x, y, 14 * (1 - ph), 0, 2 * math.pi); fill(c, (1, 0.85, 0.2, 1 - ph))
    chip(c, "SCHNEE SCHLUCKT", W / 2, 600, 76, bg=YEL, scale=pop(u, tsch - 0.4))
    if u > tsch + 0.3:
        chip(c, "DEN SCHALL!", W / 2, 740, 76, bg=WHITE, scale=pop(u, tsch + 0.3))


def luft(c, u, d, t):
    tn = rel("neunzig", "luft"); tf = rel("flocken", "luft"); th = rel("hohlräume", "luft")
    if u < tf - 0.3:
        fr = 0.9 * ease_out(prog(u, tn - 0.2, 1.2))
        pie_percent(c, W / 2, 1130, 300, fr, col=(0.55, 0.82, 1, 1), label=f"{int(round(fr * 100))} %", scale=pop(u, 0.1))
        chip(c, "FRISCHER SCHNEE", W / 2, 660, 64, bg=WHITE, scale=pop(u, 0.0))
        if u > tn + 0.4:
            chip(c, "= FAST NUR LUFT", W / 2, 1600, 64, bg=YEL, scale=pop(u, tn + 0.4))
        return
    uu = u - (tf - 0.3)
    snow_micro(c, W / 2, 1120, 380, t, wave=0.0, packed=0.0)
    chip(c, "UNTER DER LUPE", W / 2, 620, 58, bg=WHITE, scale=pop(uu, 0.0))
    if u > th - 0.4:
        chip(c, "WINZIGE HOHLRÄUME", W / 2, 1640, 58, bg=(0.55, 0.82, 1, 1), scale=pop(u, th - 0.4))


def schall(c, u, d, t):
    ts = rel("schaumstoff", "schall"); te = rel("eierkartons", "schall"); tv = rel("verlieren", "schall")
    if u < ts - 0.4:
        snow_micro(c, W / 2, 1120, 380, t, wave=ease_out(prog(u, 0.0, 0.6)), packed=0.0)
        chip(c, "SCHALLWELLEN", W / 2, 620, 62, bg=YEL, scale=pop(u, 0.0))
        if u > tv - 0.3:
            chip(c, "… VERLIEREN SICH", W / 2, 1640, 58, bg=WHITE, scale=pop(u, tv - 0.3))
        return
    foam_panel(c, 300, 1100, 0.95, t, kind="foam")
    sound_waves(c, 300, 760, t, r0=20, r1=200, damp=0.85, ang=math.pi / 2, spread=1.0, n=3, col=(1, 0.85, 0.2))
    text(c, "SCHAUMSTOFF", 300, 1420, 46, WHITE, outline=INK, ow=9)
    if u > te - 0.3:
        s = pop(u, te - 0.3)
        c.save(); c.translate(790, 1100); c.scale(s, s); c.translate(-790, -1100)
        foam_panel(c, 790, 1100, 0.95, t, kind="egg")
        text(c, "EIERKARTONS", 790, 1420, 46, WHITE, outline=INK, ow=9)
        c.restore()
    chip(c, "WIE IM PROBERAUM", W / 2, 640, 62, bg=WHITE, scale=pop(u, ts - 0.4))


def loop2(c, u, d, t):
    tl = rel("lautlos", "loop2"); tr = rel("regen", "loop2")
    rain_on = u > tr - 0.5
    if not rain_on:
        snowflakes(c, t, n=40, seed=12)
        # große, sanft landende Flocke
        ph = min(1, u / max(0.5, tl))
        fy = 700 + 800 * ease_in_out(ph)
        c.save(); c.translate(W / 2, fy); c.rotate(t)
        for k in range(6):
            c.rotate(math.pi / 3); c.move_to(0, 0); c.line_to(90, 0); c.move_to(50, 0); c.line_to(75, 22); c.move_to(50, 0); c.line_to(75, -22)
        c.set_line_cap(1); stroke(c, WHITE, 10); c.restore()
        snow_ground(c, 1560, t, depth=0.8, seed=9)
        volume_meter(c, 900, 1050, 0.75, 0.12, label="FLOCKE")
        chip(c, "FAST LAUTLOS", W / 2, 640, 66, bg=WHITE, scale=pop(u, tl - 0.4))
    else:
        uu = u - (tr - 0.5)
        raindrops(c, t, n=60, seed=3, y_ground=1560)
        c.rectangle(0, 1560, W, H - 1560); fill(c, hexc("#3b4660"))
        volume_meter(c, 900, 1050, 0.75, 0.25 + 0.7 * ease_out(prog(uu, 0, 0.5)), label="REGEN")
        chip(c, "REGEN: PLATSCH!", W / 2, 640, 66, bg=(0.6, 0.8, 1, 1), scale=pop(uu, 0.0))
    team_chip(c, u, 0.6)


def alt(c, u, d, t):
    ts = rel("sackt", "alt"); tl = rel("lauter", "alt")
    k = ease_in_out(prog(u, ts - 0.2, 1.6))
    snow_micro(c, W / 2, 1100, 360, t, wave=0.8 * prog(u, tl - 1.2, 0.5), packed=k)
    chip(c, "EFFEKT HÄLT NICHT EWIG", W / 2, 600, 54, bg=WHITE, scale=pop(u, 0.0))
    if u > ts - 0.3:
        chip(c, "SCHNEE SACKT ZUSAMMEN", W / 2, 720, 54, bg=(0.55, 0.82, 1, 1), scale=pop(u, ts - 0.3))
    if u > tl - 0.5:
        volume_meter(c, 930, 1560, 0.6, 0.85 * ease_out(prog(u, tl - 0.5, 0.6)), label="LAUTER")
    team_chip(c, u, 0.0)


def cta(c, u, d, t):
    tj = rel("ja", "cta"); tn = rel("nein", "cta"); tk = rel("kommentare", "cta")
    snowflakes(c, t, n=50, seed=3)
    town(c, t)
    snow_ground(c, 1590, t, depth=1.0)
    chip(c, "MAGST DU SCHNEE-STILLE?", W / 2, 600, 58, bg=WHITE, scale=pop(u, 0.2))
    pulse = 1 + 0.05 * math.sin(max(0, u - tj) * 7)
    if u > tj - 0.3:
        chip(c, "TEAM JA", W / 2, 780, 72, bg=GREEN, fg=WHITE, icon=icon_check, scale=pop(u, tj - 0.3) * pulse)
    if u > tn - 0.3:
        chip(c, "TEAM NEIN", W / 2, 920, 72, bg=RED, fg=WHITE, icon=icon_x, scale=pop(u, tn - 0.3) * pulse)
    if u > tk - 0.4:
        chip(c, "AB IN DIE KOMMENTARE!", W / 2, 1060, 54, bg=YEL, scale=pop(u, tk - 0.4))


FN = {"hook": (hook, DUSK), "loop": (loop, LILAC), "antwort": (antwort, SNOWNIGHT), "luft": (luft, ICEBLUE),
      "schall": (schall, PLUM), "loop2": (loop2, TEAL2), "alt": (alt, NAVY), "cta": (cta, DUSK)}


def sfx_events():
    ev = TM.whooshes()
    ev += [(0.05, "wind"), (TM.at("still", "hook") - 0.1, "sparkle"), (TM.at("rauschen", "loop") - 0.2, "pop_1"),
           (TM.at("echo", "loop") - 0.2, "pop_2"), (TM.at("schluckt", "antwort") - 0.2, "gulp"),
           (TM.at("neunzig", "luft") - 0.1, "level_up"), (TM.at("eierkartons", "schall") - 0.2, "pop_1"),
           (TM.at("regen", "loop2") - 0.4, "rain"), (TM.at("lauter", "alt") - 0.2, "impact"),
           (TM.at("ja", "cta") - 0.1, "ding_richtig")]
    return ev


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "video_noaudio.mp4")
    render(TM.scene_list(FN), WORDS, KEYS, TM.end, out, xfade=0.2)
