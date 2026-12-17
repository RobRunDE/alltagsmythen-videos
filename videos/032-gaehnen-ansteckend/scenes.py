import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from anim import *
from sceneutil import Timing, bump
from body import person, head
from objects import big_x
from props import brain
from props4 import ear, sound_waves
from props7 import NERVE
from props9 import MIDNIGHT, MELLOW, OXY, ROSE, yawn_k, yawn_head, yawn_person, yawn_word, yawn_screen, crowd, oxygen_tank, heart

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; rel = TM.rel; END = TM.end


def title(c, u, l1, l2, s1=100, s2=100, y=620, col2=YEL):
    sc = 0.94 + 0.06 * ease_out(u / 0.4)
    c.save(); c.translate(W / 2, y); c.scale(sc, sc)
    text(c, l1, 0, -58, s1, WHITE, outline=INK, ow=18); text(c, l2, 0, 58, s2, col2, outline=INK, ow=18); c.restore()


def ch(c, s, y, u, start, size=56, bg=YEL, fg=INK, icon=None, x=W / 2):
    if u > start: chip(c, s, x, y, size, bg=bg, fg=fg, icon=icon, scale=pop(u, start))


KEYS = {"ACHTUNG", "GÄHNEN", "LANGWEILIG", "ANSTECKEND", "HÖREN", "LESEN", "DENKEN", "DREIHUNDERTACHTUNDZWANZIG", "ZWEI", "DRITTEL", "FÜNFZEHN", "WARUM", "SAUERSTOFFMANGEL", "NICHT", "GENAUSO",
        "MITGEFÜHL", "FAMILIE", "FREUNDEN", "FREMDEN", "KEINEN", "BEWEIS", "RÄTSEL", "GEMEIN", "UNTERDRÜCKEN", "GRÖSSER", "GRÖßER", "JA", "NEIN", "STECK"}
SUNY = ("#ffd27a", "#c4561f"); GREENY = ("#9fdca0", "#23604a")


def team(c, u, start):
    ch(c, "SCHON GEGÄHNT? JA ODER NEIN?", 470, u, start, 46, bg=WHITE)


def hook(c, u, d, t):
    tn = rel("nein", "hook")
    k = yawn_k(u + .45, 3.0)
    yawn_head(c, W / 2, 1230, 2.35, t, k, "man")
    if k > .5: yawn_word(c, W / 2, 1680, 150, t, clamp((k - .5) * 3))
    title(c, u, "DIESES VIDEO BRINGT", "DICH ZUM GÄHNEN!", 88, 104, y=650)
    ch(c, "NICHT WEIL'S LANGWEILIG IST!", 832, u, tn + .4, 56, bg=RED, fg=WHITE)


def teaser(c, u, d, t):
    ts = rel("sehen", "teaser"); th = rel("hören", "teaser"); tl = rel("lesen", "teaser"); td = rel("denken", "teaser")
    if u < th - .5:
        for j, (x, kind, sk) in enumerate(((215, "man", "a"), (540, "woman", "b"), (865, "man", "c"))):
            a = prog(u, .25 + .55 * j, .6); yawn_person(c, x, 1560, .56, t + j, ease_in_out(a), kind=kind, skin=sk, shirt=(("#ff7a59", "#b83a22"), ("#ffd43b", "#c98a10"), ("#4dabf7", "#1c6fb8"))[j], hand_=False)
        ch(c, "GÄHNEN IST ANSTECKEND", 640, u, .1, 70)
        ch(c, "SEHEN? NICHT MAL NÖTIG!", 760, u, ts - .5, 56, bg=WHITE)
        return
    ch(c, "REICHT OFT SCHON:", 620, u, th - .5, 62, bg=WHITE)
    k = pop(u, th - .35)
    if k > .01: c.save(); c.translate(250, 950); c.scale(.9 * k, .9 * k); ear(c, 0, 0, .9, t); c.restore(); sound_waves(c, 560, 950, t, r0=20, r1=230, n=3, ang=math.pi, w=12); ch(c, "HÖREN", 950, u, th - .2, 76, x=770)
    k = pop(u, tl - .3)
    if k > .01:
        c.save(); c.translate(250, 1250); c.rotate(-.06); c.scale(k, k); rrect(c, -150, -115, 300, 230, 18); fill_keep(c, WHITE); stroke(c, INK, 9); text(c, "GÄHNEN", 0, -40, 58, INK)
        for j in range(3): rrect(c, -110, 15 + j * 28, 220 - j * 40, 12, 6); fill(c, "#b9c3d6")
        c.restore(); ch(c, "LESEN", 1250, u, tl - .15, 76, x=770)
    k = pop(u, td - .4)
    if k > .01: brain(c, 250, 1550, 135 * k, t, lit=.6, face="happy"); ch(c, "DRAN DENKEN", 1550, u, td - .3, 70, x=740)


