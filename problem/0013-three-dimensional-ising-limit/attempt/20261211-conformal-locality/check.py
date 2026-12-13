"""Check local Markdown navigation and math delimiters. No mathematical claims are tested."""

from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parent
PROBLEM = ROOT.parent.parent
LINK = re.compile(r"(?<!!)\[[^\[\]\n]*\]\(([^()\n ]+)\)|^\[[^\]]+\]:\s+(\S+)", re.M)
MATH_ENV = re.compile(r"\\(begin|end)\{([^{}]+)\}")
INLINE = re.compile(r"(?<!\\)\$(?!\$)")


def inspect_page(path: Path) -> tuple[set[Path], list[str]]:
    references, errors, stack = set(), [], []
    display = False
    lines = path.read_text().splitlines()
    if not lines or not re.match(r"^# \S", lines[0]):
        errors.append("missing page title at start, possible truncated page")
    for number, line in enumerate(lines, 1):
        if line.rstrip() != line:
            errors.append(f"{number} trailing space")
        source = re.sub(r"`[^`]*`", "", line)
        if not display:
            for link in LINK.finditer(source):
                target = urlsplit(link[1] or link[2])
                if target.scheme or target.netloc or not target.path:
                    continue
                ref = (path.parent / unquote(target.path)).resolve()
                if ref.is_relative_to(PROBLEM) and not ref.exists():
                    errors.append(f"{number} missing {target.path}")
                if ref.is_relative_to(ROOT):
                    references.add(ref)
        if source.count("$$") % 2:
            display = not display
        if len(INLINE.findall(source.replace("$$", ""))) % 2:
            errors.append(f"{number} unpaired inline dollar")
        for action, name in MATH_ENV.findall(source):
            if action == "begin":
                stack.append(name)
            elif not stack or stack.pop() != name:
                errors.append(f"{number} unexpected end of {name}")
    if display or stack:
        errors.append("unclosed display or math environment")
    return references, errors


def main() -> int:
    pages = sorted(ROOT.rglob("*.md"))
    graph = {}
    count = 0
    for page in pages:
        graph[page], errors = inspect_page(page)
        for error in errors:
            print(page.relative_to(ROOT), error)
            count += 1
    seen = set()
    queue = [ROOT / "ATTEMPT.md"]
    while queue:
        current = queue.pop()
        if current not in seen:
            seen.add(current)
            queue.extend(graph.get(current, ()))
    for page in sorted(set(pages) - seen):
        print("unlinked from ATTEMPT.md", page.relative_to(ROOT))
        count += 1
    print(f"{len(pages)} pages, {count} issues")
    return int(bool(count))


if __name__ == "__main__":
    sys.exit(main())
