# The complete weight-three top return and its alternating metric cost

Research date: 2026-10-28 (Asia/Shanghai). This continues the fourth batch at
`01925d877f7d87a4bcdd5e847de9cab9708ec723`. The original source remains read-only
at `adaae4f7dae63e75d0921576afbdae399a83a47b`.

**Result.** The last coefficient in the complete weight-three self-return is
now an explicit finite scalar in the original current data. It needs no
weight-four primary OPE data. Its additional metric cost is the actual third
exterior-power inverse current Gram, with a literal factor six. Under the
displayed cost inequality, all positive-height returns of the full
`C_2,C_3` pair require five, rather than six, original observations. The cost
inequality is not assumed universally, and the full Lin–Pei problem remains
open.

This note uses [the odd-state identity and six-observation theorem](neutral-odd-source.md),
[the complete three-current reconstruction](current-three-point-reconstruction.md),
and [the complete weight-two fusion](current-fusion-return.md).

## 1. Original states and the primary change of variables

Keep the original scalar `c=pi^delta`, the auxiliary prime
`m>max(2n,3)`, the sign `epsilon=(-1)^(nm)`, and the actual states

\[
a=C_2,\qquad b=C_3,\qquad Q=2b-Ta,
\qquad T=L_{-1}.
\tag{1}
\]

The accepted state identities say that `a` is quasiprimary of weight two,
`Q` is primary of weight three, and physical reflection fixes `a` and
negates `Q`. Each state carries exactly one original factor `c`.

Use the previous scalar notation

\[
A=\ell_0(a_1a),\qquad B=B_U(a,a),\qquad
P=J^{23}_1,
\tag{2}
\]

and introduce actual primary observations

\[
M=\ell_0(a_1Q),\qquad
S=\ell_0(Q_1Q)-\ell_0(Q_3Q),\qquad
T_Q=\ell_0(Q_3Q),\qquad Z_Q=Q_5Q.
\tag{3}
\]

The notation `T_Q` is a scalar and is distinct from translation `T`.
The fourth-batch mixed calculation gives `M=A+2P`. Direct derivative modes
then give the full positive-height identity

\[
4J^{33}_\ell
=(4-\ell^2)J^{22}_\ell-4\ell M+J^{QQ}_\ell.
\tag{4}
\]

Indeed `(Ta)_{ell+2}=-(ell+2)a_{ell+1}` and
`(Ta)_{2-ell}=(ell-2)a_{1-ell}`. The two mixed `a,Q` returns are both
`ell M`; neither is omitted. With
`f_1(ell)=binom(ell+1,3)` and `f_2(ell)=binom(ell+2,5)`, use

\[
(4-\ell^2)\ell=3\ell-6f_1(\ell),\qquad
(4-\ell^2)f_1(\ell)=-20f_2(\ell).
\]

Thus the original self-return coefficients satisfy

\[
\boxed{
4U=S+3A-4M=S-A-8P,\quad
4V=T_Q-6A,\quad
4W=Z_Q-20B.}
\tag{5}
\]

These are identities over the fraction field between original states and
observations. They do not permit cancellation of four in an integral source.

## 2. The full top coefficient has an exact norm expression

For the primary odd-weight state `Q`, invariant-form adjunction gives
`Q_5Q=-B_U(Q,Q)1`. Consequently (5) yields

\[
\boxed{W=b_5b=-5B-\frac14B_U(Q,Q).}
\tag{6}
\]

This is not the incorrect quasiprimary replacement `b_5b=-B_U(b,b)`:
`b` is not quasiprimary. One can also verify (6) directly: the translation
piece contributes `(Ta)_5(Ta)=-20B1`; both cross vacuum products vanish
by reflection; the primary piece contributes `-B_U(Q,Q)1`.

The complete decomposition established in the preceding batch is

\[
Q=\frac{\epsilon c}{m^3}
\sum_{r\in\mathscr D} Z_rH_r
+2C_3^{111},\qquad
C_3^{111}=\frac{\epsilon c}{m^3}
\sum_I\sum_{a,b,d}F_I(e_a,e_b,e_d)
D_I(e^a,e^b,e^d).
\tag{7}
\]

