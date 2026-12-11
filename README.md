# Academic Paper Interactive Bookshelf Skill（多论文学术交互书架 · 开源通用 Agent 技能包）

一个**零外部 CDN / API 依赖、纯离线运行、PC 与手机端自适应**的开源 AI Agent Skill 与前端引擎。把本仓库克隆/下载到本地并交给任意通用型 AI Agent（**Claude Code、OpenAI Codex、Antigravity、Cursor、Windsurf、Gemini CLI** 等），即可把任意学术论文或数模竞赛 PDF 一键解析为**双语三层精读 + 4 大动态交互图表**，并持续沉淀为单文件离线个人学术书架 `index.html`。

> **隐私与演示说明**：本开源仓库不包含任何个人真实论文或受版权保护的文献。首次打开根目录的 `index.html` 时展示的是一篇 **100% 纯虚构的谐波涟漪占位演示样板**（仅用于检验 UI 与动态交互引擎）；一旦你放入自己的第一篇论文 JSON 并运行 `python build.py`，样板会自动替换为你的个人文献库。

---

## 核心特性

- **知网风多论文统一书架（SPA）**：支持 6 大通用学科分类（基础科学 / 工程与材料 / 信息与计算 / 生命与医学 / 人文与社科 / 数学建模竞赛）、跨文献全文搜索、高频关键词云筛选、按年份排序；
- **左右双栏联动精读 + 三层渐进中文解读**：每节包含 💡 零基础大白话破题 + 📖 流畅学术精译 + 📌 核心数据/公式标签，支持术语划词词典抽屉与手机端单手切换模式；
- **4 大纯原生零依赖动态交互引擎（安全声明式 JSON，零 JS 注入）**：
  1. `slider_simulator`：连续参数滑块实时曲线与 KPI 仪表盘模拟器
  2. `interactive_chart`：悬停 Tooltip + 图例筛选的柱状/散点/折线图
  3. `plot_3d`：纯原生 Canvas 360° 可旋转 3D 图（支持 `surface` 曲面、`scatter3d` 散点、`network3d` 三维拓扑）
  4. `interactive_flow`：可点击的机理链路 / 算法 / 建模流程节点
- **按需懒加载 + 跨设备免部署**：退出阅读自动销毁 Canvas 防卡顿；单文件 `index.html` 离线秒开；支持浏览器拖拽 `.json` 持久化（IndexedDB）与一键备份导出/导入。

---

## 快速开始（3 分钟上手）

### 方式 A：搭配本地 AI 编程 Agent（推荐）

1. **下载或克隆本仓库**到本地任意文件夹。
2. **双击打开 `index.html`**，体验纯虚构样板中的滑块模拟器、360° 3D 曲面与流程链。
3. **安装 PDF 提取依赖**（Python 3.8+）：
   ```bash
   pip install -r requirements.txt
   ```
4. **用你的 AI Agent 打开本目录**：
   - **Antigravity**：自动加载 `.antigravity/rules.md` 与 `SKILL.md`
   - **OpenAI Codex**：自动加载 `AGENTS.md` 与 `SKILL.md`
   - **Claude Code**：自动加载 `CLAUDE.md` 与 `SKILL.md`
   - **Cursor / Windsurf**：自动加载 `.cursorrules` 与 `SKILL.md`
   - **其他通用 Agent**：复制 `AGENT_SYSTEM_PROMPT.md` 中的提示词发给它即可
5. **把你的 PDF 放入 `papers/`**，对 Agent 说：
   > 请按 `SKILL.md` 和 `PROMPT_GUIDE.md` 精读 `papers/你的论文.pdf` 并加入学术书架。
6. Agent 自动解析并存入 `library/<年份>_<短标题>.json` → 执行 `python build.py` → 刷新根目录 `index.html` 并在浏览器预览！

### 方式 B：零 Python、配合网页版 AI 也能用

1. 将 `PROMPT_GUIDE.md` 和你的 PDF 发给网页版 ChatGPT / Claude / Gemini，让它输出符合规范的论文 `.json`；
2. 双击打开 `index.html`，直接把 `.json` 拖入浏览器窗口即可永久存入本地书架（IndexedDB）。

---

## 仓库目录结构

```text
academic-paper-bookshelf-skill/
├── SKILL.md                 # 标准通用 Agent Skill 定义（完整 SOP 与安全约束）
├── PROMPT_GUIDE.md          # 完整 v2 JSON Schema 与 4 大动态图表引擎配置手册
├── AGENT_SYSTEM_PROMPT.md   # 5 大场景一键喂给通用 Agent 的提示词模板
├── template.html            # 零依赖纯原生 SPA 空白前端引擎
├── build.py                 # 纯 Python 标准库打包器（内置纯虚构占位演示样板）
├── index.html               # 预打包的纯虚构演示入口（双击直接体验交互效果）
├── AGENTS.md / CLAUDE.md / .cursorrules / .antigravity/rules.md  # 多平台自动入口
├── requirements.txt         # PDF 提取依赖（pymupdf）
├── LICENSE                  # MIT 开源协议
├── papers/                  # 【空目录】本地 PDF 存放区（已加入 .gitignore 防泄露）
├── library/                 # 【空目录】解析生成的独立论文 JSON 存放区
└── output_html/             # 【空目录】可选单篇导出目录（build.py --single）
```

## License

MIT License — 欢迎自由 Fork、二次开发与分享。
