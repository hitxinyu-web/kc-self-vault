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

    changed = len(changed_entries) > 0
    github_output = os.environ.get("GITHUB_OUTPUT")
    if github_output:
        with open(github_output, "a", encoding="utf-8") as f:
            f.write(f"changed={'true' if changed else 'false'}\n")

    if not changed:
        print("OK: All 11 tracked upstream raw/ files match upstream-manifest.json (0 changes).")
        return 0

    changed_local_paths = [c["local_path"] for c in changed_entries]
    impacted_notes = find_impacted_wiki_notes(vault_root, changed_local_paths)

    if args.update:
        for c in changed_entries:
            dst = vault_root / c["local_path"]
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(c["src"], dst)
            c["entry_ref"]["sha256"] = c["new_sha256"]
        manifest["synced_at"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        manifest["upstreams"]["kc"]["commit_sha"] = new_kc_sha
        manifest["upstreams"]["kc"]["release_tag"] = new_kc_tag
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
    for c in changed_entries:
        lines.append(
            f"- `{c['local_path']}` (`{c['upstream']}:{c['upstream_path']}`): `{c['old_sha256'][:10]}` → `{c['new_sha256'][:10]}`"
        )
    lines.extend(["", "### 3. Impacted `wiki/` Notes (Blast Radius — Incremental Recompile Scope)"])
    if impacted_notes:
        for note in impacted_notes:
            lines.append(f"- [ ] `{note}`")
    else:
        lines.append("- *(No direct `sources[].resource` matches; check `wiki/synthesis/` manually.)*")
    lines.extend([
        "",
        "### 4. Incremental Compilation Protocol",
        "1. Inspect `git diff -- raw/` on this branch.",
        "2. Surgically update ONLY the impacted `wiki/` notes above (refresh `source_sha256` & `updated:`).",
        "3. If a fact/version changed (e.g. `ingest/SKILL.md` upgrades to OKF v0.3), run `/vault-correct` and resolve `x-kc-contradicts`.",
        "4. Run `vault-lint . --strict --strict-drift` + upstream `validate.py .` + `sanitize_check . --strict`.",
        "5. After merge, run `vault-lint . --approve-human <note>` on modified notes.",
    ])
    report = "\n".join(lines) + "\n"
    if args.report_out:
        Path(args.report_out).write_text(report, encoding="utf-8")
    print(report)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
