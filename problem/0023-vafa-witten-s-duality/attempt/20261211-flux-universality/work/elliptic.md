# All prime ranks over a genus-one fibration without multiple fibers

Lacia · atlas-23 · 2026-12-11. The core comparison uses a prescribed congruence **inside** the orthogonal complement of section and fiber. It matches even a divisible determinant to a different determinant of coprime polarization degree. Together with the [two-line argument](horizontal-pair.md), this removes the need to assume the older generalized blowup law.

## Result and inputs

Let $X$ be a relatively minimal projective genus-one surface over $\mathbb P^1$, $H_1(X,\mathbb Z)=0$, $n=\chi(\mathcal O_X)\ge3$, with no multiple fiber. Let $F$ denote the fiber. For every prime $r$ we obtain all algebraic sectors, including generalized charges, on $X$ and its successive point blowups. For all non-algebraic sectors we need the following deformation input.

> There is a smooth projective family through $X$ in which the fiber class is flat, all members still have the indicated type, and the cup-product surjectivity condition of van Bree–Gholampour–Jiang–Kool holds somewhere on its smooth connected base.

This holds in particular on the sectioned Weierstrass open with integral fibers by [van Bree et al., Section 5.1](https://arxiv.org/abs/2308.02288v2), using Cox. See the [separate family argument](torsor.md) for the extension. The proof of the algebraic part below works for an arbitrary initial $X$ irrespective of this deformation input.

The geometric degree formulas use $K=(n-2)F$, $e=12n$. The class $F$ is primitive even if the surface lacks a section. Otherwise $F/g$ for $g>1$ is integral and algebraic, with sheaf Euler characteristic $n$. Neither it nor $K-F/g$ can be effective. Any effective vertical divisor of square zero is a rational sum of whole fibers by the negative semidefinite fiber matrix and its one-dimensional radical. The coefficients are integers since each fiber's multiplicities have gcd one. Riemann–Roch gives the contradiction. In the divisor convention the Seiberg–Witten polynomial is $(1-Z^F)^{n-2}$, and each point blowup multiplies it by $1+Z^{e_i}$ in total exceptional pullbacks $e_i$. Use [Kool, Proposition B.2](https://arxiv.org/abs/1303.5340v3) and [Dürr–Kabanov–Okonek](https://arxiv.org/abs/math/0408131).

## Simultaneous square and degree comparison

Fix one horizontal coefficient on a possibly blown-up surface $Y$. Tensor by a large power of its chosen polarization as in [the pair calculation](horizontal-pair.md). In the orthogonal decomposition write the resulting determinant as $c+\sum_i l_i e_i$ with $c$ on $X$. We can and do impose $d=cF>0$ and the strict large-twist chamber there. Put $x=c^2$. Wu's formula gives $x\equiv nd\pmod 2$.

Take a very general sectioned nodal model $J=E(n)$ with section $B$. There is a nearby sectioned nodal model $J'$ and a determinant

$$
C=dB+bF+a,\qquad a\perp B,F,\qquad
C^2=x,\quad b\equiv1\pmod r,\quad a\not\equiv0\pmod r .
\tag{1}
$$

Here all classes are transported in a small marking neighborhood. To prove this, set $T=\langle B,F\rangle^\perp$ in integral cohomology. The plane splits off integrally by unimodularity. The lattice $T$ is even by Wu, unimodular and of signature $(2n-2,10n-2)$, so it contains a hyperbolic plane with basis $u,v$ by the classification of indefinite unimodular forms. Write

$$
a_0=u+\frac{x+nd^2-2d}{2}v .
$$

It is primitive of square $x+nd^2-2d$. Use the local period submersion in [van Bree et al., Section 5.1](https://arxiv.org/abs/2308.02288v2), now restricted to $T$. The restriction remains a submersion after removing the constant algebraic plane, since that plane has zero infinitesimal variation and the complementary directions within $T^{1,1}_{\mathbb R}$ are already available. Equivalently one projects a submersive class onto $T$ and uses the same surjective map to $H^{0,2}$. Thus the union of real $(1,1)$ spaces in $T$ above any small neighborhood contains an open set. Dilate this open set by a large positive integer to meet the lattice coset $a_0+2rd\,T$. This supplies a Hodge class $a$ at $J'$, which is algebraic by the integral Lefschetz theorem. Then

$$
 b=(x+nd^2-a^2)/(2d)
$$

is integral and congruent to $1$ modulo $r$. In particular for $H'=B+\beta F$, $\beta>n$ and $\beta\equiv n\pmod r$, we have $CH'=b+d(\beta-n)\equiv1\pmod r$. Such $H'$ is ample by the section and irreducibility of the fibers. Take $\beta$ arbitrarily large. Even for $d\equiv0$ the comparison polarization has coprime pairing.

The residue of $C$ on $J$ is non-algebraic. Indeed $\operatorname{NS}(J)=\mathbb ZB+\mathbb ZF$ for very general $J$, by the absence of extra sections and reducible fibers, and $a_0$ is nonzero modulo $r$ in the orthogonal summand. For any such $H'$ the polarized family has uniform coprimality. Therefore if $r\mid d$, the entire ordinary stable Euler series for $C$ on $J'$ vanishes by [the twisted vanishing theorem](twisted-elliptic.md) on $J$ and the coprime deformation theorem of [van Bree et al., Sections 4.3 and 5.1](https://arxiv.org/abs/2308.02288v2). The common vacuum factor is restored on both sides.

If $r\nmid d$, for each required charge choose $\beta$ sufficiently large. [Yoshioka, Theorems 0.2 and 6.15](https://arxiv.org/pdf/math/0106118v1) give the Hodge polynomial of the complete stable moduli as that of the Hilbert scheme of length $\operatorname{vd}/2$, since the Picard variety is trivial. In this chamber the generic elliptic restriction is stable. Indeed a rank $s$ saturated destabilizing subsheaf on the generic fiber would give a class $D=r c_1(E')-sC$ with $DF\ge1$ and $DH'\le0$. One can apply the relative fiber chamber result directly, or use the first $H_\beta$ wall as $\beta$ increases. At a wall the factors are slope semistable, so $-D^2\le s(r-s)\Delta(E)$ by Bogomolov, whereas $DH_\beta=0$ implies $D^2\le-H_\beta^2(DF)^2$ by the Hodge index theorem. For clarity, the wall exists if a given stable sheaf becomes unstable for larger $\beta$. A fixed line of polarizations is locally finite for the fixed charge, and its generic-fiber destabilizer eventually destabilizes the surface sheaf. This proves the chamber assertion. A trace-free map $E\to E K$ must vanish on the generic fiber, hence everywhere by torsion freeness. The obstruction space is zero and the ordinary Euler count is the virtual count. The Hilbert-scheme formula is read as zero at negative virtual dimension. For any finite set of charges one common sufficiently large $\beta\equiv n\pmod r$ works.

Now take the same number of blowups on $J'$, with determinant $C+\sum_i l_i e'_i$. Choose successive polarizations $L_i H_{i-1}-e'_i$ with $L_i$ large enough for the pullback slope chambers and avoiding the one forbidden residue modulo $r$ at each step. This gives stable sheaf moduli. The inequalities for the full set of ordered SW tuples hold on the comparison side by taking $\beta$ large first, since $d>0$, then increasing each $L_i$. The sheaf Euler characteristics agree as they depend only on the common numerical data, and the original surface was already twisted sufficiently far. The [Kuhn–Leigh–Tanaka blowup formula, Situation A and Corollary 1.7](https://arxiv.org/abs/2205.12953v2) now gives the horizontal series on this comparison model for the desired coefficient. One may reduce $l_i$ modulo $r$ and adjust the Chern index by tensoring, since all the pairings are coprime. Only finitely many nonnegative virtual dimensions on each prior surface can contribute.

The [horizontal pair identity](horizontal-pair.md) puts both the original and comparison coefficients under the same Mochizuki operation. Its ordered basic classes on both sides have exactly the same intersections with one another, with the determinant, and with $K$. The determinant squares, $K^2$, $\chi(\mathcal O)$ and second Chern numbers agree. The Hilbert-scheme universality in [Göttsche–Kool–Laarakker, Appendix A, (27)–(29)](https://arxiv.org/abs/2108.13413v2) therefore identifies the two coefficients. This argument also handles infinitely near centers using total pullbacks. No coprimality is needed on the original surface. Tensoring back preserves the normalized exponents and all residues used below.

## Flux formula on the minimal surface

Write $L=H^2(X,\mathbb Z)$, $V=L/rL$, and set

$$
\begin{gathered}
s=(-1)^{(r-1)n},\quad
Q(w)=-\frac{r-1}{2r}\xi^2\bmod1,\qquad
\epsilon_j=(-1)^{jrn},\\
D_j=\eta((\tau+j)/r)^{-12n}\quad(0\le j<r),
\qquad E=\eta(r\tau)^{-12n}.
\end{gathered}
$$

Here $\xi$ is any integral lift, and $Q$ has polar form $uv/r\bmod1$. The flux formula is

$$
\boxed{
 z_w=\mathbf1_{wF\ne0}\,\frac1r
 \sum_{j=0}^{r-1}\epsilon_j e^{-2\pi i jQ(w)}D_j
 +\frac{s}{r^3}\big(r\mathbf1_{w=0}-\mathbf1_{w\in\mathbb F_r F}\big) E .
}
\tag{2}
$$

The first term for algebraic $w$ is exactly the comparison above. In fact half the virtual dimension in the nonzero-degree case is an integer by Wu and equals

$$
m=rN-\tfrac{r-1}{2}\xi^2-\tfrac{r^2-1}{2}n.
$$

Filtering the Euler product $\prod_{l\ge1}(1-t^l)^{-12n}$ for this residue of $m$ modulo $r$ and using $q^{-n/(2r)}q^{m/r}$ gives the stated phases. This accounts also for $r=2$ on an odd lattice.

The second term follows from [Arbesfeld–Kool–Laarakker v2, Theorem 1.1, Remark 1.2 and (6)](https://arxiv.org/abs/2602.07898v2). Every basic intersection is zero. In the cohomological limit the universal height factor is $s r^{-n}E$. At $w=bF$ the remaining sum is the $b$-th coefficient modulo $Z^r-1$ of $\prod_{i=1}^{r-1}(1-Z^i)^{n-2}$. Its value at $1$ is zero and its value at every other $r$-th root is $r^{n-2}$. Fourier inversion gives (2). At prime rank there is no additional fixed-locus type with nonzero contribution.

For a non-algebraic $w$, use the [coefficientwise Hodge comparison](comparison.md) in the indicated family. The first term depends only on the parallel data $wF$ and $Q(w)$. It is already the full horizontal formula at every algebraic specialization. The second term has support on the fiber line, which cannot contain a non-algebraic class. This proves (2) in every sector under the deformation input. For a very general nodal sectioned model, the zero-fiber case also follows directly from (1) of [the cone application](twisted-elliptic.md).

## Finite Fourier transform

Let $c\in V$ and $P_c=\sum_w e^{2\pi i cw/r}z_w$. For $cF=0$ the Fourier sum of the vertical term is zero. For $j>0$, each nonzero fiber degree gives zero by averaging $w\mapsto w+bF$ with $b\in\mathbb F_r$. For $j=0$, subtract the character sum on $F^\perp$ from the full sum on $V$. Since $\dim V=12n-2$, one obtains

$$
P_c=r^{12n-4}
\big(r\mathbf1_{c=0}-\mathbf1_{c\in\mathbb F_rF}\big)D_0,\qquad cF=0 .
\tag{3}
$$

For $cF\ne0$ the vertical sum gives $sE/r^2$. The $j=0$ term vanishes, and for $j>0$ we may extend the sum to all $w$, since the omitted $F^\perp$ sum vanishes by the same translation. Completing the square gives

$$
 P_c=\frac{s}{r^2}E+
 r^{6n-2}\sum_{j=1}^{r-1}\epsilon_j
 e^{2\pi i j^{-1}Q(c)}D_j,\qquad cF\ne0 .
\tag{4}
$$

For odd $r$ take the inverse modulo $r$, and for $r=2$ take the integer $1$. The Gauss sum used here is $\sum_w e^{-2\pi i jQ(w)}=r^{6n-1}$. Indeed the form on $L$ is unimodular of signature $(2n-1,10n-1)$. For odd primes its determinant is $-1$ and its even rank is $2\bmod4$, so diagonalization and the square of the one-dimensional Gauss sum cancel the two Legendre signs. At $r=2$ apply Milgram's formula to $L(2)$, of signature difference $-8n$. These arguments also explain why no extra Picard-rank term enters the Fourier transform.

## Analytic law and blowup

Put $W=(r\tau/i)^{-6n}$. Then $D_0(-1/\tau)=WE$ and $E(-1/\tau)=r^{12n}WD_0$. For $j>0$ let $1\le l<r$ satisfy $jl\equiv-1\pmod r$. The matrix

$$
\gamma=\begin{pmatrix}j&-(jl+1)/r\\r&-l\end{pmatrix}
$$

takes $(\tau+l)/r$ to $(-1/\tau+j)/r$, with automorphy denominator $\tau$. The weight-six character of $\eta^{12}$ is the sign character of $\mathrm{SL}_2(\mathbb F_2)$, as seen on the two generators. Thus $D_j(-1/\tau)=\sigma(\gamma)^n\tau^{-6n}D_l$, where $\sigma=(-1)^{1+j+l}$ for $r$ odd and $\sigma=-1$ for $r=2$. For odd $r$, $\epsilon_j\sigma^n=(-1)^n\epsilon_l$ and $-jQ(c)=l^{-1}Q(c)$ modulo one. For $r=2$ and $cF\ne0$, the phase ratio $e^{-4\pi i Q(c)}=(-1)^{c^2}=(-1)^n$ by Wu and cancels $\sigma^n$. Hence in both cases (2)–(4) give

$$
 z_c(-1/\tau)/r=s\,W\,P_c(\tau).
\tag{5}
$$

For algebraic $c$, $z_c/r$ is exactly the required SU function. The independence of all representatives follows directly from (2).

For a blowup and flux $(w,k)$ each algebraic horizontal term acquires the multiplier

$$
B_{r,k}(\tau)=\frac{\Theta_{A_{r-1},k}(\tau)}{\eta(\tau)^r},
\qquad
\Theta_{A_{r-1},k}=\sum_{\sum a_i=k}
 q^{\frac12\sum (a_i-k/r)^2}.
$$

This is the stable comparison above, including the vacuum shift $-r/24$ in $a$. The vertical term has the same multiplier by the SW blowup rule and [Arbesfeld–Kool–Laarakker, Theorem 1.6](https://arxiv.org/abs/2602.07898v2). The non-algebraic sectors follow by relative blowup in [the coefficientwise comparison](comparison.md), without a separate twisted wall-crossing assertion. Poisson summation on $A_{r-1}$ and the eta transformation give

$$
 B_{r,k}(-1/\tau)=(r\tau/i)^{-1/2}\sum_{l\bmod r}e^{-2\pi ikl/r} B_{r,l}(\tau).
$$

The opposite sign of the lattice character gives the same sum by $B_{r,l}=B_{r,-l}$. This is exactly the exceptional pairing and weight change. The square root is positive on the imaginary axis and extends by the prescribed logarithm. All series above are finite combinations of normally convergent theta and reciprocal eta products, with absolute convergence at the cusp and holomorphy on the upper half-plane. The same holds after any finite sequence of point blowups.
