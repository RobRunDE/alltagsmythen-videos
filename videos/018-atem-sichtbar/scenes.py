import sys, os, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from anim import *
from body import person
from props import glasses, magnifier, TEAL
from props3 import thermometer
from objects import snowflakes, beanie
from props4 import snow_ground, FROST, DUSK
from props5 import SUNRISE, ICEMORN, SUMMER, breath_puff, cloud, vapor, dust_grain, sun
from sceneutil import Timing, bump

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; rel = TM.rel; END = TM.end
KEYS = {"ATEM", "WINTER", "SOMMER", "WOLKE", "WARM", "FEUCHT", "LUNGE", "WASSERDAMPF", "UNSICHTBAR", "EISKALTE",
        "BLITZSCHNELL", "WASSERTRÖPFCHEN", "WEIßE", "WEISSE", "VERRÜCKT", "SAUBERE", "TEILCHEN", "STAUB", "WOLKEN",
        "NEBEL", "BRILLE", "BESCHLÄGT", "GLEICHE", "DRACHE", "JA", "NEIN", "FOLG"}
EMBERW = ("#ffa36b", "#7a1f3a")
NIGHTB = ("#3f5fb0", "#0c1640")
CTA_BG = ("#ff9cc0", "#7a1f5a")


def walker(c, x, s, t, k=1.0, d=1, hat=("#ff5a6e", "#b8233a"), shirt=("#ff8a3d", "#b8431f"), mouth=0.35, kind="man", y=1780, period=2.4):
    """Person mit Mütze, die Atemwolken ausstößt (k = Sichtbarkeit)."""
    person(c, x, y, s, t, kind=kind, mood="happy", mouth=mouth, shirt=shirt)
    if hat: beanie(c, x, y - 560 * s - 75 * s, s * 1.02, col=hat)
    breath_puff(c, x + d * 20 * s, y - 560 * s + 75 * s, t, k=k, d=d, scale=s * 1.4, period=period)


def team_chip(c, u, start):
    if u < start: return
    chip(c, "SPIELST DU DRACHE? JA ODER NEIN?", W / 2, 1845, 38, bg=WHITE, scale=pop(u, start), alpha=0.95)


def hook(c, u, d, t):
    snowflakes(c, t, n=30, seed=2, a=0.7)
    snow_ground(c, 1620, t, depth=0.8)
    walker(c, 330, 0.8, t, k=1.0, period=1.8)
    # zweite Wolke groß, damit sofort sichtbar
    breath_puff(c, 470, 1780 - 560 * 0.8 + 60, t + 0.9, k=1.0, scale=1.6, seed=5, period=1.8)
    sc = 0.94 + 0.06 * ease_out(u / 0.4)
    c.save(); c.translate(W / 2, 620); c.scale(sc, sc)
    text(c, "WARUM SIEHT MAN", 0, -66, 92, WHITE, outline=INK, ow=18)
    text(c, "SEINEN ATEM?", 0, 56, 110, YEL, outline=INK, ow=18)
    c.restore()
    if u > rel("sommer", "hook") - 0.3:
        chip(c, "…UND IM SOMMER NICHT?", W / 2, 820, 50, bg=WHITE, scale=pop(u, rel("sommer", "hook") - 0.3))


def teaser(c, u, d, t):
    tw = rel("wolke", "teaser")
    snow_ground(c, 1700, t, depth=0.6, seed=5)
    walker(c, 300, 0.72, t, k=1.0, shirt=("#4dabf7", "#1c6fb8"), hat=("#ffd43b", "#c99a00"), period=2.0)
    g = ease_out(prog(u, tw - 0.6, 0.9))
    if g > 0:
        cloud(c, 720, 880 - 40 * g, 0.4 + 0.8 * g, a=min(1, g * 1.4))
        sparkle(c, 560, 760, 30 * g); sparkle(c, 900, 720, 22 * g)
    chip(c, "KURZ GESAGT:", W / 2, 620, 60, bg=YEL, scale=pop(u, 0.0))
    if u > tw - 0.5:
        chip(c, "DU PUSTEST EINE MINI-WOLKE AUS!", W / 2, 1120, 48, bg=WHITE, scale=pop(u, tw - 0.5))


