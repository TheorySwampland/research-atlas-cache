"""Maintain the problem directories of research-atlas-cache from PROBLEM.toml.

Commands:
    sync    Create each registered problem directory, write its problem.md snapshot
            from the local Atlas clone at the registered commit, and regenerate PROBLEM.out.md
            with the attempt count of each problem.
    check   Verify that snapshots match the registered source, that every directory under
            problem/ is registered, and that PROBLEM.out.md is up to date. Exit 1 on any finding.

A snapshot is the Atlas file with its relative links pointed at the Atlas repository, at the same commit, and with
the addresses of the repositories under `moved` in PROBLEM.toml, in links and in text, changed to their new address.
"""

import argparse
import posixpath
import re
import subprocess
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REGISTRY = ROOT / "PROBLEM.toml"
VIEW = ROOT / "PROBLEM.out.md"
PROBLEM_DIR = ROOT / "problem"
DEFAULT_ATLAS = Path.home() / "Project/Research/TopicRef/theoretical-physics--problem-atlas--chimingchang"
LINK_PATTERN = re.compile(r"(\]\(|^\[[^\]\n]+\]:[ \t]*)([^)\s]+)", re.M)
DIRECTORY_PATTERN = re.compile(r"^(\d{4})-[a-z0-9]+(-[a-z0-9]+)*$")


def load_registry():
    with REGISTRY.open("rb") as file:
        data = tomllib.load(file)
    return {**data["source"], "moved": data.get("moved", {})}, data["problem"]


def upstream(atlas, commit, path):
    result = subprocess.run(
        ["git", "-C", str(atlas), "show", f"{commit}:{path}"],
        capture_output=True,
        check=True,
    )
    return result.stdout


def snapshot(atlas, source, problem):
    commit, path = problem["commit"], problem["path"]
    content = upstream(atlas, commit, path)
    listing = subprocess.run(
        ["git", "-C", str(atlas), "ls-tree", "-r", "-t", "--name-only", commit], capture_output=True, check=True, text=True
    )
    existing = set(listing.stdout.splitlines())

    def localize(match):
        for old, new in source["moved"].items():
            if match.group(2).startswith(old + "/"):
                return match.group(1) + new + match.group(2).removeprefix(old)
        file, mark, anchor = match.group(2).partition("#")
        target = posixpath.normpath(posixpath.join(posixpath.dirname(path), file))
        if not file or target not in existing:
            return match.group(0)
        return f"{match.group(1)}{source['repository'].rstrip('/')}/blob/{commit}/{target}{mark}{anchor}"

    text = LINK_PATTERN.sub(localize, content.decode())
    for old, new in source["moved"].items():
        name = re.escape(old.removeprefix("https://github.com/"))
        text = re.sub(rf"(?<![\w.-]){name}(?![\w-])", new.removeprefix("https://github.com/"), text)
    return text.encode()


def attempt_count(directory):
    attempt = PROBLEM_DIR / directory / "attempt"
    return sum(1 for path in attempt.iterdir() if path.is_dir()) if attempt.is_dir() else 0


def render_view(source, problems):
    repository = source["repository"].rstrip("/")
    lines = [
        "# Problem",
        "",
        f"Source: [{repository.removeprefix('https://github.com/')}]({repository}).",
        "",
        "| ID | Directory | Title | Attempt |",
        "| --- | --- | --- | --- |",
    ]
    for problem in sorted(problems, key=lambda p: p["id"]):
        link = f"{repository}/blob/{problem['commit']}/{problem['path']}"
        title = problem["title"].replace("|", "\\|")
        lines.append(f"| {problem['id']} | [`{problem['directory']}`](problem/{problem['directory']}/problem.md) | [{title}]({link}) | {attempt_count(problem['directory'])} |")
    return "\n".join(lines) + "\n"


def sync(atlas):
    source, problems = load_registry()
    for problem in problems:
        directory = PROBLEM_DIR / problem["directory"]
        directory.mkdir(parents=True, exist_ok=True)
        (directory / "problem.md").write_bytes(snapshot(atlas, source, problem))
    VIEW.write_text(render_view(source, problems))
    print(f"Synced {len(problems)} problems.")
    return 0


def check(atlas):
    source, problems = load_registry()
    finding = []
    seen_directory, seen_id = set(), set()
    for problem in problems:
        name = problem["directory"]
        match = DIRECTORY_PATTERN.match(name)
        if not match or int(match.group(1)) != problem["id"]:
            finding.append(f"{name}: directory name does not match the pattern or ID {problem['id']}")
        if name in seen_directory or problem["id"] in seen_id:
            finding.append(f"{name}: duplicate directory or ID")
        seen_directory.add(name)
        seen_id.add(problem["id"])
        local = PROBLEM_DIR / name / "problem.md"
        if not local.is_file():
            finding.append(f"{name}: missing problem.md")
        elif local.read_bytes() != snapshot(atlas, source, problem):
            finding.append(f"{name}: problem.md differs from {problem['path']} at {problem['commit'][:7]}")
    if PROBLEM_DIR.is_dir():
        for directory in sorted(PROBLEM_DIR.iterdir()):
            if directory.is_dir() and directory.name not in seen_directory:
                finding.append(f"{directory.name}: not registered in PROBLEM.toml")
    if not VIEW.is_file() or VIEW.read_text() != render_view(source, problems):
        finding.append("PROBLEM.out.md: out of date; run sync")
    for line in finding:
        print(line)
    print(f"Checked {len(problems)} problems: {len(finding)} finding(s).")
    return 1 if finding else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", choices=["sync", "check"])
    parser.add_argument("--atlas", type=Path, default=DEFAULT_ATLAS, help=f"local Atlas clone (default: {DEFAULT_ATLAS})")
    args = parser.parse_args()
    return {"sync": sync, "check": check}[args.command](args.atlas)


if __name__ == "__main__":
    sys.exit(main())