Here `H_r` is the complete odd derivative-current orbit, `Z_r=Z(zeta_m^r)`,
`I` runs once over unordered three-slot translation orbits, and
`F_I=F_n(-;X_I,Y_I)` is the entire actual top three-current trace.
The current duals in (7) are the original `B_V` duals. The two summands
have orthogonal tensor multidegrees. Their exact Gram factors are

\[
B_U(H_r,H_s)=4md_1\delta_{rs},\qquad
B_U(D_I(x),D_J(y))
=m\delta_{IJ}\prod_{a=1}^3B_V(x_a,y_a).
\tag{8}
\]

No division by `d_1` or by an orbit stabilizer occurs. Define the original
three-dual contraction

\[
\langle F,G\rangle_B
=\sum_{a,b,d}F(e_a,e_b,e_d)G(e^a,e^b,e^d).
\tag{9}
\]

Combining (6)–(9) gives a complete finite formula for the sixth coefficient:

\[
\boxed{
W=-5B-\frac{c^2}{m^5}
\left[d_1\sum_{r\in\mathscr D}Z_r^2
+\sum_I\langle F_I,F_I\rangle_B\right].}
\tag{10}
\]

The factors four in the derivative-current Gram and in
`(Q)^{111}=2C_3^{111}` cancel the displayed quarter *inside the actual
computed scalar*. No source quotient or relation coefficient is divided by
four. Both contributions retain exactly the prescribed scalar `c^2`.

## 3. Closed derivative-current norm

Write

\[
Z(z)=D\frac{z(1+z)}{(1-z)^3}
+\sum_{\ell=1}^n\ell b_\ell(z^\ell-z^{-\ell}),\qquad
b_\ell=\ell\sum_{q\ge1}d_{n-q\ell}.
\tag{11}
\]

The exact root norm is

\[
\boxed{
\begin{aligned}
\sum_{r\in\mathscr D}Z_r^2={}&
-\frac{D^2(m^2-1)(m^2-4)(m^2+5)}{15120}\\
&+\frac D3\sum_{\ell=1}^n
\ell^2b_\ell(m-\ell)(m-2\ell)
-m\sum_{\ell=1}^n\ell^2b_\ell^2.
\end{aligned}}
\tag{12}
\]

To prove it, put `w(z)=zq'(z)`, `q(z)=z/(1-z)^2`. The preceding root sums give

\[
\sum_{r\in\mathscr D}w(z_r)^2
=-\frac{(m^2-1)(m^2-4)(m^2+5)}{15120},\qquad
\sum_{r\in\mathscr D}w(z_r)(z_r^\ell-z_r^{-\ell})
=\frac{\ell(m-\ell)(m-2\ell)}6.
\]

Root orthogonality and `ell+k<=2n<m` give

\[
\sum_{r\in\mathscr D}
(z_r^\ell-z_r^{-\ell})(z_r^k-z_r^{-k})
=-m\delta_{\ell k}.
\]

Expanding the square proves (12). Its original root expression is integral
at two and three, since each `Z_r` is tame integral. Thus the first bracket
term in (10) costs no inverse current Gram and no new arithmetic denominator.

## 4. The complete three-trace quadratic form

The preceding finite reconstruction expresses each actual alternating trace as

\[
F_I=f_I t+\sum_{s=1}^n g_{I,s}\tau_s,
\qquad
f_I=\sum_{s=0}^nd_sf_{n,s}(X_I,Y_I),
\tag{13}
\]

with `f_I,g_{I,s}` tame integral and with the original integral alternating
tensors `t(x,y,z)=kappa([x,y],z)` and
`tau_s(x,y,z)=Tr_{V_s}(x_0y_0z_0)`.

Alongside the already evaluated `Xi=<t,t>_B` and
`Theta_s=<tau_s,t>_B`, define

\[
\Omega_{st}=\langle\tau_s,\tau_t\rangle_B.
\tag{14}
\]

Then the full three-current term in (10) is obtained from

\[
\boxed{
\langle F_I,F_I\rangle_B
=f_I^2\Xi+2f_I\sum_sg_{I,s}\Theta_s
+\sum_{s,t}g_{I,s}g_{I,t}\Omega_{st}.}
\tag{15}
\]

There is also a useful matrix formula. Put
`J_s=kappa^{-1}K_s` and `J_0^{Kill}=kappa^{-1}Kill`, where
`K_s(x,y)=Tr_{V_s}(x_0y_0)`. Then

