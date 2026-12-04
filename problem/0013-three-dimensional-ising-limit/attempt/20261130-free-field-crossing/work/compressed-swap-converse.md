# A converse for arbitrary high-dimensional restrictions of partial swaps

Let each leg consist of \(n\) qubits. For \(u\subseteq[n]\), let \(F_u\) swap
the external and physical qubits at the sites in \(u\). Consider all weights
\[
 c_\varnothing=1,\quad c_u\ge0,\quad
 A=\sum_u c_u F_u\succeq0,\qquad Z=\Gamma(A-I).
\]
Each nonempty summand of \(Z\) is positive, since the partial transpose
of a single swap is twice the normalized Bell projector \(\Phi\).
The binary linear codes in [code-crossing.md](code-crossing.md) choose
\(c_u\) to be their indicator. Here neither the support of \(c\) nor its
weights have to come from a code.

Compress the two legs by arbitrary complex isometries into subspaces
\(X_n,Y_n\subset (\mathbb C^2)^{\otimes n}\) of dimensions
\(2^{n-o(n)}\) each. The native Grams of the restricted identity are
the product compressions of \(A\) to \(X_n\otimes Y_n\) and of \(Z\)
to \(\overline X_n\otimes Y_n\); conjugation is in the basis defining
the external transpose. Denote their ranks by \(r_A,r_Z\).

**Theorem.** For every such sequence,
\[
 \liminf_n \frac1n\log_2\max(r_A,r_Z)
 \ \ge\ 1.60155471\ldots .
 \tag{1}
\]
More particularly, at the balanced physical output bound
\(\limsup n^{-1}\log_2 r_A\le 2^{2/3}\),
\[
 \liminf_n\frac1n\log_2 r_Z\ \ge 2-D_2(2^{2/3}-1\Vert 1/4)=1.63179888\ldots .                    \tag{2}
\]
Here \(D_2(u\Vert p)=u\log_2(u/p)+(1-u)\log_2((1-u)/(1-p))\).
One may replace the isometries by injective changes of coordinates on
their ranges for these rank statements. On balanced Fock shells, any
padding with \(n=\log_2 d(L)+o(\log d(L))\) satisfies the dimensional
hypothesis. The result concerns this class of Gram operators before
compression; its coefficients and the high-dimensional subspaces can
vary with \(n\).

## A missing Bell sector bounds the largest eigenvalue

Let \(a(s)=\sum_u c_u(-1)^{|u\cap s|}\) for \(s\subseteq[n]\).
These are the eigenvalues of \(A\), with \(s\) recording the indices
of the local antisymmetric swap spaces. Thus \(\mu(s)=2^{-n}a(s)\)
is a probability measure. Its largest value is \(2^{-n}\|A\|\)
at \(s=\varnothing\), since all \(c_u\ge0\).
On the crossed side let \(T\) denote the sites in the Bell line,
and put all other sites in its three-dimensional orthogonal complement.
The eigenvalue of \(Z\) on this sector is
\[
 z(T)=\sum_{\varnothing\ne u\subseteq T} 2^{|u|}c_u .
\]
If \(z(T)=0\), all nonconstant Fourier coefficients of the marginal
of \(\mu\) on \(T\) vanish: each is one of the \(c_u\) in that sum.
The marginal is uniform, so \(\mu(\varnothing)\le 2^{-|T|}\).
It follows that the support of \(Z\) contains every Bell sector with
\[
 |T|>n-\log_2\|A\| .                                                \tag{3}
\]
This support conclusion uses positivity of the *coefficients*, beyond
the positivity of the two native operators.

For any leg projectors \(P_X,P_Y\), the swap trace identity gives
\[
 \operatorname{Tr}[(P_X\otimes P_Y)F_u]
 =\operatorname{Tr}\big[(\operatorname{Tr}_{u^c}P_X)
                         (\operatorname{Tr}_{u^c}P_Y)\big]\ge0 .
\]
The empty term in the compressed creation trace therefore gives
\[
 r_A\ge \frac{(\dim X)(\dim Y)}{\|A\|}.                             \tag{4}
\]
Both statements allow arbitrary correlations among the sites *within*
each leg.

## Retaining a Bell sector after compression

