---
title: "Pattern: Multi-Subagent Map-Reduce Compilation (Google Antigravity Orchestrator Mode)"
type: pattern
description: "基于 Google Antigravity Orchestrator 模式（Plan/Execute 双模型调度）实现多路只读 Distiller 并行蒸馏（Map）与单写者入库校验（Reduce）的批量知识编译工程实践。"
created: "2026-12-17"
updated: "2026-12-17"
tags:
  - tool/knowledge-compiler
  - pattern/operations
  - depth/l2-operations
  - diataxis/howto
status: stable
sources:
  - id: kc-agents-rule
    resource: "/raw/kc-rules-AGENTS.md"
  - id: kc-stability
    resource: "/raw/kc-STABILITY.md"
  - id: skill-ingest
    resource: "/raw/kc-skill-ingest.md"
  - id: vault-gemini
    resource: "/GEMINI.md"
generated: { by: "knowledge-compiler/antigravity", at: "2026-12-17T05:05:00Z" }
aliases:
  - "Google Antigravity Orchestrator Mode"
  - "Antigravity Orchestrator Map-Reduce Compilation"
  - "Map-Reduce Knowledge Compilation"
  - "Read-Only Distiller + Single Writer"
x-kc-complements:
  - "/wiki/concepts/four-layer-okf-vault-architecture.md"
  - "/wiki/patterns/gemini-protocol-overwrite-and-guardrails.md"
  - "/wiki/patterns/cli-permission-boundaries-and-params.md"
  - "/wiki/patterns/orchestrator-session-distillation-workflow.md"
---

# 🛠️ Pattern: Multi-Subagent Map-Reduce Compilation (Google Antigravity Orchestrator Mode)

## TL;DR
- **核心拓扑（Google Antigravity Orchestrator 模式 × Map-Reduce：多只读读者 + 单统一写者）**：在 **Google Antigravity Orchestrator 模式**下批量精编译多篇超长一手文档（实证基线：公开开源 CLI 文档语料单批 5 篇大型技术指南，共 `5,689` 行 / ~474 KB Markdown 原文，单篇 `462–2,170` 行）时，由处于执行阶段的 Orchestrator 主 Agent 经轻量 `invoke_subagent` 并行扇出只读 `research` 子代理（Distiller）分块消化原文并回传结构化蒸馏稿，再由单个主 Agent 统一按 `GEMINI.md` 落盘、补互链与跑三重门禁——无需切换至多写者共享工作区的 `/swarm` 协作模式。[^kc-agents-rule][^vault-gemini]
- **Orchestrator 双模型调度与 `Model: inherit` 继承语义**：**Google Antigravity Orchestrator 模式**原生按阶段在两个模型间交棒——规划期（Plan Model，强推理 High / H 档）负责盘点清单、边界审计与验收设计；执行期（Execute Model，轻快高吞吐 High / H 档）负责下载锁清单、扇出 Distiller 与落盘。子代理默认 `Model: inherit`，因此**在规划期发起的跨文档审计子代理（Auditor）继承强推理规划模型，在执行期发起的批量蒸馏子代理（Distiller）继承高吞吐执行模型**。
- **实测上下文隔离与轮次收益**：在 5 篇 ~474 KB 开源文档语料实测中，5 路只读 Distiller 将每路 `38k–92k` 输入 Token 与 `10k–22k` 输出 Token 隔离在独立上下文窗口内，每路仅 `3–4` 轮即完成全量读取与无损回传（对照：规划期跨库深度 Auditor 每路需 `7–9` 轮），避免主对话过早压缩或触发 Lost-in-the-Middle 漏条款。
- **单写者消除并发漂移**：严禁多个子代理并发改写 `wiki/`、`index.md`、`README.md` 或 `log.md`，确保 OKF v0.3 frontmatter、`x-kc-*` 认知边、双向互链与净室脱敏口径 100% 一致。[^kc-stability][^vault-gemini]

---

