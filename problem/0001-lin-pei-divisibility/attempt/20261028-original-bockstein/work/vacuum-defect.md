# The exact coefficient of the original vacuum-defect period

Research date: 2026-10-29 UTC. Reference snapshot: `TheorySwampland/lin-pei-divisibility@edd7239f8a61783a03d6cfcba003655f43e8bae1`.

The complete original residue relation in [source-relation.md](source-relation.md) determines the scalar part of every weight-two descendant trace. This note solves that relation exactly. On the requested dyadic branch, the original selected period is an explicitly computed integer multiple of the original stress class. Consequently every genuinely physically graded character evaluates it to zero, independently of whether the character admits any endpoint Hasse lift.

This is an obstruction to the requested ordinary sphere-character realization. It does not prove that all sphere characters vanish, that the physical secondary cap vanishes, or that the Lin–Pei divisibility target is solved. No incoming correction, original dual, unit, creator endpoint, physical grade, or fixed clearing factor is changed.

## The actual period and its complete relation

Use the complete sphere complex
\[
C=C_\bullet^{\mathrm{sp}}(S;S^\vee,S),
\qquad H=H_1(C),
\]
with the original restricted dual, all Hasse relations, the diagonal-pole source, and both endpoint actions. Put
\[
P(q)=\sum_{m\ge0}d_mq^m,
\qquad d_m=\operatorname{rank}_R S_m,
\qquad d_m=0\quad(m<0).
\]
For an actual weight-two state \(a\in S_2\), retain
\[
q_a=[Q(a,1;\varphi_0)]\in H,
\qquad
\Theta_{k,a}=\sum_iQ(a_{-1}v_i,1;\varphi_i),
\]
where \(v_i,\varphi_i\) are the literal original coevaluation at grade \(k\).

For \(m\ge r\ge2\), define the original cycle class
\[
e_{r,m}(a)
=\left[\sum_iQ(v_i,r-1;\varphi_i\circ a_{1-r})\right],
\qquad v_i\in S_m,
\tag{V1}
\]
and set it to zero when \(m<r\). Its coefficients use only original primal modes and the original functional dual. In particular no inverse Gram matrix is inserted into (V1).

Under a genuine character, (V1) is the trace of \(a_{1-r}X_r\), where \(X_r(v)=v_{r-1}e\) is the actual positive-mode vacuum defect in the reconstructed extension. It is not the corresponding original mode acting on \(\mathbf1\).

The literal two-current proof in [source-relation.md](source-relation.md) gives, in the original \(H\),
\[
\boxed{
e_{r,k+r}(a)
=(-1)^r(r-1)d_kq_a
+\sum_{s=r}^{k}\binom{s-2}{r-2}e_{s,k}(a).
}
\tag{V2}
\]
It also retains the exact rectangular-coevaluation identity
\[
\boxed{e_{2,k+2}(a)=[\Theta_{k,a}].}
\tag{V3}
\]

For clarity, the source of (V2) is the complete normal-product collision with
\[
A=T^{[r-2]}a,\qquad A_{-1}=a_{1-r},
\]
using mode \(r-1\). The other negative-mode coefficients are
\[
A_{-j-1}=\binom{r+j-2}{r-2}a_{1-r-j}.
\]
The two possible nonzero positive-mode vacuum terms of \(A\) are
\[
A_{r-2}e=(-1)^rt_a,
\qquad
A_{r-1}e=(-1)^r(r-1)s_a,
\]
with \(t_a=a_0e\in S_1\otimes M\) and \(s_a=a_1e\). The complete current return is \(v\mapsto v_0t_a\). Its original coevaluation trace vanishes by the integral current-trace lemma in [theta-period-trace-source.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/edd7239f8a61783a03d6cfcba003655f43e8bae1/research/lin-pei-divisibility-3/work/theta-period-trace-source.md), equations (6)–(9). The source-relation companion supplies the direct residue primitive rather than inferring a boundary from a scalar trace alone.

No quasiprimary hypothesis on \(a\), no coefficient-module semisimplicity, and no endpoint distribution action are used in (V2).

## Exact solution over the original coefficient ring

Define the source-valued formal series
\[
E_{r,a}(q)=\sum_{m\ge r}e_{r,m}(a)q^m,
\qquad
F_a(x,q)=\sum_{r\ge2}E_{r,a}(q)x^{r-2}.
\]
The bound \(E_{r,a}\in q^rH[[q]]\) means that every coefficient of \(q\) in \(F_a\) is a polynomial in \(x\). All substitutions below are therefore well defined in the \(q\)-adic completion, including substitutions with constant term one in \(x\).

