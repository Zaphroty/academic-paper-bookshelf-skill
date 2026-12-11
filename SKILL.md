---
name: academic-paper-bookshelf
description: 将任意 PDF 学术论文或数模竞赛论文精读解析为结构化 JSON，配备三层渐进中文解读与 4 大零依赖动态交互图表（参数滑块模拟器、悬停交互图、原生 360° 可旋转 3D 图、可点击流程链），并自动本地打包为纯离线、PC/手机自适应的多论文知网风交互书架（index.html）。适用于通用 AI 编程 Agent（Antigravity、OpenAI Codex、Claude Code、Cursor、Windsurf、Gemini CLI 等）。
---

# Academic Paper Interactive Bookshelf Skill（多论文交互书架通用技能）

本技能指导任意通用型 AI Agent 在本地工作区中，把用户提供的 PDF 论文（学术期刊论文、预印本、学位论文、美赛 MCM/ICM 或国赛数模论文）转化为**高质量双语精读 + 动态可交互可视化网页**，并持续沉淀到用户个人的纯离线多论文书架 `index.html` 中。

---

## 一、核心原则（红线约束）

1. **零外部依赖、纯离线运行**：
   - `template.html` 与打包输出的 `index.html` 为纯原生 HTML/CSS/JS，严禁引入任何外部 CDN、字体链接或在线 API。
   - `widgets` 动态图表配置中**严禁包含任何 JavaScript 代码**，只能使用声明式 JSON 与内置安全数学表达式。
2. **严禁编造论文内容**：
   - 所有公式、定量数据、实验指标、结论与局限性必须严格源自 PDF 原文；若 PDF 为扫描版，须先用 `pymupdf` 渲染成图片逐页视觉读取后再解析。
3. **增量沉淀、绝不覆盖旧论文**：
   - 每篇新论文必须独立保存为 `library/<年份>_<短标题>.json`（UTF-8 无 BOM），绝不覆盖已收录文献。
4. **纯本地打包收尾**：
   - 写入 JSON 并校验合法性后，自动在本地执行 `python build.py`，更新根目录 `index.html` 供浏览器秒开（不执行任何远程 Git 推送操作）。

---

## 二、标准执行流程（SOP）

当用户说“精读这篇 PDF”、“把 `papers/` 里的论文加入书架”或指定任意 PDF 路径时，按以下 5 步执行：

### Step 1：环境自适应提取 PDF 原文
- **首选**：若当前 Agent 原生支持完整读取 PDF，可直接通读全文。
- **文本型 PDF 降级提取**（当原生读取截断或不支持时）：
  ```powershell
  python -c "import pymupdf, pathlib; doc=pymupdf.open('papers/target.pdf'); out='\n\n'.join(f'=== PAGE {i+1} ===\n' + p.get_text('text') for i,p in enumerate(doc)); pathlib.Path('extracted_text.txt').write_text(out, encoding='utf-8'); print('Pages:', len(doc), 'Chars:', len(out))"
  ```
  *(若环境中未安装 `pymupdf`，先提示或运行 `pip install -r requirements.txt`；解析完成后删除临时文件 `extracted_text.txt`。)*
- **扫描版 PDF 处理**：若提取字符数极少，用 `pymupdf` 将关键页渲染为 PNG 图片（`page.get_pixmap(dpi=150).save(...)`），视觉读取后再清理临时图片。

### Step 2：判断知网式学科大类与文献元数据
完整阅读同目录的 `PROMPT_GUIDE.md`，按通用学术门户一级大类设置 `domain`：
- `basic_science`：基础科学（数学、物理、化学、力学、地球科学）
- `engineering_materials`：工程与材料（材料科学、能源储能、化工、机械、土木、航空航天）
- `information_computing`：信息与计算（计算机、AI/大模型、电子信息、通信、自动化）
- `life_medicine`：生命与医学（生物、临床医学、药学、农学、环境与生态）
- `humanities_social`：人文与社科（经管、金融、法学、社会学、教育、人文）
- `mcm_icm`：数学建模竞赛专属大类（美赛 MCM/ICM、国赛 CUMCM 等）

