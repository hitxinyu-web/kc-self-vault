---
okf_version: "0.3"
title: "kc-self-vault Master Index"
description: "Self-hosted OKF v0.3 knowledge vault compiling Google Knowledge Compiler (v1.3.2) and Open Knowledge Format (OKF v0.3) specifications, architecture, CLI contracts, and boundaries."
---

# 🗂️ Master Index (`kc-self-vault`)

Agent progressive-disclosure catalog for **`kc-self-vault`** (for human L1→L2→L3 learning paths, see [README.md](README.md)).

---

## 📥 Ingested Sources (`wiki/sources/`)

| Source | Depth / Diátaxis | Summary |
| :--- | :--- | :--- |
| [Open Knowledge Format (OKF v0.3) Specification Digest](wiki/sources/okf-v03-spec.md) | `l3` · `reference` | OKF v0.3 原典五大认识论支柱、RFC 3986 链接与 Actor 规范摘要。 |
| [Knowledge Compiler README, STABILITY & pyproject Digest](wiki/sources/kc-readme-and-stability.md) | `l1` · `reference` | KC v1.3.2 总览、1.x 冻结契约（12 CLI/退出码/离线证明）与依赖清单摘要。 |
| [WikiSkill Framework Specification Digest](wiki/sources/kc-wikiskill-framework.md) | `l3` · `reference` | WikiSkill 论文 (arXiv:2608.27454) 三层解耦与非对称回滚规范摘要。 |
| [KC Core Skills & Workspace Rules Digest](wiki/sources/kc-core-skills-and-rules.md) | `l2` · `reference` | `rules/AGENTS.md` 与 5 个核心技能协议摘要及上游 v0.2 残留实证。 |

---

## 🏢 Entity Dossiers (`wiki/entities/`)

| Entity | Depth / Diátaxis | Summary |
| :--- | :--- | :--- |
| [Open Knowledge Format (OKF)](wiki/entities/open-knowledge-format.md) | `l1` · `explanation` | 开放、厂商无关的 OKF v0.3 知识包规范与独立校验器仓库。 |
| [Google Cloud Knowledge Compiler (v1.3.2)](wiki/entities/knowledge-compiler.md) | `l1` · `explanation` | Google Cloud 开源本地优先 OKF v0.3 编译器、10 技能、12 CLI 与 3D WebGL 图谱。 |

---

## 💡 Core Concepts & Architectures (`wiki/concepts/`)

| Concept | Depth / Diátaxis | Key Architecture / Thesis |
| :--- | :--- | :--- |
| [4-Layer OKF v0.3 Vault Architecture](wiki/concepts/four-layer-okf-vault-architecture.md) | `l1` · `explanation` | Layer 0→3 四层编译栈与 `raw/` 提取伴生稿分层隔离。 |
| [Control Plane: AGENTS.md vs. GEMINI.md vs. purpose.md](wiki/concepts/control-plane-agents-gemini-purpose.md) | `l2` · `explanation` | 交通指挥官、施工规范与战略指南针三大控制面正交分工。 |
| [Monotonic Trust, Actors & Fail-Closed Lifecycle](wiki/concepts/monotonic-trust-and-lifecycle.md) | `l2` · `explanation` | `verified[].at >= generated.at` 单调信任、废弃链与 Fail-Closed `stale_after`。 |
| [Tri-State Fact Correction Sweep](wiki/concepts/tri-state-fact-correction-sweep.md) | `l2` · `howto` | `/vault-correct` 三态扫改、5 条硬护栏、语法遮罩与 SHA-256 原子 CAS。 |
| [WikiSkill Asymmetric Rollback & Skill Evolution](wiki/concepts/wikiskill-asymmetric-rollback.md) | `l3` · `explanation` | 回滚 `SKILL.md` 永不回滚 `skill-impact.md`、失败模式隔离与人工红线。 |
| [Stateless Okapi BM25, Retrieval Funnel & Federated DLP Sharing](wiki/concepts/stateless-bm25-and-federated-sharing.md) | `l2` · `explanation` | 纯 stdlib BM25 降权与 `<untrusted-snippet>` 围栏、两档检索漏斗与联邦 DLP。 |

---

## 🛠️ Architectural Patterns (`wiki/patterns/`)

| Pattern | Depth / Diátaxis | Summary |
| :--- | :--- | :--- |
| [CLI Permission Boundaries, Trigger Modes & Core Parameters](wiki/patterns/cli-permission-boundaries-and-params.md) | `l2` · `reference` | 12 CLI 人机权限边界（10 双用 vs. 2 纯人工）、触发模式与 4 大 CLI 参数速查。 |
| [KC Toolchain Dependencies, Limitations & Upstream Drift](wiki/patterns/kc-toolchain-dependencies-and-limits.md) | `l2` · `howto` | 依赖降级矩阵、PDF 抽图丢失等 6 大局限与上游 v0.2 漂移矛盾 (`x-kc-contradicts`)。 |

---

## 🔬 Compound Synthesis (`wiki/synthesis/`)

| Synthesis Document | Depth / Diátaxis | Key Findings |
| :--- | :--- | :--- |
| [KC Self-Hosting Architecture Synthesis & Open Theses Audit](wiki/synthesis/kc-self-hosting-architecture-synthesis.md) | `l3` · `explanation` | 自举全景图、双消费面架构、上游漂移审计与 3 条 Open Theses 首轮验证。 |

---

## 🧭 Operations & Governance Ledgers

- [Human Learning Portal (L1→L2→L3)](README.md) · [Vault Teleology](purpose.md) · [Vault Schema & Writing Contract](GEMINI.md) · [Wiki Sub-Index](wiki/index.md) · [Skill Impact Ledger](wiki/skill-impact.md) · [Activity Log](log.md)