def warm(c, u, d, t):
    tw = rel("warm", "warm"); tf = rel("feucht", "warm"); tv = rel("wasserdampf", "warm"); tu = rel("unsichtbar", "warm")
    if u < tv - 0.4:
        person(c, W / 2, 1800, 0.85, t, kind="man", mood="happy", mouth=0.3, xray=0.0, shirt=("#2bb3a3", "#1d7f74"))
        # warme Luftströmung aus dem Mund
        mx, my = W / 2, 1800 - 560 * 0.85 + 75 * 0.85
        for k in range(6):
            ph = (t * 0.8 + k / 6) % 1
            c.move_to(mx + 40 + ph * 300, my - 20 + math.sin(ph * 9 + k) * 30)
            c.curve_to(mx + 80 + ph * 300, my - 60, mx + 120 + ph * 300, my + 20, mx + 160 + ph * 300, my - 10)
            stroke(c, (1, 0.6, 0.3, 0.8 * (1 - ph)), 10)
        if u > tw - 0.3:
            chip(c, "WARM", 300, 700, 76, bg=(1, 0.55, 0.3, 1), fg=WHITE, scale=pop(u, tw - 0.3))
        if u > tf - 0.3:
            chip(c, "FEUCHT", 760, 700, 76, bg=(0.35, 0.7, 1, 1), fg=WHITE, scale=pop(u, tf - 0.3))
        return
    uu = u - (tv - 0.4)
    c.save(); rrect(c, 140, 820, W - 280, 760, 60); fill(c, (1, 1, 1, 0.12)); c.restore()
    vapor(c, W / 2, 1200, W - 360, 640, t, n=36, cond=0.0)
    magnifier(c, 860, 1500, 110)
    chip(c, "WASSERDAMPF", W / 2, 660, 76, bg=WHITE, scale=pop(uu, 0.0))
    if u > tu - 0.3:
        chip(c, "UNSICHTBAR!", W / 2, 1700, 64, bg=YEL, icon=icon_x, scale=pop(u, tu - 0.3))


def kalt(c, u, d, t):
    te = rel("eiskalte", "kalt"); tb = rel("blitzschnell", "kalt")
    snowflakes(c, t, n=45, seed=8)
    fr = 0.85 - 0.75 * ease_in_out(prog(u, tb - 0.6, 1.2))
    thermometer(c, 900, 1250, 1.3, fr, col=(0.3 + 0.7 * fr, 0.45, 1 - 0.8 * fr, 1))
    # warme Atem-Blase trifft auf kalte Luft
    k = ease_out(prog(u, 0.2, 1.5))
    bx = 200 + 320 * k
    r = 190
    c.arc(bx, 1180, r, 0, 2 * math.pi); fill(c, (1, 0.55 + 0.35 * (1 - fr), 0.35 + 0.6 * (1 - fr), 0.35))
    vapor(c, bx, 1180, 260, 260, t, n=18, cond=0.0, seed=6)
    c.arc(bx, 1180, r, 0, 2 * math.pi); stroke(c, (1, 1, 1, 0.8), 6)
    if u > te - 0.3:
        chip(c, "EISKALTE LUFT", W / 2, 660, 70, bg=(0.6, 0.85, 1, 1), scale=pop(u, te - 0.3))
    if u > tb - 0.3:
        chip(c, "KÜHLT BLITZSCHNELL AB", W / 2, 1650, 56, bg=WHITE, icon=icon_warn, scale=pop(u, tb - 0.3))
        for k_ in range(3):
            ph = (t * 1.5 + k_ / 3) % 1
            c.move_to(bx - 60 + k_ * 60, 900 + ph * 80); c.line_to(bx - 60 + k_ * 60, 960 + ph * 80); stroke(c, (0.7, 0.9, 1, 1 - ph), 12)


def tropfen(c, u, d, t):
    ts = rel("schwarm", "tropfen"); tw = rel("weiße", "tropfen")
    if u < tw - 0.6:
        cond = ease_in_out(prog(u, ts - 0.8, 1.6))
        snowflakes(c, t, n=20, seed=3, a=0.5)
        c.save(); rrect(c, 140, 820, W - 280, 760, 60); fill(c, (1, 1, 1, 0.1)); c.restore()
        vapor(c, W / 2, 1200, W - 360, 640, t, n=36, cond=cond)
        chip(c, "AUS DAMPF WERDEN TRÖPFCHEN", W / 2, 660, 50, bg=WHITE, scale=pop(u, 0.0))
        if u > ts:
            chip(c, "WINZIGE WASSERTRÖPFCHEN", W / 2, 1700, 54, bg=YEL, scale=pop(u, ts))
        return
    uu = u - (tw - 0.6)
    snowflakes(c, t, n=35, seed=4)
    snow_ground(c, 1680, t, depth=0.7, seed=2)
    walker(c, 330, 0.8, t, k=1.0, shirt=("#9b5de5", "#5a2a9a"), hat=("#4dabf7", "#1c6fb8"), period=1.9)
    c.arc(760, 900, 150, 0, 2 * math.pi); stroke(c, (1, 1, 1, 0.9), 8)
    vapor(c, 760, 900, 180, 180, t, n=10, cond=1.0, seed=9)
    c.move_to(650, 1000); c.line_to(560, 1060); stroke(c, (1, 1, 1, 0.9), 8)
    chip(c, "= WEISSE WOLKE", W / 2, 660, 76, bg=WHITE, scale=pop(uu, 0.1))


