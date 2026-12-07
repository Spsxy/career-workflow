#!/usr/bin/env python3
"""Copy this portable skill to a Codex or Claude Code skill directory. No overwrite."""
import argparse
import shutil
from pathlib import Path

FILES = ["SKILL.md", "LICENSE", "agents/openai.yaml", "references/onboarding.md", "references/research.md",
         "references/applications.md", "references/hosts.md", "references/data-contract.md",
         "scripts/workspace.py", "scripts/install.py", "assets/dashboard.html", "assets/dashboard.css", "assets/dashboard.js"]

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", choices=["codex", "claude"], required=True)
    parser.add_argument("--project", type=Path, help="Existing project directory; default installs for this user")
    parser.add_argument("--dest", type=Path, help="Explicit skill directory, e.g. a legacy .codex/skills/career-workflow")
    args = parser.parse_args()
    source = Path(__file__).resolve().parents[1]
    base = args.project.expanduser().resolve() if args.project else Path.home()
    if args.project and not base.is_dir(): parser.error("Project directory does not exist")
    directory = ".agents" if args.host == "codex" else ".claude"
    dest = args.dest.expanduser().resolve() if args.dest else base / directory / "skills" / "career-workflow"
    if dest == source or source in dest.parents: parser.error("Destination must be outside the source skill")
    if dest.exists(): parser.error("Destination already exists; preserve it and choose a new destination or manually review the upgrade")
    for name in FILES:
        if not (source / name).is_file(): parser.error("Missing release file: " + name)
    dest.mkdir(parents=True)
    try:
        for name in FILES:
            target = dest / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(source / name, target)
    except Exception:
        print("Incomplete installation; inspect destination before retrying.")
        raise
    print("Installed:", dest)
    print("Start/reload the host and invoke " + ("$career-workflow" if args.host == "codex" else "/career-workflow"))

if __name__ == "__main__": main()
