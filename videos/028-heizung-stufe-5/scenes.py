import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from anim import *
from sceneutil import Timing, bump

from objects import big_x, coin
from props2 import radiator
from props3 import thermometer, heat_arrows
from body import person
from props7 import (HEAT, ROOM, MONEY, NERVE, thermostat, valve, curtain, living_room, pedal, door_tag)

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; rel = TM.rel; END = TM.end


def title(c, u, l1, l2, s1=100, s2=100, y=620, col2=YEL):
    sc = 0.94 + 0.06 * ease_out(u / 0.4)
    c.save(); c.translate(W / 2, y); c.scale(sc, sc)
    text(c, l1, 0, -58, s1, WHITE, outline=INK, ow=18); text(c, l2, 0, 58, s2, col2, outline=INK, ow=18); c.restore()


def ch(c, s, y, u, start, size=56, bg=YEL, fg=INK, icon=None, x=W / 2):
    if u > start: chip(c, s, x, y, size, bg=bg, fg=fg, icon=icon, scale=pop(u, start))


KEYS = {"HEIZUNG", "FÜNF", "SCHNELLER", "NICHTS", "DREI", "GENAUSO", "DRAUF", "GASPEDAL", "TEMPERATUR", "ZWANZIG", "ACHTUNDZWANZIG", "FÜHLER",
        "KALT", "UNTERSCHIED", "SPÄTER", "VENTIL", "ZU", "WEITER", "MYTHOS", "GELD", "SECHS", "PROZENT", "HEIZENERGIE", "VORHANG", "LUFT", "DICHT",
        "SCHICK", "TEAM"}
COLD = ("#a9d8ff", "#1f4f8f"); WARMB = ("#ff9a6a", "#8a1f2a"); VIOL = ("#9a7be0", "#2c1a5e"); GREY = ("#7d8aa5", "#232a3d")


def team(c, u, start):
    ch(c, "TEAM 3 ODER TEAM 5? AB IN DIE KOMMENTARE", 470, u, start, 38, bg=WHITE)


def hook(c, u, d, t):
    tf = rel("fünf", "hook"); tn = rel("gar", "hook")
    v = 2 + 3 * ease_in_out(prog(u, 0.0, tf + 0.25))
    thermostat(c, W / 2, 1240, 1.2, t + 1, val=v, glow=0.6 + 0.4 * math.sin(t * 5), face="sweat" if u > tf else "happy")
    title(c, u, "HEIZUNG AUF 5 =", "SCHNELLER WARM?", 100, 100)
    if u > tn - 0.15:
        c.save(); c.translate(W / 2, 1400); c.rotate(-0.12); chip(c, "BRINGT GAR NICHTS!", 0, 0, 92, bg=RED, fg=WHITE, scale=pop(u, tn - 0.15)); c.restore()


def teaser(c, u, d, t):
    tz = rel("zahlst", "teaser"); q = 0.12 + 0.6 * ease_in_out(prog(u, 0.1, 2.4))
    for x, v, col in ((290, 3, GREEN), (790, 5, RED)):
        thermostat(c, x, 1450, 0.62, t, val=v)
        thermometer(c, x, 1010, 0.95, q, col="#ff4d4d")
    text(c, "=", 540, 960, 170, WHITE, outline=INK, ow=16)
    if u < tz - 0.3: ch(c, "GENAUSO SCHNELL WARM", 620, u, rel("genauso", "teaser") - 0.2, 62, bg=GREEN, icon=icon_check)
    else:
        ch(c, "AUF 5 ZAHLST DU DRAUF", 620, u, tz - 0.3, 60, bg=RED, fg=WHITE, icon=icon_warn)
        for k in range(7):
            ph = ((u - tz) * 0.9 + k / 7) % 1; coin(c, 800 + 90 * math.sin(k * 2.1), 1380 - ph * 560, 40, t, label="€")


def zahlen(c, u, d, t):
    tg = rel("gaspedal", "zahlen"); tt = rel("temperatur", "zahlen"); td = rel("drei", "zahlen"); tf = rel("fünf", "zahlen"); tz = rel("zwanzig", "zahlen"); ta = rel("achtundzwanzig", "zahlen")
    if u < tt - 0.5:
        pedal(c, W / 2, 1180, 1.7, press=0.5 + 0.5 * math.sin(t * 5))
        ch(c, "KEIN GASPEDAL!", 640, u, tg - 0.5, 74, bg=RED, fg=WHITE)
        if u > tg: big_x(c, W / 2, 1180, 260, a=clamp((u - tg) * 4))
        return
    v = 3 if u < tf - 0.3 else 3 + 2 * ease_in_out(prog(u, tf - 0.3, 0.6))
    thermostat(c, W / 2, 1040, 0.95, t, val=v, face="happy")
    ch(c, "ZAHL = RAUMTEMPERATUR", 600, u, tt - 0.4, 58, bg=WHITE)
    if u > td - 0.2: door_tag(c, 290, 1540, pop(u, td - 0.2) + 0.01, "3", "ca. 20 °C" if u > tz - 0.3 else "?", GREEN)
    if u > tf - 0.2: door_tag(c, 790, 1540, pop(u, tf - 0.2) + 0.01, "5", "ca. 28 °C" if u > ta - 0.3 else "?", RED)


