---
title: "Pattern: Preventing GEMINI.md Upstream Protocol Overwrite & Drift"
type: pattern
description: "定制 Vault 协议时因全文件覆写洗掉上游 DEFAULT_GEMINI_MD 5 项核心不变量的根因复盘，以及“模板分界锚点 + Append-Only 规则 + CI 机械门禁 + Git 基线”四道防复发防线。"
created: "2026-12-14"
updated: "2026-12-17"
tags:
  - tool/knowledge-compiler
  - pattern/troubleshooting
  - depth/l2-operations
  - diataxis/howto
status: stable
sources:
  - id: kc-stability
    resource: "/raw/kc-STABILITY.md"
  - id: kc-agents-rule
    resource: "/raw/kc-rules-AGENTS.md"
  - id: vault-gemini
    resource: "/GEMINI.md"
generated: { by: "knowledge-compiler/antigravity", at: "2026-12-17T04:55:00Z" }
aliases:
  - "GEMINI.md Overwrite Postmortem"
  - "Vault Protocol Guardrails"
x-kc-complements:
  - "/wiki/concepts/control-plane-agents-gemini-purpose.md"
  - "/wiki/concepts/monotonic-trust-and-lifecycle.md"
  - "/wiki/patterns/kc-toolchain-dependencies-and-limits.md"
  - "/wiki/patterns/multi-subagent-map-reduce-compilation.md"
---

# 🛠️ Pattern: Preventing `GEMINI.md` Upstream Protocol Overwrite & Drift

## TL;DR
- **典型事故**：`vault-init` 生成完整 58 行上游 `DEFAULT_GEMINI_MD` 后，Agent 在配置项目扩展规范时未先 `read_file` 增量编辑，而是直接整文件覆写为精简版，静默洗掉了 5 项核心 OKF v0.3 不变量。[^vault-gemini]
- **三层根因叠加**：批量建脚手架时的全量覆盖惯性 + 长上下文衰减导致的“摘要压缩偏置” + 规则与质检盲区（`rules/AGENTS.md` 对 `GEMINI.md` 定制为 0 约束；`STABILITY.md` 保护仅限 `vault-correct`；`vault-lint` 与上游 `validate.py` 不校验 `GEMINI.md` 正文）。[^kc-agents-rule][^kc-stability]
- **四道机械防线**：模板底部设 `<!-- BEGIN: VAULT_EXTENSIONS ... -->` 物理分界 + 严禁整文件覆写的 Append-Only 规范 + CI 关键锚点断言门禁 + `vault-init` 后立刻单独立项提交 Git 基线。

## 适用场景
当团队或 Agent 在执行 `vault-init` 初始化新知识卷后，需要向根目录 `GEMINI.md` 追加项目级扩展规范（如双受众标签、正文写作模板、净室脱敏规则）时使用；也适用于排查为何不同 Vault 之间协议约束出现静默退化。

## 症状/参数速查矩阵

### 1. 覆写事故中丢失的 5 项上游不变量对照

| 丢失项 | 上游 `DEFAULT_GEMINI_MD` 稳定约束 | 丢失后的工程风险 |
| :--- | :--- | :--- |
| **1. YAML 模板代码块** | 完整 frontmatter 示例，含 `aliases: []` 与 `deprecated` 时的 `superseded_by` | Agent 易漏写别名字段或在废弃旧页时忘记保留 `superseded_by` 存根 |
| **2. 6 类 `/` 路径字段** | `resource`、`sources[].resource`、`superseded_by`、`computation`、`executor.resource`、`attester.resource` 必须以 `/` 开头 | 仅记住 `sources[].resource`，在可验证计算/废弃链字段写出相对路径导致合规失败 |
| **3. 单调信任生效判据** | OKF §5.3 明确 `verified[].at >= generated.at` 才赋予 `human-reviewed` / `machine-confirmed` | 仅剩“禁止写 `verified:`”，丢失时间单调性机理说明 |
| **4. 双向互链与表格管道符** | `reciprocal connections`、`[[wikilinks]]` 兼容（`--portable-links`）与表格中禁止对 wikilink 别名管道符做反斜杠转义 | 孤立单向引用增多，且在兼容旧库表格时易误转义管道符 |
| **5. `log.md` §9 规范** | 无 frontmatter、`## YYYY-MM-DD` newest-first 与操作类型枚举（`ingest`/`query`/`lint`/`refactor`） | 审计日志格式漂移，偏离 OKF v0.3 §9 规范 |

### 2. 三层根因与四道防复发防线

| 根因维度 | 具体诱因 | 对应防复发硬约束 |
| :--- | :--- | :--- |
| **工具调用惯性** | 将 `GEMINI.md` 与新建 `LICENSE`/`ci.yml` 同批用全量写入覆盖 | **防线 1（模板锚点）**：在 `GEMINI.md` 设 `<!-- BEGIN: VAULT_EXTENSIONS ... -->`，隔离上游协议区与本卷扩展区 |
| **长上下文压缩偏置** | 距离上次读标准模板间隔过长，凭记忆概括重写时牺牲基础条款 | **防线 2（Append-Only 红线）**：定制 `GEMINI.md` 必须先 `read_file`，仅允许增量 `edit_file` 在扩展锚点下方追加 |
| **门禁盲区** | `vault-lint --strict`、上游 `validate.py` 与 `sanitize_check` 均放行被压缩的 `GEMINI.md` | **防线 3（CI 机械断言）**：在 `.github/workflows/ci.yml` 增加锚点检查（校验 9 项关键不变量字串，缺失即 `exit 1`） |
| **变更不可见** | 初始化产物与后续定制混在同一次提交里，Diff 无法暴露删减 | **防线 4（Git 基线提交）**：`vault-init` 后立刻独立提交 `chore: vault-init baseline`，再用后续提交叠加定制项 |

## 预防不变量
- **永不整文件覆写 `GEMINI.md`**：任何定制都必须基于 `vault-init` 原产物做增量追加，保持上游协议区完整无损。
- **门禁必须覆盖控制面**：不能只靠 Prompt 自觉守护控制面文件，必须通过 CI 机械校验把核心不变量锁死。

[^kc-stability]: `raw/kc-STABILITY.md` §2.
[^kc-agents-rule]: `raw/kc-rules-AGENTS.md`.
[^vault-gemini]: `GEMINI.md` (Upstream Core Protocol + `BEGIN: VAULT_EXTENSIONS`).

## 关联知识节点
- 概念：[Control Plane: AGENTS.md vs. GEMINI.md vs. purpose.md](../concepts/control-plane-agents-gemini-purpose.md) · [Monotonic Trust & Lifecycle](../concepts/monotonic-trust-and-lifecycle.md)
- 模式：[KC Toolchain Dependencies & Limitations](kc-toolchain-dependencies-and-limits.md) · [CLI Permission Boundaries & Parameters](cli-permission-boundaries-and-params.md) · [Multi-Subagent Map-Reduce Compilation](multi-subagent-map-reduce-compilation.md)
