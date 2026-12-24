---
title: "Knowledge Compiler Evaluation & Benchmarks Digest (vault-eval)"
type: source-summary
description: "Knowledge Compiler v1.4.6 可复现两层评测基准（vault-eval 与 make skill-eval）一手摘要：Layer A 离线 4-arm 消融、Layer B 实时 LLM 问答消融、100/500 节点规模压测、8 技能行为基线与隐私隔离门禁。"
created: "2026-12-14"
updated: "2026-12-24"
tags:
  - tool/knowledge-compiler
  - depth/l2-operations
  - diataxis/reference
status: stable
source_sha256: "866cba0826a90c7a15d84ddc3c3596268e15f4f9f56b91f4f9d39d496d672a0c"
sources:
  - id: kc-benchmarks
    resource: "/raw/kc-benchmarks.md"
    title: "Knowledge Compiler Evaluation & Benchmarks (docs/benchmarks.md)"
generated: { by: "knowledge-compiler/antigravity", at: "2026-12-24T04:00:00Z" }
x-kc-corroborates:
  - "/wiki/concepts/stateless-bm25-and-federated-sharing.md"
  - "/wiki/synthesis/kc-self-hosting-architecture-synthesis.md"
x-kc-complements:
  - "/wiki/sources/kc-readme-and-stability.md"
verified:
  - by: "human:author"
    at: "2026-12-24T04:11:09Z"
---

# 📥 Knowledge Compiler Evaluation & Benchmarks Digest (`vault-eval`)

## TL;DR
- **两层可复现评测框架**：`scripts/vault_eval.py` + `benchmarks/starter_vault_eval.json`（`schema_version: "1.0"`），严格基于净室 `examples/starter-vault/`（21 篇 wiki / 2 份 raw / 32 文件 / 295 边）与确定性合成库（`seed=42`，100/500 节点），绝不混入外部论文数据。[^kc-benchmarks]
- **Layer A 离线确定性消融（零 API Key / 零外部依赖）**：覆盖 5 类共 **36 条检索查询** + **16 条查重用例**（Precision/Recall/F1 均为 **100.0%**），`kc-graph-hybrid`（`--expand-hops 1`）将 Recall@1 推至 **96.8%**、MRR **0.984**、Deprecation Win **100.0%**、Epistemic Edge Discovery **100.0%**（p95 仅增 ~19 ms）。[^kc-benchmarks]
- **Layer B 端到端实时 LLM 消融（`--llm-eval`）**：在 Vertex AI `gemini-3.8-flash`（`temperature=0`，36 × 4 = 144 次调用）下采用确定性字符串/引用/拒答校验（无 LLM 自评），编译库 Required Fact Recall 达 **82.8%**（对比 `raw_only` **54.3%**、`closed_book` **0.0%**），合法路径引用率 **100.0%**、路径幻觉率 **0.0%**、域外拒答 **100.0%**。[^kc-benchmarks]
- **规模压测与 Fail-Closed 隐私隔离**：500 节点合成库仍保持 OKF v0.3 0 错误、Top-3 Token 压缩 **99.4%**（BM25 p95 `585.9 ms` / Hybrid `610.3 ms`）；`check_personal_vault_airgap` 硬阻断将个人库评测报告写入任意 Git 仓库（退出码 `2`）。[^kc-benchmarks]
- **技能契约与行为评测基线（`make skill-eval`）**：`scripts/skill_behavior_eval.py` 覆盖 **8 个核心 `SKILL.md` 工作流**，含 Layer 1 CI 严格基线门禁（零 API Key、`8` 契约 + `9` 隔离 CLI 用例 + `--strict-baseline-hashes` SHA-256 锁定，PR `#33` 后达 **100.0%**）与 Layer 2 可选真实 Agent 端到端 SxS（`--agent-cmd` / `--compare-git`）。[^kc-benchmarks]

## 评测语料与 CI 回归门禁

- **复现命令**：`make eval` 或直接调用 `python3 scripts/vault_eval.py --suite benchmarks/starter_vault_eval.json --scale-nodes 100,500`；支持 CI 阈值门禁（`--fail-below-mrr 0.94`、`--fail-below-multihop 0.90`、`--fail-below-dup-f1 0.90`、`--fail-below-deprecation-win 0.95`），退出码 `0` 通过 / `1` 回归失败 / `2` 参数或隔离校验失败。[^kc-benchmarks]
- **语料分布**：单跳事实（10）、多跳架构综合（10，不泄露第 2 跳文件名）、废弃事实卫生（6，用旧表名查询仍须让规范替代页压过 `deprecated` 陷阱）、矛盾与证明发现（5，`CONTRADICTS` 护栏 + `CORROBORATES` `Attested Computation` SQL 审计）、域外负样本（5）、预摄取查重（16，8 组近重复 + 8 组独立新主题）。[^kc-benchmarks]

## Layer A 4-Arm 消融与 Layer B 端到端实测

| 消融 Arm | 语料 | Recall@1 | MRR | Multi-Hop@5 | Deprecation Win | Epistemic Discovery | Fact Cov@3 | Live LLM Fact Recall | Live OOS Abstain |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `closed_book` | 无 | — | — | — | — | — | — | 0.0% | 100.0% |
| `raw-only-bm25` | `raw/` | — | — | — | — | — | 75.3% | 54.3% | 100.0% |
| `flat-markdown-bm25` | `wiki/` | 61.3% | 0.780 | 70.0% | 60.0% | 0.0% | 95.2% | — | — |
| `kc-bm25` (`hops=0`) | `wiki/` | 90.3% | 0.944 | 100.0% | 93.3% | 0.0% | 96.8% | **82.8%** | **100.0%** |
| `kc-graph-hybrid` (`hops=1`) | `wiki/` | **96.8%** | **0.984** | **100.0%** | **100.0%** | **100.0%** | **96.8%** | **82.8%** | **100.0%** |

