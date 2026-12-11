# Shared clock for picture and sound.
import json
from plan import SCENES
FPS = 30; W, H = 1920, 1080
LEAD, GAP, TAIL, TRANS = 0.75, 0.42, 1.0, 0.6
OUTRO_HOLD = 3.2

def build():
    vo = json.load(open("build/vo.json"))
    t = 0.0; out = []
    for s in SCENES:
        lines = []; c = t + LEAD
        for i, _ in enumerate(s["lines"]):
            d = vo[f"{s['id']}_{i}"]; lines.append((c, c + d)); c += d + GAP
        end = c - GAP + (OUTRO_HOLD if s.get("kind") == "outro" else TAIL)
        out.append(dict(scene=s, start=t, end=end, lines=lines)); t = end
    return out

TL = build()
TOTAL = TL[-1]["end"]
NFRAMES = int(round(TOTAL * FPS))
