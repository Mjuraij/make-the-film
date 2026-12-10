# SCENE 06: The Monthly Summary

**When:** end of the next month, early evening. **Where:** the apartment dining area, **Golden hour** lighting (`locations/faisal-apartment/FAISAL_APARTMENT.md`).
**Who:** Faisal and Amina.
- **Faisal:** navy polo, charcoal trousers, grey home slippers.
- **Amina:** pastel peach kurta and matching peach trousers, beige home slippers, gold studs, hair loose behind her shoulders.

**Story beat:** Faisal shows Amina the monthly summary in SpendSlip. She's interested, a little surprised by one category he points out, then happy and reassured as they plan next month together.

## SpendSlip screen
**No screenshot supplied yet**: the phone screen is **black in every generated shot**, and the **real SpendSlip monthly report** is composited in the edit (`place_screen.py`). **No invented reports or charts.** Screens needed: the monthly summary, and the category breakdown with the over-budget category highlighted.

## Blocking (locked)
- **Both sit on the north side of the dining table, side by side**, backs to the dining window, facing south (toward camera F):
  - **Faisal** in the **north-east chair** (camera-left in F), the same chair as scene 05;
  - **Amina** in the **north-west chair** (camera-right in F), turned a little toward him.
- Faisal holds the phone in his **left hand**, tilted toward Amina; he **points at the screen with his right index finger** for the over-budget category.
- Golden glow through the window **backlights both of them**: warm rims on their hair and shoulders.
- Table: the runner and fruit bowl, two cups of tea.

## Shots
| # | Shot | Camera | Lens | Frame | Acting |
|---|---|---|---|---|---|
| **1** | **Wide** | Apartment setup **F** | 24–28mm | Both at the table, side by side, the glowing window behind, the living area at the edge | Leaning in together over the phone |
| **2** | **Medium two-shot: explaining** | Setup F, closer | 35mm | Both waist up, the phone between them | Faisal calm and confident with a slight smile, explaining; Amina attentive |
| **3** | **Over-the-shoulder: the report** | Behind and between their shoulders (from the window side), slightly high | 50mm | Their shoulders soft either side, the phone sharp and square to camera, his finger pointing at the screen | **Screen black**; the real monthly report is composited here |
| **4** | **Close-up: Amina** | Setup F, slightly camera-left (Faisal's side) | 85mm, shallow depth of field | Amina's face three-quarter, looking down at the phone | Interested, **slight surprise** (eyebrows lift) at the category, then easing |
| **5** | **Close-up two-shot: both smiling** | Setup F | 85mm, shallow depth of field | Both faces close together, the window glow behind | Natural smiles, discussing next month; Amina reassured, Faisal in control |

**Expressions:** Faisal's **Confident** panel; Amina's **Curious** (shot 4), **Listening** and **Happy** (shot 5) panels.

## How to make the two-character shots
1. Start from the approved **golden-hour plate for setup F**. Add **Faisal first** (approve him), then **add Amina** into that approved image.
2. Close-ups: generate the person in focus with their own anchor; the other is a soft shoulder only.
3. Check both faces separately against their own sheets.

## Prompts
Shared start: `This exact apartment dining area at golden hour: same table, chairs, walls, window and warm backlight. Faisal (reference image 1) and Amina (reference image 2), each identical to their reference: faces, hair, skin tones and body proportions. Faisal wears a plain navy blue polo shirt and dark charcoal trousers. Amina wears a simple pastel peach Kerala-style cotton home kurta with three-quarter sleeves, matching peach trousers and small gold stud earrings, long black hair with a centre part falling behind her shoulders.`

| # | Add |
|---|---|
| 1 | `They sit side by side at the far side of the dining table with their backs to the glowing window, Faisal on the left, Amina on the right, leaning in together to look at his black phone, two cups of tea on the table, warm golden rim light on their hair and shoulders.` |
| 2 | `Medium two-shot, Faisal holds the black phone in his left hand tilted toward Amina and explains calmly with a slight confident smile; Amina listens attentively. The screen faces away from the camera.` |
| 3 | `Over-the-shoulder shot from behind and between them, slightly high: the black phone in Faisal's left hand with the screen facing the camera squarely and completely black, his right index finger pointing at the screen, their shoulders softly out of focus on either side. Realistic hands with five fingers.` |
| 4 | `Close-up of Amina's face, three-quarter view, looking down at the phone with interest and slight surprise, eyebrows lifting a little, warm golden rim light, Faisal's shoulder softly out of focus. 85mm look, shallow depth of field.` |
| 5 | `Close two-shot of both faces, smiling naturally as they talk about next month's budget, Amina reassured and happy, Faisal calm and confident, warm golden backlight. 85mm look, shallow depth of field.` |

**Negative (all shots):** `different people, altered faces, merged faces, the two faces looking alike, beautified, skin whitening, different hair, side part on Amina, beige kurta, different clothes, lit phone screen, app interface, fake chart, invented report, readable text, numbers, logo, watermark, exaggerated expressions, extra fingers, distorted hands, warped phone, mirrored image, different room`

## Checks
- [ ] Both faces match their own anchors, checked separately
- [ ] Faisal camera-left (north-east chair), Amina camera-right (north-west chair) in every setup F shot
- [ ] Golden-hour backlight from the dining window; same table and chairs
- [ ] Phone screen black and square to camera in shot 3; finger natural
- [ ] Amina's surprise is slight; the scene ends warm and reassured
