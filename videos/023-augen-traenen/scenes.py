import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from anim import *
from objects import snowflakes
from props2 import hygrometer
from props3 import thermometer
from props4 import house
from props6 import (WINDY, FROSTPINK, SAGE, wind_lines, cold_face, eye_tears, tear_layers, glasses_wind, tear_drop)
from sceneutil import Timing, bump

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; rel = TM.rel; END = TM.end
KEYS = {"KÄLTE", "TRÄNEN", "WARUM", "AUGE", "TROCKNET", "FLUT", "TROCKEN", "WIND", "TRÄNENFILM", "VERDUNSTEN", "ALARM",
        "TRÄNENDRÜSE", "REFLEXTRÄNEN", "WANGE", "KANÄLE", "NASE", "GROSS", "GROß", "ÜBER", "WASSER", "ÖL", "SCHLEIM",
        "BRILLE", "SONNENBRILLE", "DRINNEN", "RÖTUNG", "SCHMERZEN", "AUGENARZT", "TEAM", "KOMMENTARE", "VERRÜCKT"}
ICEBLUE = ("#a9e4ff", "#1f4f8f")
NIGHTC = ("#4a5bb0", "#11173d")
ALARM = ("#ff8a7a", "#5a1030")


def team_chip(c, u, start):
    if u < start: return
    chip(c, "TEAM BRILLE ODER TEAM TRÄNEN?", W / 2, 1845, 40, bg=WHITE, scale=pop(u, start), alpha=0.95)


def hook(c, u, d, t):
    snowflakes(c, t, n=30, seed=2, a=0.7)
    wind_lines(c, t, a=1.0, y0=700, y1=1800, n=10, speed=1.4)
    tears = ease_out(prog(u, 0.0, 2.5)) * 0.6 + 0.4
    cold_face(c, W / 2, 1430, 1.12, t, tears=tears, squint=0.5 + 0.2 * math.sin(t * 3))
    sc = 0.94 + 0.06 * ease_out(u / 0.4)
    c.save(); c.translate(W / 2, 610); c.scale(sc, sc)
    text(c, "WARUM TRÄNEN", 0, -60, 100, WHITE, outline=INK, ow=18)
    text(c, "BEI KÄLTE DIE AUGEN?", 0, 56, 84, YEL, outline=INK, ow=16)
    c.restore()


def teaser(c, u, d, t):
    tt = rel("trocknet", "teaser"); tf = rel("flut", "teaser")
    dry = ease_out(prog(u, tt - 0.4, 0.6))
    fl = ease_out(prog(u, tf - 0.4, 0.6))
    eye_tears(c, W / 2, 1230, 1.05, t, film=1 - dry * 0.9 + fl, dry=dry * (1 - fl), gland=fl, flood=fl, overflow=fl * 0.8, label=False)
    chip(c, "KURZ GESAGT:", W / 2, 620, 60, bg=WHITE, scale=pop(u, 0.0))
    if u > tt - 0.3:
        chip(c, "AUGE TROCKNET AUS", W / 2, 750, 58, bg="#ff8c1a", fg=WHITE, icon=icon_warn, scale=pop(u, tt - 0.3))
    if u > tf - 0.3:
        chip(c, "ABWEHR: TRÄNEN-FLUT!", W / 2, 1700, 54, bg="#4dabf7", fg=WHITE, scale=pop(u, tf - 0.3))


