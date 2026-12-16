import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from anim import *
from sceneutil import Timing, bump
from body import person
from objects import big_x
from props import clock, zigzag
from props2 import virus
from props4 import sound_waves, volume_meter
from props8 import LIME, GUT, big_stomach, growl, cleaner, gut_wave, bagpipe, pizza, apple

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; rel = TM.rel; END = TM.end


def title(c, u, l1, l2, s1=100, s2=100, y=620, col2=YEL):
    sc = 0.94 + 0.06 * ease_out(u / 0.4)
    c.save(); c.translate(W / 2, y); c.scale(sc, sc)
    text(c, l1, 0, -58, s1, WHITE, outline=INK, ow=18); text(c, l2, 0, 58, s2, col2, outline=INK, ow=18); c.restore()


def ch(c, s, y, u, start, size=56, bg=YEL, fg=INK, icon=None, x=W / 2):
    if u > start: chip(c, s, x, y, size, bg=bg, fg=fg, icon=icon, scale=pop(u, start))


KEYS = {"MAGEN", "KNURRT", "BÄR", "GEPUTZT", "PUTZKOLONNE", "ZWEI", "STUNDEN", "WELLEN", "ESSENSRESTE", "SCHLEIM", "BAKTERIEN", "LUFT", "FLÜSSIGKEIT",
        "GLUCKERT", "WARUM", "LAUT", "VOLL", "LEER", "DUDELSACK", "DÜNNDARM", "HUNGER", "DENKEN", "SNACK", "PAUSE", "BAUCHSCHMERZEN", "SCHULE", "ARBEIT"}
TEAL = ("#63d0c0", "#0f4a52"); SUNNY = ("#ffc46b", "#a8431f"); BERRY = ("#c77be0", "#3b1559")


def team(c, u, start):
    ch(c, "SCHULE ODER ARBEIT? WO WAR'S PEINLICH?", 470, u, start, 40, bg=WHITE)


def belly(c, x, y, s, t, hi=1.0, mood="worried", shake=1.0, gut=0.0, kind="man"):
    person(c, x + 5 * shake * math.sin(t * 46), y, s, t, kind=kind, mood=mood, xray=1, organ_kw={"stomach_hi": hi * (0.6 + 0.4 * math.sin(t * 9)), "gut_hi": gut * (0.6 + 0.4 * math.sin(t * 9))})


def hook(c, u, d, t):
    tk = rel("knurrt", "hook"); tp = rel("peinlich", "hook"); tg = rel("geputzt", "hook")
    if u < tg - 0.9:
        person(c, W / 2 + 4 * math.sin(t * 46), 1470, 0.98, t + 1, kind="man", mood="shock" if u > tk else "worried", shirt=("#ffb03a", "#d8661a"))
        sound_waves(c, 700, 1430, t, r0=60, r1=330, n=4, ang=-0.2, w=12); sound_waves(c, 380, 1430, t, r0=60, r1=330, n=4, ang=math.pi + 0.2, w=12)
        growl(c, W / 2, 1520, 1.15 + 0.1 * math.sin(t * 8), t)
        ch(c, "PEINLICH?", 1280, u, tp - 0.1, 76, bg=RED, fg=WHITE)
    else:
        k = pop(u, tg - 0.9); big_stomach(c, W / 2, 1200, 0.85 * k + 0.01, t, mood="happy")
        for j, x in enumerate((220, 540, 860)): cleaner(c, x, 1730, 1.0 * k + 0.01, t + j * 0.3)
        ch(c, "HIER WIRD GEPUTZT!", 820, u, tg - 0.2, 70)
    title(c, u, "WARUM KNURRT", "DER MAGEN?", 104, 130)


def teaser(c, u, d, t):
    tp = rel("putzkolonne", "teaser"); tl = rel("länger", "teaser")
    belly(c, W / 2, 1380, 0.95, t, hi=0.6, mood="happy", shake=0)
    for j in range(3):
        k = ease_out(prog(u, tp - 0.7 + 0.18 * j, 0.6)); x = (190, 540, 890)[j]
        cleaner(c, x + (1 - k) * (-500 if j < 2 else 500), 1660, 1.15, t + j * 0.35)
    if u < tl - 0.4: ch(c, "DEINE PUTZKOLONNE", 620, u, tp - 0.3, 72)
    else:
        ch(c, "LÄNGER NICHTS GEGESSEN?", 600, u, tl - 0.4, 62, bg=WHITE); ch(c, "DANN GEHT'S LOS!", 705, u, tl + 0.5, 66, bg=GREEN)


