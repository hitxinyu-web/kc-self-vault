---
title: "KC Self-Hosting Architecture Synthesis & Open Theses Audit"
type: synthesis
description: "Google Knowledge Compiler (v1.4.6) × OKF v0.3 自举知识卷顶层综合：双消费面架构全景、上游规范漂移审计，以及对 purpose.md 三条 Open Theses 的实证回应。"
created: "2026-12-08"
updated: "2026-12-24"
tags:
  - tool/knowledge-compiler
  - standard/okf
  - depth/l3-principles
  - diataxis/explanation
status: stable
sources:
  - id: okf-spec
    resource: "/raw/okf-v0.3-SPEC.md"
  - id: kc-readme
    resource: "/raw/kc-README.md"
  - id: kc-stability
    resource: "/raw/kc-STABILITY.md"
  - id: wikiskill-doc
    resource: "/raw/kc-wikiskill-framework.md"
  - id: kc-benchmarks
    resource: "/raw/kc-benchmarks.md"
  - id: kc-cloudrun-mcp
    resource: "/raw/kc-cloudrun-mcp-README.md"
generated: { by: "knowledge-compiler/antigravity", at: "2026-12-24T04:05:00Z" }
x-kc-corroborates:
  - "/wiki/concepts/four-layer-okf-vault-architecture.md"
  - "/wiki/concepts/monotonic-trust-and-lifecycle.md"
  - "/wiki/concepts/tri-state-fact-correction-sweep.md"
  - "/wiki/concepts/wikiskill-asymmetric-rollback.md"
x-kc-complements:
  - "/wiki/patterns/kc-toolchain-dependencies-and-limits.md"
verified:
  - by: "human:author"
    at: "2026-12-24T04:11:09Z"
---

# 🔬 KC Self-Hosting Architecture Synthesis & Open Theses Audit

## TL;DR
- 本综合完成 **Google Knowledge Compiler (`v1.4.6`) 自举编译（Self-Hosting）** 的顶层闭环：用 13 份精选公开一手源编译出 20 篇互链 OKF v0.3 节点（加 1 份技能演进账本），点亮 `extends`、`complements`、`corroborates`、`contradicts` 4 类机读认识论边。
- **双消费面统一设计**：底层单一权威 `wiki/` 图谱叠加 `depth/l1|l2|l3` × `diataxis/*` 双标签，顶部 `README.md` 服务人类 L1→L2→L3 渐进学习，`index.md` + `purpose.md` 服务 Agent 渐进披露与 BM25（`--expand-hops 1`）检索，零正文重复。
- **真实上游漂移捕获**：跨越 `v1.3.2 → v1.4.6`，上游 `v1.4.4–v1.4.6` 已将 `vault-correct`/`distill-session` 与全部 `log.md` §9 对齐至 `OKF v0.3`，但通过 `x-kc-contradicts` 仍持续暴露 `skills/ingest/SKILL.md`（及 `vault-query/SKILL.md`）保留 `OKF v0.2` 且 `ingest/SKILL.md` 0 处提及 `x-kc-*`。
- **净室开源联邦就绪**：本卷零公司私密信息、零本机路径，可直接作为下游私有业务卷的 `--patterns-path` 参与无状态 `--federated` BM25 检索，且上游 `v1.4.6` 覆盖 9 大 Coding Agents、集中保护 OKF 保留文件（`index.md`/`log.md`）、保持零默认自动拉起 MCP 服务器（`stdio` / Cloud Run 均为可选 Opt-In）与 3-OS CI。

## 全景架构图（Mermaid）

```mermaid
flowchart TB
    subgraph Dual["双消费面入口（单一权威，零重复）"]
        H["人类入口：README.md (L1→L2→L3 路线图)<br/>+ GitHub Pages 60 FPS 3D WebGL 图谱"]
        A["Agent 入口：index.md (~500 tokens)<br/>+ purpose.md (Layer 0) + vault-query (BM25)"]
    end

    subgraph Core["OKF v0.3 原子知识图谱 (wiki/)"]
        S["6 Sources (SHA-256 溯源)"]
        E["2 Entities (OKF ←extends─ KC)"]
        C["6 Concepts (4-Layer / Control Plane / Trust /<br/>Tri-State CAS / WikiSkill / BM25 & DLP)"]
        P["5 Patterns (CLI 权限与参数 / 依赖与 6 大局限 / GEMINI 护栏 / Orchestrator Map-Reduce 编译 / Orchestrator 会话蒸馏)"]
    end

    subgraph Gates["三重自动质检门禁 (CI)"]
        G1["vault_lint --strict"]
        G2["上游 OKF validate.py --strict"]
        G3["sanitize_check --strict (DLP)"]
    end

    H & A --> Core
    P -. "x-kc-contradicts (v0.2 vs v0.3 漂移)" .-> S
    Core --> Gates
```

## 跨域对照与漂移审计

