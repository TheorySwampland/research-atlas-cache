# Critical even detection and the regular source chart

Date: 2026-10-28 (Asia/Shanghai).

Status: proved uniform partial results for the actual symplectic-line multiplication tensor. Two generic actual even coefficients detect every vector of its critical even source **before** quotienting by the base image, with an explicit exponential codimension bound. For each actual injective base, the full residual tensor has a nonempty full-evaluation source chart, and generic pairs have no common kernel in that chart. The full residual degree-one pencil problem remains open. No finite exterior instance, enumeration, or numerical rank certificate is used.

This continues the present attempt's [symplectic-line pencil](symplectic-line-pencil.md), [base theorem](symplectic-line-base.md), and [Gram obstruction](line-pencil-gram-obstruction.md). The invariant-tensor argument is the same rank-stratum principle used in the pinned source's joint strong-symbol theorem, but the degrees and the critical equal-dimensional coefficient/source slots here are different. All support, balancing and rank-floor statements needed for this use are proved below.

## 1. The critical symmetric tensor

Fix a symplectic space $W$ with

$$
\dim W=6s+2=2n,\qquad n=3s+1,\qquad s\ge2,
$$

and Lefschetz form $L$. Put $D=L^s$ and

$$
V_0=\Lambda^{2s}W/\mathbb C D,\qquad
T=(\Lambda W/(D))_{4s}\simeq L^{s-1}P_L^{2s+2}W.
$$

Write

$$
K=\binom{6s+2}{2s},\qquad
k=\dim V_0=K-1,\qquad
b=\dim T=\binom{6s+2}{2s+2}-\binom{6s+2}{2s}
=\frac{3s}{s+1}K.
\tag{1}
$$

The actual critical multiplication tensor is

$$
\mu:V_0\otimes V_0\longrightarrow T,
\qquad \mu(\alpha,u)=[\alpha u].
\tag{2}
$$

Both factors have even exterior degree, so $\mu$ is symmetric. The scalar $D$ quotient is legitimate in both factors. This is precisely the first coefficient slot and the first source slot of each unprojected line layer.

### Theorem

Let

$$
\mathcal B_s=\left\{(\alpha_0,\alpha_1)\in V_0^2:
\exists\,u\in V_0\setminus\{0\},\ \mu(\alpha_0,u)=\mu(\alpha_1,u)=0\right\}.
$$

Then $\mathcal B_s$ is Zariski closed, and

$$
\boxed{
\operatorname{codim}_{V_0^2}\mathcal B_s
\ge \left(1-\frac{k}{b}\right)\operatorname{Cat}_{s+2}+1
>\frac{2s-1}{3s}\operatorname{Cat}_{s+2}+1
\ge\frac12\operatorname{Cat}_{s+2}+1.
}
\tag{3}
$$

A nonintegral right side is understood as an ordinary real lower bound for the integral codimension. In particular, two generic actual even coefficients have no common kernel in $V_0$.

The same codimension statement holds after pulling back to the full coefficient pair $(\Lambda^{2s}W)^2$, since the scalar quotient map is surjective and the bad locus is its inverse image.

This theorem concerns a common **constant** kernel before the $CZ$ quotient. It does not assert that one coefficient is injective, that the corresponding pencil has no degree-one kernel, or that the pair remains detecting after the quotient by an actual base image.

## 2. Exact support and symmetric balancing

Write $P^j=P_L^jW$. The two input spaces have the identical decomposition

$$
V_0=\bigoplus_{i=1}^s L^{s-i}P^{2i}.
\tag{4}
$$

The coupling between input indices $i,j$ into $T$ is nonzero exactly when

$$
\boxed{i+j\ge s+1.}
\tag{5}
$$

Necessity follows because the primitive input degrees sum to $2i+2j$, whereas the target primitive degree is $2s+2$.

For sufficiency put $h=i+j-s-1\ge0$. Then $h\le s-1$ and the total prescribed Lefschetz exponent is

$$
(s-i)+(s-j)=s-1-h.
$$

Choose primitive Darboux monomials in the two input degrees, with opposite vectors on exactly $h$ shared pair indices and with all other singleton generators on different indices. Their product has $h$ full pairs and a primitive singleton monomial $\eta$ of degree $2s+2$. The number of unused pair indices is $s-1-h$. Multiplication by the prescribed Lefschetz power completes exactly these pairs. The result is a nonzero multiple of $L^{s-1}\eta$, which survives in $T$. This proves (5).

Set $d_i=\dim P^{2i}$. These dimensions increase strictly for $1\le i\le s$. One way to check this without a parameter enumeration is the primitive-dimension identity

$$
\frac{\dim P^d}{\dim P^{d-2}}
=\frac{N-2d+2}{N-2d+6}
\frac{(N-d+4)(N-d+3)}{d(d-1)},\qquad N=6s+2.
$$

For $2\le d\le2s$ the first factor is at least $(s+2)/(s+4)$ and each of the last two factors is strictly larger than two. Hence the ratio exceeds $4(s+2)/(s+4)>1$.

