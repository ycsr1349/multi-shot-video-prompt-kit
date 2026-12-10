# Contributing

Thanks for looking. This repo stays small on purpose — one thing per file, no build step, nothing that needs a server.

## What's useful

**Prompt blocks for a genre that isn't covered yet.** Food, real estate walkthrough, fashion try-on, product-in-hand UGC, before/after. Follow the five-slot shape in `prompts/prompt-blocks.md`: duration · subject · action · camera · continuity.

**Camera vocabulary that actually holds across shots.** If you've found a phrasing that keeps a look stable over eight generations, that's worth more than another adjective list.

**A corrected rate.** If a provider's published price differs from what's in `README.md`, open an issue with the pricing page URL and the date. Rates move; the table shouldn't lie.

**A bug in the calculator.** `calculator/index.html` is one file with no dependencies — a one-line fix and a screenshot of the wrong number is enough.

## What probably won't be merged

- New dependencies. The calculator is one HTML file and `cost.py` is standard library only; keep it that way.
- Scraped competitor price tables. Published rates change and unattributed numbers go stale silently. One provider, cited, per PR.
- Prompt collections whose only content is a wall of "cinematic, 8k, masterpiece".
- Anything that needs an API key to run.

## How

1. Fork, branch, edit.
2. Keep the diff to one idea. Two unrelated files in one PR is fine only if they're a template plus its README entry.
3. If you add a template, add a row to the table in the top-level `README.md`.
4. Open the PR with a line on what you tested it on — model, resolution, how many shots.

## Style

- English, plain sentences, no marketing voice.
- Use `5s`, `45s`, `720p` — no spaces, no "five seconds".
- Tables over paragraphs when the content is genuinely tabular.
- No emoji.

## License

By contributing you agree your work is released under the MIT license in `LICENSE`.