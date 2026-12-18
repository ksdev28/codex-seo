"""Install the SEO skills for Codex without touching existing skills by default."""

from __future__ import annotations

import argparse
import shutil
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scope", choices=("project", "user"), default="project")
    parser.add_argument("--project", type=Path, default=Path.cwd())
    parser.add_argument("--force", action="store_true", help="Replace an existing SEO installation")
    args = parser.parse_args()

    source = Path(__file__).resolve().parent
    if args.scope == "project":
        agents = args.project.resolve() / ".agents"
    else:
        agents = Path.home() / ".agents"
    skills_target = agents / "skills"
    bundle_target = agents / "seo-suite"
    skill_sources = sorted(p for p in (source / "skills").iterdir() if (p / "SKILL.md").is_file())
    targets = [bundle_target, *(skills_target / p.name for p in skill_sources)]
    existing = [p for p in targets if p.exists()]
    if existing and not args.force:
        parser.error(f"{len(existing)} existing SEO targets found (first: {existing[0]}); nothing changed. Review them before using --force.")

    agents.mkdir(parents=True, exist_ok=True)
    skills_target.mkdir(parents=True, exist_ok=True)
    if args.force:
        for target in existing:
            if target.is_dir():
                shutil.rmtree(target)
            else:
                target.unlink()

    shutil.copytree(source, bundle_target, ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".git"))
    for skill in skill_sources:
        shutil.copytree(skill, skills_target / skill.name)
    print(f"Installed {len(skill_sources)} Codex skills in {skills_target}")
    print(f"Shared scripts and references: {bundle_target}")
    print("Restart Codex or open a new chat to refresh skill discovery.")


if __name__ == "__main__":
    main()
