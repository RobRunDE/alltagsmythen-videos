"""Telegram-Freigabe für @stimmtdas_de.
  python3 telegram.py send <videoordner>   – Video mit ✅/❌/✏️ schicken, approvals.json -> pending
  python3 telegram.py poll                  – neue Klicks/Nachrichten holen, approvals.json aktualisieren, JSON der Ereignisse ausgeben
  python3 telegram.py msg "<text>"          – Textnachricht senden
Token aus Umgebungsvariable MYTHEN_TELEGRAM_BOT_TOKEN (nie ausgeben)."""
import json, os, sys, subprocess, urllib.request, urllib.parse
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CFG = json.load(open(os.path.join(ROOT, "pipeline", "config.json")))
TOKEN = os.environ.get(CFG["telegram"]["token_env"], "")
CHAT = CFG["telegram"]["chat_id"]
API = f"https://api.telegram.org/bot{TOKEN}/"
APPR = os.path.join(ROOT, "plan", "approvals.json"); STATE = os.path.join(ROOT, "plan", "telegram_state.json")
def jload(p, d):
    try: return json.load(open(p))
    except Exception: return d
def jsave(p, o): json.dump(o, open(p, "w"), indent=1, ensure_ascii=False)
def call(method, **params):
    data = urllib.parse.urlencode({k: (json.dumps(v) if isinstance(v, (dict, list)) else v) for k, v in params.items()}).encode()
    return json.load(urllib.request.urlopen(API + method, data=data, timeout=60))
def msg(text, **kw): return call("sendMessage", chat_id=CHAT, text=text, **kw)
def send(folder):
    meta = json.load(open(os.path.join(folder, "meta.json"))); vid = meta["id"]
    kb = {"inline_keyboard": [[{"text": "✅ Freigeben", "callback_data": f"ok:{vid}"}, {"text": "❌ Verwerfen", "callback_data": f"no:{vid}"},
                               {"text": "✏️ Ändern", "callback_data": f"edit:{vid}"}]]}
    cap = f"🎬 {vid} – {meta['title']}\n📅 {meta['date']} {meta['time']} Uhr\n\n{meta['caption']}"
    r = subprocess.run(["curl", "-s", "-F", f"chat_id={CHAT}", "-F", f"caption={cap[:1000]}", "-F", f"reply_markup={json.dumps(kb)}",
                        "-F", "supports_streaming=true", "-F", f"video=@{os.path.join(folder, 'video.mp4')}", API + "sendVideo"],
                       capture_output=True, text=True)
    ok = json.loads(r.stdout).get("ok")
    a = jload(APPR, {}); a[vid] = {"status": "pending", "date": meta["date"], "time": meta["time"], "folder": os.path.relpath(folder, ROOT)}
    jsave(APPR, a); print("gesendet" if ok else "FEHLER", vid)
def poll():
    st = jload(STATE, {"offset": 0, "awaiting_edit": None}); a = jload(APPR, {})
    upd = call("getUpdates", offset=st["offset"], timeout=0).get("result", [])
    events = []
    for u in upd:
        st["offset"] = u["update_id"] + 1
        if "callback_query" in u:
            q = u["callback_query"]; act, vid = q["data"].split(":", 1)
            try: call("answerCallbackQuery", callback_query_id=q["id"], text={"ok": "Freigegeben ✅", "no": "Verworfen ❌", "edit": "Schreib mir, was ich ändern soll ✏️"}[act])
            except Exception: pass  # alte Klicks (>15 min) lassen sich nicht mehr beantworten
            if vid in a:
                if act == "ok": a[vid]["status"] = "approved"
                elif act == "no": a[vid]["status"] = "rejected"
                else: a[vid]["status"] = "edit_requested"; st["awaiting_edit"] = vid
            events.append({"type": act, "video": vid})
            if act == "edit": msg(f"✏️ Was soll ich bei {vid} ändern? Schreib es einfach als Nachricht.")
        elif "message" in u and u["message"].get("text"):
            t = u["message"]["text"]
            if t.startswith("/"): events.append({"type": "command", "text": t}); continue
            vid = st.get("awaiting_edit")
            if vid: a.setdefault(vid, {})["edit_text"] = t; st["awaiting_edit"] = None
            events.append({"type": "edit_text" if vid else "feedback", "video": vid, "text": t})
    jsave(STATE, st); jsave(APPR, a); print(json.dumps(events, ensure_ascii=False))
if __name__ == "__main__":
    {"send": lambda: send(sys.argv[2]), "poll": poll, "msg": lambda: print(msg(sys.argv[2]).get("ok"))}[sys.argv[1]]()
