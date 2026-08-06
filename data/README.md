# Dataset — China AI Pricing Snapshots

Machine-readable snapshots of the pricing data published on
[china-ai-arbitrage.xyz](https://www.china-ai-arbitrage.xyz).

**License:** [CC BY 4.0](LICENSE) — free to share and adapt, including
commercially, with attribution to
`China AI Arbitrage (https://www.china-ai-arbitrage.xyz)`.

## Files

| File | Contents | Live endpoint (always up to date) |
|---|---|---|
| `plans.json` | Coding-plan subscriptions (monthly tiers usable with Claude Code, Cursor, OpenCode-style clients) | <https://www.china-ai-arbitrage.xyz/data/plans.json> |
| `api-pricing.json` | Per-token API pricing, China vs North America/Europe providers | <https://www.china-ai-arbitrage.xyz/data/api-pricing.json> |

The copies in this directory are periodic snapshots. For the freshest
data, use the live endpoints above, or run
`python3 scripts/compare.py --fetch` to update the local snapshots.

## Schema notes

Both files carry inline field documentation:

- `_说明` — human-readable description of the dataset
- `_fields` — per-field documentation

Common conventions:

- **Multilingual fields** (`platform`, `plan`, `provider`, `model`,
  `note`, …) are objects keyed by locale code (`en`, `zh`, `zh-TW`,
  `ja`, `ko`, `de`, `fr`, `es`, …). Fall back to `en` when a key is
  missing.
- **Prices** are display strings with the currency symbol included
  (e.g. `¥3.00`, `$0.30`), per 1M tokens for API pricing. Parse the
  numeric part if you need to compute; mind the currency.
- `—` means "not applicable / not published".
- `url` / `platform_url` always point to the provider's **official**
  pricing page, so every record can be verified upstream.

## Quick example

```bash
# Cheapest Chinese code models by input price
python3 scripts/compare.py api --region CN --category code --sort input --limit 10

# All coding plans as a Markdown table
python3 scripts/compare.py plans
```

## Data corrections

Prices change. If you spot a stale or wrong record, please open an
issue with a link to the provider's official pricing page — see
[CONTRIBUTING.md](../CONTRIBUTING.md).

## Freshness & sync

Snapshots are re-copied from the live site when its dataset changes
materially (typically weekly to monthly). The commit history of this
directory doubles as the dataset's change log.
