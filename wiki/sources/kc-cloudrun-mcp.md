---
title: "Knowledge Compiler Cloud Run Tenant-Isolated MCP Server Digest"
type: source-summary
description: "Knowledge Compiler v1.4.x 可选 Opt-In 多租户 Cloud Run MCP Server（deploy/cloudrun-mcp/README.md）一手摘要：GCS 租户隔离、5 种认证模式、9 个 MCP 工具、双向 SEP-1865 MCP App 与异步编译 Worker。"
created: "2026-12-14"
updated: "2026-12-14"
tags:
  - tool/knowledge-compiler
  - depth/l2-operations
  - diataxis/reference
status: stable
source_sha256: "21b49160c449690b142661644e6b7596562ffdc499942a955f4efef773d7f8fa"
sources:
  - id: kc-cloudrun-mcp
    resource: "/raw/kc-cloudrun-mcp-README.md"
    title: "Knowledge Compiler Turnkey Cloud Run MCP Server README (deploy/cloudrun-mcp/README.md)"
generated: { by: "knowledge-compiler/antigravity", at: "2026-12-14T03:45:00Z" }
x-kc-complements:
  - "/wiki/sources/kc-readme-and-stability.md"
  - "/wiki/concepts/stateless-bm25-and-federated-sharing.md"
verified:
  - by: "human:author"
    at: "2026-12-14T03:59:13Z"
---

# 📥 Knowledge Compiler Cloud Run Tenant-Isolated MCP Server Digest

## TL;DR
- **严格 Opt-In 与本地优先并存**：安装基础 KC 插件默认注册 **0 个 MCP 服务器**；按需通过 `deploy/cloudrun-mcp/` 下的两套 Agent Plugins 1.0.0 (`mcp.schema.json`) 模板接入——本地零网络 `stdio`（`mcp.local.json` / `scripts/mcp_stdio.py`）或自托管 Cloud Run `streamable-http`（`mcp.remote.json`，MCP `2025-06-18`）。[^kc-cloudrun-mcp]
- **双层租户隔离与零 Prompt 注入越权**：后端基于版本化 GCS Managed Folders（UBLA + Public Access Prevention + CMEK），将租户隔离在 `tenants/<verified_tenant_id>/` 与只读 `shared/` 平面；**任何 MCP 工具均不接受客户端传入 `tenant_id` / `org_id` / `client_id` / `bucket`**（传入直接返回 JSON-RPC `-32602`）。[^kc-cloudrun-mcp]
- **默认只读、写入加固与异步编译**：写/捕获/编译工具默认关闭，需显式开启 `KC_MCP_ALLOW_WRITES=true`；`kc_capture_raw` 强制 create-only（`if_generation_match=0`），读取 `raw/` 时全部包裹 `<untrusted-source path="raw/...">` 防间接 Prompt 注入；可选 Cloud Run v2 Job 异步编译 Worker（`compiler_worker.py`）由各租户 `purpose.md` 驱动并带 15 分钟租约恢复锁。[^kc-cloudrun-mcp]
- **双向 SEP-1865 Interactive MCP App**：`kc_get_graph_summary` 经 `_meta.ui.resourceUri` 绑定 `ui://knowledge-compiler/graph-explorer`（`text/html;profile=mcp-app`），在聊天宿主内联渲染零 CDN 60 FPS 2D/3D WebGL 图谱（`connectDomains: []` 严格 CSP、按需 `tools/call -> kc_read_note`、双向 `ui/message`）。[^kc-cloudrun-mcp]

## 安全不变量与 5 种认证模式

- **Fail-Closed 启动与加密约束**：缺少 issuer/audience/tenant 配置时拒绝启动；拒绝 `alg=none` 与对称 `HS*` JWT，仅接受非对称 `RS*` / `ES*` / `EdDSA`；严格 POSIX 路径约束（拦截 `..`、符号链接与越权 `raw/`）。[^kc-cloudrun-mcp]

