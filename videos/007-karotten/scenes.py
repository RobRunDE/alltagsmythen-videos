import sys, os, math
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "pipeline"))
from anim import *
from body import person
from objects import carrot, night_sky, night_fighter, radar_screen, eye, big_x, NIGHT, CARROT, FOREST
from sceneutil import Timing, bump

HERE = os.path.dirname(os.path.abspath(__file__))
TM = Timing(HERE); WORDS = TM.words; rel = TM.rel; END = TM.end
KEYS = {"STIMMT", "KAROTTEN", "DUNKELN", "BESSER", "GEHEIMNIS", "WELTKRIEG", "NACHTJÄGER", "BOMBER", "RADAR",
        "OFFIZIELL", "PILOTEN", "VITAMIN", "A", "SCHLECHT", "GENUG", "NACHTSICHT", "JEIN", "GESUND", "SUPERKRAFT", "SCHREIB'S"}
ORANGE_J = "#ff9f1a"
SEPIA = ("#7a6440", "#1f170b"); RADAR_BG = ("#1d4a3a", "#03140d")


def hook(c, u, d, t):
    night_sky(c, t, moon=(930, 790), moon_r=55)
    sc = 0.95 + 0.05 * ease_out(u / 0.4)
    c.save(); c.translate(W / 2, 590); c.scale(sc, sc)
    text(c, "KAROTTEN =", 0, -55, 100, ORANGE_J, outline=INK, ow=18)
    text(c, "NACHTSICHT?", 0, 55, 104, WHITE, outline=INK, ow=18)
    c.restore()
    td = rel("dunkeln", "hook")
    g = prog(u, td - 0.2, 0.5)
    eye(c, 540, 1000, 0.95, t, open_=1.0, pupil=0.45 + 0.25 * g, glow=g * (0.7 + 0.3 * math.sin(t * 5)), look=(0.3 * math.sin(t), 0))
    for i, (x, a) in enumerate(((300, -0.35), (540, 0.0), (780, 0.35))):
        s = pop(u, rel("karotten", "hook") - 0.2 + i * 0.12)
        carrot(c, x, 1480 + 10 * math.sin(t * 3 + i), 0.9 * s + 0.001, ang=a, t=t, face="cool" if i == 1 else "happy")


def krieg(c, u, d, t):
    # alter Film-Look
    rnd = (int(t * 12) * 7919) % 97
    for k in range(5):
        x = (rnd * (k + 3) * 37) % W
        c.move_to(x, 0); c.line_to(x + 6, H); c.set_line_width(2); c.set_source_rgba(1, 1, .9, .12); c.stroke()
    night_sky(c, t, seed=3, n=40, moon=(820, 760), moon_r=70)
    for i in range(3):
        night_fighter(c, -300 + ((u * 220 + i * 420) % 1700), 1150 + i * 170, 0.45, ang=0.0, col=("#6a7280", "#3a414c"), t=t)
    chip(c, "2. WELTKRIEG", W / 2, 640, 70, bg=WHITE, scale=pop(u, rel("zweiten", "krieg") - 0.2))
    stamp(c, "GEHEIM", 540, 1650, u, rel("geheimnis", "krieg"), col=RED, size=120, ang=-8)


def radar(c, u, d, t):
    tn, tb, tr = rel("nachtjäger", "radar"), rel("bomber", "radar"), rel("radar", "radar")
    rs = pop(u, rel("wahre", "radar") - 0.2)
    night_fighter(c, 260 + u * 70, 920 - 20 * math.sin(t), 0.75 * pop(u, tn - 0.3) + 0.001, ang=-0.12, t=t)
    chip(c, "BRITISCHE NACHTJÄGER", W / 2, 620, 52, bg=WHITE, scale=pop(u, tn - 0.15))
    if u > tb - 0.2:
        for i in range(3):
            a = pop(u, tb - 0.1 + i * 0.15)
            if a > 0.01:
                c.save(); c.translate(720 + i * 110, 820 + i * 60); c.scale(a, a)
                c.arc(0, 0, 32, 0, 2 * math.pi); fill(c, (1, .6, .2, .9)); sparkle(c, 0, 0, 40, WHITE)
                c.restore()
    radar_screen(c, 540, 1460, 210, t, scale=rs)
    if rs > 0.01:
        chip(c, "WAHRER GRUND: NEUES RADAR", W / 2, 1780, 48, bg=GREEN, scale=pop(u, tr - 0.15))


def tarnung(c, u, d, t):
    to, tp, tk = rel("offiziell", "tarnung"), rel("piloten", "tarnung"), rel("karotten", "tarnung")
    s = pop(u, to - 0.1)
    if s > 0.01:  # Plakat
        c.save(); c.translate(540, 1180); c.rotate(-0.03); c.scale(s, s)
        rrect(c, -380, -520 + 14, 760, 1040, 24); fill(c, (0, 0, 0, .35))
        rrect(c, -380, -520, 760, 1040, 24); fill(c, "#f4e6c4")
        rrect(c, -340, -480, 680, 160, 16); fill(c, "#b8322a")
        text(c, "OFFIZIELL:", 0, -400, 76, "#f4e6c4")
        c.restore()
    if s > 0.5:
        person(c, 390, 1150, 0.32, t, kind="man", mood="happy", shirt=("#5d6b4a", "#3a4530"), mouth=0.4 * abs(math.sin(t * 8)) * (u > tk - 0.2))
        night_fighter(c, 720, 920, 0.3, ang=-0.3, col=("#6a7280", "#3a414c"), lights=False, t=t)
        for i in range(3):
            ss = pop(u, tk - 0.2 + i * 0.1)
            carrot(c, 620 + i * 95, 1360 - (i % 2) * 40, 0.55 * ss + 0.001, ang=0.2 * (i - 1), t=t, face="happy" if i == 1 else None)
        c.save(); c.translate(540, 1180); c.rotate(-0.03)
        text(c, "PILOTEN ESSEN", 0, 330, 58, "#3a2a10")
        text(c, "VIELE KAROTTEN!", 0, 410, 66, "#b8322a")
        c.restore()


