# An order-sensitive crossing built from binary codes

On two equal label spaces of dimension \(N=2^k\), one can realize
\[
 A-\Gamma Z=I,\qquad A,Z\succeq0,\qquad
 \max(\operatorname{rank}A,\operatorname{rank}Z)=O(N^\theta),
 \qquad \theta=\log_2\sqrt{10}=1.660964\ldots .                 \tag{1}
\]
Here \(\Gamma\) transposes the external indices in the computational
basis. The two Gram factors distinguish the legs. Each also admits an
explicit norm bound. For the scalar on \(S^2\) this gives an exact
construction on every physical input shell below \(L\) using only true
output states of energy \(L+e\), for an external family whose log
dimension approaches \(0.88870\) times the full external entropy.
The binary labels serve as an encoding of physical energy eigenstates.
The resulting intertwiners preserve energy with the stated shift;
no rotational or local-field intertwining is assumed.

## The two positive operators

Write the external and physical label spaces as \(k\) qubits each.
On the \(t\)-th pair let \(F_t\) swap the two qubits and let
\(P_t=|\Phi_t\rangle\langle\Phi_t|\) project on the unit Bell state
\((|00\rangle+|11\rangle)/\sqrt2\). Then \(F_t^\Gamma=2P_t\).
Choose a binary linear subspace \(C\le\mathbb F_2^k\) of dimension \(r\).
For \(c\in C\) let \(F_c=\prod_{t:c_t=1}F_t\). Set
\[
 A=\sum_{c\in C} F_c,\qquad
 Z=\sum_{0\ne c\in C}2^{|c|}\prod_{t:c_t=1}P_t .              \tag{2}
\]
The identity follows by transposing (2) factor by factor on disjoint
pairs. The swaps represent the additive code group, hence
\(A=2^r P_{\rm inv}\) for the orthogonal projector on its invariants.
All terms in \(Z\) are positive. A factor of \(A\) identifies
computational basis pairs precisely within the orbits of these swaps.
If \(1^k\notin C\), then \((0^k,1^k)\) and \((1^k,0^k)\) belong to
different orbits and have orthogonal, nonzero created outputs. Thus the
construction distinguishes a pair and its reverse, without changing
the sign or metric in the crossing identity.

The ranks and norms have exact formulas. Let \(S\subseteq[k]\) be the
sites in their Bell line, and \(\mathbb F_2^S\) the vectors supported there.
\[
\begin{aligned}
 \operatorname{rank}A &= 4^k 2^{-r}\sum_{c\in C}2^{-|c|},
 &\|A\|&=2^r,\\
 \operatorname{rank}Z &=
   \sum_{S:C\cap\mathbb F_2^S\ne0}3^{k-|S|},
 &\|Z\|&=\sum_{0\ne c\in C} 2^{|c|}.
\end{aligned}                                                     \tag{3}
\]
The first trace uses \(\operatorname{Tr}F_t=2\). On each joint flag
sector \(Z\) has scalar eigenvalue \(\sum_{0\ne c:\operatorname{supp}c
\subseteq S} 2^{|c|}\). Each unflagged pair supplies three independent
directions. The largest eigenvalue occurs when \(S=[k]\).

## Existence and cost of the code

Sample a uniform \(r\)-dimensional code. Each prescribed nonzero
word belongs to it with probability \(p=(2^r-1)/(2^k-1)\).
The union bound for the flag condition in (3) gives
\[
\begin{aligned}
 \mathbb E\operatorname{rank}A/4^k
    &=2^{-r}[1+p((3/2)^k-1)],\\
 \mathbb E\operatorname{rank}Z/4^k
    &\le p((5/4)^k-1),\\
 \mathbb E\|Z\| &=p(3^k-1).
\end{aligned}                                                     \tag{4}
\]
For example, one word of weight \(w\) flags a fraction \(4^{-w}\)
of the entire space. Take \(r=\lfloor R k\rfloor\) with
\(R=\tfrac12\log_2(8/5)=0.339035\ldots\). This balances
\(2^{-r}\) against \(2^r(5/8)^k\), while \((3/4)^k=o(2^{-Rk})\).
Conditioning on \(1^k\notin C\) costs a bounded factor since its
unconditional inclusion probability is \(p\). Apply expectation to
the sum of the three nonnegative costs divided by their respective
upper bounds in (4). Some such code obeys (1) and
\[
 \|A\|\le N^R,\qquad \|Z\|=O\big(N^{R+\log_2(3/2)}\big).       \tag{5}
\]
This proof gives a finite deterministic choice by enumeration of
generator matrices until the three bounds (with a common constant)
hold. It makes no decoding-time or efficient-construction claim.
The operator norms of the two Gram factors are the square roots of (5).

