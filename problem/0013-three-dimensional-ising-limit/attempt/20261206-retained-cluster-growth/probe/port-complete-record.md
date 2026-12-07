# Complete outgoing graph

The [manifest](port-complete-record-manifest.json) lists the file directory, compressed size, and SHA-256 digest for each chain. Each gzip file contains one JSON object per archived sweep. The collection covers the same four free chains and 32 saved sweeps per chain at sides 64 and 128 as the [two-layer replay](two-port-record.md).

## Graph

Each row has `side`, `chain`, `sample`, and two `shadows`. The two shadows reuse the independent inner background streams in their original order.

* `gates`, an array of eight parent lists. Each list contains every passive group with a site on the future root seam, including groups with zero contacts to the inner seeds. Entries are `[mass, [n0, ..., n7]]`. The mass is the sum of the constituent native component masses. The count `ni` includes all raw inner seam sites between the group and seed `i`. The ordering is decreasing mass, with equal masses resolved using the least constituent site index.
* `outer`, the sorted list of triples `[u, v, multiplicity]` with `u < v`. The multiplicity counts all raw physical root seam sites between a pair of pre-opening vertices. Original seed IDs remain `8*parent + local_octant`. A gate at rank `r` within parent `p` has ID `64 + sum(len(gates[q]) for q < p) + r`.

The collector checks that each of the 12 parent faces contributes exactly `(side/2)^2` raw seam sites in both shadows. It filters each shadow to the first 32 gates per parent, maps those IDs to `64 + 32*parent + rank`, and compares both the gate lists and the induced outer edges to the [archived cap-32 graph](port-reserve-record.md). The inner two-layer record must also reproduce byte for byte, and the original native archive audit runs for every sweep.

## Replay

```sh
uv --no-cache run --no-project python probe/port-complete-record.py
```

This uses the same native sampler, archived chain metadata, and shadow seeds as the two earlier collectors. It stages the gzip files in a temporary directory and calculates their digests. Below 50 MB total compressed size, it places them in `data/port-complete`. For a larger collection, the manifest points to the staged directory.

## Holdout

```sh
uv --no-cache run --no-project python probe/port-complete-record.py --size 256
```

This replays the first 32 samples of each of the four archived side-256 chains with child side 64. The replay produces the inner two-layer record, the complete outgoing graph, and a cap-32 graph from the original capped observer. Both observers use the same two inner shadows within each sweep. The cap-32 projection of the complete graph must match the capped observer's graph exactly. The replay also compares the original native ranks, second moment, and seam counts with the archive and the eight native parent maxima with the earlier side-256 root records.

Each chain's verified inner and capped files are published in `data/two-port` and `data/port-reserve` before its complete file appears. The [holdout manifest](port-complete-record-holdout-manifest.json) records paths, sizes, and digests separately from the side-64 and side-128 collection.
