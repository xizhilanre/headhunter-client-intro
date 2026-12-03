# 通用踩坑、解决规则与交付检查

这些坑与客户无关，换任何客户都会遇到。每条都给出**通用规则**，不是一次性修补。

---

## 1. 踩坑清单

| 环节 | 常见问题 | 原因 | 通用解决规则 |
|---|---|---|---|
| 读参考资料 | 模型不能直接读 PDF；中文提取乱码/缺字 | 模型不支持 PDF 输入；设计工具导出的 PDF 缺 ToUnicode | 先把每页渲染成 110–130dpi PNG，按图读版式；文字提取只做辅助。文本写入 UTF-8 文件再读 |
| 中文路径 | PowerShell 读中文文件名报“不存在”，输出乱码 | 控制台 GBK + 中文路径 | 中文路径优先用 Python / read 工具；PowerShell 用 `-LiteralPath`；输出写 UTF-8 文件 |
| 浏览器 | Playwright 报 Chromium 不存在 | Python 包装了，浏览器 binary 没装 | 本机优先用 Edge：`channel="msedge"`；失败再 `playwright install chromium` |
| 页面尺寸 | PDF 不是 A4 / 多出空白页 | 只设了 `format="A4"`，CSS 页面尺寸不一致 | CSS `@page { size:A4; margin:0 }` + `.page { width:210mm; height:297mm }`；渲染加 `prefer_css_page_size=True` |
| 内容溢出 | 页脚压住正文、岗位卡被截断 | 固定页高 + 绝对定位页脚，内容高度靠目测 | 先做高度预算（mm）；渲染后量“内容底部 vs 页脚顶部”，留 8–12mm 安全区 |
| 页头遮挡 | 副标题被数据卡盖住 | header 高度不够 / 负 margin 过大 | 数据卡上移不超过 3–5mm；header 高度 ≥ 内容总高 + 8mm |
| 两栏不平衡 | 左栏到底，右栏空一半 | 没有量两栏实际高度 | 把“为什么现在/quote/阶段”放短栏；或让长栏内容后置；必要时改成单栏 |
| 字号过小 | 为了塞内容压到 5pt | 内容优先级没做 | 正文不低于 8pt，注释不低于 6pt；低于 6pt 就删内容 |
| 字体 | 想用 A 字体，PDF 嵌入 B 字体 | Chromium 字体匹配/系统字体名 | 交付前查 `page.get_fonts()`；需要严格指定用 `@font-face` + 本地字体文件 |
| 文本顺序 | 标题复制出来顺序错乱 | 伪元素/绝对定位影响 PDF 绘制顺序 | 重要标题少用伪元素；用背景色条做下划线；`page.get_text()` 抽查 |
| 颜色 | 深色底上灰字看不清 | 对比不足 | 深色底用白/浅品牌色；正文不用 6pt 灰 on 浅灰 |
| Logo | 官方 logo 白底，深色封面不能用 | 没有白色透明版 | 用 PIL 按亮度生成白色透明版；保留原色/白色两套；不要拉伸 |
| SVG | 装饰图抢文字/导出模糊 | 线太粗、透明度太高、viewBox 太小 | 线宽 0.5–0.7；透明度 0.4–0.7；viewBox 固定；不承载必读文字 |
| 内容残留 | 删了岗位/模块，页面还有关键词 | 只删了卡片，没搜全局 | 删除后全局搜关键词（岗位名/技术名/城市/状态） |
| 事实冲突 | 客户数/阶段/营收前后不一致 | 多来源时间不同 | 建来源表；用最新官方口径；保守措辞；对外不写营收 |
| 敏感信息 | 初稿混入 HC/薪资/211/面试官 | 直接复用内部做单资料 | 对外/对内物理分开；交付前敏感词扫描（见 `sensitive-info.md`） |
| 文件归档 | 成品在 `_build`，源文件丢失 | 没有固定交付路径 | 渲染在 temp；最终 PDF 放客户文件夹；HTML/logo/脚本放 `source/` |
| 版本混乱 | 覆盖旧版，无法回溯 | 文件名没版本 | 文件名带 `YYYY.MM`；旧版移 `source/archive/`；复盘里记版本 |

---

## 2. 版式调试方法

### 2.1 先做高度预算

在写 HTML 前，用 mm 估一遍：

```text
A4 297mm
- 页脚 8mm
- 底部安全区 10mm
= 可用 279mm

P1: header 62 + stats 22（上移 3）+ 4 个 section（35+65+50+30）+ 间距 20 = 281 → 超了，删/缩
```

**规则：** 预算超 5mm 以上，先删模块，不要先缩字号。

### 2.2 渲染后量真实高度

用 Playwright 取每个区块的 `getBoundingClientRect()`，和 `.page` 的 top 相减：

```python
data = page.evaluate("""() => {
  const page = document.querySelector('.page');
  const pr = page.getBoundingClientRect();
  return [...page.querySelectorAll('.sec, .foot')].map(el => {
    const r = el.getBoundingClientRect();
    return {cls: el.className, top: r.top - pr.top, bottom: r.bottom - pr.top};
  });
}""")
```

