# AMINA: Permanent Character Identity Reference

**Production:** SpendSlip (Malayalam cinematic family advertisement)
**Status:** LOCKED. Every shot of Amina must match this sheet. Change nothing listed under "Locked identity".

---

## 1. Locked identity (never changes)

| Attribute | Specification |
|---|---|
| Name | Amina |
| Age | 28 |
| Ethnicity | Natural South Indian Malayali woman (Kerala) |
| Skin tone | Medium-brown natural Kerala skin, warm undertone, natural variation. Not lightened, not darkened, no glossy or "glass skin" finish |
| Face shape | Soft oval face, gently rounded cheeks, soft natural jawline |
| Eyes | Expressive dark brown, almond-shaped, warm and attentive. Natural lashes, at most a thin line of kajal |
| Eyebrows | Naturally shaped, medium thickness, black, softly arched, not over-plucked |
| Nose | Natural South Indian nose, medium width, soft rounded tip, realistic proportions. No nose ring |
| Lips | Natural medium-full lips, natural colour (no bold lipstick) |
| Hair | Long, thick, naturally black, straight to gently wavy, reaching mid-back. **Natural centre (middle) part.** Neat and smooth, worn loose and falling **behind the shoulders** in the master portrait |
| Build | Average height (about 5'3" / 160 cm), average build, natural proportions |
| Personality read | Gentle, caring, intelligent and warm |

> Small details to keep constant: no visible jewellery except optional small plain gold stud earrings. If earrings are used once, use them in every shot. A centre part has no mirroring problem, but don't mirror shots anyway, so the asymmetries in her face stay consistent.

## 2. Reference wardrobe (master portrait only)
- Simple modest Kerala-style home kurta in **pastel beige or light peach** (choose one and keep it in the master)
- Plain fabric (cotton or cotton-blend), round or simple modest neckline, no heavy embroidery
- **No logos, no text, no prints**

## 3. Master portrait: photography spec
- Front-facing head-and-shoulders, centred, eyes on the upper third
- Looking straight into the lens with a natural gentle smile (lips softly parted or closed, only a hint of teeth at most). Warmth reads in the eyes
- 85mm lens look, f/4 to f/5.6 so the whole face is sharp, camera at eye level
- Soft studio key at 45° camera-left through a large softbox, gentle fill at about 1:2, subtle rim light to separate her dark hair from the background
- Plain neutral mid-grey seamless background (about #808080), no gradient vignetting
- Realistic skin texture with visible pores, minimal natural makeup, no beauty retouching
- Output 4K (3840 px on the long side), portrait 4:5 or 3:4

---

## 4. Generation prompt (photorealistic image models)

**Positive prompt**

```
Photorealistic professional studio portrait of AMINA, a 28-year-old natural South Indian Malayali woman from Kerala,
medium-brown natural skin with warm undertone, soft oval face with gently rounded cheeks, expressive dark brown
almond-shaped eyes, naturally shaped medium-thick black eyebrows, natural medium-width nose with a soft rounded tip,
natural lips, realistic facial proportions. Long thick naturally black hair with a neat natural middle part,
smooth and loose, falling behind her shoulders. Average build.
Wearing a simple modest pastel beige Kerala-style home kurta, plain cotton fabric, no logos, no prints.
Front-facing head-and-shoulders portrait, looking directly into the camera, natural gentle warm smile,
caring, intelligent and kind expression. Minimal natural makeup, small plain gold stud earrings.
Soft cinematic studio lighting, large softbox key light 45 degrees camera-left, gentle fill, subtle rim light on the hair,
plain neutral grey seamless background. Shot on 85mm lens at f/5.6, eye level, sharp focus across the face,
realistic skin texture with natural pores, fine hair detail, true-to-life colour, 4K, ultra-detailed,
professional character reference photograph.
```

**Negative prompt**

```
broad toothy grin, laughing, tilted head, profile, three-quarter view, heavy makeup, bold lipstick, false eyelashes,
nose ring, heavy jewellery, bindi, logo, text, watermark, printed fabric, heavy embroidery, sari, western clothing,
airbrushed skin, plastic skin, beauty filter, skin whitening, overly fair skin, oversaturated, cartoon, illustration,
3d render, CGI, anime, painting, deformed, asymmetrical eyes, side part, short hair, bun, braid, curly frizzy hair,
dyed hair, hair covering face, dramatic harsh shadows, coloured background, gradient background,
bokeh background, blurry, low resolution
```

**Suggested settings**
- Aspect ratio 4:5 (for example 3072×3840) or 3:4
- Midjourney: add `--ar 4:5 --style raw --stylize 50`, then upscale
- Flux / SDXL: CFG about 3.5 (Flux) or 5–6 (SDXL), 30–40 steps, a photographic checkpoint
- To use light peach instead of beige, change only the words "pastel beige" in the prompt

## 5. Keeping Amina the same in every shot
1. Generate 8–12 candidates from the master prompt and pick **one** as the canonical face. That image is the identity anchor from then on.
2. Build a turnaround from the anchor: front, 3/4 left, 3/4 right, profile left, profile right. Keep the same lighting and background.
3. Lock the identity for every scene shot using the anchor plus the turnaround:
   - Midjourney: `--cref <anchor URL> --cw 100` for the face and hair, `--cw 0` when only the face should carry over (a wardrobe change)
   - SDXL / Flux: IP-Adapter FaceID or InstantID / PuLID on the anchor, or train a character LoRA on 15–25 approved images (trigger word `amina_spendslip`)
   - Video (Kling, Runway, Veo and similar): image-to-video from a still that already passes the checklist below
4. Change only wardrobe, setting, lighting mood and expression per scene. Keep the locked identity text from section 1 word for word in every prompt.
5. **Two-shots with Faisal:** reference both anchors and give their relative height (Faisal about 5'8", Amina about 5'3"). Check each face separately against its own checklist, because models tend to blend two faces into one.

## 6. Continuity checklist (check every shot)
- [ ] Skin tone matches the anchor (compare side by side, not from memory)
- [ ] Face shape, eyes, eyebrows and nose match the anchor
- [ ] Hair is long, thick and black with a centre part (unless a scene deliberately ties it up)
- [ ] Apparent age stays 28
- [ ] Build stays average
- [ ] Makeup stays minimal and natural; jewellery matches the anchor
- [ ] No logos on clothing
- [ ] In shots with Faisal, neither face has drifted toward the other
