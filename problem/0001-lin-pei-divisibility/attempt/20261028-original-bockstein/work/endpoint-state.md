# The actual second endpoint state and its residual class

**Second-batch update (2026-10-29 UTC).** The direct original collision proof in [source-relation.md](source-relation.md) now shows that every physically graded character kills the fixed conformal \(W_n\), without any endpoint lift. The state-lifting results below remain conditional statements about a fixed extension; constructing them is no longer a prerequisite for this scalar selected vanishing. The physical half-cap comparison is still unconstructed.

Research date: 2026-10-28. This note advances the original Hasse endpoint problem after a genuine character has been supplied. It constructs a reference second state and identifies an exact, coefficient-lattice obstruction to correcting it. It does not construct the missing physical character.

The fixed source is the complete original sphere complex, with its unit, both creators, all residue and Hasse rows, physical grading, original Gram form and original duals. The coefficient module in this note is the requested \(M=K/R\). The actual extension and the full-mode reconstruction are the ones in [selected-endpoint-integration.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/edd7239f8a61783a03d6cfcba003655f43e8bae1/research/lin-pei-divisibility-3/work/selected-endpoint-integration.md), equations (1), (4)–(8). The original Gram calculation is [selected-endpoint-gram-distribution.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/edd7239f8a61783a03d6cfcba003655f43e8bae1/research/lin-pei-divisibility-3/work/selected-endpoint-gram-distribution.md). These source inputs are retained with their stated hypotheses.

## The fixed genuine character

Suppose \(\chi:H_1(C)\to K/R\) is a genuine character of the original sphere source, with the actually proved physical stress condition \(\chi(q_\omega)=0\). Let
\[
0\longrightarrow N=S\otimes_R(K/R)\longrightarrow E_\chi
\longrightarrow S\longrightarrow0
\]
be its creation-normalized extension, and let \(e\) be its vacuum lift. Put
\[
s(v)=v_{-1}e,\qquad
X_r(a)=a_{r-1}e,\qquad
t_1=L_{-1}e\in N_1.
\tag{1}
\]
Here \(s\) denotes the normalized section. For a weight-two state, write \(s_2(a)=a_1e\in K/R\); this separate notation avoids confusing the section with its scalar top functional.

The first endpoint operator is already \(D_1=L_{-1}\) on the conformal module. Its complete vacuum covariance is
\[
T X_{m+1}(a)=-mX_m(a)+a_m t_1,\qquad m\ge0.
\tag{2}
\]
When a zero binomial or zero integer multiplies an out-of-range \(X\), that term is absent; no undefined vacuum defect is introduced.

## A reference state with the actual additive relation

Choose a rational lift \(u\in S_{1,K}\) of \(t_1\in S_{1,K}/S_1\). This lift exists because each original grade is free. Set
\[
\boxed{t_2^0=\frac12Tu\pmod{S_2}.}
\tag{3}
\]
It is a state in the same physical grade two of \(N\), and it satisfies
\[
2t_2^0=Tt_1,\qquad L_1t_2^0=t_1,\qquad L_2t_2^0=0.
\tag{4}
\]
Indeed \(L_1u=0\), \(L_0u=u\), and \([L_1,T]=2L_0\), \([L_2,T]=3L_1\) on the original weight-one lattice after extension to \(K\).

The division in (3) takes place in an actual rational lift before passing to the already specified coefficient module \(K/R\). It neither cancels two in an equation between torsion states nor replaces the original arithmetic quantity by its double. It does not change the primal lattice, any dual conductor, or the fixed clearing coefficient \(\alpha\).

Every possible state satisfying the same additive equation has the unique form
\[
\boxed{t_2=t_2^0+z,\qquad z\in Z_2:=N_2[2]
\cong S_2/2S_2.}
\tag{5}
\]
The last isomorphism sends the class of \(v\) to \(v/2+S_2\); it remains valid over a ramified dyadic DVR. Thus the remaining correction state is killed by two even when the original character has larger conductor.

## The full original-mode residual

For every homogeneous original state \(a\in S_h\) and every integer \(m\ge0\), define
\[
\boxed{
\begin{aligned}
\mathcal R_2(a,m)={}&T^{[2]}X_{m+1}(a)
-\binom m2X_{m-1}(a)\\
&+m a_{m-1}t_1-a_m t_2^0.
\end{aligned}}
\tag{6}
\]
All terms have the original physical grade \(h+1-m\). The source has not been restricted to quasiprimary or conformal states.

