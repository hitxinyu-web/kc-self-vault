---
title: "Open Knowledge Format (OKF)"
type: entity
description: "开放、厂商无关的 OKF v0.3 知识包协议标准与独立校验器仓库——Knowledge Compiler 的上游数据格式基石。"
created: "2026-12-08"
updated: "2026-12-08"
tags:
  - standard/okf
  - depth/l1-quickstart
  - diataxis/explanation
status: stable
sources:
  - id: okf-spec
    resource: "/raw/okf-v0.3-SPEC.md"
    title: "Open Knowledge Format v0.3 Specification"
generated: { by: "knowledge-compiler/antigravity", at: "2026-12-08T12:52:00Z" }
---

# 🏢 Open Knowledge Format (OKF)

## TL;DR
- **定位**：厂商无关的开放知识包规范（当前版本 `v0.3`），类比“知识库领域的 HTML 标准”。[^okf-spec]
- **核心哲学**：纯 UTF-8 Markdown + YAML frontmatter + 标准相对链接，无专有数据库或 SDK 锁死。
- **五大一等认识论属性**：Provenance（来源）、Trust（单调信任）、Freshness（Fail-Closed 鲜度）、Lifecycle（废弃链）、Attestation（可验证计算）。
- **独立价值**：提供第三方独立校验器 `validate.py`，可与 Knowledge Compiler 的 `vault-lint` 组成双检防线。

## 定位与核心组件
- **核心规范（`SPEC.md`）**：定义 bundle 根目录、保留文件（`index.md` / `log.md`）、概念判定（含 `type` 字段）、RFC 3986 路径解析、`x-<producer>-*` 扩展命名空间与 Actor 规范。
- **官方消费/校验生态**：`validate.py`（独立合规校验，可抓 W115 跨目录断链与转义错误）、`okf-consume`、`viz.html`。

## 边界与实证
- **不规定运行时与教学深度**：OKF 刻意不定义检索基础设施，也不定义学习深度等级（可通过 `tags` 与 `x-*` 扩展）。
- **切勿混淆参考 Agent 依赖**：上游 OKF 仓里的 `reference-agent` 依赖 `google-adk` / `google-cloud-bigquery` 等云端 SDK，仅作 BigQuery 目录演示，与纯本地运行的 [Knowledge Compiler](knowledge-compiler.md) 本体无关。

[^okf-spec]: `raw/okf-v0.3-SPEC.md`.

## 关联知识节点
- 源摘要：[OKF v0.3 Specification Digest](../sources/okf-v03-spec.md)
- 实体：[Knowledge Compiler](knowledge-compiler.md)
- 概念：[Monotonic Trust & Lifecycle](../concepts/monotonic-trust-and-lifecycle.md) · [4-Layer OKF v0.3 Vault Architecture](../concepts/four-layer-okf-vault-architecture.md)
