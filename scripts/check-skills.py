# /// script
# requires-python = ">=3.12"
# dependencies = ["skills-ref==0.1.1", "markdown-it-py==4.0.0"]
# ///
"""Validate skill packages and their local Markdown links without fetching URLs."""

import argparse
from collections import Counter
import json
from pathlib import Path
from urllib.parse import unquote, urlsplit

from markdown_it import MarkdownIt
from skills_ref import validate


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
    if args.scan_report:
        print(f"Confirmed security scan coverage for all {len(packages)} packages.")


if __name__ == "__main__":
    main()
