# SpendSlip: Identity Lock (paste at the top of every shot prompt)

Attach the approved anchor images every time:
- **FAISAL**: `faisal_anchor` image
- **AMINA**: `amina_anchor` image
- **FRIEND**: `friend_anchor` image

Attach only the characters who appear in the shot.

---

## Lock preamble (copy word for word)

```
Use the attached reference images as strict identity references. The characters are the same real actors in
every shot of one continuous professional film. Preserve exact facial identity: do not redesign, reinterpret,
beautify, age, slim, lighten or otherwise modify them. Keep identical face shape and facial proportions; eyes,
nose, lips and eyebrows; skin tone; hairline and hairstyle; beard shape, length and density; body proportions;
age and overall appearance. Change only the expression, body position, camera angle and clothing described below.
```

## Per-character lines (add one for each character in the shot)

```
FAISAL (reference image 1): 31-year-old Malayali man, medium-brown skin, oval face with defined jawline,
short black hair with a subtle left side part, full neatly trimmed 8–10 mm black beard connected to the moustache,
average build, about 5'8".
```
```
AMINA (reference image 2): 28-year-old Malayali woman, medium-brown skin, soft oval face, long thick black hair
with a centre part, minimal natural makeup, small plain gold stud earrings, average build, about 5'3".
```
```
FRIEND (reference image 3): 32-year-old Malayali man, medium-brown skin, slightly broad oval face with fuller cheeks,
short black hair brushed up with no part, short 3–5 mm black beard, average build, about 5'9".
```

## Scene block (the only part that changes)

```
SCENE: <location, time of day, lighting mood>
ACTION: <who does what>
EXPRESSION: <per character>
CLOTHING: <per character, only if it changes from their last scene>
CAMERA: <shot size, angle, lens, movement>
```

## Negative prompt (add to every shot)

```
different person, face swap, merged faces, altered facial features, beautified, airbrushed, plastic skin,
skin whitening, lighter skin, younger, older, slimmer, different hairstyle, different hair part, different beard length,
clean shaven, extra people, logos, text, watermark, cartoon, CGI, mirrored image
```

## Tool settings for the strongest lock
- **Midjourney:** `--cref <anchor URL(s)> --cw 100` (use `--cw 0` only for a clothing change), `--style raw`
- **Flux / SDXL:** InstantID or PuLID with each anchor at high identity weight, or a character LoRA per person
- **Video (Kling / Runway / Veo):** generate an approved still first, check it against the sheets, then animate image-to-video. Never use text-only video prompts for these characters
- **Shots with two or three characters:** generate each face against its own anchor, or regenerate with face fixes per character. Multi-person generations are where identities drift and merge

## Before approving any shot
Compare each face **side by side with its anchor**, not from memory. Use the checklist in that character's reference sheet. Reject the shot if any face has drifted, even slightly. Small drift compounds across a film.
