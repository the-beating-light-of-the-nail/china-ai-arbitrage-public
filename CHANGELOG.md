# Changelog

All notable changes to **this public repository** will be documented here.
This changelog tracks only the public-facing repository (dataset snapshots,
scripts, docs), not the internal development history of the live site.

## [v2026.08.0] — 2026-08-07

### Added
- **Open dataset snapshots** under `data/` (CC BY 4.0):
  - `plans.json` — 23 coding-plan subscriptions
  - `api-pricing.json` — 29 API models (China vs NA/EU)
  - `data/README.md` (schema docs) and `data/LICENSE` (CC BY 4.0)
- **Comparison CLI** `scripts/compare.py` (MIT) — turns the JSON snapshots
  into Markdown tables; supports `api`, `plans`, and `fetch` subcommands with
  filtering by region/category/provider and sorting.
- **License files**: root `LICENSE` (MIT, covers `scripts/`).
- **Screenshots** (PNG, 2560px @2x): homepage, API pricing, coding plans,
  provider detail (Kimi), plus a social preview image.

### Changed
- Rewrote `README.md` and `README.zh-CN.md`: corrected locale count (24, was
  6), embedded screenshots, documented the dataset + CLI, and expanded
  outbound links to the live site's real pages (plans, API pricing, providers,
  tools, relay stations, RSS, live JSON endpoints).
- Updated `LICENSE-STATUS.md` to reflect that dataset snapshots and scripts
  are now openly licensed.
- Updated `github-metadata.md` (locale count, repository type, notes).

## [Unreleased]

_Initial public showcase repository scaffold._

### Added (initial)
- `README.md` (English) and `README.zh-CN.md` (Simplified Chinese)
- `LICENSE-STATUS.md`, `SECURITY.md`, `ROADMAP.md`, `CONTRIBUTING.md`
- `docs/getting-started.md`, `docs/faq.md`, `docs/privacy-and-security.md`
- `screenshots/README.md` (screenshot inventory)
- `github-metadata.md` (suggested GitHub repository metadata)
- `.gitignore` and `.env.example`
