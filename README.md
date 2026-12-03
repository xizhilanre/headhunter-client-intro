# headhunter-client-intro

> 猎头客户介绍 Skill：把客户资料整理成 1–2 页候选人版公司介绍（A4 PDF / HTML）。

给猎头 / 招聘顾问用的 Agent Skill。输入一个新客户的资料，输出一份候选人愿意看、看得懂、看完知道为什么值得聊的公司介绍。

不绑定任何客户。TTC 只是案例，不是模板。

适用于支持 **Agent Skills** 标准的 agent：OpenCode、Claude Code、Codex、Cursor、Gemini CLI、GitHub Copilot 等。

> 第一次使用？看 **[QUICKSTART.md](QUICKSTART.md)**：给 Agent 的安装提示词、使用提示词、以及需要准备的资料清单。

![案例：TTC 候选人版 P1](docs/case-ttc-p1.png)
![案例：TTC 候选人版 P2](docs/case-ttc-p2.png)

---

## 这是什么

一个「客户资料 → 候选人版公司介绍」的完整工作流，不是单纯的 HTML 模板。

它会帮 Agent 做五件事：

1. **整理资料**：官网、公开报道、内部资料交叉核对，建立来源表
2. **筛选信息**：按候选人视角决定放什么、删什么
3. **设计结构**：2 页 A4，公司页 + 候选人页
4. **生成页面**：HTML/CSS/SVG，渲染成 PDF
5. **检查归档**：页数、溢出、页脚遮挡、敏感信息、客户目录

### 适合

- 新客户第一次做候选人版公司介绍
- 已有客户介绍需要更新（融资、产品、团队、岗位、地点变化）
- 想把不同客户的介绍页做成统一质量
- 想给候选人发一份「1–2 分钟能看完」的公司介绍

### 不适合

- 内部做单手册、长版 JD、薪资谈判材料
- 候选人评估报告、背调材料
- 需要强交互的网页 / 落地页（这个 skill 输出的是 A4 打印页）

### 它会产出什么

```text
<客户>/
├─ <客户> 公司介绍_候选人版_YYYY.MM.pdf   # 对外 PDF
├─ 01-资料来源与口径.md                   # 事实底稿
├─ 02-客户 brief.md                       # 可选，资料采集
├─ 00-制作复盘.md                         # 可选，重大改版时
└─ source/
   ├─ <client>_profile.html               # HTML 源文件
   ├─ <client>_mark_white.png             # 白色 logo（如需要）
   └─ render_pdf.py                       # 渲染脚本
```

---

## 适配哪些 Agent

本 skill 遵循 **Agent Skills** 标准（`SKILL.md` + `references/` + `assets/`）。支持该标准的 agent 可以直接安装；**共用 `~/.agents/skills` 最省事**。

| Agent | 个人目录 | 项目目录 | 调用方式 |
|---|---|---|---|
| **OpenCode** | `~/.config/opencode/skills/`、`~/.agents/skills/`、`~/.claude/skills/` | `.opencode/skills/`、`.agents/skills/`、`.claude/skills/` | `@headhunter-client-intro` |
| **Claude Code** | `~/.claude/skills/` | `.claude/skills/` | `/headhunter-client-intro` |
| **Codex** | `~/.agents/skills/`（旧版 `~/.codex/skills/`） | `.agents/skills/`（从当前目录到 repo root） | `$headhunter-client-intro` 或 `/skills` |
| **Cursor** | `~/.cursor/skills/` 或 `~/.agents/skills/` | `.cursor/skills/` 或 `.agents/skills/` | `/headhunter-client-intro` |
| **Gemini CLI** | `~/.gemini/skills/` 或 `~/.agents/skills/` | `.gemini/skills/` 或 `.agents/skills/` | `/skills list` |
| **GitHub Copilot** | `~/.copilot/skills/` 或 `~/.agents/skills/` | `.github/skills/`、`.agents/skills/`、`.claude/skills/` | 按描述自动加载 |

> Claude Code 的文档只列 `.claude/skills`，不读 `.agents/skills`；其他大多数 agent 都读 `.agents/skills`。路径可能随版本变化，以你所用 agent 的 skills 文档为准（本表核对于 2026.10）。

