import sys, os, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from anim import *
from body import person
from props import papers, magnifier
from props3 import mug, string_lights
from props4 import (CANDY, COCOA, CREAM, cookie, sugar_cube, drink_glass, gift, tooth, running_kid, party_hat, confetti,
                    volume_meter)
from sceneutil import Timing, bump

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; rel = TM.rel; END = TM.end
KEYS = {"PLÄTZCHEN", "KINDER", "DURCH", "WEIHNACHTSFEIER", "KEKSE", "KAKAO", "ZUCKER", "SCHULD", "NEIN", "DOPPELBLIND-STUDIEN",
        "NEUNZEHNHUNDERTFÜNFUNDNEUNZIG", "DREIUNDZWANZIG", "VERHALTEN", "KONZENTRATION", "MYTHOS", "VERRÜCKT", "OHNE",
        "SÜSSSTOFF", "SÜßSTOFF", "HÄLFTE", "MÜTTER", "MENGE", "HIBBELIGER", "AUFREGEND", "GESCHENKE", "AUSNAHMEZUSTAND",
        "WILD", "ZÄHNE", "MASSEN", "MAßEN", "ZUCKERSCHOCK", "AUFREGUNG", "KOMMENTARE"}
LEMON = ("#ffe27a", "#d1851f")
GRAPE = ("#a78bfa", "#3b1f7a")
MINT2 = ("#8fe3c0", "#16705a")
BERRY = ("#ff8fa3", "#8a1538")
SKYB = ("#8fd0ff", "#1f5fae")


def team_chip(c, u, start):
    if u < start: return
    chip(c, "ZUCKERSCHOCK ODER AUFREGUNG?", W / 2, 1840, 40, bg=WHITE, scale=pop(u, start), alpha=0.95)


def kids_run(c, t, u, y=1800, n=3, speed=420, a=1.0):
    cols = [("#ff6b5a", "#c2332a"), ("#4dabf7", "#1c6fb8"), ("#3ddc84", "#1d8a4f")]
    hair = ["#5a3518", "#d19a3a", "#2b1a10"]
    for k in range(n):
        x = (-200 + (u * speed + k * 420)) % (W + 400) - 200
        running_kid(c, x, y - (k % 2) * 40, 0.85, t, shirt=cols[k % 3], hair=hair[k % 3], phase=k * 1.3)
        party_hat(c, x + 6, y - (k % 2) * 40 - 330 * 0.85 - 40 - abs(math.sin(t * 10 + k * 1.3)) * 15, 0.7, col=["#ff4d6d", "#ffd43b", "#b197fc"][k % 3])


def hook(c, u, d, t):
    confetti(c, t, n=30, seed=2, a=0.8)
    for k, (x, y, kind, ang) in enumerate([(160, 1000, "star", 0.2), (930, 980, "heart", -0.2), (150, 1500, "round", 0), (940, 1480, "star", 0.5)]):
        cookie(c, x, y + 15 * math.sin(t * 2 + k), 0.85, t, kind=kind, ang=ang + 0.2 * math.sin(t + k))
    sugar_cube(c, W / 2, 1180, 1.25, t, face="grin", ang=0.1 * math.sin(t * 3))
    if u > rel("durch", "hook") - 0.6:
        kids_run(c, t, u, y=1830, n=2, speed=520)
    sc = 0.94 + 0.06 * ease_out(u / 0.4)
    c.save(); c.translate(W / 2, 600); c.scale(sc, sc)
    text(c, "MACHT ZUCKER", 0, -66, 96, WHITE, outline=INK, ow=18)
    text(c, "KINDER HYPERAKTIV?", 0, 56, 92, YEL, outline=INK, ow=18)
    c.restore()


