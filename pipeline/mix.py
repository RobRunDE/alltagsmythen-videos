"""Mischt Stimme + Musik (geduckt) + synthetische SFX, normalisiert auf -14 LUFS.
Nutzung: python3 mix.py <videoordner> <ausgabe.mp4>  (erwartet video_noaudio.mp4, vo.mp3, optional music.mp3, scenes.py)"""
import sys, os, subprocess, wave, importlib.util, numpy as np
folder, out = sys.argv[1], sys.argv[2]
spec = importlib.util.spec_from_file_location("scenes", os.path.join(folder, "scenes.py")); S = importlib.util.module_from_spec(spec); spec.loader.exec_module(S)
sr = 44100; D = S.END; bus = np.zeros(int(sr * (D + 1))); rng = np.random.default_rng(1)
def add(sig, t, g):
    i = int(max(0, t) * sr); j = min(len(bus), i + len(sig)); bus[i:j] += sig[:j - i] * g
def pop():
    n = int(sr * .09); tt = np.arange(n) / sr; return np.sin(2 * np.pi * np.cumsum(np.linspace(900, 350, n)) / sr) * np.exp(-tt * 45)
def whoosh():
    n = int(sr * .45); x = np.convolve(rng.standard_normal(n), np.ones(30) / 30, "same"); return x * np.sin(np.linspace(0, np.pi, n)) ** 2 * .9
def thump():
    n = int(sr * .4); tt = np.arange(n) / sr
    return np.sin(2 * np.pi * np.cumsum(np.linspace(140, 45, n)) / sr) * np.exp(-tt * 9) + rng.standard_normal(n) * np.exp(-tt * 40) * .3
for t, k in S.sfx_events(): add({"pop": pop, "whoosh": whoosh, "thump": thump}[k](), t, {"pop": .35, "whoosh": .25, "thump": .9}[k])
sfx = os.path.join(folder, "sfx.wav"); w = wave.open(sfx, "w"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
w.writeframes((np.clip(bus, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
music = os.path.join(folder, "music.mp3"); has_m = os.path.exists(music)
ins = ["-i", os.path.join(folder, "video_noaudio.mp4"), "-i", os.path.join(folder, "vo.mp3"), "-i", sfx] + (["-stream_loop", "-1", "-i", music] if has_m else [])
st = "aresample=44100,aformat=channel_layouts=stereo"
fc = f"[1:a]{st},apad,asplit[vo][vk];[2:a]{st}[sf];"
if has_m:
    fc += f"[3:a]{st},volume=0.18,afade=t=out:st={D-1.5:.2f}:d=1.5[mu];[mu][vk]sidechaincompress=threshold=0.05:ratio=4:attack=20:release=300[duck];[vo][duck][sf]amix=inputs=3"
else:
    fc += "[vk]anullsink;[vo][sf]amix=inputs=2"
fc += f":duration=longest:normalize=0,atrim=0:{D:.3f},loudnorm=I=-14:TP=-1.5:LRA=11[a]"
subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-c:v", "copy",
                "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-t", f"{D:.3f}", out], check=True)
print("ok", out)