\[
\boxed{
\Omega_{st}=\frac14
\operatorname{Tr}_{\mathfrak g}
\left[(\kappa^{-1}K_s)(\kappa^{-1}K_t)
(\kappa^{-1}\operatorname{Kill})\right].}
\tag{16}
\]

For the derivation, each `J_s` is self-adjoint for `kappa` and commutes with
the adjoint representation, by invariance of both forms. Hence it can be
moved between any two inputs of `t`, and
`2tau_s(x,y,z)=t(J_sx,y,z)`. Substitution in the original three-dual
contraction, using the same Killing contraction as for `Theta_s`, proves
(16), with a positive sign. This proof does not require a semisimple
decomposition. The original definition (14), rather than an unlicensed
division by four, controls its integral meaning.

For a critical-grade leg the known trace identity specializes further:

\[
\tau_n=\frac{D-24S_n}{24}t,\qquad
\Omega_{ns}=\frac{D-24S_n}{24}\Theta_s,
\qquad S_n=\sum_{\ell=1}^nb_\ell.
\tag{17}
\]

These are scalar identities over the fraction field. The original integral
tensor `tau_n` remains the source label.

## 5. Actual exterior metric cost and the factor six

Let `G` be the matrix of the original current form `kappa` in the supplied
current lattice. If its rank is at least three, define

\[
\delta_{\wedge3}
=\min\{e\ge0:\pi^e\det((G^{-1})_{I,J})\in R
\text{ for all }|I|=|J|=3\}.
\tag{18}
\]

This is an original metric datum. In Smith normal form it is the sum of the
three largest nonnegative exponents of `G`; in particular
`delta_wedge3<=3delta_cur`. It does not replace the current lattice or
change the original magnetic scalar. If the current rank is less than
three, every alternating three-current tensor is zero and the triple
term is omitted.

For any two original integral alternating three-forms `F,H`, the literal
contraction is

\[
\boxed{
\langle F,H\rangle_B
=-6\sum_{I,J\text{ increasing}}
F_I H_J\det((G^{-1})_{I,J}).}
\tag{19}
\]

The three `B_V=-kappa` inverse metrics give the minus sign. Column
permutations form the determinant, and the six row permutations supply
the factor `3!`. The same formula applies after the tame root extension.
Thus

\[
\pi^{\delta_{\wedge3}}\Omega_{st}\in6R,\qquad
\pi^{\delta_{\wedge3}}\langle F_I,F_I\rangle_B\in6R.
\tag{20}
\]

The full trace `F_I` is integral alternating by (13); using it directly
retains every cross term in (15).

Equations (10), (12), and (20) prove the source-preserving arithmetic bound

\[
\boxed{
W+5B\in c^2R+6c^2\pi^{-\delta_{\wedge3}}R.}
\tag{21}
\]

In particular,

\[
\boxed{
2v_\pi(c)+v_\pi(6)\ge\delta_{\wedge3}
\quad\Longrightarrow\quad W+5B\in R.}
\tag{22}
\]

The factor six is essential: it improves the sufficient inequality by the
actual valuation of six, including in a ramified DVR. For instance, in an
unramified DVR, `delta_wedge3=3` and `v(c)=1` satisfy (22) at either
arithmetic prime. No equality between these independent costs is assumed.

### Why a uniform two-metric bound does not follow from these data

In the actual affine `sl_2` vacuum module at level `k`, take the standard
integral basis `E,H,F`, so `kappa(E,F)=k` and `kappa(H,H)=2k`.
Its grade-one trace form is `K_1=Kill=4kappa/k`. Formula (16), or direct
adjoint-matrix traces, gives

\[
\Omega_{11}=48/k^3.
\tag{23}
\]

At the prime three, setting `k=3^r` gives
`delta_cur=r`, `delta_wedge3=3r`, and
`v_3(Omega_11)=1-3r`. Thus (20) is sharp for these actual integral current
data, whereas the proposed universal membership
`pi^(2delta_cur)Omega_11 in R` fails for `r>=2`.
These affine modules are normalization tests and show a limitation of this
formal current-data estimate; they are not holomorphic VOA counterexamples
to the Lin–Pei statement.

## 6. A precise five-observation criterion

Assume the explicit inequality (22), or establish directly the sharper
actual membership `W+5B in R` from (10). Since five is a unit at two and
three, `B in R` then implies `W in R`. The previous exact interpolation
therefore becomes

