import sys, os, math, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from anim import *
from body import person
from props import SKY, ORANGE, MINT, DENIM, magnifier
from props3 import BATH, razor, skin_section, pencil, leg, ruler, _hair
from objects import big_x
from sceneutil import Timing, bump

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; rel = TM.rel; END = TM.end
KEYS = {"RASIERST", "DICKER", "DUNKLER", "WIRKLICH", "MYTHOS", "SCHNELLER", "OBERFLÄCHE", "HAARWURZEL", "NICHTS",
        "SPITZE", "BLEISTIFT", "KLINGE", "STUMPFE", "KANTE", "KRATZIG", "STEILER", "ALT", "NEUNZEHNHUNDERTACHTUNDZWANZIG",
        "GEMESSEN", "BARTWUCHS", "BEINEN", "GLEICH", "PUBERTÄT", "HORMONE", "KÖRPER", "RASIERER", "KOMMENTARE", "GEGLAUBT"}
OLD = ("#d9b77e", "#6b4520")
DARK = ("#2b3a67", "#0c1330")


def stubble(c, hx, hy, s, a=1.0, seed=2, long_=0.0):
    rnd = random.Random(seed)
    for k in range(70):
        ang = math.pi * (0.12 + 0.76 * rnd.random()); rr = 150 * (0.55 + 0.42 * rnd.random())
        px, py = hx + math.cos(ang) * rr * s, hy + math.sin(ang) * rr * s
        if py < hy + 40 * s: continue
        L = (5 + 14 * long_) * s
        c.move_to(px, py); c.line_to(px + L * 0.3, py + L); c.set_line_width(5 * s); c.set_source_rgba(0.2, 0.12, 0.06, 0.8 * a); c.stroke()


def face(c, x, y, s, t, mood="happy", stub=1.0, mouth=0.0, shirt=("#ff8a5c", "#c2412a")):
    person(c, x, y, s, t, kind="man", mood=mood, shirt=shirt, mouth=mouth)
    hx, hy = x, y - 560 * s + 4 * math.sin(t * 2.2 + 1) * s
    if stub > 0.01: stubble(c, hx, hy, s, a=stub)
    return hx, hy


def hook(c, u, d, t):
    sc = 0.94 + 0.06 * ease_out(u / 0.4)
    c.save(); c.translate(W / 2, 540); c.scale(sc, sc)
    text(c, "RASIEREN =", 0, -62, 110, WHITE, outline=INK, ow=18)
    text(c, "DICKERE HAARE?", 0, 64, 104, YEL, outline=INK, ow=18)
    c.restore()
    td = rel("dicker", "hook"); tk = rel("dunkler", "hook")
    hx, hy = face(c, W / 2, 1720, 1.0, t, mood="happy", stub=1.0 - 0.5 * ease_out(prog(u, 0.6, 1.5)))
    sw = (u * 1.1) % 1
    razor(c, hx + 230 - 20 * math.sin(sw * math.pi), hy + 250 + 90 * sw, 0.62, ang=-0.45)
    if u > td - 0.2:
        chip(c, "DICKER?", 230, 1000, 64, bg=YEL, scale=pop(u, td - 0.2))
    if u > tk - 0.2:
        chip(c, "DUNKLER?", 850, 1080, 64, bg=WHITE, scale=pop(u, tk - 0.2))


def loop(c, u, d, t):
    tg = rel("gehört", "loop"); tf = rel("fühlt", "loop"); tw = rel("wirklich", "loop")
    if u < tw - 0.6:
        for i, (x, kind, sh) in enumerate([(220, "woman", ("#b37bff", "#6a3fd1")), (540, "man", ("#2bb3a3", "#1d7f74")), (860, "kid", ("#ffb347", "#d1531f"))]):
            person(c, x, 1650 + (40 if kind == "kid" else 0), 0.48 if kind != "kid" else 0.4, t + i, kind=kind, mood="happy", mouth=0.3 * abs(math.sin(t * 8 + i)), shirt=sh)
        speech_bubble(c, W / 2, 900, 620, 170, "„WÄCHST DICKER NACH!“", 54, scale=pop(u, tg - 0.8))
        if u > tf - 0.2:
            chip(c, "FÜHLT SICH SO AN", W / 2, 620, 64, bg=YEL, scale=pop(u, tf - 0.2))
        return
    uu = u - (tw - 0.6)
    magnifier(c, W / 2, 1150, 260)
    c.save(); c.translate(W / 2, 1150); text(c, "?", 0, 0, 260, WHITE, outline=INK, ow=18); c.restore()
    chip(c, "WAS PASSIERT WIRKLICH?", W / 2, 620, 64, bg=WHITE, scale=pop(uu, 0.0))


