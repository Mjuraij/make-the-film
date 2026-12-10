# LOCATION: Faisal's Apartment (UAE)

**Production:** SpendSlip (Malayalam cinematic advertisement)
**Status:** LOCKED. This is the permanent home of Faisal and Amina. Every apartment scene uses this layout, furniture, wall colours, curtains and props.

A modern, modest, comfortable apartment of a Malayali working professional in the UAE: a typical mid-rise rental with tiled floors, a split AC and a shoe cabinet by the door. Clean and lived-in, never luxurious, never cluttered.

![Floor plan of Faisal's apartment](floorplan.svg)

## 1. Room layout (locked)
One open living-and-dining room, **8.0 m × 4.8 m**, ceiling 2.7 m. North is up on the plan.

| Wall | What's on it |
|---|---|
| **North** | Two windows with curtains: one over the dining area, one wide window in the living area. A white split AC unit mounted high between them |
| **South** | **Entrance door** (west end, opens inward), wooden shoe cabinet beside it, then the **sofa** against the wall in the living area with **family photos** above it |
| **West** | Opening to the kitchen (north end); **wall clock** above the dining area |
| **East** | Opening to the hallway and bedrooms |

## 2. Locked furniture and props
| Item | Specification | Position |
|---|---|---|
| Walls | **Warm cream** (main walls), with the sofa wall in a slightly deeper **warm beige** feature tone. Matte finish, plain white ceiling | All walls |
| Floor | Large **light cream-beige porcelain tiles** (60 × 60 cm), satin finish, thin light grout lines | Whole room |
| Sofa | Three-seat sofa, **warm oatmeal / light greige fabric**, clean modern lines, wooden legs, two plain cream cushions and one soft terracotta cushion | South wall, living area |
| Coffee table | Simple rectangular **light oak** table, low, one lower shelf, with a small tray, a ceramic bowl and a few magazines | In front of the sofa |
| Side table and lamp | Small round light-oak side table with a fabric-shade table lamp (warm light) | West end of the sofa |
| Floor lamp | Slim floor lamp with a linen shade (warm light) | East end of the sofa |
| Dining table | Small **light oak** rectangular table (1.2 × 0.8 m), **four chairs** in the same wood with cream fabric seats. A simple runner and a small fruit bowl on top | Dining area |
| Shoe cabinet | Low light-oak shoe cabinet with a key bowl on top | Beside the entrance |
| Curtains | **Two layers**: sheer white voile against the glass, plus **warm beige** linen-look drapes on a slim dark metal rod, floor length | Both north windows |
| Wall clock | Simple round clock, light wood frame, white face, plain numerals, **no brand** | West wall, above the dining table |
| Family photos | **Three** small light-wood frames in a row | South wall, above the sofa |
| Plants | **Three**: a medium snake plant in a cream pot (living window corner, west), a small fiddle-leaf or rubber plant (living window corner, east), a small pothos in a cream pot on the floor beside the shoe cabinet | See plan |
| Split AC | Plain white wall-mounted AC unit, no visible brand | North wall, high, between the windows |
| Ceiling lights | Flush round ceiling lights, warm white | Centre of living and dining areas |

**Not in the room (keep it that way):** TV wall, chandelier, marble, gold or glass finishes, large art, bookshelves full of objects, clutter, brand names. If a scene needs a TV, add it once, on the east wall, and keep it in every later scene.

### The family photographs
The three framed photos will be seen in the film, so they must show the real characters:
- **Before the character anchors exist:** generate the frames with **soft, unreadable images** (out of focus or glare on the glass).
- **Once the anchors are approved:** make three photos from them (Faisal and Amina's wedding, the two of them on a Kerala trip, and Amina's or Faisal's parents) and composite them into the frames. Use the same three photos in every scene.

## 3. Lighting states (locked)
| State | Use | Description |
|---|---|---|
| **Day** | Morning to afternoon scenes | Soft natural UAE daylight through the sheer curtains (drapes open), bright and slightly warm, gentle soft shadows across the floor. No harsh direct sun beams. Ceiling lights off |
| **Evening** | Night and after-work scenes (full spec in `FAISAL_APARTMENT_NIGHT.md`) | Drapes closed, except a narrow gap at the living-room window showing soft city lights. Warm 2700K light from the table lamp, floor lamp and ceiling lights at low level. Pools of warm light around the sofa and dining table, soft shadows, cosy and calm |
| **Golden hour** | Early evening, before the lamps (scenes 06 and 07) | Drapes open, sheers drawn. Low, warm golden evening glow through the sheers, strongest at the dining window behind the table, giving a soft warm backlight and rim on anyone seated there. Table lamp on low for fill; ceiling lights off |

## 4. Camera setups (locked; see the plan)
| Setup | Position | Looks toward | Shows |
|---|---|---|---|
| **A: Master wide** | North-east corner, near the living window | South-west | Sofa (foreground left), coffee table, entrance door, shoe cabinet, dining table and wall clock in the background. **This is the location reference image** |
| **B: Reverse wide** | Just inside the entrance | North-east | Dining table in the foreground, windows and curtains, sofa and coffee table |
| **C: Sofa coverage** | In front of the living window | South | Sofa, coffee table, family photos and both lamps |
| **D: Dining coverage** | Centre of the room | West | Dining table and chairs, wall clock, kitchen opening |
| **E: Sofa to window** | In front of the sofa, at seated height | North | Coffee table in the foreground, the living window and curtains beyond |
| **F: Dining from the south** | Between the shoe cabinet and the dining table, at seated-to-standing height | North | The dining table with the north chairs facing camera, the dining window behind them (backlight), the AC and the living area at the edge of frame |

Camera: 24mm, eye level (about 1.5 m), level horizon with straight verticals, 16:9.

## 5. Generation prompt: master wide (setup A)

**Positive prompt**

```
Photorealistic cinematic interior location photograph, wide 24mm lens, eye-level camera, 16:9, empty room with no people.
A modern, modest, comfortable middle-class apartment of a Malayali working professional in the UAE: one open living and dining room.
Camera stands in the corner by the living-room window looking diagonally across the room.
Foreground left: a three-seat sofa in warm oatmeal fabric with wooden legs against a warm beige feature wall, two plain cream cushions
and one soft terracotta cushion, three small light-wood family photo frames in a row above it (photos soft and indistinct),
a small round light-oak side table with a fabric-shade table lamp at one end and a slim linen floor lamp at the other.
In front of the sofa a simple low rectangular light-oak coffee table with a lower shelf, a small tray and a ceramic bowl.
Background: the apartment entrance door with a low light-oak shoe cabinet beside it with a key bowl on top and a small pothos in a cream pot on the floor next to it;
a small light-oak dining table with four matching chairs with cream fabric seats, a simple runner and a fruit bowl,
a simple round wooden wall clock with a white face on the cream wall above it, and an opening to the kitchen.
Warm cream walls, plain white ceiling with flush round lights, large light cream-beige porcelain floor tiles with thin grout lines.
Floor-length curtains: sheer white voile with warm beige linen drapes on a slim dark metal rod. A white wall-mounted split AC unit.
A few indoor plants: a snake plant in a cream pot and a small rubber plant. Clean, tidy, lived-in, realistic everyday objects, no clutter.
Soft natural daylight through the sheer curtains, gentle soft shadows, realistic ambient light.
Colour palette: warm beige, cream, light wood, subtle brown. Professional production design, straight verticals,
photorealistic 4K cinematic movie location photography.
```

**Negative prompt**

```
people, person, text, logo, brand name, watermark, signage, readable labels, luxury, mansion, villa, marble, gold, chandelier,
glass staircase, high ceiling, huge windows with skyline view, clutter, mess, many decorations, gallery wall, large art,
bookshelves, TV wall, dark walls, grey walls, coloured walls, wooden floor, carpet, patterned rug, patterned sofa, leather sofa,
glass coffee table, round dining table, six chairs, neon, harsh sunlight, harsh shadows, fisheye distortion, tilted verticals,
cartoon, illustration, 3d render, CGI look, oversaturated, blurry
```

**Settings:** aspect ratio 16:9 (for example 3840×2160). Midjourney `--ar 16:9 --style raw --stylize 75`; Flux / SDXL with a photographic or architectural checkpoint.

**Evening version:** keep the same prompt but replace the lighting sentence with:
```
Evening: drapes closed, warm 2700K light from the table lamp, floor lamp and dimmed ceiling lights, pools of warm light
around the sofa and dining table, soft shadows, cosy calm atmosphere, dark night outside.
```

## 6. Keeping the apartment the same in every scene
1. Generate the **master wide (setup A)** first, in the Day state. Generate 8–12 options and pick one. **This is the location anchor.**
2. Make the **Evening** master by editing the approved Day master (change only the lighting and close the drapes), not by generating a new room.
3. Generate setups **B, C and D** with the location anchor attached as an image reference, and check every item against the plan: same sofa, same table, same curtains, same clock, objects on the right walls.
4. For the strongest consistency across many shots, build a simple **3D blockout** of the room from the plan (Blender, or any room planner), render rough views from each setup, and use them as **depth or layout guidance** (ControlNet depth / canny with Flux or SDXL, or as a structure reference in your tool). The geometry then can't drift between shots.
5. For **character scenes**, composite or generate the characters into these approved plates, using their own anchors and sheets.
6. For **video** (Kling, Runway, Veo and similar), start every clip from an approved still of this room. Don't describe the room from text alone.

## 7. Continuity checklist (check every apartment shot)
- [ ] Walls are warm cream, with the beige feature wall behind the sofa
- [ ] Light cream-beige floor tiles
- [ ] Oatmeal sofa against the south wall with the same three cushions (cream, cream, terracotta)
- [ ] Light-oak coffee table, dining table and four chairs
- [ ] Two-layer curtains (white sheer and beige drapes) on both windows
- [ ] Wall clock above the dining table; three family photos above the sofa
- [ ] Shoe cabinet beside the entrance; split AC between the windows
- [ ] Three plants in the same places
- [ ] Objects on the correct walls (shots are never mirrored)
- [ ] Day or Evening lighting matches the scene
- [ ] No people (for plates), no text, no logos, no clutter
