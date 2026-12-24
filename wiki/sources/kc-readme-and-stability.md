---
title: "Knowledge Compiler README, STABILITY & pyproject Digest"
type: source-summary
description: "Google Knowledge Compiler v1.4.6 官方总览、1.x 冻结稳定性契约（13 CLI / 退出码 / JSON / 断网证明）、可复现基准测试与可选 Opt-In MCP Server 摘要。"
created: "2026-12-08"
updated: "2026-12-24"
tags:
  - tool/knowledge-compiler
  - depth/l1-quickstart
  - diataxis/reference
status: stable
source_sha256: "282c8920724bc7a00e3bca3d875f7f810f3efcb752327dcb6108b8c715256ab6"
sources:
  - id: kc-readme
    resource: "/raw/kc-README.md"
    title: "Knowledge Compiler v1.4.6 README"
  - id: kc-stability
    resource: "/raw/kc-STABILITY.md"
    title: "Knowledge Compiler 1.x Stability Policy"
  - id: kc-pyproject
    resource: "/raw/kc-pyproject.toml"
    title: "Knowledge Compiler pyproject.toml"
generated: { by: "knowledge-compiler/antigravity", at: "2026-12-24T04:00:00Z" }
verified:
  - by: "human:author"
    at: "2026-12-14T02:44:10Z"
---

# 📥 Knowledge Compiler README, STABILITY & pyproject Digest

## TL;DR
- Google Cloud 开源（Apache-2.0，`v1.4.6`，Python `>=3.10`）：本地优先 OKF v0.3 编译器，含 **10 个可移植技能、13 个冻结 CLI（新增 `vault-eval`）、3 个默认关闭钩子、0 个默认自动拉起 MCP 服务器、60 FPS 3D WebGL 图谱侧栏**。[^kc-readme]
- 冻结退出码契约：`0` 合规成功、`1` 校验/Lint/评测阈值回归失败、`2` 参数/IO/SHA-256 CAS 并发冲突或个人库隔离校验错误。[^kc-stability]
- 零库内 `.sqlite` 污染：用纯内存 Okapi BM25 检索（支持 `--expand-hops 1` 1-hop 认识论图谱扩展）；运行态数据外置 `$XDG_STATE_HOME`（`0600` 权限）；提供 `socket.socket` 阻断离线单测证明。[^kc-stability]
- 依赖真相：`pyproject.toml` 声明唯一 core 依赖 `pyyaml>=6.0`（带内置兜底）+ 4 个可选提取依赖（`python-pptx` / `pypdf>=7.2.0,<8.0.0`（修复 `CVE-2026-150312`）/ `python-docx` / `openpyxl`），其中仅 PDF 无纯 stdlib 兜底。[^kc-pyproject]

## 核心条款与要点

