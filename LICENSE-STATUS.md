# License Status

This repository contains **public documentation, open data snapshots, and
utility scripts** for [China AI Arbitrage](https://www.china-ai-arbitrage.xyz).
The application source code of the live site is **not** included.

## What is in this repository, and under which license

| Content | Location | License |
|---|---|---|
| Utility scripts (pricing comparison CLI) | `scripts/` | [MIT](LICENSE) |
| Pricing dataset snapshots | `data/` | [CC BY 4.0](data/LICENSE) |
| Product documentation | `README*.md`, `docs/`, `*.md` | All rights reserved (see below) |
| Screenshots | `screenshots/` | All rights reserved (see below) |
| Repository housekeeping | `.gitignore`, `.env.example`, etc. | MIT |

## What is NOT in this repository

- The application source code (Nuxt pages, components, server routes, i18n config)
- Provider logos and blog content
- Deployment configuration

The application source code remains proprietary. No open-source license is
granted for it; reuse, redistribution, or modification is not permitted
without explicit written permission.

## About the dataset

The snapshots in `data/` are licensed under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). You may share and
adapt them, including commercially, as long as you attribute:

> China AI Arbitrage (https://www.china-ai-arbitrage.xyz), CC BY 4.0

The same data is also served as live JSON endpoints
(`https://www.china-ai-arbitrage.xyz/data/plans.json`,
`https://www.china-ai-arbitrage.xyz/data/api-pricing.json`). The CC BY 4.0
grant applies to the snapshot files in this repository.

## A note on third-party content

Provider names, model names, and logos referenced by this project belong to
their respective owners. This project is an independent comparison/reference
site and is **not** affiliated with, endorsed by, or sponsored by any of the
providers it covers. Pricing data is compiled from providers' official,
publicly available pricing pages.
