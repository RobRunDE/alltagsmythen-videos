import sys, os, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from anim import *
from props import MINT, SKY
from props2 import radiator, hygrometer
from props3 import thermometer, CORAL
from objects import snowflakes, big_x
from props4 import CREAM, FROST, drink_glass
from props5 import BERRY, BALM, lips, evaporation, lip_balm, salve_jar, flake_hand
from sceneutil import Timing, bump

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; rel = TM.rel; END = TM.end
KEYS = {"SPRÖDE", "LIPPEN", "ABLECKEN", "FEUCHT", "FALSCH", "TALGDRÜSEN", "EINFETTEN", "DÜNN", "WINTER", "KÄLTE",
        "HEIZUNGSLUFT", "LECKST", "SPEICHEL", "VERDUNSTET", "TROCKNET", "MYTHOS", "SCHLIMMER", "FIES", "LIPPENLECKEKZEM",
        "RAU", "SCHUPPIG", "REIßT", "REISST", "ROT", "ÖFTER", "FETT", "VASELINE", "BIENENWACHS", "PFLEGESTIFT", "TRINKEN",
        "HAUTFETZEN", "NICHT", "TEAM", "KOMMENTARE"}
GRAPE = ("#8c6cff", "#2a1670")
LY = 1230


def lick_pos(t, speed=2.2):
    return 0.5 + 0.5 * math.sin(t * speed)


def team_chip(c, u, start):
    if u < start: return
    chip(c, "TEAM ABLECKEN ODER TEAM PFLEGESTIFT?", W / 2, 1845, 36, bg=WHITE, scale=pop(u, start), alpha=0.95)


def hook(c, u, d, t):
    lips(c, W / 2, LY + 40, 1.45, t, dry=1.0, tongue=lick_pos(t, 3.0), wet=0.4)
    sc = 0.94 + 0.06 * ease_out(u / 0.4)
    c.save(); c.translate(W / 2, 620); c.scale(sc, sc)
    text(c, "SPRÖDE LIPPEN?", 0, -66, 100, WHITE, outline=INK, ow=18)
    text(c, "EINFACH ABLECKEN?", 0, 56, 92, YEL, outline=INK, ow=18)
    c.restore()
    for k in range(3):
        ph = (t * 1.2 + k / 3) % 1
        c.arc(W / 2 - 250 + k * 250, LY - 200 - ph * 120, 10 + 4 * k, 0, 2 * math.pi); fill(c, (0.7, 0.9, 1, 1 - ph))


def teaser(c, u, d, t):
    tf = rel("falsch", "teaser")
    rot = math.pi * ease_in_out(prog(u, tf - 0.3, 0.6))
    c.save(); c.translate(W / 2, LY); c.rotate(rot); c.translate(-W / 2, -LY)
    lips(c, W / 2, LY, 1.3, t, dry=0.6, smile=1.0)
    c.restore()
    chip(c, "KLINGT LOGISCH …", W / 2, 640, 66, bg=WHITE, scale=pop(u, 0.0))
    if u > tf - 0.3:
        chip(c, "… IST ABER FALSCH HERUM!", W / 2, 1650, 58, bg=RED, fg=WHITE, icon=icon_x, scale=pop(u, tf - 0.3))


def _skin_block(c, x, y, w, layers, gland, t, label, ok):
    # Hautschnitt: Schichten von oben nach unten
    yy = y
    cols = ["#ffd9c2", "#f6b89a", "#e99a80", "#d97a6a"]
    for i, h in enumerate(layers):
        rrect(c, x - w / 2, yy, w, h, 10 if i == 0 else 0); fill(c, cols[i % 4]); yy += h
    rrect(c, x - w / 2, y, w, sum(layers) + 260, 14); stroke(c, "#1b1f3a", 6)
    c.rectangle(x - w / 2 + 3, yy, w - 6, 257); fill(c, "#f2c0a8")
    if gland:
        c.arc(x + 40, yy + 120, 55, 0, 2 * math.pi); fill_keep(c, "#ffd43b"); stroke(c, "#a37a00", 5)
        c.move_to(x + 40, yy + 65); c.line_to(x + 40, y - 6); stroke(c, "#c99a00", 12)
        ph = (t * 0.8) % 1
        c.arc(x + 40, y - 10 - 40 * ph, 12, 0, 2 * math.pi); fill(c, (1, 0.85, 0.2, 1 - ph))
        text(c, "TALG", x + 40, yy + 120, 30, INK)
    text(c, label, x, y - 80, 60, WHITE, outline=INK, ow=10)


