# Vault Schema & Knowledge Compiler Protocol (GEMINI.md)

Welcome to **`kc-self-vault`** — a clean-room, open-source **OKF v0.3** knowledge bundle maintained under Andrej Karpathy's compiled LLM-Wiki paradigm (*Obsidian/GitHub is the IDE, the LLM is the maintenance programmer, and the markdown wiki is the persistent codebase*).

---

## 🏛 Architecture & Layering (4-Layer OKF v0.3 Stack)

1. **Layer 0 (`purpose.md`)**: Teleology Anchor (active projects, pillars, open theses, clean-room boundary).
2. **Layer 1 (`raw/`)**: Immutable public primary sources (`raw/*.md`, `raw/*.toml`, `raw/assets/`). Never edit `raw/`.
3. **Layer 2 (`wiki/`)**: Compiled semantic graph (`wiki/sources/`, `wiki/entities/`, `wiki/concepts/`, `wiki/patterns/`, `wiki/synthesis/`, `wiki/index.md`, `wiki/skill-impact.md`).
4. **Layer 3 (`.`)**: Progressive-disclosure root anchors (`index.md` declaring `okf_version: "0.3"`, frontmatter-free `log.md`, `GEMINI.md`, and human-facing `README.md`).

---

## 📐 OKF v0.3 Metadata & Dual-Audience Tagging Contract

Every compiled note in `wiki/` MUST include valid YAML frontmatter:
- Required: `title`, `type` (`source-summary` | `entity` | `concept` | `pattern` | `synthesis`), `description`, `created`, `updated`, `tags`, `status` (`draft` | `stable` | `deprecated`), `sources` (`[{ id, resource }]`), `generated: { by: "<producer>/<ver>", at: "YYYY-MM-DDTHH:MM:SSZ" }`.
- **Trust-Tier Integrity (§5.3)**: Omit `verified:` on agent-authored notes until explicit human review (`vault-lint --approve-human <note> --actor human:<handle>`).
- **Dual-Audience Tags (Human Depth × Diátaxis Quadrant)**:
  - Depth: `depth/l1-quickstart` | `depth/l2-operations` | `depth/l3-principles`
  - Diátaxis: `diataxis/tutorial` | `diataxis/howto` | `diataxis/reference` | `diataxis/explanation`
- **Epistemic Edges (§4.1)**: Use `x-kc-corroborates`, `x-kc-complements`, `x-kc-extends`, `x-kc-contradicts`, `x-kc-supersedes` with leading-`/` bundle-root paths (e.g., `"/wiki/concepts/monotonic-trust-and-lifecycle.md"`).
- **Portable Links (§6)**: Use RFC 3986 `%20`-encoded relative Markdown links (`[Label](../concepts/target.md)`). Never escape `|` inside Markdown tables.

---

## ✍️ Per-Type Body Writing Contract (Cross-LLM Quality Floor)

To keep quality consistent across different LLMs and serve both Humans and Agents simultaneously:
1. **Top TL;DR (Mandatory)**: Every note opens with `## TL;DR` containing **3–5 crisp bullet points** (respecting Cowan's 3–5 chunk limit for humans and countering Lost-in-the-Middle for LLMs).
2. **Per-Type Skeleton**:
   - `source-summary`: `## TL;DR` → `## 核心条款与要点` (with verbatim quotes & provenance) → `## 关联知识节点`
   - `entity`: `## TL;DR` → `## 定位与核心组件` → `## 边界与实证` → `## 关联知识节点`
   - `concept`: `## TL;DR` → `## 第一性原理与定义` → `## 核心机制（表/Mermaid）` → `## 实操约束与反例` → `## 关联知识节点`
   - `pattern`: `## TL;DR` → `## 适用场景` → `## 症状/参数速查矩阵` → `## 预防不变量` → `## 关联知识节点`
   - `synthesis`: `## TL;DR` → `## 全景架构图（Mermaid）` → `## 跨域对照与漂移审计` → `## 开放论题验证` → `## 关联知识节点`
3. **Clean-Room Rule**: Zero private company names, customer dossiers, employee names, internal domains, or local workstation absolute paths anywhere in this repository.
