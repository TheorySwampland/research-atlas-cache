# Canonical zero-mode transport on the original sphere source

Research date: 2026-10-29 UTC. All states in this note are actual primal states in the original integral seed. Work at the original dyadic DVR \(R\), so three is a unit. No division by two, new clearing factor, perfect-Gram replacement, change of physical degree, or deletion of an incoming correction is used.

The main bounded result is concrete. A single canonical decoration \(J=a_1\), \(a\in S_2\), leaves only the stress top class in a conformal return. A product \(J=a_1b_1\), with \(a,b\in S_2\), leaves the stress class and an explicitly computed original translation cycle \(Q(\omega,0;\eta)\). All reductions have finite original two-current primitives. The translation functional is retained, not declared zero. This does not cover an arbitrary matrix decoration or authorize insertion of fractional physical duals as primal fields.

## Original cycle notation

Retain the complete source \(C^{\mathrm{sp}}_\bullet(S;S^\vee,S)\), its actual unit, original Hasse quotient, five-residue differential, and physical grading. For a homogeneous positive-weight state \(v\), write
\[
q_v=Q(v,\operatorname{wt}v-1;\varphi_0),\qquad
L(\eta)=Q(\omega,0;\eta),\quad \eta\in S_1^\vee .
\tag{1}
\]
The second expression is an actual translation-defect cycle, distinct from the stress \(q_\omega\).

For an integral map \(F:S_k\to S_{k+r}\), put
\[
\mathcal Q_{r,k}(F)
=\sum_iQ(Fv_i,r-1;\varphi_i),
\tag{2}
\]
using the full original coevaluation of \(S_k\). Both \(r=1\) and \(r\ge2\) are used below. All negative grade spaces and their duals are zero.

Every equality marked \(\equiv\) below means equality modulo a **specified finite original \(d_2\)-boundary**. It never means that a retained translation cycle has been quotiented out. The boundary recipes are given explicitly.

The basic complete collision row is equation (1) of [source-relation.md](source-relation.md). Polynomial kernels also give the full commutator rows; all endpoint terms are kept until their original grade, creation rule, or proved current trace makes them zero.

## The scalar weight-one coefficient

For a sequence \(t=(t_k)_{k\ge0}\) with entries in \(R\), define the following \(R\)-linear, integer-coefficient recursion:
\[
\begin{aligned}
C_{r,m}[t]&=0 &&(m<r),\\
C_{r,m}[t]
&=(-1)^{r-1}t_{m-r}
+\sum_{s=r}^{m-r}\binom{s-1}{r-1}C_{s,m-r}[t]
&& (m\ge r,\ r\ge1).
\end{aligned}
\tag{3}
\]
Every term on the right has smaller physical grade. For the original rank sequence write \(d_k=\operatorname{rank}S_k\).

For \(x\in S_1\), the actual return
\[
f_{x;r,m}
=\sum_iQ(w_i,r-1;\psi_i x_{-r})
\tag{4}
\]
satisfies
\[
\boxed{f_{x;r,m}\equiv C_{r,m}[d]q_x.}
\tag{5}
\]
Here the frame is the original frame of \(S_m\). To prove (5), apply the complete diagonal-pole collision to \(T^{[r-1]}x\) and the full grade-\(k\) coevaluation, with kernel \(z_2^{r-1}/(z_1-z_2)\). Its first endpoint sum is
\[
\sum_{s=r}^{k}\binom{s-1}{r-1}f_{x;s,k};
\]
its only surviving second-endpoint term is \((-1)^{r-1}d_kq_x\). The Hasse base is \(x_{-r}\mathbf1=T^{[r-1]}x\). This gives (3), together with a finite primitive by the same descending-grade recursion as in source-relation.

The corresponding weight-two coefficients \(b_{r,m}[t]\), defined by the recursion in source-relation with ranks replaced by \(t\), satisfy
\[
\boxed{b_{r,m}[t]=-(r-1)C_{r,m}[t]\qquad(r\ge2).}
\tag{6}
\]
The proof is integral induction using
\[
(r-1)\binom{s-1}{r-1}
=(s-1)\binom{s-2}{r-2}.
\]
Thus no division by \(r-1\) is involved.

