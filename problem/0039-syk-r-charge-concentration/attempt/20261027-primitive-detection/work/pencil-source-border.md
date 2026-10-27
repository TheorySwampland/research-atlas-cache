# Detection of low border-rank sources in the actual quotient

Date: 2026-10-28 (Asia/Shanghai).

Status: proved uniform progress for the actual base quotient. For every $s\ge2$, a generic actual base and two actual first layers have no common constant kernel whose source has bounded border rank with respect to isotropic primitive highest-weight atoms. The explicit allowed rank grows exponentially with $s$. The proof retains the same actual $CZ$ quotient throughout. It does not prove absence of all common kernels. A one-layer version additionally forces the entire source line of an independent degree-one kernel to avoid a specified lower-border-rank secant cone, but it does not settle all independent source pairs.

No finite exterior instance, enumeration, numerical rank certificate, or arbitrary-matrix substitution is used.

## 1. Actual parameter space

Use a symplectic space $W$ of dimension $6s+2$, with Lefschetz form $L$, and set $D=L^s$. Retain the line spaces

$$
\begin{aligned}
P&=(\Lambda^{2s}W/\mathbb C D)
\oplus(\Lambda^{2s-1}W)^2\oplus\Lambda^{2s-2}W,\\
Z&=\Lambda^{2s-1}W\oplus(\Lambda^{2s-2}W)^2
\oplus\Lambda^{2s-3}W,\\
T&=(\Lambda W/(D))_{4s}\simeq L^{s-1}P_L^{2s+2}W.
\end{aligned}
\tag{1}
$$

The base coefficients range in their full effective space

$$
\mathcal B=
\Lambda^{2s+1}W/(DW)
\oplus\bigl(\Lambda^{2s+2}W/(D\Lambda^2W)\bigr)^2
\oplus\Lambda^{2s+3}W/(D\Lambda^3W).
$$

Their actual bilinear multiplication tensor is

$$
\mathfrak c:\mathcal B\otimes Z\longrightarrow T,
\qquad C_\gamma(z)=\mathfrak c(\gamma,z).
$$

The signs of the odd base channels from the line presentation can be absorbed into their coefficient coordinates and have no effect on any rank or Gram estimate.

One first layer ranges in

$$
\mathcal A=(\Lambda^{2s}W/\mathbb C D)
\oplus\bigl(\Lambda^{2s+1}W/(DW)\bigr)^2
\oplus\Lambda^{2s+2}W/(D\Lambda^2W),
$$

with its actual unprojected tensor

$$
\mathfrak m:\mathcal A\otimes P\longrightarrow T.
\tag{2}
$$

All three coefficient groups $\gamma,\theta_0,\theta_1$ are independent original coefficient layers. The parameter space in this note is exactly

$$
\mathscr P=\mathcal B\oplus\mathcal A\oplus\mathcal A.
$$

On the proved nonempty base-injection open, define

$$
\bar T_\gamma=T/C_\gamma Z,
\qquad A=\overline{\mathfrak m(\theta_0,-)},\quad
B=\overline{\mathfrak m(\theta_1,-)}.
\tag{3}
$$

A common kernel $Au=Bu=0$ is equivalent to the existence of $z_0,z_1\in Z$ such that

$$
\mathfrak m(\theta_0,u)=C_\gamma z_0,
\qquad
\mathfrak m(\theta_1,u)=C_\gamma z_1.
\tag{4}
$$

These are the equations used in the proof, with the same base coefficient in both rows.

## 2. Statement

Let

$$
\mathcal R_s=\frac{4^{s-1}}{s}\operatorname{Cat}_{s+2},\qquad
\operatorname{Cat}_n=\frac1{n+1}\binom{2n}{n},
\tag{5}
$$

and put $b=\dim T$, $c=\dim Z$. The [actual base theorem](symplectic-line-base.md) supplies invariant metrics with

$$
G_Z=I,\qquad G_{\mathcal B}\le\alpha_s I,\qquad
G_T=\beta_s I,
\tag{6}
$$

where

$$
\alpha_s<\frac14,\qquad
\beta_s=\frac cb
=\frac{(3s+2)(2s+1)}{(4s+5)(4s+3)}<\frac38.
\tag{7}
$$

### General source-cone theorem

Let $X\subset P$ be any closed cone, and let $d_X=\dim X$. The closure of the locus of triples in $\mathscr P$ admitting (4) for some $u\in X\setminus\{0\}$ has codimension at least

