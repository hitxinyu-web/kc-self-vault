---
title: "Pattern: Orchestrator-Driven Session Distillation & Clean-Room Publishing (Google Antigravity Orchestrator Mode)"
type: pattern
description: "基于 Google Antigravity Orchestrator 模式执行 /distill-session 会话蒸馏的端到端工程实践：日志取证、信任层爆炸半径控伤、净室脱敏前置、零子代理快通道落盘与白名单精确发布。"
created: "2026-12-17"
updated: "2026-12-17"
tags:
  - tool/knowledge-compiler
  - pattern/operations
  - depth/l2-operations
  - diataxis/howto
status: stable
sources:
  - id: skill-distill
    resource: "/raw/kc-skill-distill-session.md"
  - id: kc-agents-rule
    resource: "/raw/kc-rules-AGENTS.md"
  - id: kc-stability
    resource: "/raw/kc-STABILITY.md"
  - id: vault-gemini
    resource: "/GEMINI.md"
generated: { by: "knowledge-compiler/antigravity", at: "2026-12-17T05:05:00Z" }
aliases:
  - "Google Antigravity Orchestrator Session Distillation"
  - "Clean-Room /distill-session Workflow"
  - "Trust-Tier Blast-Radius Control"
x-kc-complements:
  - "/wiki/patterns/multi-subagent-map-reduce-compilation.md"
  - "/wiki/patterns/gemini-protocol-overwrite-and-guardrails.md"
  - "/wiki/concepts/monotonic-trust-and-lifecycle.md"
---

# 🛠️ Pattern: Orchestrator-Driven Session Distillation & Clean-Room Publishing (Google Antigravity Orchestrator Mode)

## TL;DR
- **与批量 `/ingest` 的结构分化（零子代理直接编排）**：不同于动辄数百 KB 外部原件的 Map-Reduce 扇出（需多路 Distiller 隔离上下文），`/distill-session` 面向会话内部已收敛的工程事证与单篇目标模式；在 **Google Antigravity Orchestrator 模式**下无需启动子代理（`0` 次 `invoke_subagent`），直接发挥 **Plan Model（只读取证与防雷规划）→ Execute Model（高吞吐确定性落盘与五道门禁）** 两阶段协同。[^skill-distill][^kc-agents-rule]
- **Plan 期四项前置防雷**：① 用只读脚本从本地会话转录日志确定性提取真实轮次、Token 与工具链（拒绝凭摘要印象编造）；② 通读目标 Vault 控制面（`GEMINI.md` / `index.md` / `ci.yml`）与同类型样板；③ **信任层爆炸半径审计**——优先把双向互链挂到未人审姐妹节点，保住既有 `human-reviewed` 资产不被误降级；④ 把净室脱敏黑名单与正则断言直接写进交棒计划。[^vault-gemini]
- **Execute 期一次性集中落盘与 5 道校验**：首轮实测 Plan 阶段 `5` 轮只读探查（输入 ~`33k`、缓存 ~`791k`、输出 ~`10k` Token）交棒后，Execute 阶段仅用 `5` 轮一次性完成 `write_file`×1 + `edit_file`×6 + 5 道自动验真（`vault_lint --strict` / 上游 `validate.py` / `sanitize_check --strict` / `GEMINI.md` 锚点 + 净室正则零命中 / `vault_query` BM25 首位召回），`0` 次返工。[^kc-stability]
- **轻量二次精修与显式白名单发布**：人类提出术语/标题修正或确认提交时，Orchestrator 的 Plan Model 跳过冗余探查（`1` 轮直出微调或白名单提交计划），Execute Model 按显式文件路径执行 `git add`（避开未追踪的 `.obsidian/` 等本地状态目录），实现干净发布。

---

## 适用场景
- 刚完成一轮复杂架构实践、排坑复盘或跨模型协作，需要通过 `/distill-session` 将会话经验直接沉淀为公开净室 OKF v0.3 知识卷中的单篇 `pattern` 或 `concept` 节点。[^skill-distill]
- 目标知识卷已经包含一批 `human-reviewed` 节点、严格 CI 净室门禁以及本地未追踪的 IDE/Obsidian 配置目录，要求整个蒸馏与发布闭环做到**“零误伤信任层、零敏感词泄露、零脏文件入库”**。

---

## 症状/参数速查矩阵

### 1. Google Antigravity Orchestrator 会话蒸馏四阶段流程（Mermaid）

```mermaid
flowchart LR
    S0["Stage 0: 日志确定性取证<br/>Plan Model (H 档) 解析转录日志实测数据"] --> S1["Stage 1: 控制面 + 信任层爆炸半径 + 净室规划<br/>Plan Model (H 档) → exit_plan_mode 交棒"]
    S1 --> S2["Stage 2: 集中落盘 + 五道门禁 + BM25 验真<br/>Execute Model (H 档) 0 子代理一次过检"]
    S2 --> S3["Stage 3: 1 轮轻量精修与显式白名单发布<br/>Plan 1 轮直交 → Execute 3–4 轮精确 git add/push"]
```

### 2. `/distill-session`（零子代理 Orchestrator）vs. 批量 `/ingest`（Map-Reduce Distiller）实测对照

