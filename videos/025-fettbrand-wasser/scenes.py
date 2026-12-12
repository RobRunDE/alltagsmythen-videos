import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from anim import *
from objects import big_x
from props2 import door
from props3 import thermometer
from props4 import phone_sos
from props6 import (SMOKE, KITCHEN, DANGER, SAFE, stove, pan, water_glass, steam_burst, fireball, extinguisher,
                    flour_bag, sink, fondue_pot)
from sceneutil import Timing, bump

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; rel = TM.rel; END = TM.end
KEYS = {"PFANNE", "BRENNT", "WASSER", "STOPP", "LEBENSGEFÄHRLICH", "NIEMALS", "FETT", "ZWEIHUNDERTACHTZIG", "ENTZÜNDEN",
        "SCHLAGARTIG", "LITER", "TAUSENDSIEBENHUNDERT", "DAMPF", "STICHFLAMME", "KÜCHE", "FETTEXPLOSION", "HERD", "AUS",
        "DECKEL", "TROCKEN", "SAUERSTOFF", "ERSTICKT", "TOPF", "BEWEGEN", "SPÜLE", "MEHL", "FEUERLÖSCHER", "F",
        "FETTBRÄNDE", "RAUS", "TÜR", "NOTRUF", "MYTHOS", "SCHLIMMER", "FONDUE-ZEIT", "UNBEAUFSICHTIGT", "JA", "NEIN", "TEIL"}
NIGHTK = ("#4a3f6b", "#140f24")
STEAMB = ("#9fd3ea", "#1d3d66")
EMBERS = ("#ffb070", "#6a1606")


def kitchen(c, t, glow=0.0, burn=0.0):
    """Hängeschränke + Fliesen als Kulisse; burn 0..1 = Flammen an den Schränken."""
    for k in range(3):
        x = 80 + k * 320
        rrect(c, x, 790, 280, 210, 18); c.set_source_rgba(0.95, 0.9, 0.82, 0.55); c.fill_preserve(); stroke(c, INK, 6)
        rrect(c, x + 120, 960, 40, 14, 6); fill(c, INK)
    for r in range(4):
        for q in range(9):
            rrect(c, q * 125 - 20, 1060 + r * 95, 115, 85, 8); c.set_source_rgba(1, 1, 1, 0.07); c.fill()
    if glow > 0.01:
        c.rectangle(0, 0, W, H); c.set_source_rgba(1, 0.45, 0.1, 0.25 * glow); c.fill()
    if burn > 0.01:
        for k in range(3):
            x = 220 + k * 320
            for j, (col, sc_) in enumerate((("#ff3b1f", 1.0), ("#ffb03b", 0.6))):
                h = (180 + 40 * math.sin(t * 8 + k)) * sc_ * burn
                c.move_to(x - 120 * sc_, 1000); c.curve_to(x - 100 * sc_, 1000 - h, x, 1000 - h * 1.2, x + 10 * math.sin(t * 9 + k), 1000 - h * 1.4)
                c.curve_to(x + 40, 1000 - h, x + 110 * sc_, 1000 - h * 0.6, x + 120 * sc_, 1000); c.close_path(); fill(c, col)


def team_chip(c, u, start):
    if u < start: return
    chip(c, "HÄTTEST DU DAS GEWUSST? JA ODER NEIN?", W / 2, 1845, 36, bg=WHITE, scale=pop(u, start), alpha=0.95)


