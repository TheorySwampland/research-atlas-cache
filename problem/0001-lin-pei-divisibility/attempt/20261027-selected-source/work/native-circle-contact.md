# Actual contact and native circles for the contracted weight-two pair

Research continuation after `research-atlas-cache` commit `499f1ec`. The source remains pinned at `TheorySwampland/lin-pei-divisibility@adaae4f7dae63e75d0921576afbdae399a83a47b`, unit `research/lin-pei-divisibility-2`. The universal Lin–Pei assertion remains open.

## Results and their exact scope

There are two actual contacts here, with different meanings.

1. The compiled lower-deck Kummer source has a specified Taylor subtraction. Keeping that row makes its Laurent regularity exact already on a finite free cover of its original compiled labels. Thus its contact in the preceding relation-witness presentation is canonically zero. This conclusion also holds for the actual constant physical/secondary augmentation. No negative coefficient needs to be killed by a state relation.
2. The full coupled tail of the actual symmetric Casimir pair has a nonzero state endpoint. On its actual translation carrier, the endpoint is the original fused state, and an integral corrected annulus preserves the complete native vacuum-circle source. This extends the earlier single-weight annular repair to this particular coupled two-input source, including its actual relation between the two fused weights.

The Casimir comparison is a literal invariant-label physical-circle identity with weights at most seven and exactly the original two dual insertions. Its source coefficients are explicit below. It does not turn its endpoint into a circle. Canonical integrality of the original fused labels and a comparison with the full marked physical tuple remain separate. The actual constant vacuum row of that tuple gives a precise obstruction to completing the whole source with this positive-weight repair alone.

## 1. The actual Kummer source already fixes its regular lift

Use the exact compiled source from [charged-contracted-fractional-carrier.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/charged-contracted-fractional-carrier.md), equations (15)–(22), and [joint-fractional-source-carrier.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/joint-fractional-source-carrier.md), equations (21)–(22), (30)–(31). Retain all original coevaluations, path terms, neutral singular states and source rows.

Fix a genuine lower deck $V_s$, put $t=n-s$, and set

\[
E=R[x,(1+x)^{-1},y]/(y^m-(1+x)^{-t}),\qquad
A=E_{(\pi,x,y-1)},\qquad u=(1+x)y^2.
\tag{1}
\]

The selected branch is $y=f(x)=(1+x)^{-t/m}$. The actual phases satisfy

\[
F_{+1}=y,\qquad F_{-1}=(1+x)^{-1}y^{-1},\qquad
F_{-2}=(1+x)^{-1}y^{-2},
\tag{2}
\]

and their Taylor expansions are $(1+x)^{-\alpha_c}$, where

\[
\alpha_{+1}=t/m,\quad \alpha_{-1}=1-t/m,\quad
\alpha_{-2}=1-2t/m.
\]

For a compiled index $\eta=(\beta,r,i)$, retain exactly

\[
a_\eta=a_\beta\binom{2h-r}{i},\qquad
k_\eta=q_\beta+1+r+i\le K,\qquad
w_\eta=\mathcal W^s_{\beta,r}.
\tag{3}
\]

Here $w_\eta$ is the actual path/singular-state tuple, with its original source data. Define its prescribed Taylor polynomial

\[
T_{c,k}(x)=\sum_{j=0}^{k-1}\binom{-\alpha_c}{j}x^j.
\tag{4}
\]

There is a literal form of the complete numerator before any quotient:

\[
\boxed{
N(x,y)=\sum_\eta a_\eta x^{K-k_\eta}
\bigl(M_{c_\eta}(x,y)-uT_{c_\eta,k_\eta}(x)\bigr)w_\eta,
}
\tag{5}
\]

where

\[
M_{+1}=(1+x)y^3,\qquad M_{-1}=y,\qquad M_{-2}=1.
\tag{6}
\]

This is precisely the cubic Kummer numerator in the pinned source: the three $M_c$ terms give its fractional phase rows, and the second term of (5) gives its essential rational Taylor row.

For clarity, one may prove (5) first in a finite free module on formal names for the original compiled indices and then apply the actual label map. This is only a cover on which to verify a scalar identity. It does not declare the actual labels independent, split their conductor estimates, add a coevaluation or replace their actual relations.

### Exact zero contact

On the selected branch,

\[
F_c-T_{c,k}\in x^kA,
\tag{7}
\]

