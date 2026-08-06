# China AI Arbitrage（中国 AI 套利）

> 一个面向海外开发者的**国产 AI 模型定价开放数据集与多语言比价站** —— 汇总编程套餐订阅与按 Token 计费的 API 成本。

[![代码许可: MIT](https://img.shields.io/badge/代码-MIT-blue.svg)](LICENSE)
[![数据许可: CC BY 4.0](https://img.shields.io/badge/数据-CC%20BY%204.0-green.svg)](data/LICENSE)
[![在线状态](https://img.shields.io/website?url=https%3A%2F%2Fwww.china-ai-arbitrage.xyz&label=在线站点)](https://www.china-ai-arbitrage.xyz)

🌐 **在线站点：** <https://www.china-ai-arbitrage.xyz> · 📄 [English](README.md) · ❓ [常见问题](docs/faq.md) · 📚 [使用文档](docs/getting-started.md)

---

## 本仓库是什么

一份可公开引用的**国产 AI 定价数据集**，加一个小巧的命令行工具把它切成对比表，外加 [china-ai-arbitrage.xyz](https://www.china-ai-arbitrage.xyz) 比价站的文档。

| | |
|---|---|
| 📊 **数据集** | **23 个编程套餐** + **29 个 API 模型**，覆盖 **12+ 家服务商**，**24 种语言**。[CC BY 4.0](data/LICENSE) 授权，注明出处即可自由使用。 |
| 🔧 **命令行** | `scripts/compare.py` 把 JSON 转成 Markdown 对比表（纯 Python 标准库，零依赖）。[MIT](LICENSE) 授权。 |
| 🌐 **在线站点** | 完整交互站点 —— [编程套餐对比](https://www.china-ai-arbitrage.xyz/plans)、[API 定价](https://www.china-ai-arbitrage.xyz/api-pricing)、[服务商页](https://www.china-ai-arbitrage.xyz/providers)、[免费工具](https://www.china-ai-arbitrage.xyz/tools)。 |

站点通过展示广告变现，**不**隶属于所收录的任何服务商。所有价格均汇总自服务商官方公开的定价页。

## 截图

| [首页](https://www.china-ai-arbitrage.xyz) | [API 定价](https://www.china-ai-arbitrage.xyz/api-pricing) |
|:---:|:---:|
| ![首页](screenshots/01-home.png) | ![API 定价](screenshots/02-api-pricing.png) |

| [编程套餐](https://www.china-ai-arbitrage.xyz/plans) | [服务商页 — Kimi](https://www.china-ai-arbitrage.xyz/providers/kimi) |
|:---:|:---:|
| ![编程套餐](screenshots/03-plans-coding-comparison.png) | ![服务商详情](screenshots/04-provider-detail.png) |

## 数据集

两个 JSON 快照位于 [`data/`](data/)，站点同时也以实时端点发布同一份数据——你可以固定快照，也可以随时拉取最新。

| 快照 | 记录数 | 实时端点 |
|---|---|---|
| [`data/plans.json`](data/plans.json) | 23 个编程套餐订阅 | `https://www.china-ai-arbitrage.xyz/data/plans.json` |
| [`data/api-pricing.json`](data/api-pricing.json) | 29 个 API 模型（中国 vs 北美/欧洲） | `https://www.china-ai-arbitrage.xyz/data/api-pricing.json` |

多语言字段（`platform`、`model`、`note` 等）是按 locale 为键的对象（`en`、`zh`、`ja`、`ko`、`de`、`fr`…）。价格为带币种符号的展示字符串（如 `¥3.00`、`$0.30`），API 按每百万 Token 计。每条记录都回链到服务商**官方**定价页（`url`），任何数值都可上游核验。完整 schema 见 [`data/README.md`](data/README.md)。

### 快速开始

```bash
# 按输入价排序，看最便宜的中国代码模型
python3 scripts/compare.py api --region CN --category code --sort input --limit 5

# 全部编程套餐
python3 scripts/compare.py plans

# 从在线站点刷新本地快照
python3 scripts/compare.py fetch
```

输出示例（`api --region CN --category code --sort input --limit 5`）：

```markdown
| Provider | Model | Input /1M | Cached /1M | Output /1M | Context | Region |
|---|---|---|---|---|---|---|
| Xiaomi (MiMo) | MiMo-V2.5-Pro | $0.435 | — | $0.87 | 1M | CN |
| Kimi (Moonshot AI) | Kimi K2.7 Code | ¥6.50 | — | ¥27.00 | 262K | CN |
| Kimi (Moonshot AI) | Kimi K3 | ¥20.00 | ¥2.00 | ¥100.00 | 1M | CN |
```

## 在线站点工具

| 工具 | 作用 |
|---|---|
| [编程套餐对比](https://www.china-ai-arbitrage.xyz/plans) | 跨服务商的月度套餐规范化对比 |
| [API 定价对比](https://www.china-ai-arbitrage.xyz/api-pricing) | 按 Token 定价，附能力标签（视觉、函数调用…） |
| [额度对比](https://www.china-ai-arbitrage.xyz/quota-comparison) | 各套餐额度/性价比横向比较 |
| [API 中转站](https://www.china-ai-arbitrage.xyz/api-relays) | 第三方中转/分销商对比 |
| [账号报价板](https://www.china-ai-arbitrage.xyz/account-prices) | 灰产账号市场价格看板 |
| [中国访问风险检测](https://www.china-ai-arbitrage.xyz/tools/cn-risk) | 订阅前核查地区/账号要求 |
| [环境指纹检测](https://www.china-ai-arbitrage.xyz/tools/env-fingerprint) | 检测代理/地区指纹问题 |
| [RSS 订阅](https://www.china-ai-arbitrage.xyz/feed.xml) | 最新分析与优惠 |

## 收录的服务商

DeepSeek、[Kimi（月之暗面）](https://www.china-ai-arbitrage.xyz/providers/kimi)、
[智谱 GLM](https://www.china-ai-arbitrage.xyz/providers/zhipu)、
[阿里通义千问](https://www.china-ai-arbitrage.xyz/providers/qwen)、
MiniMax、字节豆包、腾讯混元、百度文心一言、科大讯飞星火、小米 MiMo 等。
覆盖持续扩展，完整列表见在线 [服务商索引](https://www.china-ai-arbitrage.xyz/providers)。

## 技术栈

以下技术均经项目配置文件确认：

- [Nuxt 3](https://nuxt.com/)（Vue 3 元框架，SSR + 缓存）+ [Vue 3](https://vuejs.org/)
- [@nuxtjs/i18n](https://i18n.nuxtjs.org/) —— **24 种语言**，带语言前缀路由（英文为默认）
- [@nuxtjs/sitemap](https://github.com/nuxt-modules/sitemap)、[@nuxt/image](https://image.nuxt.com/)
- [Prisma](https://www.prisma.io/) + SQLite、严格模式 [TypeScript](https://www.typescriptlang.org/)、[Vite](https://vitejs.dev/)
- Node.js >= 22.12.0

## 适用场景

- **选择编程套餐** —— 订阅前横向比较月度套餐
- **估算 API 成本** —— 针对你的负载比较按 Token 价格
- **了解访问风险** —— 提前核查账号/地区要求
- **发现分时优惠** —— 找到 Token 成本更低的低谷时段

## 数据纠错与反馈

价格变动频繁。若发现记录陈旧或有误：

- 提一个 [Issue](https://github.com/the-beating-light-of-the-nail/china-ai-arbitrage-public/issues)，附上服务商**官方**定价页链接，或
- 参见 [CONTRIBUTING.md](CONTRIBUTING.md)。

请勿在报告中包含 API Key、Token 或个人数据 —— 见 [SECURITY.md](SECURITY.md)。

## 许可

| 组件 | 许可 |
|---|---|
| `scripts/`（命令行） | [MIT](LICENSE) |
| `data/`（数据快照） | [CC BY 4.0](data/LICENSE) —— 注明 `China AI Arbitrage (https://www.china-ai-arbitrage.xyz)` |
| 文档与截图 | 保留所有权利 |
| 在线站点应用源码 | 专有 —— **不**在本仓库 |

详见 [`LICENSE-STATUS.md`](LICENSE-STATUS.md)。

## 路线图

代表性方向（非承诺）：

- 扩充服务商与模型覆盖
- 增加每周/每月自动刷新快照
- 增加更多"某场景最佳模型"对比指南
- 改进数据时效性校验
