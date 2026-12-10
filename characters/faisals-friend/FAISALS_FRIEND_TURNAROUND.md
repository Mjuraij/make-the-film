# FAISAL'S FRIEND: Full-Body Turnaround Sheet: Office Outfit

**Identity source:** the Friend's approved anchor portrait (`friend_anchor`), plus his approved full-body front view once it exists (step 1 below).
**Where it's worn:** the workplace cafeteria scenes.

## Locked office outfit
| Item | Specification |
|---|---|
| Shirt | Light grey formal long-sleeve shirt (the same grey as his anchor portrait), plain solid fabric, regular fit, point collar, **top button open, no tie** |
| Sleeves | **Full length, cuffs buttoned at the wrist** (not rolled; see "Telling him apart from Faisal" below) |
| Tuck | Neatly tucked in all round |
| Trousers | Black formal flat-front trousers, straight fit, full length |
| Belt | Plain black leather belt, simple silver-tone buckle, no logo |
| Shoes | Simple black leather formal shoes, black socks |
| Branding | **No logos anywhere** |
| Accessories | None. If you use the optional blank-ID lanyard from his main sheet, it appears in **every** cafeteria shot, with no readable text |

## Telling him apart from Faisal in the cafeteria
Faisal's workplace outfit is very close to this one (light shirt, black trousers, belt and shoes). In two-shots the outfits must separate them at a glance, as well as their faces:

| | Faisal (workplace) | Friend (office) |
|---|---|---|
| Shirt colour | **Light blue** | **Light grey** |
| Sleeves | **Rolled just below the elbow** | **Full length, cuffs buttoned** |
| Beard | Full, 8–10 mm | Short, 3–5 mm |
| Hair | Subtle left side part | No part, brushed up and back |
| Height | About 5'8" | About 5'9", slightly broader shoulders |

## Body and posture
- About 5'9" / 175 cm, average build with slightly broad shoulders, as in his main sheet. Realistic proportions, about 7.5 heads tall
- Relaxed natural standing posture, weight even, feet hip-width apart, arms hanging naturally at his sides
- The same posture in every standing view

## How to make it without his face and body drifting

Make each view separately, in this order:

1. **Front full-body first.** Extend the anchor portrait downward (outpaint / "expand image" / Midjourney Zoom Out or Pan Down), or generate the full body with the anchor as character reference. Approve it: **this becomes his body anchor.**
2. **Three-quarter, then the two side views, then the back.** Generate each from the **face anchor plus the body anchor**, with the same camera distance and height.
3. **Seated at the cafeteria table** last, from the face anchor plus the body anchor.
4. Check every view against **his** anchor and **Faisal's**, then assemble them with `make_grid.py`.

Tools:
- **ChatGPT / Gemini image editing:** upload the face anchor and body anchor together and paste the view prompt.
- **Midjourney:** `--cref <face anchor> --cref <body anchor> --cw 100 --ar 2:3 --style raw`
- **Flux / SDXL:** ControlNet OpenPose for each angle, plus InstantID / PuLID on the face anchor.

## Shared lock (paste before every view prompt)

```
Full-body photograph of Faisal's friend, the same man as in the attached reference images. Keep him exactly the same
person: identical slightly broad oval face with fuller cheeks and rounded jaw, same eyes, nose, lips and eyebrows,
medium-brown skin tone, short black hair brushed up and slightly back with no side part and the same hairline,
short well-maintained 3–5 mm black beard and moustache with the same density, cheek lines and neckline,
about 5'9", average build with slightly broad shoulders, realistic 7.5-head proportions.
Wearing a plain light grey formal long-sleeve shirt with a point collar, top button open, no tie, full-length sleeves
with the cuffs buttoned at the wrist, neatly tucked into plain black flat-front formal trousers, a plain black leather
belt with a simple silver-tone buckle, and simple black leather formal shoes with black socks. No logos on any item.
Neutral light grey seamless studio background with a soft floor shadow, soft professional studio lighting.
Full-body photography, camera at mid-body height, about 85mm-equivalent from a distance, the whole figure in frame
from head to shoes with a small margin, the same camera distance and figure size as the other views.
Photorealistic 4K, realistic fabric texture with natural creases, natural skin texture, accurate anatomy and hands.
VIEW:
```