For later translation rows define the literal original functional
\[
\epsilon_v=\varphi_0\circ v_{\operatorname{wt}v}\in S_1^\vee .
\tag{7}
\]
The original translation residue applied to a current gives
\[
\boxed{q_x\equiv L(\epsilon_x),\qquad x\in S_1.}
\tag{8}
\]
Its two-chain is \(z_2\,\omega\otimes x\otimes\varphi_0\otimes\mathbf1\). The other endpoint vanishes by its actual grade.

For \(a\in S_2\), the full row with kernel \(z_1^2\), insertions \(\omega,a\), and vacuum dual gives
\[
d_2(z_1^2\omega\otimes a\otimes\varphi_0\otimes\mathbf1)
=-2q_a-q_{L_1a}.
\tag{9}
\]
The first endpoint acts through \(L_1S_1=0\), the other through a negative original dual grade, and the collision is
\((Ta)_2+4a_1+(L_1a)_0=2a_1+(L_1a)_0\).
Consequently
\[
\boxed{2q_a\equiv-L(\epsilon_{L_1a}).}
\tag{10}
\]
The factor two remains on its original side; it is never canceled.

## An actual zero-mode derivation primitive

For \(a\in S_2\), define
\[
\Pi_{a,k}
=\mathcal Q_{1,k}(a_0),\qquad
\mathcal A_{a,k}
=\sum_i a\otimes v_i\otimes\varphi_i\otimes\mathbf1
\quad(k\ge1).
\tag{11}
\]
The complete constant-kernel row gives
\[
d_2\mathcal A_{a,k}
=\Pi_{a,k-1}-\Pi_{a,k}
-Q(a,0;\kappa_k),
\tag{12}
\]
where \(\kappa_k(x)=\operatorname{Tr}_{S_k}(v\mapsto v_0x)\).
The original full current-trace lemma proves \(\kappa_k=0\). Since \(\Pi_{a,0}=0\) by creation,
\[
\boxed{\Pi_{a,k}=-d_2\sum_{j=1}^{k}\mathcal A_{a,j}.}
\tag{13}
\]
This primitive will be used for actual translation commutators, not as an assertion that every decorated current trace vanishes.

## One canonical conformal decoration collapses to stress

Let \(J_m=a_1|_{S_m}\), and write \(t_a(k)=\operatorname{Tr}_{S_k}(a_1)\). The two actual transport identities are
\[
[a_1,T]=a_0,\qquad
[a_1,L_{-r}]
=r a_{1-r}-\binom r2(L_1a)_{-r}.
\tag{14}
\]
They retain the nonquasiprimary \(L_1a\) term.

The conformal current contact in [decorated-period.md](decorated-period.md), equation (11c), is
\[
L(\kappa_{k,a_1})
\equiv \mathcal Q_{1,k-1}(a_0)=\Pi_{a,k-1}.
\]
It is therefore a specified boundary by (13).

The second transport cycle in (14) reduces using (5)–(6) to
\[
\begin{aligned}
&r\,b_{r,k+r}[d]q_a
-\binom r2 C_{r,k+r}[d]q_{L_1a}\\
&\hspace{1cm}
=-\binom r2 C_{r,k+r}[d](2q_a+q_{L_1a}),
\end{aligned}
\tag{15}
\]
which is the actual boundary (9) with its original integer coefficient.

Consequently the entire canonical single-decoration recurrence has only its stress term:
\[
\boxed{
e^{a_1}_{\omega;r,m}
\equiv -(r-1)C_{r,m}[t_a]\,q_\omega.
}
\tag{16}
\]
The notation is the actual global decorated return in decorated-period, equation (5), with the original matrix \(a_1\) on grade \(m\). Its finite primitive is obtained by substituting (13), the scalar primitives (5)–(6), and (9) into the exact decorated recurrence. Every step lowers the original coevaluation grade.

Thus a genuinely physically graded character evaluates every such return to zero. This conclusion uses neither quasiprimary \(a\), \(S_1=0\), nor any endpoint distribution lift.

## The single-decoration current functional is computable