Multiplying (V2) by \(q^{k+r}\) and summing gives
\[
E_{r,a}
=q^r\left(
(-1)^r(r-1)P(q)q_a
+\sum_{s\ge r}\binom{s-2}{r-2}E_{s,a}
\right).
\tag{V4}
\]
The binomial theorem then gives one exact functional equation:
\[
\boxed{
F_a(x,q)=q^2F_a(1+qx,q)
+\frac{q^2P(q)}{(1+qx)^2}\,q_a.
}
\tag{V5}
\]
For the first term in (V4), the identity used here is
\[
\sum_{r\ge2}(-1)^r(r-1)y^{r-2}=(1+y)^{-2}.
\]

Let \(T_q(x)=1+qx\) and \([k]_q=1+q+\cdots+q^{k-1}\). Its \(k\)-fold iterate is
\[
T_q^{\circ k}(x)=[k]_q+q^kx.
\]
Iteration of (V5) to depth \(N\) gives
\[
F_a(x,q)
=q^{2N}F_a(T_q^{\circ N}(x),q)
+P(q)q_a\sum_{k=1}^{N}
\frac{q^{2k}}{([k]_q+q^kx)^2}.
\]
The first term tends to zero \(q\)-adically. Each displayed denominator has constant coefficient one. Taking the limit and extracting the coefficient of \(x^{r-2}\) proves
\[
\boxed{
E_{r,a}(q)
=(-1)^r(r-1)P(q)(1-q)^r
\left(\sum_{k\ge1}\frac{q^{rk}}{(1-q^k)^r}\right)q_a.
}
\tag{V6}
\]

All scalar series in (V6) belong to \(\mathbb Z[[q]]\). No positive integer, factorial, residue prime, Gram divisor, or original clearing factor has been inverted. Only formal power-series units with constant coefficient one are inverted.

Define the ordinary weight-two period series
\[
\Theta_a(q)=\sum_{k\ge0}[\Theta_{k,a}]q^k.
\]
Using (V3) and \(r=2\) in (V6) gives
\[
\boxed{
\Theta_a(q)
=P(q)(1-q)^2
\left(\sum_{k\ge1}
\frac{q^{2k-2}}{(1-q^k)^2}\right)q_a.
}
\tag{V7}
\]
The apparent \(q^{-2}\) in extracting \(E_{2,a}\) causes no negative powers: \(E_{2,a}\) begins at degree two. Equation (V7) is an equality in the original sphere homology, not merely an equality after a selected scalar observation.

## The closed coefficient of the canonical selected cycle

Now specialize to \(a=\omega\), and retain the exact selected weighting from the original incoming calculation:
\[
W_n=\frac D6\sum_{m=0}^{n-2}(n-m-1)\Theta_{m,\omega}.
\]
When \(n=1\), the sum is empty. The coefficient identity
\[
\sum_{m=0}^{n-2}(n-m-1)[\Theta_{m,\omega}]
=[q^{n-2}]\frac{\Theta_\omega(q)}{(1-q)^2}
\]
and (V7) give
\[
\boxed{
[W_n]=\beta_nq_\omega,
\qquad
\beta_n=\frac D6[q^n]\left(
P(q)\sum_{k\ge1}\frac{q^{2k}}{(1-q^k)^2}
\right).
}
\tag{V8}
\]

The expression is local over the original dyadic ring. On the requested branch \(D=2d\) with \(d\) odd, the factor \(D/6=d/3\) is already an element of \(R^\times\); this is the original selected factor, not an additional normalization. No assertion of its integrality at three is needed or made.

For an explicit integer formula, let \(\sigma_1(m)=\sum_{t\mid m}t\), and let \(\mathrm{d}(m)\) denote the number of positive divisors of \(m\). The notation \(\mathrm d\) here is distinct from the graded rank \(d_m\). Expanding the actual Lambert series gives
\[
\sum_{k\ge1}\frac{q^{2k}}{(1-q^k)^2}
=\sum_{k\ge1}\sum_{t\ge2}(t-1)q^{kt}
=\sum_{m\ge2}\bigl(\sigma_1(m)-\mathrm d(m)\bigr)q^m.
\tag{V9}
\]
Thus the coefficient in the original source identity is
\[
\boxed{
\beta_n=\frac D6\sum_{m=2}^{n}
\bigl(\sigma_1(m)-\mathrm d(m)\bigr)d_{n-m}\in R.
}
\tag{V10}
\]
This is a closed formula using the original graded dimensions. It does not replace the physical secondary cap or compute a new value by assignment. It computes which multiple of the pre-existing stress class the original period actually represents.

## Exact dyadic parity reduction

The original full residue complex has the actual Virasoro boundary
\[
d_2\left(z_2^2\omega\otimes\omega
\otimes\varphi_0\otimes\mathbf1\right)
=2Q(\omega,1;\varphi_0),
\]
so
\[
2q_\omega=0\quad\text{in }H.
\tag{V11}
\]
Consequently the integer coefficient in (V10) can be reduced modulo two. This reduction is valid also for a ramified dyadic DVR: (V11) is the literal annihilation by the integer two, not an assumption that \(R/2R\) is a field.

