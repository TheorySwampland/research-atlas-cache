#!/usr/bin/env bash
# Delete only the eight merged temporary branches of BFSS attempt 0069.
# No remote deletion was performed by the research session.
# Usage: bash cleanup-branch.sh             # verified dry run
#        bash cleanup-branch.sh --apply     # perform the atomic deletion
# Requires Git and normal authenticated push access to the fixed repository.
# Uses explicit SHA leases; any changed branch aborts the whole transaction.
# Git semantics: https://git-scm.com/docs/git-push
set -euo pipefail

mode="${1:---dry-run}"
if (( $# > 1 )) || [[ "$mode" != "--dry-run" && "$mode" != "--apply" ]]; then
  printf 'Usage: bash %s [--dry-run|--apply]\n' "$0" >&2
  exit 2
fi
command -v git >/dev/null || { echo 'Git is required.' >&2; exit 2; }
repo='https://github.com/TheorySwampland/research-atlas-cache.git'
tmp="$(mktemp -d)"
trap 'rm -rf -- "$tmp"' EXIT

git init --bare --quiet "$tmp/repo.git"
# Fetch current main completely so every squash-merge ancestry check is real.
git --git-dir="$tmp/repo.git" fetch --quiet --no-tags "$repo" \
  refs/heads/main:refs/heads/main
git ls-remote --heads "$repo" > "$tmp/head"

leases=()
refspecs=()
while IFS='|' read -r branch expected merged pr; do
  [[ -n "$branch" ]] || continue
  [[ "$branch" == attempt/0069-* ]] || { echo 'Invalid allowlist.' >&2; exit 2; }
  ref="refs/heads/$branch"
  actual="$(awk -v r="$ref" '$2==r {print $1}' "$tmp/head")"
  if [[ -z "$actual" ]]; then
    printf 'Already absent: %s\n' "$branch"
    continue
  fi
  if [[ "$actual" != "$expected" ]]; then
    printf 'ABORT: %s moved after verification (PR #%s).\n' "$branch" "$pr" >&2
    exit 1
  fi
  if ! git --git-dir="$tmp/repo.git" merge-base --is-ancestor "$merged" refs/heads/main; then
    printf 'ABORT: PR #%s squash merge is not retained by current main.\n' "$pr" >&2
    exit 1
  fi
  leases+=("--force-with-lease=$ref:$expected")
  refspecs+=(":$ref")
  printf 'Verified PR #%s: %s at %s\n' "$pr" "$branch" "$actual"
done <<'MANIFEST'
attempt/0069-threshold-boundary-20261027-80a2594|80a2594367721831e04b7d51ba28a0300159def2|608d15df703ab21d22a7a84adb26bc4275e3d9e3|1
attempt/0069-threshold-boundary-batch002-b592e29d|b592e29d6e8f1d6e3dedc1649c86e14afde65799|f86924b420a63a716315b60261c29e59663620c8|2
attempt/0069-threshold-superspin-admission-batch003|6abed2ca675eb21258541a846adfb56f212d1874|197c684e7719b8f6e2e40cc86aef35461e24ddb1|3
attempt/0069-zero-average-batch004|01a49cdb2a58bdd2b09d4c90c6c23d94f7b2613e|b75706edfd24015461bc140dfbe498524b037dce|4
attempt/0069-frozen-energy-selection-batch005|b72476ab2c8970e12e65948df8f4339ecbbb353c|c0fa8ac24128526310d7b52267569fb16ca77839|5
attempt/0069-complete-hermite-detector-batch006|6db827b5ebe471d39800a4f52bb1b3530b456d3e|b0eee3693e592de846b3788f716e2490ac6c93a3|6
attempt/0069-charge-compactness-batch007|414be523b46a2fde56a90b584f1f0474ddd40611|4f1a883aafd48a59d2c54bd15dbaafd6d7aad0c0|7
attempt/0069-spatial-charge-bound-batch008|46b9741a9e958b6ab947ca683ca1ecba23c69a10|3829b8a45a863b7fc1aec96371b5248f61be640d|8
MANIFEST

if (( ${#refspecs[@]} == 0 )); then
  echo 'All eight allowlisted branches are already absent.'
  exit 0
fi
opts=(--porcelain --atomic)
if [[ "$mode" == "--dry-run" ]]; then
  opts+=(--dry-run)
  echo 'Dry run only; no refs will be deleted.'
else
  echo 'Applying atomic deletion of the verified allowlist only.'
fi
# No fallback to a non-atomic or unleased push is permitted.
git --git-dir="$tmp/repo.git" push "${opts[@]}" "${leases[@]}" "$repo" "${refspecs[@]}"
