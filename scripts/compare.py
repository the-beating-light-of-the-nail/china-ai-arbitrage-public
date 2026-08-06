#!/usr/bin/env python3
"""compare.py — turn the China AI Arbitrage pricing snapshots into Markdown tables.

Stdlib only. Reads the JSON snapshots in ../data (or fetches fresh copies
from the live site) and prints comparison tables.

Usage:
    python3 scripts/compare.py api    [--region CN|US|EU|global]
                                      [--category text|multimodal|code]
                                      [--provider NAME] [--sort input|output]
                                      [--limit N] [--lang LOCALE]
    python3 scripts/compare.py plans  [--provider NAME] [--lang LOCALE]
    python3 scripts/compare.py fetch

Data:   https://www.china-ai-arbitrage.xyz/data/plans.json
        https://www.china-ai-arbitrage.xyz/data/api-pricing.json
License: data snapshots are CC BY 4.0 (see ../data/LICENSE); this script is MIT.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.request
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
BASE_URL = "https://www.china-ai-arbitrage.xyz/data"

FILES = {
    "plans": "plans.json",
    "api": "api-pricing.json",
}


def fetch() -> None:
    """Download the latest snapshots from the live site into data/."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    for name in FILES.values():
        url = f"{BASE_URL}/{name}"
        dest = DATA_DIR / name
        print(f"fetching {url} -> {dest}")
        with urllib.request.urlopen(url, timeout=30) as resp:
            dest.write_bytes(resp.read())
    print("done.")


def load(kind: str) -> dict:
    path = DATA_DIR / FILES[kind]
    if not path.exists():
        sys.exit(f"error: {path} not found — run `python3 scripts/compare.py fetch` first")
    return json.loads(path.read_text(encoding="utf-8"))


def pick(value, lang: str = "en") -> str:
    """Resolve a multilingual LangObj field to a single string."""
    if isinstance(value, dict):
        return str(value.get(lang) or value.get("en") or next(iter(value.values()), ""))
    return "" if value is None else str(value)


def money_to_float(s: str):
    """'¥3.00' / '$0.30' -> 3.0 / 0.3 ; '—' -> None"""
    m = re.search(r"[\d.]+", s or "")
    return float(m.group()) if m else None


def md_table(headers: list[str], rows: list[list[str]]) -> str:
    out = ["| " + " | ".join(headers) + " |",
           "|" + "---|" * len(headers)]
    out += ["| " + " | ".join(r) + " |" for r in rows]
    return "\n".join(out)


def cmd_api(args) -> None:
    models = load("api").get("models", [])
    if args.region:
        models = [m for m in models if m.get("region", "CN") == args.region]
    if args.category:
        models = [m for m in models if m.get("category") == args.category]
    if args.provider:
        needle = args.provider.lower()
        models = [m for m in models if needle in pick(m.get("provider")).lower()]

    key = "input_price" if args.sort == "input" else "output_price"
    models.sort(key=lambda m: (money_to_float(m.get(key, "")) is None,
                               money_to_float(m.get(key, "")) or 0))
    if args.limit:
        models = models[: args.limit]

    rows = [[
        pick(m.get("provider"), args.lang),
        pick(m.get("model"), args.lang),
        m.get("input_price", ""),
        m.get("input_price_cached") or "—",
        m.get("output_price", ""),
        m.get("context", ""),
        m.get("region", "CN"),
    ] for m in models]
    print(md_table(
        ["Provider", "Model", "Input /1M", "Cached /1M", "Output /1M", "Context", "Region"],
        rows,
    ))


def cmd_plans(args) -> None:
    plans = load("plans").get("plans", [])
    if args.provider:
        needle = args.provider.lower()
        plans = [p for p in plans
                 if needle in pick(p.get("platform")).lower()
                 or needle in str(p.get("provider_slug", "")).lower()]

    rows = [[
        pick(p.get("platform"), args.lang),
        pick(p.get("plan"), args.lang),
        p.get("price", ""),
        pick(p.get("billing"), args.lang),
        str(p.get("models", "")),
        str(p.get("tools", "")),
        p.get("limit_month", "") or "—",
    ] for p in plans]
    print(md_table(
        ["Platform", "Plan", "Entry price", "Billing", "Models", "Tools", "Monthly limit"],
        rows,
    ))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)

    def common(p):
        p.add_argument("--provider", help="filter by provider/platform name (substring)")
        p.add_argument("--lang", default="en",
                       help="locale for multilingual fields (default: en)")

    p_api = sub.add_parser("api", help="per-token API pricing table")
    common(p_api)
    p_api.add_argument("--region", choices=["CN", "US", "EU", "global"])
    p_api.add_argument("--category", choices=["text", "multimodal", "code"])
    p_api.add_argument("--sort", choices=["input", "output"], default="input")
    p_api.add_argument("--limit", type=int)
    p_api.set_defaults(func=cmd_api)

    p_plans = sub.add_parser("plans", help="coding-plan subscription table")
    common(p_plans)
    p_plans.set_defaults(func=cmd_plans)

    p_fetch = sub.add_parser("fetch", help="download fresh snapshots from the live site")
    p_fetch.set_defaults(func=lambda _args: fetch())

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
