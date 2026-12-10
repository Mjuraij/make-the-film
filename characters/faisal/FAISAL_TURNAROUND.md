# FAISAL: Full-Body Turnaround Sheet

**Identity source:** Faisal's approved anchor portrait (`faisal_anchor`), plus his approved full-body front view once it exists (step 1 below).
**Setting note:** Faisal is a Malayali working professional living in the UAE. His everyday look is smart-casual, neat and practical.

## Locked wardrobe for this sheet
| Item | Specification |
|---|---|
| Top | Plain navy blue polo shirt (same as the anchor portrait), short sleeves, collar flat, top button open, **tucked in neatly** or worn untucked; choose once and keep it in every view |
| Trousers | Dark charcoal flat-front chino or formal trousers, slim-straight fit, full length, a slight break over the shoes |
| Belt | Plain dark brown or black leather belt with a simple buckle (only if the polo is tucked) |
| Shoes | Simple clean casual sneakers: plain white or off-white leather, low-top, minimal stitching |
| Branding | **No logos anywhere**: no polo emblem, no sneaker branding, no belt-buckle logo |
| Accessories | None. No watch, no rings, no glasses (unless you add them to his main sheet for every shot) |

## Body and posture
- Average height (about 5'8" / 173 cm) and average build, as in his main sheet. About 7.5 heads tall, with realistic proportions: no long-legged fashion stretch
- Relaxed natural standing posture, weight even on both feet, feet about hip-width apart
- Arms hanging naturally at his sides with hands relaxed and fingers loosely curled (not clenched, not in pockets)
- Same posture in every full-body view, so the views line up like a real turnaround

## How to make it without the face and body drifting

Don't generate the whole sheet in one image. Six figures in one image will drift in face, height and clothing. Make each view separately, in this order:

1. **Front full-body first.** Extend the anchor portrait downward (outpaint / "expand image" / Midjourney Zoom Out or Pan Down), or generate the full body with the anchor as character reference. Approve it against the checklist below. **This becomes the body anchor** for every other view.
2. **Three-quarter, then the two profiles, then the back.** Generate each from the **face anchor plus the body anchor**, with the same camera distance and height.
3. **Head-and-shoulders:** use the approved anchor portrait itself. Don't generate a new one.
4. Approve each view, then assemble them with `make_grid.py` (see the end of this sheet).

Tools:
- **ChatGPT / Gemini image editing:** upload the face anchor and body anchor together and paste the view prompt.
- **Midjourney:** `--cref <face anchor> --cref <body anchor> --cw 100 --ar 2:3 --style raw`
- **Flux / SDXL:** ControlNet OpenPose (or a mannequin turnaround pose sheet) for each angle, plus InstantID / PuLID on the face anchor. The pose control keeps his height and stance identical across views.

## Shared lock (paste before every view prompt)

```
Full-body photograph of Faisal, the same man as in the attached reference images. Keep him exactly the same person:
identical face shape and proportions, eyes, nose, lips, eyebrows, medium-brown skin tone, short black hair with the
subtle left side part and same hairline, full neatly trimmed 8–10 mm black beard and moustache with the same density,
cheek lines and neckline, average height about 5'8", average build, realistic 7.5-head proportions.
Wearing a plain navy blue polo shirt neatly tucked in, a plain dark brown leather belt, dark charcoal flat-front
trousers and clean plain white low-top leather sneakers, with no logos on any item.
Relaxed natural standing posture, weight even, feet hip-width apart, arms hanging naturally at his sides.
Neutral light grey seamless studio background with a soft floor shadow, soft even studio lighting.
Full-body fashion photography, camera at mid-body height, about 85mm-equivalent from a distance, the whole figure in frame
from head to shoes with a small margin, the same camera distance and figure size as the other views.
Photorealistic 4K, realistic fabric texture, natural skin texture, accurate anatomy and hands.
VIEW:
```

## View prompts

| # | View | Add after `VIEW:` |
|---|---|---|
| 1 | **Front** | `Facing the camera directly, looking straight into the lens with a neutral relaxed expression.` |
| 2 | **Left profile** | `Turned 90 degrees so his LEFT side faces the camera; he looks straight ahead along his own line, not at the camera. His left side part is visible.` |
| 3 | **Right profile** | `Turned 90 degrees so his RIGHT side faces the camera; he looks straight ahead along his own line, not at the camera.` |
| 4 | **Back** | `Turned fully away from the camera, showing the back of his head, the tapered hairline at his nape, the back of the polo and trousers, and the heels of the sneakers.` |
| 5 | **Three-quarter** | `Body turned about 45 degrees to camera-left, head turned slightly toward the camera, eyes to the lens, relaxed neutral expression.` |
| 6 | **Head and shoulders** | *Use the approved anchor portrait. Don't generate this one.* |

**Negative prompt (every view):**
```
different person, altered face, new face, beautified, airbrushed, skin whitening, younger, older, taller, slimmer,
muscular, overweight, elongated legs, fashion-model proportions, different hairstyle, different hair part, different beard,
clean shaven, different shirt colour, untucked shirt, jeans, shorts, blazer, coloured sneakers, branded sneakers, logo,
text, label, watermark, height chart, hands in pockets, crossed arms, dynamic pose, tilted head, cropped feet,
cropped head, wide-angle distortion, different background, harsh shadows, mirrored image, extra fingers, deformed hands
```

## Where turnarounds usually go wrong

- **Mirrored profiles.** A model often generates one profile and flips it for the other side. That flips his **side part** too. In the **left** profile the part should be visible; in the right profile it's on the far side. Check the part in both.
- **The beard from the side and back.** The beard must keep the same 8–10 mm length, cheek line and **neckline** in profile. In the back view, only a hint of beard should show at the jaw edges.
- **The back of his head.** Short tapered sides and nape, the same black and the same length as the front. No sudden longer hair at the back.
- **Height and scale.** Every full-body view should be the same figure height in the frame. Put the views side by side and line up head tops and shoe soles. If one view is taller or shorter, regenerate it.
- **Shoes and logos.** Generators love adding a sneaker swoosh or a polo emblem. Reject any view with one.
- **Hands.** Count the fingers in every view.

## Approve each view
Compare it with the face anchor and the body anchor side by side:
- [ ] Same face (where visible), skin tone and beard length, density and neckline
- [ ] Hair parted on his left, with the same hairline and a tapered nape
- [ ] Same height, build and proportions as the body anchor
- [ ] Same navy polo (tucked), belt, charcoal trousers and white sneakers, with no logos anywhere
- [ ] Relaxed stance with arms at his sides; the whole figure in frame
- [ ] Same light grey background, light direction and soft floor shadow
- [ ] Profiles are not mirror images of each other
- [ ] Natural hands with five fingers

## Assembling the sheet
Name the approved files `1_front.png`, `2_left_profile.png`, `3_right_profile.png`, `4_back.png`, `5_three_quarter.png`, `6_portrait.png` in one folder, then run:

```
python3 characters/tools/make_grid.py <folder> faisal_turnaround.png --aspect 2:3 --fit pad
```

`--fit pad` keeps every figure whole (no cropped heads or shoes) and fills any spare space with each image's own studio grey. The portrait panel sits in the same frame size as the full-body views. For a single-row turnaround strip, add `--cols 6 --rows 1`.
