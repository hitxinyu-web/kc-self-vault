---
title: "Stateless Okapi BM25, Retrieval Funnel & Federated DLP Sharing"
type: concept
description: "纯 Python 标准库 Okapi BM25 评分加权、可选 1-hop 认识论图谱扩展 (--expand-hops 1) 与防注入围栏、两档渐进检索漏斗，以及多卷联邦 (--federated) 与 Fail-Closed DLP 脱敏共享机制。"
created: "2026-12-08"
updated: "2026-12-24"
tags:
  - tool/knowledge-compiler
  - depth/l2-operations
  - diataxis/explanation
status: stable
sources:
  - id: skill-query
    resource: "/raw/kc-skill-vault-query.md"
  - id: skill-share
    resource: "/raw/kc-skill-vault-share.md"
  - id: kc-stability
    resource: "/raw/kc-STABILITY.md"
  - id: kc-benchmarks
    resource: "/raw/kc-benchmarks.md"
  - id: kc-cloudrun-mcp
    resource: "/raw/kc-cloudrun-mcp-README.md"
generated: { by: "knowledge-compiler/antigravity", at: "2026-12-24T04:00:00Z" }
x-kc-complements:
  - "/wiki/concepts/four-layer-okf-vault-architecture.md"
  - "/wiki/patterns/cli-permission-boundaries-and-params.md"
verified:
  - by: "human:author"
    at: "2026-12-24T04:11:08Z"
---

# 💡 Stateless Okapi BM25, Retrieval Funnel & Federated DLP Sharing

## TL;DR
- **Okapi BM25 不是开源组件依赖**：`vault_query.py` 用纯 Python 标准库手写（`k1=1.5, b=0.75`，支持 `CamelCase` 拆分、CJK 二元组及 `#43/#44` 混合标识符两字 CJK 匹配），在 `$VAULT/` 内写 **0 个 `.sqlite` 文件**；`v1.4.6` 统一通过 `okf.RESERVED_BUNDLE_FILENAMES` 将保留文件 `index.md`/`log.md` 排除出 BM25 概念检索与联邦共享。[^kc-stability]
- **多字段与类型加权 + 可选 1-Hop 认识论图谱扩展（`--expand-hops 1`）**：字段权重 `title 3.0x > aliases 2.5x > tags 2.0x > headings 1.5x > body 1.0x`；类型系数 `concepts/patterns 1.2x`、普通 `wiki/ 1.0x`、`raw/ 0.7x`（`--include-raw`）、`deprecated/archived/superseded 0.4x`。`v1.4.3` 新增向后兼容的 `--expand-hops 1`（默认 `0`，同时覆盖 `vault-query` 与 MCP `kc_query_vault`），沿 `SUPERSEDES`/`CONTRADICTS`/`CORROBORATES`/`EXTENDS`/`COMPLEMENTS` 展开 1 跳，将活跃替代页提权于 `deprecated` 陷阱之上并输出结构化 `epistemic_alerts`（`starter-vault` 基准：Recall@1 `90.3% → 96.8%`、MRR `0.944 → 0.984`、Deprecation Win `93.3% → 100.0%`、Epistemic Discovery `0.0% → 100.0%`）。[^skill-query][^kc-stability]
- **双层防注入围栏**：CLI 传 `--include-raw` 时，所有 `raw/` 摘录强制包入 `<untrusted-snippet source="raw/...">`；Cloud Run MCP `kc_read_note`/`kc_query_vault` 返回 `raw/` 内容时亦包入 `<untrusted-source path="raw/...">`（`untrusted_source: true`），声明为不可信数据以阻断间接 Prompt 注入。[^skill-query]
- **两档渐进检索漏斗**：轻量日常查小库先读 `index.md` 一眼定位；进入 `/vault-query` 后串行执行 `purpose.md → index.md → vault_query.py --json（多跳/废弃/冲突加 --expand-hops 1）→ 1/2-hop 顺链读全文`。[^skill-query]
- **Fail-Closed 联邦共享（`/vault-share`）**：仅外发 `wiki/concepts/` 与 `wiki/patterns/`；`raw/`、`wiki/entities/` 与 HR 敏感词硬阻断，私有实体链接自动改写为行业原型词，本地路径擦除为 `/workspace/...`；PR `#33` 强制 **Zero Local Vault Mutation & Mandatory `--dry-run` Diff Approval**（只读 `sanitize_check --strict` 优先，`--open-pr` 仅在用户显式请求时执行），且 `v1.4.6` `sanitize_check.py` 已兼容 OKF v0.3 `generated: { by, at }`。[^skill-share]

## 第一性原理与定义
放弃持久化库内数据库，换取知识库作为“纯文本 Git 仓库”的 100% 便携性；通过本地 `--federated` 内存合并 BM25 与 Fail-Closed DLP 门禁，实现多团队“私有业务卷 ↔ 公共模式仓（`$OKF_PATTERNS_PATH`）”零基础设施联邦协作。

## 核心机制

| 资产类别 | 目录 | 跨卷共享边界（Air-Gap） |
| :--- | :--- | :--- |
| `raw` / `entity` | `raw/`、`wiki/entities/` | **硬黑名单，永不外发**（正文引用自动脱敏为行业原型词，未映射 Fail-Closed 为 `'Enterprise Commercial Account'`） |
| `source` | `wiki/sources/` | 私有历史快照，不外发 |
| `concept` | `wiki/concepts/` | 自动脱敏 + 本地路径擦除后可 `/vault-share --open-pr` |
| `pattern` | `wiki/patterns/` | **共享模式库一等公民**，优先反哺跨团队 |

## 实操约束与反例
- **图谱扩展与联邦命令**：
  - 1-hop 认识论扩展：`vault-query "<query>" --vault ./kc-self-vault --expand-hops 1 --json`（增量输出 `expand_hops`、`epistemic_alerts` 及单条 `graph_boost`、`graph_expanded`、`via_edges`）
  - 多卷联邦检索：`vault-query "<query>" --vault ./biz-vault --federated --patterns-path ./kc-self-vault --json`（本 `kc-self-vault` 即可直接作为零泄露的公共 `--patterns-path`）
- **离线证明**：内置 `test_gate1_offline_plane1_socket_blocked` 通过 monkeypatch `socket.socket` 强抛异常，独立证明本地检索与编译 100% 离线。

[^skill-query]: `raw/kc-skill-vault-query.md`.
[^skill-share]: `raw/kc-skill-vault-share.md`.
[^kc-stability]: `raw/kc-STABILITY.md` §1, §4.

## 关联知识节点
- 源摘要：[KC Core Skills & Workspace Rules Digest](../sources/kc-core-skills-and-rules.md) · [KC Benchmarks Digest (`vault-eval`)](../sources/kc-benchmarks.md) · [KC Cloud Run MCP Server Digest](../sources/kc-cloudrun-mcp.md)
- 概念：[4-Layer OKF v0.3 Vault Architecture](four-layer-okf-vault-architecture.md)
- 模式：[CLI Permission Boundaries & Parameters](../patterns/cli-permission-boundaries-and-params.md)
