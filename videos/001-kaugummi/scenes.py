import sys, os, json, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from anim import *
from body import person, route_pos, K_STOMACH, K_SI, K_COLON, toilet, stomach_shape, STOM_C

HERE = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(os.path.join(HERE, "timing.json")))
WORDS, SEGS = T["words"], T["segments"]
END = WORDS[-1]["t1"] + 1.0

def wt(word, after=0.0):
    for w in WORDS:
        if w["t0"] >= after - 0.05 and w["w"].lower().strip(".,!?:;'’") == word.lower(): return w["t0"]
    raise KeyError(word)

KEYS = {"STIMMT", "KAUGUMMI", "SIEBEN", "JAHRE", "MAGEN", "KIND", "WIRKLICH", "KAUGUMMIMASSE", "VERDAUEN",
        "KLEBT", "DARM", "TAGEN", "DRAUSSEN", "KINDER", "VIELE", "VERSTOPFEN", "MYTHOS", "KOMMENTARE"}

starts = [0.0] + [s["t0"] - 0.1 for s in SEGS[1:]]
ends = starts[1:] + [END]
ST = {s["scene"]: (a, b) for s, a, b in zip(SEGS, starts, ends)}
def rel(word, scene): return wt(word, ST[scene][0]) - ST[scene][0]

def bump(u, a, b, c_):
    if u < a or u > c_: return 0.0
    return ease_out((u - a) / max(1e-3, b - a)) if u < b else 1 - ease_in_out((u - b) / max(1e-3, c_ - b))

# ---------------- Szenen ----------------
def hook(c, u, d, t):
    sc = 0.94 + 0.06 * ease_out(u / 0.4)
    c.save(); c.translate(W / 2, 540); c.scale(sc, sc)
    font(c, 84); w1 = text_w(c, "7 JAHRE "); w2 = text_w(c, "IM MAGEN?"); x0 = -(w1 + w2) / 2
    text(c, "7 JAHRE", x0, 0, 84, YEL, align="l", outline=INK, ow=18)
    text(c, "IM MAGEN?", x0 + w1, 0, 84, WHITE, align="l", outline=INK, ow=18)
    c.restore()
    PX, PY, PS = 540, 1352, 0.95
    tg = rel("verschluckst", "hook"); t7 = rel("sieben", "hook")
    mouth = bump(u, tg - 0.45, tg - 0.05, tg + 0.3)
    xr = ease_out(prog(u, tg - 0.1, 0.35))
    k = K_STOMACH * ease_in_out(prog(u, tg, 1.0))
    gums = [(k, "shock" if u > t7 else "happy", 40)] if u >= tg else []
    person(c, PX, PY, PS, t, mood="shock" if u > t7 else ("happy" if u < tg - 0.6 else "worried"),
           mouth=mouth, xray=xr, gums=gums, organ_kw={"stomach_hi": bump(u, tg + 0.9, tg + 1.1, tg + 1.6)})
    if u < tg:
        p = ease_in_out(prog(u, tg - 0.8, 0.8)); mx, my = PX, PY + (-560 + 75) * PS
        x = 950 + (mx - 950) * p; y = 660 + (my - 660) * p - 160 * math.sin(p * math.pi)
        gum_ball(c, x, y, 46 - 8 * p, t, face="happy")
    calendar(c, 880, 1150, 100, "7", "JAHRE", scale=pop(u, t7 - 0.05))
    for i, (x, y) in enumerate(((150, 760), (930, 860), (120, 1500))):
        sparkle(c, x, y, 24 + 6 * math.sin(t * 3 + i), a=0.8)

def kindheit(c, u, d, t):
    person(c, 790, 1403, 0.72, t, kind="woman", mood="serious", shirt=("#7c4dff", "#5530c9"), skin="b",
           hand_up=0.32 + 0.05 * math.sin(t * 9) * (u < 2.0), look=(-1, 0.2))
    person(c, 300, 1521, 0.52, t + 1, kind="kid", mood="worried", shirt=("#3b82f6", "#2559b8"), look=(1, -0.3))
    gum_ball(c, 470, 1170, 44, t, face="shock", squish=0.05 * math.sin(t * 7))
    speech_bubble(c, 560, 660, 680, 240, "Schluck den bloß\nnicht runter!", 60, scale=pop(u, 0.15), tail=(1, 1))
    chip(c, "MAMA", 300, 545, 40, bg="#7c4dff", fg=WHITE, scale=pop(u, 0.3))
    chip(c, "WAS PASSIERT WIRKLICH?", W / 2, 1770, 50, scale=pop(u, rel("wirklich", "kindheit") - 0.25))

