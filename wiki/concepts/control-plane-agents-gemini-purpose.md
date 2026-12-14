---
title: "Control Plane: AGENTS.md vs. GEMINI.md vs. purpose.md"
type: concept
description: "Knowledge Compiler 三大控制面 Markdown 文件的正交分工：工作区交通指挥官 (AGENTS.md)、Vault 施工规范 (GEMINI.md) 与业务战略指南针 (purpose.md)。"
created: "2026-12-08"
updated: "2026-12-14"
tags:
  - tool/knowledge-compiler
  - depth/l2-operations
  - diataxis/explanation
status: stable
sources:
  - id: kc-agents-rule
    resource: "/raw/kc-rules-AGENTS.md"
  - id: kc-stability
    resource: "/raw/kc-STABILITY.md"
generated: { by: "knowledge-compiler/antigravity", at: "2026-12-14T02:00:00Z" }
x-kc-complements:
  - "/wiki/concepts/four-layer-okf-vault-architecture.md"
  - "/wiki/patterns/cli-permission-boundaries-and-params.md"
  - "/wiki/patterns/gemini-protocol-overwrite-and-guardrails.md"
verified:
  - by: "human:author"
    at: "2026-12-14T02:44:11Z"
---

# 💡 Control Plane: AGENTS.md vs. GEMINI.md vs. purpose.md

## TL;DR
- **`rules/AGENTS.md`（交通指挥官 · 工作区级）**：告诉宿主“vault 在哪、先查 `index.md`、隐私导出边界、9 个命令何时触发”。[^kc-agents-rule]
- **`vault/GEMINI.md`（施工规范 · Vault 级 Layer 3）**：定义目录架构、OKF v0.3 YAML 模板、`verified:` 禁令、5 类 `x-kc-*` 边与分类型正文写作契约。
- **`vault/purpose.md`（战略指南针 · Layer 0）**：定义活跃项目、架构支柱、开放可证伪论题与卷边界，作为 `/ingest`、`/vault-query`、`/wikiskill` 的高层先验（Prior）。
- 三者均被 `STABILITY.md §2` 列为 `vault-correct` 与 `vault-lint --fix` 的**绝对禁改保护文件**。[^kc-stability]

## 第一性原理与定义
在多 Agent、多仓库环境中，把“全局路由”“单库语法规范”与“业务意图”解耦成三个正交控制面文件，才能做到**引擎全局复用、单库契约自治、业务目标清晰**。

## 核心机制

| 文件 | 归属与激活方式 | 运行时消费点 | 典型踩坑 |
| :--- | :--- | :--- | :--- |
| **`rules/AGENTS.md`** | 随插件安装；非 Antigravity 宿主（Codex/Cursor/DSH）需拷到**工作区根 `AGENTS.md`**，会话启动自动注入 | 每次会话启动时自动路由 | 仅复制 `skills/*` 漏拷 `AGENTS.md` 导致全局规则失活 |
| **`vault/GEMINI.md`** | `vault-init` 生成在 Vault 根，随库 Git 托管 | 直接打开 Vault 根时自动注入；子目录嵌套时需显式引导读取 | 引擎与子目录 `vault/` 分离时，若 `SKILL.md` 未读取它会导致 `x-kc-*` 规则断层 |
| **`vault/purpose.md`** | `vault-init` 生成在 Vault 根，团队持续维护 | `/ingest` Pass 1、`/vault-query` Step 1.1、`/wikiskill` 及可选 Cloud Run `compiler_worker.py` | 长期保留空模板导致编译缺乏主线，滑向博尔赫斯地图陷阱 |

## 实操约束与反例
- 新建任何 Vault 后，**第一步应先填写 `purpose.md` 的官方 3 段骨架**（Active Projects / Core Pillars / Open Theses），再执行 `/ingest`。
- 在 `vault/GEMINI.md` 中固化分类型正文模板（顶部 3–5 条 `TL;DR`），可有效拉平不同 LLM 的编译质量下限，并兼顾人类认知负荷与 LLM 首屏注意力。

[^kc-agents-rule]: `raw/kc-rules-AGENTS.md`.
[^kc-stability]: `raw/kc-STABILITY.md`.

## 关联知识节点
- 源摘要：[KC Core Skills & Workspace Rules Digest](../sources/kc-core-skills-and-rules.md)
- 概念：[4-Layer OKF v0.3 Vault Architecture](four-layer-okf-vault-architecture.md)
- 模式：[KC Toolchain Dependencies & Limitations](../patterns/kc-toolchain-dependencies-and-limits.md) · [Preventing GEMINI.md Overwrite & Drift](../patterns/gemini-protocol-overwrite-and-guardrails.md)
