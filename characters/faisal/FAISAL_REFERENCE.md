# FAISAL: Permanent Character Identity Reference

**Production:** SpendSlip (Malayalam cinematic advertisement)
**Status:** LOCKED. Every shot of Faisal must match this sheet. Change nothing listed under "Locked identity".

---

## 1. Locked identity (never changes)

| Attribute | Specification |
|---|---|
| Name | Faisal |
| Age | 31 |
| Ethnicity | South Indian Malayali man (Kerala) |
| Skin tone | Natural medium-brown Kerala skin, warm undertone, even with natural variation. Not lightened, not darkened, not shiny |
| Face shape | Oval, naturally defined jawline (not chiselled or exaggerated) |
| Eyes | Expressive dark brown, almond-shaped, natural lids, kind and attentive look |
| Eyebrows | Medium-thick, black, natural shape, softly arched, not groomed thin |
| Nose | Natural South Indian nose, medium width, straight bridge, realistic proportions |
| Hair | Short black hair, neat, subtle **left** side part, short tapered sides, slight natural volume on top |
| Beard | Full but neatly trimmed black beard, about 8–10 mm. Moustache connects naturally to the beard. Clean, defined cheek lines and a neat neckline |
| Build | Average height (about 5'8" / 173 cm), average build, realistic proportions, not muscular, not heavy |
| Personality read | Friendly, intelligent, approachable. Slightly serious but warm |

> Side part direction: **left** (his left). Mirroring a shot flips the part, so never mirror Faisal's shots.

## 2. Reference wardrobe (master portrait only)
- Navy blue plain polo shirt, solid colour, **no logos, no text, no patterns**
- Collar lying flat, top button open

## 3. Master portrait: photography spec
- Front-facing head-and-shoulders, centred, eyes on the upper third
- Looking straight into the lens, neutral relaxed expression with a hint of warmth (lips closed, no smile showing teeth)
- Both ears visible, hair not covering the ears
- 85mm lens look, f/4 to f/5.6 so the whole face is sharp, camera at eye level
- Soft studio key at 45° camera-left through a large softbox, fill at about 1:2, subtle hair/rim light
- Plain neutral mid-grey seamless background (about #808080), no gradient vignetting
- Natural skin texture and visible pores, no beauty retouching, no plastic smoothing
- Output 4K (3840 px on the long side), portrait 4:5 or 3:4

---

## 4. Generation prompt (photorealistic image models)

**Positive prompt**

```
Photorealistic professional studio headshot of FAISAL, a 31-year-old South Indian Malayali man from Kerala,
natural medium-brown skin with warm undertone, oval face with a naturally defined jawline, expressive dark brown
almond-shaped eyes, medium-thick natural black eyebrows, natural medium-width nose with straight bridge,
realistic facial proportions. Short neat black hair with a subtle left side part, tapered sides.
Full but neatly trimmed black beard and moustache, naturally connected, clean cheek lines, neat neckline.
Average build. Wearing a plain navy blue polo shirt with no logos.
Front-facing head-and-shoulders portrait, looking directly into the camera, neutral relaxed expression,
friendly, intelligent, approachable, slightly serious but warm. Both ears visible.
Soft cinematic studio lighting, large softbox key light 45 degrees camera-left, gentle fill, subtle rim light,
plain neutral grey seamless background. Shot on 85mm lens at f/5.6, eye level, sharp focus across the face,
natural skin texture with realistic pores, fine beard hair detail, true-to-life colour, 4K, ultra-detailed,
professional character reference photograph.
```

**Negative prompt**

```
smiling with teeth, tilted head, profile, three-quarter view, sunglasses, hat, logo, text, watermark,
patterned shirt, airbrushed skin, plastic skin, beauty filter, skin whitening, overly fair skin, oversaturated,
cartoon, illustration, 3d render, CGI, anime, painting, deformed, asymmetrical eyes, extra fingers,
long hair, messy hair, stubble only, clean shaven, goatee only, patchy beard, bodybuilder, overweight,
dramatic harsh shadows, coloured background, gradient background, bokeh background, blurry, low resolution
```

**Suggested settings**
- Aspect ratio 4:5 (for example 3072×3840) or 3:4
- Midjourney: add `--ar 4:5 --style raw --stylize 50`, then upscale
- Flux / SDXL: CFG about 3.5 (Flux) or 5–6 (SDXL), 30–40 steps, a photographic checkpoint

## 5. Keeping Faisal the same in every shot
1. Generate 8–12 candidates from the master prompt and pick **one** as the canonical face. That image is the identity anchor from then on.
2. Build a turnaround from the anchor: front, 3/4 left, 3/4 right, profile left, profile right. Keep the same lighting and background.
3. Lock the identity for every scene shot using the anchor plus the turnaround:
   - Midjourney: `--cref <anchor URL> --cw 100` for the face and hair, `--cw 0` when only the face should carry over (a wardrobe change)
   - SDXL / Flux: IP-Adapter FaceID or InstantID / PuLID on the anchor, or train a character LoRA on 15–25 approved images (trigger word `faisal_spendslip`)
   - Video (Kling, Runway, Veo and similar): image-to-video from a still that already passes the checklist below
4. Change only wardrobe, setting, lighting mood and expression per scene. Keep the locked identity text from section 1 word for word in every prompt.

## 6. Continuity checklist (check every shot)
- [ ] Skin tone matches the anchor (compare side by side, not from memory)
- [ ] Beard length, density and cheek line match. No stubble or overgrown look
- [ ] Moustache connects to the beard
- [ ] Hair is short and parted on his left
- [ ] Eye colour is dark brown, eyebrows the same thickness
- [ ] Nose and jawline match the anchor
- [ ] Apparent age stays 31 (not younger, not greying)
- [ ] Build stays average
- [ ] No logos on clothing
- [ ] Shot is not mirrored
