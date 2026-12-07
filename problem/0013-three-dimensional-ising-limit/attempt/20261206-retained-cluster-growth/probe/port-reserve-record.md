# Outgoing passive-group record

`data/port-reserve/free-<side>-<chain>.jsonl.gz` pairs with the [two-layer native seam record](two-port-record.md) by `side`, `chain`, and `sample`. The collection uses the same four archived free chains and 32 saved sweeps per chain at sides 64 and 128.

## Gate

Each of the two `shadows` uses the corresponding independent inner background from the two-layer replay. For each parent, the collector considers every passive group that contains a site on one of the three outward faces across the future root seam. A passive native component with no inner seam contact is a singleton group. Groups with zero contacts to the eight inner seeds also qualify. Within each parent and shadow, the collector keeps the 32 heaviest qualifying groups, resolving equal masses by the least constituent linear site index.

* `gates` contains eight parent lists. Each element is `[mass, [n0, ..., n7]]`, where `ni` counts raw inner seam sites joining the passive group to seed `i`. The zero-based position in its parent list is its rank.
* `outer` contains `[u, v, multiplicity]` for raw root seam sites connecting two recorded groups or seeds. IDs satisfy `u < v`. Original seed IDs are `8*parent + local_octant`. Gate IDs are `64 + 32*parent + rank`.

The collector saves gate and seed membership before the inner physical seam opens. It reads all outer contact multiplicities from those saved labels before the root physical seam opens.

## Replay

```sh
uv --no-cache run --no-project python probe/port-reserve-record.py
```

The original two-layer record must reproduce byte for byte before each separate reserve file is published. In each shadow, the seed-only projection of `outer` must equal the original outer contact list. The collector checks that the retained positive-degree profiles and masses fit the corresponding original inner background and checks the parent mass bound for degree-zero gates. The original native archive audit also runs for every replay.