For an arbitrary original current \(x\in S_1\), the actual functional
\(\kappa_{k,a_1}(x)=\operatorname{Tr}_{S_k}(W_0(x)a_1)\)
need not be zero. Its exact series is
\[
\boxed{
\sum_{k\ge0}\kappa_{k,a_1}(x)q^k
=-(1-q)\sum_{k\ge0}\operatorname{Tr}_{S_k}(a_1x_0)q^k.
}
\tag{17}
\]
This statement retains the functional itself, whereas (16) used a boundary after inserting it in the specific conformal cycle.

For completeness put
\(F_\ell=\operatorname{Tr}_S(a_1T^{[\ell]}x_\ell q^{L_0})\).
Moving the positive current mode around the complete trace gives
\[
(1-q^\ell)F_\ell
=q^\ell\sum_{j<\ell}\binom{\ell}{j}F_j.
\tag{18}
\]
The additional commutator is
\([x_\ell,a_1]=(x_0a)_{\ell+1}+\ell(x_1a)_\ell\).
Its first trace vanishes because
\(\operatorname{Tr}o(x_0a)=\operatorname{Tr}[x_0,a_1]=0\)
and the full divided-translation trace recurrence applies; its second vanishes by the original current trace lemma. The possible scalar \(x_2a\) term is zero by its literal unit mode. Thus
\(F_\ell=(q/(1-q))^\ell F_0\), and full skew symmetry proves (17).

If \(L_1a=0\), the original adjoint gives \(a_1^\star=a_1\), \(x_0^\star=-x_0\), and hence \(2\operatorname{Tr}(a_1x_0)=0\) in the torsion-free ring \(R\). The actual scalar trace is then zero, so \(\kappa_{k,a_1}=0\) as a functional. This argument is in the original torsion-free scalar ring and does not divide a torsion-valued physical character.

## A composite weight-three contact has an original primitive

The two-decoration calculation produces the particular weight-three state
\[
u=a_0c,\qquad a,c\in S_2,
\tag{19}
\]
not an arbitrary new weight-three source.

Let
\[
K_k(y)=\operatorname{Tr}_{S_k}(v\mapsto v_1y),
\qquad y\in S_2.
\]
Full skew symmetry and the integral divided-translation trace recurrence give
\[
\sum_kK_k(y)q^k=(1-q)^2\operatorname{Tr}_S(y_1q^{L_0}).
\tag{20}
\]
For \(z\in S_1\), original skew symmetry says
\(a_0z=T(a_1z)-z_0a\).
The possible higher term is a translate of a scalar vacuum and is literally zero. Therefore
\[
\operatorname{Tr}(a_0z)_1
=-\operatorname{Tr}(a_1z)_0-\operatorname{Tr}[z_0,a_1]=0
\]
on every grade, and (20) proves
\[
\boxed{K_k a_0=0,\qquad K_k c_0=0.}
\tag{21}
\]
The complete constant-kernel boundary now gives
\[
\boxed{
Q(a_0c,0;K_k)
=-d_2(a\otimes c\otimes K_k\otimes\mathbf1).
}
\tag{22}
\]
Both endpoint functionals in this row are the zeros proved in (21).

For \(r\ge3\), the scalar reverse period
\[
U_{u;r,k}=\mathcal Q_{r,k}(u_{2-r})
\]
is obtained from the collision of \(T^{[r-3]}u\) with the full grade-\(k\) coevaluation. Its three possible positive-mode contacts are the original \(K_k\) row (22), the current \(\kappa_k=0\) row, and its top row. Thus
\[
\boxed{
U_{u;r,k}
\equiv\binom{r-1}{2}C_{r,k+r}[d]\,q_u
\quad(r\ge3).
}
\tag{23}
\]
The finite primitive again descends in grade; its additional correction is exactly (22), with the original Hasse coefficient. The coefficient identity follows from
\[
\binom{r-1}{2}\binom{s-1}{r-1}
=\binom{s-1}{2}\binom{s-3}{r-3}.
\]