def unverdaulich(c, u, d, t):
    S = 3.4; cx, cy = 540, 1120
    c.save(); c.translate(cx - STOM_C[0] * S, cy - STOM_C[1] * S); c.scale(S, S)
    stomach_shape(c)
    g = cairo.RadialGradient(STOM_C[0] - 40, STOM_C[1] - 50, 10, STOM_C[0], STOM_C[1], 150)
    g.add_color_stop_rgba(0, *hexc("#ffd6e2")); g.add_color_stop_rgba(1, *hexc("#ff86ab"))
    c.set_source(g); c.fill_preserve(); c.save(); c.clip()
    lvl = STOM_C[1] + 18
    c.move_to(-100, lvl)
    for i in range(0, 41):
        x = -100 + i * 10; c.line_to(x, lvl + 4 * math.sin(x * 0.06 + t * 3))
    c.line_to(400, 300); c.line_to(-100, 300); c.close_path(); fill(c, (0.62, 0.88, 0.25, 0.9))
    rnd = random.Random(3)
    for i in range(14):
        bx = 20 + rnd.random() * 180; ph = (t * (0.35 + rnd.random() * 0.3) + rnd.random()) % 1
        by = lvl + 70 - ph * 70
        c.arc(bx, by, 2 + rnd.random() * 3, 0, 2 * math.pi); stroke(c, (1, 1, 1, 0.7 * (1 - ph)), 1.2)
    for k in range(4):
        c.move_to(-20, -60 + k * 30); c.curve_to(60, -80 + k * 30, 140, -40 + k * 30, 240, -60 + k * 30)
        stroke(c, (0.76, 0.1, 0.36, .18), 3)
    c.restore()
    stomach_shape(c); stroke(c, "#c2185b", 3.2)
    c.restore()
    gy = cy + 18 * S - 110 + 10 * math.sin(t * 2.5)
    gum_ball(c, cx, gy, 140, t, face="happy", squish=0.03 * math.sin(t * 5))
    for i in range(5):
        ph = (u * 0.8 + i / 5) % 1.0; x = cx + (i - 2) * 60
        hit = gy - 150
        if ph < 0.55: y = 600 + (hit - 600) * (ph / 0.55) ** 2; xx = x
        else:
            q = (ph - 0.55) / 0.45; side = -1 if i < 2 else 1
            xx = x + side * 260 * q; y = hit - 120 * math.sin(q * math.pi) + 220 * q * q
        drop(c, xx, y, 18)
    chip(c, "MAGENSÄURE", 820, 1420, 40, bg=(0.62, 0.88, 0.25, 1), scale=pop(u, 0.5))
    chip(c, "NICHT VERDAULICH", W / 2, 1720, 54, bg=WHITE, icon=icon_x, scale=pop(u, rel("verdauen", "unverdaulich") - 0.2))

def weg(c, u, d, t):
    PS = 1.6; PY = 788
    tk = rel("klebt", "weg"); tr = rel("rutscht", "weg"); tm = rel("magen", "weg"); td = rel("darm", "weg")
    wiggle = 0.004 * math.sin(t * 30) * (tk < u < tr)
    k = K_STOMACH + wiggle + (1 - K_STOMACH) * ease_in_out(prog(u, tr, d - tr - 0.1))
    person(c, 540, PY, PS, t, xray=1.0, gums=[(k, "happy", 36)],
           organ_kw={"stomach_hi": bump(u, tm - 0.1, tm + 0.1, tm + 0.6), "gut_hi": bump(u, td - 0.1, td + 0.1, td + 0.8)})
    chip(c, "KLEBT NICHT FEST", W / 2, 530, 48, bg=WHITE, icon=icon_check, scale=pop(u, tk - 0.1))
    chip(c, "MAGEN", 880, 700, 46, scale=pop(u, tm - 0.15))
    chip(c, "DARM", 200, 1180, 46, scale=pop(u, td - 0.15))

def tage(c, u, d, t):
    n = 1 + sum(1 for s in (0.45, 0.9) if u > s)
    flip = min(abs(u - 0.45), abs(u - 0.9)); sq = 1 - 0.12 * max(0, 1 - flip / 0.12)
    calendar(c, 290, 880, 170, str(n), "TAG", top_col="#7c4dff", scale=pop(u, 0) * sq)
    td = rel("draußen", "tage")
    jump = prog(u, td - 0.35, 0.6)
    splash = prog(u, td + 0.25, 0.6)
    toilet(c, 760, 1420, 1.0, splash=splash if 0 < splash < 1 else 0)
    if jump < 1:
        x = 250 + (760 - 250) * ease_in_out(jump); y = 1520 - 520 * math.sin(jump * math.pi) + (1270 - 1520) * jump
        gum_ball(c, x, y, 70, t, face="happy", squish=0.05 * math.sin(t * 8))
    elif u > td + 0.25:
        text(c, "TSCHÜSS!", 760, 1020 - 30 * ease_out(prog(u, td + 0.25, 0.4)), 56, WHITE, outline=INK, ow=12)
    chip(c, "WIEDER DRAUSSEN", W / 2, 1770, 52, bg=WHITE, icon=icon_check, scale=pop(u, td - 0.15))