## Rectangles and a true physical output shell

For external and physical label dimensions \(m,n\), tile the larger
leg into disjoint groups of size at most \(\min(m,n)\), pad the smaller
square to the next dyadic size, and restrict (2) on both legs to
coordinate subspaces. These real product restrictions commute with
external transpose and preserve positivity. Take direct sums of the
resulting two Grams over the orthogonal groups. This realizes the
identity on the whole rectangle, with each rank bounded by
\[
 O\big(\max(m,n)\min(m,n)^b\big),\qquad b=\theta-1.             \tag{6}
\]
The norms satisfy (5) with \(N\le 2\min(m,n)\) since the direct sum
takes the maximum. For a singleton smaller leg one may take \(A=I,Z=0\).

Set the scalar external energy to \(L\) and allow every physical
input of energy \(e\le L\). Write \(d(e)\) for the exact shell dimension.
It obeys \(\log d(e)=c_3 e^{2/3}+o(e^{2/3})\), as in the
[free scalar count](energy-shell-rank.md). Select any fixed fraction
\(0<\alpha<1\) of the external **log dimension** by choosing an occupation
subspace of dimension \(\lfloor d(L)^\alpha\rfloor\). For each
physical input shell apply (6) with those external dimensions
and \(n=d(e)\). With \(x=e/L\) and \(u=2/3\), the upper coefficient in
units of \(c_3 L^u\) is
\[
 f_\alpha(x)=\max(\alpha,x^u)+b\min(\alpha,x^u).
\]
The count \(d(L+e)\) has coefficient \((1+x)^u\). These estimates are
uniform on \(0\le e\le L\): apply the shell asymptotic above a fixed
threshold, handle the finitely many smaller shells directly, then let
the asymptotic tolerance tend to zero.

When \(x^u\le\alpha\), a sufficient condition is
\[
 \alpha<\min_{0\le x\le1}[(1+x)^u-bx^u]=(1-b^3)^{1/3}.
\]
The minimum is attained at \(x=b^3/(1-b^3)<1\).
For \(x^u\ge\alpha\), the function \((1+x)^u-x^u\) decreases, giving
the second sufficient condition \(b\alpha<2^u-1\). Consequently
\[
\boxed{\alpha<\min\{(1-b^3)^{1/3},(2^{2/3}-1)/b\}
                  =0.88870348\ldots .}                          \tag{7}
\]
For any fixed \(\alpha\) strictly below this threshold the uniform
slack is positive. Thus for all sufficiently large \(L\), each of the
two ranks in each energy block is at most \(d(L+e)\), without a
polynomial overhead. Isometrically embed the range of each positive
square root into the actual scalar output shell \(U_{L+e}\). This gives
two separately energy-transporting factors on the *same* external and
physical spaces, with their native inner products. Summing over \(e\)
preserves the identity, and both total ranks are at most \(D(2L)\).
The simple single-cut embedding \(A=I,Z=0\) with the same full physical
input only permits \(\alpha\le 2^{2/3}-1=0.587401\ldots\) at leading
order. Formula (7) improves the retained external entropy coefficient.
It leaves the construction on the complete scalar external shell open. The
[spin-resolved construction](spin-shell-code.md) attains (7) with scalar
external states and equivariant factors into the same physical shell.