Every residual in (6) is killed by two. To see this directly, apply \(T\) to (2), use it once more on \(X_m\), and retain the full commutator \(T a_m=a_mT-ma_{m-1}\). The exact result is
\[
T^2X_{m+1}(a)
=m(m-1)X_{m-1}(a)-2m a_{m-1}t_1+a_mTt_1.
\tag{7}
\]
Since \(2T^{[2]}=T^2\) on the original seed and \(2t_2^0=Tt_1\), substituting (7) gives
\[
\boxed{2\mathcal R_2(a,m)=0.}
\tag{8}
\]
This is an annihilation identity, not permission to set \(\mathcal R_2\) to zero.

Let \(\mathscr I\) index homogeneous basis states of every original grade and the modes \(0\le m\le h+1\). Define the actual mode map
\[
\mathcal A_2:Z_2\longrightarrow
\prod_{(a,m)\in\mathscr I}N_{h+1-m}[2],
\qquad z\longmapsto(a_mz)_{(a,m)}.
\tag{9}
\]
Every matrix in (9) is an original seed-mode matrix. No inverse physical Gram matrix or substitute self-dual lattice appears.

**Second endpoint criterion.** The fixed genuine extension admits an actual second endpoint distribution, with its original restrictions and full mode covariance, if and only if
\[
\boxed{[\mathcal R_2]=0\quad\text{in }\operatorname{coker}\mathcal A_2.}
\tag{10}
\]
If a solution \(z\) is supplied, its actual operator is
\[
\boxed{
D_2|_N=T^{[2]},\qquad
D_2s(v)=s(T^{[2]}v)+v_{-2}t_1+v_{-1}(t_2^0+z).
}
\tag{11}
\]

Necessity is precisely the order-two coefficient of the original vacuum covariance equation. For sufficiency, (9)–(10) say that the complete vacuum equation holds for every original state and mode. The full integral iterate identity in the cited reconstruction extends it to all of \(E_\chi\), including negative modes. Equation (5) gives \(D_1^2=2D_2\) on the vacuum; the same full reconstruction and the original additive law on \(N\) give it on the entire extension. Thus (11) supplies the order-two endpoint action. Checking only a few scalar rows would not justify this argument.

The obstruction class is independent of the rational lift. If \(u\) is changed to \(u+v\), \(v\in S_1\), the reference state changes by \(Tv/2\in Z_2\), and
\[
\mathcal R_2\longmapsto\mathcal R_2-\mathcal A_2(Tv/2).
\tag{12}
\]
The class in (10) is therefore a datum of the fixed character and original state lattice.

The unknown \(Z_2\) is a finite-length module. Consequently all original rows can be enforced by some finite subpacket: a family of nonempty finite intersections of their affine solution sets stabilizes by descending chain condition. This statement gives no universal state-height or mode cutoff. It cannot be used to omit an unexamined original relation. In particular, no numerical all-VOA matrix \(\mathcal A_2\) has been produced here.

## The Gram row is an immutable scalar component

For \(a\in S_2\), retain the positive-coordinate contact in the original adjoint:
\[
a_2t_1=B(L_1a,t_1),\qquad
a_3x=B(a,x)+B(L_1a,L_1x),\quad x\in N_2.
\tag{13}
\]
The original current identity is \(B(L_1a,t_1)=2s_2(a)\). When the original Gram map \(\beta_2\) is even, the lattice functional
\[
\lambda_a(v)=\frac12B(a,Tv)=\frac12B(L_1a,v),\qquad v\in S_1,
\tag{14}
\]
is integral. Its construction divides the original matrix before tensoring, rather than a torsion value.

Define actual original cycles
\[
\boxed{\Gamma_a=Q(a,1;\varphi_0)-Q(\omega,0;\lambda_a).}
\tag{15}
\]
Applying the full current identity to the universal coefficient-\(H\) extension proves
\[
\boxed{2\Gamma_a=0\quad\text{in the original }H,\qquad
\Gamma_\omega=q_\omega.}
\tag{16}
\]
No new relation is added to the original source to obtain (16).

The scalar row of (6) is exactly
\[
\boxed{\mathcal R_2(a,3)=s_2(a)-\lambda_a(t_1)=\chi(\Gamma_a).}
\tag{17}
\]
Indeed the first term in (6) is zero by grade, the next two give \(-3s_2(a)+3a_2t_1=3s_2(a)\), and (3), (4), (13) give
\(a_3t_2^0=\lambda_a(t_1)+2s_2(a)\).

Moreover every allowed correction \(z\in Z_2\) has
\[
a_3z=B(a+TL_1a,z)=0,
\tag{18}
\]
because \(a+TL_1a\in S_2\), the original Gram matrix is even, and \(2z=0\). Therefore the scalar component (17) cannot be changed by any correction in (5). This proves the source-level Gram obstruction before attempting higher endpoint orders.