def test(c, u, d, t):
    tl = rel("drei", "test"); tg = rel("gut", "test"); td = rel("drittel", "test"); tm = rel("manche", "test"); tf = rel("fünfzehn", "test")
    if u < tg - .25:
        yawn_screen(c, W / 2, 960, 620, 440, t, "woman", play=clamp(u / max(.1, tg)))
        for j, x in enumerate((160, 415, 670, 925)):  # Zuschauer von hinten
            c.arc(x, 1480, 92, 0, 2 * math.pi); fill_keep(c, ("#3a2414", "#7a3b1d", "#1f1a24", "#a86b35")[j]); stroke(c, INK, 8)
            rrect(c, x - 125, 1560, 250, 420, 90); fill_keep(c, ("#2bb3a3", "#ff7fa6", "#ffb03a", "#4dabf7")[j]); stroke(c, INK, 9)
        ch(c, "328 LEUTE", 600, u, rel("dreihundertachtundzwanzig", "test") - .1, 80); ch(c, "3 MINUTEN GÄHNVIDEO", 1340, u, tl - .1, 58, bg=WHITE)
    elif u < tm - .2:
        n = int(6 * clamp((u - tg + .2) / max(.2, td - tg + .3)) + .01); crowd(c, t, 880, n, s=.7)
        ch(c, "GUT 2 VON 3 GÄHNEN MIT", 620, u, tg - .1, 70)
    else:
        yawn_person(c, W / 2, 1560, 1.0, t, yawn_k(t, 1.6), kind="woman", shirt=("#ffb03a", "#c86a14"), hand_=False)
        n = int(1 + 14 * ease_in_out(prog(u, tm, max(.3, tf - tm + .3)))); c.save(); c.translate(840, 1330); z = 1 + .06 * math.sin(t * 14); c.scale(z, z); c.arc(0, 0, 150, 0, 2 * math.pi); fill_keep(c, RED); stroke(c, WHITE, 12); text(c, f"{n}×", 0, 0, 120, WHITE); c.restore()
        ch(c, "MANCHE SOGAR 15 MAL!", 620, u, tm, 72)


def loop2(c, u, d, t):
    for j in range(7): text(c, "?", 120 + j * 140, 1000 + 120 * math.sin(t * 1.4 + j * 1.3) + (j % 3) * 170, 150 + 40 * (j % 3), (1, 1, 1, .25))
    brain(c, W / 2, 1180, 330, t, lit=.3 + .3 * math.sin(t * 5), face="happy"); title(c, u, "ABER WARUM", "MACHEN WIR DAS?", 110, 108, y=680)


def luft(c, u, d, t):
    tn = rel("stimmt", "luft"); tl = rel("labor", "luft"); tg = rel("genauso", "luft")
    if u < tl - .35:
        oxygen_tank(c, W / 2, 1180, 1.25 * pop(u, .15) + .01, t); ch(c, "SAUERSTOFFMANGEL?", 660, u, rel("sauerstoffmangel", "luft") - .25, 78, bg=WHITE)
        if u > tn - .1: big_x(c, W / 2, 1180, 290, a=clamp((u - tn + .1) * 6)); ch(c, "STIMMT NICHT!", 1640, u, tn, 84, bg=RED, fg=WHITE)
        return
    k = max(yawn_k(u - tg + .5, 3.2), 0) if u > tg - .5 else 0
    yawn_person(c, 640, 1560, .95, t, k, kind="man", shirt=("#eef3ff", "#b9c6dd"), hand_=False)
    oxygen_tank(c, 185, 1400, .95, t)
    if k < .15:  # Maske + Schlauch
        c.move_to(185, 1090); c.curve_to(200, 930, 480, 1250, 600, 1110); stroke(c, INK, 26); c.move_to(185, 1090); c.curve_to(200, 930, 480, 1250, 600, 1110); stroke(c, "#8fe3ff", 14)
        c.save(); c.translate(640, 1105); c.scale(1, .8); c.arc(0, 0, 72, 0, 2 * math.pi); c.restore(); fill_keep(c, (.6, .92, 1, .85)); stroke(c, INK, 8)
        for j in range(6): ph = (t * .9 + j / 6) % 1; c.arc(230 + 360 * ph, 1040 + 50 * math.sin(ph * 6), 10, 0, 2 * math.pi); fill(c, (1, 1, 1, 1 - ph * .5))
    ch(c, "EXTRA SAUERSTOFF", 620, u, rel("extra", "luft") - .2, 74, bg="#8fe3ff"); ch(c, "GENAUSO OFT GEGÄHNT", 745, u, tg - .2, 66)
    team(c, u, tl)


