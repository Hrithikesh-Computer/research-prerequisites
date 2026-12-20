"""Validate local Markdown links and anchors without third-party dependencies."""

from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
LINK_RE = re.compile(r"(?<!!)\\[[^\\]]*\\]\\(([^)]+)\\)")
HEADING_RE = re.compile(r"^#{1,6}\\s+(.+?)\\s*#*\\s*$", re.MULTILINE)


def slugify(heading: str) -> str:
    heading = re.sub(r"[*_~]", "", heading).strip().lower()
    heading = re.sub(r"[^\\w -]", "", heading)
    return re.sub(r"\\s+", "-", heading.strip())


def main() -> int:
    files = sorted(
        path for path in ROOT.rglob("*.md")
        if ".git" not in path.parts and ".venv" not in path.parts
    )
    headings = {
        path: {slugify(m.group(1)) for m in HEADING_RE.finditer(path.read_text(encoding="utf-8"))}
        for path in files
    }
    errors: list[str] = []

    for source in files:
        for match in LINK_RE.finditer(source.read_text(encoding="utf-8")):
            target = match.group(1).strip().strip("<>")
            if not target or target.startswith(("mailto:", "tel:")):
                continue
            parsed = urlsplit(target)
            if parsed.scheme or parsed.netloc:
                continue
            relpath = unquote(parsed.path)
            destination = (source.parent / relpath).resolve() if relpath else source.resolve()
            try:
                destination.relative_to(ROOT)
            except ValueError:
                errors.append(f"{source.relative_to(ROOT)}: link escapes repository: {target}")
                continue
            if not destination.exists():
                errors.append(f"{source.relative_to(ROOT)}: missing target: {target}")
                continue
            if parsed.fragment and destination.is_file() and destination.suffix.lower() == ".md":
                known = headings.get(destination)
                if known is None:
                    known = {
                        slugify(m.group(1))
                        for m in HEADING_RE.finditer(destination.read_text(encoding="utf-8"))
                    }
                if unquote(parsed.fragment).lower() not in known:
                    errors.append(f"{source.relative_to(ROOT)}: missing anchor: {target}")

    if errors:
        print("\\n".join(errors))
        return 1
    print(f"Validated local Markdown links across {len(files)} files.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
