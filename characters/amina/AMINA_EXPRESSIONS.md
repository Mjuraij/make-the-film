# AMINA: Expression Reference Sheet (3 × 2)

**Identity source:** Amina's approved anchor portrait (`amina_anchor`). Every panel is an edit of that one face, never a new generation.
**Wardrobe locked for this sheet:** simple **pastel peach** modest Kerala-style home kurta, no logos and no prints.

## How to make it without the face drifting

Don't generate all six in one image. Models drift when they draw six faces at once, and the faces stop matching. Instead:

1. Start every panel from **the same anchor image**.
2. Change **only the expression**, one panel at a time:
   - **ChatGPT / Gemini image editing:** upload the anchor and paste the panel's edit prompt below.
   - **Midjourney:** `--cref <anchor URL> --cw 100 --ar 4:5 --style raw`, or use Vary (Region) on the face only.
   - **Flux / SDXL:** img2img from the anchor at low denoise (0.35–0.5) plus InstantID / PuLID on the anchor.
3. Check each result side by side with the anchor (section "Approve each panel"). Regenerate any panel that drifts.
4. Assemble the six approved panels with `characters/tools/make_grid.py`.

## Shared lock (paste before every panel prompt)

```
Edit the attached photograph of Amina. Keep her exactly the same person: identical soft oval face shape and
proportions, eyes, nose, lips, eyebrows, natural medium-brown skin tone, long thick naturally black hair with the
same centre part, same hairline, falling behind her shoulders, same minimal natural makeup, same small plain gold
stud earrings, same simple pastel peach Kerala-style home kurta with no logos, same head-and-shoulders front-facing
framing, same neutral grey studio background, same soft cinematic lighting, natural photorealistic skin texture.
Change ONLY her facial expression as follows:
```

## Panel prompts

| # | Expression | Edit prompt (after the shared lock) |
|---|---|---|
| 1 | **Normal** | `A relaxed neutral expression, lips softly closed, eyes calm and looking into the camera, eyebrows at rest.` |
| 2 | **Caring** | `A gentle loving closed-mouth smile, soft warm eyes, eyebrows relaxed and slightly lifted at the inner corners. Tender and nurturing.` |
| 3 | **Curious** | `Eyebrows slightly raised, eyes bright and interested, lips relaxed with the faintest hint of a smile. Engaged, wanting to know more.` |
| 4 | **Concerned** | `Eyebrows slightly furrowed and drawn together, eyes worried but gentle, lips softly pressed. Caring worry, not fear or anger.` |
| 5 | **Listening** | `Attentive, steady eyes looking into the camera, calm face, lips closed, a very slight forward attentiveness. Patient and present.` |
| 6 | **Happy** | `A genuine warm smile with teeth slightly showing, eyes crinkling with smile lines, cheeks lifted. Joyful and natural.` |

**Negative prompt (every panel):**
```
different person, altered face, new face, beautified, airbrushed, heavy makeup, skin whitening, younger, older,
different hairstyle, side part, hair tied up, hair over shoulders, different earrings, different kurta colour, beige kurta,
logo, text, label, watermark, exaggerated expression, head turned, tilted head, different background,
different lighting, mirrored image
```

> Panels 1 and 5 are close, so keep them apart. **Normal** is at rest; **Listening** is actively attentive: eyes engaged, eyebrows a touch lifted, a slight forward lean. If they look identical side by side, push Listening a little further.

## Approve each panel
Compare it with the anchor at the same size, side by side:
- [ ] Same face shape, eyes, nose, lips and eyebrows (expression aside)
- [ ] Same skin tone, with no lightening
- [ ] Hair has a centre part, the same hairline and falls behind the shoulders
- [ ] Same earrings and makeup
- [ ] Same peach kurta, grey background and light direction
- [ ] Head size and position close to the anchor's
- [ ] The expression reads clearly at thumbnail size, and panels 1 and 5 differ
- [ ] Not mirrored

## Assembling the grid
Name the approved files `1_normal.png`, `2_caring.png`, `3_curious.png`, `4_concerned.png`, `5_listening.png`, `6_happy.png` in one folder, then run:

```
python3 characters/tools/make_grid.py <folder> amina_expressions.png
```

Panels 1–3 go on the top row and 4–6 on the bottom row, each cropped to the same 4:5 size, with even grey gutters and no text.
