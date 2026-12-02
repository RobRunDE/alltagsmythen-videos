"""Telegram-Meldung für jedes neu veröffentlichte Video (beide Kanäle).
Nutzung: python3 notify_posted.py <posts.json>
posts.json: Liste der gesendeten Buffer-Posts [{id, channelId, text, sentAt, durationMs, externalLink}].
Bereits gemeldete IDs stehen in plan/notified.json. Ein Post ohne TikTok-Link wird erst gemeldet,
wenn der Link da ist – spätestens 3 Stunden nach dem Senden auch ohne Link (dann Profil-Link).
Tokens nur aus der Umgebung: MYTHEN_TELEGRAM_BOT_TOKEN (stimmtdas_de) und TELEGRAM_BOT_TOKEN + TELEGRAM_CHAT_ID
(robrun_de; fehlen sie, geht die robrun-Meldung über den stimmtdas-Bot)."""
import json, os, sys, re, datetime, urllib.request, urllib.parse
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = json.load(open(os.path.join(ROOT, "pipeline", "config.json")))
STATE = os.path.join(ROOT, "plan", "notified.json")
CH = {"6b09e2268541f09ecbc72994": "stimmtdas_de", "6b055aae8541f09ecb873451": "robrun_de",
      "6b0dc4f38541f09ecbfa8459": "waswenn_de"}  # robrun-Projekt, Kanal seit 30.11. als waswenn_de


def berlin(dt):
    # Sommerzeit grob: letzter Sonntag März bis letzter Sonntag Oktober
    y = dt.year
    def last_sun(m): d = datetime.datetime(y, m, 31 if m in (3, 10) else 30, tzinfo=datetime.timezone.utc); return d - datetime.timedelta(days=(d.weekday() + 1) % 7)
    off = 2 if last_sun(3).replace(hour=1) <= dt < last_sun(10).replace(hour=1) else 1
    return dt.astimezone(datetime.timezone(datetime.timedelta(hours=off)))


def bot_for(kanal):
    mythen = (os.environ.get(CFG["telegram"]["token_env"], ""), str(CFG["telegram"]["chat_id"]))
    if kanal in ("robrun_de", "waswenn_de") and os.environ.get("TELEGRAM_BOT_TOKEN") and os.environ.get("TELEGRAM_CHAT_ID"):
        return os.environ["TELEGRAM_BOT_TOKEN"], os.environ["TELEGRAM_CHAT_ID"]
    return mythen


def send(token, chat, text):
    data = urllib.parse.urlencode({"chat_id": chat, "text": text, "disable_web_page_preview": "false"}).encode()
    return json.load(urllib.request.urlopen(f"https://api.telegram.org/bot{token}/sendMessage", data=data, timeout=60)).get("ok")


def title_of(text):
    t = re.sub(r"#\S+", "", (text or "").split("\n")[0])
    t = re.split(r"[\U0001F000-\U0001FFFF\u2600-\u27BF\u2B00-\u2BFF\u2300-\u23FF]", t)[0]  # bis zum ersten Emoji
    return re.sub(r"\s+", " ", t).strip() or "Neues Video"


def main(path):
    posts = json.load(open(path))
    try: done = json.load(open(STATE))
    except Exception: done = {}
    now = datetime.datetime.now(datetime.timezone.utc); sent_any = 0
    for p in sorted(posts, key=lambda x: x.get("sentAt") or ""):
        pid = p["id"]
        if pid in done or not p.get("sentAt"): continue
        kanal = CH.get(p.get("channelId"), p.get("channelId"))
        sent = datetime.datetime.fromisoformat(p["sentAt"].replace("Z", "+00:00"))
        link = p.get("externalLink")
        if not link and now - sent < datetime.timedelta(hours=3):
            print("warte auf Link:", pid); continue
        link = link or f"https://www.tiktok.com/@{kanal}"
        sek = round((p.get("durationMs") or 0) / 1000)
        dauer = f"{sek // 60}:{sek % 60:02d} min" if sek >= 60 else f"{sek} s"
        text = (f"✅ Neues Video online · @{kanal}\n\n🎬 {title_of(p.get('text'))}\n"
                f"⏱ {dauer} · 🕒 {berlin(sent).strftime('%d.%m. %H:%M')} Uhr\n🔗 {link}")
        token, chat = bot_for(kanal)
        if not token: print("kein Token für", kanal); continue
        if send(token, chat, text):
            done[pid] = {"kanal": kanal, "gemeldet": now.isoformat(timespec="seconds"), "link": link}; sent_any += 1
            print("gemeldet:", kanal, title_of(p.get("text")))
    json.dump(done, open(STATE, "w"), indent=1, ensure_ascii=False)
    print(f"{sent_any} neue Meldung(en)")


if __name__ == "__main__":
    main(sys.argv[1])
