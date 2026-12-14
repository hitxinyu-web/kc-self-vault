#!/usr/bin/env python3
"""Pure-stdlib Upstream Diff Detector & Wiki Blast-Radius Calculator for kc-self-vault."""
from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def git_cmd(repo_dir: Path, *args: str) -> str:
    res = subprocess.run(
        ["git", "-C", str(repo_dir), *args],
        capture_output=True,
        text=True,
        check=False,
    )
    return res.stdout.strip() if res.returncode == 0 else ""


def extract_okf_spec_version(spec_path: Path) -> str:
    text = spec_path.read_text(encoding="utf-8", errors="ignore")
    m = re.search(r"\*\*Version\s+([0-9.]+)\*\*", text)
    return m.group(1) if m else "unknown"


def find_impacted_wiki_notes(vault_root: Path, changed_local_paths: list[str]) -> list[str]:
    impacted: set[str] = set()
    wiki_dir = vault_root / "wiki"
    if not wiki_dir.exists():
        return []
    targets = [f"/{p.lstrip('/')}" for p in changed_local_paths] + [p.lstrip("/") for p in changed_local_paths]
    for md in sorted(wiki_dir.rglob("*.md")):
        if md.name == "index.md":
            continue
        content = md.read_text(encoding="utf-8", errors="ignore")
        if any(t in content for t in targets):
            impacted.add(md.relative_to(vault_root).as_posix())
    return sorted(impacted)


def find_unmanaged_additions(
    manifest: dict,
    repo_dirs: dict[str, Path],
) -> list[dict[str, str]]:
    """Scan watch_globs for new upstream files not in manifest['files'] or ignored_paths."""
    watch_globs = manifest.get("watch_globs", {})
    ignored_paths = manifest.get("ignored_paths", {})
    tracked_by_upstream: dict[str, set[str]] = {}
    for entry in manifest.get("files", []):
        tracked_by_upstream.setdefault(entry["upstream"], set()).add(entry["upstream_path"])

    additions: list[dict[str, str]] = []
    seen: set[tuple[str, str]] = set()
    for upstream, patterns in watch_globs.items():
        repo_dir = repo_dirs.get(upstream)
        if not repo_dir or not repo_dir.exists():
            continue
        tracked = tracked_by_upstream.get(upstream, set())
        ignored = set(ignored_paths.get(upstream, []))
        for pattern in patterns:
            for match in sorted(repo_dir.glob(pattern)):
                if not match.is_file():
                    continue
                rel = match.relative_to(repo_dir).as_posix()
                if rel in tracked or rel in ignored or (upstream, rel) in seen:
                    continue
                seen.add((upstream, rel))
                additions.append({"upstream": upstream, "upstream_path": rel})
    return additions


def collect_commit_summary(repo_dir: Path, old_sha: str, new_sha: str, limit: int = 10) -> list[str]:
    if not old_sha or not new_sha or old_sha == new_sha:
        return []
    out = git_cmd(repo_dir, "log", "--oneline", f"-n{limit}", f"{old_sha}..{new_sha}")
    return [line for line in out.splitlines() if line.strip()]


