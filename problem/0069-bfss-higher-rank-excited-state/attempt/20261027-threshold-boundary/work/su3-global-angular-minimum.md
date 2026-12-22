# The global SU(3) classical minimum at arbitrary angular momentum

Date: 2026-10-28. Batch 018. Status: analytic derivation for the original bosonic classical Hamiltonian. This extends batch 017 from two equal-angular rays to every angular spectrum. No quantum bound state or quantum absence theorem follows from the classical result alone.

## Result

Write the nine traceless Hermitian positions and momenta in a trace-orthonormal color basis as real 9 by 8 matrices x,p. Use

\[
H_B=\frac12|p|^2+V_B,
\quad V_B=\frac12\sum_{I<J}\|[X_I,X_J]\|_{HS}^2,
\quad L=xp^t-px^t.
\tag{1}
\]

Impose the actual Gauss law \(\sum_I[X_I,P_I]=0\). Let the nonnegative skew parameters of the **entire** spatial angular tensor be \(a\ge b\ge c\ge d\ge0\). These are its orthogonal normal-form parameters, not just four selected Cartan entries. Put

\[
F(b,c,d)=\inf_{u,v,w>0}
\left[\frac{b^2}{2u}+\frac{c^2}{2v}+\frac{d^2}{2w}+uv+uw+vw\right],
\tag{2}
\]

with zero weights interpreted by boundary limits. This is the SU(2) child minimum and the SU(2)+1 breakup infimum from the pinned [classical source](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/su2-classical-minimum.md).

**Global theorem.**

\[
\boxed{\inf_{\substack{\mathrm{Gauss}=0\\\operatorname{skew\,spec}L=(a,b,c,d)}}H_B=F(b,c,d).}
\tag{3}
\]

For every nonzero L the infimum is unattained at any finite configuration, and every minimizing sequence at that fixed angular spectrum has \(|X|\to\infty\). In particular c>0 gives a positive infimum and a strict finite-point inequality. When a>b and c>0, there is the explicit refinement

\[
\boxed{H_B\ge F(b,c,d)+\frac{a^2-b^2}{2|X|^2}.}
\tag{4}
\]

The lower proof does not require Gauss law; the approaching sequence does satisfy it. Every color shape, covariance anisotropy, position rank and compatible momentum is included. Equation (4) is a classical phase-space inequality, not an operator inequality obtained by inserting noncommuting angular generators.

## 1. A monotone Schur-concave covariance lower function

Let \(G=xx^t\), let q be its nine nonnegative eigenvalues, and put s=sum q_i. The exact SU(3) covariance identity from [batch 016](su3-quartic-core-geometry.md) gives

\[
V_B=\frac{s^2}{4}-\frac12\sum_iq_i^2+
\frac32\left\|\sum_iq_i(B_i^2-I_3/3)\right\|_{HS}^2,
\tag{5}
\]

where the nonzero position rows after spatial rotation are \(\sqrt{q_i}B_i\), with trace-orthonormal traceless Hermitian B_i. Polarizing \(\operatorname{Tr}A^4=(\operatorname{Tr}A^2)^2/2\) proves this identity. It also gives \(\|B_i^2-I_3/3\|_{HS}=1/\sqrt6\). The reverse triangle inequality implies

\[
V_B\ge W(q):=\frac{s^2}{4}-\frac12\sum_iq_i^2+
\frac14(2\max_iq_i-s)_+^2.
\tag{6}
\]

For any finite length, W is symmetric, coordinatewise nondecreasing and Schur-concave: if u majorizes v at the same sum, W(u)<=W(v). Appending zeros changes nothing. Here is a direct verification. In the region max q_i<=s/2,

\[
\partial_iW=s/2-q_i\ge0,\qquad
(q_i-q_j)(\partial_iW-\partial_jW)=-(q_i-q_j)^2\le0.
\]

If q_1 exceeds the sum R of the other coordinates, then

