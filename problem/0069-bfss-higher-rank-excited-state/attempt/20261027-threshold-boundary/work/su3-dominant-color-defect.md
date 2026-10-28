# A positive dominant-color defect and absolute SU(2)+1 proximity

Date: 2026-10-28. Dominant-color excess continuation after batch 018 and the concurrent threshold-rigidity continuation. Status: an exact identity for the original SU(3) quartic potential and an explicit full-position near-threshold estimate. The earlier global classical theorem and covariance rigidity are preserved, not claimed as new again. No quantum eigenvalue, effective-interaction sign or quantum channel-graph estimate is established.

## Result

Use nine traceless Hermitian 3 by 3 matrices with the trace metric and ordinary matrix commutator,

\[
H_B(X,P)=\frac12\sum_I\operatorname{Tr}P_I^2+V_B(X),\qquad
V_B=\frac12\sum_{I<J}\|[X_I,X_J]\|_{HS}^2.
\tag{1}
\]

The first result is an exact algebraic decomposition valid without an angular or Gauss hypothesis. Diagonalize the spatial covariance and write its nonzero rows as sqrt(q_i) B_i, where q_1>=...>=q_8>=0 and the B_i are trace-orthonormal. Complete the frame if some q_i vanish. Set

\[
r=\sum_{i>1}q_i,\quad C_i=B_i^2-I_3/3,\quad
\Phi(q)=\frac{(\sum_iq_i)^2}{4}-\frac12\sum_iq_i^2+
\frac14(2q_1-\sum_iq_i)_+^2.
\]

On the dominant-covariance region q_1>=r,

\[
\boxed{
V_B-\Phi(q)=\frac{q_1-r}{2}\sum_{i>1}q_i\|[B_1,B_i]\|_{HS}^2
+\frac32\left\|\sum_{i>1}q_i(C_i+C_1)\right\|_{HS}^2.
}
\tag{2}
\]

Both terms are nonnegative. Unlike a bound on a selected oscillator or frozen determinant, this equality retains the entire original classical quartic potential.

For the application fix m=3 or 4, let k=m-1, and prescribe the entire angular two-form to have m equal nonzero skew singular values J>0. Put

\[
 e_3=3\,2^{-2/3},\quad e_4=9\,2^{-4/3},\qquad
 q_*=[J^2/(2(k-1))]^{1/3},\qquad
 \delta=H_B-e_mJ^{4/3}.
\tag{3}
\]

The established global theorem makes delta positive at every finite compatible point. Use precisely the small-excess regime of the existing [threshold-rigidity proof](su3-threshold-minimizer-rigidity.md),

\[
0<\delta<\Delta_mJ^{4/3},\qquad
\delta\le(k-1)q_*^2/64,
\quad
\Delta_3=3\,25^{1/3}/4-e_3,\quad
\Delta_4=3\,2^{1/3}-e_4.
\tag{4}
\]

Then there is a spatial orthogonal frame and an SU(3) block decomposition in which a block-diagonal position tuple \(\widetilde X\), with one separating U(1) row, k internal su(2) rows and all remaining rows zero, satisfies

\[
\boxed{\|X-\widetilde X\|_{HS}^2\le40\,\frac{\delta}{q_*}.}
\tag{5}
\]

The norm includes **all nine original position rows**, not just normalized colors or a projected active angular block. Simultaneously, the actual energy in couplings of the leading color to all other covariance rows obeys

\[
\boxed{\frac{q_1}{2}\sum_{i>1}q_i\|[B_1,B_i]\|_{HS}^2\le2\delta,}
\tag{6}
\]

and the complete residual color-square alignment satisfies

\[
\boxed{\left\|\sum_{i>1}q_i(C_i+C_1)\right\|_{HS}^2\le\frac23\delta.}
\tag{7}
\]

These strengthen the previous normalized-color estimates, which charged commutators to the entire energy. The right side here is the **excess above the sharp threshold**. This extra factor is essential when multiplying a normalized-color error by the diverging outer radius.

The approximating position tuple in (5) is defined explicitly below. It is not asserted to preserve the original angular tensor with an arbitrarily chosen approximate momentum, to satisfy a classical equation of motion, or to be a quantum channel embedding. The actual original configuration may obey Gauss law; none of the lower estimates discards that physical condition to claim an admissible new trial.

## 1. Derivation of the exact defect identity

The [batch-016 covariance identity](su3-quartic-core-geometry.md) is

\[
V_B=\frac{s^2}{4}-\frac12\sum_iq_i^2+
\frac32\left\|\sum_iq_i C_i\right\|_{HS}^2,
\qquad s=\sum_iq_i.
\tag{8}
\]

For every trace-unit traceless Hermitian 3 by 3 matrix B, Cayley--Hamilton gives Tr B^4=1/2, hence

\[
\|B^2-I_3/3\|_{HS}^2=1/6.
\tag{9}
\]

If B_i and B_1 are orthonormal, polarization gives

\[
\|[B_1,B_i]\|_{HS}^2=6\operatorname{Tr}(B_1^2B_i^2)-1,
\qquad
\|C_i+C_1\|_{HS}^2=\frac13\|[B_1,B_i]\|_{HS}^2.
\tag{10}
\]

