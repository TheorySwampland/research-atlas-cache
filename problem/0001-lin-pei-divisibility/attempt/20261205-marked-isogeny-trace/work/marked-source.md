# Marked functions from VOA insertions

Let \(P=Z_V\), \(c=24n\), and retain \(d=\ell+1\), \(U_\ell=t+\kappa_\ell\), \(\operatorname{Tr}_\ell U_\ell=j\) from the [trace-ideal calculation](trace-ideal.md). We construct integral modular functions on the marked curves from three kinds of additional VOA data. The charge or component-stress source also obeys a tensor product rule when the chosen data are added on the two factors.

## A weight-two insertion

Suppose \(m\in\mathbb Z\) and an actual weight-two weakly holomorphic full-level form \(W\) with integral Fourier coefficients is supplied such that

\[
W\equiv-mP\pmod {12}
\]

coefficientwise. The form \(H=W/(\theta j)\) belongs to \(\mathbb Z[j]\). Indeed \(W\,dq/q\) descends over \(\mathbb C\) to a differential regular away from the cusp on the coarse \(j\)-line. In a coarse coordinate at an elliptic point an invariant regular differential remains regular, by the stabilizer transformation of its coefficient. Dividing by \(dj\) gives a polynomial. The leading coefficient of \(\theta j\) is \(-1\) at exponent \(-1\), so formal division gives integral Laurent coefficients. Triangular subtraction of integral powers of \(j\) gives integral polynomial coefficients. Since \(E_4,E_6\) are both \(1\bmod12\), we have \(\theta j=-jE_6/E_4\equiv-j\bmod12\). Laurent expansion is injective for polynomials in \(j\) even modulo 12, by the unit leading term. Therefore

\[
jH\equiv mP\pmod {12\mathbb Z[j]},\qquad
G_\ell=U_\ell H+\frac{mP-jH}{d}\in B,\qquad
\operatorname{Tr}_\ell G_\ell=mP .
\tag{1}
\]

Integrality precedes selection of a Fourier constant. At prime \(p\) one can combine marked functions for indices \(m_i\) by \(R=\mathbb Z_{(p)}\)-linear combination, including the function \(P\) itself of trace \(dP\). This realizes \(nP\) if \(n\in(d,m_1,\ldots,m_s)R\).

### A component of the stress tensor

Suppose \(\omega=e+f\) is a sum of commuting Virasoro vectors, with central charge \(c_e\) for \(e\). Take an integer \(s>0\) such that all graded traces of \(sL_0^e\) are integral and \(m=sc_e/2\in\mathbb Z\). Integral spectrum of \(sL_0^e\) suffices. Define

\[
W_e=12s\,\operatorname{Tr}_V\!\big((L_0^e-c_e/24)q^{L_0-n}\big).
\]

The state \(e-(c_e/c)\omega\) is primary of weight two, and the shifted total-stress trace is \(\theta P\). This proves weight-two modularity of \(W_e\) with the ordinary \(SL_2(\mathbb Z)\) character. The unshifted term has coefficients divisible by 12, so (1) applies. In tensor products the two partial Hamiltonians add, and with a common scale \(s\), \(W,H,G_\ell\) all satisfy the Leibniz rule with the ordinary characters as scalar factors. For \(e=\omega,s=1\) the index is \(12n\), giving no new divisor. For a single Ising component one may take \(s=16,c_e=1/2\), giving index 4, a unit at three. For a grading-preserving, ambient-quasiprimary copy of the rational \(U_{3A}\), one may take \(s=35,c_e=58/35\), giving index 29. It supplies the desired marked function at both primes, including when \(V_1=0\). These subclasses already satisfy the arithmetic prediction by the earlier critical-grade argument. The output here is the entire marked modular function. [Earlier proof and spectral hypotheses](https://github.com/TheorySwampland/lin-pei-divisibility/blob/edd7239f8a61783a03d6cfcba003655f43e8bae1/research/lin-pei-divisibility/work/conformal-factor.md) · [Zhu modularity for insertions, Dong–Mason §3](https://arxiv.org/html/math/0201318)

In particular, attempting to divide the total-stress construction by 12 to get the desired index \(n\) gives
\[
\frac{G_\ell(\omega)}{12}=U_\ell P'+\frac{nP-jP'}{d}.
\]
On the actual \(c=48\) lattice character \(P=j^2-958j\), the last numerator is \(-958j\). This expression fails integrality at both marked levels. A marked conformal component of the very same theory behaves differently. For the stress of one \(E_8\) factor its character is \(s_8=j^{1/3}\), so \(W_e=12P\,\theta s_8/s_8=4(\theta j)P/j\) and \(H_e=4(j-958)\). This explicitly exhibits the integral function for the component index four.

### The charge moment

Let \(\phi(\tau,z)=\sum c(a,r)q^a y^r\) be an integral, weight-zero, weakly holomorphic full-level Jacobi trace of integral index \(m\) with trivial character and \(\phi(\tau,0)=P\). An actual semisimple current with integral zero-mode spectrum and norm \(2m\) supplies such a trace under the VOA hypotheses. Put

\[
K=\tfrac12\sum r^2c(a,r)q^a,\qquad W_h=12K-mE_2P .
\]