\[
W=\sum_{2\le i<j}q_iq_j,\qquad
\partial_1W=0,\qquad \partial_iW=R-q_i\ge0\quad(i>1).
\]

The derivatives are again reverse-ordered relative to the coordinates and agree across q_1=s/2. Thus transferring mass from a smaller coordinate to a larger one with fixed pair sum cannot increase W. Successive such transfers give the majorization assertion; continuity handles zeros. We will use this stronger property rather than only the pair-merging lemma of batch 017.

## 2. Real-to-complex covariance compression

Let C>0 be real symmetric on a 2r-dimensional real space, and let J be an orthogonal complex structure. Set

\[
D=(C+J^tCJ)/2.
\]

Then D commutes with J. Let its complex eigenvalues be \(h_1\ge\cdots\ge h_r>0\), each appearing twice in its real spectrum. The real eigenvalue vector q(C) satisfies

\[
\boxed{q(C)\prec(2h_1,\ldots,2h_r,0,\ldots,0).}
\tag{7}
\]

Indeed, for k<=r take the real k-plane E of top C eigenvectors. Its complex span E+JE has complex dimension at most k. Its orthogonal projection P contains the projection onto E and commutes with J. Hence

\[
\sum_{i=1}^kq_i(C)\le\operatorname{Tr}(CP)
=\operatorname{Tr}(DP)\le2\sum_{i=1}^kh_i.
\]

The last inequality follows by diagonalizing D: the complex diagonal entries of a rank-at-most-k orthogonal projection lie in [0,1] and sum to at most k. For k>r the comparison is bounded by the full trace; the total traces agree. This proves (7).

The trace maximum principle is standard matrix theory; a primary reference is K. Fan, *Maximum Properties and Inequalities for the Eigenvalues of Completely Continuous Operators*, PNAS 37 (1951), 760–766, doi:10.1073/pnas.37.11.760. Its required finite-dimensional version is proved above; no additional matrix inequality is assumed.

## 3. Reduce the full kinetic problem to at most four effective radii

Let L have m positive skew parameters \(l_1\ge\cdots\ge l_m>0\), m<=4. For every finite x,p with this tensor there exist positive numbers \(r_1\ge\cdots\ge r_m\) such that

\[
\boxed{\sum_i r_i\le|x|^2,\qquad
\frac12|p|^2\ge\frac12\sum_i\frac{l_i^2}{r_i},\qquad
V_B(x)\ge W(r).}
\tag{8}
\]

These are lower-bound variables, not a claim that replacing the configuration by r preserves its color shape or Gauss law.

For a positive definite reference covariance G, the unconstrained kinetic minimum at fixed skew L is

\[
\phi_G(L)=\frac12\sum_{i<j}\frac{L_{ij}^2}{q_i+q_j}
\tag{9}
\]

in a G eigenbasis. Equivalently solve GB+BG=L with B skew. Least squares gives minimum momentum -Bx for a factorization xx^t=G, with energy \(-\operatorname{Tr}(B^2G)/2\). Formula (9) may also be used solely as a quadratic lower bound.

Minimize (9) over the compact orthogonal orbit of L with the prescribed skew spectrum. Variation in a direction [A,L] gives

\[
[B,L]=0.
\tag{10}
\]

Simultaneously put the two commuting real skew matrices in two-plane form: L has blocks l_i J_2 and B has blocks k_i J_2 on its range. The diagonal Lyapunov equation says \(k_i\operatorname{Tr}G_{ii}=l_i\), so every k_i>0. On ker L the homogeneous Lyapunov equation for the positive principal G block forces B=0. Furthermore

\[
[B,L]=0\quad\Longrightarrow\quad[B^2,G]=0.
\tag{11}
\]

Thus G splits into an angular-kernel block and blocks where B=kJ with one k>0. Repeated k values must be kept together: for unequal l_i it would be unjustified to assume that every stationary orientation pairs individual covariance eigenvalues.