def wahr(c, u, d, t):
    tv, to, ts = rel("vitamin", "wahr"), rel("ohne", "wahr"), rel("schlecht", "wahr")
    dark = ease_in_out(prog(u, to - 0.1, 0.6))
    carrot(c, 230, 1130, 0.85 * pop(u, 0.0) + 0.001, ang=-0.2, t=t, face="happy")
    a = prog(u, tv - 0.2, 0.4)
    if a > 0:
        c.move_to(360, 1130); c.line_to(360 + 160 * a, 1130); c.set_line_cap(cairo.LINE_CAP_ROUND); stroke(c, WHITE, 14)
        if a >= 1:
            c.move_to(500, 1100); c.line_to(530, 1130); c.line_to(500, 1160); stroke(c, WHITE, 14)
    eye(c, 790, 1130, 0.75, t, open_=1.0 - 0.35 * dark, pupil=0.4 + 0.3 * dark, glow=0)
    if dark > 0:
        c.rectangle(0, 0, W, H); fill(c, (0.02, 0.03, 0.08, 0.55 * dark))
    chip(c, "VITAMIN A", W / 2, 700, 72, bg=GREEN, icon=icon_check, scale=pop(u, tv - 0.15))
    chip(c, "OHNE: NACHTBLINDHEIT", W / 2, 1640, 54, bg=RED, fg=WHITE, icon=icon_warn, scale=pop(u, ts - 0.2))


def aber(c, u, d, t):
    tg, te, tn = rel("genug", "aber"), rel("extra", "aber"), rel("nachtsicht", "aber")
    person(c, 380, 1350, 0.62, t, kind="man", mood="happy" if u < tn - 0.2 else "worried", shirt=("#3b82f6", "#1e4fa8"))
    chip(c, "GENUG VITAMIN A", 380, 640, 50, bg=GREEN, icon=icon_check, scale=pop(u, tg - 0.15))
    for i in range(7):
        st = te - 0.2 + i * 0.09
        if u > st:
            fy = min(1, (u - st) / 0.5)
            y = -200 + (1420 - (i % 3) * 70 + 200) * ease_out(fy)
            carrot(c, 700 + (i % 3) * 120 - (i // 3) * 40, y, 0.5, ang=0.4 * ((i % 3) - 1), t=t)
    chip(c, "+ EXTRA KAROTTEN", 800, 860, 46, bg=WHITE, scale=pop(u, te - 0.15))
    s = pop(u, tn - 0.15)
    if s > 0.01:
        chip(c, "KEINE NACHTSICHT", W / 2, 1760, 60, bg=RED, fg=WHITE, icon=icon_x, scale=s)


def urteil(c, u, d, t):
    s = pop(u, 0.0)
    if s > 0.01:
        c.save(); c.translate(540, 680); c.scale(s, s)
        rrect(c, -420, -130 + 12, 840, 260, 40); fill(c, (0, 0, 0, .3))
        rrect(c, -420, -130, 840, 260, 40); fill(c, WHITE)
        text(c, "Karotten =", 0, -40, 64, INK); text(c, "Nachtsicht?", 0, 46, 64, INK)
        c.restore()
    stamp(c, "JEIN", 540, 960, u, rel("jein", "urteil") - 0.05, col=ORANGE_J, size=170)
    chip(c, "GESUND: JA", 300, 1250, 52, bg=GREEN, icon=icon_check, scale=pop(u, rel("gesund", "urteil") - 0.1))
    chip(c, "SUPERKRAFT: NEIN", 720, 1360, 52, bg=WHITE, icon=icon_x, scale=pop(u, rel("superkraft", "urteil") - 0.1))
    carrot(c, 200 + 0 * u, 1600, 0.7, ang=-0.2 + 0.1 * math.sin(t * 2), t=t, face="wink")
    tsc = rel("schreib's", "urteil")
    pulse = 1 + 0.05 * math.sin(max(0, u - tsc) * 7)
    chip(c, "HÄTTEST DU'S GEWUSST?", 640, 1620, 46, scale=pop(u, rel("hättest", "urteil") - 0.1))
    chip(c, "SCHREIB'S IN DIE KOMMENTARE", 600, 1760, 42, bg=WHITE, scale=pop(u, tsc - 0.1) * pulse)


FN = {"hook": (hook, NIGHT), "krieg": (krieg, SEPIA), "radar": (radar, RADAR_BG), "tarnung": (tarnung, CARROT),
      "wahr": (wahr, FOREST), "aber": (aber, PLUM), "urteil": (urteil, NIGHT)}


def sfx_events():
    ev = TM.whooshes()
    ev += [(TM.at("dunkeln", "hook") - 0.2, "sparkle"), (TM.at("geheimnis", "krieg") + 0.1, "stempel"),
           (TM.at("bomber", "radar") - 0.1, "impact"), (TM.at("radar", "radar") - 0.2, "zap"),
           (TM.at("offiziell", "tarnung") - 0.1, "page_flip"), (TM.at("vitamin", "wahr") - 0.1, "ding_richtig"),
           (TM.at("extra", "aber") - 0.1, "boing"), (TM.at("nachtsicht", "aber") - 0.1, "fail_trombone"),
           (TM.at("jein", "urteil") + 0.15, "stempel")]
    return ev


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "video_noaudio.mp4")
    render(TM.scene_list(FN), WORDS, KEYS, TM.end, out, xfade=0.2)
