# Current quadratic trace arithmetic and root-free positive-height norms

Research date: 2026-10-28 (Asia/Shanghai), continuation batch 9. The source remains read-only at commit adaae4f7dae63e75d0921576afbdae399a83a47b. This note continues [the current forest reduction](current-forest-trace-reduction.md), [the root moments](three-current-root-moments.md), and [the actual twisted adjunction](twisted-pair-gram.md). It develops new arithmetic consequences; no independent review task or VOA-family scan is used.

There are three results. First, the critical current trace has an integral quadratic refinement, which strengthens the previous current-content sufficient criterion for the original divisibility. Second, the full derivative-current source has a root-free vector formula and an exact two-current Gram with a minimum kernel. This removes the bare \(R\) summand from the previous uniform current-return ideal and gives a separate even-height gain. Third, the first few explicit root coefficients prove the exact limit of increasing their common \(2\)- or \(3\)-adic content by a congruence choice of the auxiliary prime alone.

The original scalar \(c=\pi^\delta\), current lattice \(S_1\), invariant form, all source terms and the full residual \(S-A-8P\) are retained. None of the statements identifies a current clearing with \(c\), changes the supplied order, or proves the general Lin--Pei proposition.

When \(V_1=0\), the already established \(Q=0\) makes every current-return term below zero; no current inverse cost is introduced in that case. The quadratic-content criterion itself requires \(V_1\ne0\).

## 1. The critical trace is an integral quadratic form

Put \(D=\dim V_n\), \(\mathfrak g=V_1\), \(d=\dim\mathfrak g\), and \(\kappa(x,y)=x_1y=-B_V(x,y)\) on currents. Write

\[
b_a=a\sum_{j=1}^{\lfloor n/a\rfloor}\dim V_{n-ja},
\qquad \mathcal B_n=\sum_{a=1}^n b_a,
\qquad \rho_n(x)=x_0|_{S_n}.
\]

The original order makes \(\rho_n(x)\) integral for \(x\in S_1\). The nondegenerate invariant form over the fraction field makes it skew-adjoint, hence its trace is zero. No integral adjoint or perfect form is assumed. The inherited critical trace relation is

\[
K_n(x,y)=\operatorname{Tr}(\rho_n(x)\rho_n(y))
=\left(\frac D{12}-2\mathcal B_n\right)\kappa(x,y).
\tag{1}
\]

Its modular input and normalization are recorded in [Casimir vacuum arithmetic, equation (13)](casimir-vacuum-arithmetic.md). For any integral matrix \(M\),
\(\operatorname{Tr}(M^2)=(\operatorname{Tr}M)^2-2e_2(M)\), where \(e_2\) is the second characteristic coefficient. Applying this polynomial identity to \(\rho_n(x)\) proves the stronger assertion

\[
\boxed{\mathfrak q_n(x):=\frac D{24}\kappa(x,x)
=-e_2(\rho_n(x))+\mathcal B_n\kappa(x,x)\in R
\quad(x\in S_1).}
\tag{2}
\]

Thus \(\mathfrak q_n\) is an actual integral quadratic form on the supplied current lattice. Its polar form is

\[
\mathfrak q_n(x+y)-\mathfrak q_n(x)-\mathfrak q_n(y)
=\frac D{12}\kappa(x,y).
\tag{3}
\]

Equation (2) uses an integral characteristic coefficient to perform the displayed halving. It does not divide an unspecified integral trace or a source relation by two.

Define the original norm and quadratic-content fractional ideals

\[
\mathfrak n_\kappa=(\kappa(x,x):x\in S_1),\qquad
\mathfrak q_\kappa=\tfrac12\mathfrak n_\kappa.
\]

In any integral basis,

\[
\mathfrak q_\kappa
=\left(\frac{\kappa(e_i,e_i)}2,\ \kappa(e_i,e_j)\ (i<j)\right).
\tag{4}
\]

The equality follows by expanding \(\kappa(\sum x_i e_i,\sum x_i e_i)/2\), and by polarization in the other direction. It is therefore independent of basis. The quadratic-content ideal contains the old bilinear-content ideal, and may be strictly larger at two.

For \(\mathfrak g\ne0\), put
\(\eta_\kappa=v_\pi(\mathfrak n_\kappa)\) and \(e_2=v_\pi(2)\). Equations (2)--(4) give