In such a block C, set D=(C+J^tCJ)/2. Since

\[
L=k(CJ+JC)=2kDJ,
\]

the complex eigenvalues of D are l_i/(2k). Equation (7) majorizes the spectrum of C by \(r_i=l_i/k\), padded with zeros. Its kinetic contribution is exactly

\[
\frac{k^2}{2}\operatorname{Tr}C
=\frac12\sum_{i\text{ in block}}\frac{l_i^2}{r_i}.
\tag{12}
\]

Majorization is preserved by direct sums: each partial sum in a direct sum is the maximum over allocations of partial sums among its blocks. Apply the Schur-concavity of W to these compressions, then remove the angular-kernel covariance block using coordinatewise monotonicity. The resulting r has W(r)<=W(q(G)) and sum r_i<=Tr G. Rearranging r in decreasing order to pair larger l_i with larger r_i can only decrease the kinetic sum. This proves the positive-reference version of (8).

For the actual singular G=xx^t, regularize only the reference expression by G_epsilon=G+epsilon I_9. The true compatible kinetic energy is at least phi_(G_epsilon)(L), hence at least its orbit minimum. The argument gives r^(epsilon) with

\[
\sum_i r_i^{(\epsilon)}\le|x|^2+9\epsilon,
\quad \frac12\sum_i l_i^2/r_i^{(\epsilon)}\le\frac12|p|^2,
\quad W(r^{(\epsilon)})\le W(q(G_\epsilon)).
\]

Every radius has a positive lower bound from the smallest positive l_i and the finite kinetic energy, and their sum is bounded. Take a convergent subsequence as epsilon decreases to zero. Continuity and (6) give (8). The positive reference covariance introduces no extra physical color variable in the conclusion.

## 4. A harmonic-radius inequality removes the largest angular weight

Assume c>0, so m=3 or 4. In the m=3 case set w=d=0. Write

\[
x\ge y\ge z\ge w\ge0,\quad z>0,\quad
u=z+w,\quad v=zw,\quad h=xy/(x+y).
\]

The lower function is

\[
W(x,y,z,w)=y\nu+v-\tfrac14(y+\nu-x)_+^2.
\tag{13}
\]

We claim

\[
\boxed{W(x,y,z,w)\ge h(z+w)+zw.}
\tag{14}
\]

Its difference is

\[
D(x,y,\nu)=\frac{y^2\nu}{x+y}-\tfrac14(y+\nu-x)_+^2.
\tag{15}
\]

For x>=y+nu it is strictly positive. Otherwise x is in [y,y+nu], and

\[
\frac{d}{dx}[(x+y)(y+\nu-x)^2]
=(y+\nu-x)(\nu-y-3x)\le0,
\]

because nu<=2y and x>=y. It follows that

\[
(x+y)(y+\nu-x)^2\le2y\nu^2\le4y^2\nu,
\]

which proves (14). Equality is possible only if x=y and nu=2y, hence only if x=y=z=w>0. For three positive radii it is always strict.

The kinetic terms satisfy

\[
\frac{a^2}{2x}+\frac{b^2}{2y}
=\frac{b^2}{2h}+\frac{a^2-b^2}{2x}.
\tag{16}
\]

Using (8), (13)–(16) and definition (2), we obtain

\[
\boxed{H_B\ge F(b,c,d)+\frac{a^2-b^2}{2x}+D(x,y,z+w).}
\tag{17}
\]

Since x<=|X|^2, (4) follows. No proportionality among the angular weights has been used.

If a=b, strictness is automatic unless all four radii equal y. In that exceptional case the child trial in (2) has radii (y/2,y,y) with weights b>=c>=d>0. It is not a child minimizer. To see this, the positive child objective is strictly convex in logarithmic radii and has compact sublevel sets. At its unique minimum,

