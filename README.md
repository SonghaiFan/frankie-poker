<h1 align="center"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/brand/icon-dark.svg"><img src=".github/brand/icon-light.svg" width="56" height="56" alt=""></picture><br>Frankie Poker</h1>

<p align="center"><b>Play poker with language models. Give them a strategy. See how they play.</b></p>

<p align="center">和语言模型一起打扑克。给它们策略，看看它们如何出牌。</p>

<p align="center"><a href="https://poker.songhai.site">Open app / 打开应用</a> · <a href="docs/guide.md">Guide / 指南</a> · <a href="https://github.com/SonghaiFan/frankie-poker/issues">Issues</a></p>

<p align="center"><img src="docs/images/gameplay-desktop.gif" width="760" alt="Frankie Poker — live desktop gameplay recording"></p>

## Your first table / 第一张牌桌

No-Limit Texas Hold'em against live language models or offline local bots, with one shared virtual bankroll across six rooms:

无限注德州扑克实验场，可免密钥离线练习，也可接入真实大模型同桌对弈：

- **Six rooms, one bankroll / 六个牌室，一份资金**：Warm up free in **Local Practice** (1,000 practice chips, rule-based opponents, no API key), or climb from `1/2` (*Footscray Social Room*) through *Box Hill*, *Glen Waverley*, and *Balwyn Hill* up to `2,500/5,000` (*Toorak Estate*). / 免登录即可在 **Local Practice** 用 1,000 免费筹码热身，也可随虚拟资金一路从 `1/2` 盲注打到 `2,500/5,000` 的 *Toorak Estate*。
- **Live LLM opponents / 真实大模型同桌对弈**：Configure your own OpenRouter key in **AI connection** to seat GPT, Claude, Gemini, DeepSeek, Grok, Kimi, and JEV around the same table. / 点击头像打开 **AI 连接**填入自己的 OpenRouter Key，即可让多个主流大模型同桌博弈。
- **Editable per-seat strategies & hand log / 可编辑策略与逐街复盘**：Customize each seat's instructions with live poker variables (made hand, draws, board texture, win chance), preview exact prompts street by street before playing, and follow every seat's VPIP, PFR, AF, and decision reasoning in the hand log. / 支持用实时牌局变量（成牌、听牌、牌面结构、胜率）定制每个座位的策略指令，上桌前逐街预览完整上下文，并在牌局日志中查看各座位 VPIP/PFR/AF 与行动解释。

### Screenshots / 界面截图

<table>
  <tr>
    <td width="50%"><img src="docs/images/lobby-current.png" alt="Six poker rooms, virtual bankroll, and customizable table seats"><br>Six-room lobby / 六牌室与座位大厅</td>
    <td width="50%"><img src="docs/images/strategy.png" alt="Editable AI strategy prompt and street-by-street decision preview with live poker variables"><br>Strategy & street preview / 策略编辑与逐街预览</td>
  </tr>
</table>

[Table quick start / 牌桌入门](docs/quickstart.zh-CN.md) · [Strategy variables / 策略变量](docs/variable-plugins.md)

## Quick Start / 本地运行

Requires Node.js 22+ and npm. **Local Practice** runs offline with no API key. For OpenRouter model venues or headless CLI tournaments, copy [`.env.example`](.env.example) to `.env.local` and set `OPENROUTER_API_KEY` (local development only—never deploy a build containing an embedded key).

需要 Node.js 22+ 与 npm。**Local Practice** 可完全离线运行，无需 API key。如需连接 OpenRouter 模型场馆或运行命令行锦标赛，请复制 [`.env.example`](.env.example) 为 `.env.local` 并填入 `OPENROUTER_API_KEY`（仅限本地开发，切勿部署包含内嵌密钥的构建产物）。

```sh
git clone https://github.com/SonghaiFan/frankie-poker.git
cd frankie-poker
npm ci
npm run dev
```

## Architecture & Structure / 技术栈与目录结构

Built with **React 19**, **TypeScript**, **Vite 6**, **Tailwind CSS 4**, **Framer Motion**, **Matter.js**, **Lucide React**, and **LobeHub Icons**.

基于 **React 19**、**TypeScript**、**Vite 6**、**Tailwind CSS 4**、**Framer Motion**、**Matter.js**、**Lucide React** 与 **LobeHub Icons** 构建。

- `App.tsx`, `constants.ts`, `types.ts` — Application entry, venue presets, and core poker domain types<br>应用主入口、牌室预设与核心德州扑克类型定义
- `components/` — Table UI, prompt editor, street preview, lobby, and AI connection settings<br>牌桌界面、提示词编辑器、逐街预览、大厅与 AI 连接配置组件
- `services/` — Poker rules engine, prompt preview builder, OpenRouter provider clients, and bankroll storage<br>扑克引擎、请求预览构造、OpenRouter 模型适配与本地资金存储
- `plugins/` — Extensible poker formula and algorithm plugins ([plugins/AGENTS.md](plugins/AGENTS.md))<br>可扩展的扑克变量公式与算法插件系统
- `scripts/` — Local practice tests, variable plugin checks, AI connection test, and headless tournament runner<br>本地练习测试、变量插件测试、连接检测与无头锦标赛脚本
- `docs/` — [Agent guide](docs/agent-guide.md), [plugin guides](docs/algorithm-plugins.md), and [project guide](docs/guide.md) (also read [AGENTS.md](AGENTS.md))<br>[Agent 指南](docs/agent-guide.md)、[插件文档](docs/algorithm-plugins.md)与[项目指南](docs/guide.md)（同时参阅 [AGENTS.md](AGENTS.md)）