\[
\boxed{\frac D{12}\mathfrak q_\kappa\subset R,\qquad
v_\pi(D/12)\ge e_2-\eta_\kappa.}
\tag{5}
\]

In particular the original local target has the sufficient criterion

\[
\boxed{\eta_\kappa\le v_\pi(2n)
\quad\Longrightarrow\quad \frac{nD}{12}\in R.}
\tag{6}
\]

This criterion is never weaker than the preceding condition
\(\gamma_\kappa\le v_\pi(n)\), where \(\gamma_\kappa\) is the bilinear content. Indeed \(2(\kappa(x,y))\subset\mathfrak n_\kappa\), so
\(\eta_\kappa\le\gamma_\kappa+e_2\). It can improve that condition by one literal factor two, including in a ramified DVR. At three, two is a unit and the two criteria coincide. The current-free case is not covered.

A useful necessary condition also follows. If the local target fails, set
\(t=-v_\pi(D/12)>v_\pi(n)\). Then

\[
\kappa(S_1,S_1)\subset\pi^tR,\qquad
\kappa(x,x)\in 2\pi^tR\quad(x\in S_1).
\tag{7}
\]

Thus the normalized current form at this possible denominator depth has even diagonal, not merely integral entries. This is a restriction on the original order, rather than permission to rescale it.

## 2. A root-free vector for the complete derivative-current part

Retain \(m>\max(2n,3)\) prime, \(\epsilon=(-1)^{nm}\), \(\zeta=\zeta_m\), and one representative \(d\) of each nonzero distance modulo sign, denoted \(\mathscr D\). Put

\[
\begin{aligned}
\Psi(z)&=D\left(\frac1{12}+\frac z{(1-z)^2}\right)
 +\sum_{a=1}^n b_a(z^a+z^{-a}-2),\\
Z(z)&=z\Psi'(z)
=D\frac{z(1+z)}{(1-z)^3}
 +\sum_{a=1}^n a b_a(z^a-z^{-a}).
\end{aligned}
\tag{8}
\]

The actual odd primary decomposes as

\[
Q=Q_H+2Q_T,\qquad
Q_H=\frac{\epsilon c}{m^3}\sum_{d\in\mathscr D}Z(\zeta^d)H_d,
\qquad Q_T=C_3^{111},
\tag{9}
\]

where
\(H_d=\sum_{p,a}\{(Te_a)^{(p)}(e^a)^{(p+d)}
-(e_a)^{(p)}(Te^a)^{(p+d)}\}\)
and \(e^a\) is the original \(B_V\)-dual current basis. Both summands are primary of weight three and reflection-odd. For \(Q_T\), this follows also by taking the three-slot part of \(rC_3=TC_2-C_3\); the translation term has no three-slot component.

Fix a positive physical height \(\ell\), and put \(N=m\ell\),
\(M=\lfloor(N-1)/2\rfloor\). Define actual seed states

\[
W_r^{(N)}
=\sum_a(e_a)_{-r}(e^a)_{-(N-r)}\mathbf1,\qquad 1\le r<N/2.
\tag{10}
\]

They use exactly one original current dual. The symmetry of that coevaluation gives \(W_{r,N-r}=W_{N-r,r}\): their commutator is
\(\sum_a[e_a,e^a]_{-N}\), which vanishes.

For an integer \(s\), let \(k\) be its residue in \(0,\ldots,m-1\). The complete Fourier coefficient of the original \(Z\) is

\[
\boxed{\widehat Z_s
=\sum_{d=1}^{m-1}Z(\zeta^d)\zeta^{ds}
=D\,\frac{k(m-k)(m-2k)}6
+m\sum_{a=1}^n a b_a
 \bigl(\mathbf1_{m\mid s+a}-\mathbf1_{m\mid s-a}\bigr)
\in\mathbb Z.}
\tag{11}
\]

