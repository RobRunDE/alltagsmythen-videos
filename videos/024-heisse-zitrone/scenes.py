import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from anim import *
from objects import pie_percent, snowflakes
from props2 import virus
from props3 import mug, thermometer
from props4 import running_kid
from props6 import (LEMON, TEA, SAGE, lemon, lemon_slice, paprika, honey_jar, kettle, blanket_person, tear_drop)
from sceneutil import Timing, bump

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; rel = TM.rel; END = TM.end
KEYS = {"ZITRONE", "ERKÄLTUNG?", "ERKÄLTUNG", "NICHT", "WARME", "VITAMIN", "FÜNFUNDZWANZIG", "MILLIGRAMM", "PAPRIKA",
        "DREIMAL", "KOCHENDES", "ZERSTÖRT", "FÜNFZIG", "GRAD", "ELFTAUSEND", "SCHÜTZT", "VORTEIL", "QUATSCH?", "GANZ",
        "HALS", "DAMPF", "SCHLEIMHÄUTE", "TRINKST", "JEIN", "HEILEN", "GUT", "ABKÜHLEN", "HONIG", "VIERZIG",
        "MARATHONLÄUFERN", "HALBIERT", "TEAM", "TEE?", "SPEICHER", "VERRÜCKTESTE", "BELASTUNG"}
ORANGE_J = "#ff8c1a"
LEMONDRINK = "#ffe680"
COZY = ("#ffcf9a", "#a8452a")
MINT = ("#a6f0d8", "#1d6b62")
SCIENCE = ("#b9d4ff", "#2d3f8c")
RUN = ("#ffb36b", "#c2335a")


def zitronen_tasse(c, x, y, s, t, steam=1.0):
    mug(c, x, y, s, t, col=("#4dabf7", "#1c5fa8"), drink=LEMONDRINK, steam=steam, star=False)
    lemon_slice(c, x - 70 * s, y - 165 * s, 70 * s, ang=0.3)


def team_chip(c, u, start):
    if u < start: return
    chip(c, "TEAM HEISSE ZITRONE ODER TEAM TEE?", W / 2, 1845, 36, bg=WHITE, scale=pop(u, start), alpha=0.95)


def hook(c, u, d, t):
    snowflakes(c, t, n=20, seed=3, a=0.5)
    blanket_person(c, 330, 1330, 0.95, t, mood="sick")
    zitronen_tasse(c, 790, 1450, 1.15, t)
    lemon(c, 800, 1000, 0.75, t, face="happy", ang=-0.15 + 0.08 * math.sin(t * 3))
    sc = 0.94 + 0.06 * ease_out(u / 0.4)
    c.save(); c.translate(W / 2, 610); c.scale(sc, sc)
    text(c, "HEISSE ZITRONE", 0, -60, 104, WHITE, outline=INK, ow=18)
    text(c, "GEGEN ERKÄLTUNG?", 0, 58, 96, YEL, outline=INK, ow=18)
    c.restore()


def teaser(c, u, d, t):
    tz = rel("zitrone", "teaser"); tn = rel("nicht", "teaser"); tw = rel("warme", "teaser"); tb = rel("bisschen", "teaser")
    lemon(c, 300, 1350, 0.9, t, face="sad" if u > tn - 0.2 else "happy")
    zitronen_tasse(c, 790, 1420, 1.0, t)
    chip(c, "KURZE ANTWORT:", W / 2, 620, 62, bg=WHITE, scale=pop(u, 0.0))
    if u > tz - 0.3:
        chip(c, "ZITRONE?", 300, 820, 58, bg=WHITE, scale=pop(u, tz - 0.3))
    if u > tn - 0.2:
        chip(c, "EHER NICHT", 300, 940, 60, bg=RED, fg=WHITE, icon=icon_x, scale=pop(u, tn - 0.2))
    if u > tw - 0.3:
        chip(c, "DAS WARME?", 790, 820, 58, bg=WHITE, scale=pop(u, tw - 0.3))
    if u > tb - 0.3:
        chip(c, "EIN BISSCHEN", 790, 940, 60, bg=GREEN, fg=WHITE, icon=icon_check, scale=pop(u, tb - 0.3))