def main() -> int:
    parser = argparse.ArgumentParser(description="Detect upstream changes and compute wiki blast radius.")
    parser.add_argument("--vault", default=".", help="Path to kc-self-vault root.")
    parser.add_argument("--kc-dir", required=True, help="Path to cloned knowledge-compiler repo.")
    parser.add_argument("--okf-dir", required=True, help="Path to cloned open-knowledge-format repo.")
    parser.add_argument("--update", action="store_true", help="Copy changed files into raw/ and update manifest.")
    parser.add_argument("--report-out", default="", help="Optional path to write Markdown PR report.")
    args = parser.parse_args()

    vault_root = Path(args.vault).resolve()
    manifest_path = vault_root / "upstream-manifest.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))

    repo_dirs = {"kc": Path(args.kc_dir).resolve(), "okf": Path(args.okf_dir).resolve()}
    old_kc_sha = manifest["upstreams"]["kc"]["commit_sha"]
    old_kc_tag = manifest["upstreams"]["kc"].get("release_tag", "")
    old_okf_sha = manifest["upstreams"]["okf"]["commit_sha"]
    old_okf_ver = manifest["upstreams"]["okf"].get("spec_version", "")

    new_kc_sha = git_cmd(repo_dirs["kc"], "rev-parse", "HEAD") or old_kc_sha
    new_kc_tag = git_cmd(repo_dirs["kc"], "describe", "--tags", "--abbrev=0") or old_kc_tag
    new_okf_sha = git_cmd(repo_dirs["okf"], "rev-parse", "HEAD") or old_okf_sha
    okf_spec_file = repo_dirs["okf"] / "SPEC.md"
    new_okf_ver = extract_okf_spec_version(okf_spec_file) if okf_spec_file.exists() else old_okf_ver

    changed_entries = []
    for entry in manifest["files"]:
        src = repo_dirs[entry["upstream"]] / entry["upstream_path"]
        if not src.exists():
            print(f"[!] Missing upstream file: {src}", file=sys.stderr)
            continue
        new_hash = sha256_file(src)
        if new_hash != entry["sha256"]:
            changed_entries.append({
                "upstream": entry["upstream"],
                "upstream_path": entry["upstream_path"],
                "local_path": entry["local_path"],
                "old_sha256": entry["sha256"],
                "new_sha256": new_hash,
                "src": src,
                "entry_ref": entry,
            })

    unmanaged_additions = find_unmanaged_additions(manifest, repo_dirs)

    kc_has_file_changes = any(c["upstream"] == "kc" for c in changed_entries)
    okf_has_file_changes = any(c["upstream"] == "okf" for c in changed_entries)

    silent_commit_drifts: list[dict[str, object]] = []
    if new_kc_sha != old_kc_sha and not kc_has_file_changes:
        silent_commit_drifts.append({
            "upstream": "kc",
            "old_ref": f"{old_kc_tag} (`{old_kc_sha[:8]}`)",
            "new_ref": f"{new_kc_tag} (`{new_kc_sha[:8]}`)",
            "commits": collect_commit_summary(repo_dirs["kc"], old_kc_sha, new_kc_sha),
        })
    if new_okf_sha != old_okf_sha and not okf_has_file_changes:
        silent_commit_drifts.append({
            "upstream": "okf",
            "old_ref": f"v{old_okf_ver} (`{old_okf_sha[:8]}`)",
            "new_ref": f"v{new_okf_ver} (`{new_okf_sha[:8]}`)",
            "commits": collect_commit_summary(repo_dirs["okf"], old_okf_sha, new_okf_sha),
        })

    changed = len(changed_entries) > 0
    has_unmanaged = len(unmanaged_additions) > 0
    needs_attention = changed or has_unmanaged

    github_output = os.environ.get("GITHUB_OUTPUT")
    if github_output:
        with open(github_output, "a", encoding="utf-8") as f:
            f.write(f"changed={'true' if changed else 'false'}\n")
            f.write(f"unmanaged={'true' if has_unmanaged else 'false'}\n")
            f.write(f"needs_attention={'true' if needs_attention else 'false'}\n")

    if not needs_attention:
        tracked_count = len(manifest["files"])
        print(
            f"OK: All {tracked_count} tracked upstream raw/ files match upstream-manifest.json "
            f"(0 changes, 0 unmanaged additions)."
        )
        for drift in silent_commit_drifts:
            print(
                f"[i] Upstream '{drift['upstream']}' commit moved {drift['old_ref']} -> {drift['new_ref']} "
                f"with 0 tracked file changes."
            )
        return 0

    changed_local_paths = [c["local_path"] for c in changed_entries]
    impacted_notes = find_impacted_wiki_notes(vault_root, changed_local_paths) if changed else []

    if args.update and changed:
        for c in changed_entries:
            dst = vault_root / c["local_path"]
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(c["src"], dst)
            c["entry_ref"]["sha256"] = c["new_sha256"]
        manifest["synced_at"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        # Only advance commit_sha for upstreams that actually synced tracked files,
        # so silent commits on the other upstream are never swallowed.
        if kc_has_file_changes:
            manifest["upstreams"]["kc"]["commit_sha"] = new_kc_sha
            manifest["upstreams"]["kc"]["release_tag"] = new_kc_tag
        if okf_has_file_changes:
            manifest["upstreams"]["okf"]["commit_sha"] = new_okf_sha
            manifest["upstreams"]["okf"]["spec_version"] = new_okf_ver
        manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    lines = [
        "## 🔄 Upstream Sync & Incremental Recompile Checklist",
        "",
        "### 1. Upstream Revision Delta",
        f"- **knowledge-compiler**: `{old_kc_tag}` (`{old_kc_sha[:8]}`) → `{new_kc_tag}` (`{new_kc_sha[:8]}`)",
        f"- **open-knowledge-format**: `v{old_okf_ver}` (`{old_okf_sha[:8]}`) → `v{new_okf_ver}` (`{new_okf_sha[:8]}`)",
        "",
        "### 2. Changed `raw/` Files (Dirty Set)",
    ]
    if changed_entries:
        for c in changed_entries:
            lines.append(
                f"- `{c['local_path']}` (`{c['upstream']}:{c['upstream_path']}`): `{c['old_sha256'][:10]}` → `{c['new_sha256'][:10]}`"
            )
    else:
        lines.append("- *(0 tracked `raw/` files changed; Draft PR opened for unmanaged upstream additions below.)*")

    if unmanaged_additions:
        lines.extend(["", "### 2b. 🆕 Unmanaged Upstream Additions (Review for Inclusion or `ignored_paths`)"])
        for item in unmanaged_additions:
            lines.append(f"- [ ] `{item['upstream']}:{item['upstream_path']}`")

    if silent_commit_drifts:
        lines.extend(["", "### 2c. ⚠️ Silent Upstream Commit Drift (0 Tracked File Changes)"])
        for drift in silent_commit_drifts:
            lines.append(
                f"- **{drift['upstream']}**: {drift['old_ref']} → {drift['new_ref']} "
                f"(`commit_sha` NOT advanced in `upstream-manifest.json`)"
            )
            for commit_line in drift["commits"]:
                lines.append(f"  - `{commit_line}`")

    lines.extend(["", "### 3. Impacted `wiki/` Notes (Blast Radius — Incremental Recompile Scope)"])
    if impacted_notes:
        for note in impacted_notes:
            lines.append(f"- [ ] `{note}`")
    else:
        lines.append("- *(No direct `sources[].resource` matches; check `wiki/synthesis/` manually.)*")
    lines.extend([
        "",
        "### 4. Incremental Compilation Protocol",
        "1. Inspect `git diff -- raw/` on this branch (and triage any items in §2b / §2c).",
        "2. Surgically update ONLY the impacted `wiki/` notes above (refresh `source_sha256` & `updated:`).",
        "3. If a fact/version changed (e.g. `ingest/SKILL.md` upgrades to OKF v0.3), run `/vault-correct` and resolve `x-kc-contradicts`.",
        "4. Run `vault-lint . --strict --strict-drift` + upstream `validate.py .` + `sanitize_check . --strict`.",
        "5. *(Optional)* Run `vault_eval.py` retrieval regression check if an eval suite is configured.",
        "6. After merge, run `vault-lint . --approve-human <note>` on modified notes.",
    ])
    report = "\n".join(lines) + "\n"
    if args.report_out:
        Path(args.report_out).write_text(report, encoding="utf-8")
    print(report)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
