# The retained matrix decoration after the scalar period reduction

Research date: 2026-10-29 UTC. The new [complete source relation](source-relation.md) proves that the original conformal selected period is a stress multiple plus a specified integral boundary. This note follows the original mixed exchange data before taking its scalar trace. It supplies exact original current and transport terms that the scalar contraction removes. It does not claim that these terms are nonzero in homology, construct a physical character, or identify a different period with the original selected half-cap.

The source, homological degree, physical grading, original primal and dual lattices, Gram form, and fixed clearing factor remain unchanged. A matrix decoration here is an actual integral endomorphism of an original grade. Fractional physical dual states in the exchange contraction are not inserted as primal currents.

## The decorated collision retains a current functional

Fix an actual state \(a\in S_2\), integers \(r\ge2\), \(k\ge0\), and \(Y\in\operatorname{End}_R(S_k)\). Write \(a^{(r)}=T^{[r-2]}a\), and choose the original frame \(v_i,\eta_i\) of \(S_k\). Define
\[
\begin{aligned}
\Theta^{(r)}_{a,k}(Y)
&=\sum_i Q(a_{1-r}Yv_i,r-1;\eta_i),\\
\mathfrak e^Y_{a;s,k}
&=\sum_i Q(Yv_i,s-1;\eta_i a_{1-s})\quad(2\le s\le k),\\
\kappa_{k,Y}(x)
&=\sum_i\eta_i\bigl((Yv_i)_0x\bigr)
=\operatorname{Tr}_{S_k}(W_0(x)Y),\qquad x\in S_1,
\end{aligned}
\tag{1}
\]
where \(W_0(x)(v)=v_0x\). Every expression is independent of the frame, and \(\kappa_{k,Y}\) belongs to the literal original \(S_1^\vee\).