其他支持 Agent Skills 的客户端（Windsurf、Amp、Cline、Warp、Goose 等）优先尝试 `~/.agents/skills`；不支持 skills 的客户端，可以把 `SKILL.md` 和 `references/` 当普通文档让 Agent 读取，但不会自动加载。

补充：Cursor 还会兼容读取 `.claude/skills` 和 `.codex/skills`；Gemini CLI 同名时 `.agents/skills` 优先。

## 安装

### 前置条件

- Git
- Python 3.11+
- 浏览器：优先使用本机 Edge；没有 Edge 时安装 Chromium

### 方式 1：通用安装（推荐，适配大多数 agent）

装到 `~/.agents/skills`，Codex、Cursor、Gemini CLI、GitHub Copilot、OpenCode 等大多能直接读取。

macOS / Linux：

```bash
git clone https://github.com/xizhilanre/headhunter-client-intro.git \
  ~/.agents/skills/headhunter-client-intro
```

Windows PowerShell：

```powershell
git clone https://github.com/xizhilanre/headhunter-client-intro.git `
  "$env:USERPROFILE\.agents\skills\headhunter-client-intro"
```

> Claude Code 不读 `.agents/skills`，用下面的 Claude Code 目录。

### 方式 2：OpenCode 原生目录

macOS / Linux：

```bash
git clone https://github.com/xizhilanre/headhunter-client-intro.git \
  ~/.config/opencode/skills/headhunter-client-intro
```

Windows PowerShell：

```powershell
git clone https://github.com/xizhilanre/headhunter-client-intro.git `
  "$env:USERPROFILE\.config\opencode\skills\headhunter-client-intro"
```

### 方式 3：Claude Code 原生目录

macOS / Linux：

```bash
git clone https://github.com/xizhilanre/headhunter-client-intro.git \
  ~/.claude/skills/headhunter-client-intro
```

Windows PowerShell：

```powershell
git clone https://github.com/xizhilanre/headhunter-client-intro.git `
  "$env:USERPROFILE\.claude\skills\headhunter-client-intro"
```

如果你已经装在 `~/.agents/skills`，也可以给 Claude Code 建一个软链，避免重复下载：

```bash
mkdir -p ~/.claude/skills
ln -s ~/.agents/skills/headhunter-client-intro \
  ~/.claude/skills/headhunter-client-intro
```

### 方式 4：项目级安装（团队共享）

项目级统一用 `.agents/skills`，Codex / Cursor / Gemini CLI / Copilot / OpenCode 大多能读：

```bash
git clone https://github.com/xizhilanre/headhunter-client-intro.git \
  .agents/skills/headhunter-client-intro
```

Claude Code 项目级用 `.claude/skills`：

```bash
git clone https://github.com/xizhilanre/headhunter-client-intro.git \
  .claude/skills/headhunter-client-intro
```

### 安装依赖

```bash
python -m pip install playwright pymupdf
```

如果本机没有 Edge，再安装 Chromium：

```bash
python -m playwright install chromium
```

`assets/render_pdf.py` 默认使用 `channel="msedge"`，失败会自动回退到 Chromium。

### 验证安装

新开一个 Agent 会话，按上表的调用方式确认 skill 能被识别：

- OpenCode：输入 `@headhunter-client-intro`
- Claude Code：输入 `/headhunter-client-intro`
- Codex：输入 `$headhunter-client-intro` 或 `/skills`
- Cursor：输入 `/headhunter-client-intro`
- Gemini CLI：输入 `/skills list`
- Copilot：直接用自然语言描述任务，或查看 skills 列表

也可以不依赖 agent，直接跑模板测试（`cd` 到你实际安装的目录）：

macOS / Linux：

```bash
cd ~/.agents/skills/headhunter-client-intro
python assets/render_pdf.py --pdf test.pdf --no-preview
```

Windows PowerShell：

```powershell
cd "$env:USERPROFILE\.agents\skills\headhunter-client-intro"
python assets\render_pdf.py --pdf test.pdf --no-preview
```

应输出：

```text
page 1: ... gap ... [OK]
page 2: ... gap ... [OK]
PDF: .../test.pdf
pages: 2
```

### 更新 / 卸载

```bash
# 更新（路径换成你实际安装的目录）
cd ~/.agents/skills/headhunter-client-intro
git pull

# Windows PowerShell
cd "$env:USERPROFILE\.agents\skills\headhunter-client-intro"
git pull