def vitc(c, u, d, t):
    tf = rel("fünfundzwanzig", "vitc"); tp = rel("paprika", "vitc")
    if u < tp - 0.4:
        sq = ease_out(prog(u, tf - 1.5, 1.0))
        lemon(c, W / 2, 1050, 1.1 * (1 - 0.15 * sq), t, face="sweat" if sq > 0.3 else "happy", ang=0.1 * math.sin(t * 2))
        for k in range(4):
            ph = (t * 1.2 + k / 4) % 1
            if sq > 0.2:
                tear_drop(c, W / 2 - 30 + k * 20, 1200 + ph * 280, 16, a=sq * (1 - ph))
        rrect(c, W / 2 - 130, 1450, 260, 260, 30); c.set_source_rgba(0.85, 0.95, 1, 0.4); c.fill_preserve(); stroke(c, INK, 8)
        rrect(c, W / 2 - 122, 1710 - 140 * sq, 244, 140 * sq, 22); fill(c, (1, 0.9, 0.3, 0.85))
        chip(c, "VITAMIN C?", W / 2, 640, 66, bg=YEL, scale=pop(u, 0.0))
        if u > tf - 0.4:
            n = int(25 * ease_out(prog(u, tf - 0.4, 0.8)))
            text(c, f"NUR ≈ {n} MG", W / 2, 790, 90, WHITE, outline=INK, ow=14)
            chip(c, "SAFT EINER ZITRONE", W / 2, 1790, 46, bg=WHITE, scale=pop(u, tf - 0.2))
        return
    uu = u - (tp - 0.4)
    chip(c, "VITAMIN C PRO 100 G", W / 2, 640, 58, bg=WHITE, scale=pop(uu, 0.0))
    g = ease_out(prog(uu, 0.2, 1.2))
    base = 1650
    for x, val, col, lab in ((330, 50, "#ffd43b", "ZITRONE"), (750, 140, "#ff5a4a", "PAPRIKA")):
        h = val / 140 * 520 * g
        rrect(c, x - 120, base - h, 240, h, 24); fill_keep(c, col); stroke(c, INK, 8)
        text(c, f"≈ {int(val * g)} MG", x, base - h - 50, 60, WHITE, outline=INK, ow=10)
        text(c, lab, x, base + 60, 54, WHITE, outline=INK, ow=10)
    paprika(c, 750, 1650 - 520 * g - 230, 0.55 * g + 0.01, t)
    lemon(c, 330, 1650 - 186 * g - 190, 0.45 * g + 0.01, t)
    if uu > 1.2:
        chip(c, "FAST 3× SO VIEL!", W / 2, 780, 60, bg=GREEN, fg=WHITE, scale=pop(uu, 1.2))


def hitze(c, u, d, t):
    tk = rel("kochendes", "hitze"); tz = rel("zerstört", "hitze"); tf = rel("fünfzig", "hitze")
    kettle(c, 330, 1350, 1.05, t, boil=1.0)
    fr = 0.35 + 0.6 * ease_out(prog(u, 0.0, 1.5))
    thermometer(c, 800, 1350, 1.4, fr, col="#ff4d4d")
    # VITAMIN C zerfällt
    br = ease_out(prog(u, tz - 0.2, 1.2))
    for i, ch in enumerate("VITAMIN C"):
        dx = (i - 4) * 70
        dy = br * (140 + 60 * math.sin(i * 1.7))
        a = 1 - 0.75 * br
        c.save(); c.translate(W / 2 + dx + br * 20 * math.sin(i * 3), 870 + dy); c.rotate(br * 0.6 * math.sin(i * 2.3))
        text(c, ch, 0, 0, 96, (1, 0.85, 0.2, a), outline=(0.1, 0.1, 0.2, a), ow=12)
        c.restore()
    chip(c, "KOCHENDES WASSER", W / 2, 640, 60, bg=WHITE, scale=pop(u, max(0, tk - 0.4)))
    if u > tf - 0.4:
        chip(c, "AB CA. 50 °C GEHT VITAMIN C VERLOREN", W / 2, 1760, 42, bg=RED, fg=WHITE, icon=icon_warn, scale=pop(u, tf - 0.4))


