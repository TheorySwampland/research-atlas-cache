# A binomial bound for the actual higher-primitive detector

Date: 2026-10-28. Status: the rank improvement, sufficient incidence criterion,
third-compound primitive theorem for odd q >= 19, and explicit growing-width
primitive range below are proved. None of these statements removes the raw
second-compound kernel or proves first-wall RC.

## 1. Actual spaces and accepted inputs

Write $q=2r-1$, $\dim E=2r$, $Z=E\otimes\mathbb C^2$, and
$W=Z\oplus\mathbb Cz$, so $\dim W=4r+1$. Retain the same actual
quaternionic body three-space $L=\langle B_+,B_0,B_-\rangle$.
Let

$$
P_0=V_{(2^r)}^{\operatorname{Sp}(E)}\subset\Lambda^{2r}Z,
\qquad
P_s=\partial^sP_0\subset\Lambda^{2r-s}Z,
\qquad 0\le s\le r-2.
\tag{1}
$$

Here $\partial$ means the span of all vector contractions, not multiplication
by an independently chosen variable. Put $D_r=\dim P_0$. The pinned
[full-width detector](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/pfaffian-all-primitive-detector.md)
proves the following inputs:

* $L^{s+1}P_s=0$ literally in the exterior algebra.
* $\operatorname{Ann}_{\Lambda^2W}(P_0)=L$ and, for $s\ge1$,
  $\operatorname{Ann}_{\Lambda^{s+2}W}(P_s)=0$.
* The actual a-half occupation on $P_t$ has spectrum in $[r-t,r]$;
  $P_t$ is stable under that occupation operator.
* For every $a\in\Lambda^2W\setminus L$,

$$
\operatorname{rank}(a:P_0\longrightarrow\Lambda^{2r+2}W)
\ge c_A(r):=\frac{rD_r}{2(2r+1)}.
\tag{2}
$$

