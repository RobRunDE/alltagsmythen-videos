import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from anim import *
from sceneutil import Timing, bump
from body import person
from objects import big_x
from props2 import virus, nose_closeup
from props3 import scarf
from props5 import cloud
from props6 import wind_lines, blanket_person
from props8 import DRAFT, open_window, granny, neck_back

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; rel = TM.rel; END = TM.end


def title(c, u, l1, l2, s1=100, s2=100, y=620, col2=YEL):
    sc = 0.94 + 0.06 * ease_out(u / 0.4)
    c.save(); c.translate(W / 2, y); c.scale(sc, sc)
    text(c, l1, 0, -58, s1, WHITE, outline=INK, ow=18); text(c, l2, 0, 58, s2, col2, outline=INK, ow=18); c.restore()


def ch(c, s, y, u, start, size=56, bg=YEL, fg=INK, icon=None, x=W / 2):
    if u > start: chip(c, s, x, y, size, bg=bg, fg=fg, icon=icon, scale=pop(u, start))


KEYS = {"FENSTER", "ZIEHT", "KRANK", "NEIN", "ZUGLUFT", "KEINE", "ERKÄLTUNG", "GESCHLOSSENES", "GRÖSSERE", "GRÖßERE", "PROBLEM", "VIREN", "MENSCHEN", "NIESEN", "WIND", "MYTHOS", "OMA",
        "AUSKÜHLT", "AUSTROCKNET", "LEICHTERES", "NACKEN", "VERSCHWITZTER", "VERSPANNEN", "AUTOMATISCH", "VERRÜCKTE", "SAMMELN", "AUF", "WENIGER", "MEHRMALS", "MINUTEN", "SCHAL",
        "SCHICK", "ZU"}
WALLP = ("#e9a7b8", "#6b2d52"); GREENR = ("#a9d18b", "#2f5a3c"); SKY = ("#8fd0ff", "#2460a8"); AMBER = ("#ffcf7a", "#a1561c"); BLUEG = ("#7fb6c9", "#1d4256")


def team(c, u, start):
    ch(c, "FENSTER AUF ODER FENSTER ZU?", 470, u, start, 46, bg=WHITE)


def swarm(c, t, n, a=1.0, seed=1, y0=860, y1=1480, out=0.0, r=52):
    import random
    rnd = random.Random(seed)
    for k in range(n):
        x, y = 120 + rnd.random() * (W - 240), y0 + rnd.random() * (y1 - y0)
        z = ease_in_out(clamp(out * 1.6 - 0.6 * rnd.random())); x += (W / 2 - x) * z; y += (1000 - y) * z
        virus(c, x + 24 * math.sin(t * 1.3 + k), y + 20 * math.cos(t * 1.6 + k * 2), r * (1 - 0.92 * z), t + k, a=a * (1 - z), seed=k)


def hook(c, u, d, t):
    tk = rel("krank", "hook"); tn = rel("nein", "hook")
    open_window(c, W / 2, 1100, 560, 420, t, open_=1, blow=1.3); wind_lines(c, t, 0.8, 820, 1500, 8, speed=1.3)
    granny(c, W / 2, 1500, 0.92, t + 1, mood="grim", talk=1 if u < tk + 0.5 else 0, point=1)
    title(c, u, "ZUGLUFT", "MACHT KRANK?", 130, 118)
    if u > tn - 0.1: c.save(); c.translate(W / 2, 1060); c.rotate(-0.08); chip(c, "NEIN!", 0, 0, 130, bg=RED, fg=WHITE, scale=pop(u, tn - 0.1)); c.restore()


def teaser(c, u, d, t):
    tg = rel("geschlossenes", "teaser"); tp = rel("problem", "teaser")
    if u < tg - 0.3:
        wind_lines(c, t, 1, 800, 1600, 10, speed=1.4); person(c, W / 2, 1530, 0.95, t, kind="woman", mood="happy", shirt=("#ffb03a", "#d8661a"))
        ch(c, "ZUGLUFT ALLEIN?", 600, u, 0.0, 66, bg=WHITE); ch(c, "KEINE ERKÄLTUNG", 710, u, rel("keine", "teaser") - 0.2, 72, bg=GREEN, icon=icon_check)
    else:
        open_window(c, W / 2, 1180, 580, 500, t, open_=0, blow=0); ch(c, "FENSTER ZU?", 600, u, tg - 0.3, 78, bg=WHITE)
        swarm(c, t, 7, ease_out(prog(u, tp - 0.9, 0.6)), 3, 960, 1600); ch(c, "DAS GRÖSSERE PROBLEM", 715, u, tp - 0.7, 60, bg=RED, fg=WHITE, icon=icon_warn)