def loop(c, u, d, t):
    tw = rel("weihnachtsfeier", "loop"); tk = rel("kekse", "loop"); tka = rel("kakao", "loop"); tr = rel("rennen", "loop"); ts = rel("schuld", "loop")
    string_lights(c, 520, t)
    if u < tr - 0.4:
        if u > tw - 0.3:
            chip(c, "WEIHNACHTSFEIER", W / 2, 700, 66, bg=WHITE, scale=pop(u, tw - 0.3))
        if u > tk - 0.3:
            s = pop(u, tk - 0.3)
            for k in range(3):
                cookie(c, 250 + k * 150, 1250 - (k % 2) * 60, 0.7 * s, t, kind=["star", "heart", "round"][k])
            text(c, "KEKSE", 400, 1480, 52, WHITE, outline=INK, ow=10)
        if u > tka - 0.3:
            mug(c, 820, 1220, 0.95 * pop(u, tka - 0.3), t, col=("#ffd43b", "#d19a00"), drink="#6b3a1f", star=False)
            text(c, "KAKAO", 820, 1480, 52, WHITE, outline=INK, ow=10)
        return
    uu = u - (tr - 0.4)
    confetti(c, t, n=40, seed=4)
    kids_run(c, t, uu, y=1700, n=3, speed=650)
    chip(c, "ALLE RENNEN SCHREIEND RUM", W / 2, 720, 54, bg=YEL, scale=pop(uu, 0.0) * (1 + 0.04 * math.sin(u * 14)))
    if u > ts - 0.6:
        chip(c, "IST DER ZUCKER SCHULD?", W / 2, 860, 58, bg=WHITE, scale=pop(u, ts - 0.6))


def antwort(c, u, d, t):
    tn = rel("nein", "antwort"); td = rel("doppelblind-studien", "antwort")
    if u < td - 0.5:
        sugar_cube(c, W / 2, 1250, 1.3, t, face="o")
        chip(c, "NEIN!", W / 2, 700, 130, bg=RED, fg=WHITE, icon=icon_x, scale=pop(u, tn - 0.25))
        return
    uu = u - (td - 0.5)
    drink_glass(c, 330, 1200, 1.0, t, liquid="#ffb347", label="A = ?")
    drink_glass(c, 750, 1200, 1.0, t, liquid="#ffb347", label="B = ?")
    chip(c, "DOPPELBLIND-TEST", W / 2, 640, 64, bg=YEL, scale=pop(uu, 0.0))
    chip(c, "KEINER WEISS, WO ZUCKER DRIN IST", W / 2, 1620, 42, bg=WHITE, scale=pop(uu, 0.4))