The last bound is the actual quadratic contraction trace, also used in the
[cubic primitive proof](https://github.com/TheorySwampland/syk-r-concentration/blob/41e72e3ce8b1713e56ea117ba3e3da4ea839ecea/research/syk-r-charge-concentration-3/work/pfaffian-second-primitive.md).
Its value need not be an integer; every resulting rank inequality can be
rounded upward.

The old full-width estimate has loss $(2r+1)^s$. The new argument below
reconstructs all required lower contraction spaces at once and replaces that
loss by $\binom{2r+s}{s}$.

## 2. Simultaneous reconstruction on one actual half

Fix $0\le t\le s\le r-2$, put $\ell=s-t$, and choose a basis
$e_1,\ldots,e_{2r}$ of $Z_a=E\otimes a$. Denote its occupation operator by
$N_a$. With consistent increasing-subset contraction signs, the exterior
Euler identity is

$$
\sum_{\substack{J\subset\{1,\ldots,2r\}\\|J|=\ell}}
e_J\wedge\iota_J=\binom{N_a}{\ell}.
\tag{3}
$$

On a monomial with a-half occupation $n$, the left side counts its
$\ell$-subsets, which proves (3). On $P_t$ the least occupation is $r-t$,
and $r-t\ge s-t=\ell$. Therefore the right side is invertible on $P_t$.
Its inverse preserves $P_t$: this space is $N_a$-stable, and the inverse
is a polynomial on its finite spectrum. For $p\in P_t$, apply (3) to
$\binom{N_a}{\ell}^{-1}p$. Every $\ell$-fold contraction of that vector
belongs to $P_s$. Consequently

$$
\boxed{P_t\subseteq
\sum_{|J|=s-t}e_J\wedge P_s.}
\tag{4}
$$

This is an inclusion of the actual exterior spaces. The inverse occupation
operator is retained; replacing it by a common scalar for inhomogeneous
a-occupation would be unjustified.

For a fixed $\gamma\in\Lambda^{s+2}W$, write
$R_s(\gamma)=\dim(\gamma P_s)$. Multiplying (4) by $\gamma$ yields

$$
\boxed{\dim(\gamma P_t)
\le\binom{2r}{s-t}R_s(\gamma).}
\tag{5}
$$

The images in this sum need not be independent; only an upper bound is used.

## 3. One contraction and a Vandermonde sum

For every nonzero $\gamma\in\Lambda^{s+2}W$, $s\ge1$, there is an
$s$-fold coordinate contraction $a=\iota_I\gamma$ with $a\notin L$.
Indeed, if all coordinate contractions belonged to $L$, their full span
would belong to $L$. For $s\ge2$ a nonzero $(s+2)$-form has contraction
rank at least $\binom{s+2}{2}>3$, by the complementary-subset diagonal
minor. For $s=1$, an image of dimension at most three would make the cubic
decomposable with rank-two contractions, whereas every nonzero element of
$L$ has exterior rank at least $2r$. This is exactly the all-width
common-annihilator argument, applied before choosing eta.

Repeated use of the graded identity
$\iota_v m_\gamma=m_{\iota_v\gamma}+(-1)^{\deg\gamma}m_\gamma\iota_v$
expands multiplication by $a$ into $2^s$ terms. The term indexed by
$J\subseteq I$ is, up to sign, a fixed contraction on the output of
$m_\gamma\iota_J$. Restricting to $P_0$, its rank is at most
$\dim(\gamma P_{|J|})$. Thus (2), (5), and Vandermonde's identity give

$$
\begin{aligned}
c_A(r)
&\le \operatorname{rank}(a|_{P_0})\\
&\le\sum_{t=0}^{s}\binom{s}{t}\dim(\gamma P_t)\\
&\le R_s(\gamma)
\sum_{t=0}^{s}\binom{s}{t}\binom{2r}{s-t}
=\binom{2r+s}{s}R_s(\gamma).
\end{aligned}
\tag{6}
$$

**Theorem 1 (binomial detector bound).** In the complete range
$1\le s\le r-2$,

$$
\boxed{
\operatorname{rank}(\gamma:P_s\to\Lambda^{2r+2}W)
\ge\frac{rD_r}{2(2r+1)\binom{2r+s}{s}}
\qquad(\gamma\ne0).}
\tag{7}
$$

All contractions can include the spectator; those acting on $P_t$ then
vanish and do not invalidate the bound. Since $\binom{2r+s}{s}$ counts
multisets of size $s$ from $2r+1$ symbols, it is at most $(2r+1)^s$.
Thus (7) improves the earlier estimate throughout the range and has
factorial savings at fixed $s$ as $r$ grows.

## 4. Actual eta incidence and the target boundary

For $k=s+1$, the componentwise primitive detector is

$$
\Phi_{\eta,s}:\Lambda^{s+2}W\longrightarrow P_s^*,
\qquad
\Phi_{\eta,s}(\gamma)(p)=\operatorname{top}_W(\eta\gamma p).
\tag{8}
$$

For fixed $\gamma$, its evaluation rank as eta varies is exactly
$R_s(\gamma)$, by top-wedge duality. Therefore (7) and projective incidence
prove generic injectivity of (8) whenever

$$
\boxed{
\frac{rD_r}{2(2r+1)\binom{2r+s}{s}}
>\binom{4r+1}{s+2}-1.}
\tag{9}
$$

The eta-bad incidence has dimension at most eta-space dimension plus
$\binom{4r+1}{s+2}-1$ minus the lower bound in (7), so its image is proper.
The finite projective source also makes injectivity an open condition.

For any actual alternating matrix $\Omega$ with entries in the fixed $L$,
each entry of $\Lambda^k\Omega$ lies in $L^k$ and kills $P_{k-1}$.
Pair an equation

$$
(\Lambda^k\Omega)x=\eta\gamma,
\qquad
\deg_Wx=q+1-k,\quad \deg_W\gamma=k+1
\tag{10}
$$

against its actual componentwise dual-kernel space
$\Lambda^kU\otimes P_{k-1}$. On the eta open from (9), (8) forces
$\gamma=0$. This holds simultaneously for **every** such matrix, without
changing its correlated entries. In particular the whole target eta-boundary
is addressed; it has not been discarded.

For $k\ge2$, $q+1-k<q$, so the source has no incoming eta boundary. Under
(9), its actual cohomological compound kernel is exactly

$$
\boxed{
\ker(\Lambda^k\Omega\text{ on }H_\eta)
=\ker(\Lambda^k\Omega\text{ on actual forms})\cap\ker(\eta\wedge-)
}
\tag{11}
$$

at the indicated degree. Equation (11) eliminates the primitive, not the
remaining intersection.

## 5. A fixed-degree consequence: the third primitive

Set $s=2$, so $k=3$ and the primitive is a four-form. The rank bound is

$$
G_r=\frac{rD_r}{2(r+1)(2r+1)^2}.
\tag{12}
$$

At $r=10$ the exact Weyl recurrence gives $D_{10}=403127256$, and

$$
G_{10}=\frac{95982680}{231}>101270=\binom{41}{4}.
\tag{13}
$$

This scalar inequality propagates uniformly. For $r\ge10$,

$$
\frac{D_{r+1}}{D_r}
=\frac{4(2r+3)(2r+5)}{(r+4)(r+5)}>10,
$$

because the numerator minus ten times the denominator is
$6r^2-26r-140>0$. The remaining rational factor in $G_{r+1}/G_r$ is

$$
\frac{(r+1)^2(2r+1)^2}{r(r+2)(2r+3)^2}
\ge\left(\frac{21}{23}\right)^2>\frac45.
$$

Meanwhile

$$
\frac{\binom{4r+5}{4}}{\binom{4r+1}{4}}
\le\left(\frac{45}{38}\right)^4<2.
$$

Hence $G_r/\binom{4r+1}{4}$ grows by a factor greater than four for every
$r\ge10$. Equations (9) and (13) prove:

**Corollary 2.** For every odd $q\ge19$, one generic full-eta open removes
the entire four-form primitive of the third compound, simultaneously for
all alternating matrices with entries in the fixed actual body three-space.
The third-compound cohomological kernel is the literal intersection (11).
No third-compound injection is asserted.

## 6. An explicit growing-width range

The new loss also permits $s$ proportional to $r$, rather than only fixed
$s$. We give a conservative explicit range, with no claim of an optimized
threshold.

The Weyl recurrence has the factorial solution

$$
D_r=24\frac{(2r+1)!(2r+3)!}
{r!(r+1)!(r+3)!(r+4)!}.
\tag{14}
$$

Using $\binom{2r}{r}\ge4^r/(2r+1)$ in (14) gives

$$
D_r\ge\frac{96\,16^r}{(r+4)^6},
\qquad
c_A(r)\ge\frac{16\,16^r}{(r+4)^6}
\quad(r\ge1).
\tag{15}
$$

For $1\le s\le r/2$, positive-coefficient binomial estimates with
parameters $1/4$ and $1/7$ give

$$
\begin{aligned}
\binom{2r+s}{s}
&\le (5/4)^{2r+s}4^s
\le\left(\frac{25\sqrt5}{16}\right)^r,\\
\binom{4r+1}{s+2}
&\le (8/7)^{4r+1}7^{s+2}
\le56\left((8/7)^4\sqrt7\right)^r.
\end{aligned}
\tag{16}
$$

Thus their product is at most $56B^r$, where

$$
B=\frac{6400\sqrt{35}}{2401}<16,
\qquad
\rho:=\frac{16}{B}=\frac{2401}{400\sqrt{35}}>\frac{507}{500}.
\tag{17}
$$

The last strict inequality follows by squaring:
$12005^2=144120025>143947440=35\cdot2028^2$.
It suffices for (9), with a strict margin even before subtracting one, that

$$
\rho^r>\frac72(r+4)^6.
\tag{18}
$$

This holds for every $r\ge4096$. Indeed, the first five binomial terms sum
to $1251706003/625000000>2$, so $(507/500)^{50}>2$.
At $r=4096$, the left side of (18) exceeds $2^{81}$,
whereas its right side is less than
$4(2^{13})^6=2^{80}$. The ratio
$(507/500)^r/(r+4)^6$ is increasing thereafter, since

$$
\frac{507}{500}\left(\frac{r+4}{r+5}\right)^6
\ge\frac{507}{500}\left(1-\frac6{r+5}\right)>1.
$$

**Corollary 3.** If $q=2r-1\ge8191$, a single generic full-eta open
simultaneously eliminates every target primitive in the range

$$
\boxed{2\le k\le\lfloor r/2\rfloor+1
=\left\lfloor\frac{q+1}{4}\right\rfloor+1.}
\tag{19}
$$

The same eta open works for every actual alternating matrix with entries
in $L$. Intersecting finitely many nonempty eta opens proves simultaneity.
For smaller $q$, the exact criterion (9) gives the available range without
this conservative estimate; Corollary 2 is one uniform low-degree result.

## 7. Relation to the task and remaining gap

The established second-compound cubic detector already works for odd
$q\ge9$, so its scope is retained and is not weakened by (9). The present
gain concerns higher primitives and the loss in the all-width rank
estimate. It does not solve the requested coefficient-rank-at-least-two
intersection in the second compound.

In particular, neither Corollary 2 nor Corollary 3 claims raw compound
injectivity. Even every primitive detector being injective would still
leave all raw eta-cycle intersections. The separate
[complete transfer theorem](transfer-and-filtration.md) explains how
simultaneous actual compound injections, if proved, control all corrected
differential terms and imply the first-wall kernel equality. Its hypothesis
is stronger than anything proved in this note.

The known decomposable-primitive obstruction to an unrestricted minimum-rank
argument at the largest compound remains intact. Our growing range stops
at about half the needed compound depth. No complete first-wall theorem,
larger-N induction, or generic RC counterexample follows.

All computations here are closed scalar identities and inequalities. No
finite exterior matrix ranks or physical-instance certificates are used.