def people_grid(c, x, y, t, sick_idx, k, label, col):
    for i in range(16):
        r_, q = divmod(i, 4)
        px, py = x - 150 + q * 100, y - 150 + r_ * 100
        sick = i in sick_idx and k > 0.5
        c.arc(px, py - 20, 26, 0, 2 * math.pi); fill_keep(c, "#ff9a8a" if sick else "#f6c7a4"); stroke(c, INK, 4)
        c.save(); c.translate(px, py + 30); c.scale(1, 0.6); c.arc(0, 0, 36, math.pi, 2 * math.pi); c.restore(); fill(c, col)
        if sick:
            virus(c, px + 28, py - 46, 16, t + i)
    text(c, label, x, y + 260, 46, WHITE, outline=INK, ow=10)


def studie(c, u, d, t):
    te = rel("elftausend", "studie"); ts = rel("schützt", "studie"); tk = rel("krank", "studie"); tv = rel("vorteil", "studie")
    if u < tk - 1.6:
        k = ease_out(prog(u, ts - 0.6, 0.6))
        sick = {1, 6, 11, 13}
        people_grid(c, 290, 1250, t, sick, k, "MIT VITAMIN C", "#ffd43b")
        people_grid(c, 790, 1250, t, sick, k, "OHNE", "#9aa5b8")
        chip(c, "GROSSE AUSWERTUNG", W / 2, 640, 58, bg=WHITE, scale=pop(u, 0.0))
        if u > te - 0.4:
            chip(c, "ÜBER 11.000 MENSCHEN", W / 2, 770, 58, bg=YEL, scale=pop(u, te - 0.4))
        if u > ts - 0.3:
            chip(c, "SCHÜTZT NICHT VOR ERKÄLTUNG", W / 2, 1700, 50, bg=RED, fg=WHITE, icon=icon_x, scale=pop(u, ts - 0.3))
        return
    uu = u - (tk - 1.6)
    blanket_person(c, W / 2, 1250, 0.9, t, mood="sick")
    for k in range(3):
        ang = t * 1.5 + k * 2.1
        virus(c, W / 2 + 330 * math.cos(ang), 1200 + 160 * math.sin(ang), 34, t + k)
    c.save(); c.translate(W / 2 + 280, 900); c.rotate(-0.3)
    rrect(c, -60, -110, 120, 220, 40); fill_keep(c, "#ffd43b"); stroke(c, INK, 7); text(c, "C", 0, 0, 90, INK)
    c.restore()
    chip(c, "ERST NEHMEN, WENN MAN KRANK IST?", W / 2, 640, 44, bg=WHITE, scale=pop(uu, 0.0))
    if u > tv - 0.5:
        chip(c, "KEIN KLARER VORTEIL", W / 2, 1720, 58, bg=ORANGE_J, fg=WHITE, icon=icon_warn, scale=pop(u, tv - 0.5))


def loop2(c, u, d, t):
    tn = rel("nicht", "loop2")
    lemon(c, W / 2, 1450, 1.2, t, face="sad" if u < tn - 0.2 else "happy", ang=0.1 * math.sin(t * 5))
    sc = pop(u, 0.0) * (1 + 0.04 * math.sin(u * 10))
    c.save(); c.translate(W / 2, 720); c.scale(sc, sc)
    text(c, "ALLES QUATSCH?", 0, -40, 110, WHITE, outline=INK, ow=18)
    c.restore()
    if u > tn - 0.3:
        stamp(c, "NICHT GANZ!", W / 2, 960, u, tn - 0.3, col=GREEN, size=110, ang=-6)


