---
title: "Vault 战略锚点与目的论 (kc-self-vault)"
type: meta
created: "2026-12-08"
updated: "2026-12-08"
tags:
  - meta/teleology
  - strategy/architecture
  - tool/knowledge-compiler
  - standard/okf
status: stable
---

# 🎯 Vault 战略锚点与目的论（`kc-self-vault`）

本文件作为 **Layer 0 战略锚点（Teleology Anchor）**，供 Agent 在执行 `/ingest`、`/vault-query` 与 `/wikiskill` 时对齐上下文与演进边界。

## 📦 资产卷定位与净室边界

- **定位**：**Google Knowledge Compiler (v1.3.2) × Open Knowledge Format (OKF v0.3) 自举参考知识卷（Self-Hosting Vault）**——用 Knowledge Compiler 编译它自身的规范、架构、技能、CLI 契约与能力边界。
- **人机双消费面设计**：底层单一权威 `wiki/` 图谱同时服务于 **AI Agent**（经 `index.md`、`purpose.md`、纯内存 BM25 `vault-query` 与 `x-kc-*` 边）和 **人类学习者**（经 `README.md` L1→L2→L3 路线图、`depth/*` × `diataxis/*` 双标签与 3D WebGL 图谱）。
- **可见性与净室红线**：100% 公开净室开源知识（`Apache-2.0`），零私有组织信息、零企业域名、零本机绝对路径、零密钥凭证。

## 🏢 活跃项目与推进方向（Active Projects）
| 项目 / 方向 | 负责人 | 战略焦点 | 目标架构 |
| :--- | :--- | :--- | :--- |
| **KC 自举百科（Bootstrapping）** | 开源维护者 | 将 KC v1.3.2 + OKF v0.3 编译为可验证的人机双友好 OKF v0.3 知识包 | OKF v0.3 · RFC 3986 相对 `.md` 链接 · 5 类 `x-kc-*` 边 |
| **联邦参考模式中心** | 社区 / 下游卷 | 为下游私有业务卷提供零泄露的 `--patterns-path` 联邦检索参考仓 | `$OKF_PATTERNS_PATH` · Fail-Closed DLP · GitHub Pages 3D 图谱 |

## 🏛 核心架构支柱（Core Architectural Pillars）
1. **协议与实现解耦**：清晰区分 `open-knowledge-format`（厂商无关的 OKF v0.3 规范）与 `knowledge-compiler`（本地优先编译器工具链）。
2. **写入确定性与可验证信任**：坚守 `raw/` 不可变、`vault-correct` 三态 CAS 扫改、单调信任（`verified[].at >= generated.at`）、Fail-Closed 鲜度判定与套接字级离线证明。
3. **诚实边界与源码实证**：如实记录上游漂移（如 `ingest/SKILL.md` 滞留 v0.2）与真实能力局限（如 PDF 纯文本抽取无 OCR/图片解包、纯词法 BM25）。

## 🔬 开放可证伪论题（Open Investigative Theses）
- **Thesis 1（自举闭环实用性）**：自举编译后的 `kc-self-vault` 通过 `vault-query` 与 `vault-graph`，能否比直接翻阅 130 个源码文件更快、更准地回答架构、CLI 参数与排坑问题？
- **Thesis 2（上游漂移显性化）**：能否用 `x-kc-contradicts` 机读认识论边，清晰暴露上游仓库内部真实存在的版本漂移（`ingest/SKILL.md` 写 `OKF v0.2` vs. `STABILITY.md` 与 `init_vault.py` 写 `OKF v0.3`）？
- **Thesis 3（跨卷联邦零基建复用）**：通过三重门禁（`vault_lint --strict` + 上游 `validate.py` + `sanitize_check --strict`）后，本卷能否零改造直接作为下游私有卷的 `--patterns-path` 参与 `--federated` 检索？
