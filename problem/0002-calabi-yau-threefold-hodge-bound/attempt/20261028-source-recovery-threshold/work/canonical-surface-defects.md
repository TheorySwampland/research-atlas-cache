# Canonical surface interpretation of the original-base defect

Date: 2026-10-29 UTC. Continuation of the actual source-recovery attempt.

## Status and precise input

This is a conditional consequence of the pinned reference's **all-Chern
canonical-section normality theorem**, not an independent proof of its
conductor calculation. That reference theorem is explicitly marked as pending
separate mathematical review. Its actual-minimum-selector hypotheses are:

- a smooth strict projective Calabi–Yau threefold over the complex numbers;
- no fibred smooth model in the smooth flop class;
- an integral nef-big divisor H achieving the minimum positive complete
  movable volume in that class;
- V=H^3 at least 730.

There is no extra lower bound on c_2(X)H in that theorem. It supplies a general
actual divisor D in |H| which is normal Du Val. Its minimal resolution
q:Σ→D is crepant, K_Σ is nef and big, K_Σ^2=V, and its complete canonical map
is birational. The actual H-map is also birational and |H| has no fixed prime
divisor. The normality theorem depends in turn on the reference's nef-big
conductor theorem and accepted minimum-selector inputs. Those dependencies
remain in force here.

After this input, the argument below needs no further volume minimality and
does not use the O(V^(3/4)) bound to prove itself. In fact it applies to any
nef-big H on a smooth strict CY threefold with those birationality, no-fixed-
divisor, and general-Du-Val-section properties.

Use the fixed original-base resolution of the current attempt:

\[
a:Z\longrightarrow X,\qquad P=a^*H=M+F,
\]

where Z is smooth, |M| is generated and birational, and F is effective and
a-exceptional. Set

\[
d=M^3,\qquad \Delta=V-d,\qquad \eta=K_ZM^2.
\]

For a general smooth T in |M|, the existing adjunction calculation identifies
the complete canonical system as

\[
|K_T|=|L|+E,\qquad L=M|_T,\qquad E=K_Z|_T.
\tag{1}
\]

Here |L| is complete and generated, and E is the **exact fixed part**. This
uses h^0(K_Z+M)=h^0(H), h^1(K_Z)=0, and h^0(L)=h^0(H)-1. Merely knowing that
E is an effective summand would not justify the identities below.

The inherited all-degree adjoint defect is

\[
\delta_n=h^0(X,nH)-h^0(Z,K_Z+nM)
=\frac{n^3-n}{6}\Delta-\frac{n^2-n}{4}\eta,
\qquad n\ge1.
\tag{2}
\]

These are adjoint defects, distinct from the normalized degree-one ring
quotients used in the quadratic normalization test.

## 1. Exact surface decomposition

The map T→D factors through the minimal resolution Σ. Write

\[
t:T\longrightarrow\Sigma,\qquad |K_\Sigma|=|N|+Z_0,
\tag{3}
\]

where Z_0 is the canonical fixed divisor and |N| has no fixed curve. The
divisor N is nef and big: lack of a fixed curve gives nefness by intersecting
with a member avoiding any given curve, and the birational canonical map
gives bigness.

A birational morphism of smooth projective surfaces factors into point
blowups. Factor t that way and let E_i^* be the total transform on T of the
exceptional curve created by the i-th blowup. Let b_i be the multiplicity of
the then-current moving system at that center. The b_i are nonnegative
integers; b_i=0 is allowed when the ambient resolution imposed a blowup that
was unnecessary for the canonical moving system. Then

\[
L=t^*N-\sum_i b_iE_i^*,\qquad
K_T=t^*K_\Sigma+\sum_iE_i^*,
\tag{4}
\]

and hence the exact fixed part in (1) is

\[
E=t^*Z_0+\sum_i(b_i+1)E_i^*.
\tag{5}
\]

The total-transform basis has

