# Multi-Shot Video Prompt Kit

Prompt scaffolding and a cost calculator for **45-second multi-shot AI video** — the kind that needs six to twelve shots, consistent characters and packaging, and a bill you can predict before you render.

Single-clip prompting gets you a nice five seconds. A 45-second ad or a vertical series needs a shot list, references that hold across shots, and a per-second budget. This repo is the part of that workflow that is portable, so it lives outside any one product.

---

## What's in here

| Path | What it is |
|---|---|
| [`prompts/`](prompts/) | Shot-by-shot prompt templates: 45s product ad, 45s vertical series episode, 30s explainer, plus reusable camera / action / continuity blocks |
| [`calculator/`](calculator/) | A single-file, offline HTML cost estimator — open it in a browser, no build step, no login |
| [`scripts/cost.py`](scripts/cost.py) | The same cost model as a CLI, for scripting a batch of shot lists |

Nothing here calls an API. There are no keys and nothing to install.

**Hosted calculator:** <https://ycsr1349.github.io/multi-shot-video-prompt-kit/calculator/> — no login, no signup, works offline once loaded.

---

## Quick start

**Estimate a run before you write a single prompt.**

```bash
python3 scripts/cost.py --shots 8 --seconds 5 --resolution 720p --credits-price 4.99 --credits 250
```

Or open the [hosted calculator](https://ycsr1349.github.io/multi-shot-video-prompt-kit/calculator/) — or `calculator/index.html` locally — and change the numbers there.

**Then build the shot list.** Copy `prompts/45s-product-ad.md`, fill in one row per shot, and only after the list reads like a storyboard start generating.

---

## The two ideas this repo is built on

**1. A shot is the unit, not a clip.** A 45-second piece is six to twelve shots. Write each shot as `duration + subject + action + camera + continuity anchor`. `prompts/prompt-blocks.md` gives you the vocabulary for each slot so shots don't drift apart stylistically.

**2. Price the run in seconds, not in generations.** Every serious video API bills per second of output, and resolution changes the rate by 2–4×. A draft pass at 480p and a final pass at 1080p are not the same budget. The calculator is built so you can see both before you spend anything.

---

## Cost model

The calculator ships with one provider's published rates as a worked example — [WanMint](https://wanmint.com/pricing) (credits, 30-day pass, 250 credits for $4.99 at the time of writing):

| Resolution | Credits per second | Effective USD per second* |
|---|---|---|
| 480p | 10 | ≈ $0.20 |
| 720p | 20 | ≈ $0.40 |
| 1080p | 40 | ≈ $0.80 |

\*Derived from the credit pack price, not a list price. Rates change; check the provider's page before you quote anyone.

**The model is deliberately provider-agnostic.** Add your own row — `usd_per_second` plus an optional minimum billable length — and the calculator will use it. If you're on a subscription rather than credits, put the amortised cost per second in the same field.

---

## Who made this

Built and maintained by [WanMint](https://wanmint.com/) — a browser-based studio for planning multi-shot AI video: build a 45-second storyboard, attach up to 70 multimodal references, and see the per-second cost before you render. The free prompt builder, reference planner and cost estimator work without login.

This repo is the open part of that work. If you only want the calculator, take the calculator; there's no signup between you and it.

---

## Contributing

Prompt blocks, camera vocabulary for a particular genre, or a corrected rate for a provider you actually use — all welcome. See [CONTRIBUTING.md](CONTRIBUTING.md). Small, specific additions with a worked example get merged fastest.

## Citing or embedding it

Writing about AI video costs, shot lists or reference budgets? Link whichever is more useful:

```html
<a href="https://ycsr1349.github.io/multi-shot-video-prompt-kit/calculator/">Multi-Shot Video Cost Calculator</a>
```

Or drop the calculator straight into a page — it's one file, no dependencies, no tracking:

```html
<iframe src="https://ycsr1349.github.io/multi-shot-video-prompt-kit/calculator/"
        width="100%" height="900" style="border:1px solid #e4e6ec;border-radius:12px"
        loading="lazy" title="Multi-Shot Video Cost Calculator"></iframe>
```

Attribution isn't required under MIT, but if you're quoting the rate table, a link back to `https://wanmint.com/pricing` is the honest thing to do — that's where the numbers come from, and they change.

## License

MIT — see [LICENSE](LICENSE). Prompt text in `prompts/` is also MIT; use it commercially, no attribution required.