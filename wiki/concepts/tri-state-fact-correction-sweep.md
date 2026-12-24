---
title: "Tri-State Fact Correction Sweep (vault-correct)"
type: concept
description: "Knowledge Compiler 写入正确性定律：Plan-by-Default、强制 --stale、AUTHORITATIVE/RESTATEMENT/HISTORICAL 三态分类、语法遮罩与 SHA-256 原子 CAS。"
created: "2026-12-08"
updated: "2026-12-24"
tags:
  - tool/knowledge-compiler
  - depth/l2-operations
  - diataxis/howto
status: stable
sources:
  - id: skill-correct
    resource: "/raw/kc-skill-vault-correct.md"
  - id: kc-stability
    resource: "/raw/kc-STABILITY.md"
generated: { by: "knowledge-compiler/antigravity", at: "2026-12-24T04:00:00Z" }
x-kc-complements:
  - "/wiki/concepts/monotonic-trust-and-lifecycle.md"
  - "/wiki/concepts/four-layer-okf-vault-architecture.md"
verified:
  - by: "human:author"
    at: "2026-12-24T04:11:08Z"
---

# 💡 Tri-State Fact Correction Sweep (`vault-correct`)

## TL;DR
- 专治“改了一处事实、多处残留旧口径”或“误改历史纪要/原始证据”的顽疾。[^skill-correct]
- **Plan-by-Default & 强制 `--stale`**：不传 `--apply` 严格只读预览 Diff（写 0 文件）；必须显式传 `--stale "<old>"`，杜绝 AI 猜词改写。[^skill-correct]
- **三态精准分流**：`AUTHORITATIVE`（原地更新唯一权威页）· `RESTATEMENT`（活跃页旧复述重构成指向权威页的链接）· `HISTORICAL`（`raw/`、`wiki/sources/`、`log.md`、带日期/已废弃文件逐字节零改动）。[^skill-correct]
- **硬排除 + 语法遮罩 + SHA-256 原子 CAS**：自动遮罩 frontmatter/代码块/行内代码/wikilink；写入前验哈希经 `temp+fsync+os.replace` 落盘，并发冲突直接 `exit 2`。[^kc-stability]

## 第一性原理与定义
`/ingest` 管“新知识进来”，`/vault-correct` 管“已知事实变化后的全库安全扫平”。通过将复述重构为链接而非再次复制新事实，从根源消除多点漂移。

## 核心机制

| 分类 | 覆盖文件范围 | 处置动作 |
| :--- | :--- | :--- |
| **`AUTHORITATIVE`** | 指定的唯一权威概念/实体页（`--target`） | 原地更新正文；OKF v0.3 笔记原地递增 **`generated.at`（UTC RFC 3339）** 而不添加裸 `updated:`，自动使 `verified[].at < generated.at` 触发 `stale_verification_notes`（无 `generated:` 的 legacy v0.2 笔记仍递增 `updated:`） |
| **`RESTATEMENT`** | 其他活跃 `wiki/` 页面中命中 `--stale` 的复述 | **重构为指向权威页的链接**，不重复粘贴新事实 |
| **`HISTORICAL` & 禁区** | `raw/`、`archive/`、`meetings/`、`1-1/`、`journal/`、`incidents/`、`wiki/sources/`、含 `YYYY-MM-DD` 日期文件、`deprecated/superseded` 笔记、`log.md` 旧条目；以及 `GEMINI.md`、`AGENTS.md`、`purpose.md`、任意 `SKILL.md`、`index.md`、`wiki/skill-impact.md`、点目录与软链接 | **逐字节锁定（0 字节改动）**；`log.md` 仅在 `--apply` 后顶部按 OKF v0.3 §9 newest-first 插入 `## YYYY-MM-DD`（v0.2 兼容 `## [YYYY-MM-DD]`）审计条目 |

## 实操约束与反例
- **标准两步命令（确认门禁）**：
  1. 预览：`vault-correct "<新事实>" --stale "<旧表述>" --target "<权威页>"`（`dry_run: true`）
  2. 落盘：**即使作为 `/ingest` 或 `/distill-session` 后的联动跟进（PR `#33`），也必须先向用户展示统一 Diff 并获得显式确认**，再追加 `--apply`（遇并发冲突返回退出码 `2`，严禁静默自动落盘）。
- **反例**：切勿直接手改 `raw/` 原文件，也切勿在 `RESTATEMENT` 页面手动粘贴一份新数字。

[^skill-correct]: `raw/kc-skill-vault-correct.md`.
[^kc-stability]: `raw/kc-STABILITY.md` §2.

## 关联知识节点
- 源摘要：[KC Core Skills & Workspace Rules Digest](../sources/kc-core-skills-and-rules.md)
- 概念：[Monotonic Trust & Lifecycle](monotonic-trust-and-lifecycle.md) · [4-Layer OKF v0.3 Vault Architecture](four-layer-okf-vault-architecture.md)
- 模式：[CLI Permission Boundaries & Parameters](../patterns/cli-permission-boundaries-and-params.md)
