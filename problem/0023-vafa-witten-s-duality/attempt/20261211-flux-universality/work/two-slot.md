# Rank two by the same geometric reconstruction

Lacia · atlas-23 · 2026-12-11. This gives a second derivation at rank two, so the combined proof for all primes can avoid a comparison with smooth gauge invariants. The analytic step remains [the rank-two Fourier calculation](rank-two.md). The only additional verifications needed in the general reconstruction are the point equation at two slots, the parity of the calibrated field and the phase in the symplectic integral.

## Input and grading

In [the ordinary reconstruction](marked-reconstruction.md) take $r=2$, $m=1$, $\delta_k=0$ for even $k$ and $1$ for odd $k$. The ordinary integrand (4) and (8) has the same monomial form by the cited Theorem A.4. Its application under strict conditions uses $(cH,2)=1$. The basic classes, strict chamber and coefficientwise twists work exactly as there. Write $q=u^4$,
$$
 D_a=\frac{\sum_{n\equiv a\bmod 2}u^{n^2}}{\prod_{j>0}(1-u^{4j})^2},
 \qquad D_\pm=D_0\pm D_1,\qquad
 g=\prod_{j>0}(1-u^{2j})^{-12}.
$$
The marked operator on $c-k e$ uses $p_1(e)=\int e\,\operatorname{ch}_2(\widehat U)$ and the usual division by $u^{\delta_k}$. The input about stable and minimally twisted blowups, including the Grassmannian leading terms, works for $r=2$. Here $v=4N-c^2-3h$. Increasing $p=(c^2-cK)/2$ by one at fixed $y=cK$ changes the compatible class of $v$ by $2\bmod 4$. At fiber degree one on the sectioned elliptic tests, $y=h-2$ and the two choices $p\bmod 2$ cover all even dimensions. The same is true on the sectioned K3 tests. When a common test polarization is wanted for $p$ and $p+1$, take $2\sigma+a f$ with $a$ odd and sufficiently large. Its degree against any fiber-degree-one class is odd. No parity assumption on $cK$ is required on the actual surface.

## Two-column point equation

Use $P$ as polynomial variable for the single mark. The ordinary moments at the scalar point are
$$
 d_0(Z)=Z(0),\qquad d_1(Z)=2Z(0)+Z'(0).
$$
The common kernel is $(P^2)$. In the matrix (11) of [the ordinary proof](marked-reconstruction.md) the columns $1,P$ and rows $(0,1),(1,1)$ give a unit minor. After removing the common Gaussian and linear exponentials the rank is at most two. The Gaussian and the slope $b$ are integral over the local moment algebra with only the zero reduced point in their special fiber by the two Hankel and Vandermonde tests there, which use $k=0,2,4$ here.

