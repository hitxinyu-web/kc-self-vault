# 🧠 `kc-self-vault` — Google Knowledge Compiler (v1.4.6) × OKF v0.3 Self-Hosting Wiki

> 📖 **[全屏 Markdown 知识门户 → hitxinyu-web.github.io/kc-self-vault](https://hitxinyu-web.github.io/kc-self-vault/)** · 🌐 **[60 FPS 3D WebGL 知识图谱 → /graph.html](https://hitxinyu-web.github.io/kc-self-vault/graph.html)** · `OKF v0.3` · `Apache-2.0`
>
> **用 [GoogleCloudPlatform/knowledge-compiler](https://github.com/GoogleCloudPlatform/knowledge-compiler) (`v1.4.6`) 自举编译它自身与上游协议 [open-knowledge-format/open-knowledge-format](https://github.com/open-knowledge-format/open-knowledge-format) (`OKF v0.3`)**。
>
> 本仓库采用 **「单一权威图谱 + 人机双消费面」** 设计：底层 `wiki/` 20 篇原子笔记（加 1 份技能演进账本）同时服务于 **AI Agent（经 `index.md` + `purpose.md` + BM25 `vault-query --expand-hops 1`）** 与 **人类学习者（经本页 L1 → L2 → L3 路线图与 3D WebGL 图谱）**，零重复正文、零私有信息、通过 `vault-lint --strict` + 上游 OKF `validate.py --strict` + DLP 三重门禁。

---

## 🧭 人类渐进学习路线图（L1 → L2 → L3 · Diátaxis × 深度分层）

*以下路线图只做结构编排，全部链接直达底层单一权威 `wiki/` 笔记（每篇顶部均配 3–5 条 `TL;DR`）：*

### 🟢 L1 · 快速上手层（15 min · 建立心智模型与体感）
1. **分清协议与工具**：[Open Knowledge Format (OKF)](wiki/entities/open-knowledge-format.md) vs. [Google Cloud Knowledge Compiler (v1.4.6)](wiki/entities/knowledge-compiler.md)
2. **看懂四层编译栈**：[4-Layer OKF v0.3 Vault Architecture](wiki/concepts/four-layer-okf-vault-architecture.md)（含 `raw/` 提取伴生稿分层辨析）
3. **官方总览速查**：[KC README, STABILITY & pyproject Digest](wiki/sources/kc-readme-and-stability.md)

### 🔵 L2 · 深度功能与治理层（30–45 min · 工程实战与排坑）
4. **控制面三件套**：[Control Plane: AGENTS.md vs. GEMINI.md vs. purpose.md](wiki/concepts/control-plane-agents-gemini-purpose.md)
5. **信任单调性与生命周期**：[Monotonic Trust, Actors & Fail-Closed Lifecycle (OKF v0.3)](wiki/concepts/monotonic-trust-and-lifecycle.md)
6. **三态事实扫改**：[Tri-State Fact Correction Sweep (`vault-correct`)](wiki/concepts/tri-state-fact-correction-sweep.md)
7. **检索漏斗与联邦脱敏**：[Stateless Okapi BM25, Retrieval Funnel & Federated DLP Sharing](wiki/concepts/stateless-bm25-and-federated-sharing.md)
8. **权限边界与参数字典**：[Pattern: CLI Permission Boundaries, Trigger Modes & Core Parameters](wiki/patterns/cli-permission-boundaries-and-params.md)
9. **依赖矩阵与 6 大局限**：[Pattern: KC Toolchain Dependencies, Limitations & Upstream Drift](wiki/patterns/kc-toolchain-dependencies-and-limits.md)（含真实上游 `x-kc-contradicts` 矛盾捕获）
10. **核心技能原文摘要与工程防线**：[KC Core Skills & Workspace Rules Digest](wiki/sources/kc-core-skills-and-rules.md) · [Pattern: Preventing GEMINI.md Overwrite & Drift](wiki/patterns/gemini-protocol-overwrite-and-guardrails.md) · [Pattern: Multi-Subagent Map-Reduce Compilation (Google Antigravity Orchestrator)](wiki/patterns/multi-subagent-map-reduce-compilation.md) · [Pattern: Orchestrator-Driven Session Distillation (Google Antigravity Orchestrator)](wiki/patterns/orchestrator-session-distillation-workflow.md)

### 🟣 L3 · 专家级原理与架构演进层（按需深研）
11. **OKF v0.3 原典精要**：[Open Knowledge Format (OKF v0.3) Specification Digest](wiki/sources/okf-v03-spec.md)
12. **技能非对称回滚进化**：[WikiSkill Asymmetric Rollback & Skill Evolution](wiki/concepts/wikiskill-asymmetric-rollback.md) · [WikiSkill Framework Digest](wiki/sources/kc-wikiskill-framework.md)
13. **顶层自举综合与论题验证**：[KC Self-Hosting Architecture Synthesis & Open Theses Audit](wiki/synthesis/kc-self-hosting-architecture-synthesis.md)

---

## 🤖 给 AI Agent 与下游业务卷的消费方式

- **渐进披露入口**：先读 [purpose.md](purpose.md)（Layer 0 意图）与 [index.md](index.md)（OKF v0.3 总目录）。
- **零基建联邦检索（作为 `--patterns-path` 挂接到任意私有业务卷）**：
  ```bash
  vault-query "tri-state CAS" --vault ./your-private-vault --federated --patterns-path ./kc-self-vault
  ```
- **本地 60 FPS 3D WebGL 图谱**：
  ```bash
  vault-graph . --serve --port 8765
  # 或直接打开 CI / 本地导出的 docs/index.html
  ```

---

## 🔄 自动化上游巡检与增量编译闭环

本仓库内置了无人值守的上游变更侦察流水线，解决“上游发版后人工肉眼比对 170 KB 原文”的痛点：

- **输入锁文件**：[`upstream-manifest.json`](upstream-manifest.json) 精确锁定上游 [`GoogleCloudPlatform/knowledge-compiler`](https://github.com/GoogleCloudPlatform/knowledge-compiler) 与 [`open-knowledge-format/open-knowledge-format`](https://github.com/open-knowledge-format/open-knowledge-format) 的 Commit SHA、版本号及 13 份 `raw/` 原件的 SHA-256。
- **每周自动巡检**：[`.github/workflows/upstream-watch.yml`](.github/workflows/upstream-watch.yml) 每周一 `10:00 (UTC+8)` 自动运行（也支持在 Actions 页面手动 **Run workflow** 触发）：
  1. 拉取两个上游仓，通过 [`.github/scripts/check_upstream.py`](.github/scripts/check_upstream.py) 逐一比对 13 个白名单文件的 SHA-256（无变化则静默退出，过滤 SEO/杂项噪声）；
  2. 一旦检测到脏文件，自动切新分支同步 `raw/` 与 `upstream-manifest.json`，并确定性反查 `wiki/` 中所有受影响的笔记清单（Blast Radius）；
  3. 自动开启 **Draft PR**，附带变更文件列表与受影响 `wiki/` 勾选清单；
  4. 维护者切到该分支让 Agent 仅按 `git diff -- raw/` 做外科手术式增量更新 → 通过三重 CI 门禁合入 `main` → 对变更笔记执行 `--approve-human` 重新盖章（将人工监督成本压至 $O(\Delta N)$）。

---

## 🛡️ 贡献与信任分层（OKF v0.3 §5.3）
- 所有 AI 或社区 PR 提交的新笔记默认省略 `verified:`（以 `unverified` 起步）；
- Maintainer 审阅后执行 `vault-lint . --approve-human <note> --actor human:<github-handle>` 盖章升层为 `human-reviewed`；
- 每次 Push / PR 自动通过 `.github/workflows/ci.yml` 三重门禁（KC `vault-lint --strict` + 上游 OKF `validate.py --strict` + `sanitize_check --strict`）。
