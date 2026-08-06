# China AI Arbitrage

> An open dataset and multilingual comparison hub for **Chinese AI model pricing** — coding-plan subscriptions and per-token API costs — built for developers outside China.

[![License: MIT](https://img.shields.io/badge/code-MIT-blue.svg)](LICENSE)
[![Data: CC BY 4.0](https://img.shields.io/badge/data-CC%20BY%204.0-green.svg)](data/LICENSE)
[![Live Site](https://img.shields.io/website?url=https%3A%2F%2Fwww.china-ai-arbitrage.xyz&label=live%20site)](https://www.china-ai-arbitrage.xyz)

🌐 **Live site:** <https://www.china-ai-arbitrage.xyz> · 📄 [中文说明](README.zh-CN.md) · ❓ [FAQ](docs/faq.md) · 📚 [Getting started](docs/getting-started.md)

---

## What this repository is

A public, citable **pricing dataset** for Chinese AI models, plus a small CLI to
slice it into comparison tables, plus the documentation for the
[china-ai-arbitrage.xyz](https://www.china-ai-arbitrage.xyz) comparison site.

| | |
|---|---|
| 📊 **Dataset** | Machine-readable snapshots of **23 coding plans** and **29 API models** across **12+ providers**, in **24 languages**. Licensed [CC BY 4.0](data/LICENSE) — free to reuse with attribution. |
| 🔧 **CLI** | `scripts/compare.py` turns the JSON into Markdown comparison tables (Python stdlib, no deps). Licensed [MIT](LICENSE). |
| 🌐 **Live site** | The full interactive site — [coding plans comparison](https://www.china-ai-arbitrage.xyz/plans), [API pricing](https://www.china-ai-arbitrage.xyz/api-pricing), [provider pages](https://www.china-ai-arbitrage.xyz/providers), [free tools](https://www.china-ai-arbitrage.xyz/tools). |

The site is monetized with display ads and is **not** affiliated with any
provider it covers. All prices are compiled from providers' official, publicly
available pricing pages.

## Screenshots

| [Homepage](https://www.china-ai-arbitrage.xyz) | [API pricing](https://www.china-ai-arbitrage.xyz/api-pricing) |
|:---:|:---:|
| ![Homepage](screenshots/01-home.png) | ![API pricing](screenshots/02-api-pricing.png) |

| [Coding plans](https://www.china-ai-arbitrage.xyz/plans) | [Provider page — Kimi](https://www.china-ai-arbitrage.xyz/providers/kimi) |
|:---:|:---:|
| ![Coding plans](screenshots/03-plans-coding-comparison.png) | ![Provider detail](screenshots/04-provider-detail.png) |

## The dataset

Two JSON snapshots live under [`data/`](data/). The same data is also published
as live endpoints on the site, so you can either pin a snapshot or fetch fresh.

| Snapshot | Records | Live endpoint |
|---|---|---|
| [`data/plans.json`](data/plans.json) | 23 coding-plan subscriptions | `https://www.china-ai-arbitrage.xyz/data/plans.json` |
| [`data/api-pricing.json`](data/api-pricing.json) | 29 API models (China vs NA/EU) | `https://www.china-ai-arbitrage.xyz/data/api-pricing.json` |

Multilingual text fields (`platform`, `model`, `note`, …) are objects keyed by
locale (`en`, `zh`, `ja`, `ko`, `de`, `fr`, …). Prices are display strings with
the currency symbol included (e.g. `¥3.00`, `$0.30`), per 1M tokens for API.
Every record links back to the provider's **official** pricing page (`url`) so
any value can be verified upstream. See [`data/README.md`](data/README.md) for
the full schema.

### Quick start

```bash
# Cheapest Chinese code models by input price
python3 scripts/compare.py api --region CN --category code --sort input --limit 5

# All coding plans
python3 scripts/compare.py plans

# Refresh the local snapshots from the live site
python3 scripts/compare.py fetch
```

Example output (`api --region CN --category code --sort input --limit 5`):

```markdown
| Provider | Model | Input /1M | Cached /1M | Output /1M | Context | Region |
|---|---|---|---|---|---|---|
| Xiaomi (MiMo) | MiMo-V2.5-Pro | $0.435 | — | $0.87 | 1M | CN |
| Kimi (Moonshot AI) | Kimi K2.7 Code | ¥6.50 | — | ¥27.00 | 262K | CN |
| Kimi (Moonshot AI) | Kimi K3 | ¥20.00 | ¥2.00 | ¥100.00 | 1M | CN |
```

## Online tools on the live site

| Tool | What it does |
|---|---|
| [Coding plans comparison](https://www.china-ai-arbitrage.xyz/plans) | Monthly subscription tiers across providers, normalized |
| [API pricing comparison](https://www.china-ai-arbitrage.xyz/api-pricing) | Per-token pricing with capability tags (vision, function calling, …) |
| [Quota comparison](https://www.china-ai-arbitrage.xyz/quota-comparison) | Side-by-side quota/value across plans |
| [API relay stations](https://www.china-ai-arbitrage.xyz/api-relays) | Third-party relay/reseller comparison |
| [Account prices](https://www.china-ai-arbitrage.xyz/account-prices) | Gray-market account pricing board |
| [China-access risk checker](https://www.china-ai-arbitrage.xyz/tools/cn-risk) | Check region/account requirements before subscribing |
| [Environment fingerprint](https://www.china-ai-arbitrage.xyz/tools/env-fingerprint) | Detect proxy/region fingerprint issues |
| [RSS feed](https://www.china-ai-arbitrage.xyz/feed.xml) | Latest analysis and deals |

## Providers covered

DeepSeek, [Kimi (Moonshot)](https://www.china-ai-arbitrage.xyz/providers/kimi),
[Zhipu GLM](https://www.china-ai-arbitrage.xyz/providers/zhipu),
[Alibaba Qwen](https://www.china-ai-arbitrage.xyz/providers/qwen), MiniMax,
ByteDance Doubao, Tencent Hunyuan, Baidu ERNIE, iFLYTEK Spark, Xiaomi MiMo,
and more. Coverage expands over time; see the live
[providers index](https://www.china-ai-arbitrage.xyz/providers) for the current
list.

## Technology

Confirmed from the project's configuration files:

- [Nuxt 3](https://nuxt.com/) (Vue 3 meta-framework, SSR with caching) + [Vue 3](https://vuejs.org/)
- [@nuxtjs/i18n](https://i18n.nuxtjs.org/) — **24 locales**, locale-prefixed URLs (English default)
- [@nuxtjs/sitemap](https://github.com/nuxt-modules/sitemap), [@nuxt/image](https://image.nuxt.com/)
- [Prisma](https://www.prisma.io/) + SQLite, strict [TypeScript](https://www.typescriptlang.org/), [Vite](https://vitejs.dev/)
- Node.js >= 22.12.0

## Use cases

- **Choose a coding plan** — compare monthly tiers before subscribing
- **Estimate API cost** — compare per-token pricing for your workload
- **Understand access risk** — check account/region requirements up front
- **Find time-based savings** — spot off-peak ("time arbitrage") pricing windows

## Data corrections & feedback

Prices change constantly. If a record is stale or wrong:

- Open an [Issue](https://github.com/the-beating-light-of-the-nail/china-ai-arbitrage-public/issues) with a link to the provider's **official** pricing page, or
- See [CONTRIBUTING.md](CONTRIBUTING.md).

Do not include API keys, tokens, or personal data in reports — see
[SECURITY.md](SECURITY.md).

## License

| Component | License |
|---|---|
| `scripts/` (CLI) | [MIT](LICENSE) |
| `data/` (dataset snapshots) | [CC BY 4.0](data/LICENSE) — attribute `China AI Arbitrage (https://www.china-ai-arbitrage.xyz)` |
| Documentation & screenshots | All rights reserved |
| Live site application source | Proprietary — **not** in this repository |

Full details in [`LICENSE-STATUS.md`](LICENSE-STATUS.md).

## Roadmap

Representative directions (not commitments):

- Expand provider and model coverage
- Add weekly/monthly automated snapshot refresh
- More "best model for X" comparison guides
- Improve data-freshness verification