For the support (5), a prefix of input indices $1,\ldots,r$ can use the opposite prefix $s-r+1,\ldots,s$. If $r<s$, strict dimension growth gives

$$
\sum_{i=1}^r d_i < \sum_{j=s-r+1}^s d_j.
\tag{6}
$$

The supports are nested, so these inequalities imply every proper Hall transport inequality. They yield a transport with positive mass on every supported block and equal prescribed marginals $(d_i)$ on the two sides. For example, first subtract a sufficiently small positive mass on every allowed edge; all proper inequalities remain valid, so a nonnegative transport exists for the remaining marginals, and adding back those edge masses gives strict positivity.

Start with equal invariant Hermitian metrics in the two input spaces. The squared norms of the actual tensor blocks form a symmetric positive array on the support (5). Relative-entropy minimization among transports with marginals $(d_i)$ gives a positive minimizer of the form $q_{ij}=x_i y_j w_{ij}$. Uniqueness and symmetry of the data imply $q_{ij}=q_{ji}$. The support graph is connected and has a loop at $s$; consequently $x_i/y_i$ is constant. Thus the minimizer is realized by using the same positive metric rescaling in the two input copies.

No independent matrix block is substituted for the actual tensor. Schur's lemma on the multiplicity-free input decomposition and the irreducible target then gives the balanced Gram operators

$$
\boxed{
G_{\mathrm{first}}=I_{V_0},\qquad
G_{\mathrm{second}}=I_{V_0},\qquad
G_T=\frac{k}{b}I_T.
}
\tag{7}
$$

The symmetry is retained by this balancing. In particular,

$$
\frac{k}{b}
=\frac{s+1}{3s}\left(1-\frac1K\right)
<\frac{s+1}{3s}\le\frac12.
\tag{8}
$$

## 3. A uniform actual evaluation-rank floor

For $u\ne0$ define

$$
\rho(u)=\operatorname{rank}[V_0\longrightarrow T,\ \alpha\mapsto\mu(\alpha,u)].
$$

Then

$$
\boxed{\rho(u)\ge R_s:=\operatorname{Cat}_{s+2}\qquad(u\ne0).}
\tag{9}
$$

First use a highest source of the $i$th summand,

$$
u_i=L^{s-i}e_1\cdots e_{2i}.
$$

Choose $J\subset\{1,\ldots,2i\}$ with $|J|=i-1$, and let $W'$ be the symplectic complement of these $2i$ full pair planes. Its symplectic rank is $3s+1-2i$. The actual coefficient subspace

