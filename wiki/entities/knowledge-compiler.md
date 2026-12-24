---
title: "Google Cloud Knowledge Compiler (v1.4.6)"
type: entity
description: "Google Cloud 开源的本地优先 OKF v0.3 知识编译器插件与 CLI 套件：10 技能、13 冻结 CLI（含 vault-eval）、3 可选钩子、可选 Opt-In MCP Server 与 60 FPS 3D WebGL 图谱工作台。"
created: "2026-12-08"
updated: "2026-12-24"
tags:
  - tool/knowledge-compiler
  - depth/l1-quickstart
  - diataxis/explanation
status: stable
sources:
  - id: kc-readme
    resource: "/raw/kc-README.md"
  - id: kc-stability
    resource: "/raw/kc-STABILITY.md"
  - id: kc-pyproject
    resource: "/raw/kc-pyproject.toml"
  - id: kc-benchmarks
    resource: "/raw/kc-benchmarks.md"
  - id: kc-cloudrun-mcp
    resource: "/raw/kc-cloudrun-mcp-README.md"
generated: { by: "knowledge-compiler/antigravity", at: "2026-12-24T04:00:00Z" }
x-kc-extends:
  - "/wiki/entities/open-knowledge-format.md"
verified:
  - by: "human:author"
    at: "2026-12-24T04:11:08Z"
---

# 🏢 Google Cloud Knowledge Compiler (v1.4.6)

## TL;DR
- **定位**：将 Karpathy 的 compiled LLM-Wiki 范式工程化的本地优先编译器（Apache-2.0），在 [Open Knowledge Format](open-knowledge-format.md)（OKF v0.3）之上提供完整编译、检索、评测、纠偏、可视化与技能进化闭环。[^kc-readme]
- **冻结封装面（1.x）**：10 个可移植 `SKILL.md`、13 个 `vault-*` / `kc-*` CLI（含 `vault-eval`，退出码 `0/1/2`）、3 个默认关闭生命周期钩子、0 个默认自动拉起 MCP 服务器、1 个零 CDN 60 FPS WebGL 3D 侧栏。[^kc-stability]
- **隐私与离线证明**：零库内 `.sqlite` 污染，内置 `socket.socket` 阻断发布门禁单测，100% 本地默认运行；团队协作可按需启用 `deploy/cloudrun-mcp/` 下的本地 `stdio` 或租户隔离 Cloud Run MCP 模板。[^kc-readme]
- **跨宿主兼容**：覆盖 **9 大 AI Coding Agents**——`Antigravity`（原生 `plugin.json`）、`Gemini CLI`（原生 `gemini-extension.json`）、`Claude Code`、`Cursor`、`GitHub Copilot`、`OpenAI Codex`、`OpenCode`、`Hermes Agent`、`OpenClaw`（`agentskills.io` `skills/` + `kc-install-plugin`）。[^kc-readme]

## 定位与核心组件
- **提取与编译**：`vault-extract`（纯 stdlib OOXML 降级 + SHA-256 缓存）+ `/ingest`（两阶段编译）+ `/distill-session`（会话蒸馏）。
- **治理与安全**：`vault-lint`（OKF 体检与 `--approve-human`）+ `vault-correct`（三态 CAS 事实扫改）+ `vault-sanitize-check`（Fail-Closed DLP 门禁）；`v1.4.6` 集中强制 OKF v0.3 §3.1 保留 `index.md`/`log.md` 防护并提供 Linux/macOS/Windows 3-OS CI。
- **检索、评测与可视化**：`vault-query`（纯 stdlib 手写 Okapi BM25 + 可选 `--expand-hops 1` 1-hop 认识论图谱扩展）+ `vault-eval`（两层可复现 4-arm 消融/查重/规模评测与 CI 回归门禁）+ `make skill-eval`（`scripts/skill_behavior_eval.py` 8 技能行为评测 CI 基线）+ `vault-graph`（2D/3D WebGL + 内联 SVG Mermaid + `--export` 单文件离线导出）。
- **可选 Opt-In MCP 与团队托管**：默认零自动拉起 MCP；提供本地零依赖 `stdio`（`scripts/mcp_stdio.py`）与自托管多租户 Cloud Run `streamable-http`（5 个共享只读工具、双向 SEP-1865 Interactive MCP App、受加固 `kc_write_note`/`kc_capture_raw` 及默认关闭的异步 GCS `compiler_worker.py`）。
- **技能进化**：`/wikiskill`（`vault-analyze-trace` + `vault-wikiskill-eval` 非对称回滚）。

## 边界与实证
- **已知边界**：PDF 提取仅抽纯文本（无图片解包与 OCR）；纯词法 BM25 缺语义向量召回且词法拒答率仅 `20%`（需端到端 LLM 实现 `100%` 域外拒答）；`v1.4.4–v1.4.6` 上游已将 `vault-correct`/`distill-session` 升至 `OKF v0.3/v0.2` 并对齐 OKF v0.3 §9 `log.md`，但 `ingest/SKILL.md` 与 `vault-query/SKILL.md` 仍保留 `OKF v0.2` 且 `ingest/SKILL.md` 对 `x-kc-` 仍为 0 命中。详见 [KC Toolchain Dependencies & Limitations](../patterns/kc-toolchain-dependencies-and-limits.md)。

[^kc-readme]: `raw/kc-README.md`.
[^kc-stability]: `raw/kc-STABILITY.md`.

## 关联知识节点
- 源摘要：[KC README, STABILITY & pyproject Digest](../sources/kc-readme-and-stability.md) · [KC Benchmarks Digest (`vault-eval`)](../sources/kc-benchmarks.md) · [KC Cloud Run MCP Server Digest](../sources/kc-cloudrun-mcp.md)
- 实体：[Open Knowledge Format](open-knowledge-format.md)
- 概念：[4-Layer OKF v0.3 Vault Architecture](../concepts/four-layer-okf-vault-architecture.md) · [WikiSkill Asymmetric Rollback](../concepts/wikiskill-asymmetric-rollback.md)
- 模式：[CLI Permission Boundaries & Parameters](../patterns/cli-permission-boundaries-and-params.md) · [KC Toolchain Dependencies & Limitations](../patterns/kc-toolchain-dependencies-and-limits.md)