def warnung(c, u, d, t):
    tk = rel("kinder", "warnung"); tv = rel("viele", "warnung"); ts = rel("verstopfen", "warnung")
    gums = []
    for i in range(9):
        if u > tv - 0.2 + i * 0.13: gums.append((0.73 + 0.011 * i, "shock" if i % 3 == 0 else "happy", 24))
    person(c, 540, 1360, 1.0, t, kind="kid", mood="worried", shirt=("#3b82f6", "#2559b8"), xray=ease_out(prog(u, 0, 0.3)),
           gums=gums, organ_kw={"glow_colon": (0.6 + 0.4 * math.sin(t * 8)) * prog(u, ts - 0.2, 0.3)})
    s = pop(u, 0.05)
    if s > 0.01:
        c.save(); c.translate(900, 640); c.scale(s, s); icon_warn(c, 0, 0, 90); c.restore()
    chip(c, "NUR BEI KINDERN", W / 2, 530, 50, scale=pop(u, tk - 0.15))
    chip(c, "DARM KANN VERSTOPFEN", W / 2, 1800, 48, bg=WHITE, icon=icon_warn, scale=pop(u, ts - 0.15))

def urteil(c, u, d, t):
    s = pop(u, 0.0)
    if s > 0.01:
        c.save(); c.translate(540, 760); c.scale(s, s)
        rrect(c, -400, -150 + 12, 800, 300, 40); fill(c, (0, 0, 0, .3))
        rrect(c, -400, -150, 800, 300, 40); fill(c, WHITE)
        text(c, "Kaugummi bleibt", 0, -45, 64, INK); text(c, "7 Jahre im Magen", 0, 45, 64, INK)
        c.restore()
    tmy = rel("mythos", "urteil")
    stamp(c, "MYTHOS", 560, 960, u, tmy - 0.05, size=150)
    cp = prog(u, tmy + 0.15, 1.2)
    if 0 < cp < 1:
        rnd = random.Random(5)
        for i in range(40):
            a = rnd.random() * 2 * math.pi; v = 400 + rnd.random() * 600
            x = 540 + math.cos(a) * v * cp; y = 900 + math.sin(a) * v * cp + 900 * cp * cp
            c.save(); c.translate(x, y); c.rotate(t * 6 + i); rrect(c, -10, -5, 20, 10, 3)
            fill(c, hexc((YEL, GUM, "#7c4dff", GREEN)[i % 4], 1 - cp)); c.restore()
    tw = rel("wer", "urteil")
    gum_ball(c, 540, 1320, 120, t, face="happy", squish=0.05 * math.sin(t * 6))
    pulse = 1 + 0.04 * math.sin(max(0, u - tw) * 6)
    chip(c, "WER HAT'S DIR ERZÄHLT?", W / 2, 1620, 52, scale=pop(u, tw - 0.1) * pulse, icon=icon_bubble)

def icon_bubble(c, x, y, r):
    rrect(c, x - r, y - r * .8, 2 * r, 1.4 * r, r * .45); fill(c, "#7c4dff")
    c.move_to(x - r * .4, y + r * .5); c.line_to(x - r * .7, y + r); c.line_to(x, y + r * .5); c.close_path(); fill(c, "#7c4dff")
    for k in (-1, 0, 1): c.arc(x + k * r * .45, y - r * .1, r * .13, 0, 2 * math.pi); fill(c, WHITE)

FN = {"hook": (hook, NAVY), "kindheit": (kindheit, PINK), "unverdaulich": (unverdaulich, PLUM), "weg": (weg, NAVY),
      "tage": (tage, PINK), "warnung": (warnung, PLUM), "urteil": (urteil, NAVY)}

def scene_list():
    return [(ST[s["scene"]][0], ST[s["scene"]][1], FN[s["scene"]][0], FN[s["scene"]][1]) for s in SEGS]

def sfx_events():
    ev = [(ST[s["scene"]][0], "whoosh") for s in SEGS[1:]]
    for w, sc in (("verschluckst", "hook"), ("sieben", "hook"), ("wirklich", "kindheit"), ("verdauen", "unverdaulich"),
                  ("klebt", "weg"), ("magen", "weg"), ("darm", "weg"), ("draußen", "tage"), ("kinder", "warnung"),
                  ("verstopfen", "warnung"), ("wer", "urteil")):
        ev.append((ST[sc][0] + rel(w, sc) - 0.12, "pop"))
    ev.append((ST["urteil"][0] + rel("mythos", "urteil") + 0.15, "thump"))
    return ev

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "video_noaudio.mp4")
    render(scene_list(), WORDS, KEYS, END, out, xfade=0.2)
