# SCENE 01 VIDEO: Salary Morning (7 s, vertical 9:16)

**Based on:** `01_SALARY_MORNING.md` (blocking, outfit, props) and the bedroom sheet (`locations/bedroom/BEDROOM.md`).
**Format:** 7.0 s, **9:16 vertical** (2160 × 3840, or 1080 × 1920 for social), **24 fps**, golden morning light.
**Who:** Faisal: navy polo, charcoal trousers, barefoot. **Phone:** his black phone, **screen black in the generation**.

## 1. One continuous shot
The brief is one 7-second take that starts wide and ends on his face, which suits a single generated clip.

**Camera position:** by the window, in the bedroom's south-east corner, at seated eye height, looking **west** at Faisal. He sits on the **right (east) edge of the bed facing the window**, so the morning sun lights his face from just behind the camera. The bedside table with the phone is **camera-right**, at his left hand.

**Vertical framing:** at 0 s, he's full-length from head to bare feet on the cream rug, with the headboard and the phone's bedside table in frame. At 7 s, a **medium close-up**: head and shoulders, eyes on the upper third.

## 2. Timing (24 fps)
| Time | Frames | Picture | Sound |
|---|---|---|---|
| **0.0–2.0 s** | 0–47 | **Wide, nearly static** (gentle handheld drift). Faisal sits sleepily on the edge of the bed, rubbing the back of his neck. The phone lies on the bedside table, screen black | Room ambience (birds faintly outside, the AC hum); music starts very softly |
| **2.0–2.4 s** | 48–57 | The phone **lights up** on the table (screen glow only), with a soft **notification chime** | The chime is a generic soft "ding"; not a real bank or phone sound |
| **2.4–4.0 s** | 58–95 | He turns, **picks up the phone with his left hand**, brings it to chest height in both hands, and reads. Eyebrows lift slightly | **2.6 s:** "ആഹാ..." (a soft, surprised breath-laugh) · **3.1–4.1 s:** "ശമ്പളം വന്നല്ലോ!" |
| **4.0–7.0 s** | 96–167 | **Slow push-in** (dolly) to a medium close-up. The smile grows: genuine, relieved, warm. He glances up from the phone as he says the second line | **4.4–6.8 s:** "ഈ മാസം എന്തായാലും കുറച്ച് പൈസ സേവ് ചെയ്യണം." Music swells gently under the line |
| **7.0 s** | 168 | Cut (or hold a few frames for the edit) | Music continues under the cut |

**Dialogue length:** the full line takes about **4.2–4.5 s** at a natural pace, so it **can't fit only in 4–7 s**. It starts with the reaction at **2.6 s**, while he reads the notification, and finishes as the push-in lands. This keeps the delivery unhurried and the lip-sync clean.

## 3. How to make it
**Picture:**
1. Make the **start frame**: the approved scene 01 wide still, **re-framed to 9:16** from the camera position above. Check it against Faisal's and the bedroom's checklists.
2. Optionally make an **end frame**: the approved scene 01 shot 4 (smile) still, re-framed to 9:16 at medium close-up.
3. Generate the clip **image-to-video** from the start frame (and end frame, if your tool supports first and last frames), with the motion prompt below. Generate several takes and pick the one where his face, hands and the phone stay most stable.
4. Re-check his identity on frames at 0 s, 3 s, 5 s and 7 s against the anchor. Faces drift during push-ins; regenerate if they do.

**Voice and lip-sync** (two routes):
- **Route A (recommended for Malayalam):** record the line with a **real Malayalam male voice actor** (about 30, warm, natural Kerala accent; record to the timing above), or use a high-quality Malayalam text-to-speech voice. Then **lip-sync** the generated clip to that recording with a lip-sync tool. This gives reliable Malayalam pronunciation.
- **Route B:** a video model that generates speech from the prompt. Include the line in the prompt (as below). Check the Malayalam pronunciation and lip-sync carefully with a native speaker; regenerate or fall back to Route A if it's off.

**Phone screen:** composite `scenes/screens/salary_notification_anim.mp4` onto the phone with a **corner-pin and planar track**:
- align the animation's **0.5 s mark (screen wakes)** with **2.0 s** in the clip, so the notification card arrives at about **2.5 s**;
- before he picks the phone up, the screen faces the ceiling (barely visible): let the glow read and keep the graphic subtle; once he holds it, the screen should be readable only in glimpses (this is a wide-to-close move on his face, not an insert).
- If you want the notification **clearly readable**, cut to a 1-second insert of the phone (scene 01, shot 3) instead of relying on the push-in.

**Audio mix (for social delivery):**
- Dialogue clear and on top, music **18–22 dB under the dialogue**, ambience barely noticeable.
- Final loudness about **−14 LUFS integrated, true peak below −1 dBTP**.
- Measure the exported file, not the mix session: encoding can raise peaks.

## 4. Prompts
**Motion prompt (image-to-video, picture only: Route A):**
```
Vertical 9:16 cinematic shot, 24fps, photorealistic. Faisal, the man in the reference image, identical face, beard, hair, skin tone
and body, wearing a plain navy blue polo shirt and dark charcoal trousers, barefoot, sits sleepily on the edge of a bed in a modest
UAE apartment bedroom with cream bedding, golden early-morning sunlight through sheer curtains falling on his face.
0-2s: wide, almost static, gentle handheld realism; he rubs the back of his neck, drowsy.
2-4s: the black phone on the bedside table beside him lights up; he picks it up with his left hand, holds it in both hands at chest
height and reads it, eyebrows lifting slightly in surprise.
4-7s: the camera slowly pushes in to a medium close-up of his face; his expression grows into a genuine, warm, relieved smile and he
says a few words. Natural subtle acting. Shallow depth of field, soft golden light, natural skin texture.
Realistic hands with five fingers, realistic phone, the phone screen stays dark with only a soft glow and no readable text.
No subtitles, no text, no logos, no watermark.
```

**Dialogue addition (Route B only), appended to the prompt above:**
```
At about 2.6 seconds he says softly in natural Malayalam: "ആഹാ... ശമ്പളം വന്നല്ലോ!" and then, smiling, as the camera pushes in:
"ഈ മാസം എന്തായാലും കുറച്ച് പൈസ സേവ് ചെയ്യണം." Natural Malayalam male voice, about 30 years old, warm Kerala accent,
accurate lip-sync. Subtle room ambience, gentle uplifting background music.
```

**Negative / avoid:**
```
different person, face changing, morphing, beautified, skin whitening, different beard, different hair, different clothes, pyjamas,
exaggerated expression, cartoonish grin, extra fingers, distorted hands, warped phone, readable screen, banking app, bank logo,
subtitles, captions, text, watermark, jitter, flicker, fast camera move, zoom distortion, different room
```

## 5. Checks before delivery
- [ ] 7.0 s, 9:16, 24 fps; plays and decodes cleanly
- [ ] Faisal matches his anchor in the first, middle and last frames
- [ ] Hands natural and the phone stable through the pick-up
- [ ] The notification graphic tracks the phone; no generated screen text anywhere
- [ ] Dialogue lands as timed; lip-sync checked by a native Malayalam speaker
- [ ] No subtitles, no watermark
- [ ] Loudness about −14 LUFS, true peak below −1 dBTP on the **exported** file
