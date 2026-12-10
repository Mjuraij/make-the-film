# LOCATION: Restaurant (Abu Dhabi)

**Production:** SpendSlip (Malayalam cinematic advertisement)
**Scene use:** friends having dinner after work.
**Status:** LOCKED. The same room, furniture, table, food and lighting in every restaurant shot.

A comfortable, mid-range, casual modern restaurant in Abu Dhabi serving Kerala and Arabic food: the kind of place colleagues go after work. Warm, welcoming, simple; not fine dining, not a fast-food chain.

## 1. Layout (locked)
A rectangular dining room, about 12 × 8 m.

| Side | What's there |
|---|---|
| **Left wall** (in the wide shot) | **Large floor-to-ceiling glass windows** onto an Abu Dhabi street |
| **Back wall** | **Counter** (order and pay), with a **menu board** above it and a doorway to the kitchen beside it |
| **Right wall** | Warm wood-slat feature wall with a long upholstered **bench** along it |
| **Front-left corner** | **Entrance**: glass door next to the windows |
| **Floor** | Three rows of tables; the **hero table** is the **second table from the window, middle row** |

## 2. Locked design
| Item | Specification |
|---|---|
| Walls | Warm off-white plaster, with a **walnut-tone vertical wood-slat feature wall** on the right |
| Floor | Large-format **warm grey stone-look tiles** |
| Tables | **Warm walnut-tone solid wood tables**, square four-seaters and two-seaters, no tablecloths |
| Chairs | **Upholstered dining chairs** in **deep teal fabric** with slim dark wood legs; the bench along the right wall in the same teal |
| Pendant lights | **Woven rattan dome pendants**, one above each table, warm 2700K glow |
| Counter | Light **terrazzo** counter top on a walnut-slat front, a glass dessert display, a card machine; no brand items |
| Menu boards | **Dark boards above the counter** with **blurred or illegible light text blocks and simple food photos**, nothing readable |
| Decor | A few **potted olive trees**; a small group of brass Arabic coffee pots (dallah) on a shelf; nothing with text |
| Windows | Large glass, **thin dark frames**, a soft reflection of the pendants in the glass |
| Outside | An Abu Dhabi street at **early evening (blue hour)**: low-rise buildings, palm trees, warm shopfront lights and car light trails, **softly out of focus** |

## 3. The hero table (locked)
- A **four-seat** walnut table, second from the window, chairs pulled in neatly (set for **friends, three or four people**).
- **Set at the start of the scene:**
  - **Centre:** a large **chicken biryani** on a round steel platter (fragrant rice, golden fried onions, a chicken piece showing, a lemon wedge, fresh coriander);
  - a **mixed grill platter** (grilled chicken pieces, chicken tikka, grilled tomatoes and onions, a little parsley) on a long white platter;
  - **Arabic mezze:** a bowl of **hummus** with olive oil and paprika, a bowl of **mutabbal**, a small **fattoush** salad, a basket of **Arabic flatbread**;
  - small bowls of **raita** and **garlic sauce (toum)**;
  - **soft drinks:** **plain unlabelled glass bottles or tumblers** with cola and lemon-mint, ice cubes and condensation, plus a glass water jug;
  - **places:** four white plates, cutlery wrapped in cream napkins, four tumblers.
- **Food states for continuity:** "**Full**" (start of the scene) and "**Eaten**" (later: rice half gone, bread torn, glasses part empty). Generate both from the same plate and note which shot uses which.

## 4. Lighting (locked)
- **Early evening, after work:** the outside is **blue hour**; inside is **warm** from the rattan pendants, with soft fill from concealed warm lights along the ceiling.
- **Skin-tone friendly:** warm, soft, flattering light at the tables (actors will be lit to match).
- Realistic reflections on the glass, the steel platter and the drinks; gentle shadows.

## 5. Camera setups (locked)
| # | View | Position | Lens | Shows |
|---|---|---|---|---|
| **1** | **Wide establishing** | Back-right corner near the counter end, about 1.6 m high | 24mm | The whole room toward the windows: tables, teal chairs, rattan pendants, the hero table in the middle ground, the street outside. **This is the location reference image** |
| **2** | **Hero table: medium** | About 2.5 m from the hero table, seated-eye height (about 1.2 m) | 35–50mm | The four-seat table fully laid, empty chairs ready for friends, pendant above, windows softly behind |
| **3** | **Food close-up** | Over the table edge, about 45° down | 85mm, shallow depth of field | Biryani, grill platter, mezze, drinks with condensation, the warm pendant glow |
| **4** | **Entrance and counter** | From the window side, looking across | 28–35mm | The glass entrance door, the counter with its unreadable menu board, dessert display, the kitchen doorway |