def hook(c, u, d, t):
    ts = rel("stopp", "hook"); tg = rel("glas", "hook")
    kitchen(c, t, glow=0.6)
    stove(c, W / 2, 1560, 1.0, t)
    pan(c, W / 2 - 60, 1470, 1.15, t, flame=1.0, smoke=0.6)
    gx = 860 - 60 * ease_out(prog(u, tg - 0.3, 0.8))
    tilt = 0.5 * ease_out(prog(u, tg, 0.8)) * (0 if u > ts - 0.1 else 1)
    water_glass(c, gx, 1050, 0.75, tilt=tilt, t=t)
    sc = 0.94 + 0.06 * ease_out(u / 0.4)
    c.save(); c.translate(W / 2, 600); c.scale(sc, sc)
    text(c, "WASSER AUF", 0, -60, 104, WHITE, outline=INK, ow=18)
    text(c, "BRENNENDES FETT?", 0, 58, 98, YEL, outline=INK, ow=18)
    c.restore()
    if u > ts - 0.15:
        big_x(c, gx, 1050, 170, a=clamp((u - ts + 0.15) * 4))
        stamp(c, "STOPP!", 400, 940, u, ts - 0.15, col=RED, size=150, ang=-8)


def teaser(c, u, d, t):
    tn = rel("niemals", "teaser"); tw = rel("warum", "teaser")
    kitchen(c, t, glow=0.4)
    pan(c, W / 2, 1520, 1.1, t, flame=1.0, smoke=0.4)
    water_glass(c, W / 2, 1050, 0.8, t=t)
    chip(c, "KURZE ANTWORT:", W / 2, 620, 62, bg=WHITE, scale=pop(u, 0.0))
    if u > tn - 0.3:
        big_x(c, W / 2, 1050, 200, a=clamp((u - tn + 0.3) * 4))
        chip(c, "NIEMALS WASSER!", W / 2, 770, 74, bg=RED, fg=WHITE, icon=icon_x, scale=pop(u, tn - 0.3))
    if u > tw - 0.6:
        chip(c, "SO SIEHST DU, WARUM:", W / 2, 1780, 52, bg=YEL, scale=pop(u, tw - 0.6))


def zuend(c, u, d, t):
    tz = rel("zweihundertachtzig", "zuend"); te = rel("entzünden", "zuend")
    heat = ease_in_out(prog(u, 0.0, max(0.5, te - 0.3)))
    fl = ease_out(prog(u, te - 0.2, 0.5))
    stove(c, 470, 1560, 0.9, t)
    pan(c, 440, 1480, 0.95, t, flame=fl, smoke=heat * (1 - fl * 0.5))
    thermometer(c, 900, 1300, 1.5, 0.15 + 0.8 * heat, col="#ff4d4d")
    temp = int(20 + 260 * ease_out(prog(u, 0.2, max(0.6, tz - 0.2))))
    text(c, f"{temp} °C", 900, 1520, 72, WHITE, outline=INK, ow=12)
    chip(c, "ÖL IN DER PFANNE", W / 2, 640, 60, bg=WHITE, scale=pop(u, 0.0))
    if u > te - 0.3:
        chip(c, "ENTZÜNDET SICH VON SELBST", W / 2, 780, 52, bg=RED, fg=WHITE, icon=icon_warn, scale=pop(u, te - 0.3))


def physik(c, u, d, t):
    tk = rel("kippst", "physik"); ts = rel("schlagartig", "physik"); tl = rel("liter", "physik"); tt = rel("tausendsiebenhundert", "physik")
    if u < tl - 0.4:
        pour = ease_out(prog(u, tk, 0.6))
        burst = ease_out(prog(u, ts - 0.3, 0.7))
        pan(c, W / 2 + 40, 1520, 1.05, t, flame=1.0, smoke=0.3)
        water_glass(c, 260, 1000, 0.75, tilt=0.9 * pour, pour=pour * (1 - burst), t=t)
        steam_burst(c, W / 2 + 40, 1420, 1.0, burst, t)
        chip(c, "WASSER REIN?", W / 2, 640, 62, bg=WHITE, scale=pop(u, 0.0))
        if u > ts - 0.3:
            chip(c, "VERDAMPFT SCHLAGARTIG", W / 2, 770, 56, bg=RED, fg=WHITE, scale=pop(u, ts - 0.3))
        return
    uu = u - (tl - 0.4)
    g = ease_out(prog(u, tt - 0.4, 1.4))
    # 1 Liter Flasche/ Würfel
    rrect(c, 140, 1180, 180, 260, 24); c.set_source_rgba(0.3, 0.7, 1, 0.85); c.fill_preserve(); stroke(c, INK, 8)
    text(c, "1 L", 230, 1310, 70, WHITE, outline=INK, ow=10)
    text(c, "WASSER", 230, 1500, 52, WHITE, outline=INK, ow=10)
    steam_burst(c, 700, 1450, 1.0, 0.25 + 0.75 * g, t, seed=9)
    n = int(1700 * g)
    if u > tt - 0.4:
        text(c, f"{n:,}".replace(",", ".") + " L", 700, 1150, 110, YEL, outline=INK, ow=16)
        text(c, "DAMPF", 700, 1280, 70, WHITE, outline=INK, ow=12)
    chip(c, "AUS 1 LITER WASSER WERDEN …", W / 2, 640, 50, bg=WHITE, scale=pop(uu, 0.0))
    if g > 0.98:
        chip(c, "1.700-FACHES VOLUMEN!", W / 2, 1760, 56, bg=RED, fg=WHITE, icon=icon_warn, scale=pop(u, tt + 1.0))


