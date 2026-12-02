# Backbone exposure and a legitimate source–vacuum transfer

**Status.** Exact finite-volume lower certificates with original source weights. Revealing the actual blue backbone leaves a sourceless blue current on a specified deleted-edge domain. This permits mixed-domain switching without adding an extra current. It gives a two-point deletion-gap certificate and an explicit weighted second-moment certificate for attachment to that backbone. The missing critical input is a lower estimate for the resulting domain-dependent mass or deletion gap. No scale-uniform joining floor is proved.

## 1. The vacuum comes from the original blue current

Work in a finite free nearest-neighbor graph \(\Gamma=(V,E)\) at zero field and \(\beta=\beta_c\). Take four distinct sources with pairing \(ac\mid bd\). Sample the original independent integer currents \(n_r\sim\mathbf P_\Gamma^{ac}\), \(n_b\sim\mathbf P_\Gamma^{bd}\).

Fix an edge ordering before sampling and explore the blue native backbone \(\gamma\) from \(b\) to \(d\): at each visited vertex take the first unexplored odd edge and mark all preceding tested even edges as explored. The exploration stops on first reaching \(d\). Write \(\bar\gamma\) for all explored edges and
\[
H_\gamma=(V,E\setminus\bar\gamma).
\tag{BD1}
\]
The odd backbone may revisit vertices; only edge self-avoidance is used. Every edge of \(\bar\gamma\) has an endpoint on \(V(\gamma)\).

The precise backbone construction and its conditional factorization are [Definition 5.6 and Lemma 5.7 of the primary source][ARM]. Conditional on \(\gamma\), the restriction \(n_b|_{H_\gamma}\) has law \(\mathbf P_{H_\gamma}^{\varnothing}\), independently of the explored blue counts. The red current keeps its original law. These statements follow directly by factoring current weights on \(\bar\gamma\) and its complement: the exploration event is measurable on the former, and the latter has empty source boundary.

Thus the remaining pair is exactly
\[
(n_r,n_b|_{H_\gamma})
\sim\mathbf P_\Gamma^{ac}\otimes\mathbf P_{H_\gamma}^{\varnothing}.
\tag{BD2}
\]
Its second member is part of the original blue current. Its domain is \(H_\gamma\), not the whole lattice.

If \(a\) or \(c\) lies on \(\gamma\), the full source pairs have already joined. Below assume neither lies on \(\gamma\). Write \(G_D(u,v)=\langle\sigma_u\sigma_v\rangle_D\), with all vertices retained when edges are deleted. Disconnected-domain two-point functions are allowed to be zero.

## 2. An exact attachment mass

For \(x\in V(\gamma)\), let
\[
E_x=\{a\leftrightarrow x
 \text{ in }(n_r+n_b|_{H_\gamma})|_{H_\gamma}\}.
\]
This event uses only physical occupied edges. It joins the red source component to the actual blue backbone, so it implies the original full four-source joining event \(J\).

Mixed-domain switching gives
\[
\boxed{
m_\gamma(x):=\mathbf P_{\Gamma,H_\gamma}^{ac,\varnothing}(E_x)
=\frac{G_{H_\gamma}(a,x)G_\Gamma(x,c)}
       {G_\Gamma(a,c)}.
}
\tag{BD3}
\]
This is the specialization of [Eq. (5.10)][ARM] to the two domains above. It can also be derived directly: switch the source pair \(\{a,x\}\) along the \(H_\gamma\)-connection. The two current source sets become \(\{c,x\}\) in \(\Gamma\) and \(\{a,x\}\) in \(H_\gamma\); the latter current supplies the connection automatically. Dividing their partition sums by the original ones proves (BD3).

This is a usable source-plus-vacuum identity because both currents are already present. Replacing \(G_{H_\gamma}(a,x)\) by \(G_\Gamma(a,x)\) in a lower bound is unjustified: edge deletion decreases the former, and it can be zero at a backbone vertex.

## 3. A deletion-gap certificate

The same switching with \(\{a,c\}\) gives
\[
\mathbf P_{\Gamma,H_\gamma}^{ac,\varnothing}
 \bigl(a\leftrightarrow c
       \text{ in }(n_r+n_b|_{H_\gamma})|_{H_\gamma}\bigr)
=\frac{G_{H_\gamma}(a,c)}{G_\Gamma(a,c)}.
\tag{BD4}
\]
On the complementary event, any odd red \(a\)-to-\(c\) path must use an edge of \(\bar\gamma\). Such an edge touches \(V(\gamma)\), and hence the red source path intersects the blue backbone. Therefore
\[
\boxed{
\mathbf P(J\mid\gamma,a,b,c,d)
\ge q_{\mathrm{del}}(\gamma)
:=1-\frac{G_{H_\gamma}(a,c)}{G_\Gamma(a,c)}.
}
\tag{BD5}
\]
The ratio lies in \([0,1]\). This proves a lower bound from a decrease of the physical two-point function on the explored-edge complement. It does not assert equality with the full joining probability: many joining configurations still have an \(a\)-to-\(c\) connection inside \(H_\gamma\).

