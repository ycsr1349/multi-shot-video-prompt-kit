# 30-Second Explainer — three beats, six shots

Shortest useful length for "what is this thing". 30s is six shots at 5s, or eight at 4s. Three beats, two shots each.

| Beat | Shots | Job |
|---|---|---|
| Problem | 1–2 | name the friction, show it happening |
| Mechanism | 3–4 | show the thing doing the work |
| Result | 5–6 | show the state after, then the product alone |

---

## The shot list

| # | Time | Beat | Prompt | Continuity |
|---|---|---|---|---|
| 1 | 0–5s | Problem, wide | `[Person] in [setting] doing [manual process], visibly inefficient. Medium wide, static, natural light.` | Setting, wardrobe |
| 2 | 5–10s | Problem, close | `Close on [the specific friction — hands, screen, stack]. 85mm, shallow.` | Same hands, same surface |
| 3 | 10–15s | Mechanism, reveal | `[Product] introduced into the same setting. Slow push-in, 50mm.` | Same setting, same light direction |
| 4 | 15–20s | Mechanism, working | `Macro on [the part that does the work] in motion. Rack focus.` | Packaging colour, surface |
| 5 | 20–25s | Result | `[Same person] having finished, [calm/clear/faster state]. Medium, slight handheld.` | Face, wardrobe, room |
| 6 | 25–30s | Product | `[Product] alone on [surface], clean background, negative space for one line of text. Static.` | Same surface as shot 3 |

---

## Why three beats, not four

At 30 seconds an audience can hold one problem and one mechanism. A fourth beat — social proof, price, CTA — has to live as text on shot 6, not as another shot. Explainer videos fail by trying to be ads halfway through.

## Where this template breaks

- **The product is invisible in use.** If the mechanism happens inside software, shots 3–4 become screen recordings, and a video prompt won't help. Use the prompt for 1, 2, 5, 6 and composite the screen capture in the edit.
- **The problem isn't physical.** "Wasting time" has no frame. Find the physical residue of it — a stack of paper, a clock, a person re-reading the same line.
- **You need a human face for trust.** Six shots is not enough to build a character. Either commit to a series (`45s-vertical-series.md`) or shoot hands only.

## Pricing

```bash
python3 scripts/cost.py --shots 6 --seconds 5 --resolution 720p
```

30s at 720p. Six shots is the cheapest useful length — under that, you're making a GIF with extra steps.