def waerme(c, u, d, t):
    th = rel("hals", "waerme"); td = rel("dampf", "waerme"); tt = rel("trinkst", "waerme"); tw = rel("wichtig", "waerme")
    blanket_person(c, 380, 1300, 1.0, t, mood="happy" if u > th else "sick")
    zitronen_tasse(c, 760, 1420, 0.95, t, steam=1.0)
    # Dampf zur Nase
    if u > td - 0.4:
        a = ease_out(prog(u, td - 0.4, 0.6))
        for k in range(6):
            ph = (t * 0.7 + k / 6) % 1
            px = 740 - ph * 330; py = 1200 - ph * 80 - 60 * math.sin(ph * 3.1)
            c.arc(px, py, 18 + 26 * ph, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.55 * a * (1 - ph)); c.fill()
    chip(c, "WARMES GETRÄNK", W / 2, 640, 60, bg=WHITE, scale=pop(u, 0.0))
    if u > th - 0.3:
        chip(c, "TUT DEM HALS GUT", W / 2, 770, 54, bg=GREEN, fg=WHITE, icon=icon_check, scale=pop(u, th - 0.3))
    if u > td - 0.3:
        chip(c, "DAMPF BEFEUCHTET SCHLEIMHÄUTE", W / 2, 890, 46, bg=GREEN, fg=WHITE, icon=icon_check, scale=pop(u, td - 0.3))
    if u > tt - 0.3:
        chip(c, "DU TRINKST MEHR", W / 2, 1720, 56, bg=GREEN, fg=WHITE, icon=icon_check, scale=pop(u, tt - 0.3))
    team_chip(c, u, 0.6)


def urteil(c, u, d, t):
    tj = rel("jein", "urteil"); th = rel("heilen", "urteil"); tg = rel("gut", "urteil")
    zitronen_tasse(c, W / 2, 1520, 0.9, t)
    stamp(c, "JEIN", W / 2, 820, u, tj - 0.15, col=ORANGE_J, size=200, ang=-8)
    if u > th - 0.3:
        chip(c, "HEILT NICHT", W / 2, 1080, 54, bg=RED, fg=WHITE, icon=icon_x, scale=pop(u, th - 0.3))
    if u > tg - 0.6:
        chip(c, "TUT ABER GUT", W / 2, 1190, 54, bg=GREEN, fg=WHITE, icon=icon_check, scale=pop(u, tg - 0.6))
    team_chip(c, u, 0.3)


def tipp(c, u, d, t):
    ta = rel("abkühlen", "tipp"); tz = rel("zitrone", "tipp"); th = rel("honig", "tipp"); tv = rel("vierzig", "tipp")
    if u < th - 0.4:
        cool = ease_in_out(prog(u, ta - 0.3, 1.5))
        kettle(c, 300, 1350, 0.95, t, boil=1 - cool)
        thermometer(c, 560, 1380, 1.1, 0.9 - 0.45 * cool, col="#ff4d4d" if cool < 0.5 else ORANGE_J)
        drop_in = ease_out(prog(u, tz - 0.4, 0.6))
        mug(c, 820, 1480, 0.85, t, col=("#4dabf7", "#1c5fa8"), drink=LEMONDRINK, steam=0.3, star=False)
        lemon_slice(c, 820, 1000 + 330 * drop_in, 70)
        chip(c, "MEIN TIPP:", W / 2, 640, 62, bg=YEL, scale=pop(u, 0.0))
        if u > ta - 0.3:
            chip(c, "1. WASSER ABKÜHLEN LASSEN", W / 2, 770, 48, bg=WHITE, scale=pop(u, ta - 0.3))
        if u > tz - 0.3:
            chip(c, "2. DANN ZITRONE REIN", W / 2, 880, 48, bg=WHITE, scale=pop(u, tz - 0.3))
    else:
        uu = u - (th - 0.4)
        honey_jar(c, 360, 1350, 1.4 * pop(uu, 0.0) + 0.01, t)
        thermometer(c, 790, 1350, 1.3, 0.4, col=ORANGE_J)
        chip(c, "HONIG", W / 2, 640, 66, bg=YEL, scale=pop(uu, 0.0))
        if u > tv - 0.4:
            chip(c, "NICHT ÜBER 40 °C ERHITZEN", W / 2, 1720, 52, bg=RED, fg=WHITE, icon=icon_warn, scale=pop(u, tv - 0.4))
    team_chip(c, u, 0.3)


