# Zero entropy of submacroscopic cyclotomic principal layers

Date: 2026-10-28. Twelfth continuation. This note proves an unconditional elimination theorem for explicit parts of the **complete signed index**. Its conclusion is an exact invariance of the original local coefficient-window rates after removing those parts. It is not a lower bound on the remaining contribution or a resolution of the gravitational comparison.

The algebraic input is [cyclotomic rank descent](cyclotomic-rank-descent.md). All source variables, the relation $q=xuv/p$, and the original SU normalization are retained.

## Norm and principal-layer definition

For a finite original coefficient array set
\[
\|F\|_{L,K}=\sum_{\substack{0\le a\le L\\0\le b+c+d\le K}}
\left|[x^a u^b v^c p^d]F\right|.
\tag{1}
\]
Only the physically supported transverse exponents occur; at fixed $K$ they obey $0\le b,c\le K$ and $|d|\le K$. Absolute values are taken **after** the complete signed coefficient has been formed. For a scalar polynomial prefix, $\|[F]_{H\le K}\|_1$ includes all its scalar powers.

Fix $N\ge2$, $1\le k\le N$, a primitive $k$th root $\zeta$, and write $N=qk+r$, $0\le r<k$. The maximal scalar pole order is
\[
d_{N,k}=\begin{cases}N-1,&k=1,\\ \lfloor N/k\rfloor,&k\ge2.\end{cases}
\]
In the local variable $z=1-x/\zeta$, write coefficientwise in the transverse variables
\[
\mathcal I_{SU(N)}(\zeta(1-z))
=z^{-d_{N,k}}\sum_{j\ge0}B_{N,\zeta,j}(u,v,p)z^j.
\tag{2}
\]
Some of these series may vanish at particular transverse coefficients. For $0\le s<d_{N,k}$ define the **top $s+1$ Laurent layers** by
\[
\mathcal L_{N,\zeta,s}(x,u,v,p)
=\sum_{j=0}^{s}B_{N,\zeta,j}(u,v,p)
                  (1-x/\zeta)^{-(d_{N,k}-j)}.
\tag{3}
\]
This is a specified piece of the exact scalar partial-fraction expansion after all signed source contributions are assembled. It is not an independently normalized residue sector. Its expansion at $x=0$ defines its original four-variable coefficients.

Define the effective rank
\[
R=\max\{2,r+ks\},\qquad D=(R+2)K.
\tag{4}
\]
Since $s<d_{N,k}$, one has $R\le N$. The role of $R$ comes from exact jet descent, not a physical rank substitution in the original observable.

## Main theorem

Let $L_N,K_N=O(N^2)$. Allow $k_N$, its primitive root $\zeta_N$, and the depth $s_N<d_{N,k_N}$ to depend on rank. If
\[
\boxed{R_N=\max\{2,N\bmod k_N+k_Ns_N\}=o(N),}
\tag{5}
\]
then
\[
\boxed{
\frac1{N^2}\log\left(1+\|\mathcal L_{N,\zeta_N,s_N}\|_{L_N,K_N}\right)
\longrightarrow0.
}
\tag{6}
\]
The estimate is uniform for $L_N,K_N\le C N^2$ at fixed $C$ and for any common bound $R_N\le R_*(N)=o(N)$.

In particular, at any fixed scalar root of unity, an arbitrary $o(N)$ number of the most singular Laurent layers has zero quadratic entropy. At a root whose order grows with rank, the correct condition is the effective rank (5), not the root order alone: a macroscopic remainder $N\bmod k$ can already retain a macroscopic core in the leading layer.

The proof gives the explicit analytic estimate
\[
\begin{split}
\|\mathcal L_{N,\zeta,s}\|_{L,K}
\le{}&\binom{L+N}{N}\, e^{\mathcal B(R,K)}
 (s+1)^2 k^N\\
&\times\bigl[16Nk(1+2N)(D+1)\bigr]^s,
\end{split}
\tag{7}
\]
where
\[
\mathcal B(R,K)=1+R\log[4(D+1)]
                    +6R^{2/3}(K+1)^{2/3}.
\tag{8}
\]
The constants serve a vanishing-rate argument; they are not a proposed numerical entropy cap.

## A scalar-resummed low-rank coefficient bound

The important estimate is better than replacing the entire scalar source by its adjoint-dimension supremum. The pure scalar integral is retained **exactly**.

For $0<\rho,t<1$, define the weighted coefficient norm by weights $\rho^a t^{b+c+d}$. These are admissible original radii: $|x|=\rho$, $|u|=|v|=|p|=t$, and $|q|=\rho t$. Let $\gamma_\ell=\|g(x^\ell,u^\ell,v^\ell,p^\ell)\|_{\rho,t}$. The complete physical letter gives
\[
\gamma_\ell\le
\frac{12t^\ell}{(1-t^\ell)^2}.
\]
Indeed the numerator of $h$ has norm at most $4t^\ell+2t^{2\ell}$; its denominator is bounded below by $(1-t^\ell)^2$, and the factor $1-x^\ell$ costs at most two. Thus, for $t=e^{-\beta}$,
\[
G(t):=\sum_{\ell\ge1}\frac{\gamma_\ell}{\ell}
\le\frac{12\zeta(3)}{\beta^2}<\frac{15}{\beta^2}.
\tag{9}
\]
Here $e^{-y}/(1-e^{-y})^2=1/[4\sinh^2(y/2)]\le y^{-2}$. The elementary estimate $\zeta(3)<5/4$ follows by keeping its first two terms and bounding the tail by $\int_2^\infty x^{-3}dx$.

