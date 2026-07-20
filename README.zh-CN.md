# China AI Arbitrage（中国 AI 套利）

> 一个多语言的“中国 AI 模型”比价与资讯站 —— 汇总国产大模型的定价、订阅套餐与按 Token 计费的 API 成本，面向海外开发者。

[在线站点](https://www.china-ai-arbitrage.xyz) · [使用文档](docs/getting-started.md) · [English](README.md) · [常见问题](docs/faq.md)

---

## 项目简介

China AI Arbitrage 是一个以英文为主、多语言的内容与比价网站，追踪 **中国 AI 模型服务商的定价、套餐、配额与能力**。既覆盖订阅制的“编程套餐”（可与 Claude Code、Cursor、OpenCode 等客户端配合使用的月度套餐），也覆盖按 Token 计费的 API 定价。

它面向希望使用价格更低的中国 AI 模型、替代西方前沿 API 的海外开发者、AI 工程师和独立开发者。这些用户常常面临语言障碍、人民币计价、中国账号要求以及访问风险等摩擦。本站把原本分散、以中文为主的信息汇总为一个规范化、多语言的参考入口。

站点当前通过展示广告变现，**不**隶属于其收录的任何服务商。

## 核心功能

- **编程套餐对比** —— 跨服务商的月度套餐规范化视图
- **API 定价对比** —— 主流国产模型的按 Token 定价，附带能力标签（视觉、函数调用、结构化输出）
- **官方定价目录** —— 各服务商官方定价页直链
- **服务商页面** —— 单服务商详情（如 DeepSeek、Kimi/月之暗面、智谱 GLM、阿里通义千问、MiniMax、字节豆包、腾讯混元）
- **模型与套餐详情页**
- **优惠 / Deals** —— 限时优惠，含“分时套利”（低谷时段更低价）说明
- **博客** —— 多语言原创分析与指南
- **FAQ**
- **免费工具** —— 中国访问风险检测器、环境指纹工具
- **RSS 订阅**，获取最新优惠与分析
- **多语言**：英语、中文、日语、韩语、德语、法语

## 收录的服务商

DeepSeek、Kimi（月之暗面）、智谱 GLM、阿里通义千问、MiniMax、字节豆包、腾讯混元、百度文心一言、科大讯飞星火、小米 MiMo。（服务商覆盖会持续扩展，以上为代表性列表。）

## 截图

暂未附带截图。计划补充的截图清单见 [`screenshots/README.md`](screenshots/README.md)，或直接访问 [在线站点](https://www.china-ai-arbitrage.xyz)。

## 快速开始

直接访问站点：**https://www.china-ai-arbitrage.xyz**

通过语言切换器阅读英文、中文、日文、韩文、德文或法文。可从首页的编程套餐对比开始，也可进入 API 定价、服务商、优惠或博客板块。

> 本仓库为 **公开展示仓库**，不包含应用源代码。详见下文 [许可与源码可用性](#许可与源码可用性)。

## 适用场景

- **选择编程套餐** —— 订阅国产 AI 服务商前，横向比较月度套餐
- **估算 API 成本** —— 针对你的负载，比较各模型的按 Token 价格
- **了解访问风险** —— 在决定前核查服务商的账号或地区要求
- **发现分时优惠** —— 找到 Token 成本更低的低谷时段

## 技术栈

以下技术均经项目配置文件确认：

- [Nuxt 3](https://nuxt.com/)（Vue 3 元框架，SSR + 缓存）
- [Vue 3](https://vuejs.org/)
- [@nuxtjs/i18n](https://i18n.nuxtjs.org/)（6 种语言，带语言前缀路由）
- [@nuxtjs/sitemap](https://github.com/nuxt-modules/sitemap)
- [@nuxt/image](https://image.nuxt.com/)
- [Prisma](https://www.prisma.io/) + SQLite（Schema 已搭建）
- 严格模式的 [TypeScript](https://www.typescriptlang.org/)
- [Vite](https://vitejs.dev/)
- Node.js >= 22.12.0

## 路线图

代表性方向（非承诺，可能调整）：

- 扩充服务商与模型覆盖
- 提升各支持语言的翻译完整度
- 增加更多对比与“某场景最佳模型”指南
- 完善免费工具
- 改进数据时效性校验

## 反馈

- 关于 **本展示仓库**（文档、链接、截图）的问题，请提 GitHub Issue。
- 关于线上站点的定价更正，请附上官方来源链接。
- 请勿在公开报告中包含 API Key、Token 或个人数据。见 [SECURITY.md](SECURITY.md)。

## 许可与源码可用性

本仓库仅包含 **公开产品文档**。应用源代码与定价/套餐数据集另行维护，**不** 包含于此。

未对专有源代码或数据集授予任何开源许可证。详见 [`LICENSE-STATUS.md`](LICENSE-STATUS.md)。
