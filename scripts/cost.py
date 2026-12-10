#!/usr/bin/env python3
"""Cost estimator for multi-shot AI video.

Standard library only. No API calls, no keys.

Examples
--------
    # a 45s product ad: 9 shots x 5s at 720p, one pass
    python3 cost.py --shots 9 --seconds 5 --resolution 720p

    # ten episodes of a vertical series, draft + final
    python3 cost.py --shots 10 --seconds 4.5 --episodes 10 --passes 2

    # a provider that bills flat USD per second, no credits
    python3 cost.py --shots 9 --seconds 5 --usd-per-second 0.28

    # machine-readable
    python3 cost.py --shots 9 --seconds 5 --json
"""

from __future__ import annotations

import argparse
import json
import sys

# Published credit rates used as the worked example, Dec 2026.
# Source: https://wanmint.com/pricing
DEFAULT_RESOLUTIONS = {
    "480p": 10.0,
    "720p": 20.0,
    "1080p": 40.0,
}

DEFAULT_PACK_PRICE = 4.99     # USD
DEFAULT_PACK_CREDITS = 250    # credits


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="Estimate the cost of a multi-shot AI video run.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    p.add_argument("--shots", type=float, default=9, help="shots per video (default 9)")
    p.add_argument("--seconds", type=float, default=5.0, help="seconds per shot (default 5)")
    p.add_argument("--episodes", type=float, default=1, help="videos in the batch (default 1)")
    p.add_argument("--passes", type=float, default=1.0,
                   help="how many times you generate the whole run; 2 = draft + final (default 1)")
    p.add_argument("--resolution", choices=sorted(DEFAULT_RESOLUTIONS), default="720p",
                   help="preset resolution (default 720p)")
    p.add_argument("--credits-per-second", type=float, default=None,
                   help="override credits/second instead of using --resolution")
    p.add_argument("--credits-price", type=float, default=DEFAULT_PACK_PRICE,
                   help=f"USD price of a credit pack (default {DEFAULT_PACK_PRICE})")
    p.add_argument("--credits", type=float, default=DEFAULT_PACK_CREDITS,
                   help=f"credits in that pack (default {DEFAULT_PACK_CREDITS})")
    p.add_argument("--usd-per-second", type=float, default=None,
                   help="flat USD per second, for subscription or non-credit providers")
    p.add_argument("--json", action="store_true", help="print JSON instead of a table")
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)

    if args.shots <= 0 or args.seconds <= 0 or args.episodes <= 0 or args.passes <= 0:
        print("error: shots, seconds, episodes and passes must all be > 0", file=sys.stderr)
        return 2

    one_video = args.shots * args.seconds
    batch_seconds = one_video * args.episodes
    total_seconds = batch_seconds * args.passes

    if args.usd_per_second is not None:
        usd_per_second = args.usd_per_second
        credits_per_second = None
    else:
        credits_per_second = (
            args.credits_per_second
            if args.credits_per_second is not None
            else DEFAULT_RESOLUTIONS[args.resolution]
        )
        if args.credits <= 0:
            print("error: --credits must be > 0 when using credits", file=sys.stderr)
            return 2
        usd_per_second = credits_per_second * (args.credits_price / args.credits)

    total_usd = total_seconds * usd_per_second
    total_credits = (
        total_seconds * credits_per_second if credits_per_second is not None else None
    )
    packs = (
        -(-total_credits // args.credits) if total_credits is not None else None
    )  # ceil without importing math

    result = {
        "shots": args.shots,
        "seconds_per_shot": args.seconds,
        "episodes": args.episodes,
        "passes": args.passes,
        "one_video_seconds": round(one_video, 2),
        "total_seconds": round(total_seconds, 2),
        "credits_per_second": credits_per_second,
        "usd_per_second": round(usd_per_second, 4),
        "total_credits": round(total_credits, 1) if total_credits is not None else None,
        "credit_packs_needed": int(packs) if packs is not None else None,
        "total_usd": round(total_usd, 2),
        "usd_per_shot": round(args.seconds * usd_per_second, 2),
    }

    if args.json:
        print(json.dumps(result, indent=2))
        return 0

    def money(v: float) -> str:
        return f"${v:,.2f}" if v < 100 else f"${v:,.0f}"

    print()
    print(f"  Run:        {args.shots:g} shots × {args.seconds:g}s × {args.episodes:g} video(s) × {args.passes:g} pass(es)")
    print(f"  Output:     {total_seconds:,.1f}s total ({one_video:g}s per video)")
    if credits_per_second is not None:
        print(f"  Rate:       {credits_per_second:g} credits/s  →  ${usd_per_second:.4f}/s")
        print(f"  Credits:    {total_credits:,.0f}  ({result['credit_packs_needed']} pack(s) of {args.credits:g})")
    else:
        print(f"  Rate:       ${usd_per_second:.4f}/s (flat)")
    print(f"  Cost:       {money(total_usd)}")
    print(f"  Per shot:   {money(result['usd_per_shot'])}")
    print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())