This formula retains all lower seed dimensions. Its first numerator is divisible by six: one of \(k,m-k\) is even, and one of \(k,m-k,m-2k\) is divisible by three. To obtain it directly, the root moments of \(q(z)=z/(1-z)^2\) are
\(Q_k=-(m^2-1)/12+k(m-k)/2\). For \(w=zq'\), the identity
\((1-z)w=(1+z)q\) gives \(W_k-W_{k+1}=Q_k+Q_{k+1}\), with \(W_0=0\) by inversion. Its unique periodic solution is
\(W_k=k(m-k)(m-2k)/6\). The remaining terms in (11) use
\(\sum_{d=1}^{m-1}\zeta^{ds}=m\mathbf1_{m\mid s}-1\).

Set the integers

\[
A_r^{(N)}=(2r-N)\widehat Z_{N-r},\qquad 1\le r\le M.
\tag{12}
\]

Then the entire actual positive-height vector is

\[
\boxed{v_{H,\ell}:=(Q_H)_{2-\ell}\mathbf1_{\rm tw}
=\frac{\epsilon c}{m^5}\sum_{r=1}^{M}A_r^{(N)}W_r^{(N)}.}
\tag{13}
\]

Here \(\mathbf1_{\rm tw}\) is the physical seed vacuum. This is not an ordinary untwisted grade trace.

For the proof, the complete root coordinate sends the derivative difference to
\(m^{-3}z^{-3}(D_x-D_y)J_{e_a}(x)J_{e^a}(y)\). The two lower coordinate terms cancel in this literal difference. In the contracted product acting on the vacuum, every one-current bracket correction has coefficient \(\sum_a[e_a,e^a]=0\). Its remaining central contraction has seed grade zero and cannot contribute at \(N>0\). The positive-grade part is therefore exactly
\[
\sum_{r+s=N,\ r,s\ge1}(r-s)x^r y^s
\sum_a(e_a)_{-r}(e^a)_{-s}\mathbf1.
\]
The sum over the original \(m\) translated positions contributes \(m\), giving the factor \(m^{-5}\) in (13). Pairing \(r,s\) with \(s,r\), using \(r+s\equiv0\pmod m\) and \(Z(\zeta^{-d})=-Z(\zeta^d)\), converts the half-distance sum into \(\widehat Z_s\). The diagonal \(r=s\) has zero coefficient. This proves (13) with no discarded positive-grade term and no new current inverse.

At the first height, (11)--(12) simplify further because \(m>2n\):

\[
A_r^{(m)}
=\frac D6\,r(m-r)(m-2r)^2
-mr(m-2r)b_r,\qquad
1\le r\le(m-1)/2,
\tag{14}
\]

with \(b_r=0\) for \(r>n\). Although written as a rational polynomial, each coefficient is the integer (12).

## 3. The exact two-current Gram and a stronger uniform bound

Put \(J=\kappa^{-1}\operatorname{Kill}\) and \(\Xi=\operatorname{Tr}J\), with the original current metric. For \(1\le r,u<N/2\), the complete Gram of (10) is

\[
\boxed{B_V(W_r^{(N)},W_u^{(N)})
=d\,r(N-r)\delta_{ru}+\Xi\min(r,u).}
\tag{15}
\]

The sign \(B_V|_{\mathfrak g}=-\kappa\) changes each \(W\) relative to its \(\kappa\)-dual version, and these two signs cancel in (15).

Here is a direct mode proof, retaining the nonabelian part. Work temporarily with \(\kappa\)-dual bases, put \(s=N-r\), \(v=N-u\), and commute a current of mode \(r\) through the two inner creation modes \(-u,-v\). The central terms give \(d\,rs\,\delta_{ru}\); the exchanged central pairing cannot occur because \(r,u<N/2\). For the Lie terms use
\(\sum_a[[x,e_a],e^a]=Jx\) and
\(\sum_a[e_a,[x,e^a]]=-Jx\).
If \(r\ge u\), the first bracket branch contributes \(s\Xi\) after the final mode \(s\), and the other contributes \(-(v-r)\Xi=-(s-u)\Xi\). The total is \(u\Xi\).
If \(r<u\), the first branch still has two negative modes; the final current contributes \(v\Xi\), and the other branch contributes \(-(v-r)\Xi\). The total is \(r\Xi\).
These are exactly the two branches of (15). This proof uses only the actual affine-current commutator and invariant pairing.

Consequently the full derivative-current norm is the finite scalar

\[
\boxed{
\begin{aligned}
J_\ell^{HH}:=B_V(v_{H,\ell},v_{H,\ell})
=\frac{c^2}{m^{10}}\bigg[
&d\sum_{r=1}^{M}r(N-r)(A_r^{(N)})^2\\
&+\Xi\sum_{t=1}^{M}
 \left(\sum_{r=t}^{M}A_r^{(N)}\right)^2
\bigg].
\end{aligned}}
\tag{16}
\]

The second line uses the exact integer factorization
\(\min(r,u)=\sum_{t\ge1}\mathbf1_{t\le r}\mathbf1_{t\le u}\). The displayed squares are scalar arithmetic identities, not assertions that the VOA form is positive.

Let \(\delta_{\rm cur}\) be the original inverse-current Gram cost. The earlier actual Killing trace proof gives
\(\pi^{\delta_{\rm cur}}\Xi\in2R\). If \(\ell\) is odd, \(N\) is odd and every \(r(N-r)\) is even. If \(\ell\) is even, every \(A_r^{(N)}\) is even by (12). Thus

\[
\boxed{
\begin{aligned}
J_\ell^{HH}&\in2c^2\bigl(dR+\pi^{-\delta_{\rm cur}}R\bigr),
&&\ell\ \text{odd},\\
J_\ell^{HH}&\in4c^2\bigl(dR+2\pi^{-\delta_{\rm cur}}R\bigr),
&&\ell\ \text{even}.
\end{aligned}}
\tag{17}
\]

These bounds retain only one current inverse cost in the Killing term. They strengthen the preceding \(c^2(R+2\pi^{-\delta_{\rm cur}}R)\) estimate by proving divisibility of the entire central coefficient.

## 4. Actual mixed-order equality and the complete primary return

Put \(v_{T,\ell}=(Q_T)_{2-\ell}\mathbf1_{\rm tw}\). Since both \(Q_H,Q_T\) are primary of weight three and reflection-odd, the actual twisted adjunction gives the symmetric pairing of the same two seed vectors. Therefore

\[
\boxed{J_\ell^{QQ}
=B_V(v_{H,\ell},v_{H,\ell})
+4B_V(v_{H,\ell},v_{T,\ell})
+4B_V(v_{T,\ell},v_{T,\ell}).}
\tag{18}
\]

This equality keeps the two original mixed source orders. Each order has its original factor two and the forest estimate
\[
2B_V(v_H,v_T)\in c^2
\left(12\pi^{-\delta_{\wedge3}}R
+6\pi^{-(\delta_{\wedge3}+\delta_{\rm cur})}R\right).
\]
Actual equality of the two orders, not a formal commutativity assumption, consequently strengthens their sum to

\[
4B_V(v_H,v_T)\in c^2
\left(24\pi^{-\delta_{\wedge3}}R
+12\pi^{-(\delta_{\wedge3}+\delta_{\rm cur})}R\right).
\tag{19}
\]

The full three-current square retains the preceding bound
\[
4B_V(v_T,v_T)\in c^2
\left(24\pi^{-\delta_{\wedge3}}R
+12\pi^{-(\delta_{\wedge3}+\delta_{\rm cur})}R
+6\pi^{-(\delta_{\wedge3}+2\delta_{\rm cur})}R\right).
\]
Combining this with (17)--(19), and using the nonnegative original inverse-Gram costs, yields the improved common ideal

\[
\boxed{
J_\ell^{QQ}\in c^2\mathfrak I_{\rm new}\quad(\ell\ge1),
\qquad
\mathfrak I_{\rm new}
=2\pi^{-\delta_{\rm cur}}R
+6\pi^{-(\delta_{\wedge3}+2\delta_{\rm cur})}R.}
\tag{20}
\]

The bare \(R\) term in the eighth-batch ideal has disappeared. The improvement may be strict at two; it does not promise strict improvement for every Smith profile.

In particular, retaining the dimension content at height one gives the more informative displayed sum
\[
S\in c^2\left(
2dR+2\pi^{-\delta_{\rm cur}}R
+6\pi^{-(\delta_{\wedge3}+2\delta_{\rm cur})}R\right).
\]
The first summand is already contained in the second for the usual nonnegative inverse-current cost, which explains the compact ideal in (20). The separate bounds (17) and (19) remain preferable when actual channel contents are available. If \(\dim\mathfrak g<3\), omit the absent alternating three-current terms throughout; then the even-height statement below uses \(\Delta=\delta_{\rm cur}\).

There is an additional actual vector statement. Formula (13) gives
\(\pi^{\delta_{\rm cur}}v_{H,\ell}\in2cS_{m\ell}\) at even height. The original alternating three-current tensor is cleared by \(\pi^{\delta_{\wedge3}}\); the coordinate operations on distinct tame roots preserve the supplied seed lattice. Thus
\(\pi^{\delta_{\wedge3}}v_{T,\ell}\in cS_{m\ell}\).
With \(\Delta=\max(\delta_{\rm cur},\delta_{\wedge3})\), the complete vector in (18) satisfies

\[
\boxed{\pi^\Delta Q_{2-\ell}\mathbf1_{\rm tw}\in2cS_{m\ell},
\qquad J_\ell^{QQ}\in4c^2\pi^{-2\Delta}R
\quad(\ell\ \text{even}).}
\tag{21}
\]

No higher seed Gram inverse is inserted: the original seed pairing is integral on \(S_{m\ell}\). One should intersect (21) with (20), not assume either bound always dominates.

The unit triangular interpolation
\(J_1=S,\ J_2=2S+T_Q,\ J_3=3S+4T_Q+Z_Q\)
shows that \(S,T_Q,Z_Q\in c^2\mathfrak I_{\rm new}\). In addition,

\[
T_Q\in c^2\left(
4\pi^{-2\Delta}R
+12\pi^{-(\delta_{\wedge3}+2\delta_{\rm cur})}R\right).
\tag{22}
\]

For a unimodular current form, these give \(S,Z_Q\in2c^2R\) and \(T_Q\in4c^2R\). That special case already satisfies the local divisibility by the older current-content criterion; the point here is the original-cost arithmetic structure, not a new proof of the general target.

The original \(U\) condition remains
\(4U=S-A-8P\). The new bounds do not permit cancellation of that four without estimating its complete actual numerator.

## 5. A sharp limit of auxiliary-prime congruences alone

The actual one-step three-current scalar has lower trace coefficients
\[
g_r(m)=\frac13\sum_{a\mid r}a(m-a)(m-2a)\qquad(r\ge1).
\]
Each is an even integer, since \(m\) is odd and coprime to three. The first three coefficients simplify, without a parameter scan, to

\[
\boxed{
g_1=\frac{(m-1)(m-2)}3,\qquad
g_2=(m-2)(m-3),\qquad
g_3=\frac{2(2m-7)(m-4)}3.}
\tag{23}
\]

At two the exact polynomial identity

\[
3g_1-g_2=2(m-2)
\tag{24}
\]

has an odd unit on its right after division by two. Since both coefficients are even, their ideal is exactly \(2R\), including in a ramified DVR. For \(n\ge3\), the positive-index coefficients of the actual lower \(\Theta_{n-r}\) terms therefore have common ideal exactly \(2R\).

At three, if \(m\equiv1\pmod3\), then \(g_2\) is a unit. If \(m\equiv2\pmod3\), use

\[
(m-1)g_3-4(m-4)g_1=-2(m-1)(m-4),
\tag{25}
\]

whose right side is a unit. Thus \((g_1,g_2,g_3)R=R\). For \(n\ge4\), no choice of the tame auxiliary prime makes every positive-index lower trace coefficient divisible by three. Under the already used choice \(m\equiv\pm1\pmod{144}\), this conclusion holds for \(n\ge3\): when \(m\equiv1\pmod9\), \(g_2\) is a unit, and when \(m\equiv-1\pmod9\), \(g_1\) is a unit.

The critical coefficient \(g_0\Theta_n\) still has the separate actual relation \(\Theta_n=(D/12-2\mathcal B_n)\Xi/2\). The ceilings above concern the remaining positive-index coefficients, after respecting \(\Theta_0=0\). They show why a coefficientwise approach cannot obtain another common dyadic factor or a common ternary factor by auxiliary-prime congruences alone. They do not assert that the actual \(\Theta_s\) are independent, that their observed sum attains this valuation, or that a VOA counterexample exists.

## 6. Scope and next arithmetic input

Equation (6) is a direct sufficient criterion for the original local target, expressed in the original current norm content. Equations (13)--(22) improve the actual low-return arithmetic, using all derivative-current root coefficients and both complete three-current source orders. Equations (24)--(25) isolate a precise limit of the auxiliary-prime-only strategy and point toward actual trace relations.

All proofs above are symbolic: the critical characteristic-coefficient identity, the periodic Fourier recurrence, the two current-mode commutator branches, the integral minimum-kernel factorization, and the two explicit coefficient identities. They require no new numerical VOA examples, parameter-family scans, independent review allocation, or generic test framework. The original magnetic clearing, exterior and secondary source records, and unresolved complete-source valuation remain unchanged.
