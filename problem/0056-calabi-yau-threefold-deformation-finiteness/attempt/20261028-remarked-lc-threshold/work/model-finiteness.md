# Finite threshold sector and attainment of the best marking

Date: 2026-10-28. Status: a new consequence of the inherited actual-pair wall bound and coefficientwise flop formula. The positive threshold sector has an explicit finite marked-model bound; the optimized threshold on every individual model is a maximum. This does not prove a positive lower bound over all unmarked models of an arbitrary fixed seed.

## Target and input

Fix a smooth strict projective Calabi–Yau threefold \(Z\) and a very ample integral divisor \(H\). A marked model is a pair \((X,\phi)\), where \(X\) is smooth strict projective and \(\phi:X\dashrightarrow Z\) is birational. Two marked models are equivalent if there is an isomorphism \(u:X\to X'\) with \(\phi=\phi'\circ u\). This is stronger than forgetting the marking, but does not count regular changes of coordinates as new marked models. Set \(D_\phi=\phi^*H\), with strict transform understood.

The following inputs are retained from the reference at commit `535f63be490220aa2c32d32dcb444323f30d7892`:

1. A \(D_\phi\)-directed extremal flop sequence reaches \(Z\); all intermediate threefolds are smooth. Its reverse is positive for the transported \(H\).
2. If an actual \(T\in|D_\phi|\) makes \((X,cT)\) lc, every virtual degree in that sequence is at most \(\lfloor2/c\rfloor\). This is the pair-specialization theorem of `general-wall-specialization.md`, including its extension of the chosen section on the relatively positive side.
3. Genus-zero GW coefficients are unchanged off the exceptional numerical line, and the local virtual multiplicities on an exceptional ray are nonnegative, finite, and nonzero. The numerical torsion aggregation is that in `general-dual-contact.md`.