def talg(c, u, d, t):
    tt = rel("talgdrüsen", "talg"); te = rel("einfetten", "talg"); td = rel("dünn", "talg")
    _skin_block(c, 290, 900, 380, [60, 90, 110], True, t, "HAUT", True)
    _skin_block(c, 790, 900, 380, [22, 30], False, t, "LIPPE", False)
    if u > tt - 0.3:
        chip(c, "TALGDRÜSE", 290, 1450, 50, bg=GREEN, fg=WHITE, icon=icon_check, scale=pop(u, tt - 0.6))
        chip(c, "PRAKTISCH KEINE", 790, 1450, 50, bg=RED, fg=WHITE, icon=icon_x, scale=pop(u, tt - 0.3))
    chip(c, "WARUM WERDEN LIPPEN SPRÖDE?", W / 2, 640, 52, bg=YEL, scale=pop(u, 0.0))
    if u > te - 0.3:
        chip(c, "KEIN EIGENES FETT", W / 2, 1570, 54, bg=WHITE, scale=pop(u, te - 0.3))
    if u > td - 0.3:
        chip(c, "+ SEHR DÜNNE HAUT", W / 2, 1690, 54, bg=YEL, scale=pop(u, td - 0.3))


def winter(c, u, d, t):
    tk = rel("kälte", "winter"); th = rel("heizungsluft", "winter")
    c.rectangle(W / 2 - 3, 560, 6, 1260); fill(c, (1, 1, 1, 0.6))
    c.save(); c.rectangle(0, 0, W / 2, H); c.clip(); snowflakes(c, t, n=40, seed=3); c.restore()
    thermometer(c, 270, 1250, 1.2, 0.15, col=(0.35, 0.55, 1, 1))
    chip(c, "IM WINTER", W / 2, 640, 66, bg=YEL, scale=pop(u, 0.0))
    if u > tk - 0.4:
        chip(c, "DRAUSSEN: KÄLTE", 270, 1650, 44, bg=(0.6, 0.85, 1, 1), scale=pop(u, tk - 0.4))
    if u > th - 0.8:
        radiator(c, 810, 1350, 0.75, warm=1.0, t=t)
        hygrometer(c, 810, 950, 120, 0.2, label="LUFT", scale=pop(u, th - 0.8))
        chip(c, "DRINNEN: TROCKENE", 810, 1650, 40, bg=(1, 0.65, 0.35, 1), scale=pop(u, th - 0.4))
        chip(c, "HEIZUNGSLUFT", 810, 1730, 40, bg=(1, 0.65, 0.35, 1), scale=pop(u, th - 0.2))


def lecken(c, u, d, t):
    ta = rel("aber", "lecken"); tv = rel("verdunstet", "lecken"); tt = rel("trocknet", "lecken")
    if u < ta - 0.2:
        lips(c, W / 2, LY, 1.35, t, dry=0.6, tongue=lick_pos(t, 3.2), wet=ease_out(prog(u, 0.2, 1.0)))
        chip(c, "SCHLECK!", W / 2, 640, 70, bg=WHITE, scale=pop(u, 0.0))
        if u > 1.2:
            chip(c, "FÜHLT SICH KURZ GUT AN", W / 2, 1650, 54, bg=GREEN, fg=WHITE, icon=icon_check, scale=pop(u, 1.2))
        return
    k = ease_in_out(prog(u, tv - 0.2, 1.8))
    lips(c, W / 2, LY, 1.35, t, dry=0.6 + 0.4 * k, wet=1 - k, crack=0.6 * k)
    evaporation(c, W / 2, LY - 60, 600, t, a=1 - 0.5 * k)
    chip(c, "SPEICHEL VERDUNSTET", W / 2, 640, 62, bg=(0.6, 0.85, 1, 1), scale=pop(u, max(0, tv - 0.4)))
    if u > tt - 0.3:
        chip(c, "LIPPEN NOCH TROCKENER", W / 2, 1650, 56, bg=RED, fg=WHITE, icon=icon_warn, scale=pop(u, tt - 0.3))


def urteil(c, u, d, t):
    tm = rel("mythos", "urteil"); ts = rel("schlimmer", "urteil")
    lips(c, W / 2, 1050, 1.15, t, dry=1.0, crack=0.5, tongue=lick_pos(t, 2.6))
    big_x(c, W / 2, 1080, 330, a=clamp((u - tm + 0.2) * 3))
    stamp(c, "MYTHOS", W / 2, 1520, u, tm - 0.15, col=RED, size=170, ang=-8)
    if u > ts - 0.6:
        chip(c, "ABLECKEN MACHT'S SCHLIMMER", W / 2, 640, 52, bg=WHITE, scale=pop(u, ts - 0.6))