def urteil(c, u, d, t):
    tm = rel("mythos", "urteil"); td = rel("dicker", "urteil"); tk = rel("dunkler", "urteil"); ts = rel("schneller", "urteil")
    stamp(c, "MYTHOS", W / 2, 760, u, tm - 0.15, col=RED, size=170, ang=-10)
    for i, (tt, lab) in enumerate([(td, "NICHT DICKER"), (tk, "NICHT DUNKLER"), (ts, "NICHT SCHNELLER")]):
        if u > tt - 0.25:
            chip(c, lab, W / 2, 1150 + i * 170, 72, bg=WHITE, icon=icon_x, scale=pop(u, tt - 0.25))


def wurzel(c, u, d, t):
    tsc = rel("schneidet", "wurzel"); to = rel("oberfläche", "wurzel"); tw = rel("haarwurzel", "wurzel"); tn = rel("nichts", "wurzel")
    cut = ease_in_out(prog(u, tsc, 1.4))
    skin_section(c, W / 2, 1080, 1.0, t, cut=cut, root_glow=ease_out(prog(u, tw - 0.2, 0.5)))
    # Rasierer fährt über die Hautoberfläche
    rx = -200 + 1480 * ease_in_out(prog(u, tsc - 0.3, 1.6))
    razor(c, rx, 1000, 0.75, ang=-math.pi / 2)
    if u > to - 0.3:
        chip(c, "NUR AN DER OBERFLÄCHE", W / 2, 620, 60, bg=YEL, scale=pop(u, to - 0.3))
    if u > tn - 0.4:
        chip(c, "WURZEL BLEIBT UNBERÜHRT", W / 2, 1720, 56, bg=GREEN, icon=icon_check, scale=pop(u, tn - 0.4))


def spitze(c, u, d, t):
    ts = rel("spitze", "spitze"); tb = rel("bleistift", "spitze"); tk = rel("klinge", "spitze"); tdk = rel("dicker", "spitze")
    cutp = ease_in_out(prog(u, tk + 0.3, 0.6))
    # großes Einzelhaar
    _hair(c, 330, 1650, 1000, 70, 0.0, "#3a2414", cut_y=None if cutp < 0.01 else 1650 - 1000 + 420 * cutp * 0 + 260)
    if cutp > 0.01 and cutp < 1:
        c.save(); c.translate(0, -cutp * 300); c.push_group(); c.rectangle(0, 0, W, 1650 - 1000 + 260); c.clip()
        _hair(c, 330, 1650, 1000, 70, 0.0, "#3a2414"); c.pop_group_to_source(); c.paint_with_alpha(1 - cutp); c.restore()
    chip(c, "SPITZE", 330, 560, 64, bg=YEL, scale=pop(u, ts - 0.3))
    if u > tb - 0.4:
        pencil(c, 760, 1150, 1.25, cut=cutp)
        chip(c, "WIE EIN BLEISTIFT", 760, 1640, 54, bg=WHITE, scale=pop(u, tb - 0.4))
    if u > tk - 0.2:
        a = pop(u, tk - 0.2)
        yy = 1650 - 1000 + 260
        c.move_to(150, yy); c.line_to(930, yy); c.set_dash([30, 18]); stroke(c, (1, 0.25, 0.3, a), 10); c.set_dash([])
        chip(c, "SCHNITT", 520, yy - 70, 48, bg=RED, fg=WHITE, scale=a)
    if u > tdk - 0.3:
        chip(c, "DORT IST ES DICKER", W / 2, 1800, 56, bg=YEL, scale=pop(u, tdk - 0.3))