Let \(R_n=n^{-1}\log_2\|A\|\in[0,1]\). Pass to a subsequence on which
\(R_n\to R>0\), and fix \(q\in(\max(1-R,1/4),1)\).
Put
\[
 \tau_q=q\Phi+\tfrac{1-q}{3}(I-\Phi),\qquad
 \gamma=(4q-1)/3 .
\]
This two-qubit density matrix is the normalized Choi state of the
depolarizing map \(\mathcal D_\gamma(T)=\gamma T+(1-\gamma)\operatorname{Tr}(T)I/2\).
Let \(Q=P_{\overline X}\otimes P_Y\), and let \(\delta_X=2^{-n}\dim X\)
and \(\delta_Y=2^{-n}\dim Y\). The Choi identity and the quantum
reverse Hölder inequality for depolarizing noise imply
\[
 \operatorname{Tr}(Q\tau_q^{\otimes n})
 =2^{-n}\operatorname{Tr}\big[P_Y\,\mathcal D_\gamma^{\otimes n}(P_X)\big]
 \ge (\delta_X\delta_Y)^{1/(1-\gamma)}=2^{-o(n)} .                  \tag{5}
\]
For the inequality take both Schatten exponents equal to \(1-\gamma\)
in Corollary 14 of Cubitt, Kastoryano, Montanaro and Temme,
*Quantum reverse hypercontractivity*, J. Math. Phys. 56, 102204 (2015).
The Corollary uses normalized trace and applies to positive semidefinite
inputs, including the projectors here.
[Preprint](https://arxiv.org/abs/1504.06143)
[Corollary 14](https://research-information.bris.ac.uk/ws/files/50006508/reverse_arxiv_resubmit.pdf#page=10)

The flag count under \(\tau_q^{\otimes n}\) is \(\operatorname{Bin}(n,q)\).
Fix \(\epsilon>0\) small enough that \(q-\epsilon>1-R\), and let \(P\)
project onto \(\left||T|/n-q\right|\le\epsilon\). The complementary
mass is exponentially small by the binomial tail bound. Since \(Q\)
is a contraction, (5) gives
\(\operatorname{Tr}(QP\tau_q^{\otimes n}P)\ge 2^{-o(n)}\).
Every eigenvalue of the tilted state on \(P\) is at most
\[
 2^{-n[h_2(q)+(1-q)\log_2 3-
             \epsilon\log_2(3q/(1-q))]} .
\]
Equation (3) puts \(P\) inside the support of \(Z\) for large \(n\).
Consequently
\(r_Z\ge\operatorname{rank}(QPQ)\ge\operatorname{Tr}(QPQ)\).
The first bound follows from positivity and finiteness: \(Z\) dominates
a strictly positive multiple of \(P\) for each \(n\), with no uniform
eigenvalue assumption. Bounding the tilted mass by the displayed
eigenvalue times \(\operatorname{Tr}(QPQ)\), then taking
\(\epsilon\downarrow0\) and \(q\downarrow\max(1-R,1/4)\), yields
\[
 \liminf\frac1n\log_2 r_Z
 \ge 2-D_2\big(\max(1-R,1/4)\Vert1/4\big).                          \tag{6}
\]

## Rank tradeoff

At \(R=0\), (4) already gives exponent two for the first cut. For
\(0<R\le1\), (4) gives the bound \(2-R\), while (6) is nondecreasing
in \(R\) and reaches two at \(R=3/4\). Minimizing the maximum of the
two bounds over subsequential rate limits gives (1), with value
\(2-R_*\) at the unique root
\(R_*=D_2(1-R_*\Vert1/4)\in(0,3/4)\).
The constraint on \(r_A\) in (2) forces every such rate limit to be at
least \(2-2^{2/3}\), yielding (2). In particular, neither nonlinear
nonnegative weights nor high-entropy local subspace choices suffice
to attain the balanced target in this swap family. Different local
matrices or signed expansions that still yield positive Grams fall
outside the support argument.

The [verifier](../script/verify_compressed_swap_converse.py) checks the
Fourier/support implications, conjugate complex product restrictions,
the normalized Choi formula and a finite tilted-sector estimate. Its
[record](../output/compressed-swap-converse-verification.json) distinguishes
the exact finite identities from the asymptotic use of (5).