## Development & Testing / 开发与测试

| Command / 命令 | Description / 说明 |
| --- | --- |
| `npm run dev` | Start Vite dev server / 启动 Vite 开发服务器 |
| `npm run build` | Build production bundle (`vite build`) / 构建生产版本 |
| `npm run preview` | Preview production build locally / 本地预览生产构建 |
| `npm run test:local` | Run offline Local Practice engine check / 运行离线本地练习引擎测试 |
| `npm run test:variables` | Verify poker variables and formula plugins / 校验扑克变量与公式插件 |
| `npm run test:connection` | Test OpenRouter model connection / 测试 OpenRouter 模型连接 |
| `npm run tournament` | Run headless CLI tournament with `.env.local` / 使用 `.env.local` 运行无头锦标赛 |

## Contributing / 参与贡献

1. Fork the repo and create a branch from `main`; read [CONTRIBUTING.md](CONTRIBUTING.md) and [AGENTS.md](AGENTS.md) before changing strategy variables or plugins.<br>Fork 本仓库并从 `main` 创建分支；修改策略变量或插件前请先阅读 [CONTRIBUTING.md](CONTRIBUTING.md) 与 [AGENTS.md](AGENTS.md)。
2. Verify your changes with `npm run test:local`, `npm run test:variables`, and `npm run build`.<br>运行 `npm run test:local`、`npm run test:variables` 与 `npm run build` 验证改动。
3. Open a Pull Request describing your changes and test output.<br>提交 Pull Request，说明改动内容与测试结果。

## License / 许可证

Licensed under the [MIT License](LICENSE). Third-party assets and attributions are listed in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

本项目采用 [MIT 许可证](LICENSE)，第三方素材与致谢见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。

---

<!-- series-footer:start -->

<p align="center">
<a href="https://github.com/SonghaiFan/frankie-dictionary"><picture data-monochrome="frankie-dictionary"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-dictionary-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-dictionary.png" width="32" height="32" alt="Blue Dictionary" title="Blue Dictionary" /></picture></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-mbti"><picture data-monochrome="frankie-mbti"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-mbti-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-mbti.png" width="32" height="32" alt="Frankie MBTI" title="Frankie MBTI" /></picture></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-cards"><picture data-monochrome="frankie-cards"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-cards-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-cards.png" width="32" height="32" alt="Frankie Cards" title="Frankie Cards" /></picture></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-onitama"><picture data-monochrome="frankie-onitama"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-onitama-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-onitama.png" width="32" height="32" alt="Frankie Onitama" title="Frankie Onitama" /></picture></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-owspace-api"><picture data-monochrome="frankie-owspace-api"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-owspace-api-badge-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-owspace-api-badge.png" width="32" height="32" alt="OWSPACE Archive" title="OWSPACE Archive · API" /></picture></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-poker"><picture data-monochrome="frankie-poker"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-poker-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-poker.png" width="32" height="32" alt="Frankie Poker" title="Frankie Poker" /></picture></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-werewolf"><picture data-monochrome="frankie-werewolf"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-werewolf-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-werewolf.png" width="32" height="32" alt="Werewolf Local" title="Werewolf Local" /></picture></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-guitar"><picture data-monochrome="frankie-guitar"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-guitar-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-guitar.png" width="32" height="32" alt="Frankie Guitar" title="Frankie Guitar" /></picture></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-generative-art"><picture data-monochrome="frankie-generative-art"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-generative-art-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-generative-art.png" width="32" height="32" alt="Frankie Generative Art Gallery" title="Frankie Generative Art Gallery" /></picture></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-brain"><picture data-monochrome="frankie-brain"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-brain-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-brain.png" width="32" height="32" alt="Frankie Brain" title="Frankie Brain" /></picture></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-stocks"><picture data-monochrome="frankie-stocks"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-stocks-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-stocks.png" width="32" height="32" alt="Frankie Stocks" title="Frankie Stocks" /></picture></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-tarot-api"><picture data-monochrome="frankie-tarot-api"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-tarot-api-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-tarot-api.png" width="32" height="32" alt="Frankie Tarot API" title="Frankie Tarot · API" /></picture></a>&nbsp;
  <a href="https://github.com/SonghaiFan/frankie-goal"><picture data-monochrome="frankie-goal"><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-goal-dark.png"><img src="https://raw.githubusercontent.com/SonghaiFan/SonghaiFan/main/assets/series/frankie-goal.png" width="32" height="32" alt="Frankie Goal" title="Frankie Goal" /></picture></a>
</p>

<p align="center"><sub>Frankie series · Made by <a href="https://github.com/SonghaiFan">Songhai Fan</a></sub></p>

<!-- series-footer:end -->

<p align="right"><picture><source media="(prefers-color-scheme: dark)" srcset=".github/brand/signature-dark.svg"><img src=".github/brand/signature-light.svg" width="90" alt="Frankie"></picture></p>
