---
title: "WikiSkill Asymmetric Rollback & Skill Evolution"
type: concept
description: "基于 WikiSkill 论文 (arXiv:2608.27454) 的三层解耦技能进化闭环：非对称回滚不变量（永不回滚 skill-impact.md）、失败模式隔离与人工审批红线。"
created: "2026-12-08"
updated: "2026-12-08"
tags:
  - tool/knowledge-compiler
  - wikiskill
  - depth/l3-principles
  - diataxis/explanation
status: stable
sources:
  - id: wikiskill-doc
    resource: "/raw/kc-wikiskill-framework.md"
  - id: kc-stability
    resource: "/raw/kc-STABILITY.md"
generated: { by: "knowledge-compiler/antigravity", at: "2026-12-08T12:53:00Z" }
x-kc-complements:
  - "/wiki/concepts/tri-state-fact-correction-sweep.md"
  - "/wiki/patterns/cli-permission-boundaries-and-params.md"
---

# 💡 WikiSkill Asymmetric Rollback & Skill Evolution

## TL;DR
- 将原始轨迹（`error_traces.jsonl`）、持久诊断知识与负向账本（`wiki/patterns/` + `wiki/skill-impact.md`）、可执行技能（`skills/*/SKILL.md`）三层严格解耦。[^wikiskill-doc]
- **非对称回滚不变量**：候选补丁在离线验证集上未提升得分（`R_val <= R_best`）时，可执行 `SKILL.md` 立即回滚，但 **`wiki/skill-impact.md` 永不回滚**——永久记录被拒补丁与根因，杜绝循环试错。[^wikiskill-doc]
- **失败模式隔离**：推演验证期，推理智能体 `M_I` 被严禁直读 `wiki/patterns/`，防止绕过缺陷指令掩盖真实 Bug。[^wikiskill-doc]
- **人工审批红线**：`vault-analyze-trace`、`vault-wikiskill-eval` 与任何钩子均禁止未经人工审阅自动改写 `SKILL.md` / `AGENTS.md` / `GEMINI.md`。[^kc-stability]

## 第一性原理与定义
传统 `git reset` 式全量回滚会让 Agent“失忆”，下次再次提出一模一样的坏补丁。把**可回滚的执行规则**与**只追加的负向知识账本**物理分离，才能实现“不失忆的进化”。

## 核心机制

```mermaid
flowchart LR
    T["Layer 1: 报错轨迹<br/>error_traces.jsonl (0600 仓外)"] --> M["Wiki Maintainer<br/>analyze_trace.py"]
    M --> P["Layer 2: 诊断模式<br/>wiki/patterns/"]
    P & L["wiki/skill-impact.md<br/>负向知识账本"] --> Pr["Skill Proposer<br/>生成候选 Diff"]
    Pr --> G{"离线验证门控<br/>R_val > R_best ?"}
    G -->|"Yes (人工审批)"| S["Layer 3: 更新 SKILL.md"]
    G -->|"No (非对称回滚)"| R["回滚 SKILL.md"]
    G -->|"永远追加 · 永不回滚"| L
```

## 实操约束与反例
- **反例**：切勿在验证失败后把 `wiki/skill-impact.md` 一起 `git checkout` 回滚；也切勿把报错轨迹日志文件放进 `$VAULT/` 内污染纯 Markdown 知识库（必须放 `$XDG_STATE_HOME/knowledge-compiler/logs/`，`0600` 权限）。

[^wikiskill-doc]: `raw/kc-wikiskill-framework.md`.
[^kc-stability]: `raw/kc-STABILITY.md` §5.

## 关联知识节点
- 源摘要：[WikiSkill Framework Specification Digest](../sources/kc-wikiskill-framework.md)
- 实体：[Knowledge Compiler](../entities/knowledge-compiler.md)
- 综合：[KC Self-Hosting Architecture Synthesis](../synthesis/kc-self-hosting-architecture-synthesis.md)