def bonus(c, u, d, t):
    tb = rel("belastung", "bonus"); tm = rel("marathonläufern", "bonus"); th = rel("halbiert", "bonus")
    chip(c, "UND DAS VERRÜCKTESTE:", W / 2, 620, 54, bg=YEL, scale=pop(u, 0.0))
    if u < th - 0.6:
        x = -200 + (W + 400) * ((t * 0.18) % 1)
        rrect(c, 0, 1650, W, 40, 0); fill(c, (1, 1, 1, 0.4))
        running_kid(c, W / 2 + 120 * math.sin(t * 0.8), 1640, 2.2, t, arms_up=0.2, shirt=("#4dabf7", "#1c5fa8"))
        if u > tb - 0.3:
            chip(c, "EXTREME BELASTUNG", W / 2, 760, 56, bg=WHITE, scale=pop(u, tb - 0.3))
        if u > tm - 0.3:
            chip(c, "Z. B. MARATHON", W / 2, 1760, 56, bg=WHITE, scale=pop(u, tm - 0.3))
    else:
        uu = u - (th - 0.6)
        fr = 1 - 0.5 * ease_out(prog(uu, 0.2, 1.0))
        pie_percent(c, W / 2, 1220, 300, fr, col=RED, bg="#ffffff", label=None, scale=pop(uu, 0.0))
        text(c, "ERKÄLTUNGSRISIKO", W / 2, 820, 64, WHITE, outline=INK, ow=12)
        if uu > 1.0:
            chip(c, "HALBIERT – MIT REGELMÄSSIG VITAMIN C", W / 2, 1640, 40, bg=GREEN, fg=WHITE, scale=pop(uu, 1.0))
            chip(c, "(GILT NICHT FÜR NORMALE LEUTE)", W / 2, 1745, 38, bg=WHITE, scale=pop(uu, 1.3))
    team_chip(c, u, 0.3)


def cta(c, u, d, t):
    tz = rel("zitrone", "cta"); tt = rel("tee", "cta"); ts = rel("speicher", "cta")
    zitronen_tasse(c, 300, 1350, 0.9, t)
    mug(c, 790, 1350, 0.9, t, col=("#2fd27a", "#14804a"), drink="#b5651d", steam=1.0, star=False)
    c.move_to(790 + 60, 1350 - 135 * 0.9); c.line_to(790 + 130, 1350 + 40); stroke(c, WHITE, 4)
    rrect(c, 790 + 105, 1350 + 30, 60, 70, 8); fill_keep(c, "#ffd43b"); stroke(c, INK, 4)
    pulse = 1 + 0.05 * math.sin(max(0, u - tz) * 7)
    if u > tz - 0.4:
        chip(c, "TEAM ZITRONE", 300, 900, 52, bg=YEL, scale=pop(u, tz - 0.4) * pulse)
    if u > tt - 0.3:
        chip(c, "TEAM TEE", 790, 900, 52, bg=GREEN, fg=WHITE, scale=pop(u, tt - 0.3) * pulse)
    chip(c, "WAS TRINKST DU?", W / 2, 640, 62, bg=WHITE, scale=pop(u, 0.0))
    if u > ts - 0.4:
        chip(c, "SPEICHER DIR DAS!", W / 2, 1780, 58, bg=YEL, scale=pop(u, ts - 0.4))


FN = {"hook": (hook, LEMON), "teaser": (teaser, NAVY), "vitc": (vitc, SCIENCE), "hitze": (hitze, COZY),
      "studie": (studie, SAGE), "loop2": (loop2, PLUM), "waerme": (waerme, TEA), "urteil": (urteil, NAVY),
      "tipp": (tipp, MINT), "bonus": (bonus, RUN), "cta": (cta, LEMON)}


def sfx_events():
    ev = TM.whooshes()
    ev += [(TM.at("nicht", "teaser") - 0.2, "buzzer_falsch"), (TM.at("bisschen", "teaser") - 0.2, "ding_richtig"),
           (TM.at("fünfundzwanzig", "vitc") - 0.3, "gulp"), (TM.at("zerstört", "hitze") - 0.2, "scratch"),
           (TM.at("schützt", "studie") - 0.2, "sneeze"), (TM.at("ganz", "loop2") - 0.2, "stempel"),
           (TM.at("jein", "urteil") - 0.15, "stempel"), (TM.at("halbiert", "bonus") - 0.3, "level_up"),
           (TM.at("speicher", "cta") - 0.2, "pop_1")]
    return ev


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "video_noaudio.mp4")
    render(TM.scene_list(FN), WORDS, KEYS, TM.end, out, xfade=0.2)