because $A/x^kA\cong R[x]/x^k$ and (4) is its actual branch jet. Since $M_c=uF_c$, equation (5) gives

\[
\boxed{N\in x^K(A\otimes F)}
\tag{8}
\]

already in that finite free cover $F$. Therefore

\[
x^{-K}u^{-1}N
=\sum_\eta a_\eta
\frac{F_{c_\eta}-T_{c_\eta,k_\eta}}{x^{k_\eta}}w_\eta
\in Y[[x]]
\tag{9}
\]

is the original regular lift. Each division in (7)–(9) is of a known vanishing scalar numerator. No coefficient of a state-relation witness is divided by $x$.

Consequently, in [contact-preserving-certificate.md](contact-preserving-certificate.md), after its original common clearing $\pi^b$, the fixed relation contact for this **complete** numerator is

\[
\boxed{\beta=0.}
\tag{10}
\]

The general contact obstruction remains useful for other representatives or for regularity only in a quotient. It is not an additional unknown for the complete source (5).

The same statement applies to the actual augmented tuple $(\mathscr X_s,T)$. Its constant rows have numerator $x^KuT$, hence are exactly regular with zero contact. Their first and secondary records remain unchanged. The factor $\pi^b$ remains in the original normalized relation matrix; no target-only rescaling is justified by (8).

### What happens if the Taylor row is omitted

For the unsubtracted phase numerator $N^{\mathrm{ph}}$, the possibly nonzero actual jet is explicitly

\[
\boxed{
\overline{N^{\mathrm{ph}}}
=\overline{u\sum_\eta a_\eta x^{K-k_\eta}
T_{c_\eta,k_\eta}(x)w_\eta}
\quad\text{in }Y\otimes R[x]/x^K.
}
\tag{11}
\]

The pinned formula subtracts this tuple. It does not assert that (11) is a native physical-circle image. Treating the omitted row as a relation contact would require an actual coupled relation witness for (11), including every source record. That is a different assertion. Equations (5)–(10) resolve the regularity caveat by retaining the original correction, not by proving such an assertion.

This also does not prove membership of the regular coefficients in the desired relation module. The original unit coefficient extraction still tests that membership on the complete tuple. The single original shift $Q=0$, its common-shift extension, and the uncompiled magnetic state family remain distinct objects.

## 2. The actual weight-two pair has a small native-circle witness

Use the complete contracted Casimir state from [casimir-vacuum-arithmetic.md](casimir-vacuum-arithmetic.md):

\[
\mathscr C=\sum_i(cv^i)_{2h-3}u_i\in U_2,
\qquad L_1\mathscr C=0.
\tag{12}
\]

The original scalar $c$ occurs once in $\mathscr C$. Define the actual fused states

\[
u_3=\mathscr C_0\mathscr C\in U_3,
\qquad v_2=\mathscr C_1\mathscr C\in U_2.
\tag{13}
\]

Both already contain precisely $c^2$. Their symbols are actual states, not new independent input data. In particular, no additional $c^2$ is to be multiplied into (13) when comparing normalizations.

Self-skew symmetry and the quasiprimary condition give exact state identities

\[
\mathscr C_2\mathscr C=0,\qquad
2u_3=Dv_2,\qquad
L_1v_2=0,\qquad L_2v_2=2B_U(\mathscr C,\mathscr C)\mathbf1.
\tag{14}
\]

For the original three-term tail, these imply

\[
T_j:=T_j(\mathscr C,\mathscr C)
=I_ju_3-2I_{j+1}v_2,
\qquad
2T_j=(j-3)I_{j+1}v_2,\qquad j\ge2.
\tag{15}
\]

The vacuum OPE output has not been discarded: its positive Hasse derivatives in this particular tail are zero.

Write the native invariant-label full physical circle as

\[
C_q^{\mathrm{phys}}(a,\mathbf1)
=\operatorname{Res}_z(1+z)^{\operatorname{wt}a}
z^{-q-2}Y(a,z)\mathbf1.
\tag{16}
\]

For invariant labels this is literally the $r=0$ member of the full physical twisted-circle presentation at level $n/m<1$: $\delta_0=1$, $d_0=2$. See [permutation-higher-circle-return.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/permutation-higher-circle-return.md), equations (6)–(7), (19), and the invariant-label transfer in the contracted carrier. No Fourier averaging or coordinate inverse is needed for (16).

