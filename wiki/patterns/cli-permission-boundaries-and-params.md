---
title: "Pattern: CLI Permission Boundaries, Trigger Modes & Core Parameters"
type: pattern
description: "13 个冻结 CLI 的人机路由权限边界（10 人机双用 vs. 1 CLI/CI 评测专用 vault-eval vs. 2 纯人工运维）、10 技能触发分类、核心 CLI 参数速查与退出码契约 (0/1/2)。"
created: "2026-12-08"
updated: "2026-12-24"
tags:
  - tool/knowledge-compiler
  - depth/l2-operations
  - diataxis/reference
status: stable
sources:
  - id: kc-stability
    resource: "/raw/kc-STABILITY.md"
  - id: kc-readme
    resource: "/raw/kc-README.md"
generated: { by: "knowledge-compiler/antigravity", at: "2026-12-24T04:00:00Z" }
x-kc-complements:
  - "/wiki/concepts/control-plane-agents-gemini-purpose.md"
  - "/wiki/concepts/tri-state-fact-correction-sweep.md"
  - "/wiki/concepts/stateless-bm25-and-federated-sharing.md"
verified:
  - by: "human:author"
    at: "2026-12-14T02:44:11Z"
---

# 🛠️ Pattern: CLI Permission Boundaries, Trigger Modes & Core Parameters

## TL;DR
- **13 个冻结 CLI 的人机权限红线**：**10 个为人机双用**（人/CI 可直跑且由对应 Skill 路由，例如 `vault-init` 由 `/knowledge-compiler` 路由）；**1 个为 CLI/CI 评测专用（`vault-eval`，`v1.4.3` 新增，0 Skill 路由）**；唯独 **`vault-hooks`** 与 **`kc-install-plugin`** 为 **纯人工/运维敏感 CLI（0 个 Skill 路由）**，防止 Agent 私自装插件或开关后台钩子。[^kc-stability]
- **10 个技能触发模式**：3 个支持轻量只读/预览联动（`/vault-lint` 只读检查、`/vault-correct` 仅 Plan/Diff 预览且需用户显式确认才可 `--apply`、`/vault-query` 轻量查 `index.md`），7 个需人类主动触发（`/knowledge-compiler`、`/ingest`、`/distill-session`、`/vault-graph`、`/vault-share`、`/vault-pull`、`/wikiskill`）；PR `#33` 同时禁止 `/distill-session` 与 `/vault-share` 在未获显式授权时自动 `git push` 或 `--open-pr`。
- **冻结退出码（`0 / 1 / 2`）**：`0` 成功合规、`1` 校验/Lint/评测阈值回归（`--fail-below-*`）失败、`2` 参数/IO/SHA-256 CAS 并发冲突或评测固件/个人库隔离校验错误。[^kc-stability]

## 适用场景
当团队需要明确“哪些动作允许交给 Agent 自动跑、哪些必须人类在终端拍板”，或速查核心 CLI 参数与标准提示词时使用。

## 症状/参数速查矩阵