并填齐知网式元数据：`zh_title`、`authors`、`year`、`venue`、`doi_or_id`、`citation_type`（`J` 期刊 / `C` 竞赛或会议 / `M` 专著 / `D` 学位 / `R` 报告）、`category`（简明中文子分类）、`keywords`（4~6 个高频关键词）与 `one_sentence_takeaway`。

### Step 3：撰写每节“三层渐进式”中文精读 + 专业词典
按原文逻辑切分为 3~8 个核心章节（`sections`），**每一节必须同时包含**：
1. **`plain_insight`（💡 大白话破题）**：2~3 句零基础通俗类比，先讲清“这一节在解决什么卡点、核心巧思是什么”，拒绝学术黑话堆砌。
2. **`zh_trans`（📖 流畅学术精译）**：与左侧 `en_text` 段落（以 `\n\n` 分隔）一一对应，术语前后统一，支持左右双栏联动高亮。*(若是中文原始论文，左栏 `en_text` 可放忠实的英文学术精要/核心公式表述，右栏放完整中文深度拆解，兼顾双语学习体验。)*
3. **`takeaways`（📌 核心要点标签数组）**：3~5 条高度凝练的定量数据、公式结论或方法亮点。
4. **`glossary`（专业术语/符号词典）**：收录全文关键缩写、专业术语或数学符号（含全称、本文含义/量纲及分类标签）。

### Step 4：为关键章节设计动态交互图表（`widgets`）与可选内联 SVG
每篇论文建议配置 **3~4 个不同类型** 的动态交互组件（详见 `PROMPT_GUIDE.md` 第三章）：
- **`interactive_flow`**：可点击的机理链路 / 算法架构 / 建模总框架流程节点（必配推荐）。
- **`slider_simulator`**：1~3 个连续拖动滑块 + 实时重绘响应曲线与顶部 KPI 数值卡片（用于温度/浓度/超参/权重/灵敏度实时探索）。
- **`interactive_chart`**：支持悬停 Tooltip 与点击图例筛选的柱状图 `bar`、散点图 `scatter` 或折线图 `line`（用于实验性能对比、消融实验、多方案定量表）。
- **`plot_3d`**：纯原生 Canvas 360° 可旋转 3D 引擎，支持：
  - `surface`：双变量 3D 响应面（如参数×参数对目标函数/性能的影响）；
  - `scatter3d`：三维聚类或帕累托最优前沿；
  - `network3d`：三维分子配位结构、神经网络拓扑或复杂网络。
- **可选内联 `svg_diagram` 防遮挡铁律**：若在某节附带静态矢量图，务必控制文字字号与坐标，**曲线顶点/关键点标注优先放在数据点左侧或右侧空白区**（通过 `text-anchor="end"` 或 `"start"` 错开），严禁与顶部标题或曲线自身重叠。

### Step 5：自动化校验与本地打包预览
1. 将论文写入 `library/<年份>_<短标题>.json`（UTF-8 无 BOM）。
2. **强制数学表达式自检**：确认每个 `slider_simulator` 与 `plot_3d`（`surface`）中的 `expr` 仅引用了当前组件定义的变量名（滑块 `id`、`x_axis.var`、`x_var`、`y_var`）以及解析器白名单函数（`exp, ln, log, log10, sqrt, abs, sin, cos, tan, min, max, pow, pi, e`），并在默认参数下求值有限（无 `NaN`/`Infinity`）。
3. 执行本地打包命令：
   ```powershell
   python build.py
   ```
4. 确认终端输出 `[成功] 已将 N 篇论文打包为学术书架入口: .../index.html` 且无 JSON 报错，最后将新增 JSON 文件路径与 `index.html` 路径汇报给用户。

---

## 三、目录资产说明

- `template.html`：零依赖纯原生 SPA 空白基础界面模板（含按需懒加载、Canvas 内存自动回收、IndexedDB 拖拽导入、JSON 备份导出/导入、手机端自适应）。
- `build.py`：纯 Python 标准库打包器（当 `library/` 为空时自动内置 1 篇交互样板，方便首次验收全部动态引擎；放入真实论文 JSON 后即自动替换为个人书架）。
- `PROMPT_GUIDE.md`：完整的 JSON Schema、4 大动态图表引擎配置手册与各学科精读偏好指南。
- `AGENT_SYSTEM_PROMPT.md`：可直接复制喂给任意通用型 Agent 的开箱提示词模板。