Take the kernel polynomial $H=P^2/2$. To verify infinitesimal uniqueness, vary $b,Q$ while the moments are fixed. If $\dot H=A+B P$ is the column correction, (13) there becomes
$$
 d_{k_0}\big(Z(A+B P-k\dot b\,P-\dot Q/2)\big)
   =\dot Q\,d_{k_0}(P\,Z').
\tag{1}
$$
With $k=1,3$ and $Z=1$ one gets $\dot b=0$. With $k=0,Z=1$ one gets $A=\dot Q/2$. With $k=1,Z=P$ one obtains $A-\dot Q/2=\dot Q$, so $\dot Q=0$. This gives the same Nakayama descent as in the general proof.

For the geometric operators set $\dot\nu_2=0$ and first let $q$ vary. In the row $(0,H)$ the first-order change of the column $H$ forces $\dot q=0$ by the nonzero coefficient on $H^2$ at one instanton. Explicitly the edge with line degrees $+1,-1$ and roots $a,-a$ contributes $(2a)^4/4$ divided by $-16a^4$, hence $-1/4$ for each of the two ordered edges. The one-box terms tend to zero since the fourth power of the mark vanishes to order four and the surface denominator has order two. The sum is $-1/2$, as in the general computation. The other variations now obey (1) and vanish. Thus the implicit-function and K3 calibration argument gives exactly
$$
 \nu_2=f_2(\rho),\qquad f_2(\rho)=2\rho+O(\rho^2),
 \qquad \rho^2=q,
\tag{2}
$$
in every nontrivial point quotient. It uses the unscaled K3 point evaluation in [the Hilbert-scheme calculation](k3-point.md). This proves the point relation for both kinds of integrals once the monomial input has been established.

## Phase and amplitude

The K3 Grassmannian formula (6) of [the point evaluation](k3-point.md) works at rank two. In [the symplectic calculation](symplectic.md) there is now a single root $z_1(0)=\mathrm i$. The Weyl factor, the Gaussian integral (4) and all the bounded-trace-degree arguments up to that equation are unchanged. The leading phase in the step immediately after (4) changes. For $j=2M-k$ the product before the sign-dependent factor has leading value
$$
 \left(\mathrm i\,(-1/\mathrm i)\right)^j=(-1)^k .
$$
The factor $z_1^{j(1-\varepsilon_1)}$ contributes a further $(-1)^k$ for the negative sign and one for the positive sign. Thus label the **negative** sign by the empty subset and the positive by $\{1\}$. Their weights in the $k$-th sum are respectively $1$ and $(-1)^k$. The polynomial stabilization in $j$ now gives two exponentials with a common quadratic term as in (5) of that calculation. Their two linear exponents differ: the means at $u=0$ in degree one are $\mathrm i$ and $-\mathrm i$ and the scaled mark has a nonzero first harmonic. The change to the unscaled marking is invertible over $\mathbb C((u))$. To pass from the K3 convention $+k e$ with $\mu_2(e)$ to $-k e$ with $p_1(e)$, reverse both the index and the marking sign. The phase is unchanged. In the order $\varnothing,\{1\}$ the $\mu_2/u$ slopes are $-1,+1$, so the $p_1/u$ slopes are $+1,-1$. At $k=1$ the first unscaled normalized moment is therefore $+1$ at the origin as required by $d_1(P)$. The coefficient linear in $k$ in the exponential is zero, and the unscaled quadratic term vanishes at the origin.

At zero mark the unnormalized values for the two exceptional residues are $D_0,D_1$ by the proven blowup law, so the two amplitudes and characters at calibration are
$$
 P_\varnothing^*=D_+/2,\quad P_{\{1\}}^*=D_-/2,
 \qquad Y_\varnothing^*=1,\quad Y_{\{1\}}^*=-1 .
\tag{3}
$$
This step needs no odd-prime mixed phase or vertical curve.

## Reconstruction and transport

Equations (18)–(23) of [the ordinary proof](marked-reconstruction.md) apply with (3). Indeed $\delta_k=k(2-k)$ for $k=0,1,2$ and the normalized weights there are $P_J,P_JR_J,P_JR_J^2\gamma$ with $R_J=Y_J/(u C)$, $\gamma=u^2/C$. The two vertices are distinct, their amplitudes are nonzero, and the only change of labeling interchanges them. At calibration $\gamma=u^2$, $S_R=2/u$. Although a single $R_J^*$ has an odd power of $u$, the expressions obtained by symmetric reconstruction are in the field of normalized moments, which evaluates in $\mathbb C((\rho))$, $\rho=u^2$. Equivalently $u\mapsto-u$ interchanges the two amplitudes and the two normalized vertex weights. An inverse of a nonzero calibrated denominator is represented by one point polynomial of degree at most one in $\nu_2$ over $\mathbb C((q))$ by (2). The explicit external shift in the cleared identity is $u^{3(y-n)}$, $n=h-2$. It has exactly the required degree since $3(y-n)\equiv-(y-n)\bmod4$. The coefficientwise chamber bounds and the argument $J_p(\rho)=u^2 J_{p-1}(1)$ on the elliptic test use precisely these facts. This proves the ordinary coprime marked result in rank two. Alternatively [the direct Laurent argument](strong-mochizuki.md) proves its unmarked specialization.

For arbitrary algebraic degrees, use one exceptional coefficient one and [the semistable blowup](semistable-blowup.md), since its proof also applies to $r=2$. The multiplier has dimension residue one modulo four. For non-algebraic fluxes [the source construction](brauer-monomial.md) is unchanged: $\xi^2$ changes by a multiple of four on adding twice an integral class, so the discriminant at $c_2(F)=0$ still belongs to the fixed progression. The common auxiliary exponent can be taken as $\lfloor3p/4\rfloor$, which is above the length bound $p/2+O(L)$ and below the map-rank bound $p+O(L)$. The equations for the extra three rows (6) in [the two-determinant argument](two-charge.md) are valid also at $r=2$. They recover $Z_J^*=C_s^*=C_b^*=1$ without needing distinct source characters. Use the same non-algebraic test (8) there with comparison to the ordinary marked calculation just proved. The power and denominator bounds and the coincidence of the two minimal $p$'s give precisely the same transfer (10)–(12). Use (2)–(3) above at the calibration.

For example on a minimal general-type surface this gives the unfiltered expression
$$
 2^{2+K^2-h}g^h\bigl(D_+^{-K^2}
               +(-1)^{h+cK}D_-^{-K^2}\bigr).
$$
On a genus-one minimal surface the expression is $2^{2-h}g^h\sum_a\mathrm{SW}(a)(-1)^{ac}$, with the full multiple-fiber sum. On K3 it is $g^2$. Each blowup multiplies by $D_k$ since $\sum_J P_J^*(Y_J^*)^k=D_k$. These are exactly
$$
 [u^v]\ 2^{2+K^2-h}g^h
          \sum_a\mathrm{SW}(a)(-1)^{ac}
               D_+^{aK-K^2}D_-^{-aK}
$$
after taking the required coefficient. Restoring $q^a$ gives the horizontal term of [the analytic rank-two argument](rank-two.md) in **every** flux. Its equation (4) now proves the required transformation, with the common vacuum power in the non-algebraic sectors as well. This proof is independent of the separate gauge-theoretic route.
