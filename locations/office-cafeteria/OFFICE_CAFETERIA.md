# LOCATION: Office Cafeteria (Abu Dhabi)

**Production:** SpendSlip (Malayalam cinematic advertisement)
**Scene use:** Faisal and his friend talking at work; the friend shows Faisal SpendSlip on his phone.
**Status:** LOCKED. The same room, furniture, counter, windows and lighting in every cafeteria shot.

A realistic, modern employee cafeteria inside a UAE company building: clean and moderately sized, on a mid-level floor, with a view of other city buildings.

## 1. Layout (locked)
A room of about 14 × 9 m.

| Side | What's there |
|---|---|
| **Left wall** (in the wide shot) | **Floor-to-ceiling glass windows** with a view of Abu Dhabi office towers |
| **Back wall** | The **food counter**: a coffee machine, a glass-door beverage fridge, a small hot-food display, a tray rail |
| **Right wall** | White wall with a long **light-wood slatted panel**, two large potted plants, a water dispenser |
| **Floor** | Rows of **four-seat** tables (centre) and **two-seat** tables (along the windows) |
| **Hero table** | A **two-seat table by the window**, the **third from the back**. This is where Faisal and his friend talk |

## 2. Locked design
| Item | Specification |
|---|---|
| Walls and ceiling | White walls, the light-wood slatted feature panel on the right; white ceiling with **linear LED lights** and a few **warm pendant lights** over the counter |
| Floor | Light grey polished concrete-look vinyl |
| Tables | **White laminate tops with light-oak edges**, slim black metal legs. Four-seaters about 120 × 80 cm; two-seaters about 70 × 70 cm |
| Chairs | **Simple contemporary moulded chairs in warm grey**, light-oak legs |
| Counter | A white quartz counter top on a **light-oak front**; a **stainless-steel bean-to-cup coffee machine** (no brand); a **glass-door beverage fridge** with plain unlabelled bottles; a hot-food display with covered trays; stacked white cups |
| Windows | Floor-to-ceiling glass with **thin black mullions**, light **sheer roller blinds** half raised |
| View | **Abu Dhabi office towers and a little sky**, softly out of focus, mid-day haze |
| Decor | Two large potted plants (fiddle-leaf fig, olive), a few small succulents on the window ledge; **no signs, no posters, no company name** |

## 3. Hero props (locked)
- **On the hero table** (close-up, view 3):
  - **two white ceramic coffee cups** on saucers, one with a latte-art milk top, one half-finished;
  - **a smartphone** lying face up with its **screen off**;
  - a folded paper napkin.
- **The phone is the Friend's phone**, the one he shows Faisal. It must look **different from Faisal's phone** (the black phone in the bedroom): a generic slim phone in a **plain navy blue case**, with no logo.
- **Screen black in every plate.** The SpendSlip app screen is **composited in post** from the real UI; generated screens produce fake text and can't be used.

## 4. People in the background
- **A few office workers in the distance**, **softly out of focus**: two at a far table, one at the counter.
- Faces never sharp, no one looking at camera, **outfits that don't resemble Faisal's (light blue shirt) or the Friend's (light grey shirt)**: e.g. a white abaya, a dark suit, a beige blouse.
- **No main characters** in the reference plates.

## 5. Lighting (locked)
- **Midday:** soft **natural daylight** from the left windows, diffused by the sheer blinds, mixed with **warm indoor light** from the counter pendants and neutral LED fill.
- **Skin-tone friendly:** soft, flattering, no green fluorescent cast, no hard sun patches on the tables.
- Realistic reflections in the glass and on the coffee machine steel; soft shadows.

## 6. Camera setups (locked)
| # | View | Position | Lens | Shows |
|---|---|---|---|---|
| **1** | **Wide establishing** | Front-right corner, about 1.6 m high, looking diagonally across | 24mm | Rows of tables, the windows and city view on the left, the counter in the back, distant soft workers. **This is the location reference image** |
| **2** | **Hero table: medium** | About 2.5 m from the hero table, seated-eye height (about 1.2 m) | 35–50mm | The two-seat window table with two empty chairs facing each other, coffee cups and the phone on the table, the window and city view behind |
| **3** | **Table close-up** | Over the table edge, about 40° down | 85mm, shallow depth of field | The two coffee cups, the phone (screen black), napkin, the wood edge of the table, window light |
| **4** | **Counter and windows** | From the right side, looking toward the back-left corner | 28–35mm | The food counter, coffee machine, beverage fridge, pendants, and the glass windows meeting the counter wall |