def welle(c, u, d, t):
    tw = rel("wellen", "welle"); ts = rel("schieben", "welle"); te = rel("essensreste", "welle"); tl = rel("schleim", "welle"); tb = rel("bakterien", "welle")
    if u < tw - 1.2:
        clock(c, W / 2, 1120, 270, t, label="2", sweep=ease_in_out(prog(u, 0.2, 1.6)), unit="STUNDEN", scale=pop(u, 0.0))
        ch(c, "NACH DEM ESSEN", 620, u, rel("nach", "welle") - 0.2, 70, bg=WHITE)
        return
    f, ph = gut_wave(c, 1130, t, junk=1, r=190)
    cleaner(c, 180 + 300 * ((u * 0.33) % 2 if (u * 0.33) % 2 < 1 else 2 - (u * 0.33) % 2), 1290, 1.15, t)
    if u < ts - 0.2: ch(c, "MUSKELWELLEN", 620, u, tw - 0.4, 78)
    else: ch(c, "WEG DAMIT!", 620, u, ts - 0.1, 84, bg=GREEN)
    ch(c, "ESSENSRESTE", 800, u, te - 0.1, 52, bg="#e2a24b", x=270); ch(c, "SCHLEIM", 800, u, tl - 0.1, 52, bg="#c8e86b", x=720); ch(c, "BAKTERIEN", 1470, u, tb - 0.35, 62, bg="#9b7be8", fg=WHITE)
    if u > tb - 0.35: virus(c, 200, 1500, 70 * pop(u, tb - 0.35), t); virus(c, 880, 1500, 70 * pop(u, tb), t + 1)


def luft(c, u, d, t):
    tl = rel("luft", "luft"); tf = rel("flüssigkeit", "luft"); tg = rel("gluckert", "luft")
    gut_wave(c, 1100, t, amp=1.35, r=230, junk=0, air=1, speed=300)
    ch(c, "LUFT", 760, u, tl - 0.1, 70, bg=WHITE, x=290); ch(c, "+ FLÜSSIGKEIT", 760, u, tf - 0.1, 70, bg="#6cc7f5", x=700)
    if u > tg - 0.35: growl(c, W / 2, 1500, 0.92 * pop(u, tg - 0.35), t, "BLUBB!")
    ch(c, "UND DAS HÖRST DU", 620, u, 0.1, 60)


def loop2(c, u, d, t):
    volume_meter(c, W / 2, 1290, 1.6, 0.75 + 0.25 * math.sin(t * 9), label="LAUT")
    title(c, u, "ABER WARUM", "SO LAUT?", 116, 150, y=720)


def note(c, x, y, a):
    c.save(); c.translate(x, y); c.rotate(-0.3); c.scale(1, 0.75); c.arc(0, 0, 24, 0, 2 * math.pi); c.restore(); fill(c, (1, 1, 1, a))
    c.move_to(x + 20, y - 4); c.line_to(x + 20, y - 92); c.line_to(x + 52, y - 66); stroke(c, (1, 1, 1, a), 9)


def laut(c, u, d, t):
    tv = rel("voll", "laut"); tl = rel("leer", "laut"); td = rel("dudelsack", "laut")
    if u < tl - 0.7:
        big_stomach(c, W / 2, 1060, 1.0, t, full=ease_out(prog(u, 0.0, tv + 0.3)), mood="happy")
        ch(c, "VOLL = LEISE", 640, u, tv - 0.2, 80, bg=GREEN); volume_meter(c, W / 2, 1600, 0.9, 0.15, label="LEISE")
    elif u < td - 0.5:
        big_stomach(c, W / 2, 1060, 1.0, t, mood="shock", shake=1); sound_waves(c, 760, 1060, t, r0=120, r1=400, n=4, ang=0, w=12)
        sound_waves(c, 330, 1060, t, r0=120, r1=400, n=4, ang=math.pi, w=12)
        ch(c, "LEER = LAUT", 640, u, tl - 0.3, 80, bg=RED, fg=WHITE); volume_meter(c, W / 2, 1600, 0.9, 1, label="LAUT")
    else:
        k = pop(u, td - 0.5); bagpipe(c, W / 2, 1200, 1.25 * k + 0.01, t)
        for j in range(5):
            ph = (t * 0.6 + j / 5) % 1; note(c, 130 + j * 205, 1000 - ph * 220, 1 - ph)
        ch(c, "WIE EIN DUDELSACK", 620, u, td - 0.4, 72)