**判断：** 最后一个内容块 `bottom` 必须小于 `.foot` 的 `top`，差值 ≥ 30px（约 8mm）。

### 2.3 目检

- 导出 130dpi PNG，逐页看：
  - 标题有没有被裁
  - 页脚有没有压字
  - 卡片底部有没有空白过大/过小
  - 地点/岗位是否一眼可见
- PDF 再看一遍；不要只看浏览器。

---

## 3. 常用调试命令

### 3.1 PDF 转图片

```python
import pymupdf, os
pdf = "client.pdf"
out = "preview"
os.makedirs(out, exist_ok=True)
doc = pymupdf.open(pdf)
for i, page in enumerate(doc):
    page.get_pixmap(dpi=130).save(f"{out}/p{i+1}.png")
doc.close()
```

### 3.2 查页数/尺寸/字体

```python
import pymupdf
doc = pymupdf.open("client.pdf")
print("pages", len(doc), doc[0].rect)
for i, page in enumerate(doc):
    print(i+1, [f[3] for f in page.get_fonts()])
doc.close()
```

### 3.3 查文本残留/敏感词

```python
import pymupdf
doc = pymupdf.open("client.pdf")
text = "\n".join(p.get_text() for p in doc)
for w in ["跨端", "HC", "薪资", "211", "营收", "面试官"]:
    if w in text:
        print("FOUND", w)
doc.close()
```

### 3.4 查越界文本

```python
import pymupdf
doc = pymupdf.open("client.pdf")
for i, page in enumerate(doc):
    W, H = page.rect.width, page.rect.height
    for b in page.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            for s in l.get("spans", []):
                x0, y0, x1, y1 = s["bbox"]
                if x0 < -1 or y0 < -1 or x1 > W+1 or y1 > H+1:
                    print("OUT", i+1, s["text"][:30])
doc.close()
```

### 3.5 渲染 PDF

```python
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch(channel="msedge")
    page = b.new_page(viewport={"width": 794, "height": 1123}, device_scale_factor=2)
    page.goto("file:///.../profile.html")
    page.emulate_media(media="print")
    page.wait_for_timeout(800)
    page.pdf(path="out.pdf", format="A4", print_background=True,
             prefer_css_page_size=True,
             margin={"top":"0","bottom":"0","left":"0","right":"0"})
    b.close()
```

---

## 4. 交付前检查清单

### 内容

- [ ] 一句话定位清楚，候选人 3 秒能懂
- [ ] 3–4 个关键数据，均有来源
- [ ] 业务/产品结构清楚，状态标签准确
- [ ] 团队 2–3 人，背景与业务相关
- [ ] 在招方向 2–3 个，不写 HC/薪资/学历年龄
- [ ] 地点加粗放大，至少一处 10pt+
- [ ] 阶段表述保守（上线中/正在打通）
- [ ] 无“行业领先/顶尖”等无证据形容词

### 敏感信息

- [ ] 无薪资/奖金/期权/签字费
- [ ] 无 HC/面试官/面试流程
- [ ] 无学历/年龄/婚育/户籍门槛
- [ ] 无营收/利润/估值（除非客户确认）
- [ ] 无客户名单/合同/报价
- [ ] 无候选人个人信息

### 版式

- [ ] 2 页 A4，210×297mm
- [ ] 内容底部距页脚 ≥ 8mm
- [ ] 标题/正文/页脚无截断
- [ ] 两栏高度差 ≤ 15mm
- [ ] 字体嵌入，无 tofu
- [ ] 颜色对比足够（深底白字/浅底墨字）
- [ ] 地点/岗位一眼可见
- [ ] 已删除内容无残留
- [ ] 页脚有免责声明 + 日期
- [ ] 文件 < 5MB，微信/邮件可打开

### 归档

- [ ] PDF 在客户文件夹
- [ ] HTML/logo/渲染脚本在 `source/`
- [ ] `01-资料来源与口径.md` 已更新
- [ ] `00-制作复盘.md` 版本记录已更新

---

## 5. 常见“看起来没问题”的坑

1. **HTML 里不溢出，PDF 里溢出。** 打印媒体/字体度量不同；必须看 PDF。
2. **页脚是绝对定位，内容会从下面穿过去。** 页脚不占文档流；必须量内容底部。
3. **负 margin 上移数据卡，盖住副标题。** 上移前先算 header 内容高度。
4. **字体看起来像 Noto，实际是雅黑。** PDF 字体列表会告诉你。
5. **删除岗位后，技术卡/页脚还有残留。** 全局搜关键词。
6. **为了塞内容把正文压到 6pt。** 候选人不会看；删内容。
7. **地点写在 6pt 灰字里。** 候选人用它筛；做成 banner。
8. **所有卡片一样重，没有视觉锚点。** 至少一个深色卡/大数字/quote。
9. **两栏布局，右栏空一半。** 把短内容放右栏，或改成单栏。
10. **源文件丢了，下次只能重做。** 归档 HTML + logo + 渲染脚本。