## 4. A marked second-moment kernel

A second switching supplies an explicit energy bound for several attachment sites. For distinct \(x,y\in V(\gamma)\), the event \(E_x\cap E_y\) equals \(E_x\cap\{x\leftrightarrow y\text{ inside }H_\gamma\}\). Switch the source pair \(\{x,y\}\) within \(H_\gamma\). The resulting source sets are \(\{a,c,x,y\}\) in \(\Gamma\) and \(\{x,y\}\) in \(H_\gamma\), so the second connection is automatic. Consequently
\[
\begin{aligned}
&G_\Gamma(a,c)\,
 \mathbf P_{\Gamma,H_\gamma}^{ac,\varnothing}(E_x\cap E_y)\\
&\quad=
G_{H_\gamma}(x,y)\,
 \langle\sigma_a\sigma_c\sigma_x\sigma_y\rangle_\Gamma\,
 \mathbf P_{\Gamma,H_\gamma}^{acxy,xy}(E_x).
\end{aligned}
\tag{BD6}
\]
When a source partition sum vanishes, the equality is understood in unnormalized form; the right side is zero.

It follows that the nonnegative kernel
\[
\begin{split}
K_\gamma(x,x)&=m_\gamma(x),\\
K_\gamma(x,y)&=
\min\left\{
m_\gamma(x),m_\gamma(y),
\frac{G_{H_\gamma}(x,y)
 \langle\sigma_a\sigma_c\sigma_x\sigma_y\rangle_\Gamma}
 {G_\Gamma(a,c)}
\right\}\quad(x\ne y)
\end{split}
\tag{BD7}
\]
bounds every joint attachment probability from above. The zero-field Lebowitz inequality also gives the explicit two-point-only upper bound
\[
\frac{G_{H_\gamma}(x,y)
 \langle\sigma_a\sigma_c\sigma_x\sigma_y\rangle_\Gamma}
 {G_\Gamma(a,c)}
\le
G_{H_\gamma}(x,y)
\left[
G_\Gamma(x,y)+
\frac{G_\Gamma(a,x)G_\Gamma(c,y)
     +G_\Gamma(a,y)G_\Gamma(c,x)}
     {G_\Gamma(a,c)}
\right].
\tag{BD8}
\]
The term \(G_{H_\gamma}(x,y)G_\Gamma(x,y)\) must be retained. Dropping it would discard a possible neutral-current contribution.

Choose any nonnegative weights \(\alpha_x\), as functions only of the endpoint tuple and revealed backbone. Set
\[
M_\gamma(\alpha)=\sum_{x\in V(\gamma)}\alpha_xm_\gamma(x),
\qquad
\mathcal E_\gamma(\alpha)=
\sum_{x,y\in V(\gamma)}\alpha_x\alpha_yK_\gamma(x,y).
\]
For \(Z=\sum_x\alpha_x\mathbf1_{E_x}\), (BD3) and (BD7) give
\(EZ=M_\gamma\), \(EZ^2\le\mathcal E_\gamma\). Thus
\[
\boxed{
\mathbf P(J\mid\gamma,a,b,c,d)
\ge
\mathcal C_\gamma:=
\sup_{\alpha\ge0,\ \mathcal E_\gamma(\alpha)>0}
 \frac{M_\gamma(\alpha)^2}{\mathcal E_\gamma(\alpha)}.
}
\tag{BD9}
\]
Set \(\mathcal C_\gamma=0\) if all attachment masses vanish. The ratio is at most one because its denominator dominates the true second moment. No positive-semidefiniteness assertion about the entrywise upper kernel \(K_\gamma\) is needed; the argument uses only nonnegative weights.

This is a marked mass/energy certificate on the actual random deleted-edge domain. It is not ordinary electrical capacity. In particular the tree-prism obstruction to an ordinary-capacity lower bound is not bypassed by changing notation.

Define
\[
Q_\Gamma(a,b,c,d;\gamma)=
\begin{cases}
1,&V(\gamma)\cap\{a,c\}\ne\varnothing,\\
\max\{q_{\mathrm{del}}(\gamma),\mathcal C_\gamma\},
  &\text{otherwise}.
\end{cases}
\tag{BD10}
\]
The two lower events are not asserted independent or disjoint; taking their maximum is always valid.

## 5. Original source averaging and cancellation

