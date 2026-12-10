# LOCATION: Faisal's Apartment: Living Room at Night

**This is not a new location.** It's the **same room** as `FAISAL_APARTMENT.md`: the same plan, furniture, walls, curtains, plants, clock, photos and positions. **Only the lighting changes.**
**Mood:** peaceful but slightly tense; for an emotional family scene.

## 1. What changes at night (and nothing else)
| | Day (master) | Night |
|---|---|---|
| Curtains | Drapes open, sheers drawn | **Beige drapes drawn** on both windows, leaving a **narrow gap (about 30 cm) at the living-room window**, through which soft **out-of-focus city lights** show |
| Key light | Daylight through the sheers | **Floor lamp** (east end of the sofa) and **table lamp** (west end), warm 2700K |
| Fill | Bright ambient | **Low**: ceiling lights **off** in the living area; the dining pendant / ceiling light **dimmed to about 20%** so the dining area reads in the background |
| Shadows | Soft, open | **Deeper, gentle shadows** in the corners and behind the dining table; pools of warm light around the sofa. Slightly moody, never dark or horror-like |
| Outside | Daylight | Night: **soft bokeh city lights** in warm and cool points, the dark blue sky |

**Skin-tone note:** the lamps sit at the sofa ends, so faces on the sofa get soft, warm, flattering side light. Keep it warm, but not orange.

## 2. Coffee table at night (locked)
On the light-oak coffee table, from left to right as seen from camera C:
- **Faisal's phone**: the **black generic phone** from the bedroom (plain dark case, no logo), **face up, screen black** (any screen is composited in post).
- **A cup of tea** (plain white mug) about half full.
- The **small tray** with the ceramic bowl (as in the day master), and **a couple of folded papers / envelopes** (bills; plain, nothing readable).
- The magazines on the lower shelf.

## 3. Camera setups (all from the locked plan)
| # | Requested view | Plan setup | Lens | Shows |
|---|---|---|---|---|
| **1** | Wide: sofa, coffee table and dining area | **A** (NE corner looking SW) | 24mm | The sofa in lamp light (left), the coffee table, the dining table dim in the background, the wall clock, the entrance |
| **2** | Medium from the sofa toward the window | **E** (new: in front of the sofa at seated height, looking north) | 35mm | The coffee table in the foreground, the drawn beige drapes with the gap of city lights, the snake plant, warm lamp spill |
| **3** | Coffee table and phone: close-up | Between **C** and **E**, over the table | 85mm, about 40° down, shallow depth of field | The phone (screen black), the mug of tea, the envelopes, warm lamp light and soft shadows |
| **4** | Reverse: dining table and interior | **D** (centre, looking west) | 28–35mm | The dining table and four chairs under dim light, the wall clock, the kitchen opening with a faint warm light, the sofa lamp glow at the edge of frame |

## 4. How to make it
1. **Don't generate a new room.** Take each approved **day** image (master A, D, and so on) and **edit only the lighting and curtains** (image editor / img2img at low strength / relight tools).
2. For views without a day image yet (E and the close-up), generate them from the **day master as an image reference** and the night prompt below, and check every item against the plan.

**Night edit prompt (for any approved day view)**
```
Same room, same camera, same furniture and positions: change only the time and lighting to night. Draw the beige drapes closed on both
windows, leaving a narrow gap at the living-room window with soft out-of-focus night city lights outside. Turn off the daylight and the
living-room ceiling lights. Warm 2700K light from the floor lamp and table lamp at the two ends of the sofa, a dim warm light over the
dining table, deep gentle shadows in the corners, pools of warm light around the sofa. Peaceful but slightly tense cinematic family-drama
mood, natural skin-tone-friendly light, realistic materials and shadows, photorealistic 4K. No people, no text.
```

**Negative prompt**
```
people, text, logo, readable phone screen, lit phone screen, fake app interface, daylight, bright ceiling lights, blue moonlight,
horror, very dark, underexposed, crushed blacks, neon, coloured light, orange cast, different furniture, different layout, moved sofa,
different curtains, different wall colour, mirrored room, cartoon, CGI look, blurry
```

## 5. Continuity checklist
- [ ] The same room as the day master: furniture, walls, clock, photos and plants all in place
- [ ] Beige drapes drawn, with the narrow city-light gap at the living window
- [ ] Floor lamp and table lamp on; living ceiling lights off; dining light dim
- [ ] Coffee table: black phone (screen black), white mug, envelopes, tray
- [ ] Warm, soft, slightly moody; faces would read naturally
- [ ] No people, no readable text, no phone interface