For a rank-$m$ gauge matrix, only the perturbation $g$ is bounded using $|\operatorname{Tr}U^\ell|^2\le m^2$. The scalar term is still integrated with Haar measure. Coefficientwise majorization, followed by that integral, gives
\[
\|\mathcal I_{U(m)}\|_{\rho,t}
\le e^{m^2G(t)}
\int_{U(m)}\exp\sum_{\ell\ge1}\frac{\rho^\ell}{\ell}
                 |\operatorname{Tr}U^\ell|^2\,dU
=\frac{e^{m^2G(t)}}{(\rho;\rho)_m}.
\tag{10}
\]
The last equality is the exact pure-scalar Cauchy/Schur integral, equivalently the inherited scalar fermion partition function. Norm majorization is applied before the gauge integral only for this upper estimate; it is never used as a signed lower bound.

Multiplication by the actual numerator factor and the **one** full SU correction gives
\[
\boxed{
\|\mathscr P_m\|_{\rho,t}
\le\prod_{j=1}^m\frac{1+\rho^j}{1-\rho^j}\,
                  e^{(m^2+1)G(t)}.
}
\tag{11}
\]
It also holds for $m=0$ with $\mathscr P_0=\operatorname{PE}[-g]$. For $m=1$ it is merely a redundant upper bound on $\mathscr P_1=1$.

For every $m\le R$, the scalar degree of $[\mathscr P_m]_{H\le K}$ is at most $D$. At rank zero the degree is at most $2K$, also below $D$. Removing the coefficient weights therefore costs at most $\rho^{-D}t^{-K}$. Choose
\[
\rho=e^{-1/(D+1)},\qquad
\beta=\left(\frac{60R^2}{K+1}\right)^{1/3}.
\]
Then $\rho^{-D}\le e$, $1-\rho\ge1/[2(D+1)]$, and
\[
\prod_{j=1}^m\frac{1+\rho^j}{1-\rho^j}\le[4(D+1)]^R.
\]
Also $(m^2+1)G(t)\le30R^2/\beta^2$. The elementary minimization yields
\[
\beta K+30R^2/\beta^2\le
\tfrac32\,60^{1/3}R^{2/3}(K+1)^{2/3}
<6R^{2/3}(K+1)^{2/3}.
\]
Consequently
\[
\boxed{
\max_{0\le m\le R}\|[\mathscr P_m]_{H\le K}\|_1
\le e^{\mathcal B(R,K)}.
}
\tag{12}
\]
There is no extra factor $R^2\log K$ from the scalar singularity: exact scalar resummation is what reduces that loss to $R\log K$. This distinction permits the clean condition $R=o(N)$ in (5).

## Bounding the exact numerator jet

For a scalar polynomial of degree at most $D$, substitution $x=\zeta(1-z)$ gives
\[
\sum_{\ell=0}^{s}\|[z^\ell]F(\zeta(1-z))\|_{H\le K}
\le(s+1)(D+1)^s\|F\|_1.
\tag{13}
\]
This follows coefficientwise from $|\zeta|=1$ and $\binom a\ell\le(D+1)^s$ for $a\le D$, $\ell\le s$; terms with $\ell>a$ vanish.

The exact rank-descent identity involves $\binom qj\Delta_k^j\mathscr P_r$, and the coefficient sum of the finite difference is at most $2^j$. Every rank in it is at most $R$. Since
\[
\sum_{j=0}^{\min(q,s)}2^j\binom qj\le(1+2N)^s
\]
(with value one when $s=0$), equations (12)--(13) prove
\[
\sum_{\ell=0}^{s}
\|[z^\ell]\mathscr P_N(\zeta(1-z))\|_{H\le K}
\le e^{\mathcal B(R,K)}(s+1)
                 [(1+2N)(D+1)]^s.
\tag{14}
\]
This is uniform in the primitive root. It bounds the actual assembled numerator jet, not a sum of norms of the original unassembled gauge/string sectors.

## Denominator and conversion to original scalar coefficients

Factor the exact scalar denominator locally as
\[
D_N(\zeta(1-z))=z^{d_{N,k}}A_{N,\zeta}(z).
\]
On $|z|\le\varepsilon=(16Nk)^{-1}$, every nonvanishing factor satisfies
\[
|1-\zeta^j(1-z)^j|\ge1/k.
\tag{15}
\]
For $k\ge2$ its unperturbed distance is at least $2\sin(\pi/k)\ge4/k$, while the perturbation is at most $2j\varepsilon\le1/(8k)$. For $k=1$ there are no nonvanishing factors.