\[
(E_i^*)^2=-1,\qquad E_i^*E_j^*=0\ (i\ne j),\qquad
t^*D_\Sigma\cdot E_i^*=0.
\]

Since L^2=d and K_Σ^2=V, direct intersection gives

\[
\boxed{\Delta=(K_\Sigma+N)Z_0+\sum_i b_i^2,}
\tag{6}
\]

\[
\boxed{\eta=NZ_0+\sum_i b_i(b_i+1).}
\tag{7}
\]

Equation (6) refines the canonical moving-defect identity already present in
the pinned `canonical-image-base-defect-bound.md`; equation (7) identifies the
current threefold discrepancy weight with the same surface data. Extra
blowups with b_i=0 contribute to neither formula. Thus the formulas do not
manufacture costs by arbitrary refinements.

## 2. The quadratic adjoint defect and its equality case

Combining (6)–(7) with δ_2=Δ−η/2 yields

\[
\boxed{
\delta_2=K_\Sigma Z_0+\frac12NZ_0
+\frac12\sum_i b_i(b_i-1).
}
\tag{8}
\]

Every summand is nonnegative. The fixed-divisor contribution vanishes only
when Z_0=0. Indeed, if K_ΣZ_0=NZ_0=0, then

\[
Z_0^2=(K_\Sigma-N)Z_0=0.
\]

But the orthogonal complement of the positive-square class K_Σ is negative
definite by the Hodge index theorem; a nonzero effective divisor has a
nonzero numerical class because it intersects an ample divisor positively.
This is a contradiction.

Consequently

\[
\boxed{
\delta_2=0\quad\Longleftrightarrow\quad
Z_0=0\ \text{and every positive }b_i\text{ equals }1.
}
\tag{9}
\]

Thus the vanishing of the quadratic **adjoint** defect allows simple
canonical basepoints, including infinitely near ones. It cannot be replaced
by the quadratic **normalization** criterion from the previous turn.

The existing RR polynomial has the useful equivalent form

\[
\boxed{
\delta_n=\binom n3\Delta+\binom n2\delta_2,
\qquad n\ge1.
}
\tag{10}
\]

In particular δ_3=Δ+3δ_2. When δ_2=0, all adjoint defects are exactly
Δ·binom(n,3); the first potentially nonzero one is δ_3=Δ.

## 3. Zero defect really means freeness on the actual CY source

The following equivalences have been checked against the possible presence
of H-trivial curves:

\[
\boxed{
\Delta=0\quad\Longleftrightarrow\quad\eta=0
\quad\Longleftrightarrow\quad |H|\text{ is free}.
}
\tag{11}
\]

First, Δ=0 in (6) forces every b_i=0 and Z_0=0, by the same Hodge-index
argument used above. Thus |K_Σ| is free. Because q is crepant and D has Du Val
singularities, K_Σ=q^*K_D and the canonical section spaces are identified.
Freeness descends to K_D: for any p in D and q_0 over p, a section nonzero at
q_0 is the pullback of a section nonzero at p. The exact divisor sequence on
X gives

\[
H^0(X,H)\twoheadrightarrow H^0(D,K_D)
\]

because h^1(O_X)=0. It follows that |H| is free along D. Outside D the section
defining D is nonzero. This proves source freeness, without conflating M^3
with a CY source volume.

Conversely, if |H| is free, the moving divisor on every refinement is a^*H,
so Δ=0 and η=0 by the projection formula.

For the remaining implication, η=0 in (7) forces every b_i=0 and NZ_0=0.
If Z_0 were nonzero, Hodge index for the nef-big divisor N would give
Z_0^2<0, while

\[
K_\Sigma Z_0=(N+Z_0)Z_0=Z_0^2<0
\]

contradicts nefness of K_Σ. Thus Z_0=0 and Δ=0.

### Explicit check of the H-trivial or crepant-curve edge case

If a nonzero fixed canonical cycle satisfies K_ΣZ_0=0, then