def gefuehl(c, u, d, t):
    tf = rel("familie", "gefuehl"); tx = rel("fremden", "gefuehl"); tv = rel("versuch", "gefuehl"); tk = rel("keinen", "gefuehl"); tr = rel("rätsel", "gefuehl")
    if u < tf - .45:
        person(c, 300, 1500, .72, t, kind="woman", mood="happy", shirt=("#ff7fa6", "#c2336a")); person(c, 780, 1500, .72, t, kind="man", mood="happy", shirt=("#5aa0e8", "#2a5fa8"))
        heart(c, W / 2, 960, 110 * pop(u, rel("mitgefühl", "gefuehl") - .3) * (1 + .06 * math.sin(t * 8)) + .5); ch(c, "MITGEFÜHL?", 660, u, rel("mitgefühl", "gefuehl") - .3, 90, bg=WHITE)
    elif u < tv - .75:
        k = yawn_k(u - tf + .5, 4.0); yawn_person(c, 290, 1500, .64, t, k, kind="woman", shirt=("#ff7fa6", "#c2336a"), hand_=False); heart(c, 290, 860, 46, a=1)
        person(c, 790, 1500, .64, t, kind="man", mood="serious", skin="c", shirt=("#8a93a8", "#454e66"))
        ch(c, "FREUNDE: EHER JA", 640, u, tf - .2, 62, bg=GREEN, icon=icon_check); ch(c, "FREMDE: EHER NICHT", 755, u, tx - .3, 62, bg=RED, fg=WHITE)
    elif u < tr - .3:
        from props import papers, magnifier
        papers(c, W / 2, 1300, 1.9, 5, t); magnifier(c, W / 2 + 130 * math.sin(t * 2), 1170 + 50 * math.cos(t * 2), 130)
        ch(c, "GROSSER VERSUCH:", 640, u, tv - .7, 64, bg=WHITE); ch(c, "KEIN BEWEIS", 765, u, tk - .2, 88, bg=RED, fg=WHITE)
    else:
        brain(c, W / 2, 1230, 320, t, lit=.35, face="happy"); text(c, "?", W / 2 + 330, 900, 260, YEL, outline=INK, ow=24); ch(c, "BIS HEUTE UNGELÖST!", 660, u, tr - .1, 76)
    team(c, u, 0)


def druck(c, u, d, t):
    tu = rel("unterdrücken", "druck"); tg = rel("drang", "druck")
    p = ease_in_out(prog(u, tu - .2, 1.3)); sh = 7 * p * math.sin(t * 55)
    burst = ease_out(prog(u, rel("noch", "druck"), .4))
    yawn_person(c, W / 2 + sh * (1 - burst), 1560, 1.05 + .05 * p, t, burst, kind="man", mood="serious", shirt=("#ff6b5a", "#a81f2c"), hand_=False)
    if burst < .1 and p > .1:
        c.save(); c.translate(W / 2 + sh, 972); c.scale(1 + p * .25, 1); rrect(c, -62, 60, 124, 46, 22); fill_keep(c, "#f6c9a4"); stroke(c, INK, 7); c.move_to(-40, 84); c.line_to(40, 84); stroke(c, INK, 8); c.restore()
    rrect(c, 915, 850, 84, 620, 42); fill_keep(c, WHITE); stroke(c, INK, 10); h = 560 * (.15 + .85 * ease_in_out(prog(u, tu, 2.0))); rrect(c, 933, 1448 - h, 48, h, 24); fill(c, RED); text(c, "DRANG", 956, 1525, 48, WHITE, outline=INK, ow=10)
    ch(c, "BLOSS NICHT GÄHNEN!", 620, u, tu - .5, 70, bg=WHITE) if u < tg - .3 else ch(c, "DRANG WIRD GRÖSSER!", 620, u, tg - .3, 72, bg=RED, fg=WHITE)
    team(c, u, 0)


def cta(c, u, d, t):
    tj = rel("ja", "cta"); tn = rel("nein", "cta"); ts = rel("schick", "cta")
    if u < ts - .3:
        yawn_head(c, 290, 1150, 1.25 * (1 + .04 * math.sin(t * 8) * (u > tj)), t, max(yawn_k(t, 2.6), .5), "woman"); head_x = 790
        c.save(); c.translate(head_x, 1150); c.scale(1.25, 1.25); head(c, t, "man", "happy"); c.restore()
        ch(c, "HAST DU GEGÄHNT?", 640, u, 0.0, 80, bg=WHITE); ch(c, "JA", 1470, u, tj - .2, 110, bg=GREEN, x=290); ch(c, "NEIN", 1470, u, tn - .2, 110, bg=RED, fg=WHITE, x=790)
    else:
        n = 1 + int(8 * prog(u, ts, 1.8)); crowd(c, t, 880, n, s=.7); ch(c, "SCHICK'S WEITER + STECK SIE AN!", 640, u, ts - .2, 54)


FN = {"hook": (hook, MIDNIGHT), "teaser": (teaser, MELLOW), "test": (test, GREENY), "loop2": (loop2, ROSE), "luft": (luft, OXY), "gefuehl": (gefuehl, ROSE), "druck": (druck, SUNY), "cta": (cta, MIDNIGHT)}


def sfx_events():
    return TM.whooshes()[:5] + [(0.0, "slide_whistle"), (TM.at("hören", "teaser") - .2, "pop_1"), (TM.at("lesen", "teaser") - .2, "pop_2"), (TM.at("denken", "teaser") - .3, "pop_1"), (TM.at("stimmt", "luft") - .05, "buzzer_falsch"),
            (TM.at("rätsel", "gefuehl") - .1, "sparkle"), (TM.at("unterdrücken", "druck"), "riser"), (TM.at("ja", "cta") - .1, "pop_2")]


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "video_noaudio.mp4")
    render(TM.scene_list(FN), WORDS, KEYS, TM.end, out, xfade=0.2)
