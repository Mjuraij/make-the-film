# LOCATION: Petrol Station (UAE)

**Production:** SpendSlip (Malayalam cinematic advertisement)
**Status:** LOCKED. The same station, pump, canopy, colours, car and surroundings in every shot.

A clean, modern UAE roadside petrol station in bright daytime sun. It's a **fictional, unbranded** station.

> **Brand caution.** Red-and-white stations are common in the UAE, and a real company's look is easy to imitate by accident. Keep this station generic: **no logos, no brand names, no signature shapes** (no oval or drop emblems, no coloured stripes copied from a real chain). Red appears only as a **thin accent band** on the canopy edge and pump trim, and the rest is white and brushed steel.

## 1. Layout (locked)
Viewed from the road (the wide shot):

| Element | Specification and position |
|---|---|
| **Canopy** | Large flat white canopy, thin **red accent band** around the edge fascia (no text, no emblem), recessed white LED panels underneath, slim white columns |
| **Pump islands** | **Three** islands under the canopy, in one row parallel to the road, two lanes per island (six bays). Islands are raised concrete with yellow-and-black kerb ends |
| **Hero pump** | The **middle island, road-facing side**: **Bay 3** |
| **Convenience store** | Single-storey, behind the canopy, **slightly to the right** in the wide shot. Glass shopfront, white cladding, red accent line, **no readable signage**, posters inside blurred |
| **Forecourt** | Light grey concrete paving, **clear white lane arrows and bay lines**, yellow kerb markings |
| **Surroundings** | Low desert landscaping (date palms, gravel beds) at the edges; a road in front with a few distant cars, softly out of focus; pale blue sky |

## 2. Hero pump (locked)
- Modern slim dispenser: **white body, brushed-steel panels, a thin red trim line**, rounded top.
- **Digital display**: dark screen showing **only blank segments or soft unreadable glow**. **Real numbers are added in post** (generated digits come out distorted).
- **Two nozzle holsters** each side, black rubber hoses, black nozzle grips with a steel spout.
- A **card payment keypad** with blank keys, and **no stickers, brand or price boards**.