def viren(c, u, d, t):
    tv = rel("viren", "viren"); tm = rel("menschen", "viren"); tn = rel("niesen", "viren"); tw = rel("wind", "viren")
    if u < rel("kommen", "viren") - 0.4:
        if u < tv - 0.5: blanket_person(c, W / 2, 1120, 1.3, t); ch(c, "WAS BRAUCHST DU DAFÜR?", 640, u, 0.1, 62, bg=WHITE)
        virus(c, W / 2, 1180, 260 * pop(u, tv - 0.5) + 1, t); ch(c, "ERKÄLTUNG = VIREN", 640, u, tv - 0.4, 76)
    elif u < tw - 0.7:
        person(c, 290, 1440, 0.68, t, kind="man", mood="shock" if u > tn - 0.3 else "worried", shirt=("#5aa0e8", "#2a5fa8")); person(c, 800, 1440, 0.68, t, kind="woman", mood="worried", shirt=("#ff7fa6", "#c2336a"))
        if u > tn - 0.3:
            for k in range(12):
                ph = ((u - tn + 0.3) * 0.7 + k / 12) % 1; virus(c, 370 + ph * 360, 1080 + (k % 5 - 2) * 34 * ph, 12 + 20 * ph, t + k, a=min(1, 2 * (1 - ph)), seed=k)
            ch(c, "HATSCHI!", 800, u, tn - 0.3, 70, bg=WHITE, x=300)
        ch(c, "VON MENSCH ZU MENSCH", 620, u, tm - 0.5, 64)
    else:
        wind_lines(c, t, 1, 850, 1550, 10, speed=1.5); cloud(c, W / 2, 1180, 1.6); big_x(c, W / 2, 1180, 250, a=clamp((u - tw + 0.1) * 5)); ch(c, "NICHT VOM WIND", 640, u, tw - 0.5, 80, bg=RED, fg=WHITE)


def urteil(c, u, d, t):
    open_window(c, W / 2, 1270, 520, 420, t, open_=1, blow=1.2); wind_lines(c, t, 0.6, 1000, 1600, 6)
    stamp(c, "MYTHOS", W / 2, 800, u, rel("mythos", "urteil") - 0.15, col=RED, size=176, ang=-9)


def loop2(c, u, d, t):
    granny(c, W / 2, 1200, 1.15, t, mood="happy", point=0.8); title(c, u, "ABER OMA HAT", "EIN BISSCHEN RECHT", 100, 86, y=640)


def schleim(c, u, d, t):
    ta = rel("auskühlt", "schleim"); tt = rel("austrocknet", "schleim"); tl = rel("leichteres", "schleim"); tw = rel("welche", "schleim")
    dry = ease_in_out(prog(u, ta, tt - ta + 0.5))
    nose_closeup(c, W / 2, 1200, 1.0, t, blood=1 - 0.8 * dry, dry=dry, shield=1 - 0.85 * dry); wind_lines(c, t, 0.7 * (1 - prog(u, tl, 0.5)), 900, 1500, 7)
    if u > tl - 0.4:
        z = ease_out(prog(u, tl - 0.4, 1.0))
        for k, (x, y) in enumerate(((190, 1560), (400, 1610), (640, 1600), (870, 1550))): virus(c, x, y + (1 - z) * 400, 62, t + k, seed=k)
    if u < tl - 0.4: ch(c, "KALT + TROCKEN", 620, u, ta - 0.3, 72, bg="#bfe6ff")
    elif u < rel("nur", "schleim") - 0.3: ch(c, "VIREN HABEN'S LEICHTER", 620, u, tl - 0.4, 64, bg=RED, fg=WHITE, icon=icon_warn)
    else: ch(c, "NUR WENN VIREN DA SIND!", 620, u, rel("nur", "schleim") - 0.3, 64)
    team(c, u, 1.0)


def nacken(c, u, d, t):
    ts = rel("verschwitzter", "nacken"); tk = rel("kühlt", "nacken"); tv = rel("verspannen", "nacken"); ta = rel("automatisch", "nacken")
    q = 1 - ease_in_out(prog(u, ta, 0.8))
    neck_back(c, W / 2, 1200, 1.0, t, cool=0.9 * ease_out(prog(u, tk - 0.2, 0.8)) * q, tense=ease_out(prog(u, tv - 0.5, 0.6)) * q, sweat=ease_out(prog(u, ts - 0.3, 0.5)) * q)
    if q > 0.5: wind_lines(c, t, 0.7, 1000, 1500, 6)
    if u < ts - 0.4: ch(c, "STEIFER NACKEN?", 600, u, 0.0, 76, bg=WHITE); 
    elif u < tk - 0.4: ch(c, "VOR ALLEM VERSCHWITZT", 600, u, ts - 0.4, 64, bg="#8fd8ff")
    elif u < ta - 0.3: ch(c, "HAUT KALT, MUSKELN FEST", 600, u, tk - 0.4, 60, bg=RED, fg=WHITE)
    else: ch(c, "KANN, MUSS ABER NICHT", 600, u, ta - 0.3, 66, bg=GREEN, icon=icon_check)
    team(c, u, 0.5)