def darm(c, u, d, t):
    to = rel("magen", "darm"); tu = rel("dünndarm", "darm"); th = rel("heißt", "darm"); tm = rel("manchmal", "darm"); td = rel("denken", "darm")
    if u < th - 0.5:
        z = ease_in_out(prog(u, tu - 0.5, 0.6)); belly(c, W / 2, 1350, 0.94, t, hi=1 - z, gut=z * 1.6, mood="shock", shake=0.6)
        if u > to - 0.2 and u < tu - 0.4: big_x(c, W / 2 + 99, 1364, 120, a=clamp((u - to + 0.2) * 5))
        ch(c, "OFT IST ES GAR NICHT DER MAGEN", 600, u, 0.2, 52, bg=WHITE) if u < tu - 0.3 else ch(c, "SONDERN DER DÜNNDARM!", 600, u, tu - 0.3, 66)
        if u > tu:
            c.save(); c.translate(W / 2, 1616); c.scale(1, 0.72); c.arc(0, 0, 215 + 8 * math.sin(t * 8), 0, 2 * math.pi); c.restore(); stroke(c, YEL, 12); growl(c, W / 2, 1180, 0.8, t)
    elif u < tm - 0.2:
        big_stomach(c, W / 2, 1160, 1.15, t, full=0.8, mood="shock", shake=1); ch(c, "KNURREN ≠ IMMER HUNGER", 620, u, 0, 60, bg=WHITE)
        ch(c, "GEHT AUCH MIT VOLLEM BAUCH", 1560, u, th + 0.1, 52)
    else:
        person(c, W / 2, 1660, 0.86, t, kind="woman", mood="happy", look=(0.4, -1), shirt=("#ff7fa6", "#c2336a"))
        k = pop(u, rel("nur", "darm") - 0.2)
        if k > 0.01:
            for r, x, y in ((16, 690, 1050), (26, 735, 995)): c.arc(x, y, r * min(k, 1), 0, 2 * math.pi); fill(c, WHITE)
            c.save(); c.translate(810, 845); c.scale(1.15 * k, 0.95 * k); c.arc(0, 0, 150, 0, 2 * math.pi); c.restore(); fill(c, WHITE); pizza(c, 810, 850, 0.5 * k, t, 0.15 * math.sin(t * 3))
        ch(c, "NUR DRAN DENKEN REICHT", 600, u, td - 0.9, 58); 
    team(c, u, 1.0)


def snack(c, u, d, t):
    ts = rel("snack", "snack"); tp = rel("pause", "snack"); tb = rel("bauchschmerzen", "snack")
    if u < rel("dann", "snack") - 0.1:
        apple(c, W / 2, 1150, 1.5 * pop(u, 0.1) + 0.01, bite=1 if u > ts - 0.05 else 0.0); ch(c, "EIN KLEINER SNACK", 640, u, ts - 1.2, 74, bg=GREEN, icon=icon_check)
    elif u < tb - 0.5:
        big_stomach(c, W / 2, 1050, 0.95, t, full=0.3, mood="sleepy")
        for j, x in enumerate((230, 540, 850)): cleaner(c, x, 1620, 1.15, t + j, sleep=True); text(c, "Z", x + 70, 1330 - 40 * ((t * 0.7 + j * 0.3) % 1), 60, WHITE, outline=INK, ow=10)
        ch(c, "PUTZKOLONNE MACHT PAUSE", 620, u, tp - 0.9, 58)
    else:
        person(c, W / 2, 1490, 0.98, t, kind="man", mood="worried", shirt=("#5aa0e8", "#2a5fa8")); zigzag(c, 640, 1510, 1.6 + 0.2 * math.sin(t * 12), 1, RED); zigzag(c, 440, 1540, 1.3 + 0.2 * math.sin(t * 12 + 1), 1, RED)
        ch(c, "MIT BAUCHSCHMERZEN?", 600, u, tb - 0.4, 62, bg=RED, fg=WHITE, icon=icon_warn); ch(c, "LIEBER ABKLÄREN LASSEN", 705, u, rel("lass", "snack") - 0.2, 58, bg=WHITE)
    if u < tb - 0.5: team(c, u, 0.3)


def cta(c, u, d, t):
    ts = rel("schule", "cta"); ta = rel("arbeit", "cta")
    ch(c, "WO WAR'S AM PEINLICHSTEN?", 620, u, 0.0, 62, bg=WHITE)
    for x, kind, sh, st in ((290, "kid", ("#5aa0e8", "#2a5fa8"), ts), (790, "man", ("#8a93a8", "#454e66"), ta)):
        person(c, x, 1500, 0.62 * (1 + 0.05 * math.sin(t * 8) * (u > st)), t, kind=kind, mood="shock" if u > st else "worried", shirt=sh)
        growl(c, x, 1500, 0.62, t + x)
    ch(c, "SCHULE", 900, u, ts - 0.3, 78, bg="#6cc7f5", x=290); ch(c, "ARBEIT", 900, u, ta - 0.3, 78, x=790)


FN = {"hook": (hook, LIME), "teaser": (teaser, TEAL), "welle": (welle, GUT), "luft": (luft, NAVY), "loop2": (loop2, BERRY), "laut": (laut, SUNNY),
      "darm": (darm, NAVY), "snack": (snack, TEAL), "cta": (cta, LIME)}


def sfx_events():
    return TM.whooshes()[:5] + [(0.05, "stomach_growl"), (TM.at("geputzt", "hook") - 0.8, "sparkle"), (TM.at("wellen", "welle") - 0.3, "pop_1"), (TM.at("durchgequetscht", "luft"), "bubbles"),
            (TM.at("dudelsack", "laut") - 0.4, "boing"), (TM.at("dünndarm", "darm"), "stomach_growl"), (TM.at("snack", "snack") - 0.1, "ding_richtig"), (TM.at("schule", "cta") - 0.2, "pop_2")]


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "video_noaudio.mp4")
    render(TM.scene_list(FN), WORDS, KEYS, TM.end, out, xfade=0.2)