## 3. Hero car (locked)
- A **modern mid-size sedan, metallic dark grey**: generic, **no manufacturer badge or emblem**, clean and well kept, five-spoke alloys.
- Parked at **Bay 3**, the **fuel door on the pump side** (driver's side is fine), facing **camera-left** in the wide shot.
- **Number plates: blank or blurred.** UAE plates carry real text and numbers; don't generate them (add a designed fictional plate in post if one must be seen).
- **If this is Faisal's car**, this spec becomes his car for the whole film. Tell me and I'll add it to his sheet.

## 4. Lighting (locked)
- **Bright UAE late-morning sun**, high and slightly from **camera-right**, clear sky.
- **Crisp shadows** on the open forecourt; **under the canopy, soft even shade** lit by the canopy LEDs, with bright sunlit paving beyond.
- Realistic **reflections on the car's paint** and the pump's steel; a little heat shimmer on the distant road is fine.

## 5. Camera setups (locked)
| # | View | Position | Lens | Shows |
|---|---|---|---|---|
| **1** | **Wide establishing** | Across the road, slightly elevated (about 2 m), angled about 30° to the canopy | 24–28mm | The whole canopy and all three islands, the store behind on the right, the hero car at Bay 3, a few distant soft cars. **This is the location reference image** |
| **2** | **Car at the pump: medium** | On the forecourt, about 4 m from the car, eye level, three-quarter front of the car | 35–50mm | The sedan beside the hero pump, the nozzle in the car's filler, the canopy edge above, sunlit forecourt beyond |
| **3** | **Pump and nozzle: close-up** | About 1 m from the pump | 85–100mm, shallow depth of field | The nozzle in its holster (or in the filler), hose, steel and red trim, the blank display softly visible, the car's paint blurred behind |
| **4** | **Side view** | At the side of the forecourt, perpendicular to the car | 35mm, eye level | Car side-on at the pump, the pump, and the **convenience store** behind |

All: 16:9.

## 6. Generation prompt: wide establishing (view 1)

**Positive prompt**
```
Photorealistic cinematic location photograph of a clean modern petrol station in the UAE, wide 24mm lens, camera slightly elevated
across the road, 16:9, no people.
A large flat white canopy with a thin red accent band on the edge fascia and recessed white LED panels, on slim white columns,
over three raised concrete pump islands in a row with six fuel bays. Modern slim fuel dispensers with white bodies, brushed steel
panels and thin red trim lines, dark blank digital displays, black rubber hoses and black nozzle grips.
A metallic dark grey modern mid-size sedan with no badges is parked at the middle island with a fuel nozzle in its filler.
Behind the canopy, slightly to the right, a small single-storey convenience store with a glass shopfront and white cladding with a
thin red accent line. Light grey concrete forecourt with clear white lane arrows and bay lines and yellow kerb markings. Date palms
and gravel landscaping at the edges, a road in front with a few distant vehicles softly out of focus, clear pale blue sky.
Bright UAE late-morning sunlight, crisp realistic shadows on the open forecourt, soft shade under the canopy,
realistic reflections on the car paint and steel. Premium commercial-film cinematography, 4K photorealistic detail.
```

**Negative prompt**
```
text, letters, numbers, prices, readable display, logo, brand name, emblem, company signage, ADNOC, ENOC, Emarat, Shell, real
brand colours, number plate text, car badge, people, person, dirty, abandoned, rust, night, rain, overcast, cartoon, illustration,
3d render, CGI look, oversaturated, distorted pump, warped hose, fisheye distortion, tilted verticals, blurry
```

**Settings:** 16:9 (for example 3840×2160). Midjourney `--ar 16:9 --style raw --stylize 75`.

## 7. Prompts for views 2–4 (attach the approved view 1 as a reference)
Start each with: `The same petrol station as the attached reference image: identical canopy, red accent band, pumps, forecourt markings, store and the same metallic dark grey sedan at the middle island. No people, no logos, no readable text.` Then add:

| # | Add |
|---|---|
| **2** | `Medium shot from the forecourt, three-quarter front of the sedan parked beside the hero pump, nozzle inserted in the fuel filler, hose curving naturally, canopy edge at the top of frame, bright sunlit forecourt beyond. 40mm lens, eye level, 16:9.` |
| **3** | `Close-up of the hero fuel pump: the black nozzle in its holster, the black rubber hose, brushed steel panel and thin red trim, the dark blank display softly out of focus, the grey car paint blurred in the background, soft canopy shade with bright sun beyond. 100mm lens, shallow depth of field, 16:9.` |
| **4** | `Side view from the edge of the forecourt: the sedan side-on at the hero pump, the pump beside it, and the small convenience store with its glass shopfront in the background. 35mm lens, eye level, 16:9.` |

## 8. Keeping the station the same
1. Generate **view 1** first; pick one from 8–12 options. **This is the station anchor.**
2. Generate views 2–4 with the anchor as an image reference; compare canopy, pump shape, trim colour and car in every view.
3. **Pump displays and number plates stay blank in every plate.** Numbers and plates are added in post.
4. For video, start every clip from an approved still.

## 9. Continuity checklist
- [ ] White canopy with a thin red edge band; no emblem, no text
- [ ] Three islands, six bays; the hero pump on the middle island
- [ ] The same pump design (white, steel, red trim), display blank
- [ ] Metallic dark grey sedan, no badges, blank or blurred plates, at Bay 3
- [ ] Store behind on the right, no readable signage
- [ ] Grey forecourt with white lane markings and yellow kerbs
- [ ] Bright late-morning sun from camera-right; crisp shadows
- [ ] No people near the pump, no real brand look