The lower-mode cases needed for transport have separate actual primitives. Put
\[
U_{u;2,k}=\mathcal Q_{2,k}(u_0),\qquad
U_{u;1,k}=\mathcal Q_{1,k}(u_1).
\]
The polynomial \(z_2\) row with insertions \(u,v_i\) gives
\[
d_2\sum_i z_2u\otimes v_i\otimes\varphi_i\otimes\mathbf1
=U_{u;2,k-2}-U_{u;2,k}-Q(u,0;K_k).
\tag{24}
\]
Equation (22) and induction make every \(U_{u;2,k}\) a finite boundary. Next the polynomial \(z_1\) row gives
\[
d_2\sum_i z_1u\otimes v_i\otimes\varphi_i\otimes\mathbf1
=U_{u;1,k-1}-U_{u;1,k}-U_{u;2,k},
\tag{25}
\]
since its other endpoint is \(Q(u,1;\kappa_k)=0\). Thus every \(U_{u;1,k}\) is a finite boundary as well. The base cases are the actual creation zeros.

Finally, the polynomial \(z_1z_2\) row with insertions \(a,c\) and vacuum dual has
\[
d_2(z_1z_2a\otimes c\otimes\varphi_0\otimes\mathbf1)
=-q_{a_0c}-q_{a_1c}.
\tag{26}
\]
The positive zero-mode endpoints kill the vacuum. The original translation row at mode two of \(u=a_0c\) gives
\[
3q_u\equiv L(\epsilon_u).
\tag{27}
\]
Its primitive is the actual \(z_2^3\omega\otimes u\otimes\varphi_0\otimes\mathbf1\) row. Hence, at this dyadic place only,
\[
\boxed{q_{a_1c}\equiv-\tfrac13L(\epsilon_{a_0c}).}
\tag{28}
\]
Only the local unit three has been inverted. The source was not multiplied by it.

## Explicit auxiliary transport recursions

These recursions record the complete actual current duals needed for the two-product theorem. They are finite algorithms over the original \(S_1^\vee\); no arbitrary matrix family is introduced.

For \(a,c\in S_2\), put
\[
\rho_{a,c;r,k}
=\frac13\binom r2 C_{r,k+r}[d]\,\epsilon_{a_0c}.
\tag{29}
\]
The exact commutator
\[
[a_1,c_{1-r}]=(a_0c)_{2-r}+(a_1c)_{1-r}
\]
has source cycle congruent to \(L(\rho_{a,c;r,k})\). This is (23), (26)–(28), including the separately filled \(r=2\) case (24).

Set \(H^{a,c}_{r,m}=0\) for \(m<r\), and, with \(k=m-r\), define
\[
\boxed{
H^{a,c}_{r,m}
=\sum_{s=r}^{k}\binom{s-2}{r-2}H^{a,c}_{s,k}
+(-1)^r(\kappa_{k,a_1}\circ c_1)
+\rho_{a,c;r,k}.
}
\tag{30}
\]
Then the actual one-\(a_1\)-decorated return with weight-two input \(c\) has
\[
\boxed{
e^{a_1}_{c;r,m}
\equiv-(r-1)C_{r,m}[t_a]q_c+L(H^{a,c}_{r,m}).
}
\tag{31}
\]
For its creation-ordered version
\(\Theta^{(r)}_{c,k}(a_1)=\mathcal Q_{r,k}(c_{1-r}a_1)\),
the current dual is
\[
h^{a,c}_{r,k}=H^{a,c}_{r,k+r}-\rho_{a,c;r,k}.
\tag{32}
\]
The current contact in (30) is exact: the full translation row for \(c\), mode zero and dual \(\kappa_{k,a_1}\), gives
\[
Q(c,0;\kappa_{k,a_1})
\equiv L(\kappa_{k,a_1}\circ c_1).
\]
Its remaining endpoint contains \(T\mathbf1=0\).

