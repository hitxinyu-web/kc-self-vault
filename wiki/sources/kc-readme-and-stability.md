---
title: "Knowledge Compiler README, STABILITY & pyproject Digest"
type: source-summary
description: "Google Knowledge Compiler v1.3.2 官方总览、1.x 冻结稳定性契约（12 CLI / 退出码 / JSON / 断网证明）与 pyproject.toml 依赖清单摘要。"
created: "2026-12-08"
updated: "2026-12-08"
tags:
  - tool/knowledge-compiler
  - depth/l1-quickstart
  - diataxis/reference
status: stable
source_sha256: "594120a616a1c2cda2c78079b520561aec355cdc63533fa5c2cf32fb4982617c"
sources:
  - id: kc-readme
    resource: "/raw/kc-README.md"
    title: "Knowledge Compiler v1.3.2 README"
  - id: kc-stability
    resource: "/raw/kc-STABILITY.md"
    title: "Knowledge Compiler 1.x Stability Policy"
  - id: kc-pyproject
    resource: "/raw/kc-pyproject.toml"
    title: "Knowledge Compiler pyproject.toml"
generated: { by: "knowledge-compiler/antigravity", at: "2026-12-08T12:52:00Z" }
---

# 📥 Knowledge Compiler README, STABILITY & pyproject Digest

## TL;DR
- Google Cloud 开源（Apache-2.0，`v1.3.2`，Python `>=3.10`）：本地优先 OKF v0.3 编译器，含 **10 个可移植技能、12 个冻结 CLI、3 个默认关闭钩子、60 FPS 3D WebGL 图谱侧栏**。[^kc-readme]
- 冻结退出码契约：`0` 合规成功、`1` 校验/Lint 失败、`2` 参数/IO/SHA-256 CAS 并发冲突。[^kc-stability]
- 零库内 `.sqlite` 污染：用纯内存 Okapi BM25 检索；运行态数据外置 `$XDG_STATE_HOME`（`0600` 权限）；提供 `socket.socket` 阻断离线单测证明。[^kc-stability]
- 依赖真相：`pyproject.toml` 声明唯一 core 依赖 `pyyaml>=6.0`（带内置兜底）+ 4 个可选提取依赖（`python-pptx` / `pypdf` / `python-docx` / `openpyxl`），其中仅 PDF 无纯 stdlib 兜底。[^kc-pyproject]

## 核心条款与要点

- **4 类开箱即用消费者**：Generic OKF v0.3 Tools（`validate.py`, `okf-consume`, `viz.html`）、AI Coding Agents（Antigravity, Gemini CLI, Claude Code, Codex, Cursor）、60 FPS WebGL Workbench（`127.0.0.1:8765`，支持无 GPU Linux VM 2D 降级、PageRank、1/2-hop BFS、内联 SVG Mermaid 与 `--export`）、Obsidian & GitHub。[^kc-readme]
- **参考基线库**：`examples/starter-vault/`（21 篇概念 / 32 文件 / 434 条相对 `.md` 链接 / 0 条正文 wikilink / 57 条 `x-kc-*` 边 / 10 张 Mermaid / 33 张 GFM 表格），通过上游 `validate.py --strict`（0 errors, 0 warnings, 0 info）。[^kc-readme]
- **不可自动篡改的保护文件**：`GEMINI.md`、`AGENTS.md`、`CLAUDE.md`、`purpose.md`、任意位置 `SKILL.md`、`hooks.json`、`plugin.json`、`index.md`、`wiki/skill-impact.md`、点目录与 `raw/`、`wiki/sources/`、`log.md` 历史条目。[^kc-stability]

[^kc-readme]: Knowledge Compiler v1.3.2 README (`raw/kc-README.md`).
[^kc-stability]: Knowledge Compiler 1.x Stability Policy (`raw/kc-STABILITY.md`).
[^kc-pyproject]: Knowledge Compiler `pyproject.toml` (`raw/kc-pyproject.toml`).

## 关联知识节点
- 实体：[Knowledge Compiler](../entities/knowledge-compiler.md)
- 概念：[4-Layer OKF v0.3 Vault Architecture](../concepts/four-layer-okf-vault-architecture.md) · [Tri-State Fact Correction Sweep](../concepts/tri-state-fact-correction-sweep.md)
- 模式：[CLI Permission Boundaries & Parameters](../patterns/cli-permission-boundaries-and-params.md) · [KC Toolchain Dependencies & Limitations](../patterns/kc-toolchain-dependencies-and-limits.md)