### 1. 13 个冻结 CLI 路由归属表
| CLI 命令 | 谁来调用 / 路由自哪个 Skill | 核心职责 |
| :--- | :--- | :--- |
| `vault-init` | 人 / CI / `/knowledge-compiler` | 幂等初始化 OKF v0.3 空骨架 |
| `vault-extract` | 人 / CI / `/ingest`, `/knowledge-compiler` | 多模态提取至 `raw/`（SHA-256 缓存） |
| `vault-lint` | 人 / CI / 9 个写入/查询技能 | 体检、迁移、修复与 `--approve-human` 升层 |
| `vault-correct` | 人 / CI / `/vault-correct`, `/distill-session`, `/vault-query` | 三态事实扫改 + SHA-256 CAS |
| `vault-query` | 人 / CI / `/vault-query`, `/ingest`, `/distill-session`, `/vault-correct`, `/vault-pull` | 纯内存 BM25 检索、1-hop 认识论扩展（`--expand-hops 1`）与 `--check-duplicate` |
| `vault-eval` | 人 / CI（`make eval`，0 Skill 路由） | 两层可复现检索/认识论/查重/合成规模评测与 CI 回归门禁（另配 `make skill-eval` / `scripts/skill_behavior_eval.py` 行为门禁，不增加冻结 CLI 数） |
| `vault-graph` | 人 / `/vault-graph`, `/vault-lint` | 60 FPS WebGL 服务（`127.0.0.1:8765`）与 `--export` |
| `vault-sync-patterns` | 人 / CI / `/vault-share`, `/vault-pull`, `/distill-session` | 共享模式仓 `audit/sanitize/share(--open-pr)/pull` |
| `vault-sanitize-check` | 人 / CI / `/vault-share`, `/distill-session` | Fail-Closed DLP 门禁扫描 |
| `vault-analyze-trace` | 人 / `/wikiskill` | 仓外（0700/0600）脱敏报错轨迹分析 |
| `vault-wikiskill-eval` | 人 / CI / `/wikiskill` | 离线非对称回滚评测与 `skill-impact.md` 更新 |
| **`vault-hooks`** | **仅限人工/运维（0 Skill 路由）** | 显式开关 3 个默认关闭钩子（`v1.4.5` 优先定位已安装的 `~/.gemini/config/plugins/knowledge-compiler`） |
| **`kc-install-plugin`** | **仅限人工/运维（0 Skill 路由）** | 安装/同步至 `~/.gemini/config/plugins/knowledge-compiler`，通过 `--agents auto|all|none|<list>` 链接 9 大宿主（Windows NTFS junction 回退） |

### 2. 核心 5 大 CLI 高频参数速查
- **`vault-query`**：`--vault` · `--limit`（默认 10）· `--expand-hops 1`（1-hop 认识论图谱扩展，默认 `0`）· `--include-raw`（`0.7x` + `<untrusted-snippet>`）· `--federated` · `--patterns-path` · `--check-duplicate` · `--json`
- **`vault-eval`**：`--suite` · `--scale-nodes`（`100`/`500` 合成压测）· `--llm-eval`（可选实时 `gemini-3.8-flash` 端到端 QA）· `--fail-below-*`（CI 阈值回归门禁）· `--json`
- **`vault-lint`**：`--strict` · `--strict-drift` · `--fix` · `--migrate-sources` · `--migrate-v03` · `--portable-links` · `--approve-human <NOTE> [--actor human:<id>]` · `--mentions` · `--dedup-manifest` / `--apply-manifest` · `--check-okf-upstream` · `--json`
- **`vault-correct`**：`--stale / -s`（必填）· `--target / -t` · `--replacement / -r` · `--vault-path / -p` · `--dry-run / -n`（默认）· `--apply`（CAS 落盘）· `--auto` · `--json`
- **`vault-graph`**：`--serve` · `--host` · `--port`（默认 8765）· `--export [PATH]` · `--sidecar` · `--json`

## 预防不变量
- 永远先跑默认只读预览（`vault-correct` 不加 `--apply`），确认统一 Diff 后再落盘；
- 永远保留 `vault-hooks` 与 `kc-install-plugin` 的人工终端操作边界，不写入自动化 Skill。

[^kc-stability]: `raw/kc-STABILITY.md` §2.
[^kc-readme]: `raw/kc-README.md`.

## 关联知识节点
- 源摘要：[KC README, STABILITY & pyproject Digest](../sources/kc-readme-and-stability.md)
- 概念：[Control Plane: AGENTS.md vs. GEMINI.md vs. purpose.md](../concepts/control-plane-agents-gemini-purpose.md) · [Tri-State Fact Correction Sweep](../concepts/tri-state-fact-correction-sweep.md) · [Stateless BM25 & Federated Sharing](../concepts/stateless-bm25-and-federated-sharing.md)
