"""Ersatzweg, wenn ELEVENLABS_API_KEY fehlt (Betreiber, 08.12.2026): Vertonung über den ElevenLabs-Connector
(creative_generate_speech, Stimme Jonas GpMEuRGYD0oLjmn4ptQZ, eleven_v3) + Wortzeiten per creative_transcribe_audio.
Nutzung: python3 pipeline/tts_connector.py videos/NNN-slug <audio.mp3> <words.json>
Schreibt vo.mp3 + timing.json (gleiches Format wie tts.py) und beschleunigt wie tts.py (TEMPO bzw. "tempo")."""
import json, os, re, shutil, subprocess, sys
folder, audio, wj = sys.argv[1:4]
s = json.load(open(os.path.join(folder, "script.json")))
W = json.load(open(wj)); W = W.get("words", W) if isinstance(W, dict) else W
words = [{"w": w["text"], "t0": float(w["start"]), "t1": float(w["end"])} for w in W
         if w.get("type", "word") == "word" and not re.fullmatch(r"\[[^\]]*\]", w["text"])]
exp = [x for sg in s["segments"] for x in re.sub(r"\[[^\]]*\]", "", sg["text"]).split()]
norm = lambda x: re.sub(r"[^\wäöüß]", "", x.lower())
same = lambda a, b: norm(a) == norm(b) or bool(re.search(r"\d", a))  # Scribe schreibt Zahlen oft als Ziffern
if len(words) != len(exp) or any(not same(a["w"], b) for a, b in zip(words, exp)):
    for a, b in zip(words, exp):
        if not same(a["w"], b): print("Abweichung:", a["w"], "≠", b); break
    raise SystemExit(f"Transkript passt nicht zum Skript ({len(words)} vs {len(exp)} Wörter)")
for a, b in zip(words, exp): a["w"] = b  # Schreibweise aus dem Skript
i, segs = 0, []
for sg in s["segments"]:
    n = len(re.sub(r"\[[^\]]*\]", "", sg["text"]).split())
    segs.append({"scene": sg["scene"], "t0": words[i]["t0"], "t1": words[i + n - 1]["t1"]}); i += n
shutil.copy(audio, os.path.join(folder, "vo.mp3"))
json.dump({"words": words, "segments": segs}, open(os.path.join(folder, "timing.json"), "w"), ensure_ascii=False, indent=0)
print(f"{len(words)} Wörter, {words[-1]['t1']:.1f}s")
f = float(s.get("tempo", 1.12))
if abs(f - 1) > 0.005:
    subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "tempo.py"), folder, str(f)], check=True)
