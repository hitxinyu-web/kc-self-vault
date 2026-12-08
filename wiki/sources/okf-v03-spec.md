---
title: "Open Knowledge Format (OKF v0.3) Specification Digest"
type: source-summary
description: "OKF v0.3 开放知识格式原典摘要：束结构、概念判定、Frontmatter 五大认识论支柱（来源/信任/鲜度/生命周期/可验证计算）、RFC 3986 链接解析与 Actor 规范。"
created: "2026-12-08"
updated: "2026-12-08"
tags:
  - standard/okf
  - depth/l3-principles
  - diataxis/reference
status: stable
source_sha256: "a1fcc51be23fce5c1e4e198f0a71af6046a5286503959caa4009311f74fac3f1"
sources:
  - id: okf-spec
    resource: "/raw/okf-v0.3-SPEC.md"
    title: "Open Knowledge Format v0.3 Specification"
generated: { by: "knowledge-compiler/antigravity", at: "2026-12-08T12:52:00Z" }
---

# 📥 Open Knowledge Format (OKF v0.3) Specification Digest

## TL;DR
- OKF 是厂商无关的纯 Markdown + YAML frontmatter 开放格式：“If you can `cat` a file, you can read OKF. If you can `git clone` a repository, you can ship it.”[^okf-spec]
- 把 Agent 维护知识库的五大生死问题升级为一等机读字段：**Provenance（来源）· Trust（信任）· Freshness（鲜度）· Lifecycle（生命周期）· Attestation（可验证计算）**。
- `type` 是概念文档唯一强制键；保留文件名 `index.md`（§8 目录）与 `log.md`（§9 日志）永不当作概念。
- 信任层严格单调（仅 `verified[].at >= generated.at` 有效）；`stale_after` 为 RFC 3339 绝对时间且 Fail-Closed（不可解析绝不判新鲜）。
- 扩展键统一采用 `x-<producer>-<name>` 命名空间，消费者不得拒收未知键，生产者改写时必须原样保留。

## 核心条款与要点

| 章节 | 核心规定（原文要点） | 工程意义 |
| :--- | :--- | :--- |
| **§3 Bundle 结构** | `index.md` 与 `log.md` 为保留文件名；含非空 `type` 的 `.md` 为概念；`.` 开头目录不属于 bundle；不跟随越界软链 | 允许 `README.md`、`AGENTS.md`、`SKILL.md` 共存而不破坏合规 |
| **§4 Frontmatter & Body** | YAML 1.2 映射无重复键；`type` 唯一必填；扩展键 `x-<producer>-<name>`；正文 CommonMark + GFM 表格 + `[^id]` 脚注，不强制章节 | 兼顾机器强解析与正文自由表达 |
| **§5.1 来源与归因** | `sources[].resource` 必填；记录客观信号（`author`、`usage_count`、`last_modified`）而非主观分；正文用稳定 `[^id]` 而非数组下标 | 避免 Agent 重排列表顺序导致静默错位 |
| **§5.2–5.3 单调信任** | `verified[].at >= generated.at` 才为 current；无 current ⇒ `unverified`，非 `human:` ⇒ `machine-confirmed`，`human:<id>` ⇒ `human-reviewed` | 阻断 AI 改稿后静默继承旧人工背书 |
| **§5.4–5.5 生命周期** | `status`: `draft` / `stable` / `deprecated` + `superseded_by`；`stale_after` 绝对时间 Fail-Closed | 重命名留存根不断链；过时 ≠ 错误，提示复核 |
| **§6 链接与路径** | 遵循 RFC 3986（空格 `%20` 编码）；`/` 从 bundle 根解析，其余相对当前目录；普通 `[text](target)` 是无类型有向边 | GitHub、Obsidian、通用 OKF 工具原生直达 |
| **§7 Actor 规范** | Agent/工具：`<producer>/<version>`；其他：`human:<id>` / `team:<id>` / `process:<id>` | 清晰区分生成者与人类审签者 |

[^okf-spec]: Open Knowledge Format v0.3 Specification (`raw/okf-v0.3-SPEC.md`).

## 关联知识节点
- 实体：[Open Knowledge Format](../entities/open-knowledge-format.md) · [Knowledge Compiler](../entities/knowledge-compiler.md)
- 概念：[Monotonic Trust & Lifecycle](../concepts/monotonic-trust-and-lifecycle.md) · [4-Layer OKF v0.3 Vault Architecture](../concepts/four-layer-okf-vault-architecture.md)
- 综合：[KC Self-Hosting Architecture Synthesis](../synthesis/kc-self-hosting-architecture-synthesis.md)