- **4 类开箱即用消费者**：Generic OKF v0.3 Tools（`validate.py`, `okf-consume`, `viz.html`）、**9 大 AI Coding Agents**（`Antigravity`、`Gemini CLI`、`Claude Code`、`Cursor`、`GitHub Copilot`、`OpenAI Codex`、`OpenCode`、`Hermes Agent`、`OpenClaw`，通过原生 `plugin.json`、`gemini-extension.json`、`agentskills.io` `skills/` 与 `kc-install-plugin --agents auto|all|none|<list>` 覆盖 `~/.gemini/config/plugins/knowledge-compiler` 及 Windows NTFS junction 回退）、60 FPS WebGL Workbench（`127.0.0.1:8765`，支持无 GPU Linux VM 2D 降级、PageRank、1/2-hop BFS、内联 SVG Mermaid 与 `--export`）、Obsidian & GitHub。[^kc-readme]
- **`v1.4.4–v1.4.6` 稳定性与跨平台加固**：统一 OKF v0.3 §9 newest-first `log.md`（`okf.prepend_log_entry()`）；`vault-correct --apply` 在 v0.3 笔记原地递增 `generated.at` 触发 `stale_verification_notes`；跨 `sync_patterns`/`federation_provider`/`sanitize_check`/`vault_correct`/`vault_query`/`vault_lint` 集中强制 OKF v0.3 §3.1 保留 `index.md`/`log.md` 防护（`okf.RESERVED_BUNDLE_FILENAMES`）；`sanitize-check` 兼容 OKF v0.3 `generated: { by, at }`；Windows UTF-8 stdio 与 macOS 非阻塞 `LocalThreadingHTTPServer` 修复，CI 扩展为 Ubuntu/macOS/Windows 三平台矩阵。[^kc-readme][^kc-stability]
- **可复现两层图谱评测基准（`vault-eval` / `make eval`）**：零外部 API Key 的 Layer A 离线 4-arm 消融（`examples/starter-vault/` `36` 条检索 + `16` 条查重 + `100`/`500` 节点合成规模压测，含 `--fail-below-*` CI 门禁）与可选 Layer B 实时 `gemini-3.8-flash` 端到端问答（`--llm-eval`）。实测 `kc-graph-hybrid`（`--expand-hops 1`）达到 Recall@1 **96.8%**、MRR **0.984**、Deprecation Win **100.0%**、Epistemic Discovery **100.0%**、端到端 Fact Recall **82.8%**（`100%` 合法引用，对比 `raw-only-bm25` `54.3%` 与 `closed_book` `0.0%`）；查重 F1 **100.0%**；渐进索引 Token 节省 **95.2%**（`starter-vault`）至 **99.4%**（`500` 节点）。[^kc-readme][^kc-stability]
- **可选 Opt-In MCP Server（零默认拉起）**：基础插件零根级 `mcp.json`，保持 100% 本地离线；`deploy/cloudrun-mcp/` 提供两套 Agent Plugins 1.0.0 (`mcp.schema.json`) 模板——本地零依赖 `stdio`（`mcp.local.json` / `scripts/mcp_stdio.py`）与多租户隔离 Cloud Run `streamable-http`（`mcp.remote.json`，版本化 GCS Managed Folders + Fail-Closed 认证 `iam_single_tenant`/`oauth_jwt`/`google_oauth`/`iap`）。两种传输共享同一组 5 个只读工具（`kc_list_notes`、`kc_query_vault`、`kc_read_note`、`kc_lint_vault`、`kc_get_graph_summary`），Cloud Run 另支持双向 SEP-1865 Interactive MCP App（`ui://knowledge-compiler/graph-explorer`）、受加固 `kc_write_note`/`kc_capture_raw` 与默认关闭的异步 GCS `compiler_worker.py`。[^kc-readme]
- **参考基线库**：`examples/starter-vault/`（21 篇概念 / 32 文件 / 434 条相对 `.md` 链接 / 0 条正文 wikilink / 57 条 `x-kc-*` 边 / 10 张 Mermaid / 33 张 GFM 表格），通过上游 `validate.py --strict`（0 errors, 0 warnings, 0 info）。[^kc-readme]
- **不可自动篡改的保护文件**：`GEMINI.md`、`AGENTS.md`、`CLAUDE.md`、`purpose.md`、任意位置 `SKILL.md`、`hooks.json`、`plugin.json`、`index.md`、`wiki/skill-impact.md`、点目录与 `raw/`、`wiki/sources/`、`log.md` 历史条目。[^kc-stability]

[^kc-readme]: Knowledge Compiler v1.4.6 README (`raw/kc-README.md`).
[^kc-stability]: Knowledge Compiler 1.x Stability Policy (`raw/kc-STABILITY.md`).
[^kc-pyproject]: Knowledge Compiler `pyproject.toml` (`raw/kc-pyproject.toml`).

## 关联知识节点
- 实体：[Knowledge Compiler](../entities/knowledge-compiler.md)
- 概念：[4-Layer OKF v0.3 Vault Architecture](../concepts/four-layer-okf-vault-architecture.md) · [Tri-State Fact Correction Sweep](../concepts/tri-state-fact-correction-sweep.md)
- 模式：[CLI Permission Boundaries & Parameters](../patterns/cli-permission-boundaries-and-params.md) · [KC Toolchain Dependencies & Limitations](../patterns/kc-toolchain-dependencies-and-limits.md)