For the supplied \(4R\) Gram, \(\lambda_a\in2S_1^\vee\). If the entire character is killed by two, (17) forces every \(s_2(a)\) to vanish. If \(t_1=0\), the same vanishing is necessary for every coefficient conductor. An injective enlargement of coefficients preserves a nonzero \(\chi(\Gamma_a)\), so cannot fix this failure.

The required selected value has order two on the hard branch. That fact does not imply that the entire character is killed by two; the original conductor test is recorded separately in [source-bockstein.md](source-bockstein.md).

## The remaining weight-two state rows are concrete

The scalar Gram test is only one projection of (10). For the same rational lift \(u\) and \(a\in S_2\), the complete lower-mode residual is
\[
\boxed{
\begin{aligned}
\mathcal R_2(a,0)&=\frac12T(u_0a)\pmod{S_3},\\
\mathcal R_2(a,1)&=-\frac12u_0a\pmod{S_2},\\
\mathcal R_2(a,2)&=0,\\
\mathcal R_2(a,3)&=\chi(\Gamma_a).
\end{aligned}}
\tag{19}
\]
For \(m\ge4\), the residual is zero by its literal output grade.

To verify (19), use \(a_0e=a_1t_1\) and the original integral skew-symmetry identity for the rational weight-one lift:
\[
a_0u-Ta_1u=-u_0a.
\tag{20}
\]
In (20), the possible \(u_2a\) term is a scalar vacuum and its translate is zero; no other endpoint is deleted. For mode one, (6) becomes
\(a_0t_1-a_1(Tu/2)=(a_0u-Ta_1u)/2\).
For mode zero it is \(T(Ta_1u-a_0u)/2\). For mode two, \(a_2Tu/2=a_1u\), because \(a_2u\) is scalar and its translate is zero. These are the first three rows of (19); the fourth was proved above.

Thus passing the scalar Gram test still leaves the actual equations
\[
a_1z=-u_0a/2,\qquad
a_0z=T(u_0a)/2,\qquad a_2z=0
\tag{21}
\]
for every original weight-two state, together with every higher-state row in (9). Equation (8) also shows that \(u_0a\in S_2\) for these weight-two states; its half can still be a nonzero class. The obstruction therefore retains a genuine integral current-action parity question, rather than replacing it by a scalar cap.

If the original integral seed has \(S_1=0\) and is strongly generated in weight two, the source reduction in [finite-sphere-period-saturation.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/edd7239f8a61783a03d6cfcba003655f43e8bae1/research/lin-pei-divisibility-3/work/finite-sphere-period-saturation.md), equation (30), makes the weight-two top rows generate all of \(H\). Then (17) forces any physically graded character admitting \(D_2\) to be zero on all of \(H\). This is conditional on actual integral strong generation, not rational generation or a universal assertion about the target VOA class.

## A reference vacuum sequence for the higher stage

The same rational lift provides a useful additive reference sequence in the existing coefficient module:
\[
t_j^0=\frac1jT^{[j-1]}u\pmod{S_j},\qquad j\ge1.
\tag{22}
\]
It satisfies all vacuum additive equations
\[
T^{[i]}t_j^0=\binom{i+j}{i}t_{i+j}^0,
\tag{23}
\]
by the rational integer identity
\(j^{-1}\binom{i+j-1}{i}=(i+j)^{-1}\binom{i+j}{i}\).
It also has the physical Virasoro values
\(L_mt_j^0=T^{[j-m-1]}t_1\) for \(m\ge0\), using the original weight-one primary identity, with negative divided index interpreted as zero.

These facts do not establish full-state covariance. The actual residual of the order-\(j\) vacuum equation must still be computed using the fixed \(X_r\), and simultaneous corrections must preserve (23). Formula (22) is a reference for that computation, not an integrated action on \(E_\chi\). The coefficient divisions in it are not changes to the original source or to its fixed arithmetic clearing.

The new finite endpoint theorem in [endpoint-window.md](endpoint-window.md) shows that only finitely many of these stages are needed for the selected window: on the dyadic branch a genuine complete lift through \(2^{\lfloor\log_2(n-2)\rfloor}\), for \(n\ge4\), already annihilates the unscaled \(W_n\). The present note makes the first unresolved stage an exact original-state correction problem. Neither it nor the shorter endpoint window supplies the still-missing physical \(c_{\mathrm{phys}}\), rational primitive \(f\), or their required selected evaluation.