All: 16:9.

## 6. Generation prompt: wide establishing (view 1)

**Positive prompt**
```
Photorealistic cinematic interior location photograph of a casual modern mid-range restaurant in Abu Dhabi, wide 24mm lens,
camera at the back corner looking toward large windows, 16:9, no people.
Warm walnut-tone solid wood tables with comfortable upholstered dining chairs in deep teal fabric with slim dark wood legs,
a long teal upholstered bench along a warm walnut wood-slat feature wall on the right, warm off-white walls, warm grey stone-look
floor tiles. Woven rattan dome pendant lights with a warm glow above every table. Large floor-to-ceiling glass windows with thin dark
frames on the left, showing a softly out-of-focus Abu Dhabi street at blue hour with palm trees, low buildings, warm shopfront lights
and car light trails. In the middle ground a four-seat table laid with chicken biryani on a round steel platter, a mixed grill platter,
hummus, mutabbal, fattoush, Arabic flatbread and soft drinks in plain glasses. A counter with a terrazzo top and a dark menu board
with unreadable text in the background, potted olive trees, a few brass Arabic coffee pots on a shelf.
Warm, natural, welcoming atmosphere, soft flattering warm light, realistic reflections on glass and steel.
Premium cinematic commercial-film quality, 4K photorealistic detail.
```

**Negative prompt**
```
people, person, waiter, readable text, menu text, prices, logo, brand name, restaurant name, signage, branded cans, branded bottles,
cola logo, fine dining, white tablecloths, chandelier, luxury, fast-food chain, plastic furniture, neon, fluorescent light,
harsh light, daylight inside, empty dark street, clutter, dirty tables, cartoon, illustration, 3d render, CGI look, oversaturated,
plastic-looking food, fisheye distortion, tilted verticals, blurry
```

## 7. Prompts for views 2–4 (attach the approved view 1 as a reference)
Start each with: `The same restaurant as the attached reference image: identical walnut tables, teal chairs, rattan pendants, windows, counter and warm evening light. No people, no readable text, no logos.` Then add:

| # | Add |
|---|---|
| **2** | `Medium shot of the four-seat hero table prepared for a group of friends: chicken biryani on a round steel platter in the centre, a mixed grill platter, hummus, mutabbal, fattoush, a basket of Arabic flatbread, raita and garlic sauce, plain glasses of cola and lemon-mint with ice and condensation, a water jug, four white plates with cutlery in cream napkins, four teal chairs pulled in, a rattan pendant glowing above, the windows softly out of focus behind. 40mm lens, seated eye height, 16:9.` |
| **3** | `Close-up of the table: steaming chicken biryani with golden fried onions and coriander, grilled chicken with char marks, hummus with olive oil and paprika, torn Arabic bread, glasses of lemon-mint and cola with condensation, warm pendant light reflecting on the steel platter. 85mm lens, about 45 degrees down, shallow depth of field, realistic food textures, 16:9.` |
| **4** | `View across the restaurant toward the glass entrance door and the counter: terrazzo counter top, walnut-slat front, a glass dessert display, a dark menu board with unreadable text and soft food photos, the kitchen doorway beside it, potted olive trees, warm pendants. 32mm lens, eye level, 16:9.` |

## 8. Keeping the restaurant the same
1. Generate **view 1** first; pick one from 8–12 options. **This is the restaurant anchor.**
2. Generate views 2–4 with the anchor as an image reference; check chairs (teal), pendants (rattan), tables (walnut) and window side (left in view 1).
3. Generate the **hero table "Full"** once (view 2), then make the **"Eaten"** state by editing that same image.
4. **No readable text anywhere**: menu boards, bottles and the card machine stay blank or blurred.
5. Background diners, if needed for scene shots, are soft, out of focus and never in the main characters' outfits.

## 9. Continuity checklist
- [ ] Windows on the left of the wide shot; blue-hour street outside
- [ ] Walnut tables, teal upholstered chairs and bench, rattan pendants
- [ ] Counter with terrazzo top and an unreadable menu board at the back
- [ ] Hero table second from the window, middle row, four seats
- [ ] The same dishes in the same places; correct food state (Full or Eaten)
- [ ] Drinks in plain unlabelled glasses
- [ ] Warm evening light inside
- [ ] No readable text, no logos, no main characters in the plates
