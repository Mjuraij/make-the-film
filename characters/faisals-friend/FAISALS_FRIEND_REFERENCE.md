# FAISAL'S FRIEND: Permanent Character Identity Reference

**Production:** SpendSlip (Malayalam cinematic advertisement)
**Scenes:** Workplace cafeteria
**Status:** LOCKED. Every cafeteria shot must match this sheet.

> Working name: **"Faisal's Friend"**. If you give him a name later, use it as the LoRA/trigger word too (for example `rahul_spendslip`) and keep everything else.

---

## 1. Locked identity (never changes)

| Attribute | Specification |
|---|---|
| Age | 32 |
| Ethnicity | South Indian Malayali man (Kerala) |
| Skin tone | Medium-brown, warm undertone, natural variation. Not lightened, not darkened |
| Face shape | **Slightly broad oval face**, fuller cheeks, wider rounded jaw (softer and broader than Faisal's) |
| Eyes | Expressive dark brown, slightly rounder than Faisal's, smile lines at the corners when he smiles |
| Eyebrows | Natural, medium-thick, black, fairly straight with a gentle arch |
| Nose | Natural South Indian nose, slightly broader, rounded tip, realistic proportions |
| Hair | Short black hair, neatly styled. **Short sides with a little volume on top, brushed up and slightly back. No side part** |
| Beard | **Short**, well-maintained black beard (about 3–5 mm, a short boxed beard) and moustache. Neat cheek and neck lines |
| Build | Average height (about 5'9" / 175 cm), average build, slightly broader shoulders than Faisal |
| Personality read | Friendly, confident, approachable, smiles easily |

## 2. Telling him apart from Faisal

Both are bearded Malayali men in their early thirties, so image models will tend to merge them. Keep these differences in every shot:

| | Faisal | Faisal's Friend |
|---|---|---|
| Face | Oval, defined jawline | **Slightly broad oval, fuller cheeks, rounder jaw** |
| Beard | Full, 8–10 mm | **Short, 3–5 mm** |
| Hair | Subtle left side part | **No part, brushed up and back** |
| Default expression | Slightly serious, warm | **Open, natural smile** |
| Cafeteria wardrobe | Navy polo (master portrait) | **Light grey formal shirt** |

## 3. Reference wardrobe (master portrait and cafeteria scenes)
- Light grey formal office shirt, long sleeves, plain solid fabric, collar neat, top button open, no tie
- **No logos, no text, no visible pocket branding**
- Optional for cafeteria scenes: a plain lanyard with a blank ID card (no readable text or logos). If used once, use it in every cafeteria shot

## 4. Master portrait: photography spec
- Front-facing head-and-shoulders, centred, eyes on the upper third
- Looking straight into the lens with a natural friendly smile (a light, relaxed smile, teeth slightly visible at most)
- 85mm lens look, f/4 to f/5.6 so the whole face is sharp, camera at eye level
- Soft cinematic key at 45° camera-left through a large softbox, fill at about 1:2, subtle rim light
- Plain neutral mid-grey seamless background (about #808080)
- Realistic facial texture with visible pores and fine beard detail, no beauty retouching
- Output 4K (3840 px on the long side), portrait 4:5 or 3:4

---

## 5. Generation prompt (photorealistic image models)

**Positive prompt**

```
Photorealistic professional studio portrait of a 32-year-old South Indian Malayali man from Kerala,
medium-brown skin with warm undertone, slightly broad oval face with fuller cheeks and a rounded jaw,
expressive dark brown eyes with smile lines, natural medium-thick black eyebrows, natural slightly broad nose
with a rounded tip, realistic facial proportions. Short neat black hair with short sides and a little volume on top,
brushed up and slightly back, no side part. Short well-maintained black beard about 4 mm and moustache,
neat cheek lines. Average build, slightly broad shoulders.
Wearing a plain light grey formal office shirt with long sleeves, collar neat, top button open, no tie, no logos.
Front-facing head-and-shoulders portrait, looking directly into the camera, natural friendly smile,
confident and approachable. Soft cinematic portrait lighting, large softbox key light 45 degrees camera-left,
gentle fill, subtle rim light, plain neutral grey seamless background. Shot on 85mm lens at f/5.6, eye level,
sharp focus across the face, realistic skin texture with natural pores, fine beard detail, true-to-life colour,
4K, ultra-detailed, professional character reference photograph.
```

**Negative prompt**

```
long beard, full thick beard, clean shaven, stubble only, side part, long hair, messy hair, slicked-back wet hair,
narrow face, sharp chiselled jawline, laughing, broad toothy grin, serious expression, tilted head, profile,
three-quarter view, tie, blazer, suit, polo shirt, t-shirt, patterned shirt, logo, text, watermark, readable ID card,
airbrushed skin, plastic skin, beauty filter, skin whitening, overly fair skin, oversaturated, cartoon, illustration,
3d render, CGI, anime, painting, deformed, asymmetrical eyes, bodybuilder, overweight, dramatic harsh shadows,
coloured background, gradient background, bokeh background, blurry, low resolution
```

**Suggested settings**
- Aspect ratio 4:5 (for example 3072×3840) or 3:4
- Midjourney: add `--ar 4:5 --style raw --stylize 50`, then upscale
- Flux / SDXL: CFG about 3.5 (Flux) or 5–6 (SDXL), 30–40 steps, a photographic checkpoint

## 6. Keeping him the same in every cafeteria shot
1. Generate 8–12 candidates and pick **one** as the canonical face. Put it next to Faisal's anchor before you approve it: the two must read as clearly different people at a glance.
2. Build a turnaround from the anchor (front, 3/4 left, 3/4 right, profiles) with the same lighting.
3. Lock the identity in every shot: Midjourney `--cref <anchor URL> --cw 100`; SDXL / Flux with InstantID / PuLID or a character LoRA (trigger `faisalsfriend_spendslip`); image-to-video from an approved still.
4. **Cafeteria scene lighting:** for a workplace cafeteria, use soft overhead daylight with warm practical lights, and keep the shirt reading as light grey (it can drift toward white or blue under cool light).
5. **Two-shots with Faisal:** reference both anchors in the same generation, describe each by his differences in section 2, give the heights (Faisal about 5'8", friend about 5'9"), then check each face against its own sheet.

## 7. Continuity checklist (check every shot)
- [ ] Skin tone matches the anchor
- [ ] Face is broad oval with fuller cheeks and does not drift toward Faisal's narrower face
- [ ] Beard is short (3–5 mm), clearly shorter than Faisal's
- [ ] Hair is short and brushed up, with no side part
- [ ] Apparent age stays 32
- [ ] Shirt is light grey and formal, with no logos and no readable ID card text
- [ ] Expression is open and friendly
- [ ] In shots with Faisal, the two are instantly distinguishable