Hence the vacuum circles in [coupled-circle-endpoint.md](coupled-circle-endpoint.md) already have a literal native physical source map. To make the map completely finite, combine its heights two and four. The result is

\[
\boxed{
\begin{aligned}
v_2+T_2+T_4={}&
-34C_0^{\mathrm{phys}}(u_3,\mathbf1)
+7C_1^{\mathrm{phys}}(u_3,\mathbf1)
-3C_2^{\mathrm{phys}}(u_3,\mathbf1)
+C_3^{\mathrm{phys}}(u_3,\mathbf1)\\
&-16C_0^{\mathrm{phys}}(v_2,\mathbf1)
+33C_1^{\mathrm{phys}}(v_2,\mathbf1)
-8C_2^{\mathrm{phys}}(v_2,\mathbf1)
+4C_3^{\mathrm{phys}}(v_2,\mathbf1)
-2C_4^{\mathrm{phys}}(v_2,\mathbf1).
\end{aligned}}
\tag{17}
\]

Every state output has physical weight at most seven. The nine coefficients are integers, and the only actual nonvacuum circle inputs are the original fused states (13). This is a source identity with the original tensor $\mathscr C\otimes\mathscr C$, not a comparison of two selected scalar traces.

For a direct derivation, the exact translation inverse gives

\[
\begin{aligned}
W_2={}&-3C_0(u_3)+C_1(u_3)-6C_0(v_2)+4C_1(v_2)-2C_2(v_2),\\
W_4={}&-10C_0(u_3)+6C_1(u_3)-3C_2(u_3)+C_3(u_3)\\
&-10C_0(v_2)+8C_1(v_2)-6C_2(v_2)+4C_3(v_2)-2C_4(v_2).
\end{aligned}
\tag{18}
\]

Here $W_j=T_j-R_j$, and every omitted second circle input is $\mathbf1$. The primitive exact relation

\[
\boxed{u_3+v_2=-C_0(u_3,\mathbf1)+C_1(v_2,\mathbf1)}
\tag{19}
\]

then gives (17) as $W_2+W_4-21C_0(u_3)+21C_1(v_2)$. No factor two is cancelled in a quotient. Relation (19) is an equality of actual states using (14).

## 3. Exact endpoint on the actual coupled translation carrier

This pair gives a useful extension of the pinned [annular-circle-endpoint-repair.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/annular-circle-endpoint-repair.md). It is important to use the actual relation (14). Treating the weight-two and weight-three translation towers as independent would give an endpoint map that does not descend to their actual state span.

Let

\[
\mathscr T_{\mathscr C}^{\mathrm{fin}}
=\sum_{k\ge0}R I_kv_2+\sum_{k\ge0}R I_ku_3\subset U_K,
\tag{20}
\]

where every element is a finite sum, and let $\mathscr V_{\mathscr C}^{\mathrm{fin}}$ be the actual $R$-span of all the displayed vacuum circles with first label $u_3$ or $v_2$. These are the original source lattices in their actual states. They are not enlarged to a saturated intersection in a canonical tensor order.

If $v_2=0$, both states and both carriers are zero. Otherwise $I_kv_2\ne0$ for every $k$: $v_2$ is a positive-weight quasiprimary, and $L_1I_kv_2=(k+3)I_{k-1}v_2$. Distinct $I_kv_2$ have distinct physical weights. The actual relation between the towers is

\[
I_ku_3=\frac{k+1}{2}I_{k+1}v_2.
\tag{21}
\]

The fraction in (21) describes their relation in characteristic zero; it is not used to declare a divided state integral.

There is a well-defined integral endpoint map on the actual carrier:

\[
\boxed{
\begin{aligned}
\mu(I_kv_2)&=(-1)^k(k+1)v_2,\\
\mu(I_ku_3)&=(-1)^{k+1}\binom{k+2}{2}v_2.
\end{aligned}}
\tag{22}
\]

The formulas agree under (21), because $(k+1)(k+2)/2$ is an integer. In particular $\mu(u_3)=-v_2$, and $\mu(v_2)=v_2$. The exact quotient is

\[
\boxed{
\ker\mu=\mathscr V_{\mathscr C}^{\mathrm{fin}},\qquad
\mathscr T_{\mathscr C}^{\mathrm{fin}}/
\mathscr V_{\mathscr C}^{\mathrm{fin}}\cong Rv_2.
}
\tag{23}
\]

