# AGENTS.md — 多论文学术文献交互书架（通用 Agent 自动入口）

当用户要求你精读、解析某篇 PDF 论文（通常位于 `./papers/` 或用户指定路径）并加入个人学术交互书架时，必须严格遵循同目录下的 `SKILL.md` 与 `PROMPT_GUIDE.md`：

1. **先读规范**：完整阅读 `SKILL.md` 与 `PROMPT_GUIDE.md`（v2 通用规范），严格遵循 6 大知网式学科大类、每节三层渐进中文解读（`plain_insight`、`zh_trans`、`takeaways`）、术语/符号词典及 4 大零依赖动态交互图表引擎（`slider_simulator`、`interactive_chart`、`plot_3d`、`interactive_flow`）。
2. **环境自适应提取 PDF**：原生读取不完整时，在终端调用 `pymupdf` 提取全部文本（扫描版转 PNG 视觉读取），严禁编造原文数据，解析完清理临时文件。
3. **独立增量保存**：以 UTF-8（无 BOM）写入 `library/<年份>_<短标题>.json`，切勿覆盖旧论文；写入前校验 JSON 语法及所有动态图表数学表达式无未定义变量。
4. **纯本地打包预览**：运行 `python build.py` 将 `./library/` 全部论文注入 `template.html` 更新根目录 `index.html`（零外部 CDN/API 依赖，不执行远程 Git 推送）。
5. **安全声明式约束**：`widgets` 中严禁包含 JS 代码，仅使用安全声明式配置与解析器支持的数学表达式；若含内联 `svg_diagram`，须确保文字标签错开曲线与标题无重叠。
