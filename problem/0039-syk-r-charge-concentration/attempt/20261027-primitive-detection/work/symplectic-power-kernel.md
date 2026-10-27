# The exact critical-even kernel of a symplectic power

Date: 2026-10-28 (Asia/Shanghai). Status: proved using the established generic weighted-lowering theorem. This records a uniform obstruction to a natural structured coefficient family, not a kernel of the generic full critical tensor.

The only imported rank input is [the established generic weighted-lowering theorem](weighted-lowering-generic.md), including its one-dimensional adjacent defect and its published Cox–Nagata dependency. The actual coefficient spaces are those of [critical-even detection](critical-even-detection.md); the complementary whole-pencil result is [the top primitive reduction](pencil-top-primitive.md).

## 1. Actual map and theorem

Let $s\ge2$, let $W$ be symplectic of dimension $6s+2=2m$, with $m=3s+1$, and write $L$ for its Lefschetz two-form. Set

$$
D=L^s,\qquad
P_0=\Lambda^{2s}W/\mathbb C D,\qquad
T=(\Lambda W/(D))_{4s}.
$$

For a two-form $A\in\Lambda^2W$, consider the actual critical multiplication map

$$
\mu_{A^s}:P_0\longrightarrow T,
\qquad [u]\longmapsto[A^s u].
\tag{1}
$$

**Theorem.** For a generic two-form $A$,

$$
\boxed{\dim\ker\mu_{A^s}=\binom{6s+2}{2s-2}.}
\tag{2}
$$

For every two-form $A$, the left side is at least the right side. Thus no coefficient obtained as an $s$th power of a two-form makes this critical map injective, even before quotienting by the actual base image.

The full coefficient in the original problem ranges over all of $P_0$, not merely this power family. Equation (2) therefore does not prove a generic critical kernel, a common kernel for two coefficients, a degree-one pencil kernel, or failure of RC.

## 2. Generic diagonal form and singleton sectors

For a generic pair consisting of the fixed nondegenerate form $L$ and a two-form $A$, there is a Darboux basis $e_i,f_i$ in which

$$
L=\sum_{i=1}^{m}z_i,\qquad
A=\sum_{i=1}^{m}w_i z_i,\qquad z_i=e_i\wedge f_i,
\tag{3}
$$

with nonzero generic weights $w_i$. This normal form holds on a dense open: the relative endomorphism defined by $A$ is self-adjoint for the symplectic form; its distinct generalized eigenspaces are symplectically orthogonal and nondegenerate. When the Pfaffian polynomial of $A-tL$ has distinct roots, each such space has dimension two, on which a symplectically self-adjoint endomorphism is scalar. Distinct diagonal weights give one point of this nonempty open.

Decompose the exterior algebra by the diagonal torus. A degree-$2s$ source sector specifies $2j$ singleton pair indices, $0\le j\le s$, and chooses $e_i$ or $f_i$ at each of them. If $\eta$ is their wedge, the remaining pair variables form a Boolean algebra with

$$
N=m-2j=3s+1-2j,
\qquad a=s-j,
\tag{4}
$$

and the sector is $\eta(T_N)_a$. Multiplication by $D$ or $A^s$ preserves every such sector. Restricted to it, the two forms in (3) become the ordinary raising form $L_N$ and a weighted form $B_N$ in the remaining Boolean variables.

The target sector modulo $D$ is

$$
\eta\left((T_N)_{2s-j}/L_N^s(T_N)_a\right).
$$

The map by $L_N^s$ on $(T_N)_a$ is injective because

$$
2a+s=3s-2j<N.
$$

Consequently the kernel of multiplication by $B_N^s$ into that quotient has the same dimension as the kernel of the joint map

$$
J_j:(T_N)_a^{\oplus2}\longrightarrow(T_N)_{2s-j},
\qquad (x,y)\longmapsto L_N^s x+B_N^s y.
\tag{5}
$$

For $j=0$, this statement is made before the source quotient by $\mathbb C D$; that one source dimension will be removed at the end.

## 3. The joint cokernel is an actual weighted-lowering kernel

Put

$$
r=a+1=s+1-j.
$$

Frobenius duality identifies the dual cokernel of (5) with

