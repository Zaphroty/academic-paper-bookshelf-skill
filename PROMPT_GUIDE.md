# AI 学术文献精读与多论文交互书架 JSON 规范（PROMPT_GUIDE v2 开源通用版）

本规范适用于所有本地或云端通用 AI Agent（**Antigravity、OpenAI Codex、Claude Code、Cursor、Windsurf、Gemini CLI** 等）。项目为**纯本地离线、零外部 CDN 依赖的多论文个人学术书架 Web 应用（SPA）**，支持电脑端与移动端自适应（按需懒加载防卡顿）、拖拽 JSON 浏览器持久化（IndexedDB）以及全书架备份导出/导入。

---

## 一、标准执行工作流

每当用户要求精读某篇 PDF 论文（位于 `./papers/` 或任意路径）时，严格执行以下 4 步：

1. **完整读取 PDF 原文**：
   - 若支持原生完整读取 PDF，直接解析；
   - 若不支持或文本被截断，在终端调用 `pymupdf` 提取全部页面文本（完成后清理临时文件）：
     ```powershell
     python -c "import pymupdf, pathlib; doc=pymupdf.open('papers/target.pdf'); out='\n\n'.join(f'=== PAGE {i+1} ===\n' + p.get_text('text') for i,p in enumerate(doc)); pathlib.Path('extracted_text.txt').write_text(out, encoding='utf-8'); print('Pages:', len(doc))"
     ```
   - 若 PDF 为纯图片扫描版（提取文本极少），用 `pymupdf` 将页面导出为 PNG 逐页视觉读取后再清理临时图片，严禁凭空编造原文数据。
2. **归类知网式一级学科大类（`domain`）与子分类（`category`）**：
   - `basic_science`（基础科学：数学、物理、化学、力学、地球科学）
   - `engineering_materials`（工程与材料：材料科学、能源、化工、机械、土木、航空航天）
   - `information_computing`（信息与计算：计算机、人工智能、电子信息、通信、自动化）
   - `life_medicine`（生命与医学：生物、医学、药学、农学、环境与生态）
   - `humanities_social`（人文与社科：经管、金融、法学、社会、教育、人文）
   - `mcm_icm`（美赛 / 数学建模竞赛论文专属大类）
   - 配套文献类型 `citation_type`（`"J"` 期刊 / `"C"` 会议或竞赛 / `"M"` 专著 / `"D"` 学位论文 / `"R"` 报告）与简明中文子分类 `category`。
3. **保存为独立论文 JSON 到 `./library/`**：
   - **严禁覆盖旧论文！** 以 UTF-8（无 BOM）编码写入：
     ```
     library/<年份>_<短标题>.json
     ```
4. **本地一键全库打包与浏览器预览**：
   - 校验 JSON 合法性及所有动态公式变量后，运行：
     ```powershell
     python build.py
     ```
   - `build.py` 自动扫描 `./library/*.json` 并注入 `template.html` 的 `/*__LIBRARY_PLACEHOLDER__*/` 占位符，输出纯离线 `index.html` 并自动打开预览。（如需单篇独立导出，可运行 `python build.py --single library/xxx.json`。）

---

## 二、多论文 JSON Schema 规范

```json
{
  "short_title": "2025_Topic_ShortName",
  "title": "Original Full Paper Title",
  "domain": "information_computing",
  "meta": {
    "zh_title": "论文中文精准标题",
    "authors": ["Author A", "Author B"],
    "year": "2025",
    "venue": "Conference / Journal Name",
    "doi_or_id": "10.xxxx/example",
    "citation_type": "J",
    "category": "中文简明子分类",
    "keywords": ["Keyword 1", "Keyword 2", "Keyword 3", "Keyword 4", "Keyword 5"]
  },
  "one_sentence_takeaway": "一句话精准点破本文的核心痛点、方法创新与最具代表性的定量结论（展示在首页书架卡片上）。",
  "sections": [
    {
      "heading": "1. Introduction & Problem Formulation",
      "zh_heading": "1. 引言与核心痛点",
      "en_text": "英文原文段落 1。\n\n英文原文段落 2（段落间使用 \\n\\n 分隔，与右侧译文段落数保持一致，以便实现左右双栏联动高亮）。",
      "plain_insight": "【必填·第1层】💡 零基础大白话破题：2~3 句话用通俗类比讲透本节核心逻辑，拒绝干巴巴的术语堆砌。",
      "zh_trans": "【必填·第2层】📖 流畅学术精译段落 1。\n\n流畅学术精译段落 2（术语前后统一，与左栏段落一一对应）。",
      "takeaways": [
        "【必填·第3层】📌 核心数据/公式/结论要点 1",
        "核心数据/公式/结论要点 2"
      ],
      "widgets": []
    }
  ],
  "glossary": [
    {
      "term": "缩写或数学符号",
      "full_name": "英文全称（中文规范译名）",
      "explanation": "在本文中的具体物理/算法/数学角色与量纲。",
      "category": "分类标签（如：核心指标 / 模型参数 / 实验方法）"
    }
  ],
  "overall_summary": {
    "one_sentence_takeaway": "整篇文献的一句话终极总结。",
    "background_and_problem": "研究背景、既有瓶颈或赛题痛点。",
    "core_innovation_or_model": "核心机理创新、算法架构或完整建模框架。",
    "key_findings_or_results": "最具代表性的定量实验结果、对比增益或灵敏度结论。",
    "limitations_and_outlook": "局限性评价、适用边界、模型优缺点与后续启发。"
  }
}
```