\[
NZ_0=-Z_0^2>0.
\]

It contributes exactly −Z_0^2>0 to Δ and −Z_0^2/2>0 to δ_2. Adjunction
parity makes Z_0^2 even in this case, so the latter contribution is at least
one. In particular a fixed (−2)-curve is not invisible to these defects,
even though its canonical degree is zero. An exceptional curve above a Du
Val point where the actual canonical system has a basepoint is a fixed
curve of the pulled-back canonical system and is covered by this argument.

Therefore neither H-trivial base curves nor crepant surface curves provide
a missing zero-volume-cost exception to (11).

It follows from (10)–(11) that

\[
\boxed{
\delta_n=0\text{ for some }n\ge3
\quad\Longleftrightarrow\quad |H|\text{ is free}.
}
\tag{12}
\]

This agrees with the independent [multiplier-ideal argument](curvilinear-adjoint-equality.md) using
the freeness of |3H| and the upper bound 3 for the log canonical threshold
of a nonunit ideal on a smooth threefold.

## 4. Independent surface proof of the curvilinear equality branch

Let b_H be the actual complete |H| base ideal on X. Under the input above,
equation (9) gives the following scheme-theoretic classification:

\[
\boxed{
\delta_2=0\quad\Longleftrightarrow\quad
\operatorname{Bs}|H|\text{ is finite and, at each basepoint,}
\quad \widehat{\mathfrak b}_{H,p}=(x,y,z^{k_p})
\text{ in }\widehat{\mathcal O}_{X,p}\cong\mathbb C[[x,y,z]],
}
\tag{13}
\]

with the empty base included. This is an independent derivation of the
normal form also obtained in the [multiplier-ideal calculation](curvilinear-adjoint-equality.md).

**Forward direction.** If δ_2=0, equation (9) says that |K_Σ| has no fixed
curve. A curve in the actual H-base would be a fixed curve of |K_D|, and its
strict transform would be a fixed curve of |K_Σ|. Therefore the H-base is
finite.

The general D is smooth away from the H-base by Bertini. Suppose that it had
a Du Val singularity p. Then p is an H-basepoint. Every section of K_D
vanishes at p; after crepant pullback it vanishes along every exceptional
curve over p. Thus the canonical system on Σ would have a nonzero fixed
curve, again contradicting Z_0=0. Hence D itself is smooth and Σ=D.

At a remaining H-basepoint p, the first multiplicity of the canonical base
system on the smooth D is one, by (9). Its base ideal therefore contains a
regular parameter u of O_{D,p}. Let s be a local equation of the smooth D.
The actual threefold base ideal contains s, and its image modulo s is the
complete canonical base ideal, because H^0(H)→H^0(K_D) is onto. Lift u to a
section t of the threefold base ideal. The elements s,t have independent
linear parts, so they are the first two members of a regular parameter
system in O_{X,p}. The image of the finite-colength base ideal in the
remaining one-dimensional regular quotient is a nonzero principal ideal
(z^{k_p}). Thus, after completing (or choosing analytic coordinates),

\[
\mathfrak b_{H,p}=(s,t,z^{k_p}).
\]

**Reverse direction.** If every actual local base ideal has this form, a
general member D is smooth at each basepoint because its local equation has
a nonzero linear combination of x,y. Bertini handles the complement. On D
the complete canonical base ideal has the form (u,z^{k_p}); there is no
fixed canonical curve. Blowing up its basepoint gives, in the only chart
containing a residual basepoint,

\[
(u,z^{k_p})=z\,(u_1,z^{k_p-1}).
\]

Repeating resolves the ideal after k_p successive simple point blowups;
each relevant b_i equals one. Equation (9) proves δ_2=0.

No claim is made here that a nonempty configuration of this form occurs for
the actual minimum selector. The theorem classifies what would remain if
the quadratic adjoint defect vanished; it does not furnish a counterexample
to source minimality.