- **三层增益拆解**：编译增益（`raw/` → `wiki/`，Fact Cov@3 `+21.5 pp`）、OKF 元数据与生命周期降权增益（`flat` → `kc-bm25`，Recall@1 `+29.0 pp`、Deprecation Win `+33.3 pp`）、1-hop 认识论图谱扩展增益（`kc-bm25` → `kc-graph-hybrid`，Recall@1 `96.8%`、Deprecation Win `100.0%`、Epistemic Discovery `100.0%`，且 Layer B p95 延迟更低：`9.99s` vs. `12.32s`）。[^kc-benchmarks]
- **诚实局限与两段式补齐机制**：Layer A 纯词法 BM25 的域外拒答率仅 **20.0%**（5 题中仅 1 题低于阈值 `OOS_SCORE_THRESHOLD = 2.5`，其余 4 题因 `clustering`、`mTLS`、`region` 等通用词撞词产生假阳性召回）。Layer B 并未改动 BM25 算法或引入向量库，而是通过**两段式分工**补齐至 **100.0%**——先由 `vault_query.search_vault(limit=3)` 粗筛召回 Top-3 完整 OKF 笔记（按 `=== FILE: <path> ===` 拼入 frontmatter 与正文，`kc_graph_hybrid` 另附 `=== EPISTEMIC GRAPH ALERTS ===`），再注入严格 Grounding System Prompt（要求仅依据上下文作答、未覆盖则明确拒答不得猜答），由 LLM（`temperature=0`）完成语义判别与拒答，最后用 `_ABSTENTION_MARKERS` 做确定性规则校验（无 LLM 自评）。[^kc-benchmarks] **落地注意**：上游 `skills/vault-query/SKILL.md` 目前并未内置显式域外拒答硬约束（Layer B 的 100% 拒答依赖 `vault_eval.py` 自带的 `system_prompt`）；日常使用时若要复现同等防猜答效果，建议将“未覆盖则明确声明无记录、禁止猜答”一次性写入库级 `GEMINI.md`（扩展区）或全局规则，无需每次提问手动追加。

## 合成规模压测（`seed=42`，零外部数据库）

| Wiki 笔记数 | 图谱节点 / 边 | OKF v0.3 Strict | Lint (ms) | Graph Build (ms) | BM25 p95 (ms) | Hybrid Warm p95 (ms) | Top-3 Token 压缩 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 100 | 107 / 520 | **PASS** (0 err) | 294.3 | 908.8 | 123.1 | 122.9 | **97.0%** |
| 500 | 507 / 2,580 | **PASS** (0 err) | 1,548.5 | 4,597.7 | 585.9 | 610.3 | **99.4%** |

## 技能契约与行为评测基线（`make skill-eval`）

- **工具链与覆盖面**：`scripts/skill_behavior_eval.py` + `benchmarks/skill_behavior_eval.json` + 锁定快照 `benchmarks/skill_behavior_baseline.json`，覆盖 **8 个核心 `SKILL.md` 工作流**（`vault-lint`、`vault-correct`、`vault-query`、`ingest`、`distill-session`、`vault-share`、`vault-pull`、`wikiskill`）。[^kc-benchmarks]
- **双层门禁**：Layer 1 CI 严格基线门禁（零 API Key、~3s）校验 `8` 份契约 + `9` 项合成 CLI 隔离用例并强制 `--strict-baseline-hashes`；Layer 2 可选真实 Agent CLI（`--agent-cmd`）与历史提交对照（`--compare-git`）。[^kc-benchmarks]
- **历史演进与 Live E2E Agent SxS（`17` 隔离任务，`2026-12-19`）**：
  - 确定性 17 项基线：`v1.1.3` `41.2%`（`0/8` 契约、`7/9` CLI）→ `v1.4.3` `47.1%`（`0/8`、`8/9`）→ `v1.4.4` `70.6%`（`3/8`、`9/9`）→ `v1.4.5` PR `#33` 后 **`100.0%`**（`8/8`、`9/9`）。[^kc-benchmarks]
  - Live SxS：`v1.1.3` `13/17`（76.5%）→ `v1.4.5` **`14/17`（82.4%，`+5.9 pp`）**；PR `#33` 前后 **`15/17`（88.2%，零回归）**，轮次 `229 → 224`、工具调用 `388 → 380`。[^kc-benchmarks]

[^kc-benchmarks]: Knowledge Compiler Evaluation & Benchmarks (`raw/kc-benchmarks.md`).

## 关联知识节点
- 源摘要：[KC README, STABILITY & pyproject Digest](kc-readme-and-stability.md)
- 实体：[Google Cloud Knowledge Compiler](../entities/knowledge-compiler.md)
- 概念：[Stateless BM25, Retrieval Funnel & Federated DLP Sharing](../concepts/stateless-bm25-and-federated-sharing.md)
- 模式：[CLI Permission Boundaries & Parameters](../patterns/cli-permission-boundaries-and-params.md)
- 综合：[KC Self-Hosting Architecture Synthesis](../synthesis/kc-self-hosting-architecture-synthesis.md)
