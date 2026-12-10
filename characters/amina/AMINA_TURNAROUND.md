# AMINA: Full-Body Turnaround Sheet: Home Outfit

**Identity source:** Amina's approved anchor portrait (`amina_anchor`), plus her approved full-body front view once it exists (step 1 below).
**Where it's worn:** her home scenes. Modest, elegant, comfortable everyday Kerala-style home clothing.

## Locked home outfit
| Item | Specification |
|---|---|
| Kurta | Simple **pastel peach** Kerala-style home kurta (the same peach as her anchor portrait), plain cotton, straight cut, **calf length**, **three-quarter sleeves**, simple modest round or short-placket neckline, minimal or no embroidery |
| Trousers | **Matching pastel peach** straight-cut cotton trousers, ankle length, relaxed fit |
| Dupatta | **None** (keeps her silhouette and hair clear in every view). If the script wants one, add it to every home scene |
| Footwear | Simple flat **beige home slippers** (plain, open-toe, no logo) |
| Jewellery | Small plain gold stud earrings (as in the anchor), nothing else |
| Hair | Long, thick, naturally black, **centre part**, smooth and loose, falling **behind her shoulders** to mid-back |
| Branding | **No logos anywhere** |

## Body and posture
- Average height (about 5'3" / 160 cm), average natural build, as in her main sheet. About 7 heads tall, with realistic proportions: no fashion-model stretch
- Relaxed, natural, graceful standing posture, weight even, feet close together
- Arms hanging naturally at her sides, hands relaxed and fingers soft
- The same posture in every standing view, so the views line up like a real turnaround

## How to make it without her face and body drifting

Don't generate the whole sheet in one image. Make each view separately, in this order:

1. **Front full-body first.** Extend the anchor portrait downward (outpaint / "expand image" / Midjourney Zoom Out or Pan Down), or generate the full body with the anchor as character reference. Approve it: **this becomes her body anchor.**
2. **Three-quarter, then the two side views, then the back.** Generate each from the **face anchor plus the body anchor**, with the same camera distance and height.
3. **Seated on a sofa** last, from the face anchor plus the body anchor.
4. Approve each view, then assemble them with `make_grid.py` (see the end of this sheet).

Tools:
- **ChatGPT / Gemini image editing:** upload the face anchor and body anchor together and paste the view prompt.
- **Midjourney:** `--cref <face anchor> --cref <body anchor> --cw 100 --ar 2:3 --style raw`
- **Flux / SDXL:** ControlNet OpenPose (or a mannequin turnaround pose sheet) for each angle, plus InstantID / PuLID on the face anchor.

## Shared lock (paste before every view prompt)

```
Full-body photograph of Amina, the same woman as in the attached reference images. Keep her exactly the same person:
identical soft oval face and proportions, eyes, nose, lips, eyebrows, natural medium-brown skin tone, long thick naturally
black hair with the same centre part and hairline, smooth and loose, falling behind her shoulders to mid-back, minimal
natural makeup, small plain gold stud earrings, average height about 5'3", average natural build, realistic proportions.
Wearing a simple pastel peach Kerala-style cotton home kurta, calf length, three-quarter sleeves, modest round neckline,
with matching pastel peach straight-cut ankle-length cotton trousers and plain flat beige home slippers, no dupatta,
no logos. Modest, elegant everyday home clothing.
Neutral light grey seamless studio background with a soft floor shadow, soft studio lighting.
Full-body photography, camera at mid-body height, about 85mm-equivalent from a distance, the whole figure in frame from
head to feet with a small margin, the same camera distance and figure size as the other views.
Photorealistic 4K, realistic cotton fabric texture and drape, natural skin texture, accurate anatomy and hands.
VIEW:
```

## View prompts

| # | View | Add after `VIEW:` |
|---|---|---|
| 1 | **Front** | `Standing facing the camera directly, relaxed graceful posture, arms at her sides, looking into the lens with a gentle neutral expression.` |
| 2 | **Left side** | `Turned 90 degrees so her LEFT side faces the camera, looking straight ahead along her own line, not at the camera. Her long hair falls down her back behind the shoulder.` |
| 3 | **Right side** | `Turned 90 degrees so her RIGHT side faces the camera, looking straight ahead along her own line, not at the camera. Her long hair falls down her back behind the shoulder.` |
| 4 | **Back** | `Turned fully away from the camera, showing her long black hair falling smooth and straight to mid-back, the back of the kurta and trousers, and the heels of her slippers.` |
| 5 | **Three-quarter** | `Body turned about 45 degrees to camera-left, head turned gently toward the camera, eyes to the lens, soft warm expression.` |
| 6 | **Seated on a sofa** | `Seated naturally on a plain light beige fabric three-seater sofa with no patterned cushions, angled slightly to the camera, upright but relaxed, knees together, feet flat on the floor, hands resting gently in her lap, looking toward the camera with a gentle warm expression. Whole figure and sofa in frame.` |

**Negative prompt (every view):**
```
different person, altered face, new face, beautified, airbrushed, heavy makeup, skin whitening, younger, older,
taller, slimmer, curvier, fashion-model proportions, elongated legs, different hairstyle, side part, hair tied up, bun,
braid, short hair, hair over shoulders in front, different hair colour, beige kurta, white kurta, patterned kurta,
heavy embroidery, sari, dupatta, western clothing, jeans, heels, sneakers, bare feet, extra jewellery, bangles,
nose ring, bindi, logo, text, label, watermark, patterned sofa, dynamic pose, tilted head, cropped feet, cropped head,
wide-angle distortion, different background, harsh shadows, mirrored image, extra fingers, deformed hands
```

## Where turnarounds usually go wrong
- **Hair length and fall.** Long hair is the thing most likely to change between views: mid-back in one, waist length in another, falling over a shoulder in a third. It should reach the same point on her back in the side and back views, and stay behind her shoulders.
- **The centre part.** Check it from the three-quarter and front; it mustn't drift into a side part.
- **Peach drift.** Pastel peach slides toward pink, orange or beige under different light. Compare all six views side by side; kurta and trousers must be the same peach, and match the anchor.
- **Kurta length and sleeves.** It's calf length with three-quarter sleeves in every view. Generators often shorten it to the knee or change the sleeves.
- **Height and scale.** Every standing view should be the same figure height in the frame. Line up head tops and feet.
- **Seated pose.** Sitting compresses the body; check her proportions, that the kurta drapes naturally over her knees, and that the sofa is plain and unbranded.
- **Profiles mirrored.** A centre part doesn't flip, but faces are slightly asymmetric. If the two side views look like exact mirror images, one was flipped: regenerate it.
- **Hands.** Count the fingers in every view.

## Approve each view
Compare it with the face anchor and the body anchor side by side:
- [ ] Same face (where visible), skin tone and makeup
- [ ] Hair long, black, centre part, behind the shoulders, the same length in every view
- [ ] Same height, build and proportions as the body anchor
- [ ] Same peach kurta (calf length, three-quarter sleeves) and matching peach trousers
- [ ] Beige flat slippers; gold studs only; no logos
- [ ] Same light grey background, light direction and soft floor shadow
- [ ] Side views are not mirror images of each other
- [ ] Natural hands with five fingers

## Assembling the sheet
Name the approved files `1_front.png`, `2_left_side.png`, `3_right_side.png`, `4_back.png`, `5_three_quarter.png`, `6_seated_sofa.png` in one folder, then run:

```
python3 characters/tools/make_grid.py <folder> amina_turnaround.png --aspect 2:3 --fit pad
```

`--fit pad` keeps every figure whole and fills any spare space with each image's own studio grey. For a single-row strip, add `--cols 6 --rows 1`.