# 卸载：删除整个 skill 目录即可
```

---

## 使用方式

### 方式 1：让 Agent 全自动做（推荐）

把下面这段直接发给 Agent，替换 `<...>`：

```text
使用 headhunter-client-intro，给 <客户名> 做一份候选人版公司介绍。

资料：
- 官网：<链接>
- 融资/产品/团队资料：<链接或文件>
- 在招方向：<岗位>
- 办公地点：<城市/区域>
- 不能对外：<薪资/HC/营收/客户名单等>

目标候选人：<画像>
输出目录：<你的客户目录>
```

Agent 会按 skill 的流程执行：

1. 调研并写 `01-资料来源与口径.md`
2. 判断哪些信息能对外、哪些要删
3. 选择 1 页 / 2 页结构
4. 从模板生成 HTML
5. 渲染 PDF + PNG 预览
6. 检查溢出、页脚、敏感词
7. 归档到客户文件夹

### 方式 2：手动用模板

macOS / Linux：

```bash
# 1. 建客户目录（按你的工作区调整路径）
mkdir -p "clients/<client>/source"

# 2. 复制模板
cp assets/client-profile-template.html \
  "clients/<client>/source/<client>_profile.html"

# 3. 改内容：替换 [方括号]，改 :root 品牌色
# 4. 渲染
python assets/render_pdf.py \
  --html "clients/<client>/source/<client>_profile.html" \
  --pdf "clients/<client>/<client> 公司介绍_候选人版_2026.12.pdf"
```

Windows PowerShell：

```powershell
New-Item -ItemType Directory -Force "clients\<client>\source"
Copy-Item assets\client-profile-template.html `
  "clients\<client>\source\<client>_profile.html"
python assets\render_pdf.py `
  --html "clients\<client>\source\<client>_profile.html" `
  --pdf "clients\<client>\<client> 公司介绍_候选人版_2026.12.pdf"
```

脚本会输出：

- PDF
- 每页 PNG 预览（默认在 PDF 同目录的 `preview/`）
- 每页“内容底部 vs 页脚顶部”的间距检查
- 页数、文件大小、越界文本警告

### 方式 3：更新已有客户

```text
使用 headhunter-client-intro，更新 <客户名> 的候选人版介绍。

变化：
- 新融资：<轮次/金额/投资方>
- 新产品/阶段：<...>
- 团队变化：<...>
- 在招方向变化：<...>
- 办公地点变化：<...>

请先更新 01-资料来源与口径.md，再改页面、重新渲染、做交付检查。
```

---

## 从 0 到 1 的流程

1. **建客户目录**：`clients/<client>/`（或你自己的工作区结构）
2. **收资料**：官网 + 3–5 篇公开报道 + 内部做单资料（只用于确认阶段/岗位）
3. **写来源表**：字段、对外写法、来源、日期、可否对外
4. **定结构**：1 页还是 2 页；业务是双边、产品矩阵还是单产品
5. **生成 HTML**：从 `assets/client-profile-template.html` 改，替换 `[方括号]`，改品牌色
6. **渲染验收**：跑 `assets/render_pdf.py`，看 PDF + PNG + 间距检查
7. **归档**：PDF 放客户目录，HTML/logo/脚本放 `source/`，复盘和来源表更新

详细规则：

- 内容模型：`references/content-model.md`
- 敏感信息：`references/sensitive-info.md`
- 视觉系统：`references/visual-system.md`
- 调研与来源：`references/research-and-sources.md`
- 踩坑与 QA：`references/lessons-and-qa.md`
- 客户归档：`references/client-workspace.md`

---

## 输入 / 输出

### 最小输入

- 客户名
- 客户资料：官网 / 融资 / 产品 / 团队 / 在招方向 / 办公地点
- 目标岗位或候选人画像（可选，但强烈建议）
- 不能对外说的内容（可选）
- 品牌资产：logo、主色（可选）

### 默认输出

- 1–2 页 A4 PDF
- `01-资料来源与口径.md`
- `02-客户 brief.md`（可选）
- `source/` 下的 HTML、logo、渲染脚本
- `00-制作复盘.md`（首次制作或重大改版时）

---

## 默认页面结构

**P1｜公司与核心吸引力**

1. 深色封面 + 一句话定位
2. 3–4 个关键数据卡
3. 01 我们是谁
4. 02 产品 / 业务模式
5. 03 核心团队
6. 04 资本与进展