All: 16:9.

## 7. Generation prompt: wide establishing (view 1)

**Positive prompt**
```
Photorealistic cinematic interior location photograph of a modern employee cafeteria inside a UAE company building in Abu Dhabi,
wide 24mm lens, camera in the corner at eye level looking diagonally across the room, 16:9.
Clean, modern, moderately sized room. Rows of four-seat tables in the centre and two-seat tables along the windows, white laminate
table tops with light oak edges and slim black metal legs, simple contemporary moulded chairs in warm grey with light oak legs.
Floor-to-ceiling glass windows with thin black mullions and half-raised sheer roller blinds along the left wall, with a softly
out-of-focus view of Abu Dhabi office towers. At the back, a food counter with a white quartz top and light oak front, a stainless steel
coffee machine with no brand, a glass-door beverage fridge with plain unlabelled bottles, a hot-food display, stacked white cups,
warm pendant lights above the counter. White walls, a light wood slatted feature panel on the right, large potted plants,
light grey polished floor, linear LED ceiling lights.
A few office workers far in the background, softly out of focus, faces not visible.
Soft natural daylight from the windows mixed with warm indoor light, flattering skin-tone-friendly lighting, realistic glass reflections
and soft shadows. Authentic UAE workplace atmosphere, premium cinematic advertisement quality, 4K photorealistic detail.
```

**Negative prompt**
```
readable text, logo, company name, signage, posters, branded coffee machine, branded drinks, labels, price boards, people in the foreground,
sharp faces, people looking at camera, light blue shirt, light grey shirt, crowded, messy, dirty trays, fluorescent green light,
harsh sunlight patches, dark moody lighting, luxury hotel, food court, fast-food chain, cartoon, illustration, 3d render, CGI look,
oversaturated, fisheye distortion, tilted verticals, blurry
```

## 8. Prompts for views 2–4 (attach the approved view 1 as a reference)
Start each with: `The same office cafeteria as the attached reference image: identical tables, chairs, windows, city view, counter, coffee machine, fridge and midday light. No readable text, no logos.` Then add:

| # | Add |
|---|---|
| **2** | `Medium shot of a two-seat table by the window, two warm grey chairs facing each other ready for two colleagues to sit and talk, two white coffee cups and a smartphone in a plain navy case lying face up with a black screen on the table, the glass window and softly out-of-focus Abu Dhabi towers behind, soft daylight. 40mm lens, seated eye height, 16:9.` |
| **3** | `Close-up of the hero table: two white ceramic coffee cups on saucers, one latte with milk foam art and one half-finished, a smartphone in a plain navy blue case lying face up with its screen off and black, a folded paper napkin, the white table top with its light oak edge, soft window daylight, shallow depth of field. 85mm lens, about 40 degrees down, 16:9.` |
| **4** | `View toward the food counter and the windows: white quartz counter with light oak front, stainless steel coffee machine with no brand, glass-door beverage fridge with plain unlabelled bottles, hot-food display, warm pendant lights, the floor-to-ceiling windows meeting the counter wall, one office worker softly out of focus at the counter. 32mm lens, eye level, 16:9.` |

## 9. Keeping the cafeteria the same
1. Generate **view 1** first; pick one from 8–12 options. **This is the cafeteria anchor.**
2. Generate views 2–4 with the anchor as an image reference; check window side (left in view 1), counter, chairs and table tops.
3. **The phone screen stays black in every plate.** The SpendSlip UI goes in during editing.
4. For character scenes, put Faisal and the Friend in at the **hero table** (Faisal: light blue shirt, rolled sleeves; Friend: light grey shirt, buttoned cuffs), using their own sheets.
5. For video, start every clip from an approved still.

## 10. Continuity checklist
- [ ] Windows on the left of the wide shot, city towers outside, sheer blinds half raised
- [ ] White tables with oak edges, warm grey chairs
- [ ] Counter at the back: coffee machine, beverage fridge, hot-food display, warm pendants
- [ ] Hero table: two-seater by the window, third from the back
- [ ] Two white cups and the **navy-cased** phone, screen black
- [ ] Background workers soft, distant, not in light blue or light grey shirts
- [ ] Midday daylight mixed with warm interior light
- [ ] No readable text, no logos, no main characters in the plates