def loop2(c, u, d, t):
    tf = rel("fies", "loop2"); tl = rel("lippenleckekzem", "loop2")
    chip(c, "JETZT WIRD'S RICHTIG FIES", W / 2, 640, 60, bg=YEL, scale=pop(u, max(0, tf - 0.8)) * (1 + 0.03 * math.sin(u * 9)))
    lips(c, W / 2, LY, 1.3, t, dry=0.8, tongue=lick_pos(t, 6.0), wet=0.6, ring=0.4 * ease_out(prog(u, tl - 0.4, 1.0)))
    for k in range(4):
        a = t * 2 + k * math.pi / 2
        text(c, "SCHLECK", W / 2 + 420 * math.cos(a) * 0.9, LY + 260 * math.sin(a), 34, (1, 1, 1, 0.6))
    if u > tl - 0.4:
        chip(c, "LIPPENLECKEKZEM", W / 2, 1680, 70, bg=RED, fg=WHITE, icon=icon_warn, scale=pop(u, tl - 0.4))


def ekzem(c, u, d, t):
    tr = rel("rau", "ekzem"); ts = rel("schuppig", "ekzem"); te = rel("reißt", "ekzem"); tro = rel("rot", "ekzem"); to = rel("öfter", "ekzem")
    if u < to - 1.0:
        lips(c, W / 2, LY, 1.35, t, dry=ease_out(prog(u, tr - 0.3, 0.6)), crack=ease_out(prog(u, te - 0.3, 0.8)),
             ring=ease_out(prog(u, tro - 0.4, 0.8)))
        labs = [(tr, "RAU", 230, 800), (ts, "SCHUPPIG", 820, 820), (te, "REISST EIN", 250, 1600), (tro, "ROT RUND UM DEN MUND", 640, 1700)]
        for tt_, lab, x, y in labs:
            if u > tt_ - 0.3:
                chip(c, lab, x, y, 52, bg=WHITE, scale=pop(u, tt_ - 0.3))
    else:
        uu = u - (to - 1.0)
        lips(c, W / 2, LY, 1.0, t, dry=1.0, crack=1.0, ring=1.0, tongue=lick_pos(t, 4.0))
        r = 420
        for k in range(3):
            a0 = t * 1.5 + k * 2 * math.pi / 3
            c.arc(W / 2, LY, r, a0, a0 + 1.6); stroke(c, YEL, 14)
            ax, ay = W / 2 + r * math.cos(a0 + 1.6), LY + r * math.sin(a0 + 1.6)
            c.arc(ax, ay, 18, 0, 2 * math.pi); fill(c, YEL)
        chip(c, "TEUFELSKREIS!", W / 2, 640, 70, bg=RED, fg=WHITE, scale=pop(uu, 0.0))
    team_chip(c, u, 0.5)


def tipp(c, u, d, t):
    tf = rel("fett", "tipp"); tv = rel("vaseline", "tipp"); tb = rel("bienenwachs", "tipp"); tp = rel("pflegestift", "tipp")
    heal = ease_in_out(prog(u, tf - 0.2, 2.5))
    lips(c, W / 2, 1050, 1.1, t, dry=1 - heal, crack=0.6 * (1 - heal), balm=heal)
    chip(c, "BESSER: FETT DRAUF!", W / 2, 640, 66, bg=GREEN, fg=WHITE, icon=icon_check, scale=pop(u, max(0, tf - 0.6)))
    if u > tv - 0.3:
        salve_jar(c, 220, 1520, 0.8 * pop(u, tv - 0.3), label="FETT")
        chip(c, "VASELINE", 220, 1720, 40, bg=WHITE, scale=pop(u, tv - 0.3))
    if u > tb - 0.3:
        s_ = pop(u, tb - 0.3)
        c.save(); c.translate(W / 2, 1520); c.scale(s_, s_)
        for i in range(7):  # Waben
            a = i * math.pi / 3; rr = 0 if i == 6 else 62
            cx, cy = rr * math.cos(a), rr * math.sin(a)
            c.move_to(cx + 34, cy)
            for k in range(1, 7): c.line_to(cx + 34 * math.cos(k * math.pi / 3), cy + 34 * math.sin(k * math.pi / 3))
            c.close_path(); fill_keep(c, "#ffc93b"); stroke(c, "#a36a00", 5)
        c.restore()
        chip(c, "BIENENWACHS", W / 2, 1720, 40, bg=WHITE, scale=pop(u, tb - 0.3))
    if u > tp - 0.3:
        lip_balm(c, 860, 1500, 0.9 * pop(u, tp - 0.3), ang=0.2, open_=1.0)
        chip(c, "PFLEGESTIFT", 860, 1720, 40, bg=WHITE, scale=pop(u, tp - 0.3))
    team_chip(c, u, 0.3)