With the full external space, (6) instead yields total rank at most
\(\exp[(\theta+o(1))c_3L^{2/3}]\) for each cut. One may assign a separate
auxiliary degeneracy to each \(L+e\) if this larger rank is accepted.
The largest sufficient log-degeneracy in these units is
\(1-(1-b^3)^{1/3}=0.10736783\ldots\). Such degeneracy is **not needed**
in (7).

## Rotation averaging for a general invariant external family

Alternatively take an invariant direct sum of external angular multiplets
of dimension \(d(L)^\alpha(1+o(1))\). Such a sum exists by successively
adding irreducibles, each of dimension at most \(2L+1\). Average the two
rectangle Grams over simultaneous physical rotations. Use the external
representation on the first Gram and its conjugate on the second.
Partial transpose intertwines these actions, so the positive central
identity stays exact. The operator norms do not increase.

At total energy \(T=L+e\) all input spins are at most \(T\).
The orbit of one input vector spans at most
\(K_T=\sum_{J\le T}(2J+1)^2=O((1+T)^3)\) dimensions: on the
\(J\)-isotypic component the rotation acts by a matrix in
\(\operatorname{End}V_J\) tensored with the identity on multiplicities.
Haar averaging a positive rank-\(r\) matrix therefore gives rank at
most \(K_T r\). The strict exponential slack in (7) absorbs this
polynomial, so the averaged ranks are still at most \(d(T)\).

For an explicit equivariant output accommodating a general invariant
external family, attach one zero-energy auxiliary representation
\(\mathcal R=\bigoplus_{k=0}^{\lfloor2T\rfloor}(2k+1)V_k\) to
\(U_T\). If \(j,J\le T\), then
\(\sum_{k=|j-J|}^{j+J}(2k+1)=(2j+1)(2J+1)\).
Clebsch–Gordan therefore gives \(V_J\) multiplicity
\((2J+1)d(T)\) in \(U_T\otimes\mathcal R\), enough for the averaged
Grams in every needed spin. The auxiliary angular dimension is polynomial.
For scalar external states the [spin count](spin-shell-code.md)
dispenses with this auxiliary representation entirely.

## A converse on the full binary label spaces

For the full unprojected dyadic construction (2), let the code rates
tend to \(R'\). The trace in (3) gives \(\operatorname{rank}A/4^k\ge
2^{-r}\). Under the flag-sector dimension distribution, \(S\) consists
of independent sites of probability \(1/4\). Whenever \(|S|>k-r\),
the map restricting a codeword to the complement of \(S\) has a
nontrivial kernel. Therefore
\[
 \operatorname{rank}Z/4^k\ \ge\ \Pr\{\operatorname{Bin}(k,1/4)>k-r\}.
\]
For \(0<R'<3/4\), the single binomial term just past the threshold and
Stirling give a logarithmic savings exponent no larger than
\(D_2(1-R'\|1/4)\), the binary relative entropy in bits.
For \(R'\ge3/4\) the saving exponent is zero. At \(R'=0\) the creation
rank already has full exponent. Optimizing the smaller of the two
savings gives
\[
 \liminf_{k\to\infty}\log_{2^k}\max(\operatorname{rank} A,
 \operatorname{rank} Z)\ge 2-\delta_*=1.60155471\ldots,
 \qquad \delta_*=D_2(1-\delta_*\|1/4).                         \tag{8}
\]
The root lies in \((0,3/4)\) and is unique there by monotonicity.
Together (1) and (8) bracket the best unprojected binary-code exponent.
The desired full-shell exponent \(2^{2/3}=1.587401\ldots\) lies below
this bracket. This converse is for (2) on *full* qubit label spaces.
It leaves arbitrary subspace restrictions, new local tensors, and
other order-sensitive factors open.

The [verifier](../script/verify_code_crossing.py) checks the matrix
identity, partial transpose, order sensitivity, compressed rectangles
and exact rank and norm formulas. It independently counts orbit
and flag dimensions and checks the numerical thresholds; see its
[record](../output/code-crossing-verification.json).