def raum(c, u, d, t):
    ts = rel("sammeln", "raum"); tf = rel("fenster", "raum"); tw = rel("weniger", "raum")
    o = ease_out(prog(u, tf, 0.5)); c.rectangle(0, 1600, W, H); fill(c, "#7a4f33"); c.move_to(0, 1600); c.line_to(W, 1600); stroke(c, INK, 8)
    open_window(c, W / 2, 1050, 600, 460, t, open_=o, blow=1.3 * o)
    n = 4 + int(12 * ease_in_out(prog(u, 0.6, ts + 0.6))); swarm(c, t, n, 1, 5, 840, 1500, out=ease_in_out(prog(u, tf + 0.4, 2.2)))
    if u < tf - 0.2: ch(c, "FENSTER ZU: VIREN SAMMELN SICH", 620, u, ts - 0.6, 50, bg=RED, fg=WHITE, icon=icon_warn)
    else: ch(c, "FENSTER AUF: WENIGER VIREN", 620, u, tf, 56, bg=GREEN, icon=icon_check)
    team(c, u, 0.0)


def tipp(c, u, d, t):
    tm = rel("mehrmals", "tipp"); tp = rel("paar", "tipp"); tz = rel("zieht", "tipp"); ts = rel("schal", "tipp")
    if u < tz - 0.6:
        open_window(c, W / 2, 1200, 580, 500, t, open_=1, blow=1.2);
        ch(c, "MEHRMALS AM TAG", 600, u, tm - 0.2, 70, bg=WHITE); ch(c, "EIN PAAR MINUTEN WEIT AUF", 710, u, tp - 0.3, 60)
    else:
        wind_lines(c, t, 0.9, 850, 1550, 8, speed=1.4); person(c, W / 2, 1440, 0.95, t, kind="woman", mood="happy", shirt=("#5aa0e8", "#2a5fa8"))
        if u > ts - 0.3: scarf(c, W / 2, 1440 - 345 * 0.95, 0.95 * pop(u, ts - 0.3) + 0.01, t)
        ch(c, "ES ZIEHT? SCHAL UM!", 620, u, tz - 0.5, 72, bg=GREEN, icon=icon_check)


def cta(c, u, d, t):
    ti = rel("immer", "cta"); ta = rel("auf", "cta"); tz = rel("zu", "cta"); tw = rel("du", "cta")
    if u < tw - 0.35:
        granny(c, W / 2, 1230, 1.1, t, mood="grim", talk=1 if u > rel("es", "cta") - 0.1 else 0, point=1); ch(c, "SCHICK DAS DER PERSON,", 590, u, 0.0, 58, bg=WHITE); ch(c, "DIE IMMER RUFT: „ES ZIEHT!“", 700, u, 0.5, 56); return
    ch(c, "UND DU?", 610, u, tw - 0.35, 90, bg=WHITE)
    for x, o, st in ((290, 1, ta), (790, 0, tz)):
        c.save(); c.translate(x, 1150); c.scale(0.5 * (1 + 0.04 * math.sin(t * 7) * (u > st)), 0.62); c.translate(-W / 2, -1000); open_window(c, W / 2, 1000, 560, 560, t, open_=o, blow=o * 1.2); c.restore()
    ch(c, "AUF", 1490, u, ta - 0.3, 96, bg=GREEN, x=290); ch(c, "ZU", 1490, u, tz - 0.3, 96, bg=RED, fg=WHITE, x=790)


FN = {"hook": (hook, DRAFT), "teaser": (teaser, BLUEG), "viren": (viren, AMBER), "urteil": (urteil, PLUM), "loop2": (loop2, WALLP), "schleim": (schleim, SKY), "nacken": (nacken, DRAFT),
      "raum": (raum, GREENR), "tipp": (tipp, SKY), "cta": (cta, DRAFT)}


def sfx_events():
    return TM.whooshes()[:5] + [(0.0, "whoosh_2"), (TM.at("nein", "hook") - 0.05, "buzzer_falsch"), (TM.at("viren", "viren") - 0.3, "pop_1"), (TM.at("niesen", "viren") - 0.1, "sneeze"), (TM.at("mythos", "urteil") - 0.1, "stempel"),
            (TM.at("verspannen", "nacken") - 0.2, "knuckle_crack"), (TM.at("weniger", "raum") - 0.2, "ding_richtig"), (TM.at("auf", "cta") - 0.2, "pop_2")]


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "video_noaudio.mp4")
    render(TM.scene_list(FN), WORDS, KEYS, TM.end, out, xfade=0.2)
