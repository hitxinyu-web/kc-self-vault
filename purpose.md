---
title: "Vault Teleology & Strategic Anchors (kc-self-vault)"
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

# 🎯 Vault Teleology & Strategic Anchors (`kc-self-vault`)

This file serves as the **Layer 0 Strategic Anchor** for autonomous agent reasoning during `/ingest`, `/vault-query`, and `/wikiskill`.

## 📦 Vault Positioning & Clean-Room Boundary

- **Positioning**: **Google Knowledge Compiler (v1.3.2) × Open Knowledge Format (OKF v0.3) Self-Hosting Reference Vault** — an open-source, clean-room OKF v0.3 bundle that uses Knowledge Compiler to compile its own specification, architecture, skills, CLI contracts, and boundaries.
- **Dual-Audience Design**: Serves both **AI Coding Agents** (via `index.md`, `purpose.md`, BM25 `vault-query`, and `x-kc-*` edges) and **Human Learners** (via `README.md` L1→L2→L3 learning paths, `depth/*` × `diataxis/*` tags, and interactive 3D WebGL Graph).
- **Visibility & Air-Gap**: 100% public, clean-room open-source knowledge (`Apache-2.0`). Zero private organizational entities, zero corporate domains, zero workstation paths, and zero credentials.

## 🏢 Active Projects & Engagements
| Project / Initiative | Primary Owner | Strategic Focus | Target Architecture |
| :--- | :--- | :--- | :--- |
| **KC Self-Hosting Wiki (Bootstrapping)** | Open-Source Maintainer | Compile KC v1.3.2 + OKF v0.3 into a verified, dual-audience OKF v0.3 bundle | OKF v0.3 · RFC 3986 `.md` links · 5-way `x-kc-*` edges |
| **Federated Reference Pattern Hub** | Community | Provide a clean-room `--patterns-path` vault for downstream `--federated` BM25 search | `$OKF_PATTERNS_PATH` · Fail-Closed DLP · GitHub Pages 3D Graph |

## 🏛 Core Architectural Pillars
1. **Protocol vs. Implementation Separation**: Clearly separate `open-knowledge-format` (vendor-neutral OKF v0.3 spec) from `knowledge-compiler` (local-first compiler toolchain).
2. **Write-Correctness & Verifiable Trust**: Enforce immutable `raw/`, `vault-correct` Tri-State CAS sweeps, monotonic trust (`verified[].at >= generated.at`), Fail-Closed staleness, and socket-blocked offline proofs.
3. **Honest Boundaries & Source-Verified Facts**: Document upstream drift (e.g., `ingest/SKILL.md` v0.2 lag) and real limitations (e.g., text-only PDF extraction without OCR/image unpacking, lexical-only BM25) transparently.

## 🔬 Open Investigative Theses
- **Thesis 1 (Self-Hosting Utility)**: Can a self-hosted KC vault answer architecture, CLI parameter, and troubleshooting questions faster and more accurately via `vault-query` and `vault-graph` than reading 130 raw repository files?
- **Thesis 2 (Upstream Drift Detection)**: Can explicit `x-kc-contradicts` edges cleanly surface real internal inconsistencies inside the upstream repository (e.g., `ingest/SKILL.md` targeting `OKF v0.2` vs. `STABILITY.md` targeting `OKF v0.3`)?
- **Thesis 3 (Zero-Friction Federation)**: After passing dual validation (`vault_lint --strict` + upstream OKF `validate.py`), can this bundle serve directly as a `--patterns-path` target for downstream private vaults with zero leakage?
