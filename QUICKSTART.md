# 快速开始

> 给第一次使用的人：先把「安装提示词」发给 Agent，再把「使用提示词」发给 Agent，并按清单准备客户资料。

---

## 0. 你需要准备什么

### 必填

- 客户名 / 品牌名
- 官网，或一份官方公司介绍
- 在招方向（2–3 个即可，不需要 HC）
- 办公地点 / 办公方式

### 强烈建议

- 融资阶段 / 投资方（公开信息）
- 产品 / 业务线：分别服务谁、现在什么阶段
- 核心团队：创始人、CTO、最相关的一段经历
- 关键数据：客户数、用户数、人才池、覆盖城市等（注明来源）
- 目标候选人画像：来自哪些公司、什么方向、什么级别
- 品牌资产：logo、主色（没有也可以，Agent 会用首字母/默认色）

### 默认不会写进 PDF

- 薪资、奖金、期权、签字费
- HC、面试官、面试流程、评估表
- 学历 / 年龄 / 性别 / 婚育等硬门槛
- 营收、利润、估值（公开融资可以写）
- 客户名单、合同、报价
- 候选人个人信息、聊天记录

如果你希望某条信息**必须出现**或**绝对不能出现**，在提示词里单独说明。

### 资料格式

链接、文件、直接粘贴都可以。建议注明：

- 信息截止日期
- 哪些是官方口径，哪些是媒体报道
- 哪些数字不确定

---

## 1. 安装：把这段发给 Agent

复制下面整段，发给你的 Agent（OpenCode / Claude Code / Codex / Cursor / Gemini CLI / Copilot 等）：

```text
请帮我安装这个 Agent Skill：
https://github.com/xizhilanre/headhunter-client-intro.git

请按以下步骤执行：

1. 先判断你当前是哪种 Agent/Harness，并选择安装目录：
   - OpenCode：~/.config/opencode/skills/headhunter-client-intro
   - Claude Code：~/.claude/skills/headhunter-client-intro
   - Codex / Cursor / Gemini CLI / GitHub Copilot：~/.agents/skills/headhunter-client-intro
   - 如果当前项目需要团队共享：装到 <当前 repo>/.agents/skills/headhunter-client-intro；
     Claude Code 用 <当前 repo>/.claude/skills/headhunter-client-intro
   - Windows 下用 $env:USERPROFILE 代替 ~

2. 如果目标目录已存在：
   cd 到该目录，执行 git pull
   如果不存在：
   git clone https://github.com/xizhilanre/headhunter-client-intro.git <目标目录>

3. 安装后检查：
   - <目标目录>/SKILL.md 是否存在
   - SKILL.md 的 frontmatter name 是否为 headhunter-client-intro
   - references/ 和 assets/ 是否完整

4. 检查运行依赖：
   - Python 3.11+
   - python -m pip show playwright pymupdf
   - 如果缺依赖，告诉我需要执行什么命令，不要擅自安装系统级软件

5. 做一次 smoke test（把 <目标目录> 换成实际路径）：
   cd <目标目录>
   python assets/render_pdf.py --pdf test.pdf --no-preview
   预期输出：2 页 A4，page 1 / page 2 的 gap 都是 OK

6. 最后告诉我：
   - 安装到了哪个目录
   - 在我的 Agent 里怎么调用（@、/、$ 或自然语言）
   - smoke test 是否通过
   - 还缺什么依赖或权限

不要修改 skill 文件，不要打印任何 token、密钥或隐私信息。
```

安装完成后，新开一个会话，确认技能列表里能看到 `headhunter-client-intro`。

---

## 2. 验证安装

不依赖 Agent，也可以直接跑模板测试：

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

预期输出：

```text
page 1: ... gap ... [OK]
page 2: ... gap ... [OK]
PDF: .../test.pdf
pages: 2
```

---

## 3. 使用：把这段发给 Agent

安装并重启后，复制下面整段：

```text
使用 headhunter-client-intro，为 <客户名> 生成一份候选人版公司介绍。

请按以下步骤执行：

1. 先读 SKILL.md，以及 references/content-model.md、sensitive-info.md、
   visual-system.md、research-and-sources.md。

2. 收集并核对资料：
   - 官网 / 官方介绍
   - 公开融资、产品、团队、在招方向、办公地点
   - 我提供的内部资料（只用于确认阶段和岗位，不要把敏感信息写进 PDF）
   先写 01-资料来源与口径.md，标注来源、日期、哪些可以对外。

3. 按候选人视角筛选：
   - 不写薪资、HC、面试官、面试流程、学历/年龄门槛、营收/利润/估值、客户名单
   - 如果资料冲突，用最新官方口径 + 保守表述
   - 不确定的数字不要编，用“+”“近”“约”或删掉

4. 生成页面：
   - 默认 2 页 A4；如果我说 1 页，用一页纸变体
   - 从 assets/client-profile-template.html 开始改
   - 替换 [方括号]，改 :root 品牌色
   - 重点突出：产品阶段、在招方向、办公地点（地点要加粗放大）

5. 渲染并检查：
   - 跑 assets/render_pdf.py 生成 PDF + PNG
   - 检查页数、内容溢出、页脚遮挡、字体、地点是否明显
   - 检查是否还有已删除内容或敏感词残留

6. 输出到：<你的客户目录>
   最后告诉我：生成了哪些文件、哪些信息待确认、哪些内容我建议补充。

客户资料：
<粘贴链接、文件路径或资料>

目标岗位 / 候选人画像：
<...>

必须突出：
<...>

绝对不能出现：
<...>

页数：<1 页 / 2 页>
语言：<中文 / 英文>
```

---

## 4. 最小示例

如果你不知道该怎么填，可以先用这个最小版本：

```text
使用 headhunter-client-intro，为「XX 科技」生成一份 2 页候选人版公司介绍。

资料：
- 官网：https://example.com
- 在招方向：AI Agent 研发、AI 产品经理
- 办公地点：北京海淀
- 不能对外：薪资、HC、营收、客户名单

目标候选人：来自大厂或 AI 创业公司，做 Agent / 后端 / 产品。
输出到：clients/xx-tech/
```

Agent 会先整理来源表，再决定页面结构；资料不够时会先问你，不会硬编。

---

## 5. 安装失败怎么办

### Agent 说没有 git

先安装 Git，再重新执行安装提示词。

### Agent 没有权限写 home 目录

改成项目级安装：

```bash
git clone https://github.com/xizhilanre/headhunter-client-intro.git \
  .agents/skills/headhunter-client-intro
```

Claude Code 用 `.claude/skills/headhunter-client-intro`。

### Agent 找不到 skill

- 确认目录里有 `SKILL.md`
- 确认目录名是 `headhunter-client-intro`
- 重启 Agent / 新开会话
- 确认你用的目录是该 Agent 支持的（见 README 的「适配哪些 Agent」）

### 没有 Python / Playwright

```bash
python -m pip install playwright pymupdf
python -m playwright install chromium
```

### 没有 Edge

脚本会自动回退到 Chromium；也可以显式指定：

```bash
python assets/render_pdf.py --channel chromium
```