The actual two-current chain is
\[
\mathcal B_{a;r,k}(Y)
=\sum_i\frac{z_2^{r-1}}{z_1-z_2}\,
a^{(r)}\otimes Yv_i\otimes\eta_i\otimes\mathbf1.
\tag{2}
\]
Substitute this coevaluation into the complete collision formula of [holomorphic-cycle-period.md, equation (10)](https://github.com/TheorySwampland/lin-pei-divisibility/blob/edd7239f8a61783a03d6cfcba003655f43e8bae1/research/lin-pei-divisibility-3/work/holomorphic-cycle-period.md). The identical integral Hasse calculation used in the scalar proof gives the chain equality
\[
\boxed{
\begin{aligned}
d_2\mathcal B_{a;r,k}(Y)
={}&-\Theta^{(r)}_{a,k}(Y)
+\sum_{s=r}^{k}\binom{s-2}{r-2}\mathfrak e^Y_{a;s,k}\\
&+(-1)^rQ(a,0;\kappa_{k,Y})
+(-1)^r(r-1)\operatorname{Tr}(Y)q_a,
\qquad q_a=Q(a,1;\varphi_0).
\end{aligned}}
\tag{3}
\]
The first endpoint sum produces the return sum. The second produces both the current functional and the top row. Terms below the two surviving Hasse indices have zero integral binomial coefficient; terms above them have negative original dual grade. The unit case is included by its literal creation rule.

For \(Y=I\), the original trace lemma proves \(\kappa_{k,I}=0\). It makes no such assertion for a general \(Y\). The full formula is
\[
\boxed{
\kappa_{k,Y}(x)
=\sum_{\ell\ge0}(-1)^{\ell+1}
\operatorname{Tr}_{S_k}\bigl(YT^{[\ell]}x_\ell\bigr).
}
\tag{4}
\]
This is finite on the actual grade. The scalar trace proof moved a positive current mode around an undecorated trace and then used its commutator with \(T\). With \(Y\) present, that movement introduces its actual commutators with the retained modes. Applying the undecorated vanishing lemma to (4) would omit those terms.

## Exact transport between the original grades

To record the obstruction to repeating the scalar descent, let \(J=(J_m)_{m\ge0}\) be specified integral endomorphisms of the original grades. At any fixed grade only finitely many of them occur. No extension of a particular physical decoration is assumed canonical.

Use an original frame \(w_j,\psi_j\) of \(S_m\) and set
\[
\mathfrak e^J_{a;r,m}
=\sum_j Q(w_j,r-1;\psi_jJ_m a_{1-r}),\qquad m\ge r.
\tag{5}
\]
This equals \(\mathfrak e^{J_m}_{a;r,m}\) in (1), by literal coevaluation. Define the actual transport defect
\[
\boxed{
\mathcal C_{a;r,k}(J)
=J_{k+r}a_{1-r}-a_{1-r}J_k:
S_k\longrightarrow S_{k+r}.
}
\tag{6}
\]
For any integral map \(C:S_k\to S_{k+r}\), its source cycle is
\[
\mathcal Q_{r,k}(C)
=\sum_i Q(Cv_i,r-1;\eta_i).
\tag{7}
\]
It has total physical degree zero, is frame-independent, and uses no physical inverse Gram matrix.

Rectangular coevaluation gives the exact chain equality
\[
\mathfrak e^J_{a;r,k+r}
=\Theta^{(r)}_{a,k}(J_k)
+\mathcal Q_{r,k}\bigl(\mathcal C_{a;r,k}(J)\bigr).
\tag{8}
\]
Combining (3) and (8) proves
\[
\boxed{
\begin{aligned}
\mathfrak e^J_{a;r,k+r}
={}&\sum_{s=r}^{k}\binom{s-2}{r-2}\mathfrak e^J_{a;s,k}
+(-1)^r\operatorname{Tr}(J_k)(r-1)q_a\\
&+(-1)^rQ(a,0;\kappa_{k,J_k})
+\mathcal Q_{r,k}\bigl(\mathcal C_{a;r,k}(J)\bigr)
-d_2\mathcal B_{a;r,k}(J_k).
\end{aligned}}
\tag{9}
\]
Thus the previous strict grade descent has two explicit additional source terms. It is not valid to set either term to zero just because \(J_k\) is an original matrix or has trace zero. Both are ordinary original one-cycles, and (9) preserves the homological degree of the entire calculation.

For \(J_m=cI\) with a single \(c\in R\), (6) and the current functional vanish. Equation (9) becomes exactly \(c\) times the scalar source recurrence. Conversely, a family commuting with every original state mode is necessarily scalar: \(J_0\mathbf1=c\mathbf1\), and
\[
J(v)=J(v_{-1}\mathbf1)=v_{-1}J(\mathbf1)=cv.
\tag{10}
\]
Consequently a nontrivial global matrix decoration cannot be made equivariant for all original modes while simply discarding its transport terms. A construction using the physical mixed exchange must provide the actual terms of its equivariance defect and their coherence.

## Evaluation on the fixed genuine extension

If a genuine character \(\chi\) is independently supplied, retain its actual vacuum defects \(X_r(v)=v_{r-1}e\) and \(t_a=a_0e\). Then the two new terms in (9) have the computed interpretations
\[
\begin{aligned}
\chi\bigl(Q(a,0;\kappa_{k,J_k})\bigr)
&=\kappa_{k,J_k}(t_a),\\
\chi\bigl(\mathcal Q_{r,k}(\mathcal C_{a;r,k}(J))\bigr)
&=\operatorname{Tr}_{S_k}
\bigl(X_r\mathcal C_{a;r,k}(J)\bigr).
\end{aligned}
\tag{11}
\]
These are evaluations of specified source cycles. They are not definitions chosen to yield the physical half-cap. In the conformal case \(t_a=t_1\), while physical grading removes only the \(q_\omega\) term. If \(S_1=0\), the first term is zero by its actual grade, but the transport term remains to be computed. No current-free assumption is used in (1)–(11).

The original second-order Gram test still applies to any nonconformal top row \(q_a\) used in a new candidate. Passing it does not set the two expressions (11) to zero or produce their endpoint lift. Conversely, no higher endpoint argument is required to conclude that the undecorated conformal \(W_n\) has zero physical character value.

## The conformal current term is itself a translation transport

For \(k\ge1\), define the original constant-kernel two-chain
\[
\mathcal A_{k,J}
=\sum_i\omega\otimes J_kv_i\otimes\eta_i\otimes\mathbf1,
\qquad
\mathcal C_{T,k}(J)=J_kT-TJ_{k-1}:
S_{k-1}\longrightarrow S_k.
\tag{11a}
\]
The full five-residue differential, before the Hasse quotient, is
\[
\begin{aligned}
d_2\mathcal A_{k,J}
={}&\sum_i Q(J_kv_i,0;\eta_iT)
-Q(\omega,0;\kappa_{k,J_k})\\
&-\sum_iQ(TJ_kv_i,0;\eta_i).
\end{aligned}
\tag{11b}
\]
The final collision sum is zero by the original \(Q(Tv,0)=0\) Hasse relation. The two finite-zero endpoint actions vanish by creation; both infinity terms are displayed. Rectangular coevaluation identifies the first sum with \(\mathcal Q_{1,k-1}(J_kT)\), using (7) also at \(r=1\). The same literal Hasse relation gives \(\mathcal Q_{1,k-1}(TJ_{k-1})=0\). Therefore
\[
\boxed{
Q(\omega,0;\kappa_{k,J_k})
=\mathcal Q_{1,k-1}(\mathcal C_{T,k}(J))
-d_2\mathcal A_{k,J}.
}
\tag{11c}
\]
This is a direct original-source equality, not an equality inferred from a particular character. At \(k=0\), the current functional is already zero because \(\mathbf1_0=0\).

The corresponding fixed-extension check is equally concrete. First-order vacuum covariance gives \(W_0(t_1)=TX_1\), while state Hasse covariance gives \(X_1T=0\). Hence
\[
\boxed{
\kappa_{k,J_k}(t_1)
=\operatorname{Tr}_{S_{k-1}}
\bigl(X_1(J_kT-TJ_{k-1})\bigr).
}
\tag{11d}
\]
In particular this evaluated contact is zero when the actual decoration commutes with translation across these two grades. For \(k=1\), it is zero for every decoration because \(T:S_0\to S_1\) is zero. A generic current \(x\in S_1\) cannot be substituted for the extension's actual \(t_1\) when testing this conclusion.

Thus, for the conformal selected input, both additional terms of (9) have exact original transport-cycle representatives: one for \(T\), and one for \(L_{-r}\). These are the contact terms that must be computed in a degree-preserving mixed incoming construction before scalar contraction. Their homology classes or physical values have not been prescribed.

## The actual creator kernel does not remove these data

In the full incoming construction, \(P=S_n\) and an actual integral creator-kernel decoration satisfies
\[
Y\in\operatorname{End}_R(P),\qquad
\Phi Y=0,\qquad\operatorname{Tr}Y=0.
\tag{12}
\]
The first condition says \(\operatorname{Tr}(Y a_1)=0\) for every original \(a\in S_2\). In particular, since \((Tx)_1=-x_0\), it kills the \(\ell=0\) term of (4). The full remaining current is therefore
\[
\boxed{
\kappa_{n,Y}(x)
=\sum_{\ell\ge1}(-1)^{\ell+1}
\operatorname{Tr}_{P}(YT^{[\ell]}x_\ell),
\qquad x\in S_1.
}
\tag{13}
\]
The original kernel condition supplies no identity setting the displayed sum or the transport maps (6) to zero. No nonzero value is asserted either; they are now specified original matrix calculations.

The physical exchange keeps different information:
\[
\mathsf K(Y)=\sum_b\rho(e_b)Y\rho(e^b),\qquad
\mathsf c(X,Y)=\operatorname{Tr}_P(X\mathsf K(Y)),
\tag{14}
\]
with the original weight-two physical duals \(e^b\). Formula (14) is the complete contraction in [full-exchange-cap-defect.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/edd7239f8a61783a03d6cfcba003655f43e8bae1/research/lin-pei-divisibility-3/work/full-exchange-cap-defect.md), equations (4)–(6). Neither (11) nor (13) is identified with (14) merely by notation. Such an identification would require an actual degree-preserving incoming map and all its collision and endpoint terms.

The existing sharp cap requirements also remain:
\[
\mathsf A_Y^{\mathrm{full}}
=Y-\mathsf K(Y)+\mathsf d_n(Y)I\in2\operatorname{End}_R(P),
\qquad
\operatorname{Tr}(Y\mathsf A_Y^{\mathrm{full}})\in4R.
\tag{15}
\]
For the actual physically skew kernel, the known equality \(\mathsf d_n(Y)=0\) concerns its lower vacuum cap. It does not establish \(\kappa_{n,Y}=0\), remove the current source, or solve (15). The complete selected creator still has its independent condition
\[
\operatorname{Tr}_{S_{2,K}}(\Phi\rho)-3B(\tau,\tau)\in4R.
\tag{16}
\]
The original Gram and the fixed factor four in these equations have not been changed.

There is a further exact test on a genuinely primal wedge decoration. If \(u,v\in S_k\) and
\[
Y_{u,v}(w)=uB(v,w)-vB(u,w),
\]
then this is an integral physically skew map whenever the displayed original form is integral on the seed. For the actual \(t_1\), equations (11c)–(11d) and the original adjunction give
\[
\boxed{
\kappa_{k,Y_{u,v}}(t_1)
=\chi\bigl(
Q(u,0;\beta(L_1v))-Q(v,0;\beta(L_1u))
\bigr).
}
\tag{17}
\]
Indeed the two scalar terms are \(B(v,TX_1u)-B(u,TX_1v)\), and \(T^\star=L_1\). If both actual primal states are quasiprimary, this current evaluation is zero. Equation (17) does not make a quasiprimary assumption in the general decorated calculation. Nor does it imply that every integral skew matrix is an integral sum of these particular wedges: such a decomposition can introduce the original Gram denominators. The actual incoming dual conductor must be checked before applying this special reduction to its matrix decoration.

## The next source calculation

The scalar-selected character construction is now tested against the explicit original primitive in [source-relation.md](source-relation.md), not an unknown higher endpoint obstruction. The remaining mixed incoming work must retain its actual matrix decorations, calculate (13) and the transport maps (6) from the original modes, and prove their compatibility with the full exchange cap (14)–(16). Any proposed scalar contraction must then be checked again against that primitive.

Equations (3) and (9) constitute the concrete change of route: the actual current and transport terms are retained before taking a scalar contraction. They do not redefine \(W_n\), relocate the marked value to another homological degree, or turn the known nonzero secondary cap into an ordinary character by assignment. No such physical comparison has been constructed, and no universal integrality of \(\mathcal T_2=nD^2/12\) or Lin–Pei divisibility follows from this note.