## View prompts

| # | View | Add after `VIEW:` |
|---|---|---|
| 1 | **Front** | `Standing facing the camera directly, arms relaxed at his sides, looking into the lens with a friendly relaxed expression and a slight natural smile.` |
| 2 | **Left side** | `Turned 90 degrees so his LEFT side faces the camera, looking straight ahead along his own line, not at the camera.` |
| 3 | **Right side** | `Turned 90 degrees so his RIGHT side faces the camera, looking straight ahead along his own line, not at the camera.` |
| 4 | **Back** | `Turned fully away from the camera, showing the back of his short hair and tapered nape, the back of the shirt tucked in, the trousers and the heels of his shoes.` |
| 5 | **Three-quarter** | `Body turned about 45 degrees to camera-left, head turned slightly toward the camera, eyes to the lens, friendly confident expression.` |
| 6 | **Seated at a cafeteria table with a phone** | `Seated naturally on a simple plain chair at a small plain light-wood cafeteria table, angled slightly to the camera, relaxed and upright, one forearm resting on the table, holding a smartphone in the other hand at chest height and looking down at it with a helpful friendly smile. The phone screen is plain dark or softly glowing with no readable text, icons or interface. The table is bare apart from a plain white coffee cup. Whole figure, chair and table in frame.` |

**Negative prompt (every view):**
```
different person, altered face, new face, Faisal's face, long beard, full thick beard, side part, beautified, airbrushed,
skin whitening, younger, older, taller, slimmer, muscular, overweight, elongated legs, different hairstyle,
different beard, clean shaven, light blue shirt, white shirt, dark grey shirt, rolled sleeves, short sleeves, untucked
shirt, tie, blazer, suit jacket, grey trousers, jeans, brown shoes, sneakers, logo, text, label, watermark, readable
phone screen, app interface, branded phone, branded cup, readable ID badge, food clutter, hands in pockets, crossed arms,
tilted head, cropped feet, cropped head, wide-angle distortion, different background, harsh shadows, mirrored image,
extra fingers, deformed hands
```

## Where turnarounds usually go wrong
- **Drifting toward Faisal.** The biggest risk for this character. In side and back views, faces are less visible, so the model leans on the outfit and can make him look like Faisal. Check the beard length (short) and hair (brushed up, no part) in every view.
- **Shirt colour.** Light grey can drift toward white, blue or darker grey. Compare all six views side by side, and against Faisal's light blue workplace shirt: the two must not look the same.
- **Sleeves.** They're full length with buttoned cuffs in every view. If a view rolls them up, regenerate it: rolled sleeves are Faisal's.
- **The phone.** Keep the screen blank with nothing readable. The real SpendSlip screen goes in during editing. Check the hand holding it: thumb and fingers wrap naturally around the phone.
- **Height and scale.** Every standing view should be the same figure height in the frame. Line up head tops and shoe soles.
- **Seated pose.** Sitting compresses the body; check that his torso and legs are in proportion and the table is plain and unbranded.
- **Profiles mirrored.** If the two side views look like exact mirror images, one was flipped: regenerate it.

## Approve each view
Compare it with **his** anchor and **Faisal's** anchor side by side:
- [ ] Same face (where visible), skin tone, short 3–5 mm beard and neckline
- [ ] Hair brushed up, with no side part and a tapered nape
- [ ] Same height, build and proportions as his body anchor
- [ ] Light grey shirt, full-length sleeves with buttoned cuffs, tucked, no tie
- [ ] Black belt, trousers and shoes; no logos
- [ ] Clearly a different person from Faisal
- [ ] Panel 6: blank phone screen, natural hand grip, plain table and cup
- [ ] Same light grey background and lighting; side views not mirrored; natural hands

## Assembling the sheet
Name the approved files `1_front.png`, `2_left_side.png`, `3_right_side.png`, `4_back.png`, `5_three_quarter.png`, `6_seated_cafeteria.png` in one folder, then run:

```
python3 characters/tools/make_grid.py <folder> friend_turnaround.png --aspect 2:3 --fit pad
```
