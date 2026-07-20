# China AI Arbitrage

> A multilingual comparison hub for Chinese AI model pricing, coding plans, and per-token API costs — built for developers outside China who want to use these models.

[Live Site](https://www.china-ai-arbitrage.xyz) · [Documentation](docs/getting-started.md) · [中文说明](README.zh-CN.md) · [FAQ](docs/faq.md)

---

## Overview

China AI Arbitrage is an English-first, multilingual content and comparison website that tracks **pricing, plans, quotas, and capabilities of Chinese AI model providers**. It covers both subscription "coding plans" (monthly tiers usable with tools such as Claude Code, Cursor, and OpenCode-style clients) and pay-per-token API pricing.

It is built for international developers, AI engineers, and indie hackers who want to use cheaper Chinese AI models as alternatives to Western frontier APIs, but who face friction from the language barrier, CNY-denominated pricing, China-account requirements, and access risk. The site consolidates that scattered, mostly Chinese-language information into one normalized, multilingual reference.

The site is currently monetized with display advertising. It is **not** affiliated with any of the providers it covers.

## Features

- **Coding plans comparison** — a normalized view of monthly coding-plan tiers across providers
- **API pricing comparison** — per-token pricing for major Chinese AI models, with capability tags (vision, function calling, structured output)
- **Official pricing directory** — deep links to each provider's official pricing page
- **Provider pages** — per-provider detail (e.g. DeepSeek, Kimi/Moonshot, Zhipu GLM, Alibaba Qwen, MiniMax, ByteDance Doubao, Tencent Hunyuan)
- **Model and plan detail pages**
- **Deals** — time-sensitive offers, including off-peak ("time arbitrage") pricing notes
- **Blog** — original analysis and guides, in multiple languages
- **FAQ**
- **Free tools** — a China-access risk checker and an environment fingerprint tool
- **RSS feed** for latest deals and analysis
- **Multilingual**: English, Chinese, Japanese, Korean, German, French

## Providers covered

DeepSeek, Kimi (Moonshot), Zhipu GLM, Alibaba Qwen, MiniMax, ByteDance Doubao, Tencent Hunyuan, Baidu ERNIE, iFLYTEK Spark, and Xiaomi MiMo. (Provider coverage expands over time; treat this list as representative.)

## Screenshots

Screenshots are not bundled in this repository yet. See [`screenshots/README.md`](screenshots/README.md) for the planned list, or visit the [live site](https://www.china-ai-arbitrage.xyz).

## Getting Started

Just visit the site: **https://www.china-ai-arbitrage.xyz**

Use the language switcher to read in English, Chinese, Japanese, Korean, German, or French. Start from the homepage coding-plans comparison, or jump to API pricing, providers, deals, or the blog.

> This repository is a **public showcase**. The application source code is not bundled here. See [License and Source Availability](#license-and-source-availability).

## Use Cases

- **Choosing a coding plan** — compare monthly tiers before subscribing to a Chinese AI provider
- **Estimating API cost** — compare per-token pricing across models for your workload
- **Understanding access risk** — check what account or region requirements a provider has before committing
- **Finding time-based savings** — spot off-peak pricing windows where token costs are lower

## Technology

Confirmed from the project's configuration files:

- [Nuxt 3](https://nuxt.com/) (Vue 3 meta-framework, SSR with caching)
- [Vue 3](https://vuejs.org/)
- [@nuxtjs/i18n](https://i18n.nuxtjs.org/) (6 locales, locale-prefixed URLs)
- [@nuxtjs/sitemap](https://github.com/nuxt-modules/sitemap)
- [@nuxt/image](https://image.nuxt.com/)
- [Prisma](https://www.prisma.io/) with SQLite (schema scaffolded)
- [TypeScript](https://www.typescriptlang.org/) in strict mode
- [Vite](https://vitejs.dev/)
- Node.js >= 22.12.0

## Roadmap

Representative directions (not commitments, subject to change):

- Expand provider and model coverage
- Improve translation completeness across the supported languages
- Add more comparison and "best model for X" guides
- Refine the free tools
- Improve data freshness verification

## Feedback

- For issues with **this showcase repository** (docs, links, screenshots), open a GitHub Issue.
- For factual pricing corrections on the live site, please include the official source link.
- Do not include API keys, tokens, or personal data in public reports. See [SECURITY.md](SECURITY.md).

## License and Source Availability

This repository contains **public product documentation only**. The application source code and the pricing/plans dataset are maintained separately and are **not** bundled here.

No open-source license has been granted for the proprietary source code or dataset. See [`LICENSE-STATUS.md`](LICENSE-STATUS.md).
