# /// script
# requires-python = ">=3.12"
# dependencies = ["skills-ref==0.1.1", "markdown-it-py==4.0.0"]
# ///
"""Validate skill packages, local Markdown links, and skills.sh.json without fetching URLs."""

import argparse
from collections import Counter
import json
from pathlib import Path
from urllib.parse import unquote, urlsplit

from markdown_it import MarkdownIt
from skills_ref import validate

SKILLSH_KEYS = {"$schema", "schema", "notGrouped", "groupings", "paths"}


def check_skillsh_config(root: Path, packages: list[Path]) -> tuple[list[str], str]:
    """Validate the optional skills.sh.json at the repository root against the packages."""
    config_path = root.parent / "skills.sh.json"
    if not config_path.exists():
        return [], ""
    try:
        data = json.loads(config_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        return [f"skills.sh.json: {exc}"], ""
    if not isinstance(data, dict):
        return ["skills.sh.json: root must be an object"], ""
    errors = []
    unknown = sorted(set(data) - SKILLSH_KEYS)
    if unknown:
        errors.append(f"skills.sh.json: unknown keys {unknown}")
    if data.get("notGrouped") not in (None, "top", "bottom"):
        errors.append("skills.sh.json: notGrouped must be 'top' or 'bottom'")
    groupings = data.get("groupings")
    if not isinstance(groupings, list) or not groupings:
        errors.append("skills.sh.json: groupings must be a non-empty array")
        return errors, ""
    names = {package.name for package in packages}
    referenced: set[str] = set()
    for index, group in enumerate(groupings):
        if not isinstance(group, dict):
            errors.append(f"skills.sh.json: groupings[{index}] must be an object")
            continue
        title = group.get("title")
        skills = group.get("skills")
        if not isinstance(title, str) or not title.strip():
            errors.append(f"skills.sh.json: groupings[{index}] needs a title")
        if "description" in group and not isinstance(group["description"], str):
            errors.append(f"skills.sh.json: groupings[{index}].description must be a string")
        if not isinstance(skills, list) or not skills:
            errors.append(f"skills.sh.json: groupings[{index}] needs a non-empty skills array")
            continue
        for skill in skills:
            if not isinstance(skill, str) or not skill.strip():
                errors.append(f"skills.sh.json: groupings[{index}] contains an invalid skill name")
                continue
            if skill not in names:
                errors.append(f"skills.sh.json: unknown skill {skill!r}")
            referenced.add(skill)
    summary = f"{len(groupings)} groups, {len(referenced)} skills"
    return errors, summary


def links(tokens):
    for token in tokens:
        if token.type in {"link_open", "image"}:
            yield token.attrGet("href" if token.type == "link_open" else "src")
        yield from links(token.children or ())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, nargs="?", default=Path("skills"))
    parser.add_argument("--scan-report", type=Path)
    args = parser.parse_args()
    root = args.root.resolve()
    packages = sorted(path for path in root.iterdir() if path.is_dir())
    if not packages:
        parser.error("No skill packages found")

    errors = []
    markdown = MarkdownIt()
    local_count = 0
    for package in packages:
        errors.extend(f"{package.name}: {error}" for error in validate(package))
        for document in sorted(package.rglob("*.md")):
            for target in links(markdown.parse(document.read_text(encoding="utf-8"))):
                url = urlsplit(target)
                if url.scheme or url.netloc or not url.path or url.path.startswith("/"):
                    continue
                local_count += 1
                destination = (document.parent / unquote(url.path)).resolve()
                if not destination.is_relative_to(root) or not destination.exists():
                    errors.append(f"{document.relative_to(root)}: invalid local link {target!r}")

    config_errors, config_summary = check_skillsh_config(root, packages)
    errors.extend(config_errors)

    if args.scan_report:
        report = json.loads(args.scan_report.read_text(encoding="utf-8"))
        expected = Counter(package.name for package in packages)
        scanned = Counter(result["skill_name"] for result in report["results"])
        if scanned != expected or report["summary"]["total_skills_scanned"] != len(packages):
            errors.append(f"Scan coverage mismatch: expected {dict(expected)}, got {dict(scanned)}")
        for result in report["results"]:
            if result.get("error") or not result.get("analyzers_used"):
                errors.append(f"{result['skill_name']}: no completed scan")

    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Validated {len(packages)} skill packages and {local_count} local Markdown links.")
    if config_summary:
        print(f"Validated skills.sh.json ({config_summary}).")
    if args.scan_report:
        print(f"Confirmed security scan coverage for all {len(packages)} packages.")


if __name__ == "__main__":
    main()