def explosion(c, u, d, t):
    tr = rel("reißt", "explosion"); ts = rel("stichflamme", "explosion"); tk = rel("küche", "explosion"); tf = rel("fettexplosion", "explosion")
    kb = ease_out(prog(u, tk - 0.3, 1.0))
    kitchen(c, t, glow=0.5 + 0.5 * kb, burn=kb)
    fb = ease_out(prog(u, tr - 0.3, 1.5))
    pan(c, W / 2, 1620, 1.0, t, flame=1.0)
    fireball(c, W / 2, 1530, 0.95, 0.3 + 0.7 * fb, t)
    shake = 8 * math.sin(t * 45) * bump(u, ts - 0.3, ts, ts + 1.2)
    c.translate(shake, 0)
    if u > ts - 0.3:
        chip(c, "STICHFLAMME", W / 2, 640, 66, bg=RED, fg=WHITE, icon=icon_warn, scale=pop(u, ts - 0.3))
    else:
        chip(c, "DAMPF REISST BRENNENDES FETT MIT", W / 2, 640, 44, bg=WHITE, scale=pop(u, 0.0))
    if u > tk - 0.3:
        chip(c, "DIE KÜCHE FÄNGT FEUER", W / 2, 1760, 54, bg=YEL, scale=pop(u, tk - 0.3))
    stamp(c, "FETTEXPLOSION", W / 2, 1050, u, tf - 0.2, col=WHITE, size=110, ang=-8)


def loop2(c, u, d, t):
    pan(c, W / 2, 1600, 1.0, t, flame=0.8, smoke=0.3)
    sc = pop(u, 0.0) * (1 + 0.04 * math.sin(u * 10))
    c.save(); c.translate(W / 2, 760); c.scale(sc, sc)
    text(c, "UND WAS", 0, -70, 130, WHITE, outline=INK, ow=18)
    text(c, "MACHST DU DANN?", 0, 70, 96, YEL, outline=INK, ow=16)
    c.restore()


def richtig(c, u, d, t):
    th = rel("herd", "richtig"); td = rel("deckel", "richtig"); tt = rel("trocken", "richtig"); te = rel("erstickt", "richtig")
    off = ease_out(prog(u, th - 0.2, 0.5))
    lid = ease_in_out(prog(u, td - 0.4, 0.9))
    fl = 1.0
    stove(c, W / 2, 1560, 1.0, t, on=1 - off, knob_off=off)
    pan(c, W / 2 - 60, 1470, 1.15, t, flame=fl, smoke=0.4 * (1 - lid), lid=lid)
    if u > th - 0.3:
        chip(c, "1. HERD AUS", W / 2, 640, 62, bg=GREEN, fg=WHITE, icon=icon_check, scale=pop(u, th - 0.3))
    if u > td - 0.3:
        chip(c, "2. PASSENDER DECKEL DRAUF", W / 2, 770, 54, bg=GREEN, fg=WHITE, icon=icon_check, scale=pop(u, td - 0.3))
    if u > tt - 0.3:
        chip(c, "DECKEL MUSS TROCKEN SEIN!", W / 2, 890, 48, bg=YEL, icon=icon_warn, scale=pop(u, tt - 0.3))
    if u > te - 0.4:
        chip(c, "OHNE SAUERSTOFF: FEUER ERSTICKT", W / 2, 1780, 46, bg=WHITE, scale=pop(u, te - 0.4))


