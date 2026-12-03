# headhunter-client-intro

> 猎头客户介绍 Skill：把客户资料整理成 1–2 页候选人版公司介绍（A4 PDF / HTML）。

给猎头 / 招聘顾问用的 Agent Skill。输入一个新客户的资料，输出一份候选人愿意看、看得懂、看完知道为什么值得聊的公司介绍。

不绑定任何客户。TTC 只是案例，不是模板。

![案例：TTC 候选人版 P1](docs/case-ttc-p1.png)
![案例：TTC 候选人版 P2](docs/case-ttc-p2.png)

---

## 它能做什么

- 从官网 / 公开报道 / 内部资料中整理事实，建立来源表
- 按候选人视角筛选信息，默认剔除薪资、HC、面试官、学历年龄门槛、营收等敏感信息
- 生成 2 页 A4（或 1 页纸变体）的页面结构
- 生成 HTML/SVG，渲染为 PDF
- 自动检查页数、内容溢出、页脚遮挡、文本越界
- 按客户归档 PDF、来源表、复盘、HTML 源文件和渲染脚本

## 安装

### OpenCode（推荐，全局）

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

### 通用 Agent Skills

```bash
git clone https://github.com/xizhilanre/headhunter-client-intro.git \
  ~/.agents/skills/headhunter-client-intro
```

### 项目级安装

```bash
git clone https://github.com/xizhilanre/headhunter-client-intro.git \
  .opencode/skills/headhunter-client-intro
```

安装后重启 Agent / 新开会话，技能列表里应出现 `headhunter-client-intro`。  
也可以直接对 Agent 说：`用 headhunter-client-intro 给这个客户做一份候选人版介绍`。

## 依赖

```bash
python -m pip install playwright pymupdf
```

- Python 3.11+
- Playwright
- PyMuPDF（预览、页数、越界检查）
- 浏览器：优先使用本机 Edge；没有 Edge 时安装 Chromium：

```bash
python -m playwright install chromium
```

`assets/render_pdf.py` 默认使用 `channel="msedge"`，失败会自动回退到 Chromium。

## 快速开始

macOS / Linux：

```bash
# 1. 建客户目录（按你的工作区调整路径）
mkdir -p clients/<client>/source

# 2. 复制模板
cp assets/client-profile-template.html clients/<client>/source/<client>_profile.html

# 3. 改内容：替换 [方括号]，改 :root 品牌色
# 4. 渲染
python assets/render_pdf.py \
  --html clients/<client>/source/<client>_profile.html \
  --pdf "clients/<client>/<client> 公司介绍_候选人版_2026.12.pdf"
```

Windows PowerShell：

```powershell
New-Item -ItemType Directory -Force clients\<client>\source
Copy-Item assets\client-profile-template.html clients\<client>\source\<client>_profile.html
python assets\render_pdf.py `
  --html "clients\<client>\source\<client>_profile.html" `
  --pdf "clients\<client>\<client> 公司介绍_候选人版_2026.12.pdf"
```

脚本会输出：

- PDF
- 每页 PNG 预览
- 每页“内容底部 vs 页脚顶部”的间距检查
- 页数、文件大小、越界文本警告

## 目录结构

```text
headhunter-client-intro/
├─ SKILL.md                         # 总规则 + 工作流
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
└─ docs/                            # README 预览图
```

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
6. 地点 banner

## 敏感信息

默认不出现：薪资、HC、面试官、面试流程、学历/年龄门槛、营收/利润/估值、客户名单、候选人个人信息。

对外只写：公开产品、公开融资、公开团队背景、办公地点、在招方向、公开数据。

详见 `references/sensitive-info.md`。

## 定制

- **品牌色**：改 `assets/client-profile-template.html` 里的 `:root` 变量。
- **业务结构**：双边平台用 B/C/中心卡；产品矩阵用 3 卡；单产品用 1 张大图 + 3 个能力点。
- **页数**：1 页纸变体见 `references/content-model.md`。
- **规则**：改 `SKILL.md` 或对应 `references/*.md`；模板和规则分开，换客户不用改规则。

## 说明

- 本仓库是 Agent Skill，不是独立应用。
- TTC 案例只用于展示方法；换客户时换事实、品牌色、业务结构，不复制 TTC 的文案和配色。
- 对外 PDF 页脚保留“基于公开资料整理，不构成承诺”和截止日期。

## License

MIT