> **质量底线**：
> - 每节**必须**包含完整的三层解读：`plain_insight`、`zh_trans`、`takeaways`。
> - 每篇论文建议在关键章节配置 **3~4 个不同类型的动态交互图表**（覆盖 `interactive_flow`、`slider_simulator`、`interactive_chart`、`plot_3d`），把静态难懂的公式、实验表和三维关系变成可亲手拖动探索的交互实验台。

---

## 三、4 大内置零依赖动态交互图表引擎配置手册（`widgets` 数组）

前端内置纯原生递归下降安全数学解析器，**严禁写入任何 JS 代码**！
- **支持运算符**：`+`、`-`、`*`、``/`、`^`（幂运算）、`(` `)`
- **支持函数与常量**：`exp`、`ln`、`log`、`log10`、`sqrt`、`abs`、`sin`、`cos`、`tan`、`min`、`max`、`pow`、`pi`、`e`
- **变量铁律**：表达式中只能使用当前组件显式声明的变量名（滑块 `id`、`x_axis.var`、`x_var`、`y_var`），不得出现未定义标识符，也不得产生除以 0 或对负数开方/取对数。

### 3.1 `slider_simulator`（连续参数滑块实时模拟器）

支持 1~3 个连续拖动滑块，拖动时 Canvas 实时重绘多条曲线并同步刷新顶部 KPI 指标卡：

```json
{
  "type": "slider_simulator",
  "title": "阻尼谐波参数敏感性实时模拟器",
  "description": "拖动下方参数滑块，实时观察目标函数曲线与参考包络线的变化。",
  "cursor_slider": "x0",
  "sliders": [
    { "id": "A", "label": "初始振幅 A", "min": 10, "max": 90, "step": 2, "default": 60, "unit": "" },
    { "id": "k", "label": "阻尼系数 k", "min": 0.05, "max": 0.6, "step": 0.05, "default": 0.2, "unit": "" },
    { "id": "x0", "label": "观测位置 x0", "min": 0, "max": 10, "step": 0.2, "default": 3.0, "unit": "" }
  ],
  "x_axis": { "var": "x", "label": "自变量 x", "min": 0, "max": 10, "steps": 80, "unit": "" },
  "y_min": -100,
  "y_max": 100,
  "metrics": [
    { "label": "当前实时响应 y", "expr": "A * exp(-k * x0) * cos(2.2 * x0)", "unit": "", "digits": 2 }
  ],
  "series": [
    { "name": "当前设计响应", "color": "#2563EB", "expr": "A * exp(-k * x) * cos(2.2 * x)" },
    { "name": "衰减包络参考", "color": "#D97706", "expr": "A * exp(-k * x)" }
  ]
}
```

### 3.2 `interactive_chart`（悬停 Tooltip + 图例筛选交互图）

支持 `chart_type` 为 `"bar"`（分组柱状图）、`"scatter"`（散点图）、`"line"`（折线图）：

```json
{
  "type": "interactive_chart",
  "chart_type": "bar",
  "title": "各方法核心性能定量对比",
  "description": "鼠标悬停查看详细备注，点击图例可单独筛选高亮某一系列。",
  "x_label": "对比方法 / 工况",
  "y_label": "评价指标 (单位)",
  "y_unit": "%",
  "series": [
    {
      "name": "方案 Alpha",
      "color": "#2563EB",
      "data": [
        { "label": "基准测试 A", "y": 92.4, "note": "相对基线提升显著" },
        { "label": "基准测试 B", "y": 88.1, "note": "泛化表现稳健" }
      ]
    }
  ]
}
```

### 3.3 `plot_3d`（原生 Canvas 360° 可旋转 3D 图引擎）

支持鼠标/单指拖拽 360° 旋转、滚轮/双指缩放、一键切换【等轴测 / 俯视 / 侧视 / 自动旋转】，共 **3 种模式**：

- **模式 1：`surface`（双变量 3D 连续曲面）**：
  ```json
  {
    "type": "plot_3d",
    "mode": "surface",
    "title": "3D 响应面：参数 X × 参数 Y 对目标 Z 的协同影响",
    "x_var": "x", "y_var": "y",
    "x_range": [-4, 4], "y_range": [-4, 4], "grid": 18,
    "x_label": "参数 X", "y_label": "参数 Y", "z_label": "目标 Z",
    "expr": "40 * sin(x) * cos(y) * exp(-0.08 * (x^2 + y^2))"
  }
  ```
- **模式 2：`scatter3d`（3D 散点图，如多目标帕累托前沿、三维聚类）**：
  ```json
  {
    "type": "plot_3d",
    "mode": "scatter3d",
    "title": "3D 多目标帕累托前沿分布",
    "x_label": "成本 Cost", "y_label": "能耗 Energy", "z_label": "综合效用 Utility",
    "points": [
      { "x": 12, "y": 30, "z": 88, "label": "方案 A", "color": "#2563EB", "size": 7 },
      { "x": 18, "y": 22, "z": 93, "label": "方案 B", "color": "#0D9488", "size": 9 }
    ]
  }
  ```
- **模式 3：`network3d`（3D 空间结构 / 拓扑网络）**：
  ```json
  {
    "type": "plot_3d",
    "mode": "network3d",
    "title": "3D 核心节点拓扑结构",
    "nodes": [
      { "id": "Core", "x": 0, "y": 0, "z": 0, "label": "核心节点", "color": "#2563EB", "radius": 18 },
      { "id": "N1", "x": -0.8, "y": 0.4, "z": 0.2, "label": "子节点 1", "color": "#0D9488", "radius": 13 }
    ],
    "edges": [
      { "from": "Core", "to": "N1", "style": "solid", "color": "#0D9488" }
    ]
  }
  ```

### 3.4 `interactive_flow`（可点击机理 / 算法 / 建模步骤流程链）

```json
{
  "type": "interactive_flow",
  "title": "核心方法 / 建模全链路（点击节点切换详解）",
  "steps": [
    {
      "title": "① 问题形式化与特征输入",
      "subtitle": "核心输入与预处理",
      "badge": "步骤一",
      "detail": "详细解释该环节的物理意义、算法操作或假设依据...",
      "formula_or_data": "关键公式或实测指标",
      "tips": "实战避坑经验或可复用亮点。"
    }
  ]
}
```

### 3.5 可选静态内联 SVG 图解（`svg_diagram`、`svg_title`、`svg_caption`）
若某节附带静态内联 SVG，**防重叠排版铁律**：
- 标题与下方图形至少保留 `24 px` 垂直间距；
- 曲线峰值或极值点的文字标注**切勿**紧贴标题或落在曲线拱顶内部，应优先置于数据点左侧（`text-anchor="end"`）或右侧（`text-anchor="start"`）开阔空白区。

---

## 四、各学科领域精读与交互图搭配建议

| 学科大类 (`domain`) | 精读拆解侧重点 | 推荐动态图表组合 | 词典 (`glossary`) 重点 |
| :--- | :--- | :--- | :--- |
| `engineering_materials` / `basic_science` | 物理/化学反应机理、控制方程、结构与性能构效关系 | 参数 `slider_simulator` + 体系对比 `interactive_chart` + 3D 拓扑 `network3d` 或响应面 `surface` + 机理 `interactive_flow` | 专业缩写、表征技术、物性参数与量纲 |
| `information_computing` | 问题定义、模型架构、损失函数、消融实验与部署权衡 | 超参/吞吐-精度 `slider_simulator` + 消融对比 `interactive_chart` + 3D 架构 `network3d` 或三维权衡 `scatter3d` + 算法 `interactive_flow` | 模块缩写、损失项、评估指标、数学记号 |
| `life_medicine` | 科学假说、实验队列/通路、统计显著性、临床意义与局限 | 剂量-效应 `slider_simulator` + 分组疗效 `interactive_chart` + 3D 通路 `network3d` + 机制 `interactive_flow` | 基因/蛋白/通路缩写、生物标志物、临床终点 |
| `humanities_social` | 研究命题、因果识别策略（DID/IV/RDD）、实证数据与政策含义 | 政策冲击 `slider_simulator` + 回归/分组对比 `interactive_chart` + 多维政策响应面 `surface` + 传导 `interactive_flow` | 计量模型术语、核心指标口径、政策简称 |
| `mcm_icm`（美赛/数模） | 问题重述、核心假设、模型建立、算法求解、灵敏度与优缺点 | 权重/参数灵敏度 `slider_simulator` + 方案对比 `interactive_chart` + 帕累托前沿 `scatter3d` 或响应面 `surface` + **全篇建模框架 `interactive_flow`** | 全部核心数学符号、决策变量、约束参数与目标函数 |

---

## 五、写入后自动自检脚本（推荐 Agent 每次打包前运行）

```powershell
python -c "import json, math, re, pathlib; funcs={'exp','ln','log','log10','sqrt','abs','sin','cos','tan','min','max','pow','pi','e'}; errs=[]; [errs.append((p.name,w['title'],toks)) for p in sorted(pathlib.Path('library').glob('*.json')) for s in json.loads(p.read_text(encoding='utf-8')).get('sections',[]) for w in s.get('widgets',[]) if w.get('type') in ('slider_simulator','plot_3d') for ex,allowed in (([(m['expr'],{sl['id'] for sl in w['sliders']}) for m in w.get('metrics',[])]+[(sr['expr'],{sl['id'] for sl in w['sliders']}|{w['x_axis']['var']}) for sr in w.get('series',[])]) if w['type']=='slider_simulator' else ([(w['expr'],{w['x_var'],w['y_var']})] if w.get('mode')=='surface' else [])) for toks in [set(re.findall(r'[A-Za-z_][A-Za-z0-9_]*',ex))-funcs-allowed] if toks]; print('Formula Errors:', errs)"
```
