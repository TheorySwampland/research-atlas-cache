# Two-layer native seam record

`data/two-port/free-<side>-<chain>.jsonl.gz` stores one JSON object per saved sweep. The collection uses the first 32 saved sweeps of each of the four archived free-cube chains at sides 64 and 128. Chain and sample indices start at zero.

## Geometry

Write `b = side / 4` and `s = side / 2`. Before the seam inside an `s`-parent opens, the collector chooses the largest native component in each of its eight `b`-children. Equal masses favor the component containing the least linear site index `x*side² + y*side + z`. Parent octants and each parent's local octants both use the index `4*xbit + 2*ybit + zbit`.

* `side`, `chain`, and `sample` identify the archived sweep. `parents` contains eight entries in parent octant order.
* Each parent has `masses` and `active_sites` in local octant order and `direct` in the face-pair order `01, 02, 04, 13, 15, 23, 26, 37, 45, 46, 57, 67`. The direct counts include all raw seam sites linking the two seeds. The collector uses only the inner parent seam for these fields.
* Each parent's `independent` contains two shadow repetitions. The collector groups the raw inner seam sites for each pair of passive components into a bundle. A bundle with `n` sites opens independently with probability `tanh(n*atanh(1/5))`. The resulting passive clusters have `multi` entries `[[n0, ..., n7], frequency, sum_mass]` and `pendant` entries `[terminal, n, frequency, sum_mass]`, as in the [root shadow schema](star-port-record.md#shadow-background).
* `outer` contains triples `[first_seed, second_seed, multiplicity]` for the raw outer seam sites whose endpoints belong to two of the 64 original seeds. Each global seed index is `8*parent + local_octant`. The collector saves seed membership before the inner seams open and reads those saved labels when counting outer sites.
* `native.parent_maxima` contains the eight largest physical native component masses after the inner parent seams open and before the outer seam opens. `native.root_largest` and `native.root_open` give the largest final native mass and the number of physically open outer seam bonds.

## Replay

```sh
uv --no-cache run --no-project python probe/two-port-record.py
```

The archive fixes the chain seed and burn-in. A separate chain seed derived from `native-two-layer-passive-shadow/1/<side>/<chain>` keys the shadow stream by sample, parent, and repetition. Before publishing a file, the collector compares both native seam counts, the native second moment, and the first 256 native mass ranks against the original archive. It also compares the eight physical parent maxima with the masses in the earlier paired [native root seam records](star-port-record.md).
