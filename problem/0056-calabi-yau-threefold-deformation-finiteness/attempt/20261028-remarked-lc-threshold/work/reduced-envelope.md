# A finite-selfmap envelope for actual marking selection

Date: 2026-10-29. Status: a new selection theorem with an explicit finite re-marking procedure. It replaces an assumed positive threshold by a finite geometric cone certificate. The certificate is supplied in the rank-two application; it is not asserted for every seed.

## Input and notation

Fix the polarized smooth strict projective Calabi–Yau seed \((Z,H)\), and put
\[
V=N^1(Z)_{\mathbb R},\qquad
C=\overline{\operatorname{Mov}}(Z),\qquad
c_0=c_2(Z),\qquad b=c_0(H).
\]
The common divisor lattice is understood modulo numerical equivalence. For a marking \(\phi:X\dashrightarrow Z\), denote the transported Chern covector by \(c_\phi\).

We use the following inherited and already checked inputs, independently of the disputed prime-divisor bound:

* \(c_\phi\in C^*\) and is integral on the divisor lattice.
* \(H\) is interior to \(C\), and
  \[
  c_\phi(H)-b=2S_\phi\in2\mathbb Z_{\ge0}.
  \tag{1}
  \]
* Different compatible marked models have different Chern covectors. More precisely, if \(A\) is ample on one marked model \(X\), then every different compatible marked model \(Y\) satisfies
  \[
  c_Y(A)>c_X(A).
  \tag{2}
  \]
  This follows by directing \(A\)-negative flops from \(Y\) to \(X\).

The wall and separation inputs are recalled in [model-finiteness.md](model-finiteness.md). The new [local construction and refinement](local-refinement.md) turns any supplied marking into an actual member with coefficient
\[
\min\{1,5/(16S_\phi)\}.
\tag{3}
\]

## Finite integer descent using specified selfmaps

Choose a finite list of actual birational selfmaps
\[
\mathcal G=(g_1,\ldots,g_s),\qquad
\delta_j=g_j^*H-H.
\]
The list need not generate the full birational group. Including inverses is useful in applications but not required for the following procedure.

Start with any marking \(\phi\). If
\[
c_\phi(\delta_j)<0
\]
for some \(j\), replace it by \(g_j\circ\phi\). Its new height is
\[
c_{g_j\circ\phi}(H)=c_\phi(g_j^*H)<c_\phi(H).
\]
Every height belongs to \(b+2\mathbb Z_{\ge0}\), by (1). Thus the process terminates after at most \(S_{\phi_{\rm initial}}\) strict reductions. Its output is an actual marking satisfying
\[
c_\phi(\delta_j)\ge0\quad\text{for every }j.
\tag{4}
\]
Call such a marking terminal for this finite list.

This procedure requires only the listed selfmaps and the intersection numbers on the current marking. It does not require finding the minimum over all birational selfmaps, recognizing all smooth model types, or maximizing a log canonical threshold.

The identity-marked seed is terminal for every such list. Indeed applying (1) to the selfmarking \(g_j:Z\dashrightarrow Z\) gives
\[
c_0(\delta_j)=2S_{g_j}\ge0.
\tag{5}
\]
This supplies a fixed anchor for the later count.

## The augmented-envelope theorem

Here is a finite certificate in the original divisor space. Suppose integral classes \(E_1,\ldots,E_r\) admit presentations
\[
E_i=M_i+\sum_{j=1}^s a_{ij}\delta_j,\qquad
M_i\in C,\quad a_{ij}\ge0.
\tag{6}
\]
One may require the \(M_i\) and \(a_{ij}\) to be rational when giving explicit data. Put
\[
P=\operatorname{Cone}(E_1,\ldots,E_r).
\]

The classes \(E_i\) need not be movable or effective. The finite identities (6), together with the verified membership \(M_i\in C\), are what control their evaluation on terminal Chern forms.