| 认证模式 (`KC_MCP_AUTH_MODE`) | 适用场景 | 租户作用域派生方式 | Cloud Run Invoker IAM |
| :--- | :--- | :--- | :--- |
| **`iam_single_tenant`** *(Terraform 默认)* | 单组织私有部署 | 固定 `KC_MCP_SINGLE_TENANT_ID` + Cloud Run IAM (`roles/run.invoker`) | 私有 (`invoker_iam_disabled = false`)；本地可用 `gcloud run services proxy` 免令牌刷新 |
| **`google_oauth`** | 发送 Google Workspace Bearer Token (`ya29...`) 的 OAuth MCP 平台 | 经 `oauth2.googleapis.com/tokeninfo` 校验 `hd` 域名或 `KC_MCP_SUBJECT_TENANT_MAP`，受白名单约束 | `invoker_iam_disabled = true`（免 `allUsers` 绑定，交由应用内 OAuth 校验） |
| **`oauth_jwt`** *(容器默认)* | 多租户 OIDC（Workspace / Entra ID / Okta / Auth0） | 密码学校验 JWT Claim (`KC_MCP_TENANT_CLAIM`) 或主体映射表 | `invoker_iam_disabled = true`（应用内非对称 JWT 校验） |
| **`iap`** | Google Cloud IAP 后的浏览器 + MCP | 校验 `X-Goog-IAP-JWT-Assertion` (`ES256`) | 私有（位于 IAP 后） |
| **`local_demo`** | 仅限本机测试 | 需双开 `KC_MCP_AUTH_MODE=local_demo` + `KC_MCP_ALLOW_UNAUTHENTICATED_DEMO=true`；Cloud Run (`K_SERVICE`) 上硬阻断 | 仅 `127.0.0.1` |

## 暴露的 MCP 工具面与 HTTP 端点

- **5 个共享只读工具**（本地 `stdio` 与 Cloud Run `streamable-http` 同名一致）：`kc_list_notes`、`kc_query_vault`（Okapi BM25）、`kc_read_note`（返回 frontmatter、信任层、generation 令牌与正文）、`kc_lint_vault`、`kc_get_graph_summary`（绑定 `ui://knowledge-compiler/graph-explorer`）。[^kc-cloudrun-mcp]
- **4 个 Opt-In 写/编译工具**（需 `KC_MCP_ALLOW_WRITES=true`，后两项另需 Terraform `enable_compiler_worker = true`）：
  - `kc_write_note`：限定 `wiki/*.md`，含 OKF 校验、BM25 查重告警、`index.md`/`log.md` CAS 记账与 `expected_generation` 乐观并发。
  - `kc_capture_raw`：严格 create-only（`if_generation_match=0`）写入 `raw/YYYY-MM-DD-<slug>.md`，记录 SHA-256、`captured_by` 与可选外部来源元数据。
  - `kc_start_compile` / `kc_get_compile_status`：触发租户隔离 Cloud Run Job（`compiler_worker.py`，`google-genai` SDK + Vertex AI `gemini-3.8-flash` @ `global`）并轮询状态、完成后失效读缓存。[^kc-cloudrun-mcp]
- **完整工具 `annotations` 与端点**：全部工具声明 `readOnlyHint` / `destructiveHint` / `idempotentHint` / `openWorldHint`；暴露 `okf://tenant/index.md`、`GET /graph`（鉴权全屏 2D/3D 图谱）与 `GET /health`（无租户元数据探针，刻意避开 GFE 在 `*.run.app` 保留的 `/healthz`）。[^kc-cloudrun-mcp]

[^kc-cloudrun-mcp]: Knowledge Compiler Turnkey Cloud Run MCP Server README (`raw/kc-cloudrun-mcp-README.md`).

## 关联知识节点
- 源摘要：[KC README, STABILITY & pyproject Digest](kc-readme-and-stability.md)
- 实体：[Google Cloud Knowledge Compiler](../entities/knowledge-compiler.md)
- 概念：[Stateless BM25, Retrieval Funnel & Federated DLP Sharing](../concepts/stateless-bm25-and-federated-sharing.md)
- 综合：[KC Self-Hosting Architecture Synthesis](../synthesis/kc-self-hosting-architecture-synthesis.md)
