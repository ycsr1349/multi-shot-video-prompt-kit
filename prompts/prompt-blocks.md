# Prompt blocks — the five slots of a shot

A shot prompt that works is almost never a paragraph. It's five slots filled in the same order every time, so you can compare one shot to the next and see exactly which slot changed.

```
[duration] · [subject] · [action] · [camera] · [continuity]
```

---

## 1. Duration

Say it in the prompt. Generators that take a length parameter don't need it, but ones that infer from text will shorten a shot described as `a quick glance`.

| Intent | Phrasing |
|---|---|
| Beat in a sequence | `4 seconds, single action, no cut` |
| Hero / end card | `5 seconds, static, no cut` |
| Transition | `3 seconds, movement only` |

## 2. Subject

One noun phrase, with the two attributes that drift first: **age/type** and **one distinguishing feature**.

- Weak: `a man`
- Strong: `a man in his fifties, close-cropped grey hair, work shirt`

For objects: material and finish, not colour alone. `matte navy anodised aluminium` survives; `blue` becomes teal by shot four.

## 3. Action

One verb, one object, present tense, no adverbs that the camera can't see.

- Weak: `using the product confidently`
- Strong: `presses the lid until it clicks`

If the action needs two verbs, it needs two shots.

## 4. Camera

Four decisions, in this order: **shot size → lens → movement → light**.

| Slot | Vocabulary |
|---|---|
| Size | extreme close, close, medium, medium wide, wide, extreme wide |
| Lens | macro, 85mm (compression), 50mm (neutral), 35mm (context), 24mm (space) |
| Movement | static tripod, slow push-in, pull-back, follow, orbit, handheld, rack focus |
| Light | natural window light camera-left, soft top light, hard side light, practical lamps, overcast flat |

`Handheld` is not a synonym for `dynamic`. Handheld means the frame breathes; if you want energy, move the subject, not the camera.

## 5. Continuity

The slot almost everyone drops, and the reason sequences look assembled rather than shot.

Write what must **not** change:

```
Continuity: same pale green tile wall as shot 3; charcoal linen shirt; light from camera-left.
```

Keep a running block at the top of your shot list and paste it into every prompt. Three anchors maximum — see `45s-vertical-series.md` for why.

---

## Anti-patterns

| Pattern | Why it fails | Fix |
|---|---|---|
| "cinematic, 4k, masterpiece" | no information the model can bind to a frame | name the lens and the light |
| Two actions in one shot | model picks one, usually the second | split the shot |
| "same character as before" | no binding without a reference image | paste the anchor sentence |
| Vague quantities — "several", "a few" | non-deterministic across shots | exact counts |
| Changing lens mid-sequence | reads as a different film | hold one lens per sequence |
| Adjectives for mood — "tense", "warm" | not visual | show the thing that makes it tense |

---

## A filled example

```
4 seconds, single action, no cut · a woman in her early thirties, close-cropped dark hair,
a small scar through the left eyebrow · lifts a matte navy gel pack from a pale stone counter ·
close, 50mm, slow push-in, natural window light camera-left ·
Continuity: pale stone counter, charcoal linen shirt, light camera-left.
```

Read that out loud. If it sounds like a stage direction rather than an adjectival cloud, it will generate repeatably.

---

## Using this with a reference planner

The five slots tell the model *what happens*. References tell it *what things look like*. The split matters:

- **Slots carry motion.** Subject, action, camera — these change per shot.
- **References carry identity.** Face, packaging, room — these are attached once and reused.
- If a detail appears in both a slot and a reference, the reference usually wins. Don't waste prompt length restating what a still already shows.