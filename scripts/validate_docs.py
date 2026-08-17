from __future__ import annotations

from pathlib import Path
import re
import sys


ROOT = Path(__file__).resolve().parents[1]

REQUIRED_PATHS = [
    "README.md",
    "AGENTS.md",
    "SYSTEM_PROMPT.md",
    "OPERATING_PROTOCOL.md",
    "JOB_SEARCH_PROFILE.md",
    "POSITIONING.md",
    "SERVICES.md",
    "QUALITY_BAR.md",
    "ANTI_PATTERNS.md",
    "DECISION_RULES.md",
    "CHATGPT_SETUP.md",
    "CHATGPT_PERFORMANCE.md",
    "CODEX_SETUP.md",
    "CLAUDE_SETUP.md",
    "OPENAI_SURFACES_CHECKLIST.md",
    "CLAUDE.md",
    "MCP.md",
    "CHANGELOG.md",
    "LICENSE",
    "llms.txt",
    "KNOWLEDGE/filosofia.md",
    "KNOWLEDGE/processo-mental.md",
    "KNOWLEDGE/design.md",
    "KNOWLEDGE/marketing.md",
    "CLIENTES/template-cliente.md",
    "PLAYBOOKS/discovery-e-diagnostico.md",
    "PROMPTS/diagnostico.md",
    "TEMPLATES/template-principio.md",
    "EXEMPLOS/README.md",
    "SKILLS/README.md",
    "SKILLS/direcao-visual/SKILL.md",
    "SKILLS/consistencia-de-marca/SKILL.md",
    "SKILLS/ux-da-informacao/SKILL.md",
    "EVALS/skills-visuais.md",
    ".codex/config.toml",
    ".claude/settings.json",
]

FORBIDDEN_PATTERNS = [
    re.compile(r"(^|[^A-Za-z0-9_])TODO([^A-Za-z0-9_]|$)"),
    re.compile(r"(^|[^A-Za-z0-9_])TBD([^A-Za-z0-9_]|$)"),
    re.compile(r"lorem ipsum", re.IGNORECASE),
]

REQUIRED_SKILL_HEADINGS = [
    "## Objetivo",
    "## Entradas obrigatorias",
    "## Processo",
    "## Criterios de aprovacao",
    "## Anti-padroes",
]


def ensure_required_paths() -> list[str]:
    errors: list[str] = []
    for rel_path in REQUIRED_PATHS:
        if not (ROOT / rel_path).exists():
            errors.append(f"missing required path: {rel_path}")
    return errors


def ensure_agents_size() -> list[str]:
    agents_path = ROOT / "AGENTS.md"
    line_count = len(agents_path.read_text(encoding="utf-8").splitlines())
    if line_count > 120:
        return [f"AGENTS.md exceeds 120 lines: {line_count}"]
    return []


def ensure_no_placeholders() -> list[str]:
    errors: list[str] = []
    for path in ROOT.rglob("*.md"):
        text = path.read_text(encoding="utf-8")
        for pattern in FORBIDDEN_PATTERNS:
            if pattern.search(text):
                errors.append(
                    f"placeholder pattern '{pattern.pattern}' found in {path.relative_to(ROOT)}"
                )
    return errors


def ensure_skill_schema() -> list[str]:
    errors: list[str] = []
    skill_paths = list((ROOT / "SKILLS").glob("*/SKILL.md"))

    if not skill_paths:
        return ["no formal skills found in SKILLS/*/SKILL.md"]

    for path in skill_paths:
        text = path.read_text(encoding="utf-8")
        for heading in REQUIRED_SKILL_HEADINGS:
            if heading not in text:
                errors.append(
                    f"missing heading '{heading}' in {path.relative_to(ROOT)}"
                )
    return errors


def main() -> int:
    errors = []
    errors.extend(ensure_required_paths())
    errors.extend(ensure_agents_size())
    errors.extend(ensure_no_placeholders())
    errors.extend(ensure_skill_schema())

    if errors:
        print("validation failed")
        for error in errors:
            print(f"- {error}")
        return 1

    print("validation passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