\[
\boxed{
\begin{gathered}
J^{de}_\ell\in R\quad(d,e\in\{2,3\},\ \ell\ge1)\\
\Longleftrightarrow\\
J^{22}_1,\ J^{22}_2,\ J^{23}_1,\
J^{33}_1,\ J^{33}_2\in R.
\end{gathered}}
\tag{24}
\]

For sufficiency, the first two entries give `A,B in R`; the last two give
`U,V in R`; (21)–(22) give `W in R`; the integral interpolation gives all
four positive-height families. Necessity is immediate. The third
weight-three observation is recovered by

\[
J^{33}_3=3U+4V+W.
\]

No physical grade outside the original window is introduced, and zero-height
products remain separate. For a fractional ideal `I`, the same statement
holds if the actual right side of (21) is contained in `I`.

An actually unimodular current metric is one sufficient special case, but
it is a strong arithmetic hypothesis here. If `V_1` is nonzero and the
current metric is unimodular, its matrix has a unit entry. The accepted
critical trace identity
`K_n=kappa(D/12-2S_n)` and integrality of `K_n` then already imply
`D/12 in R`, hence the required local factor of the Lin–Pei target.
The merit of (21)–(24) is the explicit allowance for nonunimodular metrics
and separately retained original `c`, not an unconditional proof from
unimodularity that has not been established.

## 7. The remaining low observations use only finite current data

There is a constructive finite algebraic interface for the other entries,
although their universal integrality is still not proved. The full states
`a,b` lie in the vertex subalgebra generated by `omega_U` and the seed
currents in the tensor slots: (7) includes every component of `Q`, and
`a` has the previously proved complete stress-plus-current formula.
Therefore the remaining products

\[
a_1b\in U_3,\qquad b_1b\in U_4,\qquad b_3b\in U_2
\tag{25}
\]

can be computed from the universal Virasoro-current vacuum relations alone,
with central charge `24n`, the actual current form, and the actual bracket.
The identities
`P=A+ell_0(a_1b)`, `U=ell_0(b_1b)-ell_0(b_3b)`, and
`V=ell_0(b_3b)` then recover the unresolved observations. Null relations in
the actual VOA cause no problem: the universal vacuum algebra maps to it,
and all displayed operations commute with that map. No injectivity or
free-field realization is assumed.

For an explicit finite evaluation procedure, write the products in
negative current/Virasoro mode words of total weight at most four. Apply
the original permutation coordinate operator in each occupied slot,

\[
\Delta_m(1)=\exp\!\left(\sum_{j=1}^4a_jL_j\right)m^{-L_0},
\quad
\exp\!\left(-\sum_{j\ge1}a_jx^{j+1}\partial_x\right)x
=\frac{(1+x)^m-1}{m},
\tag{26}
\]

truncated by actual weight; for example `a_1=(1-m)/2` and
`a_2=(m^2-1)/12`. A resulting component of weight `k` at slot `p` contributes
`zeta_m^(pk)Y(v,zeta_m^p)`. The seed-vacuum correlation is computed from
the affine current OPE, the primary-current Virasoro OPE, and the Virasoro
OPE. Descendant insertions are their literal Laurent coefficients. The
output weight bound four makes every coefficient extraction finite; the
negative-mode PBW relations and the OPE singular parts determine it
exactly. All coordinate coefficients, including their arithmetic
denominators, must be retained.

The needed seed input consists only of `n,m,d_s,tau_s` for `s<=n`, the
original current form and bracket, and `c`. Thus there is no additional
unknown higher-primary OPE tensor in the six low observations. This is an
explicit finite computation interface; it does not supply an automatic
integrality assertion and does not replace the full higher-neutral rows
of the original source.

## 8. Verification

The companion [checker](../script/check-odd-primary-top.py), with its retained
[record](../output/odd-primary-top-check.json), verifies (12) in exact cyclotomic
quotients, computes the top mode `b_5b` directly from actual tensor-current
modes for nonabelian `sl_2` coefficients, and compares it to (10).
Independent adjoint matrices supply the trace tensors used to test
(16), (19), and the sharp family (23). Polynomial coefficient checks
verify the transformation (4)–(5) without invoking a primary replacement
for `b`. The fixtures test source identities and costs; they are not
asserted holomorphic VOA realizations.

