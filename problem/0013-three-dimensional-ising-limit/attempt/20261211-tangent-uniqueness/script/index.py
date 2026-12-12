"""List thematic research notes and verify the local links used in the entry pages."""

from pathlib import Path
import argparse
import re

root = Path(__file__).resolve().parents[1]
section = {
    "transport": "两种格宽的联合构造",
    "shell": "原格伸缩与径向传递",
    "defect": "镜面奇投影与缺陷",
    "entropy": "观测、局部辨识与环面",
    "higher": "多点融合与层间相互作用",
    "thermal": "热响应的长距离投影",
    "fk": "随机簇、表面与分隔",
    "box": "带噪条件分布",
    "harnack": "局部估计与柱状几何",
    "rigidity": "谱与方差",
    "scale": "温度与外场",
    "field": "磁源、压力和零点",
    "core": "全尺度比较的基础",
    "quadratic": "二次观测与重叠",
}


def notes():
    for folder in root.iterdir():
        if folder.is_dir() and not folder.name.startswith(".") and folder.name != "tmp":
            yield from folder.rglob("*.md")


def index_text():
    lines = [
        "# 笔记索引",
        "",
        "先看[研究入口](ATTEMPT.md)。以下按目录列出工作稿，一篇对应一个问题。标题反映各稿所讨论的命题，个别推导有额外前提。用 `uv run python -B script/index.py` 重建。",
    ]
    paths = []
    for folder, heading in section.items():
        lines += ["", "## " + heading, ""]
        for path in sorted((root / folder).rglob("*.md")):
            first = next(line for line in path.read_text().splitlines() if line.startswith("# "))
            title = first[2:].strip()
            lines.append(f"* [{title}]({path.relative_to(root)})")
            paths.append(path)
    unindexed = set(notes()) - set(paths)
    if unindexed:
        raise ValueError(f"Add a section for {unindexed}")
    return "\n".join(lines) + "\n"


def check_links():
    pattern = re.compile(r"\]\(([^()\n]+\.(?:py|md|pdf|tex|zip)(?:#[^)]*)?)\)|^\[[^\]\n]+\]:\s+(\S+)", re.M)
    seen = 0
    for path in sorted([*root.glob("*.md"), *notes()]):
        for m in pattern.finditer(path.read_text()):
            link = m[1] or m[2]
            if link.startswith(("http:", "https:", "#")):
                continue
            dest = path.parent / link.split("#")[0]
            if not dest.exists():
                raise ValueError(f"Broken local link in {path.relative_to(root)}: {link}")
            seen += 1
    print(f"Verified {seen} local links")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    target = root / "INDEX.md"
    result = index_text()
    if args.check:
        if target.read_text() != result:
            raise SystemExit("INDEX.md needs to be rebuilt")
    else:
        target.write_text(result)
    check_links()