For a current \(x\in S_1\), define \(G^{a,x}_{r,m}=0\) for \(m<r\), and
\[
\boxed{
G^{a,x}_{r,m}
=\sum_{s=r}^{k}\binom{s-1}{r-1}G^{a,x}_{s,k}
+(-1)^{r-1}t_a(k)\epsilon_x
+r C_{r,m}[d]\epsilon_{a_1x},
\quad k=m-r.
}
\tag{33}
\]
The corresponding one-decoration current return is congruent to
\(L(G^{a,x}_{r,m})\). Its creation-ordered current
\(\Upsilon^{(r)}_{x,k}(a_1)=\mathcal Q_{r,k}(x_{-r}a_1)\)
has dual
\[
g^{a,x}_{r,k}
=G^{a,x}_{r,k+r}-rC_{r,k+r}[d]\epsilon_{a_1x}.
\tag{34}
\]
Here \([a_1,x_{-r}]=(a_0x)_{1-r}+(a_1x)_{-r}\). The first top row satisfies \(q_{a_0x}\equiv-q_{a_1x}\), by actual skew symmetry and the polynomial current row \(q_{x_0a}\equiv0\). Combining (5)–(6) gives the coefficient \(rC_{r,m}[d]\). At \(r=1\), the first term is the zero-mode derivation primitive (13). Thus (33) includes its lower-mode endpoint rather than extrapolating a higher-derivative formula.

## The two-product current contact

For \(a,b\in S_2\), set
\[
\nu^{a,b}_\ell(x)
=\operatorname{Tr}_{S_\ell}
\bigl(a_1(b_1x)_0+b_1(a_1x)_0\bigr),\qquad x\in S_1,
\quad \nu^{a,b}_{-1}=0.
\tag{35}
\]
This is an actual original restricted-dual functional. The full current contact satisfies
\[
\boxed{L(\kappa_{k,a_1b_1})\equiv L(\nu^{a,b}_{k-1}).}
\tag{36}
\]

Here is the finite source verification. Let
\[
F_\ell=\mathcal Q_{1,\ell}(a_1b_0),\qquad
G_\ell=\mathcal Q_{1,\ell}(a_0b_1),\qquad
u=a_0b,\ v=a_1b .
\]
Apply the complete constant-kernel row successively to
\(b\otimes a_1S_\ell\) and \(a\otimes b_1S_\ell\). The commutators are
\([a_1,b_0]=u_1+v_0\) and \([b_1,a_0]=-u_1\). Their sum telescopes:
\[
F_\ell+G_\ell
\equiv-\sum_{j=1}^{\ell}
\left(Q(b,0;\kappa_{j,a_1})+Q(a,0;\kappa_{j,b_1})\right).
\tag{37}
\]
The discarded terms here are specifically the already supplied primitives for \(\mathcal Q_{1,j}(v_0)\) from (13), and \(\mathcal Q_{1,j}(u_1)\) from (25). The base is creation. The translation-current identity of decorated-period gives
\(L(\kappa_{k,a_1b_1})\equiv F_{k-1}+G_{k-1}\).
Apply the full mode-zero translation row to the two terms in (37), then use the coefficientwise partial sum of (17). This yields exactly (35)–(36). All displayed reductions have named finite polynomial-kernel primitives.

Equation (36) does not assert equality of \(\kappa_{k,a_1b_1}\) and \(\nu_{k-1}\) as arbitrary functionals: it is their proved original-source cycle comparison.

## Exact two-product conformal transport

Put
\[
A=L_1a,\quad B=L_1b,\quad c_r=\binom r2,\quad m=k+r.
\]
The ordered actual commutator is
\[
\begin{aligned}
[a_1b_1,L_{-r}]
={}&r\bigl(b_{1-r}a_1+a_{1-r}b_1
+(a_0b)_{2-r}+(a_1b)_{1-r}\bigr)\\
&-c_r\bigl(B_{-r}a_1+A_{-r}b_1
+(a_0B)_{1-r}+(a_1B)_{-r}\bigr).
\end{aligned}
\tag{38}
\]
Every current and nonconformal state here is an actual original primal state. The closing order \(a_1b_1\) is retained.