For a vanishing factor ($k\mid j$, or every $j$ when $k=1$),
\[
\frac{1-(1-z)^j}{z}=\sum_{a=0}^{j-1}(1-z)^a,
\qquad
\left|\frac{1-(1-z)^j}{z}\right|\ge j/2\ge1,
\tag{16}
\]
because the relative change from $j$ is at most $2j\varepsilon\le1/8$; all denominator indices satisfy $j\ge2$. Thus $A_{N,\zeta}$ is nonzero in this disk and
\[
\sup_{|z|\le\varepsilon}|A_{N,\zeta}(z)^{-1}|\le k^N.
\]
Cauchy extraction gives
\[
\sum_{\ell=0}^{s}|[z^\ell]A_{N,\zeta}^{-1}|
\le (s+1)k^N(16Nk)^s.
\tag{17}
\]
Multiplying (14) and (17) bounds the summed norms of $B_{N,\zeta,0},\ldots,B_{N,\zeta,s}$ by the right side of (7) without its binomial factor.

For every $1\le p\le N$,
\[
\sum_{a=0}^{L}\left|[x^a](1-x/\zeta)^{-p}\right|
=\sum_{a=0}^{L}\binom{a+p-1}{p-1}
=\binom{L+p}{p}\le\binom{L+N}{N}.
\tag{18}
\]
Equations (17)--(18) finish the proof of (7). All finite-rank normalization factors have been retained, even though several were bounded coarsely.

For $L,K\le CN^2$, $R\le N$, $k\le N$, and $s<N$, every logarithm on the right of (7), apart from the last term of (8), is $O_C(N\log(N+1))$. Moreover
\[
\frac{R^{2/3}(K+1)^{2/3}}{N^2}
=O_C((R/N)^{2/3}).
\]
This tends to zero under (5), proving (6) through **every integer rank**.

## Exact invariance of the original window entropy

At each rank select any set $\mathcal S_N$ of distinct scalar roots whose orders are at most $N$, with depths $s_N(\zeta)<d_{N,k(\zeta)}$. Suppose their effective ranks have a common bound $R_*(N)=o(N)$. There are at most $\sum_{k\le N}\varphi(k)\le N(N+1)/2$ such roots, so summing their bounds in (7) costs no quadratic exponent. Define
\[
\mathcal E_N=\sum_{\zeta\in\mathcal S_N}
             \mathcal L_{N,\zeta,s_N(\zeta)},\qquad
\mathcal R_N=\mathcal I_{SU(N)}-\mathcal E_N.
\tag{19}
\]
These operations are coefficientwise in $H$. At each original transverse coefficient the full index is rational in $x$ with denominator $D_N$ and a polynomial numerator, so the partial fractions and the subtraction are unambiguous. The coefficients of $\mathcal R_N$ need not be integers or nonnegative.

**Corollary.** At every fixed target $\alpha\in\mathscr D$, replacing $c_N(a)$ by $[X^a]\mathcal R_N$ in the original added-one local absolute window leaves both iterated rates $s_-(\alpha)$ and $s_+(\alpha)$ unchanged.

For a fixed window width, choose $L,K\le C_\alpha N^2$ containing that window. Equations (6)--(7) imply that its total absolute error from $\mathcal E_N$ is $E_N\le\exp[o(N^2)]$. If $A_N$ and $B_N$ are the corresponding added-one window sums for the full and residual arrays, the triangle inequality gives
\[
|A_N-B_N|\le E_N,\qquad A_N,B_N\ge1,
\]
\[
|\log A_N-\log B_N|\le\log(1+E_N)=o(N^2).
\tag{20}
\]
Take lower or upper limits through all ranks at fixed window width and then shrink the window. This proves exactly the asserted invariance, including possible zero-coefficient subsequences. No assumed existence of either entropy limit, no saddle noncancellation, and no interchange of the two limits is needed.

## Physical consequence and unresolved contribution

For a fixed scalar root, the most singular pole is a genuine, explicitly nonzero complete formal contribution by the companion leading-pole formula. Nevertheless any sublinear band of its highest Laurent layers is entropy-negligible on the original quadratic charge scale. A leading-pole approximation cannot supply the positive dressed entropy on that scale.

The conclusion is an exclusion of a precisely defined approximation, not a counterexample to the entropy proposal. The remaining scalar partial fractions may involve macroscopic effective rank $r+ks$, and the polynomial part of the scalar rational function is not estimated by this theorem. The exact reduction (19)--(20) says these remaining pieces carry all of the original window entropy, whatever that entropy actually is.

The same caution applies to the scalar-Gaussian lower-bound program: the new nonzero top pole is **not** the missing exponential lower certificate. An analysis of the macroscopically deep, fully signed finite differences and of the regular polynomial remainder is needed. No numerical example, new decimal pressure bound, or independent-review claim enters the theorem.
