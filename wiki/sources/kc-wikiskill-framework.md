---
title: "WikiSkill Framework Specification Digest"
type: source-summary
description: "Google Research & Virginia Tech 论文 WikiSkill (arXiv:2608.27454) 规范摘要：三层关注点分离、4 阶段闭环进化与非对称回滚不变量。"
created: "2026-12-08"
updated: "2026-12-08"
tags:
  - tool/knowledge-compiler
  - wikiskill
  - depth/l3-principles
  - diataxis/reference
status: stable
source_sha256: "653de10d08c7b636941742bd37a07cd0fdcbd77bd19c8cb9a169166b02197b80"
sources:
  - id: wikiskill-doc
    resource: "/raw/kc-wikiskill-framework.md"
    title: "WikiSkill Framework Specification (arXiv:2608.27454)"
generated: { by: "knowledge-compiler/antigravity", at: "2026-12-08T12:52:00Z" }
---

# 📥 WikiSkill Framework Specification Digest

## TL;DR
- 落地论文 *WikiSkill: Compiling Agent Experience into Persistent Knowledge for Skill Evolution*（Tang et al., 2026, `arXiv:2608.27454`），在 KC `v1.1.0` 升级为 Stable。[^wikiskill-doc]
- 解决传统自进化方法（EvoSkill / Trace2Skill）把原始轨迹、诊断知识、可执行技能混为一谈导致的上下文膨胀与循环试错。
- 强制三层分离：Layer 1 原始轨迹（`raw/` + `error_traces.jsonl`）↔ Layer 2 持久诊断图谱（`wiki/patterns/` + `wiki/skill-impact.md`）↔ Layer 3 可执行指令（`skills/*/SKILL.md`）。
- 核心铁律：**非对称回滚（Asymmetric Rollback）**——验证失败（`R_val <= R_best`）时回滚 `SKILL.md`，但 **Wiki 账本 `wiki/skill-impact.md` 永不回滚**。

## 核心条款与要点

1. **4 步闭环进化**：`PostToolUse` 钩子被动采集报错 → `analyze_trace.py` 诊断聚类至 `wiki/patterns/` → ReAct 提案者读 `SKILL.md` + `patterns/` + `skill-impact.md` 生成原子 Diff → 离线确定性验证门控（`R_val > R_best` 保留，否则非对称回滚）。[^wikiskill-doc]
2. **失败模式隔离**：推演验证期，推理智能体 `M_I` 被隔离、不得直读 `wiki/patterns/`，避免绕过缺陷指令掩盖真实 Bug。[^wikiskill-doc]
3. **人工审批红线**：任何脚本或钩子均禁止未经人工审阅自动改写 `SKILL.md` / `AGENTS.md` / `GEMINI.md`。

[^wikiskill-doc]: WikiSkill Framework Specification (`raw/kc-wikiskill-framework.md`).

## 关联知识节点
- 实体：[Knowledge Compiler](../entities/knowledge-compiler.md)
- 概念：[WikiSkill Asymmetric Rollback](../concepts/wikiskill-asymmetric-rollback.md)
- 综合：[KC Self-Hosting Architecture Synthesis](../synthesis/kc-self-hosting-architecture-synthesis.md)
