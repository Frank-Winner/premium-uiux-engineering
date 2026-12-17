#!/usr/bin/env python3
"""Local structural and integrity validator; not the official skills-ref CLI."""
from __future__ import annotations

import hashlib
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
ERRORS: list[str] = []


def fail(message: str) -> None:
    ERRORS.append(message)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


# Core files and frontmatter.
skill_path = ROOT / "SKILL.md"
manifest_path = ROOT / "manifest.json"
checksums_path = ROOT / "SHA256SUMS.txt"

if not skill_path.is_file():
    fail("Missing SKILL.md")
    skill_text = ""
else:
    skill_text = skill_path.read_text(encoding="utf-8")
    if not skill_text.startswith("---\n"):
        fail("SKILL.md is missing YAML frontmatter")
    else:
        parts = skill_text.split("---\n", 2)
        if len(parts) < 3:
            fail("SKILL.md frontmatter is not closed")
        else:
            frontmatter_text = parts[1]
            try:
                import yaml  # type: ignore
                frontmatter = yaml.safe_load(frontmatter_text) or {}
                if not isinstance(frontmatter, dict):
                    fail("SKILL.md frontmatter must be a YAML mapping")
                    frontmatter = {}
                skill_name = frontmatter.get("name")
                description = frontmatter.get("description", "")
                metadata_version = (frontmatter.get("metadata") or {}).get("version")
            except ImportError:
                # Dependency-free fallback for the simple scalar frontmatter used here.
                name_match = re.search(r"^name:\s*([^\s]+)\s*$", frontmatter_text, re.M)
                desc_match = re.search(r"^description:\s*(.*?)\s*$", frontmatter_text, re.M)
                version_match = re.search(r"^metadata:\s*\n[ \t]+version:\s*[\"\x27]?([^\"\x27\s]+)", frontmatter_text, re.M)
                skill_name = name_match.group(1) if name_match else None
                description = desc_match.group(1) if desc_match else ""
                metadata_version = version_match.group(1) if version_match else None
            except Exception as exc:
                fail(f"SKILL.md YAML frontmatter could not be parsed: {exc}")
                skill_name, description, metadata_version = None, "", None

            if skill_name != ROOT.name:
                fail("Skill name does not match package directory")
            if not isinstance(description, str) or not description.strip():
                fail("Missing/non-string skill description")
            elif len(description) > 1024:
                fail(f"Skill description exceeds 1,024 characters ({len(description)})")
            if not metadata_version:
                fail("Missing metadata.version in SKILL.md frontmatter")

    if len(skill_text.splitlines()) >= 500:
        fail(f"SKILL.md exceeds 500 lines ({len(skill_text.splitlines())})")

try:
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if manifest.get("name") != ROOT.name:
        fail("manifest.json name does not match package directory")
    if not isinstance(manifest.get("version"), str):
        fail("manifest.json is missing a string version")
    else:
        frontmatter_block = skill_text.split("---\n", 2)[1] if skill_text.startswith("---\n") else ""
        version_match = re.search(r"^metadata:\s*\n[ \t]+version:\s*[\"\x27]?([^\"\x27\s]+)", frontmatter_block, re.M)
        if version_match and version_match.group(1) != manifest.get("version"):
            fail("SKILL.md metadata.version and manifest.json version differ")
except Exception as exc:
    fail(f"manifest.json invalid: {exc}")
    manifest = {}

# All referenced local Markdown targets must exist.
link_pattern = re.compile(r"\]\(([^)]+)\)")
for md_path in ROOT.rglob("*.md"):
    content = md_path.read_text(encoding="utf-8")
    for raw_target in link_pattern.findall(content):
        target = raw_target.strip().split("#", 1)[0]
        if not target:
            continue
        parsed = urlparse(target)
        if parsed.scheme or target.startswith(("mailto:", "tel:")):
            continue
        target_path = (md_path.parent / target).resolve()
        root_target = (ROOT / target).resolve()
        if not target_path.exists() and not root_target.exists():
            fail(f"Broken local Markdown link in {md_path.relative_to(ROOT)}: {raw_target}")

# Required files that make this release operable and auditable.
required = [
    "README.md", "CHANGELOG.md", "VALIDATION.md", "manifest.json", "SHA256SUMS.txt",
    "references/backend-integration.md", "references/open-source-ui-patterns.md",
    "references/figma-workflows.md", "references/visual-qa-and-acceptance.md",
    "evals/regression-tests.md", "evals/design-and-implementation-scenarios.md",
    "scripts/validate_package.py",
]
for relative in required:
    if not (ROOT / relative).is_file():
        fail(f"Required release file missing: {relative}")

# Release checksum manifest. It covers every package file except itself.
if checksums_path.is_file():
    expected: dict[str, str] = {}
    for line_number, line in enumerate(checksums_path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        match = re.fullmatch(r"([0-9a-f]{64})  (.+)", line.strip())
        if not match:
            fail(f"Malformed checksum line {line_number}")
            continue
        expected[match.group(2)] = match.group(1)
    actual_files = {
        path.relative_to(ROOT).as_posix(): sha256(path)
        for path in ROOT.rglob("*")
        if path.is_file() and path != checksums_path
    }
    for name, digest in actual_files.items():
        if expected.get(name) != digest:
            fail(f"Checksum missing or mismatched: {name}")
    for name in expected.keys() - actual_files.keys():
        fail(f"Checksum references missing/unexpected file: {name}")
else:
    fail("Missing SHA256SUMS.txt")

if ERRORS:
    print("FAILED")
    for error in ERRORS:
        print(f"- {error}")
    sys.exit(1)

print("PASS: YAML frontmatter, metadata/version alignment, line limit, manifest JSON, local Markdown links, required release files and SHA-256 integrity")
print("NOTE: this is a local structural validator. It does not replace official skills-ref validation, host activation, browser QA, backend integration or Figma read/write testing.")
