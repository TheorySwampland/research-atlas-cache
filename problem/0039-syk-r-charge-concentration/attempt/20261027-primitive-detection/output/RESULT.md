# Result

Date: 2026-10-27. Batch 1: Cartan defect and symplectic kernel bundle.

The exact all-\(q\), all-\(N\) RC proposition remains **neither proved nor refuted**. These are general arguments under the source unit's explicitly identified generic top-injection input. No new complete RC range is claimed.

## Two-layer theorem

Let \(q=2s+3\ge7\), \(\dim U=3q-5\), and
\[
F=\Lambda U/(L^s),\quad R=F/(a,b,c,d),\quad
\deg(a,b,c,d)=(q-2,q-1,q-1,q),\quad t=2q-5.
\]
On the inherited top-injection open, the [new theorem](../work/two-layer-reduction.md) proves:

- The coefficient ideal is the direct sum of its four truncated cyclic source modules.
- The entire universal-vector homology of \(R\), in every polynomial degree, is supported in exterior degrees \(t-1,t\).
- The socle vanishes below \(t-1\).
- For \(J=\operatorname{Ann}(L^s,a,b,c,d)\), \(\beta^E_{i,j}(J)=0\) unless \(j-i=q\) or \(q+1\).
- The \(q+1\) strand is nonzero in some homological degree, because the penultimate polynomial defect has positive rank. This does not force a generator in degree \(q+1\).

Levelness is now equivalent to injectivity of the explicit polynomial-degree-one map
\[
\Phi_1:
\bigoplus_i\frac{U^*\otimes F_{r_i}}{vF_{r_i-1}}
\longrightarrow
\frac{U^*\otimes F_t}{vF_{t-1}},
\qquad (r_i)=(q-3,q-4,q-4,q-5).
\]
Its injectivity remains open. The full proof retains the essential connecting-map grading.

## Kernel bundle

The [bundle calculation](../work/symplectic-kernel-bundle.md) identifies the same space exactly:
\[
\operatorname{Soc}(R)_{t-1}
\simeq H^0\!\left(\mathbb P(U),\mathcal K(1)\right).
\]
Here \(\mathcal K\) is the kernel of a specific morphism \(\mathcal X\to\mathcal T\) built from the same four coefficients. The note proves its presentation, the exact ranks and first Chern classes, and a strict negative-slope formula.

If this actual map has no rank failure in codimension one and its kernel is slope-semistable, then the section space vanishes. **Neither of those hypotheses is proved.** Generic matrix behavior and stability theorems for unrelated bundles cannot be substituted for them.

## Validation

The [exact polynomial check](../check/identity.py), with its [saved result](../check/identity.json), verifies the Euler-difference and slope identities in an indeterminate. It uses no finite exterior case and no numerical rank computation. Its scope is the scalar algebra.

The inherited top injection and primitive separation retain their source proof status. The current work re-derives the new module and bundle consequences; it does not claim an independent review of the entire inherited dependency chain. The [source manifest](../source.md) pins all adopted inputs.

## Continuation

The symplectic-line restriction and projected-power family remain active directions. Their actual rank conditions are separate from the results above. Even a successful primitive-detection theorem would still need the remaining coefficient and propagation obligations checked before any universal RC claim.