To prove (23), apply the integer triangular translation inverse to each tower. Modulo the stated circles, every element reduces to $a v_2+b u_3$, with $a,b\in R$. Relation (19) reduces this to $(a-b)v_2=\mu(x)$. Conversely every displayed circle has endpoint zero by the same integer binomial convolution. This proves the equality of actual modules, including at residue two. There is no residual class of $u_3+v_2$ killed only by two.

For the original tails,

\[
\boxed{
\mu(T_j)=(-1)^j d_jv_2,\qquad
d_j=\frac{(j+2)(3-j)}2\in\mathbb Z.
}
\tag{24}
\]

Thus their fixed boundary contact is nonzero in general and is completely specified by the original fused state. It is not chosen to improve the scalar conductor.

## 4. A coupled annular repair with literal native-circle images

Let $A_\rho=\rho^{L_0}$ on (20), let $\Pi=\mu$ with its image included as $Rv_2\subset\mathscr T_{\mathscr C}^{\mathrm{fin}}$, and define

\[
\boxed{\widehat A_\rho=\Pi+(1-\Pi)A_\rho.}
\tag{25}
\]

Every finite input gives a polynomial in $\rho$ with coefficients in the original carrier. Since $A_\rho\Pi=\rho^2\Pi$, one has

\[
\mu\widehat A_\rho=\mu,\qquad
\widehat A_\rho\widehat A_\sigma=\widehat A_{\rho\sigma},\qquad
\widehat A_0=\Pi,\qquad\widehat A_1=1.
\tag{26}
\]

This correction respects $2u_3=Dv_2$, rather than repairing the two towers independently. In particular,

\[
\widehat A_\rho u_3=\rho^3u_3-(1-\rho^3)v_2,
\qquad\widehat A_\rho v_2=v_2.
\]

The original coupled tail has the exact repaired value

\[
\boxed{
\widehat A_\rho T_j
=\rho^{j+3}T_j
+(1-\rho^{j+3})(-1)^jd_jv_2.
}
\tag{27}
\]

The annular boundary term in (27) is therefore an actual state at the original $c^2$ normalization. This annulus parameter $\rho$ is separate from the Kummer common-shift parameter $x$; no sewing identification between them is presumed.

There are also explicit finite native-circle images. Put

\[
H_k^{(d)}(\rho)
=[z^k]\left(\frac{1+z}{1+\rho z}\right)^d
\in\mathbb Z[\rho].
\tag{28}
\]

Then, suppressing the vacuum second input,

\[
\boxed{
\widehat A_\rho C_q(v_2)
=\sum_{s=0}^q\rho^{s+3}H_{q-s}^{(2)}(\rho)C_s(v_2),
}
\tag{29}
\]

and

\[
\boxed{
\begin{aligned}
\widehat A_\rho C_q(u_3)
={}&\sum_{s=0}^q\rho^{s+4}H_{q-s}^{(3)}(\rho)C_s(u_3)\\
&+\rho^3H_{q+1}^{(3)}(\rho)
\bigl[-C_0(u_3)+C_1(v_2)\bigr].
\end{aligned}}
\tag{30}
\]

All circles in (29)–(30) are actual native circles (16); the extra term is exactly the retained relation (19). There is no new Gram inverse, factorial or arithmetic division. Their physical weights do not exceed those of the original circle.

For a proof, let $\mathcal C_a(z)=\sum_{q\ge0}C_q(a,\mathbf1)z^{q+1}$. The weight-two generating identity is the inherited one. For the weight-three tower, the actual map $\mu(u_3)=-v_2$ gives

\[
\widehat A_\rho\mathcal C_{u_3}(z)
=\rho^3\left(\frac{1+z}{1+\rho z}\right)^3
\mathcal C_{u_3}(\rho z)
+\rho^3\left[
\left(\frac{1+z}{1+\rho z}\right)^3-1\right](u_3+v_2).
\tag{31}
\]

Taking coefficients and using (19) proves (30). Thus the construction repairs this actual coupled carrier, not an arbitrary two-state OPE source. As in the pinned repair, it is an explicitly corrected action mixing physical weights; it is not asserted to be an unmodified geometric annulus or a VOA homomorphism.

## 5. Canonical input cost and the actual marked source evaluator

The state-level native map (16)–(17) is unconditional over $K$. For membership in the prescribed integral native presentation, a sufficient finite condition is

