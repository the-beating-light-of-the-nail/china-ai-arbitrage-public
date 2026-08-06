# Screenshots

Product screenshots used in the README and documentation. Captured at
1280×800 CSS (2560×1600 @2x) with ad/tracker requests blocked for a clean
look.

## Current screenshots

| File | Page | Source URL |
|---|---|---|
| `01-home.png` | Homepage | <https://www.china-ai-arbitrage.xyz> |
| `02-api-pricing.png` | API pricing comparison | <https://www.china-ai-arbitrage.xyz/api-pricing> |
| `03-plans-coding-comparison.png` | Coding plans comparison | <https://www.china-ai-arbitrage.xyz/plans> |
| `04-provider-detail.png` | Provider detail (Kimi) | <https://www.china-ai-arbitrage.xyz/providers/kimi> |
| `social-preview.png` | GitHub social preview (1280×640) | <https://www.china-ai-arbitrage.xyz> |

## Capturing / refreshing

Screenshots are generated with Playwright (headless Chromium). To re-capture:

```bash
# from a scratch dir with playwright installed
node capture.mjs   # see repo history or the project tooling for the script
```

## Privacy checklist (before committing any screenshot)

Verify the screenshot does **not** contain:

- Real API keys or tokens
- Real email addresses or account names
- Real order, payment, or billing information
- Admin-only URLs
- Personal data of any real person
- Browser bookmark bars with sensitive content

When capturing pages with third-party ad units, block ad requests (the current
set blocks Google ads/Analytics domains) to keep the showcase clean.