def trocken(c, u, d, t):
    tt = rel("trocken", "trocken"); tw = rel("wind", "trocken"); tv = rel("verdunsten", "trocken")
    if u < tw - 0.3:
        thermometer(c, 330, 1250, 1.4 * pop(u, 0.0) + 0.01, 0.12, col="#4dabf7")
        hygrometer(c, 760, 1180, 190, 0.12 * ease_out(prog(u, 0.2, 1.0)) + 0.5 * (1 - ease_out(prog(u, 0.2, 1.0))), label="LUFT", scale=pop(u, 0.1))
        text(c, "TROCKEN", 760, 1440, 56, WHITE, outline=INK, ow=10)
        snowflakes(c, t, n=25, seed=6, a=0.6)
        chip(c, "KALTE WINTERLUFT", W / 2, 640, 60, bg=WHITE, scale=pop(u, 0.0))
        if u > tt - 0.3:
            chip(c, "= TROCKENE LUFT", W / 2, 770, 58, bg="#ff8c1a", fg=WHITE, scale=pop(u, tt - 0.3))
        return
    uu = u - (tw - 0.3)
    ev = ease_in_out(prog(u, tv - 1.0, 1.4))
    wind_lines(c, t, a=1.0, y0=950, y1=1500, n=12, speed=2.0)
    eye_tears(c, W / 2, 1230, 1.0, t, film=1 - ev, dry=ev, label=False)
    # verdunstende Tröpfchen
    for k in range(8):
        ph = (t * 0.8 + k / 8) % 1
        c.arc(W / 2 - 200 + k * 55 + ph * 160, 1150 - ph * 300, 10 * (1 - ph), 0, 2 * math.pi); c.set_source_rgba(0.7, 0.9, 1, 0.8 * (1 - ph) * (1 - ev * 0.5)); c.fill()
    chip(c, "WIND", W / 2, 640, 66, bg=WHITE, scale=pop(uu, 0.0))
    if u > tv - 0.6:
        chip(c, "TRÄNENFILM VERDUNSTET", W / 2, 1700, 54, bg="#ff8c1a", fg=WHITE, icon=icon_warn, scale=pop(u, tv - 0.6))


def reflex(c, u, d, t):
    ta = rel("alarm", "reflex"); tt = rel("tränendrüse", "reflex"); tr = rel("reflextränen", "reflex")
    g = ease_out(prog(u, tt - 0.4, 0.5)); fl = ease_out(prog(u, tr - 0.5, 0.8))
    shake = 6 * math.sin(t * 40) * bump(u, ta - 0.2, ta + 0.1, ta + 0.8)
    eye_tears(c, W / 2 + shake, 1230, 1.0, t, film=0.3 + fl, dry=(1 - g) * 0.8, gland=g, flood=fl, label=True)
    if u > ta - 0.3:
        a = bump(u, ta - 0.3, ta, tt + 0.2)
        if a > 0:
            c.save(); c.translate(W / 2, 1230); c.arc(0, 0, 460, 0, 2 * math.pi); c.restore(); c.set_source_rgba(1, 0.2, 0.25, 0.25 * a * (0.5 + 0.5 * math.sin(t * 14))); c.fill()
        chip(c, "ALARM!", W / 2, 640, 74, bg=RED, fg=WHITE, icon=icon_warn, scale=pop(u, ta - 0.3))
    else:
        chip(c, "DAS AUGE MERKT'S SOFORT", W / 2, 640, 54, bg=WHITE, scale=pop(u, 0.0))
    if u > tt - 0.3:
        chip(c, "TRÄNENDRÜSE", 330, 870, 50, bg="#ff9ec2", scale=pop(u, tt - 0.3))
    if u > tr - 0.3:
        chip(c, "REFLEXTRÄNEN", W / 2, 1700, 64, bg="#4dabf7", fg=WHITE, scale=pop(u, tr - 0.3))


def loop2(c, u, d, t):
    cold_face(c, W / 2, 1400, 1.0, t, tears=1.0, squint=0.4)
    sc = pop(u, 0.0) * (1 + 0.04 * math.sin(u * 10))
    c.save(); c.translate(W / 2, 700); c.scale(sc, sc)
    text(c, "ABER …", 0, -40, 150, YEL, outline=INK, ow=20)
    text(c, "WARUM ÜBER DIE WANGE?", 0, 110, 66, WHITE, outline=INK, ow=12)
    c.restore()