$$
f_J P^{2s-i+1}(W')\subset P^{2s}(W)\subset V_0
\tag{10}
$$

is a copy of an irreducible $\operatorname{Sp}(W')$ representation. Its product with $u_i$ is nonzero in $T$: choosing an isotropic highest monomial in (10) reproduces the Darboux construction of the preceding section, with $i-1$ complete pairs. The multiplication restriction is $\operatorname{Sp}(W')$-equivariant, so irreducibility makes it injective.

Put $a=s-i\ge0$. The primitive degree and the symplectic rank in (10) become

$$
s+1+a,\qquad s+1+2a.
$$

Take a symplectic subspace of rank $s+1$ inside $W'$ and $a$ independent isotropic vectors in its complementary symplectic subspace. Wedge multiplication by their product embeds its middle primitive representation into the representation in (10). The embedded dimension is

$$
\binom{2s+2}{s+1}-\binom{2s+2}{s-1}
=\operatorname{Cat}_{s+2}.
$$

Thus every highest source has evaluation rank at least $R_s$.

For an arbitrary nonzero source, choose its largest nonzero primitive index in (4). A generic symplectic translate gives a nonzero highest-weight coefficient in that summand. A strictly dominant cocharacter then degenerates its projective class to that highest line; its highest weight dominates all lower-index summands. Equivariance preserves the rank along the orbit, and rank cannot increase at the limit. This proves (9) for every nonzero source.

## 4. Rank-stratum dimension and the two-coefficient conclusion

Let $Y_\rho\subset V_0\setminus\{0\}$ be a smooth conic stratum of constant evaluation rank $\rho$. At $u\in Y_\rho$, let $K_u\subset V_0$ and $I_u\subset T$ be the evaluation kernel and image. Differentiating local sections of $K_u$ along the stratum gives

$$
\mu(K_u,T_uY_\rho)\subset I_u.
\tag{11}
$$

Consequently the tensor component on $K_u\otimes T_uY_\rho\otimes I_u^\perp$ vanishes. Orthogonal projections in its three slots commute. Using (7), the squared tensor norm on the tangent source slot is $\dim Y_\rho$, while the coefficient-complement and target-image components have norms bounded respectively by $\rho$ and $(k/b)\rho$. Thus

$$
\boxed{\dim Y_\rho\le\left(1+\frac{k}{b}\right)\rho.}
\tag{12}
$$

Unlike the one-coefficient scalar criterion, this bound has a constant greater than one. It is nevertheless strictly less than two, which is exactly what the independent coefficient pair requires.

For a fixed projective source $[u]$ of rank $\rho$, the two equations in the theorem impose $2\rho$ independent linear conditions on $(\alpha_0,\alpha_1)$. Projectivizing the rank stratum subtracts one dimension. The bad incidence over this stratum therefore has codimension at least

$$
2\rho-\left[\left(1+\frac{k}{b}\right)\rho-1\right]
=\left(1-\frac{k}{b}\right)\rho+1.
$$

Use (9), and take the finite union of smooth rank strata, to obtain the first inequality in (3). Projection over $\mathbb P(V_0)$ is proper, so the bad pair locus is closed. Equation (8) proves the remaining inequalities in (3).

This proof uses a rank-stratum bound for the actual symmetric tensor. It does not assume a generic rectangular matrix behavior.

## 5. The residual tensor has a full-evaluation source chart

Now retain an actual base $C:Z\to T$ on its proved injective open, and put $\bar T=T/CZ$, $r=\dim\bar T$. Let $P$ be the full line source and $\mathcal A$ the full effective first-layer coefficient space from [the symplectic-line note](symplectic-line-pencil.md); write $p=\dim P$. The actual residual action is

$$
m:\mathcal A\otimes P\longrightarrow\bar T.
$$

Take the source vector supported only in the last component of $P$, with

$$
u_*=(0,0,0,L^{s-1}).
\tag{13}
$$

On the highest primitive component of its actual last coefficient slot, the unprojected evaluation is

$$
P^{2s+2}W\longrightarrow T,
\qquad \eta\longmapsto[L^{s-1}\eta],
$$

an isomorphism. After quotienting it remains surjective to $\bar T$. Therefore

$$
\Omega_C=
\{u\in P\setminus\{0\}:\operatorname{rank}m(-,u)=r\}
\tag{14}
$$

is a nonempty conic Zariski-open subset of the full source space, for every fixed injective base $C$.

For two independent actual coefficient layers $\theta_0,\theta_1$, the locus of pairs having a common kernel vector in $\Omega_C$ has closure of codimension at least

$$
\boxed{2r-p+1>\frac p3+1.}
\tag{15}
$$

Indeed, every projective source in this chart imposes exactly $2r$ independent conditions on the two layers, whereas its projective parameter dimension is $p-1$. The strict inequality uses the already proved line dimension margin $3r>2p$.

Thus for a generic pair, any common constant kernel is confined to the proper evaluation-rank defect locus $P\setminus\Omega_C$. This is a localization of the residual obstruction; there is no bound here sufficient to eliminate all of those lower-rank strata.

## 6. No extra projective-line cost for proportional pairs

For the actual pencil $xA+yB$, a nonzero proportional source pair $(u_0,u_1)=(\lambda u,\mu u)$ satisfies

$$
Au_0=0,\qquad Au_1+Bu_0=0,\qquad Bu_1=0
$$

if and only if $Au=Bu=0$. This holds also when one of $\lambda,\mu$ is zero. Hence the ratio $[\lambda:\mu]$ imposes no additional existence condition on the coefficients. Its entire projective line lies in the incidence fiber once a common kernel vector exists.

For a projective source rank stratum $S_\rho$, the sharpened sufficient exclusion condition is therefore

$$
\boxed{\dim S_\rho<2\rho,}
\tag{16}
$$

with bad-pair codimension at least $2\rho-\dim S_\rho$. The earlier line note's stronger condition $\dim S_\rho+1<2\rho$ was sufficient but unnecessarily paid for that fiber parameter. Equation (15) is its concrete application on the full-rank chart.

The independent-pair incidence condition, including its exact rank $2e-h$, is unchanged.

## Scope of the advance

The prequotient pair theorem gives an actual uniform detector and a quantitative bad-locus bound for the critical even channel where the scalar one-coefficient Gram criterion cannot succeed. Its target is the full irreducible $T$, which is essential to (7). The quotient by a fixed actual image $CZ$ usually breaks this target irreducibility. No balanced Gram statement for that quotient, no semistability statement, and no preservation of the new codimension bound through that quotient has been proved.

Separately, the regular source chart and its exclusion are proved for the actual quotient, with every base coefficient retained. They leave lower evaluation-rank sources and the independent degree-one source-pair strata unresolved. Consequently this note does not establish four-coefficient levelness, a full line-pencil witness, or any new complete RC range.

## Fourth-batch follow-up

The [source-border theorem](pencil-source-border.md) gives a new joint-incidence proof through the same actual base image, using the original base tensor before quotienting. It supplies a rank floor on the full four-slot source and excludes explicit isotropic-primitive border-rank cones from the common quotient kernel; a smaller threshold is excluded from every member of the generic actual pencil. This result does not assume that the prequotient codimension bound above survives unchanged. High-border-rank source strata remain open.
