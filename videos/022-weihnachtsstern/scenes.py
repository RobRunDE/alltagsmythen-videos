import sys, os, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from anim import *
from objects import big_x, eye, snowflakes
from props3 import string_lights
from props4 import phone_sos, CREAM, EMBER
from props5 import PINE, HAWAII, VET, poinsettia, cat, palm, question_paper, tally, window_frame
from sceneutil import Timing, bump

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; rel = TM.rel; END = TM.end
KEYS = {"WEIHNACHTSSTERN", "TÖDLICH", "GIFTIG?", "GIFTIG", "NEIN", "HARMLOS", "NICHT", "MYTHOS", "NEUNZEHNHUNDERTNEUNZEHN",
        "HAWAII", "KIND", "NIE", "ZWEIUNDZWANZIGTAUSEND", "GIFTNOTRUFZENTRALEN", "KEIN", "TODESFALL", "ABER", "GERING",
        "BAUCHWEH", "ÜBELKEIT", "ERBRECHEN", "MILCHSAFT", "HAUT", "AUGEN", "KATZEN", "DURCHFALL", "REICHWEITE",
        "GIFTNOTRUF", "JEIN", "KNABBERN", "BLÜTEN", "BLÄTTER", "GELBEN", "JA", "TEIL"}
ORANGE_J = "#ff8c1a"
WARMKID = ("#ffb067", "#7a2a12")
SAPBG = ("#7fc8e8", "#1b2c5c")


def skull(c, x, y, r, a=1.0):
    c.save(); c.translate(x, y)
    c.arc(0, -r * 0.15, r, 0, 2 * math.pi); fill(c, (1, 1, 1, a))
    rrect(c, -r * 0.55, r * 0.5, r * 1.1, r * 0.55, r * 0.15); fill(c, (1, 1, 1, a))
    for sx in (-1, 1):
        c.arc(sx * r * 0.4, -r * 0.1, r * 0.27, 0, 2 * math.pi); fill(c, (0.1, 0.1, 0.15, a))
    c.move_to(0, r * 0.15); c.line_to(-r * 0.12, r * 0.38); c.line_to(r * 0.12, r * 0.38); c.close_path(); fill(c, (0.1, 0.1, 0.15, a))
    for k in (-1, 0, 1):
        c.move_to(k * r * 0.22, r * 0.55); c.line_to(k * r * 0.22, r * 1.0); stroke(c, (0.1, 0.1, 0.15, a), r * 0.07)
    c.restore()


def team_chip(c, u, start):
    if u < start: return
    chip(c, "STEHT BEI DIR AUCH EINER? JA ODER NEIN?", W / 2, 1845, 34, bg=WHITE, scale=pop(u, start), alpha=0.95)


def hook(c, u, d, t):
    string_lights(c, 520, t)
    window_frame(c, W / 2, 1180, 760, 640, t, night=True)
    poinsettia(c, W / 2, 1600, 0.95, t)
    sk = 1 + 0.08 * math.sin(t * 6)
    c.save(); c.translate(880, 1030); c.scale(sk, sk); skull(c, 0, 0, 70); c.restore()
    c.move_to(880, 1130); c.line_to(880, 1130); stroke(c, WHITE, 1)
    sc = 0.94 + 0.06 * ease_out(u / 0.4)
    c.save(); c.translate(W / 2, 640); c.scale(sc, sc)
    text(c, "WEIHNACHTSSTERN", 0, -66, 92, WHITE, outline=INK, ow=18)
    text(c, "TÖDLICH GIFTIG?", 0, 56, 104, YEL, outline=INK, ow=18)
    c.restore()


def teaser(c, u, d, t):
    tt = rel("tödlich", "teaser"); tn = rel("nein", "teaser"); th = rel("harmlos", "teaser"); ta = rel("auch", "teaser")
    poinsettia(c, W / 2, 1800, 1.1, t)
    chip(c, "KURZE ANTWORT:", W / 2, 640, 62, bg=WHITE, scale=pop(u, 0.0))
    if u > tt - 0.3:
        chip(c, "TÖDLICH?", 300, 820, 60, bg=WHITE, scale=pop(u, tt - 0.3))
    if u > tn - 0.2:
        chip(c, "NEIN", 300, 940, 70, bg=GREEN, fg=WHITE, scale=pop(u, tn - 0.2))
    if u > th - 0.3:
        chip(c, "HARMLOS?", 790, 820, 60, bg=WHITE, scale=pop(u, th - 0.3))
    if u > ta - 0.2:
        chip(c, "AUCH NICHT", 790, 940, 62, bg=ORANGE_J, fg=WHITE, icon=icon_warn, scale=pop(u, ta - 0.2))