def nicht(c, u, d, t):
    tb = rel("bewegen", "nicht"); ts = rel("spüle", "nicht"); tm = rel("mehl", "nicht")
    chip(c, "GANZ WICHTIG:", W / 2, 640, 62, bg=YEL, scale=pop(u, 0.0))
    rows = [(tb - 0.5, 960, "TOPF NICHT BEWEGEN"), (ts - 0.5, 1260, "NICHT ZUR SPÜLE"), (tm - 0.5, 1560, "KEIN MEHL")]
    for i, (st, y, lab) in enumerate(rows):
        if u < st: continue
        k = pop(u, st)
        if i == 0:
            wob = 25 * math.sin(t * 8)
            pan(c, 250 + wob, y + 70, 0.42 * k + 0.01, t, flame=0.0, lid=1.0)
        elif i == 1:
            sink(c, 250, y + 20, 0.5 * k + 0.01, t)
        else:
            flour_bag(c, 250, y, 0.55 * k + 0.01, t)
        big_x(c, 250, y, 110, a=clamp((u - st - 0.3) * 4))
        chip(c, lab, 690, y, 50, bg=RED, fg=WHITE, icon=icon_x, scale=k)


def loescher(c, u, d, t):
    tf = rel("f", "loescher"); tg = rel("größer", "loescher"); tr = rel("raus", "loescher"); tt = rel("tür", "loescher"); tn = rel("notruf", "loescher")
    if u < tg - 0.6:
        extinguisher(c, 330, 1300, 1.25 * pop(u, 0.0) + 0.01, t, label="F", spray=ease_out(prog(u, tf, 0.6)))
        pan(c, 760, 1560, 0.75, t, flame=1.0 - ease_out(prog(u, tf + 0.5, 1.5)))
        chip(c, "FEUERLÖSCHER?", W / 2, 640, 62, bg=WHITE, scale=pop(u, 0.0))
        if u > tf - 0.3:
            chip(c, "NUR BRANDKLASSE F", W / 2, 770, 60, bg=YEL, scale=pop(u, tf - 0.3))
            chip(c, "FÜR FETTBRÄNDE", W / 2, 880, 52, bg=WHITE, scale=pop(u, tf))
    else:
        uu = u - (tg - 0.6)
        kitchen(c, t, glow=0.3, burn=0.0)
        door(c, 330, 1350, 0.9 * pop(uu, 0.0) + 0.01)
        if u > tn - 0.4:
            phone_sos(c, 780, 1300, 1.1 * pop(u, tn - 0.4) + 0.01, t, num="112")
        chip(c, "FEUER WIRD GRÖSSER?", W / 2, 640, 58, bg=RED, fg=WHITE, icon=icon_warn, scale=pop(uu, 0.0))
        for k, (st, lab) in enumerate(((tr, "RAUS"), (tt, "TÜR ZU"), (tn, "NOTRUF 112"))):
            if u > st - 0.3:
                chip(c, lab, 200 + k * 330, 1760, 54, bg=YEL, scale=pop(u, st - 0.3))


def urteil(c, u, d, t):
    tm = rel("mythos", "urteil"); ts = rel("schlimmer", "urteil")
    pan(c, W / 2, 1620, 0.8, t, flame=0.7)
    water_glass(c, W / 2, 1250, 0.6, t=t)
    big_x(c, W / 2, 1250, 140, a=clamp((u - tm) * 3))
    stamp(c, "MYTHOS", W / 2, 820, u, tm - 0.15, col=RED, size=190, ang=-8)
    if u > ts - 0.8:
        chip(c, "WASSER MACHT ES SCHLIMMER", W / 2, 1050, 50, bg=WHITE, icon=icon_x, scale=pop(u, ts - 0.8))
    team_chip(c, u, 0.3)