\[
\boxed{u_3\in L_3,\qquad v_2\in L_2,\qquad
L=(S^{\otimes m})^{C_m}.}
\tag{32}
\]

This condition uses the actual fused states, after the whole two-dual contraction, rather than separately estimating each original top pair. Their canonical coefficient numerators can be formed by the inherited actual transpose and fused-state maps.

For this particular nine-circle witness, its input cost is exactly the larger of the actual costs of $u_3$ and $v_2$. Indeed, the $u_3$-coefficient vector in (17) contains a one, while the $v_2$-coefficient vector is primitive at both two and three. Thus a common scalar makes its displayed circle inputs integral exactly when it makes those two fused labels integral. This is a statement about the specified witness, not necessity for every alternative physical-circle representation of its state output.

At residue three, (14) and mode closure imply that the cost of $u_3$ is at most that of $v_2$, since two is a unit. At residue two, $u_3$ remains a separate original fused input; replacing it by $Dv_2/2$ as an integral operation is not allowed. The paired construction can supply that half at its original source cost, but the state identity does not prove canonical integrality.

These vacuum circles also have a particularly strong actual source property:

\[
o(C_q(a,\mathbf1))=0
\tag{33}
\]

on every grade of every relevant module, not only on the physical bottom. This follows directly from $o(I_ka)=(-1)^k\binom{\operatorname{wt}a+k-1}{k}o(a)$ and the circle binomial convolution. Therefore a specified grade-preserving matrix or necklace mark can stay in its original position and still gives zero return on each circle in (17), (29), (30).

In the notation of [charged-paired-source-tuple.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/charged-paired-source-tuple.md), the actual marked map is $\mathsf A(z)=E_{jk}\otimes o(z)|_{U_a}$. Thus a displayed vacuum circle in a prescribed marked copy has exactly zero $\mathsf A$-image. If such a circle is used in an already-specified change of a marked leg, the integral exterior-minor polarization and diagonal quadratic law also give zero change in their evaluated rows. This conclusion is obtained from the actual operators and uses no trace cycling.

One must nevertheless keep the node at which the substitution occurs. The states $u_3,v_2,T_j$ already contain **two** original duals. Inserting one of them as an extra one-dual marked leg of the original divided-square source would change that source. Equations (17) and (33) supply a literal physical-circle state comparison and its marked return; they do not supply an unrecorded preimage in the original divided-square carrier. A use at a physical state-output slot must retain that slot and its original first and secondary rows. Their values are computed by the prescribed maps, not assigned to make a new column admissible.

## 6. The remaining obstruction is present in the actual source

### The missing charged rows are not this neutral pair

The fully summed primitive magnetic source obeys the pinned exact weight cancellation

\[
\mathfrak S_h[Q]\in
\bigoplus_{d=2h+Q+1}^{10h+Q}U_d.
\tag{34}
\]

Here $h=nm\ge5$. The individual states $u_3,v_2,T_2,T_4$ therefore cannot be selected as nonzero homogeneous output rows of the complete $\mathfrak S_h[0]$: their weights are at most seven, whereas its first possible weight is at least eleven. They may occur as internal fused labels. Equation (34) does not remove such labels, and no projection to a low output weight extracts the original source coefficient of this pair.

More specifically, in the neutral associator compiler the right Casimir mode of weight two is $p=2h-3$. Its exact coefficient cancellation $B_{q,p}=0$ for $p\ge h+q$ forces $q\ge h-2$ before that mode can survive. Its outer circles are consequently high-index actual circles. This part already has the pinned invariant physical-circle transfer. The unresolved residual rows instead have first magnetic charges $-2,-1,+1$. The state identity (17), whose labels have charge zero, does not identify those charged source rows with invariant native circles.

### The ordinary Higman defect still has its original return

The supplied actual Higman comparison is

\[
\mathfrak D_h(b)+\mathfrak W_h(b)-\mathscr C_H(b)
=\mathscr J_h(b),\qquad
\mathscr C_H(b)=\mathscr H_0(b)-\tau_H(b)\Theta.
\tag{35}
\]

Here $\mathscr J_h(b)$ has its displayed native-circle witness at the original two-dual normalization when its complete tensor input is canonically integral. See [charged-higman-physical-comparison.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/charged-higman-physical-comparison.md), equations (9)–(12). The new repair does not replace the retained state $\mathscr C_H(b)$.

