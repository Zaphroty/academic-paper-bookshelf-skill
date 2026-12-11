# 通用 AI Agent 喂词手册（可直接复制粘贴使用）

无论你使用的是 **Claude Code、OpenAI Codex、Antigravity、Cursor、Windsurf、Gemini CLI、Cline** 还是其他具备本地文件读写与终端能力的通用型 AI Agent，打开本文件夹后，直接复制下面对应场景的提示词发给它即可！

---

## 场景一：首次接入（让 Agent 学习整套 Skill 规范）

> 请先完整阅读当前目录下的 `SKILL.md` 和 `PROMPT_GUIDE.md`，熟悉这套“零外部依赖、纯离线多论文学术交互书架（SPA）”的项目结构（`template.html`、`build.py`、`library/`、`papers/`）、知网式学科大类规则、三层中文解读规范以及 4 大动态交互图表引擎（`slider_simulator`、`interactive_chart`、`plot_3d`、`interactive_flow`）。
> 
> 同时检查本机 Python 环境是否已安装 `pymupdf`（如未安装请帮我执行 `pip install -r requirements.txt`）。完成后向我确认你已就绪，以后我发给你 PDF 论文时你就直接按规范自动解析、存入 `library/` 并执行 `python build.py` 更新 `index.html`。

---

## 场景二：精读单篇 PDF 论文并加入书架（最常用）

*(先把 PDF 放进 `papers/` 文件夹，或直接把 PDF 拖进对话/贴上路径)*

> 请按 `SKILL.md` 和 `PROMPT_GUIDE.md` 规范，深度精读 `./papers/你的论文.pdf`：
> 1. 严禁编造原文数据，若无法原生完整读取 PDF 请自动用 `pymupdf` 提取全文（扫描版请转图片视觉读取），完成后清理临时文件；
> 2. 自动判断所属知网式学科大类（`domain`）与中文子分类（`category`），提取完整元数据与专业术语/符号词典；
> 3. 每节严格输出三层中文解读（💡 大白话破题 + 📖 流畅学术精译 + 📌 核心数据/公式标签）；
> 4. **重点配备 3~4 个贴合本文核心公式与实验数据的动态交互组件**（至少覆盖可点击 `interactive_flow` 流程链、可拖动参数 `slider_simulator` 模拟器、悬停对比 `interactive_chart` 图表，以及可 360° 旋转的原生 `plot_3d` 曲面/散点/拓扑图），确保所有数学表达式语法正确、无未定义变量；
> 5. 以 UTF-8 保存为独立文件 `library/<年份>_<短标题>.json`（切勿覆盖旧论文），校验无误后自动运行 `python build.py` 更新根目录 `index.html` 并打开预览。

---

## 场景三：批量解析整个文件夹的多篇论文（如课题组文献库 / 美赛往期论文）

> 请扫描 `./papers/`（或指定路径：`你的文件夹路径`）下的所有正式、完整的 PDF 论文：
> 1. 先排查 MD5 完全重复的文件和纯目录/PPT 摘要页，汇报计划收录清单；
> 2. 只要内容或建模思路不同（哪怕同一年同一方向），均逐篇精读解析为独立的 `library/<年份>_<短标题>.json`；
> 3. 每篇都配备三层中文精读、完整符号/术语词典以及 3~4 个贴合该篇内容的动态交互图表（滑块模拟器、交互对比图、3D 响应面/网络图、建模流程链）；
> 4. 全部写入并校验数学表达式无误后，运行 `python build.py` 一键打包进 `index.html`。

---

## 场景四：针对已生成的某篇论文，单独追加/优化动态交互图或 3D 图

> 请打开 `library/<目标论文>.json`，针对其中第 X 节的核心公式/机制，新增（或优化）以下动态交互组件（严格遵循 `PROMPT_GUIDE.md` 第三章安全声明式规范，严禁写入 JS 代码）：
> - 新增一个 `slider_simulator` 滑块模拟器：自变量为【填入你想拖动的参数与范围】，实时展示【填入目标指标】；
> - 新增一个 `plot_3d`（`surface` / `scatter3d` / `network3d`）360° 可旋转 3D 图，展示【填入三维关系】；
> - 若修改了内联 `svg_diagram`，请确保文字标签错开数据点左侧或右侧空白区，绝不与标题或曲线重叠。
>
> 修改完成后运行 `python build.py` 重新打包 `index.html`。

---

## 场景五：纯网页对话型 AI（无本地终端权限时）也能用！

如果你用的是网页版 ChatGPT / Claude / Gemini（无法直接运行 `python build.py`）：
1. 把 `PROMPT_GUIDE.md` 和你的 PDF 一起上传给 AI，并发送：
   > 请严格按照 `PROMPT_GUIDE.md` 的 JSON Schema 与 4 大动态交互引擎规范，解析这篇 PDF 并输出一个完整的、100% 合法的 `.json` 文件供我下载（含三层中文解读、术语词典和 3~4 个动态交互图表）。
2. 将 AI 生成的 `.json` 下载到本地；
3. 双击打开本文件夹里的 `index.html`，点击右上角 **“+ 拖拽/上传论文 JSON”**（或直接把 `.json` 拖进浏览器窗口），即可**零代码、免安装 Python** 直接永久存入浏览器书架并畅玩所有 3D 图与滑块模拟器！
