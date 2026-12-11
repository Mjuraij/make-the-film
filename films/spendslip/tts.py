# Synthesize every narration line; write build/vo/<scene>_<i>.wav and build/vo.json with durations.
import json, os, soundfile as sf, sys
from kokoro_onnx import Kokoro
from plan import SCENES, VOICE
M = sys.argv[1]
k = Kokoro(f"{M}/kokoro-v1.0.onnx", f"{M}/voices-v1.0.bin")
os.makedirs("build/vo", exist_ok=True); out = {}
for s in SCENES:
    for i, line in enumerate(s["lines"]):
        a, sr = k.create(line, voice=VOICE, speed=1.0, lang="en-us")
        p = f"build/vo/{s['id']}_{i}.wav"; sf.write(p, a, sr)
        out[f"{s['id']}_{i}"] = len(a) / sr
        print(p, round(len(a)/sr, 2), flush=True)
json.dump(out, open("build/vo.json", "w"), indent=1)
print("total", sum(out.values()))