def mythos(c, u, d, t):
    tn = rel("neunzehnhundertneunzehn", "mythos"); th = rel("hawaii", "mythos"); tb = rel("belegt", "mythos")
    if u > th - 0.5:
        palm(c, 850, 1750, 1.0 * pop(u, th - 0.5), t)
    question_paper(c, 380, 1200, 1.0 * pop(u, max(0, tn - 0.4)), t, title="1919")
    if u > th - 0.3:
        chip(c, "HAWAII", 850, 820, 60, bg=WHITE, scale=pop(u, th - 0.3))
    if u > rel("kind", "mythos") - 0.3:
        chip(c, "KIND + 1 BLATT = TOT?", 380, 1620, 48, bg=WHITE, scale=pop(u, rel("kind", "mythos") - 0.3))
    chip(c, "WOHER KOMMT DER MYTHOS?", W / 2, 640, 54, bg=YEL, scale=pop(u, 0.0))
    stamp(c, "NIE BELEGT", 420, 1150, u, tb - 0.15, col=RED, size=110, ang=-14)


def studie(c, u, d, t):
    tz = rel("zweiundzwanzigtausend", "studie"); tk = rel("kein", "studie"); tt = rel("todesfall", "studie")
    n = int(84 * ease_out(prog(u, tz - 0.5, 2.5)))
    tally(c, W / 2, 1180, n, t, cols=12, rows=7, size=48)
    num = int(22000 * ease_out(prog(u, tz - 0.5, 2.5)))
    if u > tz - 0.5:
        s_ = f"{num:,}".replace(",", ".")
        text(c, ("ÜBER " if num >= 22000 else "") + s_ + " FÄLLE", W / 2, 760, 84, YEL, outline=INK, ow=14)
    chip(c, "AUSWERTUNG US-GIFTNOTRUFE", W / 2, 620, 48, bg=WHITE, scale=pop(u, 0.0))
    if u > tk - 0.3:
        chip(c, "KEIN EINZIGER TODESFALL", W / 2, 1640, 60, bg=GREEN, fg=WHITE, icon=icon_check, scale=pop(u, tk - 0.3))


def loop2(c, u, d, t):
    ta = rel("große", "loop2")
    sh = math.sin(t * 30) * 8 * clamp(u / 0.4)
    poinsettia(c, W / 2 + sh, 1850, 1.2, t)
    sc = pop(u, 0.0) * (1 + 0.04 * math.sin(u * 10))
    c.save(); c.translate(W / 2, 760); c.scale(sc, sc)
    text(c, "ABER …", 0, 0, 170, YEL, outline=INK, ow=20)
    c.restore()


def mensch(c, u, d, t):
    tg = rel("gering", "mensch"); tk = rel("kind", "mensch"); tb = rel("bauchweh", "mensch"); tu = rel("übelkeit", "mensch"); te = rel("erbrechen", "mensch")
    chip(c, "GILT ALS GERING GIFTIG", W / 2, 640, 60, bg=ORANGE_J, fg=WHITE, icon=icon_warn, scale=pop(u, max(0, tg - 0.5)))
    if u < tk - 0.3:
        poinsettia(c, W / 2, 1800, 1.1, t)
        return
    poinsettia(c, 820, 1720, 0.55, t)
    k = clamp((u - tk) / 0.5)
    kid(c, 360, 1150, 230, t, mood="worried" if u > tb - 0.3 else "happy")
    # Blatt in der Hand / am Mund
    c.save(); c.translate(480, 1300); c.rotate(-0.5); c.scale(0.5 * k + 0.01, 0.5 * k + 0.01)
    c.move_to(0, 0); c.curve_to(80, -60, 80, -180, 0, -240); c.curve_to(-80, -180, -80, -60, 0, 0); fill_keep(c, "#ff4d5e"); stroke(c, "#1b1f3a", 6)
    c.restore()
    labs = [(tb, "BAUCHWEH", 760, 900), (tu, "ÜBELKEIT", 760, 1030), (te, "ERBRECHEN", 760, 1160)]
    for tt_, lab, x, y in labs:
        if u > tt_ - 0.3:
            chip(c, lab, x, y, 54, bg=WHITE, scale=pop(u, tt_ - 0.3))