## 适用场景
- 在 **Google Antigravity Orchestrator 模式**下执行单次 `/ingest` 批量纳管 `>= 3` 篇大型一手文档（单篇超过 `400` 行或批总量超过 `150 KB`），若全部塞入主会话窗口会导致上下文饱和、遗漏尾部错误码/参数表，或频繁触发上下文摘要压缩。[^skill-ingest]
- 团队希望直接复用 **Google Antigravity Orchestrator 模式**的两阶段交棒机制，在同一任务内兼顾**“强推理深度审计跨文档矛盾（Plan 期 Auditor）”**与**“高吞吐并行无损蒸馏单篇长文（Execute 期 Distiller）”**，在不破坏格式一致性的前提下控制推理成本与延迟。

---

## 症状/参数速查矩阵

### 1. Google Antigravity Orchestrator Map-Reduce 编译拓扑图（Mermaid）

```mermaid
flowchart LR
    P["1. Antigravity Orchestrator · Plan Model (H 档规划)<br/>锁定输入范围与门禁验收标准 → exit_plan_mode 交棒"] --> E1["2. Antigravity Orchestrator · Execute Model (H 档扇出)<br/>下载 raw/ + 锁 SHA-256 + 一次性并发 invoke_subagent 拉起 N 路 Distiller"]
    E1 -->|"Model: inherit (只读沙箱)"| D1["Distiller #1..#N<br/>分段 read_file → send_message 回传结构化蒸馏稿"]
    D1 --> E2["3. Antigravity Orchestrator · Execute Model (单写者 Reduce)<br/>统一写 wiki/sources/* → 补互链/index/README/log → 跑三重 CI 门禁 & BM25"]
```

### 2. Google Antigravity Orchestrator 模式（Plan/Execute 双模型）角色、思考档位（HML）与实测对照

> 下表统计基于 **Google Antigravity Orchestrator 模式**编译公开开源 CLI 文档语料的实测记录（5 篇大型指南批编译：`462` / `675` / `848` / `1,534` / `2,170` 行，合计 `5,689` 行、~474 KB；以及 3 路跨文档漏项对照审计，单篇 `558–1,336` 行）：

| 角色（Antigravity Orchestrator） | 所属阶段 / 权限边界 | 模型类别（供应商中立标识） | HML 思考档位 | 实测轮次与 Token 规模（每路） | 核心职责 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **规划阶段主 Agent** | Plan Mode（只读探查 + 制定执行计划） | 强推理规划模型（Plan Model） | **High (`H`)** | — | 盘点待纳管清单、设定分块范围、定义验收与 Re-plan 红线 |
| **执行阶段主 Agent** | Execute Mode（全量读写 + 命令 + 唯一写者） | 轻快高吞吐执行模型（Execute Model） | **High (`H`)** | — | 下载原件并锁清单、并发扇出 Distiller、集中落盘 `wiki/`、更新索引与运行三重门禁 |
| **执行期并行 Distiller（5 路）** | `research` 只读子代理（由 Execute 期发起，无写工具、无外网） | `Model: inherit` → 继承高吞吐执行模型 | **High (`H`)** | `3–4` 轮；输入 `38k–92k` / 缓存 `32k–142k` / 输出 `10k–22k`；工具为 `read_file`×1–6 + `send_message`×1 | 按行号区间通读单篇超长原文，回传无损结构化蒸馏稿 |
| **规划期并行 Auditor（对照，3 路）** | `research` 只读子代理（由 Plan 期发起，无写工具、无外网） | `Model: inherit` → 继承强推理规划模型 | **High (`H`)** | `7–9` 轮；输入 `87k–98k` / 缓存 `295k–508k` / 输出 `15k–23k` | 全文逐行比对既有 `wiki/` 笔记，输出漏项与漂移审计清单 |

### 3. 批量编译常见反模式与调优矩阵

