# SpendSlip: Scene References

Shot-by-shot references for the scenes with characters. Each scene sheet uses the **locked** character sheets (`characters/`) and location sheets (`locations/`). Nothing in a scene sheet overrides them.

## Story calendar
| Scene | Day | Time | Where | What happens |
|---|---|---|---|---|
| **01 Salary morning** | 1st of the month | about 7:00 | Bedroom | Faisal wakes, sees "Salary credited", smiles with relief. **Video plan:** `01_SALARY_MORNING_VIDEO.md` (7 s, 9:16, Malayalam line) |
| **02 The parcel** | Around the 19th | Early evening | Living room (Evening light) | Faisal opens a delivered parcel and browses for more |
| **03 Low balance** | 20th | Late night (about 23:40) | Living room (Night light) | Faisal checks his balance: confusion, then worry and disbelief |
| **04 Amina notices** | 20th, moments later | Late night | Living room (Night light) | Amina sits beside him; he looks up from the phone toward her |
| **04b At the supermarket** | Early the next month, weekend | Late morning | Supermarket (`locations/supermarket/SUPERMARKET.md`) | Faisal shops for groceries, relaxed and choosing carefully: the start of his new habit |
| **05 Recording the groceries** | Early the next month, weekend afternoon | Afternoon | Dining area (Day light) | Faisal logs his grocery spend in SpendSlip: focused, then a small satisfied smile |
| **06 The monthly summary** | End of the next month | Early evening | Dining area (Golden hour) | Faisal shows Amina the SpendSlip summary; they plan next month together |
| **07 Ending** | Right after scene 06 | Early evening | Dining area (Golden hour) | A happy, playful moment; final shot on the phone; brand end card |

## Photographic look (add to every prompt)
The target is **real, candid lifestyle photography**, like a premium stock or commercial photo shoot: real camera, real light, real skin. Add this block to the end of every image and video prompt:

```
Candid lifestyle commercial photograph, shot on a full-frame camera with an 85mm f/1.8 lens, natural available light, shallow depth
of field with soft creamy background bokeh, true-to-life colours, gentle contrast, natural skin texture with pores and fine detail,
realistic fabric texture, sharp focus on the eyes, subject naturally mid-moment (not posing for the camera), authentic everyday
atmosphere, premium advertising photography, photorealistic, 4K.
```

**Avoid (add to every negative prompt):** `illustration, cartoon, 3d render, CGI, plastic skin, airbrushed, over-smoothed, oversaturated, HDR look, studio-posed, stiff pose, stock-photo smile at camera, uncanny`

**Reference images:** a real photo you like (such as a stock image) is fine as a **style reference** for light, colour and depth of field. Don't use a stock photo's **person** as Faisal or the photo itself in the film unless it's licensed for that use. Faisal's face always comes from his own anchor.

## Rules for every scene
1. **Start from the approved empty location plate** for the same camera setup and lighting state (day, evening or night). Don't generate the room again.
2. **Add the characters into the plate** with their identity anchors attached (face anchor plus the matching full-body or turnaround view):
   - image editing: "Add Faisal, the man in reference image 1, sitting on the sofa…";
   - or inpaint the region where the character goes, with InstantID / PuLID on the face anchor;
   - or generate with the plate as a structure/depth reference plus a character reference.
3. **Two characters: add one at a time.** Add Faisal, approve him, then add Amina into that approved image. Generating both together blends their faces.
4. **Hands and phones:** inspect every hand at full size; fix fingers and phone shape by inpainting just the hand. Keep the phone the right size (about 15 cm tall, smaller than his palm-to-fingertip length).
5. **Phone screens are black in every generated image.** The designed screens in `scenes/screens/` are composited afterwards:
   ```
   python3 characters/tools/place_screen.py <still.png> scenes/screens/<screen>.png <out.png> TLx,TLy TRx,TRy BRx,BRy BLx,BLy
   ```
   (corners of the visible screen, clockwise from top-left). For video, corner-pin and planar-track the same graphic per frame.
6. **Use the expression sheets as acting references:** attach the matching expression panel when asking for an expression.
7. **Approve every shot** with the character's checklist **and** the location's checklist.
8. **Video:** animate image-to-video from approved stills only, with small, natural motion. Don't describe a character or room from text alone.

## Phone screens (in `scenes/screens/`)
| File | Used in | Shows |
|---|---|---|
| `salary_notification.svg` / `.png` | Scene 01, shot 3 | Lock screen, 7:02, "Salary credited: AED 9,500.00" from a generic "Bank" |
| `salary_notification_anim.mp4` | Scene 01 video | 5 s, 24 fps, 1180 × 2556: the screen is black for 0.5 s, wakes, and the notification eases in at about 1.0 s, then holds |
| `shopping_app.svg` / `.png` | Scene 02, shot 3 | A generic shopping app with **no text or brand**: search, banner, product tiles (sneaker, watch, bag, perfume) |
| `low_balance.svg` / `.png` | Scene 03, shot 4 | A generic dark-theme banking app, 23:41: "Available balance AED 312.40", "3% of this month's salary left · 10 days to payday", and the month's spending (online shopping, restaurant, fuel, groceries, card) |

**SpendSlip screens (scenes 05–07) are not in this folder:** no app screenshot has been supplied, so those phones are generated black and the **real** SpendSlip screens are composited in the edit.

All amounts, dates and wording are placeholders: edit the `.svg` in any text editor or vector app, then re-export at 1179 × 2556. No real bank, card or app is named or imitated. **No SpendSlip screen appears in these scenes.**

## Faisal's phone (one phone for the whole film)
A **black generic smartphone**, slim, rounded corners, plain dark matte case, no logo. The Friend's phone is different: a **navy blue case** (see the cafeteria sheet).

## Footwear at home
The apartment has a shoe cabinet by the door, so at home everyone is **barefoot or in plain home slippers**: Faisal in **plain dark grey slippers**, Amina in her **beige home slippers**. No sneakers or office shoes indoors.

## Previews
| Salary notification | Shopping app | Low balance |
|---|---|---|
| ![Salary notification](previews/salary_notification.png) | ![Shopping app](previews/shopping_app.png) | ![Low balance](previews/low_balance.png) |

**End card** (`end-card/end_card.png`, 3840 × 2160; the logo goes in the empty centre):

![End card](previews/end_card.png)
