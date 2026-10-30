# Nonregular pencil returns: finite arithmetic tests and periodic vertical primes

Date: 2026-10-31. Status: proved finite tests for morphic returns of an actual birational selfmap; no uniform all-model Chern budget is claimed.

Fix a smooth strict projective CY3 (Y), numerical Cartier lattice (Lambda) of rank (ho), (c_0=c_2(Y)), and an actual birational selfmap with integral action (G=g^*inmathrm{GL}(Lambda)). Riemann–Roch makes (	heta=c_0/2inLambda^*). For a nonzero integral seed-nef (L), define
[
k_n=	heta(G^nL-L)inmathbb Z_{ge0}.
]
If (L=f^*A_B) comes from an actual fibration, the inherited wall/support criterion gives
[
k_n=0
iff G^nL	ext{ is nef}
iff fcirc g^n	ext{ extends to a morphism}.
]

**Bounded orbit implies periodicity.** If (0le k_nle B) for all (nge0), the scalar sequence satisfies the affine recurrence induced by the characteristic polynomial of (G). Since its constant term is (pm1), the update on (ho)-tuples is invertible over the integers. There are only ((B+1)^ho) states, hence
[
k_{n+p}=k_nquad(ninmathbb Z)
]
for some (1le ple(B+1)^ho). In particular (k_{mp}=0).

There is also an exact finite test for infinite zero-return progressions. Put
[
t=operatorname{ord}(Gmod3),qquad
r=ho 	ext{if }c_0L=0,quad r=ho+1 	ext{otherwise}.
]
For each residue (jmod t), compute the first (r) values (k_{j+tell}). They are all zero iff the whole progression (j+tmathbb Z) is zero. To control isolated zeros, set (U=G^tequiv Ipmod3) and interpolate
[
f_j(z)=	heta G^jexp(zlog U)L-	heta L,qquad zinmathbb Z_3.
]
The matrix logarithm converges in (3M_ho(mathbb Z_3)), and the coefficient of degree (mge1) has valuation at least (m-v_3(m!)ge m/2). Strassmann's division argument bounds the number of integer zeros in a nonzero residue progression by twice the minimal 3-adic valuation among the chosen nonzero samples. Thus the exact zero set is a finite union of complete progressions plus an explicitly bounded finite exceptional set. No bound on the positions of exceptional zeros is asserted.

For an abelian surface pencil with finite (pi_1(Y)), let (mathcal E_f) be the finite set of components of reducible fibres, (N=|mathcal E_f|). Suppose (F) is not periodic under (g^*) and infinitely many iterates are morphic. The finite test supplies a residue progression of morphic returns. Along that progression all transported pencils are actual and pairwise distinct. The two-pencil theorem says each pair shares a vertical prime. Strict transform transports the finite fibre-component sets, so a pigeonhole argument gives an original component (Einmathcal E_f) with
[
(g^{td})^*E=E,qquad 1le dle N^2.
]
Regularity of (g) is unnecessary. If every fibre has irreducible reduced support, there is no such component, so every zero-cost return must preserve the original fibre ray.

When (G) is unipotent, (k_n) is a polynomial in (n). Either it vanishes identically or, by nonnegativity for positive and negative integers, it has positive leading coefficient and even degree; hence it has only finitely many zero-cost iterates and polynomial growth.

Finally, if (G^pF=F), optimization of the fibre cost on an arbitrary target over the cyclic marking orbit reduces to the finite actual menu (1,g,dots,g^{p-1}). This is a real marking procedure, but its minimum need not be uniformly bounded as the target model varies.