**P2｜候选人视角**

1. 05 你加入后做什么
2. 06 技术 / 业务挑战
3. 07 团队与工作方式
4. 08 为什么是现在
5. 09 在招方向
6. 地点 banner（加粗放大）

> 只要 1 页时，用一页纸变体：封面 + 数据 + 谁 + 产品 + 团队 + 岗位/地点。详见 `references/content-model.md`。

---

## 目录结构

```text
headhunter-client-intro/
├─ SKILL.md                         # 总规则 + 工作流（Agent 入口）
├─ references/
│  ├─ content-model.md              # 2 页结构、信息优先级、卖点/业务/团队/岗位/技术
│  ├─ sensitive-info.md             # 敏感信息黑名单、公开/内部边界、替代表述
│  ├─ visual-system.md              # A4 版式、字体、颜色、组件、HTML/SVG 规则
│  ├─ research-and-sources.md       # 调研、来源表、事实冲突、数据措辞
│  ├─ lessons-and-qa.md             # 通用踩坑、调试命令、交付检查
│  ├─ client-workspace.md           # 客户目录、命名、归档、更新流程
│  └─ case-ttc.md                   # TTC 案例（只作为案例）
├─ assets/
│  ├─ client-profile-template.html  # 2 页 A4 通用模板
│  ├─ render_pdf.py                 # Playwright + Edge 渲染/预览/测量
│  └─ client-brief-template.md      # 新客户资料采集表
├─ docs/                            # README 预览图
├─ .gitattributes
├─ .gitignore
├─ LICENSE
└─ README.md
```

---

## 敏感信息

默认不出现：

- 薪资、奖金、期权、签字费
- HC、面试官、面试流程、评估表
- 学历 / 年龄 / 性别 / 婚育等硬门槛
- 营收、利润、估值（公开融资可写）
- 客户名单、合同、报价
- 候选人个人信息、聊天记录

对外只写：公开产品、公开融资、公开团队背景、办公地点、在招方向、公开数据。

详见 `references/sensitive-info.md`。

---

## 常见问题

### Q：没有 Edge 怎么办？

安装 Chromium：

```bash
python -m playwright install chromium
```

脚本会自动回退到 Chromium；也可以显式指定：

```bash
python assets/render_pdf.py --channel chromium
```

### Q：PDF 内容溢出 / 页脚压字怎么办？

先看脚本输出的 `gap`：

- `gap < 30px`：内容太靠下，删内容或缩间距
- `page != 2`：检查 CSS `@page` 和 `.page` 尺寸

规则：**先删内容，不要先把字号压到 6pt 以下。**

### Q：字体不对 / 中文变宋体？

脚本会把字体嵌入 PDF。需要严格指定字体时，在 HTML 里用 `@font-face` 指向本地字体文件；交付前用 PyMuPDF 查 `page.get_fonts()`。

### Q：客户没有 logo？

用品牌首字母做 `brandmark`，或用文字 wordmark。不要用无授权图片。

### Q：客户只要 1 页？

用一页纸变体，见 `references/content-model.md`。不要硬塞 2 页内容。

### Q：客户不让写营收？

直接删，不要用“增长强劲”替代。公开融资可写。

### Q：生成的文件在哪？

- PDF：`--pdf` 指定的位置
- PNG 预览：PDF 同目录的 `preview/`
- HTML 源文件：`source/`

### Q：怎么更新 skill？

```bash
cd <你实际安装的 skill 目录>
# 例如：~/.agents/skills/headhunter-client-intro
git pull
```

---

## 定制

- **品牌色**：改 `assets/client-profile-template.html` 里的 `:root` 变量
- **业务结构**：双边平台用 B/C/中心卡；产品矩阵用 3 卡；单产品用 1 张大图 + 3 个能力点
- **页数**：1 页纸变体见 `references/content-model.md`
- **规则**：改 `SKILL.md` 或对应 `references/*.md`；模板和规则分开，换客户不用改规则

---

## 说明

- 本仓库是 Agent Skill，不是独立应用。
- TTC 案例只用于展示方法；换客户时换事实、品牌色、业务结构，不复制 TTC 的文案和配色。
- 对外 PDF 页脚保留“基于公开资料整理，不构成承诺”和截止日期。

## License

MIT
