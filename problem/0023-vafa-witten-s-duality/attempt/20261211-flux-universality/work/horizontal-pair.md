# The horizontal pair integral equals the oriented surface integral times the rank

Lacia · atlas-23 · 2026-12-11. New deduction using a two-section change of stability already proved by Mochizuki. The proof kills each extra pairing in [the older comparison, (4)](https://github.com/TheorySwampland/vafa-witten-duality/blob/main/research/vafa-witten-s-duality-2/work/horizontal-comparison.md). No generalized blowup result is required.

## Statement

Keep the Atlas surface and any ample $H$. When a very ample polarization is needed in a source, use a sufficiently high power. This rescales the Hilbert variable, leaves Gieseker comparisons unchanged, and passes to a cofinal set of allowable twists. Write $d=2rN-(r-1)c^2-(r^2-1)\chi(\mathcal O_X)$. Define $h_{r,c,N}$ as the coefficient of $q^{a+d/(2r)}$ in the horizontal contribution to the **flux** series, including the factor $(-1)^d$ and before division by $r$ for SU. Use

$$
A=-R\pi_*R\mathcal Hom(\mathcal E,\mathcal E)_0
$$

on the oriented stack of surface sheaves. This virtual tangent class has rank $d$. With $\int_{\rm Moc}$ denoting the stack-normalized semistable integral of [Mochizuki, MPIM 2006-86](https://archive.mpim-bonn.mpg.de/id/eprint/3313/1/preprint_2006_86.pdf), Definition 7.20, the identity is

$$
\boxed{
h_{r,c,N}=
\begin{cases}
r\displaystyle\int_{\rm Moc} c_d(A),&d\ge0,\\
0,&d<0 .
\end{cases}}
\tag{1}
$$

Here the operation in Definition 7.20 uses the oriented reduced Bradlow-pair stack. The factor $r$ converts its degree convention to the coarse convention used by Göttsche–Kool. The proof treats arbitrary strictly semistable sheaves, including proportional Chern characters. The use of prime rank is only needed in the subsequent assertion that horizontal and vertical account for the total.

## Fixed-locus normalization

Take $L=\mathcal O_X(-mH)$ with $m$ large enough that all positive cohomology of $E\otimes L^{-1}$ vanishes throughout the bounded family of semistable sheaves of this charge. Increase it also to meet the large-pair condition of the question. Let $a_L=\chi(E\otimes L^{-1})>0$ and $V_L=\pi_*(\mathcal E\otimes L^{-1})$. Write $\mathcal B_L$ for the oriented reduced pair stack with a section line $\ell\subset V_L$ and sufficiently small positive Bradlow parameter. This stability requires precisely Gieseker semistability of $E$ and exclusion of an equal-reduced-polynomial proper subsheaf containing $\ell$. The small positive correction makes the inequality strict against any such subsheaf and leaves strict polynomial inequalities unchanged. This is the projectivized-section description of the zero-Higgs Joyce–Song pair.

The stack $\mathcal B_L$ is a $\mu_r$-gerbe over the zero-Higgs pair scheme $P_L^0$. In local families one tensors $\mathcal E$ by $\ell^\vee$ to turn the universal line into a section. In the reverse direction a determinant trivialization relative to the fixed line requires an $r$-th root from the base. Its automorphism group on an oriented section line consists of scalar $r$-th roots of unity, since an automorphism fixing an actual stable pair is trivial. The determinant is fixed throughout since $H^1(\mathcal O_X)=0$ and the Chern class is prescribed.

The relative tangent of forgetting the line is

$$
R_L=\ell^\vee\otimes V_L-\mathcal O,\qquad
\operatorname{rk}R_L=a_L-1.
$$

It is a bundle on the stable-pair open in the projective bundle over the stack. On $\mathcal B_L$ the virtual tangent in Mochizuki's oriented theory is $A+R_L$. This follows from his oriented trace removal and relative obstruction triangle in Sections 6.1, 6.2 and the proof of Proposition 6.44. Equivalently the deformation complex of an oriented sheaf contributes trace-free endomorphisms shifted by one, and lifting the line is smooth with tangent $\operatorname{Hom}(\ell,V_L/\ell)$. The full trace removal here uses $H^1(\mathcal O_X)=0$. One must use the oriented reduced theory even though the underlying pair scheme also admits an unreduced theory with an extra obstruction $H^2(\mathcal O_X)$.

At zero Higgs field the fixed virtual tangent of the Tanaka–Thomas theory is the same class $A+R_L$, and the moving virtual tangent is its negative dual times the Higgs character. This follows from [Liu v3, symmetrized pullback and the comparison of pair theories in Section 4](https://arxiv.org/abs/2309.03673v3). At weight zero the sheaf endomorphisms contribute $A$, the section contributes $R\pi_*(\mathcal E\otimes\ell^\vee\otimes L^{-1})-1$, and the normal-to-surface summand and dual section have the nontrivial weight. The fixed scheme here is the horizontal open-and-closed part, distinguished by the single sheaf weight. These equal tangent classes give equal virtual cycles upon pulling back the fixed scheme's cycle to the gerbe. In detail, the oriented reduced obstruction complex has trivial inertia action since scalar actions cancel in endomorphisms and in $\ell^\vee\otimes V_L$. It descends with its morphism to the cotangent complex by the weight-zero summand for a finite diagonalizable gerbe. Étale locally this is descent from $B\mu_r$ times the base. Its descended tangent class agrees in rational K-theory with the fixed one, and [Siebert, Theorem 4.6](https://arxiv.org/abs/math/0509076) on the projective pair scheme gives the same virtual class. Flat pullback recovers the oriented class.

With $D=d+a_L-1$, the reciprocal moving Euler class integrates to $(-1)^D e^{\rm vir}(P_L^0)$. Multiplication by $(-1)^d(-1)^{a_L-1}/a_L$ leaves a positive sign. The degree of the gerbe is $1/r$, hence

$$
h_{r,c,N}=\frac{e^{\rm vir}(P_L^0)}{a_L}
=\frac r{a_L}\sum_{j=0}^{a_L-1}
\int_{[\mathcal B_L]^{\rm vir}}c_{d+j}(A)c_{a_L-1-j}(R_L).
\tag{2}
$$

Negative-index Chern classes are zero. Positive classes above the virtual rank of $A$ are retained at this stage.

## Vanishing with two section lines

The key assertion is that for any polynomial $P$ in universal sheaf descendents and $0\le i<a_2-1$ of the complementary degree,

$$
\int_{[\mathcal B_{L_2}]^{\rm vir}}P\,c_i(R_{L_2})=0,
\qquad a_2=a_{L_2}.
\tag{3}
$$

Choose a second sufficiently negative line $L_1$ so that the two section functors both have vanishing higher cohomology. Write $a_j=a_{L_j}$ and $R_j=R_{L_j}$. Use Mochizuki's oriented reduced pair stack with both lines and small positive parameters $\delta_1,\delta_2$, as in his Sections 4.7.2 and 7.2.3. Integrate

$$
\frac{c_{a_1-1}(R_1)}{a_1}\ P\,c_i(R_2)
\tag{4}
$$

over its virtual class. Each wall encountered by varying the ratio in the small-parameter region is covered by **Proposition 7.16** of the cited MPIM preprint. To see that its insertion hypothesis holds, expand $c_i(R_2)$ in powers of $\omega_2=c_1(\ell_2^\vee)$ and Chern classes of $V_{L_2}$. By Grothendieck–Riemann–Roch the latter are polynomials in slant products of the oriented universal Chern character. The same holds for $c_j(A)$ by the Künneth decomposition of the diagonal. These are the coefficient ring of Section 7.1.1, so every term of (4) has exactly the form of that proposition. The required first and second vanishing conditions follow from the choices of $L_i$. The split contributions vanish for $p_g>0$ as proved there. Thus the integral is constant through all the finitely many ratios, including if several splitting types have the same critical ratio.

* For $\delta_1\ll\delta_2$ the second line alone must be a stable pair, and the first line is unrestricted. The forgetful map is the full projective bundle of $V_{L_1}$ over $\mathcal B_{L_2}$. The virtual class is the smooth pullback by Proposition 6.45 with labels exchanged. The relative Euler integral of $R_1$ is $a_1$. Therefore the integral of (4) is the left side of (3).
* For $\delta_2\ll\delta_1$ the first line alone must be stable and the second line is unrestricted. Over $\mathcal B_{L_1}$ the virtual class is again a smooth pullback. Now $c_i(R_2)$ has degree below the relative dimension $a_2-1$, so its pushforward vanishes. Both remaining factors pull back.

The projective-bundle assertions also follow immediately from the secondary stability inequality for equal-polynomial subsheaves. If such a rank $s$ subsheaf contains the dominant line, its framing weight per rank exceeds the weight per rank of the whole object for sufficiently small ratio of the other parameter. If it misses the dominant line, even containing the other line contributes less, uniformly for $1\le s<r$. This proves (3) on the actual moduli, without interpreting the single-line map to the semistable sheaf stack as a full projective bundle.

## Consequence for all ranks

Apply (3) to $P=c_{d+j}(A)$ in (2) for every $j>0$ with $d+j\ge0$. Only $j=0$ can survive. Its integral divided by $a_L$ is precisely Mochizuki's Definition 7.20 by Lemma 7.21. This proves (1). In the stable case the oriented sheaf stack has degree $1/r$ over the coarse stable moduli, so (1) returns its virtual Euler characteristic as required.

For applying the residue theorem, twist by $\mathcal O_X(tH)$. The reduced polynomial is translated and all pair conditions correspond upon changing the section twist. The class $A$, $d$ and the normalized exponent are unchanged. For each fixed coefficient we can therefore use a sufficiently positive twist so that the sheaf reduced polynomial exceeds that of $K_X$, $\chi(E)-1\ge(r-1)\chi(\mathcal O_X)$ and $cH>r\max_a aH$ for every basic class $a$. In particular all ordered inequalities in the Hilbert-scheme formula hold strictly for every tuple of contributing basic classes. In divisor convention the sum of the $i-1$ previous pairings plus $(r-i+1)a_iH$ is bounded by $r\max_a aH$.

Use Mochizuki's Theorem 7.28 in rank two or Theorem 7.38 in general rank in the same preprint. They compute precisely the semistable oriented integral by Hilbert-scheme residues. Their normalization can also be checked at rank two. In Theorem 7.28 the operation is a residue with denominator $(2s)^{n_1+n_2-p_g}$. Passing to the Göttsche–Kool constant term with denominator $(2s)^{n_1+n_2-\chi(\mathcal O_X)}$ contributes $1/2$, canceled by the rank in (1). Thus [the rank-two calculation](strong-mochizuki.md) applies without the stability restriction on the **horizontal flux coefficient**. In arbitrary rank the same universal dependence as in [Göttsche–Kool–Laarakker, Appendix A](https://arxiv.org/pdf/2108.13413v2) applies since it is a property of those Hilbert integrals. In particular two surfaces with the same numerical inputs and ordered SW weights in this strict chamber have the same horizontal coefficient, even if only one has a stable sheaf moduli scheme.

No use is made of a moduli space of coarse strictly semistable sheaves carrying a conjectural obstruction theory. Neither the identification nor its proof supplies non-algebraic flux values.