def loop2(c, u, d, t):
    tv = rel("verrückt", "loop2"); ts = rel("saubere", "loop2"); tf = rel("verhindern", "loop2")
    chip(c, "JETZT WIRD'S VERRÜCKT …", W / 2, 640, 66, bg=YEL, scale=pop(u, max(0, tv - 0.6)) * (1 + 0.03 * math.sin(u * 9)))
    if u > ts - 0.3:
        sc = pop(u, ts - 0.3)
        c.save(); c.translate(W / 2, 1200); c.scale(sc, sc)
        rrect(c, -380, -300, 760, 600, 60); fill_keep(c, (0.85, 0.95, 1, 0.25)); stroke(c, WHITE, 8)
        for k in range(6):
            sparkle(c, -300 + k * 120, -200 + 80 * math.sin(k * 2.1 + t), 22 + 6 * math.sin(t * 4 + k), col=WHITE)
        text(c, "SAUBERE LUFT", 0, 0, 72, WHITE, outline=INK, ow=10)
        c.restore()
    if u > tf - 0.4:
        chip(c, "KAUM EINE WOLKE?!", W / 2, 1650, 58, bg=WHITE, icon=icon_warn, scale=pop(u, tf - 0.4))


def keime(c, u, d, t):
    tt = rel("teilchen", "keime"); tst = rel("staub", "keime"); tw = rel("wolken", "keime"); tn = rel("nebel", "keime")
    if u < tw - 0.6:
        g = ease_in_out(prog(u, tst - 0.2, 1.6))
        pts = [(300, 1000), (720, 900), (520, 1250), (820, 1350), (280, 1450)]
        for i, (px, py) in enumerate(pts):
            dust_grain(c, px + 10 * math.sin(t + i), py + 12 * math.cos(t * 1.3 + i), 26, t, drop=g)
        vapor(c, W / 2, 1200, W - 300, 700, t, n=22, cond=0.0, seed=12)
        chip(c, "WINZIGE TEILCHEN", W / 2, 660, 66, bg=WHITE, scale=pop(u, max(0, tt - 0.5)))
        if u > tst - 0.3:
            chip(c, "Z. B. STAUB = KONDENSATIONSKEIM", W / 2, 1650, 44, bg=YEL, scale=pop(u, tst - 0.3))
    else:
        uu = u - (tw - 0.6)
        cloud(c, 330, 950, 1.0 * pop(uu, 0.0)); cloud(c, 780, 820, 0.7 * pop(uu, 0.15))
        # Nebelschicht
        nk = ease_out(prog(u, tn - 0.4, 0.8))
        for k in range(5):
            y = 1450 + k * 45
            c.rectangle(0, y, W, 60); fill(c, (1, 1, 1, 0.22 * nk))
        chip(c, "WOLKEN", 330, 1200, 62, bg=WHITE, scale=pop(uu, 0.1))
        if u > tn - 0.4:
            chip(c, "NEBEL", 760, 1350, 62, bg=WHITE, scale=pop(u, tn - 0.4))
        chip(c, "GLEICHES PRINZIP!", W / 2, 640, 66, bg=YEL, scale=pop(uu, 0.0))
    team_chip(c, u, 1.0)


