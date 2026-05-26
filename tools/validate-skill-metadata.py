#!/usr/bin/env python3
"""
Validate SKILL.md frontmatter against the Agent Skills Open Standard
(agentskills.io/specification) AND the NORSAIN-AI metadata extensions
defined in docs/decisions/ADR-001-skill-metadata-schema.md.

Adapted from mgechev/skills-best-practices (sha 979bd03,
https://github.com/mgechev/skills-best-practices/tree/979bd03,
no license declared upstream — used here as pattern source with
attribution per NORSAIN-AI vendor governance, see
~/projects/vendor/tooling/mgechev--skills-best-practices.md).

Upstream contributions: name/description length and character checks,
third-person heuristic.

NORSAIN-AI additions: parses full YAML frontmatter, validates required
metadata.* fields, checks lifecycle_phase enum and ISO-8601 last_tested.
"""

import argparse
import re
import sys
from datetime import date
from pathlib import Path

try:
    import yaml
except ImportError:
    sys.stderr.write(
        "ERROR: pyyaml is required. Install with: pip install pyyaml\n"
    )
    sys.exit(2)

ALLOWED_PHASES = {
    "discover", "create", "test", "govern",
    "version", "reuse", "monitor", "retire",
}
ALLOWED_STATUS = {"experimental", "active", "deprecated"}
ALLOWED_SECURITY = {"passed", "failed"}
FORBIDDEN_DESC_WORDS = {"i", "me", "my", "we", "our", "you", "your"}
REQUIRED_METADATA = {
    "version", "status", "lifecycle_phase", "category",
    "last_tested", "eval_score", "security_status", "owners",
    "cost_profile",
}


def parse_frontmatter(text):
    if not text.startswith("---\n"):
        return None, "missing opening --- delimiter"
    end = text.find("\n---\n", 4)
    if end == -1:
        return None, "missing closing --- delimiter"
    return text[4:end], None


def check_name(name, parent_dir=None):
    errors = []
    if not isinstance(name, str):
        return ["NAME ERROR: name must be a string"]
    if not (1 <= len(name) <= 64):
        errors.append(
            f"NAME ERROR: '{name}' is {len(name)} chars. Must be 1-64."
        )
    if not re.match(r"^[a-z0-9]+(-[a-z0-9]+)*$", name):
        errors.append(
            f"NAME ERROR: '{name}' invalid. Use lowercase, digits, single "
            "hyphens. No leading/trailing hyphens or consecutive hyphens."
        )
    if parent_dir is not None and name != parent_dir:
        errors.append(
            f"NAME ERROR: name '{name}' does not match parent directory "
            f"'{parent_dir}'."
        )
    return errors


def check_description(description):
    errors = []
    if not isinstance(description, str):
        return ["DESCRIPTION ERROR: description must be a string"]
    if not (1 <= len(description) <= 1024):
        errors.append(
            f"DESCRIPTION ERROR: {len(description)} chars. Must be 1-1024."
        )
    words = set(re.findall(r"\b\w+\b", description.lower()))
    forbidden = FORBIDDEN_DESC_WORDS.intersection(words)
    if forbidden:
        errors.append(
            f"STYLE ERROR: description uses first/second person: "
            f"{sorted(forbidden)}. Use third-person imperative."
        )
    return errors


def check_metadata(meta):
    errors = []
    if not isinstance(meta, dict):
        return ["METADATA ERROR: metadata: block must be a mapping"]
    missing = REQUIRED_METADATA - set(meta.keys())
    if missing:
        errors.append(
            f"METADATA ERROR: required fields missing: {sorted(missing)}"
        )
    if "status" in meta and meta["status"] not in ALLOWED_STATUS:
        errors.append(
            f"METADATA ERROR: status '{meta['status']}' invalid. "
            f"Allowed: {sorted(ALLOWED_STATUS)}"
        )
    if "lifecycle_phase" in meta and meta["lifecycle_phase"] not in ALLOWED_PHASES:
        errors.append(
            f"METADATA ERROR: lifecycle_phase '{meta['lifecycle_phase']}' "
            f"invalid. Allowed: {sorted(ALLOWED_PHASES)}"
        )
    if "version" in meta:
        v = str(meta["version"])
        if not re.match(r"^\d+\.\d+\.\d+$", v):
            errors.append(
                f"METADATA ERROR: version '{v}' is not semver MAJOR.MINOR.PATCH"
            )
    if "last_tested" in meta:
        try:
            date.fromisoformat(str(meta["last_tested"]))
        except ValueError:
            errors.append(
                f"METADATA ERROR: last_tested '{meta['last_tested']}' "
                "is not ISO-8601 (YYYY-MM-DD)"
            )
    if "eval_score" in meta:
        try:
            score = float(meta["eval_score"])
            if not (0.0 <= score <= 1.0):
                errors.append(
                    f"METADATA ERROR: eval_score '{meta['eval_score']}' "
                    "must be 0.00-1.00"
                )
        except (TypeError, ValueError):
            errors.append(
                f"METADATA ERROR: eval_score '{meta['eval_score']}' "
                "is not numeric"
            )
    if "security_status" in meta:
        ss = str(meta["security_status"])
        if not (ss in ALLOWED_SECURITY
                or ss.startswith("pending-")
                or ss.startswith("exempt-")):
            errors.append(
                f"METADATA ERROR: security_status '{ss}' invalid. "
                f"Use one of {sorted(ALLOWED_SECURITY)} or "
                "'pending-<reason>' / 'exempt-<reason>'."
            )
    return errors


def validate_file(path):
    text = Path(path).read_text()
    fm, err = parse_frontmatter(text)
    if err:
        sys.stderr.write(f"FRONTMATTER ERROR: {err}\n")
        sys.exit(1)
    try:
        data = yaml.safe_load(fm)
    except yaml.YAMLError as exc:
        sys.stderr.write(f"YAML ERROR: {exc}\n")
        sys.exit(1)
    if not isinstance(data, dict):
        sys.stderr.write("FRONTMATTER ERROR: top level must be a mapping\n")
        sys.exit(1)
    parent = Path(path).resolve().parent.name
    errors = []
    errors += check_name(data.get("name"), parent_dir=parent)
    errors += check_description(data.get("description", ""))
    errors += check_metadata(data.get("metadata", {}))
    if errors:
        sys.stderr.write("\n".join(errors) + "\n")
        sys.exit(1)
    print(f"SUCCESS: {path} is valid.")
    sys.exit(0)


def validate_args(name, description):
    errors = []
    errors += check_name(name)
    errors += check_description(description)
    if errors:
        sys.stderr.write("\n".join(errors) + "\n")
        sys.exit(1)
    print("SUCCESS: metadata args are valid.")
    sys.exit(0)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--file", help="Path to SKILL.md to validate")
    p.add_argument("--name", help="Skill name (use with --description)")
    p.add_argument("--description", help="Skill description (use with --name)")
    args = p.parse_args()
    if args.file:
        validate_file(args.file)
    elif args.name and args.description:
        validate_args(args.name, args.description)
    else:
        p.error("provide --file OR (--name AND --description)")


if __name__ == "__main__":
    main()
