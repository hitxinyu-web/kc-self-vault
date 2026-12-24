---
okf_version: "0.3"
title: "kc-self-vault 主索引 (Master Index)"
description: "Google Knowledge Compiler (v1.4.6) 与 Open Knowledge Format (OKF v0.3) 自举知识卷总目录，覆盖源摘要、实体、核心概念、工程模式与顶层综合。"
---

# 🗂️ 主索引（`kc-self-vault` Master Index）

本页为 **`kc-self-vault`** 的 Agent 渐进披露主目录（人类按 **L1 → L2 → L3** 循序阅读请直接看 [README.md](README.md)）。

---

## 📥 原始源摘要（`wiki/sources/`）

| 源摘要 | 深度 · Diátaxis | 一句话摘要 |
| :--- | :--- | :--- |
| [Open Knowledge Format (OKF v0.3) 原典摘要](wiki/sources/okf-v03-spec.md) | `l3` · `reference` | OKF v0.3 原典五大认识论支柱、RFC 3986 链接与 Actor 规范摘要。 |
| [Knowledge Compiler README、STABILITY 与 pyproject 摘要](wiki/sources/kc-readme-and-stability.md) | `l1` · `reference` | KC v1.4.6 总览、1.x 冻结契约（13 CLI/退出码/离线证明）、`vault-eval` 基准、9 大 AI Agent 通用安装、3-OS CI 与可选 Opt-In MCP Server 摘要。 |
| [WikiSkill 框架规范摘要](wiki/sources/kc-wikiskill-framework.md) | `l3` · `reference` | WikiSkill 论文 (arXiv:2608.27454) 三层解耦与非对称回滚规范摘要。 |
| [KC 核心技能与工作区规则摘要](wiki/sources/kc-core-skills-and-rules.md) | `l2` · `reference` | `rules/AGENTS.md` 与 5 个核心技能协议摘要（含 `v1.4.4–v1.4.5` 只读预览门禁）及上游 v0.2 残留实证。 |
| [KC 两层图谱评测基准摘要 (`vault-eval`)](wiki/sources/kc-benchmarks.md) | `l2` · `reference` | Layer A 离线 4-arm 消融、Layer B 实时 LLM 问答、100/500 节点规模压测、`make skill-eval` 技能行为基线与隐私隔离门禁一手摘要。 |
| [KC Cloud Run 多租户 MCP Server 摘要](wiki/sources/kc-cloudrun-mcp.md) | `l2` · `reference` | 多租户 GCS 隔离、5 种认证模式、9 个 MCP 工具、双向 SEP-1865 MCP App 与异步编译 Worker 一手摘要。 |

---

## 🏢 实体档案（`wiki/entities/`）

| 实体 | 深度 · Diátaxis | 核心定位 |
| :--- | :--- | :--- |
| [Open Knowledge Format (OKF)](wiki/entities/open-knowledge-format.md) | `l1` · `explanation` | 开放、厂商无关的 OKF v0.3 知识包规范与独立校验器仓库。 |
| [Google Cloud Knowledge Compiler (v1.4.6)](wiki/entities/knowledge-compiler.md) | `l1` · `explanation` | Google Cloud 开源本地优先 OKF v0.3 编译器、10 技能、13 CLI（含 `vault-eval`）、跨 9 大 AI Agent 安装、可选 Opt-In MCP 与 3D WebGL 图谱。 |

---

## 💡 核心概念与架构（`wiki/concepts/`）