| 审计维度 | 规范/基线声明 | 源码/实战实测 | 结论 |
| :--- | :--- | :--- | :--- |
| **OKF 版本一致性** | `STABILITY.md`（`v1.4.6`）& `init_vault.py` 声明 `OKF v0.3` + `x-kc-*` | `v1.4.4–v1.4.6` 已对齐 `vault-correct`/`distill-session` 与全部 `log.md` §9，但 `ingest/SKILL.md` 与 `vault-query/SKILL.md` 仍写 `OKF v0.2`，`ingest/SKILL.md` 仍 0 处提 `x-kc-*` | 上游漂移部分收敛，仍以 `x-kc-contradicts` 显式挂起 |
| **零依赖与零自动 MCP 宣称** | README 强调核心流零 `pip install`、零默认自动拉起 MCP | `pyyaml`/OOXML/BM25/WebGL/Mermaid/`stdio` MCP/Layer A `vault-eval` 为零外部依赖；**PDF 仍依赖 `pypdf>=7.2.0`/`pdftotext` 且无 OCR**；Cloud Run MCP 与异步 `compiler_worker` 严格 Opt-In | 需按格式区分纯 stdlib 与外部提取依赖，本地核心保持离线自治 |
| **CLI 路由边界** | 13 个冻结 CLI（`v1.4.3` 新增 `vault-eval`） | 10 个为人机双用、1 个为 CLI/CI 评测专用（`vault-eval`），唯独 `vault-hooks` 与 `kc-install-plugin` 为纯人工运维（0 Skill 路由） | 符合安全红线，禁止 Agent 私自装插件或开关钩子 |
| **图谱检索与技能行为基线** | `vault-eval`（`v1.4.3`）+ `make skill-eval`（`v1.4.5`） | `kc-graph-hybrid` 达 Recall@1 `96.8%`、Deprecation Win `100%`、Live Fact Recall `82.8%`；`make skill-eval` 8 契约 + 9 CLI 用例达 **`100.0%`**（SxS `82.4%` vs `76.5%`） | 实证编译图谱显著优于直搜，且 PR `#33` 只读预览门禁零回归 |

## 开放论题验证（对照 `purpose.md`）
- **Thesis 1（自举闭环有效性）**：✅ 已验证——20 篇结构化节点（均带顶部 3–5 条 TL;DR 与原文脚注）覆盖了全部核心机制与参数；上游 `vault-eval` 基准（详见 [KC Benchmarks Digest](../sources/kc-benchmarks.md)）进一步印证编译图谱 + `--expand-hops 1` 在 Fact Recall（`82.8%` vs. `54.3%` raw-only）与 Token 压缩（`95.2%–99.4%`）上的显著优势。
- **Thesis 2（上游漂移暴露）**：✅ 持续验证——跨越 `v1.3.2 → v1.4.6`，[KC Toolchain Dependencies & Limitations](../patterns/kc-toolchain-dependencies-and-limits.md) 如实追踪上游部分收敛并用 `x-kc-contradicts` 显式标记 `ingest/SKILL.md` 仍滞留 `OKF v0.2` / 0 命中 `x-kc-*`。
- **Thesis 3（跨卷联邦零基建复用）**：✅ 就绪——通过三重校验（`vault_lint --strict --strict-drift` + 上游 `validate.py` + `sanitize_check --strict`）后，即可作为任意下游卷的 `--patterns-path`。

## 关联知识节点
- 源摘要：[KC Benchmarks Digest (`vault-eval`)](../sources/kc-benchmarks.md) · [KC Cloud Run MCP Server Digest](../sources/kc-cloudrun-mcp.md)
- 实体：[Open Knowledge Format](../entities/open-knowledge-format.md) · [Knowledge Compiler](../entities/knowledge-compiler.md)
- 概念：[4-Layer OKF v0.3 Vault Architecture](../concepts/four-layer-okf-vault-architecture.md) · [Control Plane: AGENTS.md vs. GEMINI.md vs. purpose.md](../concepts/control-plane-agents-gemini-purpose.md) · [Monotonic Trust & Lifecycle](../concepts/monotonic-trust-and-lifecycle.md) · [Tri-State Fact Correction Sweep](../concepts/tri-state-fact-correction-sweep.md) · [WikiSkill Asymmetric Rollback](../concepts/wikiskill-asymmetric-rollback.md) · [Stateless BM25 & Federated Sharing](../concepts/stateless-bm25-and-federated-sharing.md)
- 模式：[CLI Permission Boundaries & Parameters](../patterns/cli-permission-boundaries-and-params.md) · [KC Toolchain Dependencies & Limitations](../patterns/kc-toolchain-dependencies-and-limits.md) · [Preventing GEMINI.md Overwrite & Drift](../patterns/gemini-protocol-overwrite-and-guardrails.md) · [Multi-Subagent Map-Reduce Compilation (Google Antigravity Orchestrator)](../patterns/multi-subagent-map-reduce-compilation.md) · [Orchestrator-Driven Session Distillation](../patterns/orchestrator-session-distillation-workflow.md)