def studie(c, u, d, t):
    tj = rel("neunzehnhundertfünfundneunzig", "studie"); tz = rel("dreiundzwanzig", "studie"); te = rel("ergebnis", "studie")
    tv = rel("verhalten", "studie"); tk = rel("konzentration", "studie")
    if u < te - 0.4:
        n = int(1 + 22 * ease_out(prog(u, tz - 0.3, 1.2)))
        papers(c, W / 2, 1250, 1.2, n=min(8, max(1, n // 3)), t=t)
        magnifier(c, 760, 1100, 120 * pop(u, 0.3))
        chip(c, "1995", W / 2, 640, 80, bg=WHITE, scale=pop(u, tj - 0.3))
        if u > tz - 0.3:
            chip(c, f"{n} STUDIEN", W / 2, 1700, 76, bg=YEL, scale=pop(u, tz - 0.3))
        return
    chip(c, "ERGEBNIS", W / 2, 640, 74, bg=YEL, scale=pop(u, te - 0.4))
    rows = [(tv, "VERHALTEN"), (tk, "KONZENTRATION")]
    for i, (tt, lab) in enumerate(rows):
        if u > tt - 0.3:
            s = pop(u, tt - 0.3)
            chip(c, lab, W / 2, 880 + i * 260, 62, bg=WHITE, scale=s)
            chip(c, "UNVERÄNDERT", W / 2, 990 + i * 260, 50, bg=GREEN, fg=WHITE, icon=icon_check, scale=pop(u, tt + 0.3))
    sugar_cube(c, W / 2, 1600, 0.8, t, face="o")


def urteil(c, u, d, t):
    tm = rel("mythos", "urteil")
    sugar_cube(c, W / 2, 1150, 1.4, t, face="sad")
    stamp(c, "MYTHOS", W / 2, 1650, u, tm - 0.15, col=RED, size=170, ang=-8)
    chip(c, "ZUCKER = HYPERAKTIV?", W / 2, 640, 62, bg=WHITE, scale=pop(u, 0.0))


def loop2(c, u, d, t):
    tv = rel("verrückt", "loop2"); te = rel("experiment", "loop2"); to = rel("ohne", "loop2"); ts = rel("süßstoff", "loop2")
    if u < te - 0.3:
        chip(c, "JETZT WIRD'S VERRÜCKT", W / 2, 900, 70, bg=YEL, scale=pop(u, 0.0) * (1 + 0.04 * math.sin(u * 10)))
        return
    uu = u - (te - 0.3)
    chip(c, "EXPERIMENT", W / 2, 620, 66, bg=WHITE, scale=pop(uu, 0.0))
    drink_glass(c, 330, 1180, 1.05, t, liquid="#ff8fb8")
    running_kid(c, 790, 1560, 1.0, 0.0, shirt=("#4dabf7", "#1c6fb8"), arms_up=0.2)
    if u > to - 0.3:
        sugar_cube(c, 330, 1600, 0.55, t, face="o")
        c.move_to(230, 1500); c.line_to(430, 1700); c.move_to(430, 1500); c.line_to(230, 1700); c.set_line_cap(1); stroke(c, RED, 18)
        chip(c, "OHNE ZUCKER", 330, 1800, 46, bg=WHITE, scale=pop(u, to - 0.3))
    if u > ts - 0.3:
        chip(c, "NUR SÜSSSTOFF", 330, 820, 50, bg=(0.6, 0.85, 1, 1), scale=pop(u, ts - 0.3))


def muetter(c, u, d, t):
    th = rel("hälfte", "muetter"); tm = rel("menge", "muetter"); tg = rel("genau", "muetter"); thi = rel("hibbeliger", "muetter")
    person(c, 330, 1950, 0.75, t, kind="woman", mood="happy" if u < tg else "worried", shirt=("#b197fc", "#6741d9"))
    running_kid(c, 820, 1780, 0.9, 0.0 if u < tg else t * 0.15, shirt=("#4dabf7", "#1c6fb8"), arms_up=0.2)
    if u > th - 0.3:
        chip(c, "HÄLFTE DER MÜTTER", W / 2, 620, 58, bg=WHITE, scale=pop(u, th - 0.3))
    if th - 0.1 < u < tg - 0.2:
        speech_bubble(c, 560, 900, 600, 140, "„JEDE MENGE ZUCKER!“", 48, scale=pop(u, tm - 0.6), tail=(-1, 1))
        if u > tm + 0.3:
            text(c, "(GELOGEN)", 560, 1050, 40, YEL, outline=INK, ow=8)
    if u > tg - 0.2:
        lvl = 0.2 + 0.75 * ease_out(prog(u, thi - 0.6, 0.8))
        volume_meter(c, 830, 1100, 0.85, lvl, label="HIBBELIG")
        speech_bubble(c, 400, 880, 520, 130, "„SO WILD HEUTE!“", 46, scale=pop(u, tg), tail=(-1, 1))
    if u > thi + 0.2:
        chip(c, "OBWOHL KEIN ZUCKER DRIN WAR!", W / 2, 1300, 42, bg=YEL, scale=pop(u, thi + 0.2))
    team_chip(c, u, 1.5)


def grund(c, u, d, t):
    ta = rel("aufregend", "grund"); tl = rel("leute", "grund"); tg = rel("geschenke", "grund"); tx = rel("ausnahmezustand", "grund")
    tw = rel("wild", "grund")
    confetti(c, t, n=45, seed=7)
    string_lights(c, 500, t)
    chip(c, "FEIERN SIND AUFREGEND", W / 2, 660, 58, bg=YEL, scale=pop(u, ta - 0.5))
    if u > tl - 0.3:
        chip(c, "VIELE LEUTE", 290, 820, 46, bg=WHITE, scale=pop(u, tl - 0.3))
    if u > tg - 0.3:
        s = pop(u, tg - 0.3)
        gift(c, 780, 1050, 0.9 * s, t=t); gift(c, 900, 1150, 0.6 * s, col=("#ff6b8a", "#b8233a"), t=t)
        chip(c, "GESCHENKE", 790, 820, 46, bg=WHITE, scale=s)
    if u > tx - 0.3:
        chip(c, "AUSNAHMEZUSTAND", W / 2, 1330, 54, bg=RED, fg=WHITE, scale=pop(u, tx - 0.3))
    kids_run(c, t, u, y=1830, n=3, speed=700)
    if u > tw - 0.3:
        chip(c, "NICHT DER ZUCKER", W / 2, 1460, 52, bg=WHITE, icon=icon_check, scale=pop(u, tw - 0.3))
    team_chip(c, u, 0.0)


def tipp(c, u, d, t):
    tz = rel("zähne", "tipp"); tm = rel("maßen", "tipp")
    tooth(c, W / 2, 1150, 1.6, t, mood="sad" if u < tm - 0.2 else "happy", hole=1.0 if u < tm - 0.2 else 0.0)
    chip(c, "TROTZDEM:", W / 2, 620, 60, bg=WHITE, scale=pop(u, 0.0))
    if u > tz - 0.4:
        chip(c, "ZU VIEL SÜSSES = SCHLECHT FÜR DIE ZÄHNE", W / 2, 740, 40, bg=YEL, scale=pop(u, tz - 0.4))
    if u > tm - 0.3:
        cookie(c, 250, 1600, 0.7, t, kind="star"); cookie(c, 830, 1600, 0.7, t, kind="heart")
        chip(c, "IN MASSEN", W / 2, 1640, 70, bg=GREEN, fg=WHITE, icon=icon_check, scale=pop(u, tm - 0.3))


def cta(c, u, d, t):
    tz = rel("zuckerschock", "cta"); ta = rel("aufregung", "cta"); tk = rel("kommentare", "cta")
    confetti(c, t, n=30, seed=9)
    chip(c, "UND BEI EUCH?", W / 2, 620, 66, bg=WHITE, scale=pop(u, 0.1))
    pulse = 1 + 0.05 * math.sin(max(0, u - tz) * 7)
    if u > tz - 0.3:
        sugar_cube(c, 300, 1050, 0.8, t, face="grin")
        chip(c, "TEAM ZUCKERSCHOCK", W / 2, 1300, 62, bg=WHITE, scale=pop(u, tz - 0.3) * pulse)
    if u > ta - 0.3:
        gift(c, 790, 1050, 0.9, t=t)
        chip(c, "TEAM AUFREGUNG", W / 2, 1440, 62, bg=YEL, scale=pop(u, ta - 0.3) * pulse)
    if u > tk - 0.4:
        chip(c, "SCHREIB'S IN DIE KOMMENTARE!", W / 2, 1600, 48, bg=GREEN, fg=WHITE, scale=pop(u, tk - 0.4))


FN = {"hook": (hook, CANDY), "loop": (loop, COCOA), "antwort": (antwort, SKYB), "studie": (studie, CREAM), "urteil": (urteil, NAVY),
      "loop2": (loop2, GRAPE), "muetter": (muetter, MINT2), "grund": (grund, BERRY), "tipp": (tipp, SKYB), "cta": (cta, CANDY)}


def sfx_events():
    ev = TM.whooshes()
    ev += [(0.05, "boing"), (TM.at("rennen", "loop") - 0.2, "crowd_laugh"), (TM.at("nein", "antwort") - 0.15, "buzzer_falsch"),
           (TM.at("dreiundzwanzig", "studie") - 0.2, "page_flip"), (TM.at("mythos", "urteil") - 0.15, "stempel"),
           (TM.at("verrückt", "loop2") - 0.2, "scratch"), (TM.at("menge", "muetter") - 0.2, "pop_1"),
           (TM.at("hibbeliger", "muetter") - 0.1, "boing"), (TM.at("geschenke", "grund") - 0.2, "sparkle"),
           (TM.at("maßen", "tipp") - 0.1, "ding_richtig"), (TM.at("zuckerschock", "cta") - 0.1, "pop_2")]
    return ev


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "video_noaudio.mp4")
    render(TM.scene_list(FN), WORDS, KEYS, TM.end, out, xfade=0.2)