Its actual physical-vacuum return is

\[
\ell_0(b)k_H-\tau_H(b)t_H,
\tag{36}
\]

with the two original tests $k_H-D_Ht_H$ and $-\frac nm k_H$ for $b=\mathbf1$ and $b=\omega_U-h\mathbf1$. No value of those two actual contractions follows from (17)–(31). In particular, replacing $b=v_2$ by its paired-tail representative preserves (36); it does not make it zero.

### The complete physical tuple has a constant row outside this repair

The complete marked source has its fixed physical state component and vacuum augmentation

\[
\varepsilon_0(\mathsf Q_h(q))=D_H^2,
\qquad D_H=\dim H.
\tag{37}
\]

Its prescribed records are

\[
\sigma_1=c^2(\mathcal P+\mathcal O),\qquad
\sigma_2=c^2\Psi.
\tag{38}
\]

Every state in the carrier (20), every native circle in the new witness, and every repaired image in (25) has positive ordinary physical weight. Hence its ordinary vacuum augmentation is zero. The new native-circle repair cannot change (37). At the original normalization this retained row is $(cD_H)^2$, nonzero in characteristic zero if $D_H\ne0$, and a nonzero residue if $cD_H\in R^\times$.

This is an actual obstruction to completing the full augmented target using only this positive-weight repair and labelwise ordinary neutral circle/translation columns. It is not a toy presentation counterexample. It also does not exclude the required mixed physical/exterior comparison: the original secondary row remains, and the pinned complete vacuum scalar is

\[
\mathcal P_{\mathrm{vac}}+2\Psi_{\mathrm{vac}}
=D_H\sum_{a+b=2h}(\dim U_a)\operatorname{Tr}_{U_b}r.
\tag{39}
\]

No nonzero residue of (39) follows from (37). A successful full comparison needs actual mixed source columns evaluated in (38), rather than a replacement of the full physical tuple by its positive Casimir endpoint.

## 7. Normalization distinction for a possible seed-current estimate

There is a separate useful seed implication, but it must not be used to remove (32) at the original $c$ without an additional premise. For a coordinate-stable seed order, the map $I=D^{[n-1]}:S_1\to S_n$ and its seed-form adjoint $I^*=L_1^{[n-1]}$ are integral and satisfy $I^*I=n$. Here the invariant VOA form has $L_{-1}^*=L_1$; no alternating sign is introduced in that adjoint. Pushing the seed coevaluation through $I^*\otimes I^*$ gives $n$ times the current coevaluation. Thus a supplied scalar $c_{\mathrm{seed}}$ clearing the seed $B_V$-coevaluation on $S_n$ gives a current coevaluation clearing $n c_{\mathrm{seed}}$.

The pinned [permutation-top-lattice.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2/work/permutation-top-lattice.md), including its nonperfect-seed section, does not identify $c_{\mathrm{seed}}$ with the original magnetic opposite-top clearing $c$. The positive top is $S_n$, but its opposite is its literal evaluation dual. Under the seed invariant form that dual identifies with $S_n^\#$, not automatically with $S_n$. A canonical integral comparison from the chosen negative top to $S_n$ would be the additional bridge. The actual contracted transpose removes the original top Gram in its trace numerator and retains the output seed tensor dual; it does not establish that bridge.

## Verification and next concrete input

The retained [native-circle verifier](../script/check-native-circle-contact.py) and its [record](../output/native-circle-contact-check.json) contain forty exact rational coefficient checks of (17), the two polynomial native-circle images (29)–(30) through circle index twelve, and the repaired tail formula (27) through height fourteen. They use only the actual relation $I_ku_3=(k+1)I_{k+1}v_2/2$ in characteristic zero. The integral proofs and the source-normalization statements are given above; no family divisibility scan was used.

An independent targeted review checked the endpoint map on the actual overlapping translation towers, the exact kernel proof at residue two, and the positive extra term in (30)–(31), and found no material issue.

The useful new finite data are the canonical zero contact (10) for the complete compiled Kummer source, the explicit native-circle witness (17), the exact coupled quotient (23), and the original-normalization annular source formulas (27), (29), (30). The next actual arithmetic inputs are the collected canonical coefficients of $u_3,v_2$, and a labelled placement of their comparison inside the complete original source with (38) retained. Neither the charged residual in (34)–(36) nor the constant marked row (37) has been absorbed by this computation.