def abfluss(c, u, d, t):
    tk = rel("kanäle", "abfluss"); tn = rel("nase", "abfluss"); tf = rel("flut", "abfluss"); tl = rel("läuft", "abfluss")
    duct = ease_out(prog(u, tk - 0.5, 1.2))
    fl = ease_out(prog(u, tf - 0.5, 0.6)); ov = ease_out(prog(u, tl - 0.5, 0.8))
    eye_tears(c, W / 2 - 40, 1200, 1.0, t, film=1.0, gland=fl, flood=fl, duct=duct, overflow=ov, label=False)
    chip(c, "NORMALERWEISE:", W / 2, 640, 58, bg=WHITE, scale=pop(u, 0.0))
    if u > tk - 0.3 and u < tf - 0.4:
        chip(c, "WINZIGE KANÄLE", 760, 900, 48, bg="#ff9ec2", scale=pop(u, tk - 0.3))
    if u > tn - 0.3 and u < tf - 0.4:
        chip(c, "AB IN DIE NASE", 760, 1560, 54, bg="#4dabf7", fg=WHITE, scale=pop(u, tn - 0.3))
    if u > tf - 0.3:
        chip(c, "FLUT ZU GROSS!", W / 2, 770, 62, bg=RED, fg=WHITE, icon=icon_warn, scale=pop(u, tf - 0.3))
    if u > tl - 0.3:
        chip(c, "DAS AUGE LÄUFT ÜBER", W / 2, 1700, 58, bg=YEL, scale=pop(u, tl - 0.3))


def wasser(c, u, d, t):
    tw = rel("wasser", "wasser"); tn = rel("normale", "wasser"); td = rel("deshalb", "wasser")
    chip(c, "UND JETZT WIRD'S VERRÜCKT:", W / 2, 620, 50, bg=YEL, scale=pop(u, 0.0))
    if u < tn - 0.3:
        k = ease_out(prog(u, tw - 1.2, 0.6))
        tear_layers(c, W / 2, 1150, 1.25, t, oil=0, mucus=0, k=max(0.01, k))
        if u > tw - 0.4:
            chip(c, "REFLEXTRÄNEN = FAST NUR WASSER", W / 2, 1520, 46, bg="#4dabf7", fg=WHITE, scale=pop(u, tw - 0.4))
        for kx in range(5):
            ph = (t * 0.9 + kx / 5) % 1
            tear_drop(c, 260 + kx * 140, 850 + ph * 120, 22, a=math.sin(math.pi * ph) * k)
    elif u < td - 0.3:
        uu = u - (tn - 0.3)
        tear_layers(c, W / 2, 1150, 1.25, t, oil=ease_out(prog(uu, 0.2, 0.5)), mucus=ease_out(prog(uu, 0.6, 0.5)))
        chip(c, "NORMALE TRÄNEN: ÖL + WASSER + SCHLEIM", W / 2, 1560, 40, bg=WHITE, scale=pop(uu, 0.0))
    else:
        uu = u - (td - 0.3)
        eye_tears(c, W / 2, 1180, 0.85, t, film=0.6, dry=0.4 + 0.3 * math.sin(t * 2), gland=1, flood=1, overflow=0.7, label=False)
        # Kreislauf-Pfeile
        c.save(); c.translate(W / 2, 1180)
        a0 = t * 1.5
        c.arc(0, 0, 400, a0, a0 + 1.6); stroke(c, YEL, 18)
        c.arc(0, 0, 400, a0 + math.pi, a0 + math.pi + 1.6); stroke(c, YEL, 18)
        c.restore()
        chip(c, "TRÄNT WEITER, SOLANGE", W / 2, 1600, 50, bg=YEL, scale=pop(uu, 0.0))
        chip(c, "ES SICH TROCKEN ANFÜHLT", W / 2, 1700, 50, bg=YEL, scale=pop(uu, 0.15))
    team_chip(c, u, 0.8)


