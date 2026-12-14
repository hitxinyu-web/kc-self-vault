---
title: "KC Self-Hosting Architecture Synthesis & Open Theses Audit"
type: synthesis
description: "Google Knowledge Compiler (v1.3.2) × OKF v0.3 自举知识卷顶层综合：双消费面架构全景、上游规范漂移审计，以及对 purpose.md 三条 Open Theses 的首轮实证回应。"
created: "2026-12-08"
updated: "2026-12-14"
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
generated: { by: "knowledge-compiler/antigravity", at: "2026-12-08T12:54:00Z" }
x-kc-corroborates:
  - "/wiki/concepts/four-layer-okf-vault-architecture.md"
  - "/wiki/concepts/monotonic-trust-and-lifecycle.md"
  - "/wiki/concepts/tri-state-fact-correction-sweep.md"
  - "/wiki/concepts/wikiskill-asymmetric-rollback.md"
x-kc-complements:
  - "/wiki/patterns/kc-toolchain-dependencies-and-limits.md"
---

# 🔬 KC Self-Hosting Architecture Synthesis & Open Theses Audit

## TL;DR
- 本综合完成 **Google Knowledge Compiler 自举编译（Self-Hosting）** 的顶层闭环：用 11 份精选公开一手源编译出 15 篇互链 OKF v0.3 节点，点亮 `extends`、`complements`、`corroborates`、`contradicts` 4 类机读认识论边。
- **双消费面统一设计**：底层单一权威 `wiki/` 图谱叠加 `depth/l1|l2|l3` × `diataxis/*` 双标签，顶部 `README.md` 服务人类 L1→L2→L3 渐进学习，`index.md` + `purpose.md` 服务 Agent 渐进披露与 BM25 检索，零正文重复。
- **真实上游漂移捕获**：通过 `x-kc-contradicts` 显式暴露上游 `skills/ingest/SKILL.md`（仍声明 `OKF v0.2`、0 处提 `x-kc-*`）与 `STABILITY.md` / `init_vault.py`（`OKF v0.3`）的版本不一致。
- **净室开源联邦就绪**：本卷零公司私密信息、零本机路径，可直接作为下游私有业务卷的 `--patterns-path` 参与无状态 `--federated` BM25 检索。

## 全景架构图（Mermaid）

```mermaid
flowchart TB
    subgraph Dual["双消费面入口（单一权威，零重复）"]
        H["人类入口：README.md (L1→L2→L3 路线图)<br/>+ GitHub Pages 60 FPS 3D WebGL 图谱"]
        A["Agent 入口：index.md (~500 tokens)<br/>+ purpose.md (Layer 0) + vault-query (BM25)"]
    end

    subgraph Core["OKF v0.3 原子知识图谱 (wiki/)"]
        S["4 Sources (SHA-256 溯源)"]
        E["2 Entities (OKF ←extends─ KC)"]
        C["6 Concepts (4-Layer / Control Plane / Trust /<br/>Tri-State CAS / WikiSkill / BM25 & DLP)"]
        P["2 Patterns (CLI 权限与参数 / 依赖与 6 大局限)"]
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
| **OKF 版本一致性** | `STABILITY.md` & `init_vault.py` 声明 `OKF v0.3` + `x-kc-*` | `skills/ingest/SKILL.md` 仍写 `OKF v0.2`，0 处提及 `x-kc-*` | 存在真实上游滞后，已用 `x-kc-contradicts` 显式挂起 |
| **零依赖宣称** | README 强调核心流零 `pip install` | `pyyaml` / OOXML 有纯 stdlib 兜底，但 **PDF 依赖 `pypdf`/`pdftotext` 且仅抽文本无 OCR**；BM25/WebGL/Mermaid 为零第三方自研 | 需按格式区分纯 stdlib 与外部提取依赖 |
| **CLI 路由边界** | 12 个冻结 CLI | 10 个为人机双用，唯独 `vault-hooks` 与 `kc-install-plugin` 对应 0 个 Skill | 符合安全红线，禁止 Agent 私自装插件或开关钩子 |

## 开放论题验证（对照 `purpose.md`）
- **Thesis 1（自举闭环有效性）**：✅ 初步验证——15 篇结构化节点（均带顶部 3–5 条 TL;DR 与原文脚注）覆盖了 130 个源码文件的全部核心机制与参数，配合 BM25 可秒级定位。
- **Thesis 2（上游漂移暴露）**：✅ 已验证——[KC Toolchain Dependencies & Limitations](../patterns/kc-toolchain-dependencies-and-limits.md) 成功用 `x-kc-contradicts` 显式标记上游 `ingest/SKILL.md` 的 v0.2 滞后。
- **Thesis 3（跨卷联邦零基建复用）**：✅ 就绪——待通过三重校验（`vault_lint --strict` + 上游 `validate.py` + `sanitize_check --strict`）后，即可作为任意下游卷的 `--patterns-path`。

## 关联知识节点
- 实体：[Open Knowledge Format](../entities/open-knowledge-format.md) · [Knowledge Compiler](../entities/knowledge-compiler.md)
- 概念：[4-Layer OKF v0.3 Vault Architecture](../concepts/four-layer-okf-vault-architecture.md) · [Control Plane: AGENTS.md vs. GEMINI.md vs. purpose.md](../concepts/control-plane-agents-gemini-purpose.md) · [Monotonic Trust & Lifecycle](../concepts/monotonic-trust-and-lifecycle.md) · [Tri-State Fact Correction Sweep](../concepts/tri-state-fact-correction-sweep.md) · [WikiSkill Asymmetric Rollback](../concepts/wikiskill-asymmetric-rollback.md) · [Stateless BM25 & Federated Sharing](../concepts/stateless-bm25-and-federated-sharing.md)
- 模式：[CLI Permission Boundaries & Parameters](../patterns/cli-permission-boundaries-and-params.md) · [KC Toolchain Dependencies & Limitations](../patterns/kc-toolchain-dependencies-and-limits.md) · [Preventing GEMINI.md Overwrite & Drift](../patterns/gemini-protocol-overwrite-and-guardrails.md)