Primary inputs for item 3 are Li–Ruan, *Symplectic surgery and Gromov–Witten invariants of Calabi–Yau 3-folds I*, Theorem A, Corollary A.1 and Proposition 2.9, [arXiv:math/9803036](https://arxiv.org/pdf/math/9803036); and Wilson, *Flops, Type III contractions and Gromov–Witten invariants on Calabi–Yau threefolds*, Proposition 2.1, [arXiv:alg-geom/9707008](https://arxiv.org/pdf/alg-geom/9707008). The algebraic standard-flop statement is also Liu–Yau, Theorem 3.1.1, [arXiv:math/0505084](https://arxiv.org/pdf/math/0505084). These are coefficientwise statements in the nonexceptional classes; the exceptional-ray contribution is handled separately.

The inherited section “An envelope from actual flop lines” of `general-chern-chamber-selection.md` already records the path-independent inversion set, its wall-moment formula, and separation of marked chambers by their Chern covectors. These are credited as inherited, not new discoveries. That file's opening correction makes its type-III/Chern–Dickson applications conditional. No such application is used below. A short derivation from the three inputs above isolates the unaffected wall argument.

## A finite set of seed rays

Let \(\Lambda\) be the common free integral numerical curve lattice. Strictness gives \(h^{2,0}=0\), so divisors span degree-two real cohomology, and passing from integral homology to this numerical lattice loses only finite torsion. Write

\[
N_Z(\beta)=\sum_{A\mapsto\beta}\operatorname{GW}^{Z}_{0,A}.
\]

For \(Q\in\mathbb Z_{>0}\), define the finite set

\[
\mathscr R_Q=
\left\{\mathbb R_{>0}\beta:
\beta\in\Lambda,\quad0<H\beta\le Q,\quad N_Z(\beta)>0\right\},
\qquad r_Q=|\mathscr R_Q|.
\tag{1}
\]

Finiteness follows from bounded-degree stable maps to the projective embedding of \(Z\): their moduli space is finite type and has finitely many connected components, each with a constant homology class. A nonzero invariant requires a nonempty component. This uses no positivity claim for arbitrary GW coefficients.

Some rays in (1) might not be realizable as projective flopping rays. They remain harmless extra entries in the finite set. No numerical positivity test is being promoted to a realizability theorem.

Consider an \(H\)-positive reverse chain from \(Z\) to a marked model, and suppose its virtual degrees are all at most \(Q\). A positive numerical ray can occur at most once. Immediately after crossing it, every positive class on that ray pairs negatively with an ample divisor on the new model, so all of its GW coefficients vanish. Before a hypothetical first recurrence, off-ray invariance keeps them zero. A recurring contraction, however, has a positive exceptional invariant. The negative orientation cannot intervene because every reverse step has positive \(H\)-degree. This proves no repetition.

Before its unique crossing, each exceptional-ray coefficient is therefore still the seed coefficient. A nonzero local virtual contribution \(\beta\) has \(N_Z(\beta)>0\) and \(0<H\beta\le Q\). Every crossed ray belongs to \(\mathscr R_Q\).

Already this proves finiteness without any bounded-family theorem. Each extremal ray on a fixed marked model determines its contraction and its flop uniquely. A contraction is determined by the curves it contracts; the flop is the relative Proj of the opposite section algebra. Consequently an ordered subset of \(\mathscr R_Q\) determines at most one marked endpoint. Only realizable ordered subsets are used. This gives the preliminary upper bound

\[
\sum_{k=0}^{r_Q}\frac{r_Q!}{(r_Q-k)!}.
\tag{2}
\]

The Chern covector improves (2) to a Boolean bound.

## The Boolean marked-model bound

For each \(R\in\mathscr R_Q\), let \(e_R\) be its primitive lattice generator, oriented by \(He_R>0\). Define, using only finitely many seed coefficients,

\[
n_R(d)=\sum_{k\mid d}\frac{\mu(k)}{k^3}
N_Z\bigl((d/k)e_R\bigr),
\qquad
v_R^{(Q)}=
\sum_{dHe_R\le Q}n_R(d)\,d e_R.
\tag{3}
\]

Here \(\mu\) is the ordinary Möbius function. For a ray actually crossed in a \(Q\)-truncated chain, these are its virtual multiplicities and its full first moment. Indeed, exceptional-ray multiple covers give

\[
N_Z(de_R)=\sum_{k\mid d}\frac{n_R(d/k)}{k^3},
\tag{4}
\]

and (3) is its unique divisor-convolution inverse. Summing homology coefficients over torsion does not introduce an extra factor: every local homology class \(B\) contributes to the single class \(A=kB\), and summing over all classes of numerical degree \(de_R\) counts that contribution once. Since the chain is \(Q\)-truncated, all of its local multiplicities with \(dHe_R>Q\) vanish. For nonrealizable rays, the numbers in (3) need not be nonnegative or integral; no assertion about their geometry is made.

Let \(c_{X,\phi}\in N^1(Z)_{\mathbb R}^*\) denote the transported covector \(c_2(X)\). If \(I\subseteq\mathscr R_Q\) is the set of crossed rays, the Chern transformation law gives

\[
c_{X,\phi}=c_Z+2\sum_{R\in I}v_R^{(Q)}.
\tag{5}
\]

Distinct compatible marked models have different transported Chern covectors. To see this, choose an ample integral divisor \(A\) on one of the two models, transport it to the other, and run its directed flop sequence. If any step occurs, positivity of its virtual degrees gives

\[
\bigl(c_{X,\phi}-c_{Y,\psi}\bigr)(A)
=2\sum_jq_j>0.
\tag{6}
\]

If no step occurs, the ample model of the transported class is already the same model, with the prescribed compatible marking. Thus equality of Chern covectors forces equivalence of the marked models. This is precisely the separation argument already present in the reference wall-moment section.

There are at most \(2^{r_Q}\) subset sums in (5). Different subsets may produce the same endpoint, and not every subset is realizable. Neither fact weakens the upper bound.

**Finite-sector theorem.** The number of compatible marked smooth models admitting an \(H\)-positive reverse chain whose virtual degrees are all at most \(Q\) satisfies

\[
\boxed{\#\mathcal M_Q(Z,H)\le2^{r_Q}.}
\tag{7}
\]

In particular, for \(0<c\le1\),

\[
\boxed{
\#\left\{(X,\phi):\exists T\in|\phi^*H|,
\ (X,cT)\text{ lc}\right\}/\simeq_Z
\le2^{r_{\lfloor2/c\rfloor}}.
}
\tag{8}
\]

This is a direct marked-model theorem. It needs neither Wilson's movable boundedness extension to the strict class nor a period map. It also does not assume finite \(\operatorname{Bir}(Z)\), a cone fundamental domain, bounded embeddings of intermediate models, or normality of \(T\).

For bounded polarized seeds, the finite coefficient support and hence each \(r_Q\) are constant under parallel transport on a connected smooth polarized family. Finite stratification gives a uniform bound in (8) when the same coefficient \(c\) is supplied. This counts the models of each seed; it does not count the birational classes of the seed family.

## An actual maximum for one marking

The best coefficient for a specified marking can be produced by a general member, including when all general members are nonnormal. Let \(\mathfrak b_\phi\) be the base ideal of the complete system \(|D_\phi|\). Choose a log resolution \(r:W\to X\) of that ideal, with

\[
r^*|D_\phi|=|M|+F,\qquad
F=\sum_E f_EE,\qquad
K_W-r^*K_X=\sum_Ea_EE.
\tag{9}
\]

The moving system \(|M|\) is base point free. A general member is smooth and transverse to the fixed simple-normal-crossing divisor; it gives an actual effective \(T\in|D_\phi|\). Its threshold is

\[
\boxed{
\tau(X,\phi)
:=\max_{T\in|D_\phi|}\operatorname{lct}(X,T)
=\min\left\{1,\min_{E:f_E>0}\frac{a_E+1}{f_E}\right\}
=\min\{1,\operatorname{lct}(X,\mathfrak b_\phi)\}.
}
\tag{10}
\]

The minimum over an empty exceptional set is interpreted as infinity. Every section has exceptional multiplicity at least \(f_E\), so no special member can exceed the right side of (10). General members achieve it by the log-resolution formula. Since \(X\) is smooth and the ideal is nonzero, this is a positive rational number. The cap at one is forced by the coefficient of a nonzero effective Cartier divisor itself.

This establishes actual member production for a fixed marking; no singularity condition on its normalization has been added.

## Attainment after re-marking

Define the optimized coefficient on an unmarked model by

\[
\sigma_H(X)=\sup_{\phi:X\dashrightarrow Z}\tau(X,\phi).
\tag{11}
\]

Merely naming (11) would not advance selection. The finite-sector theorem gives more.

**Attainment theorem.** For every fixed smooth birational model \(X\), the number \(\sigma_H(X)\) is a positive rational maximum. Some actual marking and a general effective member attain it.

**Proof.** Begin with any marking \(\phi_0\), resolve its base ideal, and let \(t_0=\tau(X,\phi_0)>0\). Every marking that improves upon or equals \(t_0\) lies in the finite marked sector (8), with \(Q_0=\lfloor2/t_0\rfloor\). There are only finitely many equivalence classes of such marked models. Compatible isomorphism preserves (10). Each class has an attained rational threshold, and one of these finitely many numbers is the largest. Markings below \(t_0\) cannot improve it. This proves the assertion. \(\square\)

The proof constructs a finite geometric candidate set containing an optimal marking from any supplied initial marking. It does not claim an effective algorithm for recognizing all realizable subsets or for testing unpolarized isomorphism to \(X\).

Attainment as an isolated assertion also follows from the ACC theorem of Hacon–McKernan–Xu, [*ACC for log canonical thresholds*](https://arxiv.org/abs/1208.4150), applied in dimension three to integral effective divisors. An unattained supremum would yield a strictly increasing sequence of thresholds. The additional content here is finiteness of the compatible **marked models** above a positive threshold, the explicit bound (8), and the finite geometric candidate construction. ACC alone provides none of those statements and does not exclude decreasing thresholds tending to zero.

**Finite-superlevel corollary.** For each \(0<c\le1\),

\[
\boxed{
\#\{X\text{ smooth birational to }Z:\sigma_H(X)\ge c\}/\simeq
\le2^{r_{\lfloor2/c\rfloor}}.
}
\tag{12}
\]

Use attainment to choose a marking and a member with coefficient at least \(c\), and then forget the marking in (8). Thus zero is the only possible accumulation point of optimized threshold values over infinitely many genuinely different models. More precisely, for **every** sequence of pairwise nonisomorphic smooth birational models \(X_n\),

\[
\boxed{\sigma_H(X_n)\longrightarrow0.}
\tag{13}
\]

This follows because each positive superlevel contains only finitely many terms. An escaping sequence of bad markings of one fixed model does not satisfy the hypothesis of (13).

## A simultaneous member from a finite geometric sector

The finite-degree statement also provides an auxiliary construction, not just a count. Enumerate the realizable marked models of \(\mathcal M_Q(Z,H)\). Resolve their finitely many base ideals and their rational maps to \(Z\). A common hyperplane \(S\in|H|\) can be chosen generally for all of these finitely many resolutions at once. Its transforms \(T_i\) have the simple-normal-crossing pullback form used in (9).

If \(f_{i,E}\) and \(a_{i,E}\) are the corresponding integers, then

\[
\varepsilon_Q(Z,H)=
\min\left\{1,
\frac{a_{i,E}+1}{f_{i,E}}:f_{i,E}>0\right\}>0
\tag{14}
\]

makes every \((X_i,\varepsilon_QT_i)\) lc. The transformed surfaces may be nonnormal. Formula (14) supplies a positive coefficient for every actual model in the degree-truncated sector, from finite geometric resolution data. It is not inferred from the common canonical surface ring.

The sibling note `common-hyperplane.md` extends this finite construction to one very general seed member whose transform realizes the marking-wise maximum simultaneously for every compatible marked model. That extension removes the member-choice variable while retaining the unresolved marking problem.

One can weaken the sufficient finite-sector input further: it is enough to supply a finite set of actual seed numerical rays containing every wall of a chosen directed chain for each required model. No bound on the individual multiplicities is needed for the preliminary finite-word count (2); a ray still occurs at most once and uniquely determines the next flop. The finite list of resulting models then permits (14). Producing such a finite ray set for all unmarked models is still an open geometric selection problem.

## Cohomology, Chern correction and global scope

For a supplied coefficient \(c\), the original numerical bridge remains valid and gives finer information than the count alone. Put \(Q=\lfloor2/c\rfloor\) and retain the seed budget \(B_Q\) of `general-dual-contact.md`. For every selected marking,

\[
S\le B_Q,\qquad
G\le Q^2B_Q,\qquad
h^1(X,D)=\frac{G-S}{6}\le\frac{Q^2-1}{6}B_Q,
\]

\[
h^1(X,2D)=S+8h^1(X,D)
\le\frac{4Q^2-1}{3}B_Q,
\qquad
c_2(X)D-c_2(Z)H=2S\le2B_Q.
\tag{15}
\]

The companion [local construction](local-elephant.md) and [directed complete-local refinement](local-refinement.md) now also give a quantitative converse to the first part of this bridge. From a supplied marking with first moment \(S\), they construct an actual member of the original system with coefficient \(\min\{1,5/(16S)\}\), interpreted as one when \(S=0\). Hence every \(Q\)-truncated marking has an actual member with the seed-only coefficient

\[
\varepsilon_Q^{\rm num}(Z,H)=\min\{1,5/(16B_Q)\},
\tag{16}
\]

again interpreted as one when \(B_Q=0\). Formula (16) is a numerical alternative to the finite-resolution coefficient (14). The latter can be sharper. Neither formula assumes a positive infimum over an unknown infinite set of markings.

The new point is that fixed-seed model finiteness can be proved before entering a bounded-family or period argument: (8) and (12) give it directly. The local-pair specialization and the enumerative wall inputs remain substantive dependencies.

No positive \(c=c(Z,H)\) covering **all** smooth unmarked models has been established here. The missing step is to rule out actual unbounded sets of inversion rays after all possible re-markings, equivalently to exclude the optimized escape (13). Attainment for each model does not exclude escape as the model changes.

The three levels remain separate:

* For one seed, a positive uniform coefficient selects a finite sector in (8) and therefore finitely many smooth models up to isomorphism.
* Bounded smooth representatives meeting all birational classes are a separate global coverage input. Controlling the models of a fixed seed supplies no such representatives.
* Original smooth deformation finiteness also requires the passage from that global coverage to the full family of models. The reference's `general-period-count.md` uses its separate deformation/model-realization theorem for this passage. Neither that theorem nor global coverage is proved by the finite-sector argument above.

In particular, the Picard-one sector has no nontrivial flops and trivial model selection, while its primitive ample-volume problem remains. No finite list of all birational classes or unrestricted deformation-finiteness conclusion is claimed.