**Theorem.** Only finitely many compatible terminal marked ample chambers have interiors meeting \(P\). Consequently, if every terminal chamber has such an intersection, the original fixed-seed lc selection problem has a positive answer. A sufficient, purely conic coverage condition is
\[
C\subseteq P.
\tag{7}
\]

**Proof.** For every terminal marking, (4), (6) and movable Chern nonnegativity imply
\[
c_\phi(E_i)\ge0.
\]
These values are integers, so associate to the marking the vector
\[
\mathbf n_\phi=(c_\phi(E_1),\ldots,c_\phi(E_r))
\in\mathbb Z_{\ge0}^r.
\tag{8}
\]

Consider two different compatible terminal marked models \(X,Y\) whose ample chambers meet \(P\). If \(\mathbf n_X\ge\mathbf n_Y\) coordinatewise, take a class \(A\in P\) ample on \(X\), and express \(A=\sum_i t_iE_i\) with \(t_i\ge0\). This gives \(c_X(A)\ge c_Y(A)\), contrary to (2). Equality of the vectors gives the same contradiction. Thus (8) is an injective antichain in the coordinatewise order.

Dickson's lemma says that an antichain of nonnegative integer vectors is finite. This proves finiteness of the terminal marked chambers meeting \(P\).

For an arbitrary ordinary model, the finite integer procedure above produces a terminal marking. Under the stated coverage it belongs to the finite marked list just proved. Choose one representative for each list entry, resolve its transported complete system, and choose a common general seed member as in [common-hyperplane.md](common-hyperplane.md). The minimum of the finitely many positive discrepancy-to-fixed-multiplicity ratios constructs a positive coefficient and actual members for all the models. If (7) holds, every terminal ample class automatically lies in \(P\). \(\square\)

This proof uses neither an affine lower bound on arbitrary prime divisors nor a fundamental domain for the full movable-cone action. It allows a certificate to be smaller in group data than a fundamental-domain theorem. It does still require an actual cone-coverage argument; merely defining \(P\) or asserting such an envelope exists does not complete selection.

The special case \(a_{ij}=0\) is the movable-only Dickson repair in [dual-selection.md](dual-selection.md). That note also gives a stronger finite-wall construction for this special case: finitely many generator-directed histories determine a numerical first-moment budget and an actual coefficient directly. Such histories are not asserted to exist for the nonmovable \(E_i\) allowed by (6).

## A dual form of the certificate

Set
\[
R_{\mathcal G}
=\{\ell\in C^*:\ell(\delta_j)\ge0\text{ for every }j\}.
\tag{9}
\]
All terminal Chern covectors lie here. Suppose there are finitely many rational covectors \(\nu_1,\ldots,\nu_k\in C^*\) such that
\[
R_{\mathcal G}\subseteq
Q=\operatorname{Cone}(\nu_1,\ldots,\nu_k)
\subseteq C^*.
\tag{10}
\]
Then the rational polyhedral cone
\[
P=Q^*=\{A:\nu_i(A)\ge0\text{ for every }i\}
\]
contains \(C\). Every terminal \(c_\phi\), being a nonnegative combination of the \(\nu_i\), is nonnegative on \(P\). Take finitely many integral generators of \(P\), including both signs of generators of its lineality space when needed. The antichain proof applies unchanged.

Thus (10) is another sufficient finite certificate for actual lc selection. Unlike strict dual descent, it permits \(R_{\mathcal G}\) to meet the boundary of \(C^*\). No geometric fibration collar is required at a boundary direction that is already controlled by this rational dual envelope.

For completeness, closed-cone duality explains the relation between the two formulations:
\[
R_{\mathcal G}^*
=\overline{C+\operatorname{Cone}(\delta_1,\ldots,\delta_s)}.
\]
However the proof of the dual criterion only needs the displayed containment (10) and nonnegative evaluation; it does not assume that every generator of this closure has an exact presentation (6).

This condition is not automatic. In particular an irrational exposed ray of \(C^*\) contained in \(R_{\mathcal G}\) cannot be contained in a finite rational polyhedral subcone of \(C^*\): extremality would force one of its rational generators to span that ray. The reduced irrational-boundary obstruction is therefore retained, rather than hidden in a convex approximation.