$$
\ker(L_N^s:(T_N)_r\to(T_N)_{r+s})
\cap
\ker(B_N^s:(T_N)_r\to(T_N)_{r+s}).
\tag{6}
$$

Since

$$
N-2r=s-1,
$$

the first kernel in (6) is exactly $P_r(T_N)=\ker f$. Indeed, its primitive string is killed by the $s$th raising power, while every component $L_N^tP_{r-t}$ with $t\ge1$ survives that power. If all $w_i\ne0$, the second kernel is the primitive space of the weighted raising operator $B_N$, namely

$$
\ker f_{w^{-1}},\qquad
f_{w^{-1}}=\sum_iw_i^{-1}\partial_{z_i}.
$$

The two deletion operators commute. Thus

$$
\boxed{
(\operatorname{coker}J_j)^*
\simeq\ker\left(f_{w^{-1}}:P_r(T_N)\to P_{r-1}(T_N)\right).
}
\tag{7}
$$

This is the actual weighted-lowering operator, not a comparison dimension or a general-matrix replacement. Coordinatewise inversion of nonzero weights preserves genericity.

## 4. Use the established generic rank at its exact boundary

Write $\mu_N(t)=\binom Nt-\binom N{t-1}$, with out-of-range binomial coefficients zero. The [generic weighted-lowering theorem](weighted-lowering-generic.md) gives surjectivity for $N\ge3r-1$, and a one-dimensional cokernel when $N=3r-2\ge2r$.

For (4),

$$
N-3r=j-2.
$$

Hence the lowering in (7) is surjective in every sector with $j\ge1$, while its $j=0$ sector has cokernel dimension exactly one. Denote this exceptional contribution by $\delta_j=1$ for $j=0$ and zero otherwise. Equation (7) gives

$$
\dim\operatorname{coker}J_j
=\mu_N(r)-\mu_N(r-1)+\delta_j.
$$

The source and target dimensions of (5) are respectively $2\binom N{r-1}$ and $\binom Nr$. Therefore

$$
\boxed{
\dim\ker J_j
=\binom N{r-2}+\delta_j
=\binom{3s+1-2j}{s-j-1}+\delta_j.
}
\tag{8}
$$

The same generic weights realize these statements in every sector: for each symbolic $s$, the inverse image of each nonempty open condition on a remaining-weight subset is nonempty open in the full weight space; their finite intersection is nonempty. This is a uniform genericity argument and involves no finite-instance calculation.

In the zero-singleton sector, $D=L_N^s$ is a nonzero kernel vector of the quotient multiplication, since $B_N^sD=L_N^sB_N^s$. Passing from $\Lambda^{2s}W$ to $P_0$ removes exactly this one dimension. It cancels the term $\delta_0$ in (8).

## 5. Summation and extension to every two-form

For each $j$, there are $2^{2j}\binom m{2j}$ singleton patterns. After the zero-sector source quotient, the exact generic kernel dimension is

$$
\sum_{j=0}^{s}
2^{2j}\binom m{2j}
\binom{m-2j}{s-j-1}.
\tag{9}
$$

The $j=s$ term is zero. The remaining sum is the coefficient of $x^{2s-2}$ in

$$
(1+2x+x^2)^m=(1+x)^{2m}.
$$

Indeed, choosing $2j$ factors contributing $2x$ and $s-j-1$ contributing $x^2$ gives precisely the summand in (9). Thus (9) equals $\binom{2m}{2s-2}$, proving (2).

The entries of (1) are polynomial in the coefficients of $A$, and the full two-form space is irreducible. The dense diagonalizable open just considered therefore computes its generic maximal rank. All larger minors vanish identically on this coefficient family, so every specialization has at least the generic kernel dimension in (2), including degenerate $A$.

## 6. Consequence for the next actual-pencil step

The theorem rules out using a single two-form power as an injective critical-even coefficient witness. The loss is exact and large: it equals the entire dimension of $\Lambda^{2s-2}W$.

It remains compatible with the complete common-constant-kernel theorem for two generic full coefficients and with whole-pencil detection of the lower critical layers. It does not force the two power-coefficient kernels to coincide, and it makes no claim about a pencil of two such powers. General critical coefficients and the actual quotient-bundle problem remain separate.
