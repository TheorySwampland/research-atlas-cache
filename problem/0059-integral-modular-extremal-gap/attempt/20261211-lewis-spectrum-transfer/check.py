"""Atlas 59. Check a source tree and compare verifier runs, without building Lean.

With no option, only read the extracted companion. With --logs, also check
local .txt stdout and .rc files. Only --run executes the five upstream programs.
The rational checks below concern the transfer of bounds, not interval arithmetic.
"""
from __future__ import annotations

import argparse
import ast
from fractions import Fraction as Q
import hashlib
import os
from pathlib import Path
import re
import subprocess
import sys

TREE = "89bdf230ad4bdc3ed90254fb8f3d19c0b859097c"
PROGRAMS = (
    "verify_spinning_integer_aux_analytic",
    "verify_spinning_integer_k4_exact_checks",
    "verify_spinning_integer_pf_unregularized",
    "certify_spinning_integer_small_delta",
    "certify_spinning_integer_exact_slope",
)


def require(ok: bool, description: str) -> None:
    if not ok:
        raise SystemExit(f"Failed check: {description}")


def git_hash(kind: bytes, data: bytes) -> bytes:
    return hashlib.sha1(kind + b" " + str(len(data)).encode() + b"\0" + data).digest()


def tree_hash(directory: Path) -> bytes:
    """The pinned archive contains ordinary files and directories only."""
    data = bytearray()
    for path in sorted(directory.iterdir(), key=lambda p: p.name.encode() + (b"/" if p.is_dir() else b"")):
        require(not path.is_symlink(), str(path))
        if path.is_dir():
            mode = b"40000"
            digest = tree_hash(path)
        else:
            require(path.is_file(), str(path))
            mode = b"100755" if path.stat().st_mode & 0o100 else b"100644"
            digest = git_hash(b"blob", path.read_bytes())
        data.extend(mode + b" " + path.name.encode() + b"\0" + digest)
    return git_hash(b"tree", data)


def check_constants(verifiers: Path) -> None:
    require(Q("9.658") + Q("1.276") + Q("3e-15") < Q("10.94"), "full slit")
    require(Q("58.8") - Q("10.94") - Q("3.73") > 40, "small parameter")
    margin = Q("58.8") - Q("13.2") - Q("8.4") - Q(".00165") / Q(".00005")
    require(margin * Q(".00005") ** 2 >= Q("1.05e-8"), "middle parameter")
    require(Q("-119.92") + 562 * Q(".004") < Q("-117.6"), "second derivative")

    source = ast.parse((verifiers / (PROGRAMS[-1] + ".py")).read_text())
    library = ast.parse((verifiers / "spinning_integer_arb_lib.py").read_text())
    sizes = {"M4b": (6, 2, 11), "M3": (3, 2, 10), "M2": (2, 2, 9), "M1": (9, 1, 4)}
    tables = {"M4b": "M4B_STR", "M3": "H.M3_COEFFS", "M2": "H.M2_COEFFS", "M1": "H.M1_COEFFS"}
    for name, (_, count, degree) in sizes.items():
        table = tables[name]
        module = library if table.startswith("H.") else source
        rows = next(ast.literal_eval(node.value) for node in module.body
                    if isinstance(node, ast.Assign) and ast.unparse(node.targets[0]) == table.split(".")[-1])
        require(len(rows) == count and all(len(row) == degree + 1 for row in rows), table)
        for row in rows:
            for coefficient in row:
                Q(coefficient)
    func = next(f for f in source.body if isinstance(f, ast.FunctionDef) and f.name == "check_5_regime4_boxes")
    # Only the top-level assignment selects the default 20 boxes.
    boxes = next(a.value.elts for a in func.body if isinstance(a, ast.Assign)
                 and ast.unparse(a.targets[0]) == "schedule")
    expected = [name for name, (n, _, _) in sizes.items() for _ in range(n)]
    require(len(boxes) == len(expected) == 20, "default schedule")
    end = Q(".0038")
    for i, (box, name) in enumerate(zip(boxes, expected)):
        family, coeff, scaled, lo, hi, _ = box.elts
        require(family.value == name and ast.unparse(coeff) == tables[name], f"box {i} table")
        require(scaled.value is (name != "M1"), f"box {i} scale")
        require(Q(lo.value) == end < Q(hi.value), f"box {i} endpoints")
        end = Q(hi.value)
        if i in (5, 8, 10, 19):
            require(end == Q({5: ".0075", 8: ".0125", 10: ".021", 19: ".072"}[i]), name)


def normalize(data: bytes) -> bytes:
    data = re.sub(rb"\bin \d+(?:\.\d+)?s\b", b"in <time>", data)
    return re.sub(rb"\bCERT_PROCS=\d+\b", b"CERT_PROCS=<workers>", data)


def run(verifiers: Path, logs: Path) -> None:
    require(__debug__, "run Python with assertions enabled")
    logs.mkdir(parents=True, exist_ok=False)
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", CERT_PROCS="1",
               CERT_POLY_LEGACY="1", CERT_EDGE_EXACT="0", CERT_EDGE_FINITE_EXACT="0",
               OMP_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1")
    env.pop("PYTHONOPTIMIZE", None)
    for name in PROGRAMS:
        print(f"Running {name}", file=sys.stderr, flush=True)
        with (logs / (name + ".txt")).open("xb") as stream:
            proc = subprocess.run([sys.executable, "-B", "-u", name + ".py"], cwd=verifiers,
                                  env=env, stdout=stream, stderr=subprocess.STDOUT, check=False)
        (logs / (name + ".rc")).write_text(f"{proc.returncode}\n")
        proc.check_returncode()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="clean unpacked GitHub archive")
    options = parser.add_mutually_exclusive_group()
    options.add_argument("--logs", type=Path, help="check an existing local run")
    options.add_argument("--run", type=Path, help="run the pinned programs in sequence and save new logs")
    args = parser.parse_args()
    root = args.source.resolve()
    require(tree_hash(root).hex() == TREE, "companion Git tree")
    verifiers = root / "verifiers"
    check_constants(verifiers)
    logs = args.run or args.logs
    if args.run:
        require(not args.run.resolve().is_relative_to(root), "new log directory outside source tree")
        run(verifiers, args.run)
    print("program\tsha256_normalized_stdout")
    for name in PROGRAMS:
        reference = normalize((verifiers / "logs" / (name + ".txt")).read_bytes())
        if logs:
            require((logs / (name + ".rc")).read_text().strip() == "0", name + " exit code")
            require(normalize((logs / (name + ".txt")).read_bytes()) == reference, name + " output")
        print(f"{name}\t{hashlib.sha256(reference).hexdigest()}")
    print("Tree, rational margins and 20 boxes checked.", file=sys.stderr)
    print("Matched local outputs and exit codes." if logs else "Read upstream logs only.", file=sys.stderr)


if __name__ == "__main__":
    main()
