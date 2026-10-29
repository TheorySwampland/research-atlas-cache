# Directed complete-local refinements and the virtual first moment

Date: 2026-10-28. Status: new deductions from complete-local flop theory, compatible simple refinements, and moment additivity. The formal inversion-of-adjunction interface and return to actual valuations are proved separately below. The uniform choice of marking for an arbitrary fixed seed is not proved.

## Purpose and resulting estimate

The [general-elephant construction](local-elephant.md) bounds the exceptional pullback defect of a smooth simple flop of length $\ell$ and positive reduced-curve degree $q$ by

\[
F_L(v)\le C_\ell q A(v),\qquad
(C_1,\ldots,C_6)=(1,4,12,24,48,60).
\tag{1}
\]

This note supplies the compatible refinement required when an original projective extremal flop contracts an intersecting reducible fibre. The refinement is made over each **completed local contraction base**. Its intermediate spaces need not extend to global projective Calabi–Yau threefolds. That extension is unnecessary for either the valuation comparison or the cohomology calculation.

For a supplied directed history from a marked smooth model $X$ to the fixed polarized seed $(Z,H)$, let $D=\phi^*H$ and let $S$ be its original total virtual first moment. The refinement has simple links indexed by $i$ and satisfies

\[
S=\sum_i S_i,\qquad
S_i=q_i\sum_{d=1}^{\ell_i}d\,n_{i,d}.
\tag{2}
\]

Here $n_{i,d}$ counts the virtual ordinary curves of class $d[C_i]$. Combining (1), (2), and the positivity $n_{i,d}\ge1$ used in the companion note gives

\[
F_\phi(v)\le K_\phi A_X(v),\qquad
K_\phi=\sum_i C_{\ell_i}q_i\le\frac{16}{5}S.
\tag{3}
\]

The formal local use of (1) is justified below. The same base-ideal/general-member argument therefore gives an actual member of the original, unscaled complete system:

\[
T\in|D|,\qquad
\left(X,\min\left\{1,\frac5{16S}\right\}T\right)
\text{ is log canonical}.
\tag{4}
\]

For $S=0$ the coefficient is one. This is a conversion from a supplied marking and its numerical cost to an actual lc member. It provides no seed-uniform bound on the cost after optimizing over markings.

## Complete-local geometric inputs

Consider one original flop near a contracted point $p$ and set

\[
R=\widehat{\mathcal O}_{W,p},\qquad
Y_-\longrightarrow\operatorname{Spec}R
\longleftarrow Y_+.
\]

These are regular projective small crepant resolutions of the complete-local isolated cDV singularity. Let $L_+$ be relatively ample and let $L_-$ be its transported line bundle. The following primary inputs apply in precisely this complete-local setting.