Define the explicit original current dual
\[
\begin{aligned}
\zeta^{a,b}_{r,k}
={}&c_r\left(
C_{r,m}[t_a]\epsilon_B+
C_{r,m}[t_b]\epsilon_A
\right)\\
&+r\left(h^{a,b}_{r,k}+h^{b,a}_{r,k}+\rho_{a,b;r,k}\right)\\
&-c_r\left(
g^{a,B}_{r,k}+g^{b,A}_{r,k}
+rC_{r,m}[d]\epsilon_{a_1B}
\right).
\end{aligned}
\tag{39}
\]
Then
\[
\boxed{
\mathcal Q_{r,k}([a_1b_1,L_{-r}])
\equiv L(\zeta^{a,b}_{r,k}).
}
\tag{40}
\]

To check the first line of (39), the two weight-two decorated terms in (38) have top contributions
\[
-r(r-1)C_{r,m}[t_a]q_b
-r(r-1)C_{r,m}[t_b]q_a.
\]
Since \(r(r-1)=2c_r\), the actual row (10) converts these to
\(c_rC[t_a]L(\epsilon_B)+c_rC[t_b]L(\epsilon_A)\).
This is an integer coefficient identity followed by an original boundary. It does not divide two or infer that a top class is zero. The remaining lines of (39) are precisely (29), (32), and (34) applied to (38). Thus (40) has a finite primitive assembled only from the given collision and polynomial-kernel rows.

Finally write \(t_{ab}(k)=\operatorname{Tr}_{S_k}(a_1b_1)\), set \(R^{a,b}_{r,m}=0\) for \(m<r\), and define
\[
\boxed{
R^{a,b}_{r,m}
=\sum_{s=r}^{k}\binom{s-2}{r-2}R^{a,b}_{s,k}
+(-1)^r\nu^{a,b}_{k-1}
+\zeta^{a,b}_{r,k},
\quad k=m-r.
}
\tag{41}
\]
The exact decorated source recurrence now proves
\[
\boxed{
e^{a_1b_1}_{\omega;r,m}
\equiv-(r-1)C_{r,m}[t_{ab}]q_\omega
+L(R^{a,b}_{r,m}).
}
\tag{42}
\]
For the creation-ordered conformal period
\(\Theta^{(r)}_{\omega,k}(a_1b_1)\), subtract the explicit transport term (40):
\[
\boxed{
\Theta^{(r)}_{\omega,k}(a_1b_1)
\equiv-(r-1)C_{r,k+r}[t_{ab}]q_\omega
+L(R^{a,b}_{r,k+r}-\zeta^{a,b}_{r,k}).
}
\tag{43}
\]
Equations (3), (17), (29)–(35), (39), and (41) are an explicit finite algorithm for the surviving original functional. Each recursive index has smaller original physical grade. No unknown global presentation matrix, choice of scalar character, or new source quotient occurs.

## Actual physical evaluation and scope

For an independently constructed genuine character with normalized extension,
\[
\chi(L(\eta))=\eta(t_1),\qquad t_1=L_{-1}e\in S_1\otimes M .
\tag{44}
\]
Consequently physical grading kills the stress term in (42)–(43), but leaves precisely the computed original functional applied to the actual translation state. In particular:

- A single canonical \(a_1\) conformal decoration has zero physically graded character value by (16).
- A two-product conformal decoration is supported on the actual translation-defect channel (44). If \(t_1=0\), it also has zero value.
- If \(S_1=0\), every retained translation cycle in this note is literally absent by its original dual grade; no quotient or averaging is required.
- No general vanishing of the functional in (41), or of \(t_1\), has been proved. The complete original Gram and endpoint conditions still constrain these data.

The theorem concerns exactly one or two zero modes of actual primal weight-two states. An arbitrary matrix-decorated creator kernel is not silently expressed in this form. A physical dual contraction may only be applied after the original conductor and actual integral domain of the contracted family have been verified; the formulas do not promote a fractional dual state to a primal current or deepen a clearing factor.

This supplies a concrete bounded continuation of the matrix route: canonical one- and two-mode decorations have an explicit original-source reduction, and the two-mode case isolates a literal translation functional rather than an unspecified cap. The full mixed exchange, all incoming corrections, fixed \(\alpha\), physical vacuum normalization, and original secondary half-cap remain. No physical character or new half-value has been assigned, and no universal \(\mathcal T_2\) integrality or Lin–Pei proof follows.

