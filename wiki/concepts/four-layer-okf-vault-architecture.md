---
title: "4-Layer OKF v0.3 Vault Architecture"
type: concept
description: "Knowledge Compiler 官方 Layer 0→Layer 3 四层编译栈：战略锚点、不可变原始证据（含提取伴生稿分层）、编译语义图谱与渐进披露根锚点。"
created: "2026-12-08"
updated: "2026-12-14"
tags:
  - tool/knowledge-compiler
  - standard/okf
  - depth/l1-quickstart
  - diataxis/explanation
status: stable
sources:
  - id: kc-readme
    resource: "/raw/kc-README.md"
  - id: kc-stability
    resource: "/raw/kc-STABILITY.md"
  - id: okf-spec
    resource: "/raw/okf-v0.3-SPEC.md"
generated: { by: "knowledge-compiler/antigravity", at: "2026-12-14T02:00:00Z" }
x-kc-extends:
  - "/wiki/entities/open-knowledge-format.md"
x-kc-complements:
  - "/wiki/concepts/control-plane-agents-gemini-purpose.md"
  - "/wiki/concepts/stateless-bm25-and-federated-sharing.md"
verified:
  - by: "human:author"
    at: "2026-12-14T02:44:11Z"
---

# 💡 4-Layer OKF v0.3 Vault Architecture

## TL;DR
- Google 官方将知识库物理隔离为 **Layer 0 (`purpose.md`) → Layer 1 (`raw/`) → Layer 2 (`wiki/`) → Layer 3 (`.` 根锚点)** 四层编译栈。[^kc-readme]
- 同一个外部 PPTX/DOCX 在链路中存在 **3 层形态**：二进制原件（Layer 1）、机械解包的 `raw/<Title>.md` + `raw/assets/`（Layer 1 `type: raw-source`）、编译提炼后的 `wiki/sources/` 与 `wiki/concepts/`（Layer 2）。
- 解包 `.md` 留在 `raw/` 而非 `wiki/`，可防止高噪声流水账污染 BM25 检索，并受 `HISTORICAL` 铁律字节锁定。
- 全库保持 **零 `.sqlite` 数据库污染**，仅靠纯 UTF-8 Markdown 与 RFC 3986 相对 `.md` 链接实现跨工具零锁定消费。[^kc-stability]

## 第一性原理与定义
传统笔记库与向量库把原始文档、草稿摘录、权威结论和检索索引混在一起，导致上下文爆炸与版本漂移。4-Layer 编译栈通过**不可变证据与活体图谱解耦**，实现“一次编译，到处消费”。

## 核心机制

```mermaid
flowchart TD
    L0["LAYER 0 · TELEOLOGY ANCHOR<br/>purpose.md (Projects · Pillars · Theses)"]
    L1["LAYER 1 · IMMUTABLE SOURCES<br/>raw/ 原件 + raw/Title.md + raw/assets/ + .ingest_cache.json"]
    L2["LAYER 2 · COMPILED GRAPH<br/>wiki/{sources,entities,concepts,patterns,synthesis} + x-kc-* + §8 sub-index"]
    L3["LAYER 3 · BUNDLE ROOT (.)<br/>index.md (okf_version 0.3) · log.md (§9) · GEMINI.md / AGENTS.md"]
    L0 --> L1
    L1 -->|"vault-extract (stdlib OOXML)"| L2
    L2 -->|"vault-lint · vault-correct · vault-query"| L3
```

| 层级 | 目录/文件 | 变更规则 | 检索默认可见性 |
| :--- | :--- | :--- | :--- |
| **Layer 0** | `purpose.md` | 仅人类/审批修订（禁改保护） | `/ingest`、`/vault-query` 与可选 Cloud Run `compiler_worker.py` 首步读取 |
| **Layer 1** | `raw/`、`.ingest_cache.json` | 只增不改（`HISTORICAL`） | 默认排除（`--include-raw` 时 `0.7x` + 围栏） |
| **Layer 2** | `wiki/**` | Agent 编译，人类 `--approve-human` 升层 | BM25 默认全覆盖（`--expand-hops 1` 沿 `x-kc-*` 展开 1 跳） |
| **Layer 3** | `index.md`、`log.md`、`GEMINI.md` | `log.md` 仅顶部追加；`GEMINI.md` 禁改 | `index.md` 为 ~500-token 渐进入口 |

## 实操约束与反例
- **反例**：切勿直接编辑 `raw/` 里的旧原件来反映规则变更——会砸断 `source_sha256` 溯源链并销毁历史快照；应新增证据入 `raw/` 并用 [Tri-State Fact Correction Sweep](tri-state-fact-correction-sweep.md) 对齐活跃笔记。

[^kc-readme]: `raw/kc-README.md`.
[^kc-stability]: `raw/kc-STABILITY.md`.

## 关联知识节点
- 实体：[Open Knowledge Format](../entities/open-knowledge-format.md) · [Knowledge Compiler](../entities/knowledge-compiler.md)
- 概念：[Control Plane: AGENTS.md vs. GEMINI.md vs. purpose.md](control-plane-agents-gemini-purpose.md) · [Tri-State Fact Correction Sweep](tri-state-fact-correction-sweep.md) · [Stateless BM25 & Federated Sharing](stateless-bm25-and-federated-sharing.md)
