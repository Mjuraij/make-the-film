# SCENE 05: Recording the Groceries (first SpendSlip use)

**When:** a weekend afternoon, early the next month (after scene 04). **Where:** the apartment dining area, **Day** lighting (`locations/faisal-apartment/FAISAL_APARTMENT.md`).
**Who:** Faisal. **Outfit:** navy polo, charcoal trousers, plain dark grey home slippers.
**Story beat:** back from the supermarket, he logs the spend in SpendSlip straight away: focused, comfortable, then a small satisfied smile.

## SpendSlip screen
**No SpendSlip screenshot has been supplied to this session yet**, so in every shot **the phone screen is generated black**, at the correct perspective. The **real SpendSlip screens are composited in the edit**:
```
python3 characters/tools/place_screen.py <still.png> <spendslip_screenshot.png> <out.png> TLx,TLy TRx,TRy BRx,BRy BLx,BLy
```
Screens needed from the real app: (1) the add-expense screen with the amount being typed, (2) the category / receipt step, (3) the "saved" confirmation. Never generate or redraw the app.

## Props (locked)
- **Two reusable grocery bags** (UAE supermarkets use reusable or paper bags): one **plain olive-green fabric bag**, one **plain kraft paper bag**, **no logos or print**. Visible: a baguette or Arabic bread, a bunch of bananas, a carton of milk (plain, no readable label), tomatoes, a box of eggs.
- **A supermarket receipt**: a long white thermal paper slip, slightly curled, lying flat beside the phone. Text **blurred / not legible** in every shot (a close-up should show only soft grey lines).
- **Faisal's black phone**.
- Dining table dressed as in the master (runner, fruit bowl moved to one side).

## Blocking (locked)
- Faisal sits at the dining table in the **north-east chair** (his back to the dining window, facing south toward camera F). The bags sit on the table to his right (camera-left), the receipt in front of him.
- He takes the phone from his trouser pocket, opens the app, glances at the receipt, types the amount with his **right thumb**, the phone in his **left hand**.
- Window light from behind him gives a soft **rim light**; the room's daylight fills his face.

## Shots
| # | Shot | Camera | Lens | Frame | Acting |
|---|---|---|---|---|---|
| **1** | **Wide** | Apartment setup **F** (from the south, looking north) | 24–28mm | The dining table with Faisal, the bags and receipt, the window behind, the living area at the edge of frame | Settling in, taking the phone out |
| **2** | **Medium: phone in hand** | Setup F, closer | 35–50mm | Waist up, the phone in his hands, a bag beside him | Calm, interested, glancing from the receipt to the phone |
| **3** | **Close-up: fingers on the phone** | Low and to his right, near the table edge | 85–100mm, shallow depth of field | His thumb on the screen, the receipt soft in the foreground | Steady, natural typing; **screen black in the generation** |
| **4** | **Over-the-shoulder: the screen** | Behind and above his **right shoulder** (between his chair and the window) | 50mm | His shoulder soft in the foreground, the phone sharp, the screen square to camera, the receipt below | **Screen black**; the real SpendSlip screen is composited here |
| **5** | **Close-up: satisfied smile** | Setup F, tight | 85mm, shallow depth of field | Head and shoulders, the window glow behind him | A **small satisfied smile** after saving, a light exhale |

**Expressions:** Faisal's **Thoughtful** panel (focused, shots 2–3) and **Confident** panel (shot 5).

## Prompts (add to the Day plate for setup F + identity anchors)
Shared start: `Add Faisal, the man in the attached identity reference, to this exact apartment photograph. Keep the dining table, chairs, walls, curtains, furniture and daylight exactly as they are. Keep Faisal identical to the reference: face, beard, hair, skin tone, body proportions. He wears a plain navy blue polo shirt, dark charcoal trousers and plain dark grey home slippers.`

| # | Add |
|---|---|
| 1 | `He sits at the dining table in the far chair with his back to the window, a plain olive-green fabric grocery bag and a plain kraft paper bag with bread, bananas, milk and tomatoes on the table, a long white supermarket receipt in front of him, taking his black phone out of his pocket. No logos.` |
| 2 | `Waist-up shot, he holds the black phone in his left hand and glances at the receipt, calm and interested, soft window rim light. The phone screen faces away from the camera.` |
| 3 | `Close-up of his right thumb tapping the black phone screen, the phone in his left hand, the screen completely black, the curled white receipt softly out of focus in the foreground with unreadable faint lines. Realistic hands with five fingers. 100mm look, shallow depth of field.` |
| 4 | `Over-the-shoulder shot from behind his right shoulder: the black phone held in his left hand with the screen facing the camera squarely and completely black, his shoulder softly out of focus, the receipt and grocery bags on the table below. Realistic hands.` |
| 5 | `Close-up portrait, a small satisfied smile, calm and relaxed, soft window light behind him, natural skin texture, 85mm look, shallow depth of field.` |

**Negative (all shots):** `different person, altered face, beautified, skin whitening, different beard, different hair, different shirt, readable receipt, readable text, prices, logo, supermarket logo, branded bags, plastic bags, branded packaging, lit phone screen, app interface, fake app, extra fingers, distorted hands, warped phone, mirrored image, different room`

## Checks
- [ ] Faisal matches his anchor; navy polo, charcoal trousers, grey slippers
- [ ] Dining table, chairs and window as in the plan (setup F)
- [ ] Bags plain, receipt unreadable, no logos
- [ ] Hands natural; phone right size; screen black and square to camera in shot 4
- [ ] Expressions: focused and calm, then a small satisfied smile