def stoppel(c, u, d, t):
    tk = rel("kante", "stoppel"); tkr = rel("kratzig", "stoppel"); td = rel("dunkler", "stoppel"); tst = rel("steiler", "stoppel")
    rg = ease_out(prog(u, 0.0, 2.0))
    skin_section(c, W / 2, 1150, 1.0, t, cut=1.0, regrow=rg, label=False)
    if u > tk - 0.3:
        a = pop(u, tk - 0.3)
        for hx in (-280, 0, 280):
            c.arc(W / 2 + hx, 1150 - 20 - 70 * rg, 55, 0, 2 * math.pi); stroke(c, (1, 0.85, 0.2, a), 8)
        chip(c, "STUMPFE KANTE", W / 2, 620, 70, bg=YEL, scale=a)
    if u > tkr - 0.3:
        chip(c, "KRATZIG", 270, 780, 60, bg=WHITE, scale=pop(u, tkr - 0.3))
    if u > td - 0.3:
        chip(c, "WIRKT DUNKLER", 790, 780, 60, bg=(0.3, 0.3, 0.35, 1), fg=WHITE, scale=pop(u, td - 0.3))
    if u > tst - 0.3:
        chip(c, "STEHEN STEILER AB", W / 2, 1760, 60, bg=WHITE, scale=pop(u, tst - 0.3))


def loop2(c, u, d, t):
    ta = rel("alt", "loop2"); tn = rel("1928", "loop2")
    s = pop(u, tn - 0.3)
    calendar(c, W / 2, 1150, 300, "1928", "STUDIE", top_col=RED, scale=s)
    chip(c, "RICHTIG ALT", W / 2, 620, 76, bg=YEL, scale=pop(u, ta - 0.4))
    if u > tn + 0.5:
        chip(c, "SCHON GETESTET!", W / 2, 1700, 64, bg=WHITE, icon=icon_check, scale=pop(u, tn + 0.5))


def studie(c, u, d, t):
    tf = rel("forscherin", "studie"); tg = rel("gemessen", "studie"); te = rel("ergebnis", "studie"); tb = rel("bartwuchs", "studie")
    tsp = rel("später", "studie"); tbe = rel("beinen", "studie"); tgl = rel("gleich", "studie") if False else None
    if u < tsp - 0.3:
        if u < te - 0.3:
            person(c, 290, 1720, 0.68, t, kind="woman", mood="happy", shirt=(WHITE, "#c9d6e6"))
            hx, hy = face(c, 790, 1760, 0.72, t, mood="happy", stub=1.0, shirt=("#2bb3a3", "#1d7f74"))
            ruler(c, 540, 1560, 0.6, ang=-0.1)
            magnifier(c, hx - 40 + 20 * math.sin(t * 2), hy + 70, 95)
            chip(c, "FORSCHERIN", W / 2, 560, 64, bg=YEL, scale=pop(u, tf - 0.3))
            if u > tg - 0.4:
                chip(c, "STOPPELN GEMESSEN", W / 2, 1000, 52, bg=WHITE, icon=icon_check, scale=pop(u, tg - 0.4))
        else:
            uu = u - (te - 0.3)
            # Balkendiagramm: vorher / nachher gleich
            for i, (lab, x) in enumerate([("VORHER", 340), ("NACH RASUR", 740)]):
                h = 520 * ease_out(prog(uu, 0.2 + 0.3 * i, 0.6))
                rrect(c, x - 110, 1500 - h, 220, h, 20); fill_keep(c, "#3a2414" if i == 0 else "#5a3a24"); stroke(c, INK, 8)
                text(c, lab, x, 1570, 46, WHITE, outline=INK, ow=8)
            c.move_to(180, 980); c.line_to(900, 980); c.set_dash([24, 16]); stroke(c, (1, 1, 1, 0.8 * ease_out(prog(uu, 0.9, 0.4))), 8); c.set_dash([])
            chip(c, "ERGEBNIS", W / 2, 560, 70, bg=YEL, scale=pop(uu, 0.0))
            if u > tb - 0.6:
                chip(c, "KEIN STÄRKERER BARTWUCHS", W / 2, 760, 52, bg=WHITE, icon=icon_x, scale=pop(u, tb - 0.6))
        return
    uu = u - (tsp - 0.3)
    tgl = TM.wt("gleich", TM.st["studie"][0] + tsp) - TM.st["studie"][0]
    leg(c, 330, 900, 1.15, t, hairy=1.0, shaved=False)
    leg(c, 730, 900, 1.15, t, hairy=ease_out(prog(u, tgl - 1.0, 1.0)), shaved=True, seed=5)
    chip(c, "SPÄTER: BEIN-TEST", W / 2, 560, 62, bg=YEL, scale=pop(uu, 0.0))
    text(c, "UNRASIERT", 330, 1780, 44, WHITE, outline=INK, ow=8)
    text(c, "RASIERT", 730, 1780, 44, WHITE, outline=INK, ow=8)
    if u > tgl - 0.3:
        chip(c, "GLEICH NACHGEWACHSEN", W / 2, 720, 56, bg=GREEN, icon=icon_check, scale=pop(u, tgl - 0.3))


