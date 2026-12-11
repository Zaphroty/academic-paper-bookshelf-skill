#!/usr/bin/env python3
"""
多论文学术交互书架（SPA）本地打包与预览脚本（仅依赖 Python 标准库）。

核心功能：
1. 自动扫描 ./library/ 目录下全部 .json 论文文件，逐篇校验并合并为论文数组。
2. 若 ./library/ 为空，自动内置 1 篇【纯虚构、无任何知识产权内容】的演示样板，用于直观展示左右双语互翻、参数滑块模拟器、悬停对比图、360° 3D 曲面与可点击流程链。
3. 安全序列化后注入 template.html 中的 /*__LIBRARY_PLACEHOLDER__*/ 占位符，在项目根目录生成纯本地离线的 index.html。
4. 支持通过 --single <file.json> 可选导出单篇独立网页至 ./output_html/<short_title>.html。
5. 自动调用系统默认浏览器打开预览（可用 --no-open 关闭）。
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import webbrowser
from pathlib import Path

PLACEHOLDER = "/*__LIBRARY_PLACEHOLDER__*/"


def configure_stdio() -> None:
    """避免 Windows GBK 终端输出中文时报错。"""
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8", errors="replace")
            except Exception:
                pass


def sanitize_filename(name: str, max_len: int = 80) -> str:
    cleaned = name.strip()
    if cleaned.lower().endswith(".html"):
        cleaned = cleaned[:-5]
    cleaned = re.sub(r'[\\/:*?"<>|\s]+', "_", cleaned)
    cleaned = re.sub(r"_+", "_", cleaned).strip("._-")
    if not cleaned:
        return "academic_paper"
    return cleaned[:max_len].rstrip("._-") or "academic_paper"


def safe_json_for_script(obj: object) -> str:
    """安全序列化 JSON 以嵌入 HTML <script> 标签，防止 </script> 或 HTML 注释破坏解析。"""
    raw = json.dumps(obj, ensure_ascii=False, separators=(",", ":"))
    return (
        raw.replace("&", "\\u0026")
        .replace("<", "\\u003c")
        .replace(">", "\\u003e")
        .replace("\u2028", "\\u2028")
        .replace("\u2029", "\\u2029")
    )


def build_demo_paper() -> dict:
    """当 library/ 目录为空时自动注入的 100% 纯虚构演示样板（不涉及任何真实论文或知识产权）。"""
    return {
        "short_title": "2099_Fictional_Demo_Wave_Showcase",
        "title": "A Purely Fictional Showcase on Damped Harmonic Ripples in Imaginary Teacups (Interactive Demo Only)",
        "domain": "basic_science",
        "meta": {
            "zh_title": "【纯虚构演示样板】虚构茶杯谐波涟漪与理想阻尼系统交互效果展示",
            "authors": ["Demo Author Alpha", "Demo Author Beta"],
            "year": "2099",
            "venue": "Journal of Fictional Placeholder Demos (Dummy Showcase)",
            "doi_or_id": "DEMO-0000-FICTIONAL",
            "citation_type": "J",
            "category": "纯虚构演示样板",
            "keywords": [
                "Fictional Demo",
                "Harmonic Wave",
                "Slider Simulator",
                "3D Surface",
                "Interactive Flow"
            ]
        },
        "one_sentence_takeaway": "本篇为 100% 纯虚构占位样板（不含任何真实文献内容），仅用于演示知网风书架、左右双语联动、参数滑块模拟器、悬停对比图、360° 可旋转 3D 曲面及可点击流程链；放入你自己的论文 JSON 后将自动替换。",
        "sections": [
            {
                "heading": "1. Fictional Equation & Live Slider Simulator Showcase",
                "zh_heading": "1. 虚构公式与实时滑块模拟器效果演示",
                "en_text": "Suppose an imaginary droplet falls into a perfectly circular fictional teacup, generating a textbook damped cosine ripple y(x) = A * exp(-k * x) * cos(w * x). This paragraph is purely placeholder prose written solely to demonstrate left-right bilingual paragraph alignment and hover highlighting.\n\nNotice how dragging the three sliders below immediately recalculates the live KPI badges and redraws the comparison curves on the native Canvas—with zero external libraries, zero CDN requests, and zero JavaScript embedded inside the JSON data.",
                "plain_insight": "这是一段纯虚构的“大白话破题”占位文字：想象一滴虚拟雨滴落进茶杯激起一圈圈慢慢平息的波纹。拖动下面的振幅 A、阻尼 k 和频率 w 滑块，就能实时看到波浪变形，用来直观检验本项目的动态滑块模拟器是否工作正常。",
                "zh_trans": "假设一滴虚构的水珠落入一只完美圆形的想象茶杯中，激发出教科书式的阻尼余弦涟漪 y(x) = A · exp(-k·x) · cos(w·x)。本段仅为纯占位演示文本，用于展示桌面端左右双栏段落联动高亮与移动端单手阅读排版。\n\n拖动下方的三个连续参数滑块，网页会通过纯原生 Canvas 实时重绘响应曲线并刷新顶部 KPI 指标卡——全过程零外部库、零 CDN 联网、且 JSON 中不含任何可执行脚本。",
                "takeaways": [
                    "演示公式（纯虚构）：y(x) = A · exp(-k·x) · cos(w·x)",
                    "本卡片展示第 3 层“📌 核心要点标签”样式",
                    "将你自己的论文 JSON 放入 library/ 并运行 python build.py，本样板即会自动消失"
                ],
                "widgets": [
                    {
                        "type": "slider_simulator",
                        "title": "【演示】阻尼谐波 y(x) = A·exp(-k·x)·cos(w·x) 实时滑块模拟器",
                        "description": "任意拖动振幅 A、衰减阻尼 k 与角频率 w，实时观察蓝色曲线相对橙色参考波的变化。",
                        "cursor_slider": "x_probe",
                        "sliders": [
                            {"id": "A", "label": "初始振幅 A", "min": 10, "max": 90, "step": 2, "default": 60, "unit": " mm"},
                            {"id": "k", "label": "阻尼系数 k", "min": 0.05, "max": 0.6, "step": 0.05, "default": 0.2, "unit": ""},
                            {"id": "x_probe", "label": "观测位置 x", "min": 0, "max": 10, "step": 0.2, "default": 3.0, "unit": " cm"}
                        ],
                        "x_axis": {"var": "x", "label": "径向距离 x (cm)", "min": 0, "max": 10, "steps": 80, "unit": "cm"},
                        "y_min": -100,
                        "y_max": 100,
                        "metrics": [
                            {"label": "当前波高 y(x)", "expr": "A * exp(-k * x_probe) * cos(2.2 * x_probe)", "unit": " mm", "digits": 2},
                            {"label": "包络线幅值", "expr": "A * exp(-k * x_probe)", "unit": " mm", "digits": 2},
                            {"label": "衰减剩余比例", "expr": "exp(-k * x_probe) * 100", "unit": "%", "digits": 1}
                        ],
                        "series": [
                            {
                                "name": "当前虚构波纹 y(x)",
                                "color": "#2563EB",
                                "expr": "A * exp(-k * x) * cos(2.2 * x)"
                            },
                            {
                                "name": "无阻尼包络参考",
                                "color": "#D97706",
                                "expr": "A * exp(-k * x)"
                            }
                        ]
                    },
                    {
                        "type": "interactive_chart",
                        "chart_type": "bar",
                        "title": "【演示】三组虚构测试工况对比柱状图（悬停查看 Tooltip / 点击图例筛选）",
                        "description": "纯占位虚构数值，用于展示分组柱状图悬停提示与图例过滤交互。",
                        "x_label": "虚构测试组",
                        "y_label": "虚构指标得分",
                        "y_unit": " pts",
                        "series": [
                            {
                                "name": "方案 Alpha",
                                "color": "#2563EB",
                                "data": [
                                    {"label": "场景 One", "y": 82.5, "note": "虚构注释：演示悬停卡片提示"},
                                    {"label": "场景 Two", "y": 91.0, "note": "虚构注释：综合表现占位高分"},
                                    {"label": "场景 Three", "y": 76.4, "note": "虚构注释：边界压力演示"}
                                ]
                            },
                            {
                                "name": "方案 Beta",
                                "color": "#0D9488",
                                "data": [
                                    {"label": "场景 One", "y": 68.0, "note": "虚构基线对照 1"},
                                    {"label": "场景 Two", "y": 79.5, "note": "虚构基线对照 2"},
                                    {"label": "场景 Three", "y": 84.2, "note": "虚构基线对照 3"}
                                ]
                            }
                        ]
                    }
                ]
            },
            {
                "heading": "2. 360-Degree Native 3D Surface & Clickable Workflow Showcase",
                "zh_heading": "2. 原生 360° 可旋转 3D 曲面与可点击流程链演示",
                "en_text": "In two spatial dimensions, our purely imaginary wave packet forms a symmetric ripple surface z(x, y) = 40 * sin(x) * cos(y) * exp(-0.08 * (x^2 + y^2)). Drag directly on the canvas below with a mouse or single finger to rotate in 360 degrees, scroll to zoom, or click the preset camera buttons.\n\nBelow the 3D surface, the clickable flow chain illustrates the four-step workflow for feeding your own real PDF papers into this Skill via any AI Agent.",
                "plain_insight": "这一节用纯数学波纹曲面展示原生 Canvas 3D 引擎（支持鼠标/单指 360° 拖拽旋转、滚轮缩放、一键切俯视/侧视/自动旋转），下方则用可点击的流程链示范如何让你的 AI Agent 把任意真实 PDF 变成同款交互网页。",
                "zh_trans": "在二维空间中，这段纯虚构的波包呈现出对称的三维涟漪曲面 z(x, y) = 40 · sin(x) · cos(y) · exp(-0.08·(x² + y²))。你可以直接在下方画布上用鼠标或单指 360° 拖拽旋转、滚轮缩放，或点击快捷视角按钮。\n\n在 3D 曲面下方，可点击流程链清晰演示了使用任意通用型 AI Agent 将你自己的 PDF 论文自动接入本交互书架的四步工作流。",
                "takeaways": [
                    "原生 Canvas 3D 引擎支持 surface（曲面）、scatter3d（散点）与 network3d（三维拓扑）三种模式",
                    "退出精读视图返回书架时，页面会自动销毁 Canvas 实例释放内存，手机端收录数十篇依然流畅"
                ],
                "widgets": [
                    {
                        "type": "plot_3d",
                        "mode": "surface",
                        "title": "【演示】360° 可旋转 3D 虚构涟漪曲面：z = 40·sin(x)·cos(y)·exp(-0.08·(x²+y²))",
                        "description": "鼠标或单指拖拽旋转，点击右上角可切换等轴测 / 俯视 / 侧视 / 自动旋转。",
                        "x_var": "x",
                        "y_var": "y",
                        "x_range": [-4.5, 4.5],
                        "y_range": [-4.5, 4.5],
                        "grid": 20,
                        "x_label": "虚构轴 X",
                        "y_label": "虚构轴 Y",
                        "z_label": "涟漪高度 Z",
                        "expr": "40 * sin(x) * cos(y) * exp(-0.08 * (x^2 + y^2))"
                    },
                    {
                        "type": "interactive_flow",
                        "title": "【演示】4 步启用本 Skill（点击任意步骤卡片查看详情）",
                        "steps": [
                            {
                                "title": "① 放入你的 PDF",
                                "subtitle": "保存到 papers/ 目录",
                                "badge": "准备输入",
                                "detail": "将任意想精读的学术论文或竞赛论文 PDF 放入项目根目录的 papers/ 文件夹（或直接把路径发给你的 AI Agent）。",
                                "formula_or_data": "支持文本型 PDF（pymupdf 提取）与扫描版 PDF（转图视觉读取）",
                                "tips": "papers/*.pdf 默认已被 .gitignore 忽略，上传 GitHub 时不会泄露你的本地 PDF。"
                            },
                            {
                                "title": "② 喂给通用 AI Agent",
                                "subtitle": "读取 SKILL.md 与 PROMPT_GUIDE.md",
                                "badge": "智能解析",
                                "detail": "使用 Claude Code、OpenAI Codex、Antigravity、Cursor、Windsurf 或 Gemini CLI 打开本目录，让 Agent 按规范通读全文并撰写三层中文解读与动态图表配置。",
                                "formula_or_data": "参考 AGENT_SYSTEM_PROMPT.md 中整理好的 5 大场景一键喂词模板",
                                "tips": "无本地终端的网页版 AI 也可直接输出 .json，拖进本网页即可永久保存！"
                            },
                            {
                                "title": "③ 独立存入 library/",
                                "subtitle": "UTF-8 JSON 增量沉淀",
                                "badge": "结构化数据",
                                "detail": "Agent 将每篇论文独立保存为 library/<年份>_<短标题>.json，互不覆盖，并自动自检所有数学表达式无未定义变量。",
                                "formula_or_data": "6 大通用学科大类 + 知网式元数据 + 专业术语词典 + 4 大动态图表",
                                "tips": "JSON 中不含任何 JS 代码，完全声明式、安全易编辑。"
                            },
                            {
                                "title": "④ 本地打包与跨端阅读",
                                "subtitle": "运行 python build.py",
                                "badge": "离线秒开",
                                "detail": "执行 python build.py 自动合并 library/ 全部论文生成单文件 index.html，本虚构样板自动消失；单文件发到手机浏览器也能纯离线畅读与 3D 旋转！",
                                "formula_or_data": "python build.py（零外部 CDN / API，支持一键导出/导入全书架 JSON 备份）",
                                "tips": "可点击右上角“+ 拖拽/上传论文 JSON”体验免代码导入。"
                            }
                        ]
                    }
                ]
            }
        ],
        "glossary": [
            {
                "term": "A (Amplitude)",
                "full_name": "Dummy Wave Amplitude（虚构演示振幅）",
                "explanation": "纯演示用数学符号：控制第 1 节虚构余弦波的初始高度，点击页面正文中的下划线术语即可弹出本词典释义。",
                "category": "演示符号"
            },
            {
                "term": "k (Damping)",
                "full_name": "Dummy Damping Coefficient（虚构演示阻尼系数）",
                "explanation": "纯演示用数学符号：控制指数包络 exp(-k·x) 随距离衰减的快慢。",
                "category": "演示符号"
            },
            {
                "term": "SPA (Offline)",
                "full_name": "Single-Page Application（纯离线单页应用）",
                "explanation": "本项目输出的 index.html 将 HTML/CSS/JS 与全部论文数据打包于单一文件中，无需联网即可在电脑与手机浏览器打开。",
                "category": "系统架构"
            }
        ],
        "overall_summary": {
            "one_sentence_takeaway": "这是一篇 100% 纯虚构的无版权占位演示样板；当你把自己的第一篇论文 JSON 放入 library/ 并运行 python build.py（或直接拖入浏览器），这里就会立刻变成你的专属学术交互书架！",
            "background_and_problem": "为了在开源分享或首次体验时不泄露任何个人真实论文或受版权保护的文本，build.py 在检测到 library/ 目录为空时会自动生成这篇纯虚构演示样板。",
            "core_innovation_or_model": "零外部 CDN 依赖、纯原生 HTML/CSS/JS 单页书架；支持按需懒加载与 Canvas 内存自动回收；内置 4 大安全声明式动态图表引擎与浏览器 IndexedDB 持久化。",
            "key_findings_or_results": "完整验证了滑块模拟器（slider_simulator）、悬停对比柱状图（interactive_chart）、360° 可旋转 3D 曲面（plot_3d）与可点击流程链（interactive_flow）四大核心组件。",
            "limitations_and_outlook": "下一步：阅读 README.md 与 AGENT_SYSTEM_PROMPT.md，让你的 AI Agent 解析一篇你自己的 PDF 论文试试吧！"
        }
    }


def validate_paper(data: object, source_name: str) -> dict:
    if not isinstance(data, dict):
        raise ValueError(f"{source_name}: 根节点必须是 JSON 对象。")
    if not data.get("title"):
        raise ValueError(f"{source_name}: 缺少必填字段 'title'。")
    sections = data.get("sections")
    if not isinstance(sections, list) or len(sections) == 0:
        raise ValueError(f"{source_name}: 缺少非空的 'sections' 数组。")
    return data


def load_library_papers(library_dir: Path) -> list[dict]:
    library_dir.mkdir(parents=True, exist_ok=True)
    json_files = sorted(library_dir.glob("*.json"))
    papers: list[dict] = []

    for jf in json_files:
        try:
            with jf.open("r", encoding="utf-8") as f:
                raw = json.load(f)
            if isinstance(raw, list):
                for idx, item in enumerate(raw):
                    papers.append(validate_paper(item, f"{jf.name}[{idx}]"))
            else:
                papers.append(validate_paper(raw, jf.name))
            print(f"[收录] {jf.name}")
        except Exception as exc:
            print(f"[警告] 跳过无效文件 {jf.name}: {exc}", file=sys.stderr)

    # 按年份降序排序
    def sort_key(p: dict) -> tuple[int, str]:
        meta = p.get("meta") if isinstance(p.get("meta"), dict) else {}
        year_str = str(meta.get("year") or p.get("year") or "0")
        m = re.search(r"\d{4}", year_str)
        yr = int(m.group(0)) if m else 0
        return (-yr, str(p.get("short_title") or p.get("title") or ""))

    papers.sort(key=sort_key)
    return papers


def inject_and_write(template_path: Path, papers: list[dict], output_path: Path) -> Path:
    if not template_path.is_file():
        raise FileNotFoundError(f"未找到模板文件: {template_path}")

    template_html = template_path.read_text(encoding="utf-8")
    if PLACEHOLDER not in template_html:
        raise ValueError(f"模板文件 {template_path} 中未找到占位符 {PLACEHOLDER}。")

    serialized = safe_json_for_script(papers)
    final_html = template_html.replace(PLACEHOLDER, serialized, 1)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(final_html, encoding="utf-8")
    return output_path


def parse_args() -> argparse.Namespace:
    base_dir = Path.cwd()
    parser = argparse.ArgumentParser(
        description="扫描 library/ 下全部论文 JSON，打包为跨设备离线学术书架 index.html。"
    )
    parser.add_argument(
        "-l", "--library-dir",
        type=Path,
        default=base_dir / "library",
        help="论文 JSON 存放目录（默认: ./library）",
    )
    parser.add_argument(
        "-t", "--template",
        type=Path,
        default=base_dir / "template.html",
        help="SPA 模板路径（默认: ./template.html）",
    )
    parser.add_argument(
        "-o", "--output",
        type=Path,
        default=base_dir / "index.html",
        help="输出入口网页路径（默认: ./index.html，纯本地离线单文件书架入口）",
    )
    parser.add_argument(
        "--single",
        type=Path,
        default=None,
        help="可选：仅打包指定单篇 JSON 并输出至 ./output_html/<short_title>.html",
    )
    parser.add_argument(
        "--no-open",
        action="store_true",
        help="仅生成 HTML 文件，不自动调用默认浏览器打开预览",
    )
    return parser.parse_args()


def main() -> int:
    configure_stdio()
    args = parse_args()
    try:
        if args.single is not None:
            single_path: Path = args.single
            if not single_path.is_file():
                raise FileNotFoundError(f"未找到指定单篇文件: {single_path}")
            with single_path.open("r", encoding="utf-8") as f:
                paper = validate_paper(json.load(f), single_path.name)
            short_name = sanitize_filename(str(paper.get("short_title") or single_path.stem))
            out_path = Path.cwd() / "output_html" / f"{short_name}.html"
            inject_and_write(args.template, [paper], out_path)
            print(f"[成功] 已导出单篇精读网页: {out_path.resolve()}")
        else:
            papers = load_library_papers(args.library_dir)
            if not papers:
                print("[提示] library/ 目录当前为空，自动注入 1 篇纯虚构演示样板（含滑块模拟器与 3D 曲面图）。")
                papers = [build_demo_paper()]
            out_path = inject_and_write(args.template, papers, args.output)
            print(f"[成功] 已将 {len(papers)} 篇论文打包为学术书架入口: {out_path.resolve()}")

        if not args.no_open:
            file_url = out_path.resolve().as_uri()
            if webbrowser.open(file_url):
                print(f"[预览] 已在默认浏览器中打开: {file_url}")
            else:
                print(f"[提示] 请手动在浏览器打开: {file_url}")
        return 0
    except Exception as exc:
        print(f"[错误] 构建失败: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