Write b=sum_(i>1) q_i C_i. Direct expansion, using (9), yields

\[
\begin{split}
\|q_1C_1+b\|^2-(q_1-r)^2/6
={}&(q_1-r)\sum_{i>1}q_i\|C_i+C_1\|^2\\
&+\|b+rC_1\|^2.
\end{split}
\tag{11}
\]

On q_1>=r the positive-part term in Phi is (q_1-r)^2/4. Substitute (10)--(11) into (8) to obtain (2). No inequality or choice of sign has entered that identity. The condition q_1>=r is what makes the displayed first term nonnegative.

## 2. The existing covariance budget, with every discarded row retained

For clarity, record the exact previously established input and the constants used here. Let

\[
\epsilon=\sqrt{\delta/[(k-1)q_*^2]}\le1/8,
\qquad t_i=q_i+q_{2m+1-i},\quad i=1,\ldots,m.
\]

Equations (13)--(15) of [threshold-minimizer rigidity](su3-threshold-minimizer-rigidity.md) give

\[
\begin{gathered}
t_1\ge q_*/\epsilon^2,\qquad
\frac{q_*}{(1+\epsilon)^2}\le t_i\le\frac{q_*}{(1-\epsilon)^2}\quad(2\le i\le m),\\
q_1\ge\frac{J^2}{4\delta}=\frac{q_*}{2\epsilon^2}\ge32q_*,\qquad
q_i\ge\frac{q_*}{2(1+\epsilon)^2}>\frac{q_*}{3}\quad(2\le i\le m),\\
q_j\le2(1+\epsilon)^2\frac{\delta}{q_*}<3\frac{\delta}{q_*}\quad(m+1\le j\le8).
\end{gathered}
\tag{12}
\]

These estimates include all eight covariance eigenvalues. In particular

\[
 r=\sum_{i>1}q_i\le
 \frac{kq_*}{(1-\epsilon)^2}
 +2(8-m)(1+\epsilon)^2\frac{\delta}{q_*}<5q_*.
\tag{13}
\]

For m=3 the two terms are bounded by 128q_*/49 and 405q_*/2048. For m=4 they are bounded by 192q_*/49 and 81q_*/256. Both sums are below 5q_*. Consequently q_1>2r and r/q_1<5/32.

It is important to justify that the **full** color defect in (2), rather than only a truncated potential, is charged to delta. In the dominant regime,

\[
\Phi(q_1,\ldots,q_8)=\sum_{2\le i<j\le8}q_iq_j.
\]

Thus adding the last two covariance rows when m=3 can only increase Phi. Let Phi_active be its value on the first 2m entries and Phi_pair its value after forming t_i. The scalar merging inequality gives

\[
V_B\ge\Phi(q)\ge\Phi_{\rm active}\ge\Phi_{\rm pair}.
\tag{14}
\]

The exact angular kinetic lower bound is
\(T\ge K=J^2\sum_i t_i^{-1}/2\).
The minor scalar child energy f=J^2 sum_(i>=2) t_i^(-1)/2+Phi_pair is at least e_m J^(4/3). Therefore

\[
\begin{split}
\delta={}&[T-K]+[V_B-\Phi(q)]+[\Phi(q)-\Phi_{\rm active}]\\
&+[\Phi_{\rm active}-\Phi_{\rm pair}]+[f-e_mJ^{4/3}]
+\frac{J^2}{2t_1}.
\end{split}
\tag{15}
\]

Every term on the right is nonnegative, so in particular 0<=V_B-Phi(q)<=delta. Combining (2) with q_1>2r proves (6)--(7). This step pays all original spatial commutator terms; none is lost in a coordinate truncation.

## 3. Excess-controlled repeated-eigenvalue color

For i=2,...,m put eta_i=||[B_1,B_i]|| and S_eta=sum eta_i^2. By (6) and the lower internal radius in (12),

\[
 \boxed{S_\eta\le\frac{12\delta}{q_1q_*}.}
\tag{16}
\]

On the seven-dimensional trace-orthogonal complement of B_1, the commutator-square form has one diagonal zero eigenvalue and two copies of each squared gap of the three eigenvalues of B_1. There are k=2 or3 orthonormal vectors B_2,...,B_m. If d is the smallest eigenvalue gap, the trace min--max inequality gives

\[
 S_\eta\ge(k-1)d^2.
\]

Replace the closest eigenvalue pair by their midpoint and normalize the resulting trace-zero matrix to trace norm one. Its norm before normalization is nonzero. Indeed the smallest eigenvalue gap of a trace-unit traceless 3 by 3 Hermitian matrix is at most 1/sqrt(2). Writing the chosen pair as c+d/2,c-d/2 and the remaining eigenvalue as -2c gives 6c^2+d^2/2=1. The normalized repeated-eigenvalue matrix B_0 satisfies

\[
\|B_1-B_0\|^2=2(1-\sqrt{1-d^2/2})\le d^2.
\]

It is conjugate, up to sign, to diag(1,1,-2)/sqrt(6). Hence

