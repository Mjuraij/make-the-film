# FAISAL: Wardrobe Reference Sheet: Workplace Outfit

**Identity sources:** Faisal's approved anchor portrait (`faisal_anchor`) and his approved full-body turnaround views (`FAISAL_TURNAROUND.md`).
**Rule:** only the clothes change. Face, beard, hair, skin tone, height, build and posture stay exactly as in his turnaround.
**Where it's worn:** his workplace scenes. He's an ordinary working professional at a UAE hospital or office, neat and practical, not a fashion look.

## Locked workplace outfit
| Item | Specification |
|---|---|
| Shirt | Light blue (soft sky / pale Oxford blue) formal long-sleeve shirt, plain solid fabric (cotton poplin or Oxford), regular fit, point collar, **top button open, no tie** |
| Sleeves | Rolled neatly 2–3 turns to **just below the elbow**, both sleeves the same height |
| Tuck | Neatly tucked in all round, with a smooth waist |
| Trousers | Black formal flat-front trousers, straight fit, full length, a slight break over the shoes |
| Belt | Plain black leather belt, simple silver-tone buckle, no logo |
| Shoes | Simple black leather formal shoes (plain Derby or Oxford), lightly polished, black socks |
| Branding | **No logos anywhere**: no shirt emblem, no buckle logo, no shoe branding |
| Accessories | None. No watch, no tie, no ID badge (unless the script adds a badge, in which case use a blank card with no readable text in every workplace shot) |

## How to make it without Faisal changing

The safest route is to **change only the clothes on images that are already approved**, rather than generating Faisal fresh:

| # | View | Start from | Method |
|---|---|---|---|
| 1 | **Full-body front** | Turnaround view 1 (front) | Clothing edit only. Approve it: this is the **workplace body anchor** |
| 2 | **Full-body side** | Turnaround view 2 (left profile) | Clothing edit only |
| 3 | **Full-body back** | Turnaround view 4 (back) | Clothing edit only |
| 4 | **Three-quarter** | Turnaround view 5 (three-quarter) | Clothing edit only |
| 5 | **Head and shoulders** | The anchor portrait | Clothing edit only (the navy polo becomes the light blue shirt collar) |
| 6 | **Seated office pose** | New pose from the face anchor + workplace body anchor | Pose generation (see below) |

Because views 1–5 start from approved images, his face, body and stance are already correct. The model only redraws the fabric.

Tools:
- **ChatGPT / Gemini image editing:** upload the source view and the prompt; say "change only the clothing".
- **Midjourney:** Vary (Region) over the clothing only, leaving the head and hands unselected.
- **Flux / SDXL:** inpaint with a mask over the clothing only (neck down to the shoes, excluding hands), plus InstantID / PuLID on the face anchor for view 6.

## Clothing-edit prompt (views 1–5)

```
Edit the attached photograph of Faisal. Change ONLY his clothing. Keep his face, beard, hair, skin tone, body shape,
height, pose, hands, camera angle, framing, background and lighting exactly as they are.
New clothing: a plain light blue formal long-sleeve shirt with a point collar, top button open, no tie, sleeves
neatly rolled two to three turns to just below the elbow, shirt neatly tucked into plain black flat-front formal trousers,
a plain black leather belt with a simple silver-tone buckle, and simple black leather formal shoes with black socks.
No logos on any item. Realistic cotton fabric texture with natural creases at the elbows and waist.
Ordinary, neat UAE office/hospital working professional look. Photorealistic.
```

## Seated office pose prompt (view 6)

```
Full-body photograph of Faisal, the same man as in the attached reference images: identical face, medium-brown skin,
short black hair with a subtle left side part, full neatly trimmed 8–10 mm black beard and moustache, average build.
Wearing exactly the workplace outfit in the attached full-body reference: plain light blue long-sleeve shirt, sleeves
rolled just below the elbow, top button open, no tie, tucked into black formal trousers with a plain black leather belt,
black leather formal shoes, no logos.
He sits on a simple black office chair, facing camera at a slight three-quarter angle, upright but relaxed, both feet flat
on the floor, forearms resting lightly on his thighs, hands loosely together, looking toward the camera with a
neutral relaxed expression. Whole figure and chair in frame.
Neutral light grey seamless studio background with a soft floor shadow, soft natural studio lighting,
eye-level camera, photorealistic, realistic fabric texture, accurate anatomy and hands.
```

**Negative prompt (every view):**
```
different person, altered face, new face, beautified, airbrushed, skin whitening, younger, older, taller, slimmer,
different hairstyle, different beard, clean shaven, tie, blazer, suit jacket, vest, navy polo, patterned shirt, white shirt,
dark blue shirt, short sleeves, sleeves rolled above the elbow, unbuttoned shirt, untucked shirt, grey trousers, jeans,
brown shoes, sneakers, logo, text, label, watermark, readable ID badge, lanyard, watch, hands in pockets,
different background, harsh shadows, mirrored image, extra fingers, deformed hands, cropped feet
```

## Where wardrobe sheets usually go wrong
- **Shirt colour drift.** Light blue slides toward white under bright light or toward darker blue in shadow. Compare all six views side by side; they must be the same blue.
- **Sleeve height.** Rolled sleeves drift between views: one at the elbow, one at mid-forearm. Both sleeves sit just below the elbow in every view.
- **The edit leaking into the face.** Image editors sometimes redraw the face along with the clothes. Compare every face with the anchor; if it has changed at all, redo the edit with the face excluded.
- **Back view:** the shirt yoke and tuck should be smooth, with no logo tag at the collar.
- **Seated pose:** sitting compresses the body. Check that his legs and torso are still in proportion, his trousers ride up naturally to show black socks, and the chair is plain and unbranded.

## Approve each view
- [ ] Face, beard, hair and skin tone identical to the anchor
- [ ] Height, build and posture identical to the matching turnaround view
- [ ] Same light blue shirt in every view, top button open, no tie
- [ ] Both sleeves rolled just below the elbow
- [ ] Shirt tucked; black belt, trousers and shoes
- [ ] No logos, badges or accessories
- [ ] Same light grey background and lighting as the turnaround
- [ ] Natural hands with five fingers; not mirrored

## Assembling the sheet
Name the approved files `1_front.png`, `2_side.png`, `3_back.png`, `4_three_quarter.png`, `5_portrait.png`, `6_seated.png` in one folder, then run:

```
python3 characters/tools/make_grid.py <folder> faisal_wardrobe_work.png --aspect 2:3 --fit pad
```