Modulo two,
\[
\frac{q^{2k}}{(1-q^k)^2}
\equiv\frac{q^{2k}}{1-q^{2k}}.
\]
The coefficient of \(q^{2h}\) in the sum on the right is \(\mathrm d(h)\), which is odd exactly when \(h\) is a square. This follows by pairing every divisor \(a\) with \(h/a\); the only unpaired divisor is \(\sqrt h\). Hence
\[
\boxed{
\sum_{k\ge1}\frac{q^{2k}}{(1-q^k)^2}
\equiv\sum_{a\ge1}q^{2a^2}\pmod{2\mathbb Z[[q]]}.
}
\tag{V12}
\]
Equivalently, \(\sigma_1(m)-\mathrm d(m)\) is odd exactly when \(m\) is twice a positive square.

On the hard branch, \(D/6=d/3\equiv1\pmod{2R}\), because \(d\) and three are odd integers. Combining (V8), (V11), and (V12) gives the particularly short exact source identity
\[
\boxed{
[W_n]
=\left(\sum_{\substack{a\ge1\\2a^2\le n}}
d_{n-2a^2}\right)q_\omega
\quad\text{in }H.
}
\tag{V13}
\]
Only finitely many original grades occur. The equality holds in \(H\), although the displayed integer coefficient need only be evaluated modulo two. No claim that \(q_\omega\) itself is zero is included.

## Consequence for an actual Bockstein primitive

Suppose an actual original-source pair is supplied,
\[
c_{\mathrm{phys}}:C_2\longrightarrow R,
\qquad f:C_1\longrightarrow K,
\qquad fd_2=c_{\mathrm{phys}},
\]
with all unit and Hasse relations respected. Its character satisfies the forced identity
\[
\boxed{\chi(W_n)=\beta_n\chi(q_\omega).}
\tag{V14}
\]
This follows from the actual residue relation, not from a choice of cochain normalization or from a torsion exponent assumption.

Therefore the physical-grading requirement \(\chi(q_\omega)=0\) forces \(\chi(W_n)=0\) for every such pair. On odd \(n\), \(D=2d\) with \(d\) odd, the required physical half-value
\[
\frac{n^2D^2}{24}
=\frac{n^2d^2}{6}
=\frac{n^2d^2/3}{2}\notin R
\]
is nonzero in \(K/R\). Thus the two requested values cannot simultaneously be values of an ordinary physically graded sphere character on the fixed original cycle.

If the integer in (V13) is even, \(W_n\) itself is zero in \(H\). If it is odd, \(W_n=q_\omega\). The latter case leaves a possible nonphysical grading-defect character; it does not supply the physically graded one. In particular no assumption that the entire candidate character is killed by two is needed: (V14) holds for arbitrary coefficient modules and arbitrary annihilator exponents.

The companion's direct two-current construction supplies an actual primitive for \(W_n-\beta_nq_\omega\). Applied to that primitive, the equation \(fd_2=c_{\mathrm{phys}}\) says that its complete integral physical evaluation must agree with \(f(W_n)-\beta_nf(q_\omega)\). If a proposed incoming calculation instead gives a half-unit for this difference, at least one original residue, endpoint, Hasse, or integrality condition has failed. Increasing a denominator-clearing factor cannot change this test on the fixed source.

## Scope of the route change

The result concerns the original **scalar contraction** of the complete weight-two descendant period. A genuine nonzero vacuum-defect character on other original cycles is not excluded. In particular the full nonconformal and matrix-decorated incoming data cannot be discarded merely because their final undecorated trace satisfies (V8).

The next original-source comparison must retain any extra current and transport-contact terms produced before taking that scalar contraction, and compute their complete physical evaluation. This note neither changes the homological degree of the sought datum nor identifies the existing degree-one secondary cap with an ordinary sphere period. The original secondary cap remains the separate nonzero physical observation computed in the reference repository.

The older rational-shear and torsion-free lattice strategies do not resolve this incompatibility. Their exact creation-mode obstruction was already proved in [holomorphic-vacuum-nullhomotopy.md](https://github.com/TheorySwampland/lin-pei-divisibility/blob/edd7239f8a61783a03d6cfcba003655f43e8bae1/research/lin-pei-divisibility-3/work/holomorphic-vacuum-nullhomotopy.md); it is not claimed as a new result here. More significantly, even a new non-inner positive-mode construction would still obey (V14) if it defines a genuine character on this complete original complex.

No universal \(\mathcal T_2=nD^2/12\) integrality statement or proof of \(12\mid nD\) follows. The achieved result is the exact source obstruction, with its closed coefficient and dyadic parity formula, which prevents further attempts from searching for the incompatible pair of character values on this particular scalar carrier.
