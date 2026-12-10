# FAISAL: Expression Reference Sheet (3 × 2)

**Identity source:** Faisal's approved anchor portrait (`faisal_anchor`). Every panel is an edit of that one face, never a new generation.

## How to make it without the face drifting

Don't generate all six in one image. Models drift when they draw six faces at once, and the faces stop matching. Instead:

1. Start every panel from **the same anchor image**.
2. Change **only the expression**, one panel at a time:
   - **ChatGPT / Gemini image editing:** upload the anchor and paste the panel's edit prompt below.
   - **Midjourney:** `--cref <anchor URL> --cw 100 --ar 4:5 --style raw`, or use Vary (Region) on the face only.
   - **Flux / SDXL:** img2img from the anchor at low denoise (0.35–0.5) plus InstantID / PuLID on the anchor.
3. Check each result side by side with the anchor (section "Approve each panel"). Regenerate any panel that drifts.
4. Assemble the six approved panels into the grid with `characters/tools/make_grid.py`. That gives a pixel-perfect alignment and keeps any text off the images.

## Shared lock (paste before every panel prompt)

```
Edit the attached photograph of Faisal. Keep him exactly the same person: identical face shape and proportions,
eyes, nose, lips, eyebrows, medium-brown skin tone, short black hair with the subtle left side part and same hairline,
full neatly trimmed 8–10 mm black beard and moustache with the same density and cheek lines, same navy blue plain
polo shirt with no logos, same head-and-shoulders front-facing framing, same neutral grey studio background,
same soft cinematic lighting, photorealistic skin texture. Change ONLY his facial expression as follows:
```

## Panel prompts

| # | Expression | Edit prompt (after the shared lock) |
|---|---|---|
| 1 | **Happy**: salary day | `A genuine natural smile with teeth slightly showing, bright eyes with smile lines at the corners, eyebrows slightly raised. Joyful and relieved.` |
| 2 | **Carefree**: casual everyday spending | `A relaxed face with a subtle easy closed-mouth smile, soft relaxed eyes, eyebrows neutral. Unbothered and casual.` |
| 3 | **Confused** | `Eyebrows slightly furrowed and drawn together, questioning eyes, lips gently pressed together. Puzzled, trying to work something out.` |
| 4 | **Shocked**: unexpectedly low bank balance | `Eyes widened, eyebrows raised high, mouth slightly open. Sudden surprise and dismay, not cartoonish.` |
| 5 | **Thoughtful** | `Head still facing the camera, eyes looking slightly downward, a subtle forehead crease, lips relaxed and closed. Reflective and considering.` |
| 6 | **Confident**: after discovering SpendSlip | `A relaxed face with a gentle genuine smile, calm steady eyes looking into the camera, shoulders relaxed. Assured and at ease.` |

**Negative prompt (every panel):**
```
different person, altered face, new face, beautified, airbrushed, skin whitening, younger, older, different hairstyle,
different hair part, different beard, clean shaven, different shirt, logo, text, label, watermark, exaggerated cartoon
expression, head turned, tilted head, different background, different lighting, mirrored image
```

## Approve each panel
Compare it with the anchor at the same size, side by side:
- [ ] Same face shape, eyes, nose and eyebrows (expression aside)
- [ ] Same skin tone, with no lightening
- [ ] Same beard length, density and cheek lines
- [ ] Hair parted on his left, with the same hairline
- [ ] Same navy polo, grey background and light direction
- [ ] Head size and position close to the anchor's
- [ ] The expression reads clearly at thumbnail size
- [ ] Not mirrored

## Assembling the grid
Name the approved files `1_happy.png`, `2_carefree.png`, `3_confused.png`, `4_shocked.png`, `5_thoughtful.png`, `6_confident.png` and put them in one folder, then run:

```
python3 characters/tools/make_grid.py <folder> faisal_expressions.png
```

The script crops each panel to the same 4:5 size, centred, and places them on a 3 × 2 grid with thin, even grey gutters. It adds no text or labels. Panel order is 1–3 on the top row and 4–6 on the bottom row.
