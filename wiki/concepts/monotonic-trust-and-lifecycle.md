---
title: "Monotonic Trust, Actors & Fail-Closed Lifecycle (OKF v0.3)"
type: concept
description: "OKF v0.3 §5 & §7 核心真值治理机制：单调信任门槛 (verified[].at >= generated.at)、三类 Actor、status/superseded_by 废弃链与 Fail-Closed stale_after。"
created: "2026-12-08"
updated: "2026-12-14"
tags:
  - standard/okf
  - depth/l2-operations
  - diataxis/explanation
status: stable
sources:
  - id: okf-spec
    resource: "/raw/okf-v0.3-SPEC.md"
  - id: kc-readme
    resource: "/raw/kc-README.md"
generated: { by: "knowledge-compiler/antigravity", at: "2026-12-14T02:00:00Z" }
x-kc-extends:
  - "/wiki/entities/open-knowledge-format.md"
x-kc-complements:
  - "/wiki/concepts/tri-state-fact-correction-sweep.md"
verified:
  - by: "human:author"
    at: "2026-12-14T02:44:11Z"
---

# 💡 Monotonic Trust, Actors & Fail-Closed Lifecycle (OKF v0.3)

## TL;DR
- **生成与验证分离**：`generated` 记录谁写了正文，`verified` 记录谁核验了正文；Agent 严禁代写 `verified:`。[^okf-spec]
- **单调信任铁律（§5.3）**：仅满足 `verified[].at >= generated.at` 的事件才算 *current*；AI 改稿更新 `generated.at` 后，旧人工背书自动失效跌回 `unverified`。[^okf-spec]
- **3 级信任派生**：无 current ⇒ `unverified`；仅非 `human:` 审核 ⇒ `machine-confirmed`；含 `human:<id>` ⇒ `human-reviewed`（经 `vault-lint --approve-human` 写入）。[^okf-spec][^kc-readme]
- **Fail-Closed 鲜度（§5.5）**：`stale_after` 必须为 RFC 3339 绝对时间（非相对 TTL）；任何无法解析的值绝不可判为新鲜，强制标为过时/畸形。[^okf-spec]
- **无死链废弃（§5.4）**：`status: deprecated` + `superseded_by` 保留旧路径存根，防止外部引用断链；`v1.4.3` 的 `vault-query --expand-hops 1` 可沿 `SUPERSEDES` 边自动将活跃替代页提权于废弃存根之上（Deprecation Win Rate `93.3% → 100.0%`）。[^kc-readme]

## 第一性原理与定义
在 AI 持续改写知识库的场景中，“静态人工背书”极易被后续自动改稿悄悄污染。单调时间戳将“人类是否读过最新版本”变成纯数学比较，从机制上消灭“静默继承旧背书”漏洞。

## 核心机制

| 字段 / 规则 | 规范格式（OKF v0.3） | 判定逻辑 |
| :--- | :--- | :--- |
| `generated` | `{ by: "<producer>/<ver>", at: "YYYY-MM-DDTHH:MM:SSZ" }` | 仅在正文有实质变更时更新 `at`（排版/修链不更新） |
| `verified` | `[{ by: "human:<id>", at: "..." }]` | 仅取 `at >= generated.at` 的 current 事件算信任层；旧事件保留作历史 |
| `status` | `draft` / `stable`（默认） / `deprecated` | 非三者之一均不视为 `stable` |
| `superseded_by` | `"/wiki/concepts/new-note.md"` | 仅与 `status: deprecated` 搭配生效，图谱渲染为 `SUPERSEDES` 边 |
| `stale_after` | `"2027-03-01T00:00:00Z"` 或 `"2027-03-01"` | `now >= stale_after` 即过时（过时 ≠ 错误，表示需复核）；解析失败 Fail-Closed |

## 实操约束与反例
- **反例（G5 人审积压陷阱）**：AI 编译速度远超人类复核吞吐，若不对 `unverified` 设红线与双周清债节奏，规范空间会沦为空心档案库。
- **反例（写相对 TTL）**：在 `stale_after` 写 `"90d"` 或 `"90天后"` 会触发 Fail-Closed，导致合规消费者立即标红为畸形/过时。

[^okf-spec]: `raw/okf-v0.3-SPEC.md` §5.2–§5.5, §7.
[^kc-readme]: `raw/kc-README.md` (`v1.2.0` / `v1.4.3`).

## 关联知识节点
- 源摘要：[OKF v0.3 Specification Digest](../sources/okf-v03-spec.md)
- 概念：[Tri-State Fact Correction Sweep](tri-state-fact-correction-sweep.md)
- 综合：[KC Self-Hosting Architecture Synthesis](../synthesis/kc-self-hosting-architecture-synthesis.md)
