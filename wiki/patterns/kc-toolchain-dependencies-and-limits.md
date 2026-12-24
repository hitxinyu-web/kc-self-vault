---
title: "Pattern: KC Toolchain Dependencies, Limitations & Upstream Drift"
type: pattern
description: "Knowledge Compiler v1.4.6 真实依赖与降级矩阵（pypdf>=7.2.0 无标准库兜底 vs. 零依赖自研 BM25/WebGL/Mermaid/stdio MCP）、6 大能力局限，以及上游 SKILL.md v0.2 漂移矛盾记录。"
created: "2026-12-08"
updated: "2026-12-24"
tags:
  - tool/knowledge-compiler
  - pattern/troubleshooting
  - depth/l2-operations
  - diataxis/howto
status: stable
sources:
  - id: kc-pyproject
    resource: "/raw/kc-pyproject.toml"
  - id: skill-ingest
    resource: "/raw/kc-skill-ingest.md"
  - id: kc-stability
    resource: "/raw/kc-STABILITY.md"
generated: { by: "knowledge-compiler/antigravity", at: "2026-12-24T04:00:00Z" }
x-kc-contradicts:
  - "/wiki/sources/kc-core-skills-and-rules.md"
x-kc-complements:
  - "/wiki/patterns/cli-permission-boundaries-and-params.md"
verified:
  - by: "human:author"
    at: "2026-12-14T02:44:11Z"
---

# 🛠️ Pattern: KC Toolchain Dependencies, Limitations & Upstream Drift

## TL;DR
- **依赖真相**：`pyproject.toml` 声明唯一 core 依赖 `pyyaml>=6.0`（带纯 Python 兜底）+ 4 个可选提取库（`pypdf>=7.2.0,<8.0.0`（`#45` 修复 `CVE-2026-150312`） / `python-pptx` / `python-docx` / `openpyxl`）；`Okapi BM25`、3D WebGL、SVG Mermaid、本地 `stdio` MCP（`scripts/mcp_stdio.py`）与 Layer A `vault-eval` 均为**零第三方库自研**（Cloud Run 远端 MCP 与异步 `compiler_worker.py` 为严格可选独立部署）。[^kc-pyproject]
- **PDF 是唯一无纯 stdlib 兜底的格式**：3 级降级链为 `pypdf` → 系统 `pdftotext`（`poppler-utils`）→ Agent 原生 `read_file`；且 `extract_pdf()` **仅抽纯文本，不解包内嵌图片、无内置 OCR**，复杂图表/扫描件会丢失语义。[^skill-ingest]
- **显式矛盾（`x-kc-contradicts`，`v1.4.6` 部分收敛）**：`v1.4.4–v1.4.6` 上游已将 `vault-correct/SKILL.md` 与 `distill-session/SKILL.md` 升至 `OKF v0.3/v0.2` 并对齐全部技能的 OKF v0.3 §9 `log.md`，**但** `skills/ingest/SKILL.md`（与 `vault-query/SKILL.md`）正文/frontmatter 仍保留 `OKF v0.2`，且 `ingest/SKILL.md` 全文对 `x-kc-*` 仍为 **0 命中**[^skill-ingest]，因此 `x-kc-contradicts` 继续保持挂起（范围已收窄）。[^kc-stability]

## 适用场景
团队评估引入 KC 的真实工程边界、排查 PDF 抽图丢失、排查为何 Agent 编译未输出 `x-kc-*` 认识论边时按症状检索。

## 症状/参数速查矩阵

| 症状 / 局限 | 根因（源码实证） | 工程处置与补强 |
| :--- | :--- | :--- |
| PDF 编译后架构图/复杂表/扫描件丢失或空白 | `extract_pdf()` 仅调 `pypdf.extract_text()` 或 `pdftotext`，不解包图片、无 OCR | 短文档用多模态 Agent 原生读；论文/扫描件先经 MinerU / Docling / Marker 转高保真 `.md` sidecar 再入 `raw/` |
| `/ingest` 编译从未自动生成 `x-kc-*` 边 | 上游 `ingest/SKILL.md` 在 `v1.4.6` 仍滞留 `OKF v0.2`（0 处提 `x-kc-*`；虽已对齐 `log.md` §9），且非 Antigravity 宿主若漏拷根 `AGENTS.md` 会无法衔接 `vault/GEMINI.md` | 工作区根落位 `AGENTS.md` 串联 `vault/GEMINI.md`；在项目级 `ingest/SKILL.md` 显式升级 v0.3 与 5 类 `x-kc-*` 指令 |
| 抽象概念/同义词召回不足与纯词法拒答偏弱 | `vault-query` 为保零 `.sqlite` 污染采用纯词法内存 BM25，无向量语义检索；`v1.4.3` 实测纯词法域外拒答率仅 `20%` | 多跳/废弃/冲突查库开启 `--expand-hops 1`（Deprecation Win & Epistemic Discovery 升至 `100%`）；域外拒答依赖端到端 LLM（`100%`）；大规模语义召回可叠加仓外 XDG 混合索引 |
| `unverified` 笔记大量堆积 | OKF §5.3 单调信任铁律致 AI 编译远快于人工 `--approve-human` 复核 | 设人审红线，按优先级先审核心概念与 synthesis 页，挂周期例会清债 |
| 缺跨域多跳梦境与 Diff 审签舱 | `vault-graph` 为只读浏览，缺主动多跳碰撞与 Split Diff 审签工作台 | 结合人工定期复盘或外部审计工作台补齐 |
| 单次低频问答编译不划算（博尔赫斯地图陷阱） | 单文档一次性阅读做编译反而增加维护与上下文成本；老式 `.xls` 无 stdlib 兜底 | 仅对多文档跨会话复用、高频决策与团队共享模式启用 KC |

## 预防不变量
- 引入任何工具前核对 `pyproject.toml` 与实际 `import`，区分“零第三方自研模块”与“可选外部提取依赖”；
- 对上游文档与技能之间的版本漂移，用 `x-kc-contradicts` 显式挂起而非静默忽略。

[^kc-pyproject]: `raw/kc-pyproject.toml`.
[^skill-ingest]: `raw/kc-skill-ingest.md`.
[^kc-stability]: `raw/kc-STABILITY.md`.

## 关联知识节点
- 源摘要：[KC Core Skills & Workspace Rules Digest](../sources/kc-core-skills-and-rules.md) · [KC README, STABILITY & pyproject Digest](../sources/kc-readme-and-stability.md)
- 实体：[Knowledge Compiler](../entities/knowledge-compiler.md)
- 概念：[Control Plane: AGENTS.md vs. GEMINI.md vs. purpose.md](../concepts/control-plane-agents-gemini-purpose.md)
- 综合：[KC Self-Hosting Architecture Synthesis](../synthesis/kc-self-hosting-architecture-synthesis.md)
