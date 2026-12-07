# Native root seam record

The free-cube replay writes one JSON object per saved sweep to `data/star-port/free-<side>-<chain>.jsonl.gz`. The initial collection uses the first 32 saved sweeps of each of the four original chains at each side 32, 64, and 128. Chain and sample indices start at zero.

## Geometry

The observer reads the native forest after the lower seams finish and before the sampler draws the first root-seam bond. Octants are indexed by `4*xbit + 2*ybit + zbit`. Each active is the largest component in its octant, with ties resolved by the least site index `x*side² + y*side + z` in the component.

* `side`, `chain`, and `sample` identify the replay row. `masses` and `active_sites` each have eight entries in octant order.
* `direct` contains the number of raw physical seam sites joining the two actives on each face. The order of octant pairs is `01, 02, 04, 13, 15, 23, 26, 37, 45, 46, 57, 67`. `direct_open` contains the corresponding physically open counts.
* `passive` contains entries `[octant, [n0, ..., n7], frequency, sum_mass]` for native passive components with raw contacts to at least two distinct actives. The count `ni` includes all physical seam sites between the passive and active `i`. Identical profiles at a given octant are grouped, and their masses are summed.
* `pendant` contains entries `[terminal, n, frequency, sum_mass]` for native passive components with raw contacts to exactly one active. Identical profiles are grouped across octants.
* `background` groups passive components after contracting every physically open root seam bond with two passive endpoints. Its `multi` entries are `[[n0, ..., n7], frequency, sum_mass]` and can touch up to eight actives. Its `pendant` entries have the same format as the ordinary pendant entries. The direct and passive-to-active seam sites retain their raw counts. Passive components with zero raw contacts to actives are omitted from both profile sets.

## Physical control

* `native_open_direct` is the largest total active mass connected by physically open direct active-to-active links.
* `native_open_star` also admits paths through the saved ordinary passive components. It credits active masses.
* `native_open_star_mass` additionally credits each ordinary passive mass once when the passive has at least one physical open link to an active.
* `native_open_all` uses the original full native connectivity and credits active masses.
* `native_open_background_mass` is the largest mass among components with an active in the original native forest. The observer reconstructs the native connectivity and full mass of each active's component from the contracted passive graph and the observed open active links, and compares both against the original forest.
* `native_open_root` is the total number of physically open root seam bonds. `native_final_largest` is the largest mass of any component in the completed native box.

## Replay

Run from the attempt directory.

```sh
uv --no-cache run --no-project python probe/star-port-replay.py
```

The script uses the archive seed and burn-in metadata shared with the earlier layer probe. The observer leaves the native forest and random draws untouched. Before writing a compressed chain file, the script compares every replayed sweep's lower and root native opening counts, native second moment, and first 256 native mass ranks with the original archive. It also checks that passive contraction preserves the raw contact count at each terminal.

## Shadow background

`data/star-port/mixed-<side>-<chain>.jsonl.gz` pairs with the physical records by `side`, `chain`, and `sample`. The collector groups the raw physical seam sites for each pair of passive endpoints into one bundle and computes its independent opening probability as `t_n = tanh(n*atanh(1/5))`, where `n` is the number of sites in the bundle. Each entry in `independent` contracts the bundles sampled open in one of four independent repetitions. Each contracted repetition supplies a `multi` and a `pendant` list in the same format as the physical background.

The `cycle` repetition starts from the corresponding independent sample. The collector uses the geometry to select edge-disjoint four-cycles greedily. It pairs wedges with the same endpoints and considers centers of bundle degree at most 24. For a selected cycle, let `a` be the product of its four independent opening probabilities. At random-cluster weight 2, the free four-cycle law multiplies the weight of the all-open sample by 2 and leaves the relative weights of all other samples unchanged. For each cycle separately, forcing all four bundles open with probability `a/(1+a)` gives this law. The resulting background is a product of free cycle and singleton block laws. Its connectivity dominates the paired independent background.

`shadow_seed` stores a decimal chain seed derived from `native-root-passive-shadow/1/<side>/<chain>` by the existing seed helper. The sampler derives separate random streams for each sample, repetition, and drawing step for bundle openings or cycle overrides. `passive_bundles` and `cycle_blocks` give the geometry counts. `cycle_overrides` gives the four counts of cycles forced open, including forces on cycles that were already open. The collector checks both archived native observables and preservation of every active's incident seam count in both shadow backgrounds.

```sh
uv --no-cache run --no-project python probe/star-port-mixed.py
uv --no-cache run --no-project python probe/star-port-mixed.py --size 256 --with-base
```

The second command writes both the physical and shadow records for side 256 in a single replay of the four original chain prefixes.
