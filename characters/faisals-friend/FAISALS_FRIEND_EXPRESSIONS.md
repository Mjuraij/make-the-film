# FAISAL'S FRIEND: Expression Reference Sheet (3 × 2)

**Identity source:** the Friend's approved anchor portrait (`friend_anchor`). Every panel is an edit of that one face, never a new generation.
**Wardrobe locked for this sheet:** light grey formal office shirt, long sleeves, top button open, no tie, no logos.

## How to make it without the face drifting

Don't generate all six in one image. Models drift when they draw six faces at once, and the faces stop matching. Instead:

1. Start every panel from **the same anchor image**.
2. Change **only what the panel asks for**, one panel at a time:
   - **ChatGPT / Gemini image editing:** upload the anchor and paste the panel's edit prompt below.
   - **Midjourney:** `--cref <anchor URL> --cw 100 --ar 4:5 --style raw`, or use Vary (Region) on the face only.
   - **Flux / SDXL:** img2img from the anchor at low denoise (0.35–0.5; up to about 0.6 for panel 5, which adds a hand and phone) plus InstantID / PuLID on the anchor.
3. Check each result side by side with the anchor **and with Faisal's anchor** (section "Approve each panel"). Regenerate any panel that drifts.
4. Assemble the six approved panels with `characters/tools/make_grid.py`.

## Shared lock (paste before every panel prompt)

```
Edit the attached photograph of Faisal's friend. Keep him exactly the same person: identical slightly broad oval face
with fuller cheeks and rounded jaw, same eyes, nose, lips and eyebrows, same medium-brown skin tone, same short black
hair brushed up and slightly back with no side part and the same hairline, same short 3–5 mm well-maintained black
beard and moustache with the same density and cheek lines, same light grey formal long-sleeve office shirt with the
top button open, no tie, no logos, same head-and-shoulders framing, same neutral grey studio background, same soft
cinematic lighting, photorealistic skin texture. Change ONLY the following:
```

## Panel prompts

| # | Expression | Edit prompt (after the shared lock) |
|---|---|---|
| 1 | **Normal** | `A relaxed neutral expression, lips closed, calm eyes looking into the camera, eyebrows at rest.` |
| 2 | **Friendly** | `A genuine natural closed-mouth smile, warm eyes looking into the camera. Welcoming, like greeting a colleague.` |
| 3 | **Talking** | `Caught mid-sentence: mouth slightly open as if naturally speaking, lips forming a word, eyes engaged with the listener, eyebrows lightly animated.` |
| 4 | **Explaining** | `A confident expression with eyebrows slightly raised, eyes direct and assured, mouth closed or just parting. Making a clear point.` |
| 5 | **Showing phone** | `He holds a smartphone up at chest height in one hand, screen angled toward the camera, and looks down toward the phone with a helpful smile. The phone screen is plain dark or softly glowing with no readable text, icons or interface. Keep the head-and-shoulders framing; the hand and phone enter at the bottom of the frame.` |
| 6 | **Happy** | `A warm, genuine broad smile with teeth showing, smile lines at the eyes, cheeks lifted. Delighted.` |

**Negative prompt (every panel):**
```
different person, altered face, new face, Faisal's face, long beard, full thick beard, side part, beautified,
airbrushed, skin whitening, younger, older, different hairstyle, different shirt, tie, blazer, logo, text, label,
watermark, readable phone screen, app interface, brand logo on phone, extra fingers, deformed hand, exaggerated
expression, tilted head, different background, different lighting, mirrored image
```

### Notes on the harder panels
- **Panel 5 (Showing phone):** keep the phone screen **blank or with no readable content**. The SpendSlip app screen should be composited in post from the real UI. A generated screen will show invented text and a fake interface, and that can't be used in an ad. Hands are where generators fail most, so check the fingers.
- **Panels 2 and 6:** Friendly is a closed-mouth greeting smile; Happy is a broader smile with teeth. If they look alike side by side, push Happy further.
- **Panel 3 (Talking):** a still of speech can look odd. Generate several and pick the one where his mouth looks like a real word, not a gape.

## Approve each panel
Compare it with **his** anchor and with **Faisal's** anchor, side by side:
- [ ] Same face shape (broad oval, fuller cheeks), eyes, nose and eyebrows (expression aside)
- [ ] Same skin tone, with no lightening
- [ ] Beard short (3–5 mm), clearly shorter than Faisal's
- [ ] Hair brushed up, with no side part and the same hairline
- [ ] Same light grey shirt, grey background and light direction
- [ ] Clearly a different person from Faisal
- [ ] Panel 5: five natural fingers and no readable phone screen
- [ ] Not mirrored

## Assembling the grid
Name the approved files `1_normal.png`, `2_friendly.png`, `3_talking.png`, `4_explaining.png`, `5_showing_phone.png`, `6_happy.png` in one folder, then run:

```
python3 characters/tools/make_grid.py <folder> friend_expressions.png
```

Panels 1–3 go on the top row and 4–6 on the bottom row, each cropped to the same 4:5 size, with even grey gutters and no text.
