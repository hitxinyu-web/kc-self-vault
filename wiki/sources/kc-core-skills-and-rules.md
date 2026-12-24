---
title: "KC Core Skills & Workspace Rules Digest"
type: source-summary
description: "上游 rules/AGENTS.md 与 5 个核心技能（ingest / vault-correct / vault-query / distill-session / vault-share）原文协议摘要，含上游 OKF v0.2 残留漂移实证。"
created: "2026-12-08"
updated: "2026-12-24"
tags:
  - tool/knowledge-compiler
  - depth/l2-operations
  - diataxis/reference
status: stable
source_sha256: "41d591072a7f1b87465571f99e472ccb8c9f450994c3832d7c4d024aef2364fc"
sources:
  - id: kc-agents-rule
    resource: "/raw/kc-rules-AGENTS.md"
    title: "Knowledge Compiler rules/AGENTS.md"
  - id: skill-ingest
    resource: "/raw/kc-skill-ingest.md"
    title: "ingest SKILL.md"
  - id: skill-correct
    resource: "/raw/kc-skill-vault-correct.md"
    title: "vault-correct SKILL.md"
  - id: skill-query
    resource: "/raw/kc-skill-vault-query.md"
    title: "vault-query SKILL.md"
  - id: skill-distill
    resource: "/raw/kc-skill-distill-session.md"
    title: "distill-session SKILL.md"
  - id: skill-share
    resource: "/raw/kc-skill-vault-share.md"
    title: "vault-share SKILL.md"
generated: { by: "knowledge-compiler/antigravity", at: "2026-12-24T04:00:00Z" }
verified:
  - by: "human:author"
    at: "2026-12-24T04:11:09Z"
---

# 📥 KC Core Skills & Workspace Rules Digest

## TL;DR
- `rules/AGENTS.md`（22 行）是工作区级“交通指挥官”：定义 vault 定位（`./vault`）、渐进披露先查 `index.md`、共享/私有边界与 9 个核心命令路由。[^kc-agents-rule]
- `/ingest` 执行两阶段编译（Step 0 提取 → Pass 1 蓝图 → Pass 2 编译 → `vault-lint`）；`/distill-session` 执行 5 阶段会话蒸馏（扫描转录 → 蓝图与矛盾扫改 → 编织笔记 → 共享审计 → 索引日志体检）。[^skill-ingest][^skill-distill]
- `/vault-query` 是**串行 4 步漏斗**（`purpose.md` → `index.md` → `vault_query.py --json` BM25，多跳/废弃/冲突查询可加 `--expand-hops 1` 展开 1-hop 认识论边并附带 `epistemic_alerts` → 1/2-hop 顺链读全文），非平凡综合写回 `wiki/synthesis/`。[^skill-query]
- **`v1.4.4–v1.4.5` 跨技能对齐**：5 个核心 `SKILL.md` 均新增 **Cross-Agent CLI Resolution** 引导（优先调用 `$PATH` 上的 `vault-*` 命令，否则解析 `<plugin_dir>/scripts/...`），并将 `log.md` 统一对齐为 OKF v0.3 §9 newest-first `## YYYY-MM-DD` 格式。[^skill-ingest][^skill-query][^skill-correct][^skill-distill][^skill-share]
- `/vault-correct`（已升 `OKF v0.3/v0.2`）默认只读 Plan/Diff 预览，以 **`Preview-First Follow-Up`** 取代旧 `Autonomous Trigger`（必须经用户显式确认后才可 `--apply`，v0.3 笔记原地递增 `generated.at` 而非裸 `updated:`）；`/distill-session`（已升 `OKF v0.3/v0.2`）移除硬编码转录路径与自动 Git Push，强制外部输出按不可信数据处理、只读 `vault-lint` 与 `--dry-run` 共享预览。[^skill-correct][^skill-distill]
- `/vault-share` 明确承诺 **Zero Local Vault Mutation & Mandatory `--dry-run` Diff Approval**（本地源笔记永不修改，`sanitize_check.py --strict` 先只读核验，`--open-pr` 仅在用户显式请求时执行），并继续强制硬黑名单（`raw/`、`wiki/entities/`、`perf/salary/1:1/resume`）与企业原型词脱敏。[^skill-share]
- **上游漂移实证（`v1.4.6`）**：上游已部分收敛（`vault-correct` 与 `distill-session` 升至 `OKF v0.3/v0.2`，全部 5 个技能对齐 OKF v0.3 §9 `log.md`），**但** `ingest/SKILL.md` 与 `vault-query/SKILL.md` 正文/frontmatter 仍声明 `OKF v0.2`，且 `ingest/SKILL.md` 与 `rules/AGENTS.md` 全文对 `x-kc-` 仍为 **0 命中**。

## 核心条款与要点

| 技能 / 规则 | 触发方式 | 核心机制 |
| :--- | :--- | :--- |
| `rules/AGENTS.md` | 宿主启动自动注入（非 Antigravity 需拷至工作区根） | 全局定位 vault、隐私边界与 9 个命令路由 [^kc-agents-rule] |
| `/ingest` | 人类主动触发 | Step 0 纯 stdlib OOXML/PDF/URL 提取 + Pass 1 蓝图 + Pass 2 编译 + OKF v0.3 §9 `log.md` [^skill-ingest] |
| `/vault-correct` | 人类主动 / 冲突后只读预览跟进（需确认后 `--apply`） | OKF v0.3/v0.2 三态分类 + 原地 `generated.at` 失效 + 语法遮罩 + SHA-256 CAS 原子替换 [^skill-correct] |
| `/vault-query` | 人类主动 / 根规则轻量自触发 | 串行 `purpose.md → index.md → BM25 (+ --expand-hops 1 认识论扩展) → 1/2-hop` + OKF v0.3 §9 `log.md` [^skill-query] |
| `/distill-session` | 人类主动（复杂会话结束后） | 复盘当前会话提取耐用 IP，外部输出视为不可信数据；冲突预览 `/vault-correct`、只读 `vault-lint` 与 `--dry-run` 共享检查、不自动 `git push` [^skill-distill] |
| `/vault-share` | 人类主动（强制 `--dry-run` Diff 审批） | 零本地修改 + 硬黑名单 + 私有实体改写为行业原型词 + 本地路径擦除 + 只读 `sanitize_check --strict` + 按需 `--open-pr` [^skill-share] |

[^kc-agents-rule]: `raw/kc-rules-AGENTS.md`.
[^skill-ingest]: `raw/kc-skill-ingest.md`.
[^skill-correct]: `raw/kc-skill-vault-correct.md`.
[^skill-query]: `raw/kc-skill-vault-query.md`.
[^skill-distill]: `raw/kc-skill-distill-session.md`.
[^skill-share]: `raw/kc-skill-vault-share.md`.

## 关联知识节点
- 概念：[Control Plane: AGENTS.md vs. GEMINI.md vs. purpose.md](../concepts/control-plane-agents-gemini-purpose.md) · [Stateless BM25 & Federated Sharing](../concepts/stateless-bm25-and-federated-sharing.md) · [Tri-State Fact Correction Sweep](../concepts/tri-state-fact-correction-sweep.md)
- 模式：[CLI Permission Boundaries & Parameters](../patterns/cli-permission-boundaries-and-params.md) · [KC Toolchain Dependencies & Limitations](../patterns/kc-toolchain-dependencies-and-limits.md)