| 反模式 / 故障症状 | 根因 | 标准调优 / 处置方式 |
| :--- | :--- | :--- |
| **主会话直接通读 5 篇长文后遗漏尾部条款** | 单窗口接近上限引发上下文摘要压缩与 Lost-in-the-Middle | 改由单回合并行启动 `N` 路只读 `research` Distiller，把原文消化隔离在子上下文中 |
| **多写者子代理同时修改 `index.md` / `log.md`** | 并发写文件覆盖彼此改动，且 `x-kc-*` 互链与 `GEMINI.md` 格式口径不一致 | 坚持**只读 Distiller + 主 Agent 单写者 Reduce**，仅通过 `send_message` 汇交文本 |
| **Plan 期误派发机械蒸馏任务** | `Model: inherit` 让单文档摘要也消耗高阶规划模型与更多往返轮次 | 仅把跨文档审计（Auditor）放在 Plan 期；纯单文档机械蒸馏统一放到 Execute 期发起 |
| **超 800 行原件后半段被截断漏读** | 未在 Prompt 中指定分段读取区间，子代理只读前部片段即结束 | 在 Prompt 中为大文件显式切分不重叠行号块（如 `1-550`、`551-1100`…）并要求读至末行 |
| **Reduce 阶段二次返工补读原文** | 各路 Distiller 返回格式自由散漫，缺少统一 Schema/边界提取要求 | 所有 Distiller 复用统一回传契约（章节行号目录、完整字段表、边界/错误码、潜在冲突） |

---

## 预防不变量
1. **单写者不变量（Single-Writer Vault Mutation）**：`research` Distiller 永远处于只读沙箱，仅通过 `send_message` 向主 Agent 返回蒸馏成果；所有 `wiki/`、`index.md`、`wiki/index.md`、`README.md` 与 `log.md` 的创建及互链编辑由主执行 Agent 集中执行，且新笔记统一省略 `verified:`。[^vault-gemini]
2. **显式行号分块不变量**：凡超过单次 `read_file` 上限（如 `> 400–800` 行）的原件，必须在扇出 Prompt 中显式分配不重叠的行号区间（例如 `1-520`、`521-1040`、`1041-1534`），强制通读至最后一行，杜绝跳过尾部附录或错误码矩阵。
3. **统一蒸馏契约不变量**：同一批次的所有 Distiller 必须遵循完全一致的结构化回传模板——① 章节行号目录、② 完整配置/YAML Schema/CLI 与环境变量清单、③ 关键边界条件/默认值与错误码、④ 与既有知识节点的潜在矛盾或互补线索。
4. **阶段感知的模型继承不变量（Orchestrator Phase-Aware Inheritance）**：依托 **Google Antigravity Orchestrator 模式**的 Plan/Execute 阶段边界，保持子代理默认 `Model: inherit`（除非人工明确指定其他档位）：将需要跨多笔记深推理的漏项审计（Auditor）留在 Plan 阶段发起，将单篇长文无损蒸馏（Distiller）放到 Execute 阶段发起，自然实现计算分层。
5. **后置三重门禁与 BM25 验真不变量**：单写者 Reduce 全部落盘并刷完双向互链后，必须连续通过 `vault_lint.py --strict`（含零 Synthesis Drift）、上游 OKF `validate.py` 与 `sanitize_check.py --strict`（零 DLP/路径泄露），并用 `vault_query.py` 抽检典型长尾术语确保新摘要排名 `#1`。[^kc-stability]

---

[^kc-agents-rule]: `raw/kc-rules-AGENTS.md`（Knowledge Compiler 核心操作与目录规范）。
[^kc-stability]: `raw/kc-STABILITY.md` §2–§3（OKF v0.3 冻结契约与三重校验脚本边界）。
[^skill-ingest]: `raw/kc-skill-ingest.md`（批量原件入库与摘要提取约定）。
[^vault-gemini]: `GEMINI.md`（OKF v0.3 元数据、单写者互链、信任层与净室规范）。

## 关联知识节点
- 概念：[4-Layer OKF v0.3 Vault Architecture](../concepts/four-layer-okf-vault-architecture.md) · [Stateless BM25 & Federated Sharing](../concepts/stateless-bm25-and-federated-sharing.md)
- 模式：[Preventing GEMINI.md Overwrite & Drift](gemini-protocol-overwrite-and-guardrails.md) · [CLI Permission Boundaries & Parameters](cli-permission-boundaries-and-params.md) · [Orchestrator-Driven Session Distillation & Clean-Room Publishing](orchestrator-session-distillation-workflow.md)
- 综合：[KC Self-Hosting Architecture Synthesis & Open Theses Audit](../synthesis/kc-self-hosting-architecture-synthesis.md)