\[
 \boxed{d_0^2:=\|B_1-B_0\|^2
 \le\frac{S_\eta}{k-1}\le\frac{12\delta}{q_1q_*}.}
\tag{17}
\]

Let s_0 be the traceless two-by-two Hermitian block in the repeated-eigenvalue plane. Its orthogonal complement in su(3) consists of the B_0 line and the off-block space. On the latter the commutator-square eigenvalue of B_0 is 3/2. Using ||[A,B]||_HS<=2||A||_HS||B||_HS and B_i perpendicular to B_1 gives

\[
 \boxed{\operatorname{dist}(B_i,\mathfrak s_0)^2
 \le\frac43\eta_i^2+\frac{19}{3}d_0^2.}
\tag{18}
\]

For precision, the off-block norm squared is (2/3)||[B_0,B_i]||^2, bounded by 4 eta_i^2/3+16 d_0^2/3. The component along B_0 has squared norm at most d_0^2. These orthogonal pieces prove (18).

The earlier color rigidity estimate had the total energy in place of delta in (16). That does not suffice to make sqrt(q_1)||B_1-B_0|| tend to zero. Equation (17) does: the full leading position error has squared norm at most 12 delta/q_*.

## 4. An actual full-position approximation

In the spatial covariance eigenbasis define

\[
\widetilde X_1=\sqrt{q_1}B_0,\qquad
\widetilde X_i=\sqrt{q_i}\,\operatorname{pr}_{\mathfrak s_0}B_i\ (2\le i\le m),
\qquad
\widetilde X_i=0\ (i>m).
\tag{19}
\]

Every row is in the same SU(2) plus U(1) block. The tuple need not have its internal projected colors orthonormal. Undo the spatial rotation after making the following norm estimate; both the physical norm and block condition are preserved.

The squared error splits exactly by its rows:

\[
\|X-\widetilde X\|^2
=q_1d_0^2+\sum_{i=2}^m q_i\operatorname{dist}(B_i,\mathfrak s_0)^2+
\sum_{j=m+1}^{8}q_j.
\]

The first term is at most 12 delta/q_*. The last is at most 15 delta/q_* by (12). For the internal term use (18), (6), (13), and (17):

\[
\begin{split}
\sum_{i=2}^m q_i\operatorname{dist}(B_i,\mathfrak s_0)^2
&\le\frac{16\delta}{3q_1}+\frac{19}{3}r d_0^2\\
&\le\left(\frac16+\frac{95}{8}\right)\frac\delta{q_*}.
\end{split}
\]

Their sum is (937/24) delta/q_*<40 delta/q_*, proving (5). This is an **absolute position norm** estimate, not just a small relative angular error. It includes m=3's extra covariance directions as well as m=4's.

Let P_min be the unconstrained least-norm momentum at the actual complete X satisfying XP^t-PX^t=L. The exact orthogonal least-squares decomposition gives T(P)-T(P_min)=||P-P_min||^2/2. Since T(P_min)>=K, (15) also proves

\[
 \boxed{\|P-P_{\min}\|^2\le2\delta.}
\tag{20}
\]

This auxiliary P_min need not satisfy the color Gauss law; (20) is not used to manufacture a gauge-admissible quantum trial. Nor does (20) bound the change of P_min when X is replaced by the approximate tuple (19). Such a stability estimate is separate.

## 5. Separation of scales and the remaining quantum task

The inherited outer estimate and new absolute normal estimate together read

\[
 \sqrt{q_1}\ge\frac{J}{2\sqrt\delta},\qquad
 \|X-\widetilde X\|\le\sqrt{40\delta/q_*}.
\tag{21}
\]

For an excess budget delta=O(J^gamma), gamma<4/3, the first forces outer separation at least a constant times J^(1-gamma/2); the second is at most a constant times J^(gamma/2-1/3). Relative to the internal scale J^(1/3), the normal error tends to zero. It tends to zero in absolute units when gamma<2/3. These are classical budget implications, not an assumption that a quantum energy difference has a specified sign or power.

At fixed J and delta decreasing to zero, (5) finally removes the earlier amplification loophole: the divergent leading row is still approximated with an error tending to zero. The new identity also gives a pointwise positive multiplication term available for a future quantum localization. It does not by itself bound derivatives of an X-dependent color frame, a Berry connection, the full fast-sector reinjection, or a channel-map graph norm. The quantum binding sign remains open.

## Provenance and boundary

The global minimization for all angular ratios, and the equal-angular covariance collapse used in (12), were published by concurrent work before this continuation was committed. Their reports and proofs are preserved unchanged. The additional result here is the exact positive defect (2), the replacement of total-energy commutator control by excess control, and the resulting absolute full-position estimate (5), with the auxiliary kinetic surplus (20).

The proof uses original SU(3) matrix algebra and the explicitly cited classical estimates. It does not depend on a quantum essential-threshold identification, a bound-state existence claim, or an uncomputed moment constant. Necessary internal checks concern the positive decomposition, all eight covariance rows, scale factors and the full-position norm budget. There is no new numerical example, quantum diagonalization, independent audit or formal verification. The original all-rank positive point-spectrum problem remains unresolved.