$$
\boxed{2(1-\beta_s)\mathcal R_s-d_X+1.}
\tag{8}
$$

A negative right side is simply a vacuous bound. Whenever it is positive, a nonempty coefficient open excludes all such sources simultaneously. That open intersects the established base-injection open.

More precisely, if $X_\rho$ is a constant unprojected evaluation-rank stratum inside $X\setminus\{0\}$, the corresponding bound is

$$
\boxed{2(1-\beta_s)\rho-\dim X_\rho+1.}
\tag{9}
$$

Equation (8) follows from the uniform actual rank floor proved below.

### Isotropic primitive border-rank consequence

In each of the four direct summands of $P$, take the cone over every primitive highest-weight orbit, with its prescribed Lefschetz factor. More explicitly, the atom cone $\mathfrak X_s\subset P$ is the union of:

- vectors supported in the first slot of the form $L^{s-i}\eta$, $1\le i\le s$, with $\eta$ an isotropic decomposable $2i$-form;
- vectors supported in either middle slot of the form $L^{s-1-i}\eta$, $0\le i\le s-1$, with $\eta$ an isotropic decomposable $(2i+1)$-form;
- vectors supported in the last slot of the form $L^{s-1-i}\eta$, $0\le i\le s-1$, with $\eta$ an isotropic decomposable $2i$-form; for $i=0$ this is the line $\mathbb C L^{s-1}$.

Let $\Sigma_h$ be the Zariski closure of sums of $h$ such atoms, with $\Sigma_0=\{0\}$. This defines border rank relative to the specified union of highest-weight cones, not ordinary matrix rank or unrestricted decomposable-form rank.

Set

$$
g_s=6s^2+5s+1,\qquad
H_s=\left\lfloor\frac{5\mathcal R_s}{4g_s}\right\rfloor.
\tag{10}
$$

Then $H_s\ge1$ for all $s\ge2$. A generic actual triple $(\gamma,\theta_0,\theta_1)$, with $C_\gamma$ injective, satisfies

$$
\boxed{
\ker A\cap\ker B\cap\Sigma_{H_s}=\{0\}.
}
\tag{11}
$$

In fact, the bad-triple locus for $\Sigma_{H_s}$ has codimension strictly greater than one. Thus any remaining common constant kernel must have isotropic primitive border rank greater than $H_s$.

The atom cones span the full source, but $\Sigma_{H_s}$ is not asserted to equal the full source. Formula (11) is a positive actual-quotient result on a uniformly specified source class, not a proof of all-source detection.

## 3. Improved rank floor in the full unprojected source

For $0\ne u\in P$ let

$$
\rho(u)=\operatorname{rank}[\mathcal A\to T,\ \theta\mapsto\mathfrak m(\theta,u)].
$$

We prove

$$
\boxed{\rho(u)\ge\mathcal R_s\qquad(0\ne u\in P).}
\tag{12}
$$

This strengthens the [critical-even Catalan floor](critical-even-detection.md) by using many independent Darboux slices, and it treats all four source slots. The floor $\mathcal R_s$ is allowed to be rational; an integral rank at least this real number is, of course, at least its ceiling.

We use the elementary estimate

$$
\binom{2n}{n}\ge\frac{4^n}{2\sqrt n}\qquad(n\ge1).
\tag{12a}
$$

It holds with equality at $n=1$. The successive binomial ratio is $4(1-1/(2n+2))$, and

$$
\left(1-\frac1{2n+2}\right)^2
=\frac n{n+1}+\frac1{4(n+1)^2}\ge\frac n{n+1},
$$

so induction proves (12a). This is a scalar inequality, not an exterior-instance computation.

### First slot

Use a highest primitive source

$$
u_i=L^{s-i}e_1\cdots e_{2i},\qquad 1\le i\le s.
$$

Let $S=\{1,\ldots,2i\}$ and let $W'$ be the symplectic complement of those full pair planes. Its symplectic rank is $3s+1-2i$. For every subset $J\subset S$ of size $i-1$, use the actual highest primitive coefficient slice