def bonus(c, u, d, t):
    tf = rel("fondue-zeit", "bonus"); tu = rel("unbeaufsichtigt", "bonus")
    fondue_pot(c, W / 2, 1380, 1.1, t)
    chip(c, "GERADE JETZT:", W / 2, 640, 58, bg=WHITE, scale=pop(u, 0.0))
    if u > tf - 0.3:
        chip(c, "FONDUE-ZEIT", W / 2, 770, 66, bg=YEL, scale=pop(u, tf - 0.3))
    if u > tu - 0.6:
        chip(c, "HEISSES FETT NIE", W / 2, 1640, 56, bg=RED, fg=WHITE, icon=icon_warn, scale=pop(u, tu - 0.6))
        chip(c, "UNBEAUFSICHTIGT LASSEN", W / 2, 1745, 56, bg=RED, fg=WHITE, scale=pop(u, tu - 0.4))


def cta(c, u, d, t):
    tj = rel("ja", "cta"); tn = rel("nein", "cta"); tt = rel("teil", "cta")
    stove(c, W / 2, 1300, 0.9, t, on=0.0, knob_off=1.0)
    pan(c, W / 2 - 50, 1220, 1.0, t, flame=0.0, lid=1.0)
    chip(c, "HÄTTEST DU DAS GEWUSST?", W / 2, 640, 56, bg=WHITE, scale=pop(u, 0.0))
    pulse = 1 + 0.05 * math.sin(max(0, u - tj) * 7)
    if u > tj - 0.2:
        chip(c, "JA", 380, 790, 70, bg=GREEN, fg=WHITE, icon=icon_check, scale=pop(u, tj - 0.2) * pulse)
    if u > tn - 0.2:
        chip(c, "NEIN", 720, 790, 70, bg=RED, fg=WHITE, icon=icon_x, scale=pop(u, tn - 0.2) * pulse)
    if u > tt - 0.4:
        chip(c, "TEIL DAS MIT JEMANDEM,", W / 2, 1720, 50, bg=YEL, scale=pop(u, tt - 0.4))
        chip(c, "DER GERN FRITTIERT!", W / 2, 1820, 50, bg=YEL, scale=pop(u, tt - 0.2))


FN = {"hook": (hook, SMOKE), "teaser": (teaser, NAVY), "zuend": (zuend, KITCHEN), "physik": (physik, STEAMB),
      "explosion": (explosion, DANGER), "loop2": (loop2, PLUM), "richtig": (richtig, SAFE), "nicht": (nicht, NIGHTK),
      "loescher": (loescher, EMBERS), "urteil": (urteil, NAVY), "bonus": (bonus, NIGHTK), "cta": (cta, SAFE)}


def sfx_events():
    ev = TM.whooshes()
    ev += [(TM.at("stopp", "hook") - 0.15, "scratch"), (TM.at("niemals", "teaser") - 0.2, "buzzer_falsch"),
           (TM.at("schlagartig", "physik") - 0.3, "splash"), (TM.at("reißt", "explosion") - 0.3, "impact"),
           (TM.at("fettexplosion", "explosion") - 0.2, "stempel"), (TM.at("deckel", "richtig") - 0.1, "glass_clink"),
           (TM.at("f", "loescher") - 0.1, "pop_1"), (TM.at("notruf", "loescher") - 0.3, "phone_buzz"),
           (TM.at("mythos", "urteil") - 0.15, "stempel"), (TM.at("ja", "cta") - 0.2, "pop_1")]
    return ev


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "video_noaudio.mp4")
    render(TM.scene_list(FN), WORDS, KEYS, TM.end, out, xfade=0.2)