Use the original compact profiles and define
\[
\pi_{\Gamma,R}(a,b,c,d)=
\frac{f_{1,R}(a)f_{2,R}(b)f_{3,R}(c)f_{4,R}(d)
 G_\Gamma(a,c)G_\Gamma(b,d)}
 {C_{13,\Gamma,R}C_{24,\Gamma,R}}.
\]
At each endpoint tuple, sample the actual blue backbone with its original probability. Let \(\nu_{\Gamma,R}\) denote this full endpoint-and-backbone law. Then
\[
\boxed{
\bar p_{\Gamma,R}\ge
E_{\nu_{\Gamma,R}}Q_\Gamma.
}
\tag{BD11}
\]
All backbones, including those with zero certificate, remain in the expectation.

The cancellation is particularly transparent for the deletion certificate. Put
\[
\rho_\Gamma^{bd}(\gamma)
=G_\Gamma(b,d)\,
 \mathbf P_\Gamma^{bd}(\text{blue backbone}=\gamma).
\]
Since \(\sum_\gamma\rho_\Gamma^{bd}(\gamma)=G_\Gamma(b,d)\), (BD5) implies
\[
\boxed{
\bar p_{\Gamma,R}\ge
\frac{\displaystyle
\sum_{a,b,c,d}\prod_i f_{i,R}(x_i)
 \sum_{\gamma:b\to d}\rho_\Gamma^{bd}(\gamma)
 [G_\Gamma(a,c)-G_{H_\gamma}(a,c)]}
 {C_{13,\Gamma,R}C_{24,\Gamma,R}}.
}
\tag{BD12}
\]
Here \((x_1,x_2,x_3,x_4)=(a,b,c,d)\). This is an original-law average of a two-point deletion loss, with the actual backbone weight and full source normalizers intact.

There is also an annealed second-moment form. For any measurable nonnegative backbone weights, putting them zero on records where they are not used gives
\[
\bar p_{\Gamma,R}\ge
\frac{(E_{\nu_{\Gamma,R}}M_\gamma(\alpha))^2}
 {E_{\nu_{\Gamma,R}}\mathcal E_\gamma(\alpha)}.
\tag{BD13}
\]
It is understood as zero if the numerator vanishes. This follows by applying Cauchy–Schwarz to the same physical witness \(Z\) under the full original law; no favorable-record normalization is removed.

At fixed \(R\), first exhaust free finite volumes. The full joining probability and endpoint prior have their prescribed limits through the switching identity and spin-correlation convergence. Therefore, without asserting convergence of the whole backbone record,
\[
\bar p_R\ge
q_R^*:=\limsup_{\Gamma\uparrow\mathbb Z^3}
 E_{\nu_{\Gamma,R}}Q_\Gamma.
\tag{BD14}
\]
On the inherited SQ scales, [the marked-deficit identity](marked-information-deficit.md) and the already-paid Wick fraction give
\[
\frac{\mathcal D_R}{R}\ge
\frac{g_-}{2\ln2}(q_R^*)^2,
\qquad
\mathfrak B_R(\varphi)\ge w_*q_R^*.
\tag{BD15}
\]

## 6. What the transfer buys, and the remaining cost

A finite tree illustrates a genuine extra mechanism. Take disjoint source paths \(a\)-to-\(c\) and \(b\)-to-\(d\), connected by a chain of \(L\) edges from a vertex of the red path to the terminal \(d\). The native parity supports are the two deterministic disjoint paths. Explore the blue path towards \(d\); the connecting chain is not explored and lies in \(H_\gamma\). Writing \(t=\tanh\beta_c\), (BD3) at \(x=d\) gives
\[
m_\gamma(d)=t^{2L}.
\]
This is exactly the full-current joining probability: every connecting-chain edge is even in both currents, and its union support is independently open with probability \(t^2\). The certificate therefore captures a real completion relay even though native intersection is impossible. It also pays its full exponential cost when \(L\) grows. This is a finite-graph example, not a positive-probability critical-lattice family.

The primary backbone chain rule, [Eq. (5.18)][ARM], controls native backbone occupation from above. It does not reverse (BD3) by providing a lower bound for \(G_{H_\gamma}(a,x)\). Explored even edges can isolate a visited vertex from the remaining domain, so there is no universal pointwise comparison of that factor with \(G_\Gamma(a,x)\).

The open estimate is now explicit: under the original endpoint-and-blue-backbone law, prove either a fixed fraction of red two-point mass lost in (BD12), or nonvanishing marked mass relative to the energy in (BD9)/(BD13). The existing whole-space two-point envelope supplies upper energy bounds after (BD8); it does not control the deleted-domain attachment mass from below. The finite source–vacuum transfer removes a measure mismatch, not this geometric estimate.

[ARM]: https://arxiv.org/pdf/2510.23423v2