\[
l_i^2=2r_i^2\sum_{j\ne i}r_j,
\quad
l_i^2-l_j^2=2(r_i-r_j)[r_ir_j+r_k(r_i+r_j)].
\]

Thus its radii have the same ordering as its angular weights, with equal weights giving equal radii. The radii (y/2,y,y) violate this property. Their child energy is strictly above F, which closes the only possible equality case of (17). Therefore H_B>F(b,c,d) at every finite point with c>0.

## 5. Sharpness, boundary and nonattainment

Use the trace-unit matrices

\[
B_0=\operatorname{diag}(1,1,-2)/\sqrt6,
\qquad B_j=(\sigma_j/\sqrt2)\oplus0\quad(j=1,2,3).
\]

B_0 commutes with the child block, whose nonzero brackets have squared norm 2. Let (l_0,l_1,l_2,l_3)=(a,b,c,d), q_0=A^2, and choose the remaining q_i to minimize the child expression (2). For i=0,1,2,3 set

\[
X_{2i+1}=\sqrt{q_i}B_i,\quad X_{2i+2}=0,
\qquad P_{2i+1}=0,\quad P_{2i+2}=l_iB_i/\sqrt{q_i};
\quad X_9=P_9=0.
\tag{18}
\]

When d=0 one may use q_3=0 and interpret both rows of that inactive plane as zero. For c>0 the other child radii minimize an attained positive problem. This is the complete angular tensor, not just a Cartan expectation; Gauss law vanishes term by term. The energy is exactly

\[
H_B=F(b,c,d)+a^2/(2A^2).
\tag{19}
\]

Taking A to infinity proves sharpness of the lower bound. If c=0, F(b,0,0)=0, and two commuting Cartan color directions carry a,b with diverging radii and vanishing kinetic energy. For nonzero L, no finite zero-energy configuration exists: zero kinetic energy would imply p=0 and L=0. At L=0, zero is attained by p=0 and commuting positions. This proves (3) on the whole angular chamber.

A minimizing sequence at fixed nonzero L with bounded |X| would also have bounded |P|, since V_B>=0. A subsequence would converge to a finite point obeying the closed angular and Gauss constraints and attaining the infimum, contradicting strictness. Hence every minimizing sequence has |X| tending to infinity.

For c>0 and R>0 define

\[
\Delta_{(a,b,c,d)}(R)=
\inf_{\substack{|X|\le R,\ \mathrm{Gauss}=0\\
\operatorname{skew\,spec}L=(a,b,c,d)}}H_B-F(b,c,d).
\tag{20}
\]

This constrained set is nonempty; its bounded-energy sublevel is compact. Its minimum is therefore attained and Delta(R)>0. For a>b,

\[
\Delta_{(a,b,c,d)}(R)\ge(a^2-b^2)/(2R^2).
\tag{21}
\]

For a=b this note proves positivity of Delta but does not supply a new closed formula. The explicit equal-ray radius bounds in batch 017 remain available in their stated cases.

## Research consequence and evidence boundary

The unequal-angular loophole left by batch 017 is closed. No finite SU(3) classical core, of any color shape or position rank, lies below the lowest full-angular SU(2)+1 breakup infimum. The result uses the special traceless 3 by 3 covariance identity and is not asserted for other gauge ranks.

The [quantum companion](su3-general-angular-quantum-escape.md) gives a necessary radius condition on high-angular full quantum families. This classical minimum does not determine subleading quantum binding, embedded point spectrum or fixed-angular radial excitation. The original all-rank positive-point-spectrum question remains unresolved.

A small scalar relaxation exploration helped select inequality (14); no floating-point value is used in any proof. Internal derivation checks concerned repeated Lyapunov multipliers, projection majorization, singular covariance, all discarded kernel directions and the exceptional scalar equality case. There was no quantum example, numerical spectral certificate, independent audit or new research script. Older proof files and the source repository remain unchanged.