def tipp2(c, u, d, t):
    th = rel("hautfetzen", "tipp2"); tn = rel("abziehen", "tipp2")
    if u < th - 0.6:
        drink_glass(c, W / 2, 1250, 1.5, t, liquid="#8fd8ff", label=None, straw=True, fill_lvl=0.8)
        chip(c, "GENUG TRINKEN", W / 2, 640, 70, bg=GREEN, fg=WHITE, icon=icon_check, scale=pop(u, 0.0))
    else:
        uu = u - (th - 0.6)
        lips(c, W / 2, 1050, 1.1, t, dry=0.7)
        flake_hand(c, W / 2 + 60, 1050 - 85, 0.9, t, pull=0.3 + 0.3 * math.sin(t * 5))
        big_x(c, W / 2, 1100, 330, a=clamp((u - tn + 0.3) * 3))
        chip(c, "HAUTFETZEN?", W / 2, 640, 66, bg=WHITE, scale=pop(uu, 0.0))
        if u > tn - 0.4:
            chip(c, "BITTE NICHT ABZIEHEN!", W / 2, 1600, 60, bg=RED, fg=WHITE, icon=icon_x, scale=pop(u, tn - 0.4))
    team_chip(c, u, 0.3)


def cta(c, u, d, t):
    ta = rel("ablecken", "cta"); tp = rel("pflegestift", "cta"); tk = rel("kommentare", "cta")
    c.rectangle(W / 2 - 3, 760, 6, 900); fill(c, (1, 1, 1, 0.6))
    pulse = 1 + 0.05 * math.sin(u * 7)
    lips(c, 270, 1150, 0.68, t, dry=0.9, tongue=lick_pos(t, 3.0))
    lips(c, 810, 1150, 0.68, t, balm=1.0, smile=1.0)
    lip_balm(c, 810, 1450, 0.6, ang=0.3)
    chip(c, "SEI EHRLICH:", W / 2, 640, 62, bg=WHITE, scale=pop(u, 0.0))
    if u > ta - 0.3:
        chip(c, "TEAM ABLECKEN", 270, 850, 44, bg=RED, fg=WHITE, scale=pop(u, ta - 0.3) * pulse)
    if u > tp - 0.3:
        chip(c, "TEAM PFLEGESTIFT", 810, 850, 44, bg=GREEN, fg=WHITE, scale=pop(u, tp - 0.3) * pulse)
    if u > tk - 0.6:
        chip(c, "SCHREIB'S IN DIE KOMMENTARE!", W / 2, 1750, 50, bg=YEL, scale=pop(u, tk - 0.6))


FN = {"hook": (hook, BERRY), "teaser": (teaser, MINT), "talg": (talg, CREAM), "winter": (winter, FROST),
      "lecken": (lecken, GRAPE), "urteil": (urteil, NAVY), "loop2": (loop2, PLUM), "ekzem": (ekzem, CORAL),
      "tipp": (tipp, BALM), "tipp2": (tipp2, SKY), "cta": (cta, BERRY)}


def sfx_events():
    ev = TM.whooshes()
    ev += [(TM.at("ablecken", "hook") - 0.1, "slide_whistle"), (TM.at("falsch", "teaser") - 0.2, "boing"),
           (TM.at("talgdrüsen", "talg") - 0.2, "pop_1"), (TM.at("kälte", "winter") - 0.3, "wind"),
           (TM.at("verdunstet", "lecken") - 0.2, "sparkle"), (TM.at("mythos", "urteil") - 0.15, "stempel"),
           (TM.at("mythos", "urteil") + 0.25, "buzzer_falsch"), (TM.at("lippenleckekzem", "loop2") - 0.3, "crowd_gasp"),
           (TM.at("fett", "tipp") - 0.2, "ding_richtig"), (TM.at("pflegestift", "tipp") - 0.2, "pop_2"),
           (TM.at("trinken", "tipp2") - 0.3, "gulp")]
    return ev


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "video_noaudio.mp4")
    render(TM.scene_list(FN), WORDS, KEYS, TM.end, out, xfade=0.2)