$$
f_JP^{2s-i+1}(W')\subset P^{2s}(W)\subset\mathcal A.
\tag{13}
$$

Its multiplication by $u_i$ is nonzero and injective. To see this, choose an isotropic highest monomial $\eta$ of degree $2s-i+1$ in $W'$. The product has the $i-1$ full pairs in $J$ and a singleton monomial of total degree $2s+2$. The source factor $L^{s-i}$ completes exactly the other complementary pairs. Thus the image is a nonzero multiple of $L^{s-1}$ times that primitive monomial. The map on (13) is equivariant for $\operatorname{Sp}(W')$, and its coefficient representation is irreducible, so it is injective.

The images for distinct $J$ are independent. Under the torus of the selected pair planes, the image has weight one exactly on $S\setminus J$ and weight zero on $J$. Multiplication by $L$ and quotienting by $L^s$ preserve these weights, so different $J$ lie in different target weight spaces.

Put $a=s-i$. The symplectic rank and primitive degree in (13) are respectively

$$
s+1+2a,\qquad s+1+a.
$$

Split $W'$ into a symplectic space of rank $s+1$ and a complementary symplectic space of rank $2a$. Choose a maximal isotropic subspace of dimension $2a$ in the latter. Wedge multiplication embeds

$$
P^{s+1}(\mathbb C^{2s+2})\otimes
\Lambda^a\mathbb C^{2a}
\hookrightarrow P^{s+1+a}(W').
\tag{14}
$$

Both factors are primitive and lie in orthogonal summands; their products are primitive and the external wedge map is injective. Hence

$$
\rho(u_i)\ge
\binom{2i}{i-1}\binom{2a}{a}\operatorname{Cat}_{s+2}.
\tag{15}
$$

For $i,a\ge1$, equation (12a) and $i/(i+1)\ge1/2$ give

$$
\binom{2i}{i-1}\binom{2a}{a}
=\frac i{i+1}\binom{2i}{i}\binom{2a}{a}
\ge\frac{4^s}{8\sqrt{ia}}
\ge\frac{4^{s-1}}s,
$$

since $i+a=s$ and $\sqrt{ia}\le s/2$. If $a=0$, (12a) gives instead

$$
\binom{2s}{s-1}\ge\frac{4^s}{4\sqrt s}
\ge\frac{4^{s-1}}s.
$$

Thus (15) gives (12) for every first-slot highest source.

### Middle slot

A highest source is

$$
u_i=L^{s-1-i}e_1\cdots e_{2i+1},\qquad 0\le i\le s-1.
$$

For every $i$-element subset $J$ of its selected pair indices, use

$$
f_J P^{2s+1-i}(W')\subset P^{2s+1}(W),
$$

where $W'$ has symplectic rank $3s-2i$. The same nonzero primitive product and distinct-weight argument makes these slices injective with independent images.

With $a=s-1-i$, the remaining primitive degree and symplectic rank are $s+2+a$ and $s+2+2a$. The analogue of (14) therefore gives

$$
\rho(u_i)\ge
\binom{2i+1}{i}\binom{2a}{a}\operatorname{Cat}_{s+3}
\ge\frac{4^{s-1}}{2(s-1)}\operatorname{Cat}_{s+3}
>\mathcal R_s.
\tag{16}
$$

Here $i+a=s-1\ge1$. When both indices are positive, (12a) bounds the binomial product below by $4^{s-1}/(4\sqrt{ia})\ge4^{s-1}/(2(s-1))$. When one is zero, the same lower bound follows directly from (12a). The final strict comparison follows from

$$
\frac{\operatorname{Cat}_{s+3}}{\operatorname{Cat}_{s+2}}
=\frac{2(2s+5)}{s+4}>\frac{2(s-1)}s,
$$

whose cross-multiplied difference reduces to $s^2+2s+4>0$.

The two middle slots are independent copies of this argument.

### Last slot

For the highest source $L^{s-1-i}e_1\cdots e_{2i}$, $0\le i\le s-1$, use the slices

$$
f_JP^{2s+2-i}(W')\subset P^{2s+2}(W),\qquad |J|=i.
$$

Now $a=s-1-i$ gives the remaining degree and symplectic rank $s+3+a$ and $s+3+2a$. Thus

$$
\rho(u_i)\ge
\binom{2i}{i}\binom{2a}{a}\operatorname{Cat}_{s+4}
\ge\frac{4^{s-1}}{2(s-1)}\operatorname{Cat}_{s+4}
>\mathcal R_s.
\tag{17}
$$

For $i=0$, the same argument includes the invariant source $L^{s-1}$; its actual evaluation is in fact surjective to $T$.

### Arbitrary source

Inside any one source slot, a nonzero vector degenerates under a generic symplectic translate followed by a strictly dominant cocharacter to the highest line of its largest nonzero primitive component. Evaluation rank is invariant on the group orbit and cannot increase in the limit. Equations (15)--(17) therefore apply to every nonzero vector in each slot.

For a vector with several nonzero slots, the first-layer coefficient slots vary independently. Its evaluation image contains the image obtained by using only any chosen nonzero source slot. The same rank floor follows. This proves (12) in the full source $P$.

## 4. Joint incidence through the actual base image

Fix $0\ne u\in P$, write $\rho=\rho(u)$, and let

$$
J_u=\mathfrak m(\mathcal A,u)\subset T,\qquad \dim J_u=\rho.
$$

For a source pair $z=(z_0,z_1)\in Z^2$, consider the actual base evaluation modulo this fixed subspace:

$$
\mathcal B\longrightarrow (T/J_u)^2,
\qquad
\gamma\longmapsto
(C_\gamma z_0,C_\gamma z_1)\bmod J_u^2.
\tag{18}
$$

Let its rank be $\sigma$. The tensor $\mathfrak c$ repeated in these two rows has source Gram $I_{Z^2}$, coefficient Gram at most $2\alpha_sI$, and target Gram $\beta_sI_{T^2}$, by (6). The coefficient is shared across the two rows; the factor two in its Gram is retained.

On any smooth constant-rank stratum $Y_\sigma\subset Z^2$ for (18), let $K_z\subset\mathcal B$ be its coefficient kernel. Differentiating its local sections in a source tangent direction gives

$$
\mathfrak c^{(2)}(K_z,T_zY_\sigma)\subset I_z,
\tag{19}
$$

where $I_z\subset T^2$ is the full inverse image of the rank-$\sigma$ quotient image. It has dimension exactly

$$
\dim I_z=2\rho+\sigma,
\qquad \operatorname{codim}_{\mathcal B}K_z=\sigma.
$$

Projecting the tensor onto the tangent source and using the vanishing of its component on $K_z\otimes T_zY_\sigma\otimes I_z^\perp$ yields

$$
\begin{aligned}
\dim Y_\sigma
&\le 2\alpha_s\sigma+\beta_s(2\rho+\sigma)\\
&=\vartheta_s\sigma+2\beta_s\rho,
\qquad
\vartheta_s=2\alpha_s+\beta_s<\frac78<1.
\end{aligned}
\tag{20}
$$

This argument uses the original invariant metrics before projection. No invariance, balancing, or semistability is assumed for $T/J_u$ or $T/CZ$.

For fixed $(u,z_0,z_1)$, the equations (4) impose exactly

$$
\boxed{2\rho+\sigma}
\tag{21}
$$

independent linear conditions on $(\gamma,\theta_0,\theta_1)$. The two independent first layers contribute $J_u^2$; the remaining contribution of the shared base coefficient is exactly (18).

Let $X_\rho$ be a source evaluation-rank stratum. The source pairs $(u,z)$ over it, with the rank in (18) equal to $\sigma$, have dimension at most

$$
\dim X_\rho+\vartheta_s\sigma+2\beta_s\rho.
$$

Common scaling of $u,z_0,z_1$ is free because $u\ne0$, and does not change (4). Projectivizing this common scaling subtracts one source dimension. Combining with (21), the corresponding bad incidence has codimension at least

$$
\begin{aligned}
2\rho+\sigma-\dim X_\rho-\vartheta_s\sigma-2\beta_s\rho+1
&=2(1-\beta_s)\rho-\dim X_\rho
 +(1-\vartheta_s)\sigma+1\\
&\ge2(1-\beta_s)\rho-\dim X_\rho+1.
\end{aligned}
\tag{22}
$$

There are finitely many ranks and algebraic rank strata. Taking their union and the closure of its projection cannot increase dimension, so (22) proves (9). Use $\dim X_\rho\le d_X$ and (12) to obtain (8).

The good open obtained this way is an open in the full actual coefficient space. Its intersection with the independently proved nonempty base-injection open is nonempty because that space is irreducible. Thus the proof provides the actual quotient conclusion (3). Pullback along the surjections from the original coefficient layers preserves the nonempty open, which can also be intersected with the inherited original top-injection open; the unused two-plane coefficient layer remains free.

## 5. Source border rank and its uniform threshold

For an isotropic $r$-plane in a $6s+2$ dimensional symplectic space, the projective highest-weight orbit has dimension

$$
\dim\operatorname{IG}(r,6s+2)
=r(6s+2-r)-\frac{r(r-1)}2.
\tag{23}
$$

Indeed, isotropy imposes $\binom r2$ independent conditions on the tangent space of the ordinary Grassmannian. This dimension is increasing for integers $0\le r\le2s$. At $r=2s$ it equals $6s^2+5s$. Adding one for the affine cone gives $g_s$ in (10). The invariant atom with $r=0$ has cone dimension one and also satisfies this bound.

Every atom cone therefore has dimension at most $g_s$. A finite union has that same dimension bound, and the closure of the addition image of $h$ copies has dimension at most

$$
\dim\Sigma_h\le h g_s.
\tag{24}
$$

For $h=H_s$, (10), (7), and (24) give

$$
\dim\Sigma_{H_s}
\le H_sg_s\le\frac54\mathcal R_s
<2(1-\beta_s)\mathcal R_s.
$$

The bad-locus codimension in (8) is therefore strictly greater than one. This proves (11).

For completeness, $H_s\ge1$ is a uniform scalar inequality. At the initial value $s=2$, $\mathcal R_2=28$ and $g_2=35$, so $5\mathcal R_2/4=g_2$. The successive ratio of $\mathcal R_s$ is

$$
\frac{\mathcal R_{s+1}}{\mathcal R_s}
=\frac{8s(2s+5)}{(s+1)(s+4)}\ge8,
$$

while $g_{s+1}/g_s<3$ for $s\ge2$, since

$$
3g_s-g_{s+1}=12s^2-2s-9>0.
$$

This proves $5\mathcal R_s/4\ge g_s$ for every $s\ge2$. These are scalar dimension inequalities; no exterior-instance calculation is being performed.

The bound $\mathcal R_{s+1}/\mathcal R_s\ge8$ follows from $s(2s+5)-(s+1)(s+4)=s^2-4\ge0$. The atom cones linearly span each primitive summand, hence all of $P$. Thus the defined border rank is finite for every source vector. Its threshold $H_s$ grows exponentially, but the proof supplies no assertion that this threshold reaches the generic border rank of the full source.

## 6. Exact limitation and continuation

This result improves the earlier regular-source-chart localization in a different direction. The regular chart misses the critical even slot entirely whenever its evaluation rank is bounded by the coefficient dimension $k<\dim\bar T$. The new joint-incidence argument does handle that slot and other source slots after the same actual base quotient, on an explicitly controlled family of source vectors and their secant closures.

A proportional degree-one pencil source $(u_0,u_1)=(\lambda u,\mu u)$ solves the three pencil equations exactly when $Au=Bu=0$. Therefore (11) also excludes all proportional degree-one sources whose common vector has the stated border-rank bound.

The remaining common-kernel problem is confined to sources of larger isotropic primitive border rank. The one-layer version below imposes an endpoint restriction on independent pairs, whose full incidence problem still retains the previous exact $2e-h$ condition. Proving that all remaining rank strata satisfy (9), or finding additional structure for independent pairs, would be a further step. No four-coefficient levelness theorem or new complete RC range follows from the present result alone.


## 7. One-layer version and the endpoint of a degree-one kernel

The same argument also applies to one first layer. For a closed source cone $X$ of dimension $d_X$, the closure of the coefficient locus admitting

$$
\mathfrak m(\theta,u)=C_\gamma z,
\qquad 0\ne u\in X,
$$

has codimension at least

$$
\boxed{(1-\beta_s)\mathcal R_s-d_X+1.}
\tag{25}
$$

Indeed, for fixed $u$ of rank $\rho$, the base evaluation modulo $J_u$ has some rank $\sigma$. Its source rank stratum has dimension at most

$$
(\alpha_s+\beta_s)\sigma+\beta_s\rho,
$$

because the lifted target image now has dimension $\rho+\sigma$. The actual coefficient equation has rank $\rho+\sigma$. After projectivizing the common source scaling, the bad incidence codimension is at least

$$
(1-\beta_s)\rho-d_X
 +(1-\alpha_s-\beta_s)\sigma+1
\ge (1-\beta_s)\rho-d_X+1.
$$

Use (12) to obtain (25). The shared-base argument in Section 4 is its two-row version; both work because $\ell\alpha_s+\beta_s<1$ for $\ell=1,2$.

Define

$$
H_s^{(1)}=\left\lfloor\frac{5\mathcal R_s}{8g_s}\right\rfloor,
\qquad H_s^{(2)}=H_s.
\tag{26}
$$

For a generic actual pair $(\gamma,\theta)$, with base injective, its quotient map has

$$
\boxed{\ker\overline{\mathfrak m(\theta,-)}\cap\Sigma_{H_s^{(1)}}=\{0\}.}
\tag{27}
$$

The strict margin is $1-\beta_s>5/8$. This one-layer threshold is nonzero for all $s\ge3$: $\mathcal R_s/g_s$ increases by a factor greater than $8/3$ at each step, while at $s=2$ the quantity $5\mathcal R_s/(8g_s)$ is $1/2$. Thus the next value already exceeds one and subsequent values increase. For $s=2$, $H_s^{(1)}=0$ and the statement is vacuous.

For the two actual pencil layers, the two one-layer good opens and the two-layer good open have a nonempty intersection in the same irreducible coefficient space. Consequently any homogeneous degree-one kernel satisfying

$$
Au_0=0,\qquad Au_1+Bu_0=0,\qquad Bu_1=0
$$

has the following necessary complexity condition:

$$
\boxed{
 u_0\ne0\ \Longrightarrow\ \operatorname{br}_{\mathfrak X_s}(u_0)>H_s^{(1)},
 \qquad
 u_1\ne0\ \Longrightarrow\ \operatorname{br}_{\mathfrak X_s}(u_1)>H_s^{(1)}.
}
\tag{28}
$$

For a proportional nonzero pair, the common source vector has the stronger bound $\operatorname{br}_{\mathfrak X_s}(u)>H_s^{(2)}$ by (11).

There is a coordinate-independent strengthening. The one-layer bad locus for $\Sigma_{H_s^{(1)}}$ has codimension strictly greater than one, since

$$
(1-\beta_s)\mathcal R_s-H_s^{(1)}g_s+1
\ge\left(\frac38-\beta_s\right)\mathcal R_s+1>1.
\tag{29}
$$

For a fixed $[\lambda:\mu]\in\mathbb P^1$, the map

$$
(\gamma,\theta_0,\theta_1)\longmapsto
(\gamma,\lambda\theta_0+\mu\theta_1)
$$

is a surjective linear map. The inverse image of the one-layer bad locus therefore has the same codimension. Allowing $[\lambda:\mu]$ to vary costs only one parameter dimension, so (29) still leaves a proper closed bad locus after taking its incidence projection and closure. Thus a generic actual pencil, with its same fixed base $\gamma$, satisfies

$$
\ker\bigl(\lambda A+\mu B\bigr)\cap\Sigma_{H_s^{(1)}}=\{0\}
\qquad\text{for every }[\lambda:\mu]\in\mathbb P^1.
\tag{30}
$$

When $u_0,u_1$ are independent, their linear kernel section evaluates to $\lambda u_0+\mu u_1$, and these values parametrize the whole projective source line. Equations (30) and the polynomial kernel identity therefore yield

$$
\boxed{
\mathbb P\langle u_0,u_1\rangle
\cap\mathbb P(\Sigma_{H_s^{(1)}})=\varnothing.
}
\tag{31}
$$

For a proportional source, the common vector obeys the stronger two-layer threshold $H_s^{(2)}$ already proved above. These necessary source-complexity conditions retain the mixed pencil equation but do not prove that all independent source planes are excluded. The full independent-pair and high-border-rank problems remain open.

## Fifth-batch follow-up

The [rank-profile and large-subspace theorem](pencil-rank-profile.md) strengthens these exclusions using affine fibers of the actual source. Common kernels must satisfy $r_{\rm rest}<\rho/4$ and $r_{\rm rest}<r_{\rm crit}/3$; the entire noncritical source has no common kernel. A critical border-rank cylinder is excluded with arbitrary other components, and three large noncritical coordinate subspaces are detected by every member of the actual pencil. These new statements retain the same base image and complement the whole-source border-rank bounds above.


## Sixth-batch continuation

The [ordered Gram theorem](pencil-ordered-gram.md) now proves complete vanishing of the actual common constant kernel and detects the full noncritical source in every pencil direction. Thus the common-kernel exclusions in this note are superseded by that stronger theorem. The full-source evaluation-rank floor remains an input to its quantitative codimension bound; whole-pencil border-rank restrictions remain available for the independent critical-pair problem.