def saft(c, u, d, t):
    tm = rel("milchsaft", "saft"); th = rel("haut", "saft"); ta = rel("augen", "saft")
    if u < ta - 0.5:
        poinsettia(c, W / 2 - 130, 1850, 1.25, t, sap=ease_out(prog(u, tm - 0.4, 0.8)))
        chip(c, "WEISSER MILCHSAFT", W / 2, 640, 64, bg=WHITE, scale=pop(u, max(0, tm - 0.6)))
        if u > th - 0.3:
            chip(c, "REIZT DIE HAUT", W / 2, 780, 58, bg=ORANGE_J, fg=WHITE, icon=icon_warn, scale=pop(u, th - 0.3))
        return
    uu = u - (ta - 0.5)
    eye(c, W / 2, 1150, 1.4, t, open_=0.8 + 0.2 * math.sin(t * 3), iris="#3f7fbf")
    for k in range(3):
        ph = (t * 1.2 + k / 3) % 1
        drop(c, W / 2 - 120 + k * 120, 760 + ph * 200, 22, col=(1, 1, 1, 1 - ph))
    big_x(c, W / 2, 900, 120, a=clamp(uu * 3))
    chip(c, "NICHT IN DIE AUGEN!", W / 2, 1650, 64, bg=RED, fg=WHITE, icon=icon_warn, scale=pop(uu, 0.0))


def katze(c, u, d, t):
    tk = rel("katzen", "katze"); te = rel("erbrechen", "katze"); tr = rel("reichweite", "katze"); tki = rel("kind", "katze"); tg = rel("giftnotruf", "katze")
    if u < tr - 0.6:
        sick = u > te - 0.3
        poinsettia(c, 760, 1500, 0.6, t)
        cat(c, 330, 1700, 1.0, t, mood="sick" if sick else "happy", chew=0.0 if sick else 1.0)
        chip(c, "KATZEN KNABBERN GERN DRAN", W / 2, 640, 52, bg=WHITE, scale=pop(u, max(0, tk - 0.5)))
        if sick:
            chip(c, "ERBRECHEN", 330, 900, 54, bg=WHITE, scale=pop(u, te - 0.3))
            chip(c, "DURCHFALL", 330, 1010, 54, bg=WHITE, scale=pop(u, te + 0.4))
    elif u < tki - 0.4:
        uu = u - (tr - 0.6)
        lift = ease_in_out(prog(uu, 0.0, 0.8))
        rrect(c, 520, 980 - 0 * lift, 480, 30, 10); fill_keep(c, "#c98a5a"); stroke(c, "#1b1f3a", 6)
        poinsettia(c, 760, 1500 - 520 * lift, 0.6, t)
        cat(c, 330, 1700, 1.0, t, mood="happy")
        chip(c, "AUSSER REICHWEITE STELLEN", W / 2, 640, 54, bg=GREEN, fg=WHITE, icon=icon_check, scale=pop(uu, 0.0))
    else:
        uu = u - (tki - 0.4)
        phone_sos(c, W / 2, 1200, 1.3 * pop(uu, 0.0) + 0.01, t, num="SOS")
        chip(c, "KIND HAT WAS GEGESSEN?", W / 2, 640, 56, bg=WHITE, scale=pop(uu, 0.0))
        if u > tg - 0.3:
            chip(c, "GIFTNOTRUF ANRUFEN", W / 2, 1640, 62, bg=RED, fg=WHITE, scale=pop(u, tg - 0.3))
    team_chip(c, u, 0.6)


def urteil(c, u, d, t):
    tj = rel("jein", "urteil"); tt = rel("tödlich", "urteil"); tk = rel("knabbern", "urteil")
    poinsettia(c, W / 2, 1750, 0.6, t)
    stamp(c, "JEIN", W / 2, 820, u, tj - 0.15, col=ORANGE_J, size=200, ang=-8)
    if u > tt - 0.3:
        chip(c, "NICHT TÖDLICH", W / 2, 1080, 50, bg=GREEN, fg=WHITE, icon=icon_check, scale=pop(u, tt - 0.3))
    if u > tk - 0.4:
        chip(c, "NICHTS ZUM KNABBERN", W / 2, 1190, 46, bg=RED, fg=WHITE, icon=icon_x, scale=pop(u, tk - 0.4))
    team_chip(c, u, 0.3)