* Wemyss, [*Flops and clusters in the homological minimal model programme*](https://link.springer.com/article/10.1007/s00222-017-0750-4), §2.1 immediately before Definition 2.6, allows the separate contraction of any chosen subset of the exceptional curves. Lemma 2.7 records Cartier classes dual to the individual reduced curves.
* The same paper, Theorem 4.10 and Remark 4.12, gives finitely many minimal models **as $R$-schemes**. Corollary 4.14 and its proof state that if one such model is smooth, all are smooth. Corollary 4.7 supplies iteration by irreducible curves.
* Kollár, [*Flops*](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/935429C246CD9BA763F639D42166A39D/S0027763000001240a.pdf/div-class-title-flops-div.pdf), Proposition 2.2 and Theorem 2.4, give the formal/analytic local construction of the projective flop and preservation of analytic singularities. The smooth case is included.

There is also a useful elementary formulation of the line-bundle input. Van den Bergh, [*Three-dimensional flops and non-commutative rings*](https://arxiv.org/pdf/math/0207170), §3.4, Lemmas 3.4.3–3.4.5, proves that the degree map identifies the Picard group of a model over a complete local base with the integral lattice on its exceptional curves. Nonnegative degrees characterize globally generated line bundles, and positive degrees characterize ample ones. Consequently a degree vector with zero at one curve and positive entries at all other curves defines the separate projective contraction. This is local projectivity over $R$, not an assertion of global projectivity.

We will also use the following immediate vanishing consequence. If $L$ is nef on such a model $Y$, choose a finite evaluation surjection $\mathcal O_Y^{\oplus r}\to L$. Its kernel is coherent. Since $H^1(Y,\mathcal O_Y)=0$ and the base is affine with fibres of dimension at most one, the associated long exact sequence gives

\[
H^1(Y,L)=0.
\tag{5}
\]

The same holds for every positive tensor power. Applied after completion at a contraction point, this also proves the positive-side relative $R^1$ vanishing used below. One could instead use relative Kawamata–Viehweg vanishing; (5) makes the formal scope transparent.

## Directed refinement, termination, and the endpoint

Start with $Y_-$ and transport $L_-$ at each stage. If its current transform is not nef over $R$, select a reduced exceptional curve on which its degree is negative. The preceding inputs allow that curve alone to be contracted and flopped. Its new transform has positive degree on the new curve; all intermediate models remain regular and projective over $R$.

The direction is preserved by construction. Termination requires more than the bare finiteness of the unmarked abstract spaces, but the stated finiteness of **$R$-models** is sufficient. On a common resolution of each negative-directed simple link, set

\[
F_i=p_i^*L_i-r_i^*L_{i+1}.
\]

Then $F_i$ is effective and nonzero. Effectivity follows by choosing a generated positive-side multiple: its transported negative-side relative system has fixed divisor equal to that multiple of $F_i$. If $F_i$ were zero, that negative-side multiple would be generated as well, contradicting its negative degree on the contracted curve.

No $R$-model can recur in the directed sequence. Indeed an isomorphism over $R$ induces the identity on its function field, hence identifies the transported divisor. The pullback differences around such a return would telescope to zero on a common resolution. Their nonzero effective sum cannot be zero. There are only finitely many $R$-models, so the procedure stops with a nef transform $L_N$.

The final model is the prescribed $Y_+$. By Lemma 3.4.5 just cited, $L_N$ is generated. The relative section ring is unchanged by the small maps, since each degree is the reflexive extension from the common codimension-one open set. Its relative Proj is $Y_+$ because $L_+$ is ample. Thus $Y_N$ has a projective birational morphism to $Y_+$. This morphism is small, as both models are small over $R$. A nontrivial projective small birational morphism to a locally factorial regular scheme is impossible: push forward a relatively ample Cartier divisor and use the absence of exceptional divisors to identify it with the pullback of a Cartier divisor, contradicting positivity on a contracted curve. Therefore $Y_N\simeq Y_+$ over $R$.

This constructs a finite negative-directed simple refinement of each completed original fibre. It does not assert that the separate contractions exist globally on the original projective threefold.

## The local cohomology polynomial, without global Riemann–Roch

For a completed smooth simple link $f_-:Y_-\to W\leftarrow Y_+:f_+$, put $q=L_+C_+>0$. The local identity needed for (2) is

\[
\operatorname{length} R^1(f_-)_*L_-^{m}
=\sum_{d=1}^{\ell}n_d
 \frac{(mdq)^3-mdq}{6}
=\frac{m^3G_{\rm loc}-mS_{\rm loc}}6
\quad(m>0),
\tag{6}
\]

where $G_{\rm loc}=\sum_d n_d(dq)^3$ and $S_{\rm loc}=\sum_dn_ddq$. It must be proved for a local link: the global projective Riemann–Roch formula alone does not prove (6).

### Simultaneous deformation and line bundles

The needed deformation input is Nabijou–Wemyss, [*GV and GW invariants via the enhanced movable cone*](https://arxiv.org/pdf/2109.13289), §2.6, Lemma 2.9 and equations (2.H)–(2.I), together with the construction in the proof of Theorem A.4. These provide a flat deformation of the completed contraction to disjoint ordinary $(-1,-1)$ curves, extension of its line bundles, and a simultaneous flop. The curves of class $d[C]$ occur $n_d$ times and have line-bundle degree $dq$. Toda, [*Non-commutative width and Gopakumar–Vafa invariants*](https://arxiv.org/pdf/1411.1505), §2.4, equations (14)–(15), and the start of §3 give the corresponding single-curve description.

Work over a small parameter germ, or over a complete DVR with uniformizer $t$. Write the simultaneous flop as

\[
\mathcal Y_-\xrightarrow{F_-}\mathcal W
\xleftarrow{F_+}\mathcal Y_+.
\]

Let $\mathcal L_\pm$ be the transported extended line bundles, with $\mathcal L_+$ relatively ample. All fibres are smooth on the two resolution sides; their total spaces are regular. After shrinking the deformation representative, the images of the exceptional curves are finite over the parameter. In the analytic description, §2.6 explicitly keeps the relevant discriminant intersections away from the boundary of the chosen disc. Equivalently, one may work in their completed formal neighbourhood.

### Flatness of the actual $R^1$ sheaf

Fix $m>0$ and set

\[
\mathcal M=(F_-)_*\mathcal L_-^m
=(F_+)_*\mathcal L_+^m,\qquad
\mathcal E=R^1(F_-)_*\mathcal L_-^m.
\]

The equality of the two ordinary pushforwards holds on the total space: both are the same rank-one reflexive extension from its common codimension-one open set. Positive-side vanishing and base change give

\[
R^1(F_+)_*\mathcal L_+^m=0,\qquad
\mathcal M/t\mathcal M\simeq (f_{+,0})_*L_{+,0}^m.
\tag{7}
\]

To see this without a formal fourfold vanishing theorem, set $\mathcal E_+=R^1(F_+)_*\mathcal L_+^m$. The multiplication-by-$t$ exact sequence and $R^2(F_+)_*=0$ give
$\mathcal E_+/t\mathcal E_+\simeq R^1(f_{+,0})_*L_{+,0}^m=0$ by (5). Nakayama's lemma gives $\mathcal E_+=0$ near the central fibre; the same exact sequence then gives the base-change isomorphism in (7). All higher direct images beyond degree one vanish by the fibre-dimension bound. Alternatively, using relative Serre vanishing for sufficiently large $m$ would already suffice for the coefficient comparison below.

Apply $(F_-)_*$ to multiplication by $t$ on $\mathcal L_-^m$. Since $R^2(F_-)_*=0$, the relevant exact sequence is

\[
0\longrightarrow\mathcal M/t\mathcal M
\longrightarrow(f_{-,0})_*L_{-,0}^m
\longrightarrow\mathcal E[t]
\longrightarrow0,
\qquad
\mathcal E/t\mathcal E
\simeq R^1(f_{-,0})_*L_{-,0}^m.
\tag{8}
\]

Here $\mathcal E[t]$ is the kernel of multiplication by $t$. On the central fibre the two pushforwards are again identical rank-one reflexive sheaves. Thus (7) identifies the first map in (8) with an isomorphism; this can be checked on the common open locus and then extended. It follows that $\mathcal E[t]=0$.

The sheaf $\mathcal E$ has support finite over the parameter, so its direct image to the DVR is a finite torsion-free module, hence free. Equation (8) identifies its special fibre with the **actual** central $R^1$ sheaf. Its rank is the sum of the lengths on the geometric generic fibre. Therefore those lengths are equal. This proves constancy of the required length, rather than merely constancy of a virtual Euler characteristic.

### The ordinary calculation

Near an ordinary curve, the formal neighbourhood is that of the zero section in
$\operatorname{Tot}(\mathcal O_{\mathbb P^1}(-1)^{\oplus2})$. A degree $-k$ line bundle has first-cohomology dimension

\[
\sum_{r=0}^{k-2}(r+1)\,
h^1\!\left(\mathbb P^1,\mathcal O_{\mathbb P^1}(-k+r)\right)
=\sum_{r=0}^{k-2}(r+1)(k-r-1)
=\frac{k^3-k}{6}.
\tag{9}
\]

More directly, the middle sum is obtained from
$\operatorname{Sym}^r(\mathcal O(1)^{\oplus2})=\mathcal O(r)^{\oplus(r+1)}$ and
$h^1(\mathbb P^1,\mathcal O(-k+r))=k-r-1$ for $r\le k-2$; all later terms vanish. The empty sum for $k=1$ is zero. Formal functions identifies this finite dimension with the length of the local $R^1$ sheaf. Apply it with $k=mdq$ and sum over the ordinary curves. The flatness argument proves (6).

If one uses only a simultaneous deformation with some relative polarization, the exact line-extension statement can also be avoided. If that polarization has central degree $a>0$, Lemma 3.4.3 identifies its $q$-th power with $L_+^a$. The preceding proof gives (6) for exponents divisible by $a$. This infinite arithmetic progression already suffices for every coefficient comparison below.

## Leray additivity over the original base

Let $Y_0,\ldots,Y_N$ be the constructed complete-local refinement, with maps $\pi_i:Y_i\to\operatorname{Spec}R$. At link $i$, write

\[
Y_i\xrightarrow{g_i}V_i
\xleftarrow{g_i^+}Y_{i+1},\qquad
h_i:V_i\to\operatorname{Spec}R.
\]

For each individual $m>0$, define

\[
\mathcal F_{i,m}
 =(g_i)_*L_i^m=(g_i^+)_*L_{i+1}^m.
\tag{10}
\]

This definition is made separately in each degree. It does not replace a pushforward of a tensor power by a tensor power of a pushforward.

The positive relative $R^1$ vanishes by (5). The sheaf $R^1(g_i)_*L_i^m$ has finite support at the point contracted by that simple link. Moreover $h_i$ has fibres of dimension at most one: its fibres are images of fibres of $\pi_i$. Thus $R^2(h_i)_*\mathcal F_{i,m}=0$. The two Leray spectral sequences give the exact sequence

\[
0\longrightarrow R^1(\pi_{i+1})_*L_{i+1}^m
\longrightarrow R^1(\pi_i)_*L_i^m
\longrightarrow(h_i)_*R^1(g_i)_*L_i^m
\longrightarrow0.
\tag{11}
\]

All three terms are supported at the closed point of $\operatorname{Spec}R$, and hence have finite length. Pushing the finitely supported last sheaf through $h_i$ preserves its complex vector-space dimension and its length, since the residue field is $\mathbb C$. The endpoint is relatively ample, so its $R^1$ vanishes. Taking lengths and iterating gives

\[
\operatorname{length}R^1(\pi_0)_*L_0^m
=\sum_i\operatorname{length}R^1(g_i)_*L_i^m
=\frac{m^3\sum_iG_i-m\sum_iS_i}{6}.
\tag{12}
\]

Completion preserves the finite lengths on the left. For the original global marking, sum (12) over the contracted points of all original extremal steps. The inherited vanishing theorem in the reference's general-flop-cohomology-bound gives $H^2(X_j,mD_j)=0$ on every original smooth projective model. Its global Leray calculation therefore identifies this sum with $h^1(X,mD)$; the seed endpoint has zero first cohomology. The same reference gives

\[
h^1(X,mD)=\frac{m^3G-mS}{6}.
\]

Comparison with (12), for every $m$ or merely for a common infinite arithmetic progression, proves

\[
\boxed{G=\sum_iG_i,\qquad S=\sum_iS_i.}
\tag{13}
\]

This proves the required compatibility with the **original** virtual budget. There is no appeal to global Riemann–Roch on an intermediate complete-local model, and no assumption that its local refinement globalizes.

## Formal inversion of adjunction for the elephants used here

The general-elephant argument uses a generic Du Val section, its minimal resolution, the finite Cartan inverse, relative sections, and inversion of adjunction. The first four constructions are available over the complete-local base. Here is a reduction of the last step to algebraic inversion of adjunction; no general formal MMP theorem is assumed.

Complete at a closed point of the regular threefold model. The ambient ring is
$\mathbb C[[x,y,z]]$. The elephant is smooth or Du Val. After a formal change of coordinates and multiplication by a unit, its equation is a polynomial ADE normal form $f$, or $f=x$ in the smooth case. Let $g$ be the formal local equation of the constructed effective boundary $T$, and suppose that the surface calculation has proved

\[
(\widehat S,c\,\operatorname{div}(g|_{\widehat S}))
\text{ is lc},\qquad
\widehat S=\operatorname{Spec}\mathbb C[[x,y,z]]/(f).
\tag{14}
\]

If $g$ is a unit there is no boundary to check. Otherwise choose polynomial truncations $g_N$ tending to $g$ in the maximal-ideal topology, and fix a rational number $0<c'=a/b<c$. The klt surface $S_{\mathrm{alg}}=\{f=0\}$ has completion $\widehat S$. The completion compatibility and maximal-ideal continuity in de Fernex–Ein–Mustaţă, [*Log canonical thresholds on varieties with bounded singularities*](https://arxiv.org/pdf/1004.3336), Proposition 2.11 and Proposition 2.19(ii), imply

\[
\operatorname{lct}_{0}(S_{\mathrm{alg}},g_N|_{S_{\mathrm{alg}}})
\longrightarrow\operatorname{lct}(\widehat S,g|_{\widehat S})
\ge c.
\tag{15}
\]

Thus the algebraic surface pair with coefficient $c'$ is lc at the origin for $N$ sufficiently large. Kawakita's [*Inversion of adjunction on log canonicity*](https://arxiv.org/pdf/math/0511254), Main Theorem, applied to its normal Cartier embedding in the smooth threefold, gives

\[
\operatorname{lct}_{0}
\left(\mathbb A^3,f^b g_N^a\right)\ge\frac1b.
\tag{16}
\]

Apply completion compatibility and Proposition 2.19(ii) again, now in the **smooth ambient space** and to the ordinary principal ideals $(f^b g_N^a)$. Taking the limit gives

\[
\operatorname{lct}
\left(\operatorname{Spec}\mathbb C[[x,y,z]],f^b g^a\right)
\ge\frac1b.
\]

Equivalently $(\operatorname{Spec}\mathbb C[[x,y,z]],\operatorname{div}(f)+c'\operatorname{div}(g))$ is lc. Let rational $c'$ increase to $c$. Each discrepancy inequality is closed in this coefficient, proving the desired formal inversion of adjunction at $c$. This argument uses continuity on klt ambient spaces only; it does not apply a klt-only theorem to the non-klt pair having the elephant with coefficient one.

Checking all closed points of the exceptional fibre proves the local lc assertion needed in (1). This justifies the general-elephant construction on the completed regular simple models of the refinement.

## Return to the actual marking

The transfer from a valid formal estimate back to the original algebraic germ has a direct valuative proof. Every divisorial valuation for which a link contributes a nonzero coefficient has centre in the contracted fibre, and thus maps to its closed contraction point. Extract that divisor on a log resolution of the actual two models. Base-change the resolution to the completed local contraction ring. Completion is a regular faithfully flat base change in this excellent characteristic-zero setting; the regular resolution and the relevant divisor persist, and their multiplicities and relative canonical coefficients are unchanged. In particular that same divisor tests the same $F_L(v)$ and the same log discrepancy $A(v)$ after completion.

Consequently the completed-local inequality rules out an algebraic valuation violating it. Apply this to every original step, then telescope on a common resolution of the actual global history. The endpoint $|H|$ is basepoint free, and the small maps preserve its complete section space; hence the total defect is exactly the pulled-back base divisor of $|D|$. Resolve that ideal and choose a general member to obtain (4). Auxiliary relative sections used in the local proof do not replace the prescribed global section space.

## Explicit reverse bridge for a degree-truncated marking

Let $Q$ be a positive integer. Suppose a selected marking admits an original directed history all of whose virtual degrees are at most $Q$. The reference's finite low-degree seed budget gives $S\le B_Q(Z,H)$. Apply (4) and obtain

\[
\boxed{
T\in|\phi^*H|,\qquad
\left(X,\varepsilon_Q(Z,H)\,T\right)\text{ lc},\qquad
\varepsilon_Q(Z,H)
=\min\left\{1,\frac5{16B_Q(Z,H)}\right\}.}
\tag{17}
\]

When $B_Q=0$, use coefficient one. This coefficient is obtained directly from the numerical budget and the local construction; a common resolution of all models in the truncated sector is not required to define it.

The inherited implication from an actual coefficient $c>0$ gives the opposite direction, namely $q_j\le\lfloor2/c\rfloor$. Thus finite virtual-degree control for a genuinely selected marking and existence of an actual uniformly lc unscaled member are linked in both directions by explicit bounds. Neither implication supplies the missing selection bound for all models of an arbitrary seed.

## What this does and does not reduce

The complete-local refinement and the equality of numerical budgets remove a genuine compatibility obstacle. They make the cost used by the local construction comparable with the inherited Chern/cohomology correction, including reducible original fibres.

They do not bound that cost as $X$ varies over a fixed birational class. A uniform marking selector is still required; minimizing an integer-valued correction gives attainment on each model but supplies no uniform upper bound. If such an upper bound is obtained, the actual-member construction and the inherited lc-to-virtual-degree bridge give the desired fixed-class control. The separate bounded-representative problem across all birational classes, and the final passage to global deformation finiteness, remain as recorded in the main handoff.
