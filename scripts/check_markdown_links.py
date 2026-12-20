"""Check repository-local Markdown links and heading anchors.

Scope: inline Markdown links of the form [label](target). External URLs are
intentionally not fetched; reference-style links and raw HTML links are not
parsed. This is a lightweight repository consistency check, not a full
CommonMark parser.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

LINK_RE = re.compile(r"(?<!)\[[^\]]*\]\(([^)]+)\)")
HEADING_RE = re.compile(r"^#{1,6}\s+(.+?)\s*#*\s*$", re.MULTILINE)


def slugify(heading: str) -> str:
    """Approximate GitHub's heading slug for ordinary Markdown headings."""
    heading = re.sub(r"[*_~]", "", heading).strip().lower()
    heading = re.sub(r"[^\w -]", "", heading)
    return re.sub(r"\s+", "-", heading.strip())


def heading_anchors(markdown: str) -> set[str]:
    """Return heading anchors, adding numeric suffixes for duplicate headings."""
    anchors: set[str] = set()
    counts: dict[str, int] = {}
    for match in HEADING_RE.finditer(markdown):
        base = slugify(match.group(1))
        count = counts.get(base, 0)
        counts[base] = count + 1
        anchors.add(base if count == 0 else f"{base}-{count}")
    return anchors


def extract_target(raw_target: str) -> str:
    """Remove optional Markdown title text and angle-bracket delimiters."""
    target = raw_target.strip()
    if target.startswith("<") and ">" in target:
        return target[1 : target.index(">")]
    return target.split(maxsplit=1)[0]


def validate_links(root: Path) -> list[str]:
    root = root.resolve()
    files = sorted(
        path for path in root.rglob("*.md")
        if ".git" not in path.parts and ".venv" not in path.parts
    )
    anchors_by_file = {
        path.resolve(): heading_anchors(path.read_text(encoding="utf-8"))
        for path in files
    }
    errors: list[str] = []

    for source in files:
        content = source.read_text(encoding="utf-8")
        for match in LINK_RE.finditer(content):
            target = extract_target(match.group(1))
            if not target or target.startswith(("mailto:", "tel:")):
                continue

            parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc:
                continue

            relpath = unquote(parsed.path)
            destination = (source.parent / relpath).resolve() if relpath else source.resolve()
            try:
                destination.relative_to(root)
            except ValueError:
                errors.append(
                    f"{source.relative_to(root)}: link escapes repository: {target}"
                )
                continue

            if not destination.exists():
                errors.append(f"{source.relative_to(root)}: missing target: {target}")
                continue

            if (
                parsed.fragment
                and destination.is_file()
                and destination.suffix.lower() == ".md"
            ):
                known_anchors = anchors_by_file.get(destination)
                if known_anchors is None:
                    known_anchors = heading_anchors(
                        destination.read_text(encoding="utf-8")
                    )
                if unquote(parsed.fragment).lower() not in known_anchors:
                    errors.append(
                        f"{source.relative_to(root)}: missing anchor: {target}"
                    )

    return errors


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    errors = validate_links(root)
    if errors:
        print("\n".join(errors))
        return 1
    count = sum(1 for _ in root.rglob("*.md"))
    print(f"Validated local Markdown links across {count} Markdown files.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