| 对比维度 | `/distill-session`（Orchestrator 零子代理直编排） | 批量 `/ingest`（Orchestrator + 并行 Map-Reduce Distiller） |
| :--- | :--- | :--- |
| **输入形态** | 会话内部已收敛的决策、实证指标与单篇模式 | 多篇超长外部原件（例如单批 5 篇共 `5,689` 行 / ~474 KB） |
| **是否调用 `invoke_subagent`** | **0 次**（由主 Agent 直接承接，避免无谓通信开销） | **N 路并行**（只读 `research` Distiller 分块消化原文） |
| **Plan Model 实测角色与轮次** | **H 档强推理**：首轮 `5` 轮日志取证 + 控制面通读 + 防雷计划；后续微调/提交仅 `1` 轮直交 | **H 档强推理**：`2–3` 轮盘点原件清单与验收标准（可选在 Plan 期扇出 Auditor） |
| **Execute Model 实测角色与轮次** | **H 档高吞吐**：首轮 `5` 轮完成全量写盘、互链、五道门禁与 BM25 验真；微调/发布 `3–4` 轮 | **H 档高吞吐**：下载锁清单 + 并发扇出 Distiller + 单写者 Reduce 落盘与门禁 |
| **核心风险控制焦点** | 信任层爆炸半径（保住 `human-reviewed`）、净室脱敏双检、`.obsidian/` 防误提交 | 主会话上下文溢出、Lost-in-the-Middle 漏条款、多写者并发改写冲突 |

### 3. 会话蒸馏典型故障与防雷参数矩阵

| 故障症状 / 风险 | 根因 | Orchestrator 防雷处置 |
| :--- | :--- | :--- |
| **凭对话印象写轮次或 Token 数导致失真** | 长对话经历压缩摘要后只剩概数，缺少精确原始记录 | Stage 0 在 Plan 期运行只读脚本解析本地会话转录日志，用实测数值写进计划再交棒 |
| **误将内部模型代号、本机路径或会话 UUID 写入开源库** | Plan 期回顾真实运行日志时携带了本地环境变量、代号或标识 | Plan 期制定供应商中立替代词表（如 `Plan Model` / `Execute Model`），Execute 期追加**会话级自定义净室正则断言**（要求命中 `[]`） |
| **补双向互链时顺手改坏 3–4 篇已人审笔记** | `GEMINI.md` 要求互链，盲目编辑既有 `human-reviewed` 笔记会刷新 `generated.at` 触发降级 | Stage 1 提前检查候选目标 `verified:` 状态；优先挂接到**未人审姐妹节点**，顶层 `synthesis` 仅在防漂移必需时更新（不伪造 `verified:`）[^vault-gemini] |
| **更新姐妹节点后忘记刷新顶层综合触发 `Synthesis Drift`** | `vault_lint.py --strict` 校验 `synthesis` 日期早于其引用节点 | Stage 2 同步更新 `wiki/synthesis/` 的计数、`updated` 与 `generated.at`，保持 0 Drift |
| **用 `git add -A` 把 `.obsidian/` 或本地草稿误推进仓库** | 工作区存在未追踪的编辑器配置目录，全量暂存一并纳入提交 | Plan 阶段显式列出待提交 Markdown 文件白名单，Execute 阶段逐文件 `git add` |

---

## 预防不变量
1. **先取证后蒸馏不变量（Transcript-First Grounding）**：凡涉及轮次、Token、工具调用序列或耗时等定量事实，必须在 Stage 0 用只读脚本核对本地会话日志，严禁根据摘要记忆推算。
2. **信任层最小爆炸半径不变量（Trust-Tier Blast-Radius Minimization）**：编织双向互链前必须先检查目标节点的 `verified:` 字段；优先将互链挂载到未人审姐妹节点，最大限度保留既有 `human-reviewed` 资产；必须更新综合页以消除 Synthesis Drift 时，严禁篡改或伪造其 `verified:` 时间戳。[^vault-gemini]
3. **净室正则双检不变量（Dual Clean-Room Gate）**：在运行仓库标准 `sanitize_check.py --strict` 之外，针对出自本地会话的蒸馏结果必须追加一轮会话级自定义正则扫描（覆盖内部模型代号、本机目录片段、会话 UUID 与个人账号标识），双门禁零命中才算过检。[^kc-stability]
4. **跟进微调零冗余探查不变量（Fast-Path Follow-Up Handoff）**：用户发出标题调整、措辞补充或提交推送等紧邻跟进指令时，Plan Model 应直接复用上一轮上下文认知，以 `1` 轮 `exit_plan_mode` 快速交棒给 Execute Model，避免重复读库消耗高阶推理预算。
5. **显式白名单提交不变量（Explicit-Path Git Staging）**：蒸馏完成后默认保留在工作区供人工审阅；获准提交推送时，先 `git status --short` 核验变更集合，再以显式路径清单执行 `git add`，彻底隔绝 `.obsidian/` 等本地工作区状态目录。

---

[^skill-distill]: `raw/kc-skill-distill-session.md`（`/distill-session` 五阶段会话蒸馏与信任层隔离约定）。
[^kc-agents-rule]: `raw/kc-rules-AGENTS.md`（Knowledge Compiler 核心操作路由与隐私边界）。
[^kc-stability]: `raw/kc-STABILITY.md` §2–§3（OKF v0.3 冻结契约与三重校验门禁）。
[^vault-gemini]: `GEMINI.md`（OKF v0.3 元数据、单调信任 §5.3、双向互链与净室规范）。

## 关联知识节点
- 姐妹模式：[Multi-Subagent Map-Reduce Compilation (Google Antigravity Orchestrator Mode)](multi-subagent-map-reduce-compilation.md) · [Preventing GEMINI.md Overwrite & Drift](gemini-protocol-overwrite-and-guardrails.md)
- 核心概念：[Monotonic Trust, Actors & Fail-Closed Lifecycle (OKF v0.3)](../concepts/monotonic-trust-and-lifecycle.md) · [4-Layer OKF v0.3 Vault Architecture](../concepts/four-layer-okf-vault-architecture.md)
- 顶层综合：[KC Self-Hosting Architecture Synthesis & Open Theses Audit](../synthesis/kc-self-hosting-architecture-synthesis.md)
