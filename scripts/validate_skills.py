#!/usr/bin/env python3
"""Validate the Ultra Handoff skill library without a network or live MCP server."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILLS = ROOT / "skills"
REGISTRY = ROOT / "registry" / "tools.json"

EXPECTED = {
    "documentation": ["documentation-master", "document-formatting", "technical-documentation", "documentation-linking", "documentation-maintenance", "documentation-review"],
    "diagramming": ["diagram-master", "diagram-creation", "diagram-editing", "diagram-types", "diagramming-best-practices"],
    "environment": ["environment-variable-management", "environment-configuration", "environment-security", "environment-documentation"],
    "communication": ["project-messaging", "task-comments", "mentions-and-notifications", "project-communication", "decision-management"],
    "project-management": ["project-design", "project-planning", "milestone-management", "phase-management", "task-management", "task-assignment", "dependency-management", "sprint-management", "project-version-management", "project-status-reporting"],
    "software-engineering": ["software-architecture", "requirements-engineering", "api-design", "database-design", "code-review", "testing-and-qa", "bug-investigation", "release-management", "deployment-planning", "security-review"],
    "router": ["ultra-handoff-router"],
    "workflows": ["new-project-setup", "feature-development-workflow", "project-documentation-workflow", "technical-decision-workflow", "bug-investigation-workflow", "feature-release-workflow", "project-completion-workflow"],
}
LEVELS = {"basic", "intermediate", "complex", "negative", "missing_info", "tool_failure"}
REQUIRED_HEADINGS = ["when to use", "scope", "inputs", "workflow", "validation", "common mistakes"]


def frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---", 4)
    if end < 0:
        return {}
    result: dict[str, str] = {}
    key = None
    for line in text[4:end].splitlines():
        if re.match(r"^[a-zA-Z_]+:", line):
            key, value = line.split(":", 1)
            result[key.strip()] = value.strip().strip("'\"")
        elif key and line.startswith((" ", "\t")):
            result[key] += " " + line.strip()
    return result


def main() -> int:
    errors: list[str] = []
    tools = {t["name"] for t in json.loads(REGISTRY.read_text())["tools"]}
    found: set[str] = set()
    for category, names in EXPECTED.items():
        for name in names:
            d = SKILLS / category / name
            if not d.is_dir():
                errors.append(f"{category}/{name}: missing skill directory")
                continue
            found.add(name)
            skill = d / "SKILL.md"
            if not skill.is_file():
                errors.append(f"{name}: missing SKILL.md")
                continue
            text = skill.read_text()
            fm = frontmatter(text)
            if fm.get("name") != name:
                errors.append(f"{name}: frontmatter name is {fm.get('name')!r}")
            if len(fm.get("description", "")) < 80:
                errors.append(f"{name}: description missing or too short")
            lowered = text.lower()
            for heading in REQUIRED_HEADINGS:
                if heading not in lowered:
                    errors.append(f"{name}: SKILL.md missing topic {heading!r}")
            for rel in ("references/guide.md", "templates/record.md", "examples/example.md", "evals/evals.json"):
                if not (d / rel).is_file():
                    errors.append(f"{name}: missing {rel}")
            if "## Files in this skill" not in text:
                errors.append(f"{name}: missing Files in this skill section")
            for target in re.findall(r"\]\(([^)#]+)\)", text):
                if not target.startswith("http") and not (d / target).exists():
                    errors.append(f"{name}: broken local link {target}")
            evals = d / "evals" / "evals.json"
            if evals.is_file():
                try:
                    data = json.loads(evals.read_text())
                except json.JSONDecodeError as exc:
                    errors.append(f"{name}: invalid evals JSON: {exc}")
                    continue
                if data.get("skill") != name:
                    errors.append(f"{name}: evals skill field mismatch")
                scenarios = data.get("scenarios", [])
                if len(scenarios) != 6:
                    errors.append(f"{name}: expected 6 eval scenarios, got {len(scenarios)}")
                if {s.get("level") for s in scenarios} != LEVELS:
                    errors.append(f"{name}: eval levels must be exactly {sorted(LEVELS)}")
                for s in scenarios:
                    for field in ("id", "prompt", "setup", "pass_criteria", "failure_signals"):
                        if not s.get(field):
                            errors.append(f"{name}/{s.get('id')}: missing {field}")
                    for tool in s.get("must_use_tools", []):
                        if tool not in tools:
                            errors.append(f"{name}/{s.get('id')}: unknown must_use tool {tool}")
                    for tool in s.get("must_not_use_tools", []):
                        if tool in tools:
                            errors.append(f"{name}/{s.get('id')}: real tool {tool} listed as forbidden")
    catalog = ROOT / "catalog" / "skills.json"
    if catalog.is_file():
        cdata = json.loads(catalog.read_text())
        cnames = {s["name"] for s in cdata["skills"]}
        for missing in sorted(found - cnames):
            errors.append(f"catalog missing skill {missing}")
        for ghost in sorted(cnames - found):
            errors.append(f"catalog names missing skill directory {ghost}")
        for s in cdata["skills"]:
            for rel in s.get("related_skills", []):
                if rel not in cnames:
                    errors.append(f"catalog {s['name']}: unknown related skill {rel}")
    extra = {p.name for p in SKILLS.glob("*/*") if p.is_dir() and p.name not in found}
    for name in sorted(extra):
        errors.append(f"unexpected skill directory: {name}")
    print(f"Checked {len(found)} skills against {len(tools)} registered tools.")
    for e in errors:
        print("ERROR:", e)
    print("OK" if not errors else f"{len(errors)} error(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