| 概念 | 深度 · Diátaxis | 核心架构 / 论点 |
| :--- | :--- | :--- |
| [4-Layer OKF v0.3 Vault 架构](wiki/concepts/four-layer-okf-vault-architecture.md) | `l1` · `explanation` | Layer 0→3 四层编译栈与 `raw/` 提取伴生稿分层隔离。 |
| [控制面三件套：AGENTS.md vs. GEMINI.md vs. purpose.md](wiki/concepts/control-plane-agents-gemini-purpose.md) | `l2` · `explanation` | 交通指挥官、施工规范与战略指南针三大控制面正交分工。 |
| [单调信任、Actor 与 Fail-Closed 生命周期](wiki/concepts/monotonic-trust-and-lifecycle.md) | `l2` · `explanation` | `verified[].at >= generated.at` 单调信任、废弃链与 Fail-Closed `stale_after`。 |
| [三态事实纠偏扫改 (`vault-correct`)](wiki/concepts/tri-state-fact-correction-sweep.md) | `l2` · `howto` | `/vault-correct` 三态扫改、5 条硬护栏、语法遮罩与 SHA-256 原子 CAS。 |
| [WikiSkill 非对称回滚与技能演进](wiki/concepts/wikiskill-asymmetric-rollback.md) | `l3` · `explanation` | 回滚 `SKILL.md` 永不回滚 `skill-impact.md`、失败模式隔离与人工红线。 |
| [无状态 Okapi BM25、两档检索漏斗与联邦 DLP 共享](wiki/concepts/stateless-bm25-and-federated-sharing.md) | `l2` · `explanation` | 纯 stdlib BM25、1-hop 认识论图谱扩展（`--expand-hops 1`）、防注入围栏、两档检索漏斗与联邦 DLP。 |

---

## 🛠️ 工程模式与排坑（`wiki/patterns/`）

| 模式 | 深度 · Diátaxis | 摘要 |
| :--- | :--- | :--- |
| [CLI 人机权限边界、触发模式与核心参数速查](wiki/patterns/cli-permission-boundaries-and-params.md) | `l2` · `reference` | 13 CLI 人机权限边界（10 双用 vs. 1 CI 评测 `vault-eval` vs. 2 纯人工）、触发模式与 5 大 CLI 参数速查。 |
| [KC 工具链依赖矩阵、6 大局限与上游漂移](wiki/patterns/kc-toolchain-dependencies-and-limits.md) | `l2` · `howto` | 依赖降级矩阵、PDF 抽图丢失等 6 大局限与上游 v0.2 漂移矛盾 (`x-kc-contradicts`)。 |
| [防止 `GEMINI.md` 上游协议覆写与漂移](wiki/patterns/gemini-protocol-overwrite-and-guardrails.md) | `l2` · `howto` | 定制 `GEMINI.md` 误洗 5 项上游不变量的根因复盘与四道机械防复发防线。 |
| [多子代理 Map-Reduce 知识编译（Google Antigravity Orchestrator 模式）](wiki/patterns/multi-subagent-map-reduce-compilation.md) | `l2` · `howto` | Google Antigravity Orchestrator 模式下多路只读 Distiller 并行蒸馏 + 单写者入库校验实践。 |
| [Orchestrator 驱动会话蒸馏与净室发布模式（Google Antigravity Orchestrator 模式）](wiki/patterns/orchestrator-session-distillation-workflow.md) | `l2` · `howto` | Google Antigravity Orchestrator 模式下 `/distill-session` 日志取证、信任层爆炸半径控伤、净室双检与白名单发布实践。 |

---

## 🔬 顶层综合与决策（`wiki/synthesis/`）

| 综合文档 | 深度 · Diátaxis | 核心发现 |
| :--- | :--- | :--- |
| [KC 自举架构综合与开放论题审计](wiki/synthesis/kc-self-hosting-architecture-synthesis.md) | `l3` · `explanation` | 自举全景图、双消费面架构、上游漂移审计与 3 条 Open Theses 首轮验证。 |

---

## 🧭 运维与治理台账

- [人类学习门户 (L1→L2→L3)](README.md) · [战略锚点 (purpose.md)](purpose.md) · [Vault 契约 (GEMINI.md)](GEMINI.md) · [Wiki 子索引](wiki/index.md) · [技能演进台账 (skill-impact.md)](wiki/skill-impact.md) · [审计日志 (log.md)](log.md)
