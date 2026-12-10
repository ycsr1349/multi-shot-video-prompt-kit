# 45-Second Product Ad — shot-by-shot template

Nine shots, 45 seconds, one product, one vertical or landscape cut. Built for a `5s` generation length per shot so nothing needs stitching mid-shot.

Fill the table, read it out loud once, then generate top to bottom. If a row doesn't read like a sentence about a thing happening, the model won't either.

---

## The shot list

| # | Time | Beat | Prompt (subject + action + camera) | Continuity anchor |
|---|---|---|---|---|
| 1 | 0–5s | Hook — problem | `Close on hands struggling with [old way]. Handheld, shallow depth of field, natural window light.` | Product absent; hands only |
| 2 | 5–10s | Reveal | `[Product] set down on [surface], dust settling. Slow push-in, 50mm feel.` | Packaging: [colour/logo] |
| 3 | 10–15s | Detail 1 | `Macro on [material/texture/mechanism], fingertip tracing the seam. Rack focus front to back.` | Same surface, same light |
| 4 | 15–20s | Detail 2 | `[Product] in use — [single clear action]. Over-the-shoulder, slight parallax.` | Character: [wardrobe], same room |
| 5 | 20–25s | Scale | `Wide of [room/setting] with [product] centred small, morning light across the floor. Static tripod.` | Room layout unchanged |
| 6 | 25–30s | Benefit, stated visually | `Result of use: [visible outcome]. Cut to hands, then face reacting. Handheld.` | Same character, same wardrobe |
| 7 | 30–35s | Object hero | `[Product] alone, rotating slowly on [surface]. Clean background, soft top light, no hands.` | Packaging colour exact |
| 8 | 35–40s | Proof / context | `[Character] carrying [product] out of frame toward [setting]. Follow, 35mm.` | Wardrobe, bag, shoes match shot 4 |
| 9 | 40–45s | End card | `Static [product] centred with clean negative space on the right for text. No camera move.` | Same surface and light as shot 7 |

Total: 45s across 9 shots. If your generator maxes out at 5s per shot, that's 9 generations — price that, not "one video".

---

## Worked example — a cooling gel pack

| # | Prompt |
|---|---|
| 1 | Close on a hand pressing a warm, fogged ice-pack substitute against a forehead. Handheld, shallow depth of field, bathroom window light. |
| 2 | A flat blue gel pack set down on a pale stone counter, condensation beading. Slow push-in, 50mm. |
| 3 | Macro on the gel surface flexing under a thumb, seam catching light. Rack focus front to back. |
| 4 | Over-the-shoulder: someone pressing the pack onto a shoulder, sleeve rolled up. Slight parallax. |
| 5 | Wide of a small kitchen, pack sitting centred on the counter, morning light across the tiles. Static tripod. |
| 6 | Hands lift the pack away; skin underneath looks calm and dry. Cut to a face exhaling. Handheld. |
| 7 | Pack alone on the stone counter, rotating slowly, clean pale background, soft top light. |
| 8 | The person picks up the pack and walks out of frame toward a doorway. Follow at 35mm. |
| 9 | Pack centred on the counter, generous empty space on the right for a headline. No camera move. |

---

## Continuity notes that actually matter

- **Colour is the first thing that drifts.** Put the packaging colour in words in every shot that shows the product (`matte navy`, not `blue`).
- **Wardrobe drift is second.** Name one garment per character and repeat it verbatim across shots 4, 6, 8.
- **Light direction drift is third.** Decide `window light camera-left` in shot 1 and say it again in 5, 6, 9.
- **Do not change lens language mid-sequence** unless the beat demands it. `50mm`, `35mm`, `macro` are three different films.

## Reference budget

Nine shots, one product, two characters max — that's roughly 8–14 references if you hold packaging, wardrobe and room. Well inside the 70-reference ceiling most multi-shot studios allow, which means you can afford to add a per-shot `style still` for shots 1, 7 and 9 where the product is the subject.

## Pricing this

```bash
python3 scripts/cost.py --shots 9 --seconds 5 --resolution 720p
```

Nine shots × 5s = 45s of output. At 720p the draft pass is the cheap half; budget a second pass at 1080p for shots 7 and 9 only, where the product is large in frame.