def ventil(c, u, d, t):
    tk = rel("kalt", "ventil"); tw = rel("heißes", "ventil"); td = rel("drei", "ventil"); tg = rel("genauso", "ventil")
    if u < td - 0.5:
        op = ease_out(prog(u, tw - 0.6, 0.8)) if u < 99 else 1
        valve(c, W / 2, 1180, 1.0, t, open_=max(0.02, op), expand=0.15)
        ch(c, "FÜHLER", 800, u, 0.6, 50, bg="#4dabf7", fg=WHITE, x=250)
        if u > 0.6: c.move_to(360, 815); c.line_to(440, 890); stroke(c, WHITE, 9)
        if u < tw - 0.5: ch(c, "RAUM KALT" if u > tk - 0.3 else "IM DREHKNOPF", 620, u, tk - 0.3 if u > tk - 0.3 else 0.0, 62, bg=WHITE)
        else: ch(c, "HEISSES WASSER LÄUFT", 620, u, tw - 0.5, 60, bg="#ff5a3c", fg=WHITE)
        text(c, "ZUM HEIZKÖRPER", 790, 1590, 42, WHITE, outline=INK, ow=9); c.move_to(640, 1650); c.line_to(920, 1650); stroke(c, WHITE, 10); c.move_to(950, 1650); c.line_to(905, 1620); c.line_to(905, 1680); c.close_path(); fill(c, WHITE)
    else:
        for x, v in ((290, 3), (790, 5)):
            thermostat(c, x, 960, 0.68, t, val=v); radiator(c, x - (8 if v == 3 else -8), 1430, 0.66, warm=1, t=t)
        ch(c, "STUFE 3 = STUFE 5", 620, u, td - 0.4, 68, bg=GREEN)
    team(c, u, 1.0) if u < td - 0.5 else None


def stopp(c, u, d, t):
    ts = rel("drei", "stopp"); tz = rel("zu", "stopp"); tf = rel("fünf", "stopp"); tw = rel("weiter", "stopp"); ti = rel("t-shirt", "stopp")
    if u < ts - 0.3:
        title(c, u, "DER UNTERSCHIED", "KOMMT SPÄTER", 96, 110, y=860); thermostat(c, W / 2, 1330, 0.85, t, val=4 + math.sin(t * 4)); return
    if u < tf - 0.3:
        op = 1 - ease_in_out(prog(u, tz - 0.8, 0.8))
        valve(c, 430, 1180, 0.86, t, open_=max(0.0, op), expand=ease_in_out(prog(u, ts, tz - ts)))
        thermometer(c, 940, 1150, 1.1, 0.35 + 0.25 * ease_out(prog(u, ts, tz - ts)))
        ch(c, "STUFE 3: BEI 20 °C IST SCHLUSS", 620, u, ts - 0.3, 52, bg=GREEN)
        ch(c, "VENTIL ZU", 1620, u, tz - 0.2, 64, bg=WHITE, icon=icon_check)
        return
    q = ease_in_out(prog(u, tf, 3.0))
    living_room(c, t, warm=q)
    radiator(c, 300, 1450, 0.8, warm=1, t=t)
    person(c, 740, 1500, 0.62, t, kind="man", mood="worried" if q > 0.4 else "happy", shirt=("#ff8fb0", "#c2306e"))
    for k in range(5):
        if q > 0.35:
            ph = (t * 0.8 + k / 5) % 1; drop(c, 740 + (-95 + k * 48), 1130 + ph * 120, 11, col="#8fd8ff")
    ch(c, f"STUFE 5: {int(20 + 8 * q)} °C", 620, u, tf - 0.3, 72, bg=RED, fg=WHITE)


def urteil(c, u, d, t):
    thermostat(c, W / 2, 1300, 1.1, t, val=5, face="sweat")
    stamp(c, "MYTHOS", W / 2, 840, u, rel("mythos", "urteil") - 0.15, col=RED, size=176, ang=-9)


def loop2(c, u, d, t):
    for k in range(12):
        ph = (t * 0.5 + k / 12) % 1; coin(c, 90 + (k * 271) % 900, 950 + ph * 900, 46 + (k % 3) * 10, t, label="€")
    title(c, u, "JETZT GEHT'S", "UM DEIN GELD", 120, 120, y=820)