## An anchored count when two generators suffice

Suppose \(P\) has two integral generators, its terminal chamber set contains the identity-marked seed, and put
\[
u_0=c_0(E_1),\qquad v_0=c_0(E_2).
\]
Every distinct terminal vector \((u,v)\) is incomparable with \((u_0,v_0)\). At most \(u_0\) vectors can have \(u<u_0\), because an antichain cannot repeat its first coordinate. Every remaining nonseed vector must have \(v<v_0\), and there are at most \(v_0\) of these because second coordinates cannot repeat either. Consequently
\[
\boxed{\#\{\text{terminal marked chambers meeting }P\}
\le u_0+v_0+1.}
\tag{11}
\]
This counts actual selected chambers, and hence bounds ordinary model types whenever coverage holds.

This numerical count does not itself bound the heights of all coordinates in the antichain. The actual lc coefficient comes from the finite atlas, a separate height inequality, or the finite generator-history budget when the generators are movable. No general high-dimensional cardinality bound from one anchor vector is claimed.

## Concrete application: Picard rank two and infinite birational group

The full argument and sharper height calculation are in [dual-selection.md](dual-selection.md). Here is how the finite envelope is supplied.

Strictness makes the kernel of the action of \(\operatorname{Bir}(Z)\) on the divisor lattice finite: a kernel element preserves an ample class, hence is regular, and the corresponding polarized automorphism group is finite because \(H^0(Z,T_Z)=H^0(Z,\Omega_Z^2)=0\). Thus in rank two, an infinite birational group supplies, after passing to the subgroup fixing both extremal rays, an integral hyperbolic action \(g^*\) with eigenvalues \(\lambda,\lambda^{-1}\), \(\lambda>1\).

Normalize the two extremal generators by \(H=e_++e_-\). Then
\[
g^*e_\pm=\lambda^{\pm1}e_\pm.
\]
For the actual list \((g,g^{-1})\), take
\[
E_+=g^*H-H,\qquad E_-=g^{-1*}H-H.
\tag{12}
\]
These integral classes satisfy (6) with \(M_i=0\). Their two rays lie on opposite sides of \(C\), and a direct two-dimensional calculation gives
\[
C\subseteq\operatorname{Cone}(E_+,E_-).
\tag{13}
\]
Writing \(a=\operatorname{tr}(g^*)=\lambda+\lambda^{-1}\in\mathbb Z_{\ge3}\), Cayley–Hamilton gives
\[
E_++E_-=(a-2)H.
\]
Hence (11) becomes the explicit bound
\[
\boxed{\#\{\text{ordinary smooth models birational to }Z\}
\le(a-2)c_2(Z)H+1.}
\tag{14}
\]
The same note proves that the actual finite integer descent gives, when \(b=c_2(Z)H>0\), an original-system member with coefficient
\[
\boxed{\varepsilon(Z,H,g)
=\min\left\{1,\frac5{8(a-1)b}\right\}.}
\tag{15}
\]
The zero-Chern case has only the seed model and coefficient one.

Underlying rank-two cone/model finiteness is known; [Lazić–Peternell, arXiv:1207.3653v3](https://arxiv.org/pdf/1207.3653v3) is credited in the companion note. The additions here are the finite integer re-marking procedure, its explicit actual-member coefficient, the anchored count, and a general certificate allowing generators outside the movable cone.

## Remaining scope

The finite list of selfmaps is part of the concrete input, and its cone coverage must be proved. Higher-rank arbitrary seeds have not been shown to admit either certificate (6)–(7) or (10). The geometric contact-cover method remains complementary: a reduced contact direction can be controlled by an actual finite ordinary-model atlas even when no rational dual envelope is available.

No model sequence on one fixed seed has been constructed here. The theorem identifies circumstances that exclude such a sequence after genuine re-marking. It neither bounds representatives across all birational classes nor supplies a global seed-volume bound.
