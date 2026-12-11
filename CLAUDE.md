# CLAUDE.md — 多论文学术文献交互书架（Claude Code 自动入口）

本项目是一个**零外部依赖、纯离线、多论文统一管理的学术文献交互书架生成器（SPA）**。

当用户在本目录要求你精读任意 PDF 论文或生成/优化交互可视化时，请**务必先完整阅读 `SKILL.md` 和 `PROMPT_GUIDE.md`**，并严格执行以下工作流：

1. **完整提取 PDF**：优先原生读取；若内容截断或为扫描件，使用 `pymupdf` 提取全部文本或渲染 PNG 视觉读取（完成后删除临时提取文件），严禁捏造任何数据或公式。
2. **按 v2 Schema 构建高质量交互 JSON**：
   - 按 6 大知网式通用学科归类 `domain`（`basic_science` / `engineering_materials` / `information_computing` / `life_medicine` / `humanities_social` / `mcm_icm`）；
   - 每节必须包含三层中文解读：`plain_insight`（💡 大白话破题）、`zh_trans`（📖 流畅精译，与 `en_text` 段落一一对应）、`takeaways`（📌 核心要点）；
   - 关键章节配备 3~4 个不同类型的零依赖动态组件（`interactive_flow`、`slider_simulator`、`interactive_chart`、`plot_3d`）；严禁在 `widgets` 中写 JS 代码；
   - 独立保存至 `library/<年份>_<短标题>.json`（UTF-8 无 BOM），绝不覆盖既有论文。
3. **表达式自检与本地打包**：
   - 确认所有 `expr` 仅引用声明的变量和白名单数学函数且求值有限；
   - 运行 `python build.py` 更新根目录 `index.html`（纯本地离线流程，不执行远程 Git 操作），并将新增 JSON 与 `index.html` 路径回报给用户。