def kosten(c, u, d, t):
    ts = rel("sechs", "kosten"); tw = rel("weniger", "kosten")
    q = ease_in_out(prog(u, tw - 0.5, 0.8))
    thermometer(c, 270, 1180, 1.5, 0.62 - 0.12 * q)
    ch(c, "−1 GRAD", 860, u, tw - 0.4, 84, bg="#4dabf7", fg=WHITE, x=710)
    if u > ts - 0.3:
        s = pop(u, ts - 0.3); c.save(); c.translate(710, 1160); c.scale(s, s); text(c, "≈ 6 %", 0, 0, 190, YEL, outline=INK, ow=20); text(c, "WENIGER", 0, 140, 74, WHITE, outline=INK, ow=12); text(c, "HEIZENERGIE", 0, 225, 74, WHITE, outline=INK, ow=12); c.restore()
    ch(c, "SPAR-FORMEL", 620, u, 0.0, 66, bg=WHITE)


def vorhang(c, u, d, t):
    tv = rel("vorhang", "vorhang"); ts = rel("staut", "vorhang"); tg = rel("glaubt", "vorhang"); tf = rel("früh", "vorhang")
    k = ease_in_out(prog(u, tv - 0.4, 1.0))
    living_room(c, t)
    radiator(c, W / 2 - 20, 1400, 1.15, warm=1, t=t)
    if u > ts - 0.3:
        q = ease_out(prog(u, ts - 0.3, 1.2))
        for r, a in ((330, .2), (250, .25), (170, .3)): c.arc(W / 2, 1330, r * q + 1, 0, 2 * math.pi); fill(c, (1, .3, .05, a))
    c.push_group(); curtain(c, 190, 680, 350, 900, t, k); c.save(); c.translate(W, 0); c.scale(-1, 1); curtain(c, 190, 680, 350, 900, t, k); c.restore()
    c.pop_group_to_source(); c.paint_with_alpha(1 - 0.5 * ease_out(prog(u, ts - 0.5, 0.6)))
    if u > tg - 0.5:
        s = pop(u, tg - 0.5); thermostat(c, 820, 1290, 0.42 * s + 0.01, t, val=3, face="happy")
        speech_bubble(c, 560, 960, 620, 200, "IST DOCH WARM HIER!" if u < tf - 0.3 else "DANN MACH ICH ZU!", 50, scale=s, tail=(1, 1))
    if u < tv - 0.3: ch(c, "DIESER FEHLER KOSTET DICH WÄRME", 600, u, 0.0, 48, bg=WHITE, icon=icon_warn)
    elif u < ts - 0.4: ch(c, "VORHANG VOR DER HEIZUNG", 600, u, tv - 0.3, 56, bg=RED, fg=WHITE, icon=icon_x)
    elif u < tf - 0.4: ch(c, "HEISSE LUFT STAUT SICH", 600, u, ts - 0.4, 58, bg="#ff8c1a", fg=WHITE)
    else: ch(c, "HEIZT ZU WENIG: VORHANG WEG!", 600, u, tf - 0.4, 52, bg=GREEN, icon=icon_check)
    team(c, u, 0.6)


def cta(c, u, d, t):
    ti = rel("immer", "cta"); td = rel("drei", "cta"); tf = TM.wt("fünf", TM.at("drei", "cta")) - TM.st["cta"][0]
    ch(c, "SCHICK DAS DER PERSON,", 600, u, 0.0, 56, bg=WHITE); ch(c, "DIE IMMER AUF 5 DREHT!", 705, u, 0.5, 56)
    p3 = 1 + .06 * math.sin(t * 7) if u > td else 1; p5 = 1 + .06 * math.sin(t * 7) if u > tf else 1
    thermostat(c, 290, 1150, 0.66 * p3, t, val=3, face="happy"); thermostat(c, 790, 1150, 0.66 * p5, t, val=5, face="sweat")
    ch(c, "TEAM 3", 1460, u, td - 0.4, 78, bg=GREEN, x=290); ch(c, "TEAM 5", 1460, u, tf - 0.4, 78, bg=RED, fg=WHITE, x=790)


FN = {"hook": (hook, HEAT), "teaser": (teaser, COLD), "zahlen": (zahlen, VIOL), "ventil": (ventil, GREY), "stopp": (stopp, WARMB), "urteil": (urteil, PLUM),
      "loop2": (loop2, MONEY), "kosten": (kosten, MONEY), "vorhang": (vorhang, ROOM), "cta": (cta, HEAT)}


def sfx_events():
    return TM.whooshes()[:5] + [(TM.at("gar", "hook") - 0.1, "stempel"), (TM.at("genauso", "teaser") - 0.2, "ding_richtig"), (TM.at("gaspedal", "zahlen"), "buzzer_falsch"),
            (TM.at("heißes", "ventil") - 0.4, "bubbles"), (TM.at("mythos", "urteil") - 0.1, "stempel"), (TM.at("geld", "loop2") - 0.3, "cash"),
            (TM.at("glaubt", "vorhang") - 0.4, "pop_1"), (TM.at("drei", "cta") - 0.3, "pop_2")]


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "video_noaudio.mp4")
    render(TM.scene_list(FN), WORDS, KEYS, TM.end, out, xfade=0.2)