def sommer(c, u, d, t):
    tw = rel("warm", "sommer"); tu = rel("unsichtbar", "sommer")
    sun(c, 860, 820, 110, t)
    walker(c, 360, 0.8, t, k=0.0, hat=None, shirt=("#ff6b9a", "#c2306e"))
    mx, my = 360 + 16, 1780 - 560 * 0.8 + 60
    for k in range(4):  # unsichtbarer Atem nur als gestrichelte Kontur
        ph = (t * 0.6 + k / 4) % 1
        c.set_dash([14, 12]); c.arc(mx + 120 + ph * 260, my - ph * 90, 40 + ph * 50, 0, 2 * math.pi); stroke(c, (1, 1, 1, 0.5 * (1 - ph)), 5); c.set_dash([])
    chip(c, "IM SOMMER", W / 2, 640, 66, bg=WHITE, scale=pop(u, 0.0))
    if u > tw - 0.3:
        chip(c, "WARME LUFT", 300, 800, 56, bg=(1, 0.6, 0.25, 1), fg=WHITE, scale=pop(u, tw - 0.3))
    if u > tu - 0.4:
        chip(c, "DAMPF BLEIBT UNSICHTBAR", W / 2, 1080, 52, bg=YEL, scale=pop(u, tu - 0.4))
    team_chip(c, u, 0.3)


def brille(c, u, d, t):
    tb = rel("beschlägt", "brille"); tg = rel("gleiche", "brille")
    fog = ease_in_out(prog(u, tb - 0.5, 1.0))
    glasses(c, W / 2, 1150, 1.25, t, fog=fog)
    chip(c, "ÜBRIGENS:", W / 2, 640, 62, bg=WHITE, scale=pop(u, 0.0))
    chip(c, "BRILLE BESCHLÄGT", W / 2, 780, 66, bg=YEL, scale=pop(u, max(0, tb - 0.6)))
    if u > tg - 0.4:
        chip(c, "GENAU DAS GLEICHE!", W / 2, 1520, 60, bg=GREEN, fg=WHITE, icon=icon_check, scale=pop(u, tg - 0.4))
    team_chip(c, u, 0.3)


def cta(c, u, d, t):
    td = rel("drache", "cta"); tj = rel("ja", "cta"); tn = rel("nein", "cta"); tf = rel("folg", "cta")
    snowflakes(c, t, n=30, seed=6, a=0.6)
    snow_ground(c, 1700, t, depth=0.6, seed=8)
    walker(c, 320, 0.75, t, k=1.0, shirt=("#2fd27a", "#167a4a"), hat=("#ff5a6e", "#b8233a"), mouth=0.6, period=1.2)
    breath_puff(c, 480, 1780 - 560 * 0.75 + 70, t + 0.5, k=1.0, scale=1.9, seed=8, period=1.2)
    if u > td - 0.5:
        chip(c, "DRACHEN-ATEM?", W / 2, 640, 70, bg=YEL, scale=pop(u, td - 0.5))
    pulse = 1 + 0.05 * math.sin(max(0, u - tj) * 7)
    if u > tj - 0.2:
        chip(c, "JA", 360, 800, 70, bg=GREEN, fg=WHITE, icon=icon_check, scale=pop(u, tj - 0.2) * pulse)
    if u > tn - 0.2:
        chip(c, "NEIN", 720, 800, 70, bg=RED, fg=WHITE, icon=icon_x, scale=pop(u, tn - 0.2) * pulse)
    if u > tf - 0.3:
        chip(c, "FOLG FÜR MEHR!", W / 2, 1830, 56, bg=WHITE, scale=pop(u, tf - 0.3))


FN = {"hook": (hook, SUNRISE), "teaser": (teaser, ICEMORN), "warm": (warm, EMBERW), "kalt": (kalt, FROST),
      "tropfen": (tropfen, NIGHTB), "loop2": (loop2, PLUM), "keime": (keime, DUSK), "sommer": (sommer, SUMMER),
      "brille": (brille, TEAL), "cta": (cta, CTA_BG)}


def sfx_events():
    ev = TM.whooshes()
    ev += [(0.05, "wind"), (TM.at("wolke", "teaser") - 0.3, "sparkle"), (TM.at("wasserdampf", "warm") - 0.2, "bubbles"),
           (TM.at("blitzschnell", "kalt") - 0.2, "zap"), (TM.at("schwarm", "tropfen") - 0.2, "sparkle"),
           (TM.at("verrückt", "loop2") - 0.5, "riser"), (TM.at("staub", "keime") - 0.2, "pop_1"),
           (TM.at("beschlägt", "brille") - 0.2, "pop_2"), (TM.at("ja", "cta") - 0.2, "ding_richtig")]
    return ev


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "video_noaudio.mp4")
    render(TM.scene_list(FN), WORDS, KEYS, TM.end, out, xfade=0.2)
