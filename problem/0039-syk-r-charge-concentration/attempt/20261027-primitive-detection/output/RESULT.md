# Result

Updated: 2026-10-28. Published baseline: ten batches through `f0a605ed864c90ad3f231cf00d12be5004b3ee4d`. Current addition: batch 11, parity-sensitive accretivity.

**Full RC remains neither proved nor refuted. No new complete RC parameter range is claimed.** The complete previous report, including its proof-status map, hypotheses and thirty-five result sections, is preserved without alteration in [RESULT-10.md](RESULT-10.md).

## Current theorem

The [new proof](../work/parity-sensitive-accretivity.md) refines the actual stable rectangle operator. Put $n=p-1\ge2$, and use the positive power-sum norm $\|p_\lambda\|^2=2^{-\ell(\lambda)}z_\lambda$.

If a homogeneous multiplier $g$ of weighted degree $r$ has, in every monomial, an oscillator from a specified set of indices all at least $a$, then

$$
\|M_g^*|_{\Lambda_d}\|^2\le\frac da\binom{d-a}{r-a}\|g\|^2
\qquad(d\ge r\ge a).
$$

Every negative term of the stable operator contains an even-indexed oscillator. Applying the lemma with $a=2$ gives the rational loss bound

$$
\operatorname{Re}\langle F,T_nF\rangle\ge(1-R_{n,d})\|F\|^2,
$$

$$
R_{n,d}=\frac{3d(2n+1)(2n+2)}{2\prod_{j=1}^{4}(2n-d+j)}
-\frac{d}{4n(2n-1)},\qquad 2\le d\le2n.
$$

A finite binomial convolution proves this bound. In particular,

$$
d\le\lfloor2n-2n^{3/4}\rfloor
\quad\Longrightarrow\quad
\operatorname{Re}\langle F,T_nF\rangle\ge\tfrac14\|F\|^2.
$$

Combining with the earlier interval yields strict accretivity and stable invertibility through

$$
b_n^{\rm new}=\max\{n+1,\lfloor29n/28\rfloor,\lfloor2n-2n^{3/4}\rfloor\}.
$$

Its asymptotic size is $2n-2n^{3/4}+O(1)$, versus the previous $29n/28+O(1)$.

## Actual-map consequence

Within this larger range the exact highest-kernel test remains

$$
\ker\Psi_p\cap H_d=V_d\cap T_{n,d}^{-1}(J_n)_d,
\qquad\dim(\ker\Psi_p\cap H_d)\le\operatorname{part}(d-n-1).
$$

The explicitly defined highest Hall-test spaces are injected, and the earlier joint source-string construction extends to the new cutoff with the same multiplicity formula. The proof records the resulting dimension bound without double-counting earlier spaces. These statements transfer to the actual projected-power rectangle restriction for every distinct ambient-weight configuration through the existing exact identification.

**Stable invertibility is not full finite-variable injectivity.** At $d=n+1$, the remaining candidate is $F_n=T_{n,n+1}^{-1}e_{n+1}$. The width condition reduces exactly to the scalar $\gamma_n=F_n[1]$: the candidate is excluded precisely when $\gamma_n\ne0$. A general proof of that nonvanishing has not been obtained. The critical determinant scalar, collision square, actual pencil quotient and full RC remain unresolved.

## Record

The new argument adopts no external theorem. Its dependencies are the previously published actual operator, Hermitian identity, weighted Fock estimate and highest-evaluation/source-string result, pinned in the proof. [Five symbolic scalar checks](../check/parity_accretivity.json) passed. The separate [candidate probe](../check/candidate-probe.md) was exploratory and supplies no general proof. Earlier unchanged checks were not rerun.

The interrupted previous turn's unpublished proof texts were not recovered; no completion or publication claim is made for those drafts. The present batch is a newly written continuation from the published baseline. See [continuation-11.md](../work/continuation-11.md).