def pubertaet(c, u, d, t):
    tp = rel("pubertät", "pubertaet"); th = rel("hormone", "pubertaet"); tk = rel("körper", "pubertaet"); tr = rel("rasierer", "pubertaet")
    if u < tp - 0.3:
        chip(c, "WARUM GLAUBEN DAS", W / 2, 900, 70, bg=WHITE, scale=pop(u, 0.0))
        chip(c, "SO VIELE?", W / 2, 1060, 90, bg=YEL, scale=pop(u, 0.3))
        return
    g = ease_in_out(prog(u, th - 0.5, 1.2))
    person(c, 290, 1700, 0.62, t, kind="kid", mood="happy", shirt=("#ffb347", "#d1531f"))
    c.move_to(470, 1150); c.line_to(600, 1150); c.move_to(570, 1120); c.line_to(605, 1150); c.line_to(570, 1180)
    c.set_line_cap(1); stroke(c, WHITE, 16)
    hx, hy = face(c, 790, 1720, 0.68, t, mood="happy", stub=g, shirt=("#2bb3a3", "#1d7f74"))
    stubble(c, hx, hy, 0.68, a=g, seed=9, long_=1.0)
    chip(c, "PUBERTÄT", W / 2, 560, 76, bg=YEL, scale=pop(u, tp - 0.3))
    if u > th - 0.3:
        chip(c, "HORMONE", W / 2, 720, 64, bg=(1, 0.6, 0.8, 1), scale=pop(u, th - 0.3))
    if u > tk - 0.3:
        chip(c, "KÖRPER", 300, 880, 56, bg=GREEN, icon=icon_check, scale=pop(u, tk - 0.3))
    if u > tr - 0.3:
        chip(c, "RASIERER", 780, 880, 56, bg=RED, fg=WHITE, icon=icon_x, scale=pop(u, tr - 0.3))


def cta(c, u, d, t):
    tg = rel("geglaubt", "cta"); tj = rel("ja", "cta"); tn = rel("nein", "cta"); tk = rel("kommentare", "cta")
    face(c, W / 2, 1900, 0.7, t, mood="happy", stub=0.6)
    chip(c, "HAST DU DAS GEGLAUBT?", W / 2, 560, 62, bg=WHITE, scale=pop(u, tg - 0.6))
    if u > tj - 0.2: chip(c, "TEAM JA", 290, 760, 66, bg=GREEN, scale=pop(u, tj - 0.2))
    if u > tn - 0.2: chip(c, "TEAM NEIN", 790, 760, 66, bg=RED, fg=WHITE, scale=pop(u, tn - 0.2))
    if u > tk - 0.3:
        pulse = 1 + 0.05 * math.sin(max(0, u - tk) * 7)
        chip(c, "AB IN DIE KOMMENTARE 👇".replace(" 👇", ""), W / 2, 920, 56, bg=YEL, scale=pop(u, tk - 0.3) * pulse)


FN = {"hook": (hook, BATH), "loop": (loop, PINK), "urteil": (urteil, NAVY), "wurzel": (wurzel, SKY), "spitze": (spitze, ORANGE),
      "stoppel": (stoppel, PLUM), "loop2": (loop2, OLD), "studie": (studie, DENIM), "pubertaet": (pubertaet, MINT), "cta": (cta, BATH)}


def sfx_events():
    ev = TM.whooshes()
    ev += [(0.1, "scratch"), (TM.at("dicker", "hook") - 0.1, "pop_1"), (TM.at("mythos", "urteil") - 0.15, "stempel"),
           (TM.at("mythos", "urteil") + 0.25, "buzzer_falsch"), (TM.at("schneidet", "wurzel"), "scratch"),
           (TM.at("klinge", "spitze") + 0.2, "slide_whistle"), (TM.at("kratzig", "stoppel") - 0.1, "pop_2"),
           (TM.at("1928", "loop2") - 0.3, "page_flip"), (TM.at("ergebnis", "studie") - 0.2, "drumroll"),
           (TM.at("bartwuchs", "studie") - 0.1, "ding_richtig"), (TM.at("kommentare", "cta") - 0.1, "notification")]
    return ev


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "video_noaudio.mp4")
    render(TM.scene_list(FN), WORDS, KEYS, TM.end, out, xfade=0.2)