def bonus(c, u, d, t):
    tb = rel("blüten", "bonus"); tbl = rel("blätter", "bonus"); tg = rel("gelben", "bonus")
    zoom = 1.0 + 0.5 * ease_in_out(prog(u, tg - 1.0, 1.0))
    poinsettia(c, W / 2, 1650 + 450 * (zoom - 1), 1.05 * zoom, t, label_leaves=ease_out(prog(u, tbl - 0.3, 0.5)) * (1 if u < tg - 0.8 else 0),
               glow_flowers=ease_out(prog(u, tg - 0.3, 0.5)))
    chip(c, "DAS VERRÜCKTESTE:", W / 2, 640, 56, bg=YEL, scale=pop(u, 0.0))
    if u > tb - 0.3 and u < tg - 0.8:
        chip(c, "ROT = KEINE BLÜTEN!", W / 2, 780, 58, bg=WHITE, icon=icon_x, scale=pop(u, tb - 0.3))
    if u > tbl - 0.3 and u < tg - 0.8:
        chip(c, "SONDERN BLÄTTER", W / 2, 900, 58, bg=GREEN, fg=WHITE, scale=pop(u, tbl - 0.3))
    if u > tg - 0.4:
        chip(c, "ECHTE BLÜTEN: KLEIN + GELB", W / 2, 780, 54, bg=GREEN, fg=WHITE, icon=icon_check, scale=pop(u, tg - 0.4))
    team_chip(c, u, 0.3)


def cta(c, u, d, t):
    tj = rel("ja", "cta"); tn = rel("nein", "cta"); tt = rel("teil", "cta")
    string_lights(c, 520, t)
    window_frame(c, W / 2, 1250, 760, 560, t, night=True)
    poinsettia(c, W / 2, 1620, 0.8, t)
    chip(c, "STEHT BEI DIR AUCH EINER?", W / 2, 640, 56, bg=WHITE, scale=pop(u, 0.0))
    pulse = 1 + 0.05 * math.sin(max(0, u - tj) * 7)
    if u > tj - 0.2:
        chip(c, "JA", 380, 780, 70, bg=GREEN, fg=WHITE, icon=icon_check, scale=pop(u, tj - 0.2) * pulse)
    if u > tn - 0.2:
        chip(c, "NEIN", 720, 780, 70, bg=RED, fg=WHITE, icon=icon_x, scale=pop(u, tn - 0.2) * pulse)
    if u > tt - 0.4:
        chip(c, "TEIL DAS MIT JEMANDEM,", W / 2, 1720, 50, bg=YEL, scale=pop(u, tt - 0.4))
        chip(c, "DER DAS GLAUBT!", W / 2, 1820, 50, bg=YEL, scale=pop(u, tt - 0.2))


FN = {"hook": (hook, PINE), "teaser": (teaser, NAVY), "mythos": (mythos, HAWAII), "studie": (studie, VET),
      "loop2": (loop2, PLUM), "mensch": (mensch, WARMKID), "saft": (saft, SAPBG), "katze": (katze, CREAM),
      "urteil": (urteil, NAVY), "bonus": (bonus, PINE), "cta": (cta, ("#d62839", "#3a0610"))}


def sfx_events():
    ev = TM.whooshes()
    ev += [(0.05, "drumroll"), (TM.at("nein", "teaser") - 0.2, "ding_richtig"), (TM.at("belegt", "mythos") - 0.15, "stempel"),
           (TM.at("zweiundzwanzigtausend", "studie") - 0.3, "typing"), (TM.at("aber", "loop2") - 0.2, "impact"),
           (TM.at("augen", "saft") - 0.3, "crowd_gasp"), (TM.at("giftnotruf", "katze") - 0.3, "phone_buzz"),
           (TM.at("jein", "urteil") - 0.15, "stempel"), (TM.at("gelben", "bonus") - 0.2, "sparkle"),
           (TM.at("ja", "cta") - 0.2, "pop_1")]
    return ev


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "video_noaudio.mp4")
    render(TM.scene_list(FN), WORDS, KEYS, TM.end, out, xfade=0.2)
