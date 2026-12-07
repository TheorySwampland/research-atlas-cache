#!/bin/sh
set -eu
L=$1
n=$2
seed=$3
here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
root=$(git -C "$here" rev-parse --show-toplevel)
build=$(mktemp -d "${TMPDIR:-/tmp}/ising-gates.XXXXXX")
# Pinned host, never edit the upstream attempt.
path=problem/0013-three-dimensional-ising-limit/attempt/20261205-fk-overlap-growth/probe/relay-sample.cpp
git -C "$root" show 7c0526a2c5ead61df36ff14d48705094bff88d86:"$path" |
    sed 's/^private:/public:/; /^int main(/,$d' > "$build/probe.cpp"
cat "$here/adapter.cpp" >> "$build/probe.cpp"
"${CXX:-clang++}" -O3 -std=c++20 "$build/probe.cpp" -o "$build/probe"
"$build/probe" "$L" "$n" "$seed"
