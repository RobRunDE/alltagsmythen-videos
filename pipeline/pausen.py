"""Lange Sprechpausen kürzen (vor tts_connector.py): Stille > MAX wird auf KEEP gekürzt, Wortzeiten wandern mit.
Nutzung: python3 pipeline/pausen.py vo_raw.mp3 words.json  (überschreibt beide; nur einmal pro Aufnahme ausführen)"""
import json, re, subprocess, sys, os
audio, wj = sys.argv[1:3]; MAX, KEEP = 0.45, 0.32
log = subprocess.run(["ffmpeg", "-i", audio, "-af", "silencedetect=noise=-38dB:d=%s" % MAX, "-f", "null", "-"], capture_output=True, text=True).stderr
st = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", log)]; en = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", log)]
cuts = [(a + KEEP / 2, b - KEEP / 2) for a, b in zip(st, en) if b - a > MAX and a > 0.05]  # Schnitt mitten in der Stille
if not cuts: print("keine langen Pausen"); raise SystemExit
def new(t): return t - sum(min(t, b) - a for a, b in cuts if t > a)
expr = "+".join(f"between(t,{a:.3f},{b:.3f})" for a, b in cuts)
tmp = audio + ".tmp.mp3"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", audio, "-af", f"asetnsamples=n=64,aselect='not({expr})',asetpts=N/SR/TB", "-b:a", "192k", tmp], check=True); os.replace(tmp, audio)
D = json.load(open(wj)); L = D["words"] if isinstance(D, dict) else D
for w in L: w["start"], w["end"] = new(float(w["start"])), new(float(w["end"]))
json.dump(D, open(wj, "w"), ensure_ascii=False)
print(f"{len(cuts)} Pausen gekürzt, -{sum(b - a for a, b in cuts):.1f}s")