def tipp(c, u, d, t):
    tb = rel("brille", "tipp"); tdr = rel("drinnen", "tipp"); tr = rel("rötung", "tipp"); ta = rel("augenarzt", "tipp")
    if u < tdr - 1.4:
        k = ease_out(prog(u, tb - 0.4, 0.5))
        wind_lines(c, t, a=1.0, y0=1050, y1=1350, n=10, speed=1.8)
        cold_face(c, W / 2, 1320, 1.15, t, tears=1.0 - k, squint=0.5 * (1 - k))
        glasses_wind(c, W / 2, 1320 - 23 * 1.15, 0.72 * k + 0.01, t)
        chip(c, "TIPP:", W / 2, 620, 64, bg=YEL, scale=pop(u, 0.0))
        if u > tb - 0.3:
            chip(c, "BRILLE / SONNENBRILLE = WINDSCHUTZ", W / 2, 750, 44, bg=GREEN, fg=WHITE, icon=icon_check, scale=pop(u, tb - 0.3))
    else:
        uu = u - (tdr - 1.4)
        house(c, 300, 1400, 0.9 * pop(uu, 0.0) + 0.01, t)
        eye_tears(c, 720, 1250, 0.55, t, film=1, gland=0.5, flood=0.6, overflow=0.6, label=False)
        c.save(); c.translate(720, 1250); c.scale(1, 0.6); c.arc(0, 0, 135, 0, 2 * math.pi); c.restore(); c.set_source_rgba(1, 0.2, 0.25, 0.3 * ease_out(prog(u, tr - 0.3, 0.5))); c.fill()
        chip(c, "AUCH DRINNEN STÄNDIG?", W / 2, 640, 56, bg=WHITE, scale=pop(uu, 0.0))
        if u > tr - 0.3:
            chip(c, "+ RÖTUNG ODER SCHMERZEN", W / 2, 770, 52, bg="#ff8c1a", fg=WHITE, icon=icon_warn, scale=pop(u, tr - 0.3))
        if u > ta - 0.4:
            chip(c, "AB ZUM AUGENARZT", W / 2, 1700, 64, bg=RED, fg=WHITE, scale=pop(u, ta - 0.4))
    team_chip(c, u, 0.3)


def cta(c, u, d, t):
    tb = rel("brille", "cta"); tt = rel("tränen", "cta"); tk = rel("kommentare", "cta")
    snowflakes(c, t, n=30, seed=9, a=0.7)
    wind_lines(c, t, a=0.8, y0=900, y1=1700, n=8)
    cold_face(c, 300, 1350, 0.75, t, tears=0.0, squint=0.0, hat=("#2fd27a", "#14804a"))
    glasses_wind(c, 300, 1350 - 23 * 0.75, 0.47, t)
    cold_face(c, 780, 1350, 0.75, t, tears=1.0, squint=0.5)
    chip(c, "UND DU?", W / 2, 640, 66, bg=WHITE, scale=pop(u, 0.0))
    pulse = 1 + 0.05 * math.sin(max(0, u - tb) * 7)
    if u > tb - 0.3:
        chip(c, "TEAM BRILLE", 300, 820, 54, bg=GREEN, fg=WHITE, scale=pop(u, tb - 0.3) * pulse)
    if u > tt - 0.3:
        chip(c, "TEAM TRÄNEN", 780, 820, 54, bg="#4dabf7", fg=WHITE, scale=pop(u, tt - 0.3) * pulse)
    if u > tk - 0.6:
        chip(c, "SCHREIB'S IN DIE KOMMENTARE!", W / 2, 1800, 50, bg=YEL, scale=pop(u, tk - 0.6))


FN = {"hook": (hook, WINDY), "teaser": (teaser, NAVY), "trocken": (trocken, ICEBLUE), "reflex": (reflex, ALARM),
      "loop2": (loop2, PLUM), "abfluss": (abfluss, FROSTPINK), "wasser": (wasser, SAGE), "tipp": (tipp, NIGHTC),
      "cta": (cta, WINDY)}


def sfx_events():
    ev = TM.whooshes()
    ev += [(0.0, "wind"), (TM.at("trocknet", "teaser") - 0.2, "pop_1"), (TM.at("alarm", "reflex") - 0.2, "notification"),
           (TM.at("reflextränen", "reflex") - 0.2, "bubbles"), (TM.at("aber", "loop2") - 0.2, "impact"),
           (TM.at("läuft", "abfluss") - 0.3, "splash"), (TM.at("wasser", "wasser") - 0.2, "ding_richtig"),
           (TM.at("augenarzt", "tipp") - 0.3, "pop_2"), (TM.at("brille", "cta") - 0.2, "pop_1")]
    return ev


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "video_noaudio.mp4")
    render(TM.scene_list(FN), WORDS, KEYS, TM.end, out, xfade=0.2)