## 5. Exact cost in the curvilinear branch

Set

\[
\ell=\operatorname{length}(\mathcal O_X/\mathfrak b_H)
=\sum_p k_p.
\]

The resolution just described and formulas (6)–(7) give

\[
\boxed{\Delta=\ell,\qquad \eta=2\ell,
\qquad \delta_n=\ell\binom n3.}
\tag{14}
\]

Thus each unit of curvilinear base length costs one unit of the actual
original moving-image cube defect. This does not change the full CY source
volume V. In the retained high-jet branch it gives the existing sublinear
budget in the concrete form ℓ<26m^3. It gives no absolute bound on ℓ or V.

For comparison with the [local computation](curvilinear-adjoint-equality.md), the monomial
multiplier ideal for (x,y,z^k)^n omits exactly the monomials x^a y^b z^c with

\[
a+b+\frac{c+1}{k}\le n-2.
\]

For integer n≥3 their number is

\[
k\sum_{j=0}^{n-3}(j+1)(n-2-j)=k\binom n3,
\]

consistent with (14). This comparison is not needed for the surface proof;
the primary-source multiplier-ideal justification belongs in the [main local note](curvilinear-adjoint-equality.md).

## 6. Remaining research obstruction

The new identities explain exactly which canonical fixed curves and
multiple basepoints pay for δ_2, and show that H-trivial crepant curves are
not an omitted zero-cost case. The equality branch reduces to a finite
curvilinear complete-intersection base, with exact numerical cost.

They do not force δ_2=0, do not force ℓ=0 when δ_2=0, and do not construct a
different integral big movable divisor on the same CY flop class. The
divisor recovered on the source is still H, with full volume V. Even the
free case does not supply a uniform bound on V. There is consequently no
new global Hodge/birational boundedness or deformation-finiteness statement.

## Sources and audit trail

1. Pinned reference `TheorySwampland/calabi-yau-threefold` at
   `535f63be490220aa2c32d32dcb444323f30d7892`,
   `research/calabi-yau-threefold-hodge-bounds/work/all-chern-canonical-section-normality.md`,
   blob `4a74010a70ef6b9135bb7a54a13a82ba43cdf442`:
   [exact theorem and proof](https://github.com/TheorySwampland/calabi-yau-threefold/blob/535f63be490220aa2c32d32dcb444323f30d7892/research/calabi-yau-threefold-hodge-bounds/work/all-chern-canonical-section-normality.md).
   Its pending-review status and conductor dependency are retained above.
2. Same pin,
   `research/calabi-yau-threefold-hodge-bounds/work/nef-big-conductor-normality.md`,
   blob `284c57c6ad56f57f0fcce7e363e7e317c10e8e60`: source normality input,
   not reproved in this note.
3. Same pin,
   `research/calabi-yau-threefold-hodge-bounds/work/canonical-image-base-defect-bound.md`,
   blob `cbeb2941ea9b05880ddea8851a3b281e308f0c1a`: canonical moving-volume
   defect and fixed-part identity. Its high-Chern numerical bounds are not
   imported into the lower-Chern sector here.
4. Current attempt at own prior commit
   `c8735e1fee12997e18e32d5ed267442083da3aa8`,
   `work/uniform-residual-adjoint-recovery.md`: exact adjoint RR formula (2),
   parity and nonnegativity. `work/quadratic-normalization-test.md`: distinct
   normalized degree-two freeness criterion.
5. [Stacks Project, Lemma 54.17.1, tag 0C5R](https://stacks.math.columbia.edu/tag/0C5R):
   factorization of a proper birational morphism of regular surfaces into
   point blowups, checked from the primary reference. The total-transform
   intersection and canonical formulas are applied explicitly in (4)–(7).

All substantive new equalities in this note are derived above; no
unverified numerical example or unrelated auxiliary blowup is used as a
counterexample to the actual minimum-selector branch.