Evenness in \(z\) pairs opposite charges, so \(K\) is integral. Differentiating the Jacobi transformation twice gives a weight-two form \(W_h\) because the inhomogeneous term of the charge moment cancels that of \(mE_2P\). Since \(E_2\equiv1\bmod 12\), formula (1) constructs both lifts. For diagonal charges in a tensor product the cross term of the moment vanishes by evenness. Thus \(G_\ell\) satisfies the tensor product rule **for the chosen charges**. The underlying index divisibility agrees with the previous Jacobi specialization theorem. [Krauel–Mason, Theorem 2](https://arxiv.org/html/1103.0994v1) · [Previous Jacobi criterion](https://github.com/TheorySwampland/lin-pei-divisibility/blob/edd7239f8a61783a03d6cfcba003655f43e8bae1/research/lin-pei-divisibility-3/work/jacobi-extraction.md)

For an explicit comparison take \(V_{M_1\oplus E_8^2}\) with \(P=j^2-958j\), one of the [three lattice witnesses](stress-obstruction.md#three-lattice-witnesses-at-charge-48). A root \(h\) in either \(M_1\) or an \(E_8\) factor has index one. Their \(q^{-1}\) coefficients of \(K\) are 4 and 60, respectively. In \(M_1\) only the two opposite roots contribute. In \(E_8\) Weyl symmetry gives \(\sum_{\alpha\text{ root}}\alpha\otimes\alpha=60\,\mathrm{Id}\). The vacuum charge vanishes. Using \(\dim V_1=530\), division by \(\theta j\) determines the polynomial \(H=j-238-12[q^{-1}]K\), of degree one. Thus \(H_M=j-286,\ H_E=j-958\). Two orthogonal roots in different \(E_8\) factors give index \(2=n\), as do one root of \(M_1\) and one of \(E_8\). Their respective \(G_\ell\)'s differ, in the order \((M_1,E_8)-(E_8,E_8)\), by

\[
672\left(U_\ell-\frac{j}{d}\right).
\]

This is a nonzero integral function of trace zero at both levels. The same VOA admits distinct marked functions, measured here on its actual charge spaces.

## A finite symmetry without currents

Suppose \(g\) is an actual type-zero automorphism of prime order \(\ell=2,3\) and that the cyclic-orbifold positivity hypotheses hold. Take the standard compatible normalization of twisted traces, and denote the orbifold by \(V'\). Then for the untwisted twining trace \(F_g=\operatorname{Tr}_V(gq^{L_0-n})\),

\[
(\ell-1)\operatorname{Tr}_\ell F_g=\ell Z_{V'}-Z_V .
\tag{2}
\]

The type-zero torus traces over all pairs of powers sum to \(\ell Z_{V'}\) by projection onto the actual extension. The zero pair contributes \(Z_V\). Each nonzero line in \(\mathbb F_\ell^2\) contributes \(\ell-1\) identical functions, because its generators differ only by sign and weight-zero modular covariance identifies a pair with its negative. These lines are the \(\Gamma_0(\ell)\) cosets. The invariant pairing makes the order-three twining coefficients rational integers by opposite-eigenvalue pairing. The order-two spectrum already has integral eigenvalues. The twining function is holomorphic in the upper half-plane with poles allowed only at the cusps. Its Laurent polynomial in \(t\) has integral coefficients by successive subtraction at infinity, where \(t=q^{-1}+O(1)\) is an integral Laurent unit. This proves the claimed integral transfer. [Cyclic modular data and extension, §5](https://arxiv.org/html/1507.08142v3#S5) · [Earlier critical-coefficient transfer](https://github.com/TheorySwampland/lin-pei-divisibility/blob/edd7239f8a61783a03d6cfcba003655f43e8bae1/research/lin-pei-divisibility-3/work/undoubled-residue-transfer.md)

Along a chain of \(k\) such steps at one level with equal endpoint characters \(P_k=P_0\), multiply (2) at step \(i\) by \(\ell^i\) and telescope. The function

\[
\frac{\sum_{i=0}^{k-1}\ell^i F_{g_i}}{1+\ell+\cdots+\ell^{k-1}}
\]

has trace \(P_0\). For odd \(k\) the denominator is a unit at the working prime for each of the two levels. This yields an actual marked lift for a supplied odd chain, with no assumed bound on the starting critical grade. An inverse edge followed immediately by its reverse has even length. The construction requires an actual odd chain.

The Monster VOA illustrates marked realization with \(V_1=0\). Its \(2A,3A\) twining traces are \(t+24+4096/t\) and \(t+12+729/t\), respectively. To see their Fricke normalization, observe that \(t\) is exchanged with \(4096/t\) or \(729/t\) by the Fricke involution, and the constants cancel the Fourier constant at infinity. The moonshine theorem identifies them with the actual class traces. The monic polynomials give \(\operatorname{Tr}_2(1/t)=-3/256\), \(\operatorname{Tr}_3(1/t)=-4/81\). In both cases the trace of the stated twining function is exactly \(j-744\). On the \(n\)-fold tensor power, summing over the distinguished factor gives \(n(j-744)^{n-1}F_g\) of trace \(n(j-744)^n\). These formulas use internal symmetry of the chosen VOA. They do not supply a canonical insertion on a VOA with only its unmarked vacuum character available. [Borcherds, monstrous moonshine](https://math.berkeley.edu/~reb/papers/monster/monster.pdf) · [Fricke classes \(pA\)](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/2086-09.pdf)
