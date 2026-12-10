# 45-Second Vertical Series — episode template

For a recurring character in a vertical series: same face, same wardrobe, same world, new situation each episode. The hard problem is not generating a good shot — it's generating the *same* shot twice, three episodes apart.

---

## Episode skeleton (10 shots, 45s)

| # | Beat | Prompt shape | Anchor that must not change |
|---|---|---|---|
| 1 | Establishing | `[Character] in [location], [time of day], doing [idle action]. Medium wide, static.` | Location + light |
| 2 | Situation | `Close on [character]'s face turning toward [thing]. 85mm, shallow.` | Face, hair, top |
| 3 | Reaction | `Insert: [hands / object] — [specific small action]. Macro.` | Hands, sleeve colour |
| 4 | Complication | `[Character] moves through [space] toward [goal]. Follow, 35mm.` | Wardrobe, space layout |
| 5 | Dialogue beat | `[Character] speaking to [other], mid-shot, [emotion]. Slight handheld.` | Both faces, both wardrobes |
| 6 | Escalation | `Wider: [both / character] in the space, [physical change in scene]. Static wide.` | Layout, time of day |
| 7 | Turn | `Close: [character]'s expression shifts to [new state]. 85mm.` | Face |
| 8 | Action | `[Character] does [decisive action]. Handheld, 35mm, movement with them.` | Wardrobe, props |
| 9 | Resolve | `[Character] in [end position], [settled state]. Slow push-in.` | Location, light |
| 10 | Tag | `Static [character] looking at camera, holding [motif], clean negative space below for captions.` | Face, motif prop |

---

## The three-anchor rule

Keep exactly three things fixed across an entire series. More than three and the prompts get long enough that models start averaging them; fewer and the character drifts.

A workable set:

1. **Face**: one sentence, verbatim, every shot that shows it. `A woman in her early thirties, close-cropped dark hair, a small scar through the left eyebrow.`
2. **Wardrobe**: one sentence, verbatim. `Charcoal linen shirt, sleeves rolled to the elbow, no jewellery.`
3. **World**: one sentence. `A narrow apartment kitchen, north-facing window, pale green tiles, morning light from camera-left.`

Everything else — the situation, the props, the camera height — is free to change per episode. That's what keeps a series watchable without it becoming a slideshow.

---

## Episode-to-episode continuity

- **Reuse the tag shot.** Shoot shot 10 once, keep the reference still, and regenerate only if the motif changes. It's the shot viewers recognise.
- **Change one variable per episode, not two.** New situation *or* new location. Both at once and the audience loses the thread by episode three.
- **Write the previous episode's last shot into the next episode's first prompt** as a reference. Cut continuity is easier than story continuity.
- **Caption space is not optional.** Shot 10 needs 30% empty frame at the bottom. Vertical platforms crop differently; leave room.

## Reference budget for a series

Per episode: three anchor stills (face, wardrobe, world) + one per new prop. A 10-episode run usually settles at 12–20 references total, because anchors are shared. That leaves headroom in a 70-reference planner for per-episode guests.

## Pricing a season

```bash
python3 scripts/cost.py --shots 10 --seconds 4.5 --resolution 720p --episodes 10
```

One episode is 45s of generated output; ten episodes is 450s. Price the season before you write it — that number is usually what decides whether episode four happens.