# Cyclotomic rank descent for the complete signed scalar numerator

Date: 2026-10-28. Twelfth continuation. This is an exact identity for the complete original coefficient array, not a saddle expansion or an identity for one selected string sector. The source is pinned at `fa83ee2114784bf15feb4deebdc192b9a7d71d37`.

## Physical setting and the inherited finite-head identity

Use the original variables $(x,u,v,p)=(x_1,x_2,x_3,p)$ and retain
\[
q=xuv/p,\qquad f=x+g,\qquad g=(1-x)h,\qquad
h=\frac{u+v-uv-p-q+pq}{(1-p)(1-q)}.
\]
The transverse grading is $H(x^a u^b v^c p^d)=b+c+d$. Every monomial of $h$ has positive $H$. All Adams operations act on all four original variables, including the displayed relation for $q$.

For physical rank $m\ge2$ define
\[
D_m(x)=\prod_{j=2}^m(1-x^j),\qquad
\mathscr P_m=D_m\mathcal I_{SU(m)}
=(x;x)_m\operatorname{PE}[-g]\mathcal I_{U(m)}.
\tag{1}
\]
The last expression also defines two auxiliary algebraic ranks:
\[
\mathscr P_0=\operatorname{PE}[-g],\qquad \mathscr P_1=1.
\tag{2}
\]
These are not additional physical gauge theories. They make the exact rank identities uniform. The rank-one identity follows from $\mathcal I_{U(1)}=\operatorname{PE}[f]$ and $\operatorname{PE}[x]=(1-x)^{-1}$.

The inherited [finite-head transfer, equations (13)--(19)](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/fa83ee2114784bf15feb4deebdc192b9a7d71d37/research/n4-sym-index-dressed-entropy/work/scalar-dense-assembly-finite-head-transfer-61.md) gives, at every transverse cutoff $K\ge0$,
\[
[\mathscr P_m]_{H\le K}=\Phi_{m,K}(\mathcal O_K;x),
\tag{3}
\]
where $\mathcal O_K$ is a single rank-independent operator on the full fermionic Fock space of levels $0,\ldots,K-1$. It contains the entire source, the full SU factor and every already-summed string composition. Its diagonal on an occupied set $S$ is denoted $o_S(x,u,v,p)$. Writing $\ell=|S|$, the explicit functional is
\[
\Phi_{m,K}(\mathcal O_K;x)=
\sum_{\substack{S\subset\{0,\ldots,K-1\}\\\ell\le m}}
o_S x^{e_m(S)}\prod_{j=m-\ell+1}^{m}(1-x^j),
\]
\[
e_m(S)=\sum_{j\in S}j+K(m-\ell)+E_{m-\ell}-E_m,
\qquad E_a=a(a-1)/2.
\tag{4}
\]
Each coefficient on the left is a polynomial in $x$, with nonnegative degree at most $(m+2)K$. The source construction forms infinite unilateral-shift commutators first and only then compresses; replacing them by finite-shift commutators would invalidate (3).

The same identity is valid at the algebraic ranks in (2). At rank zero only the vacuum diagonal survives, and every nonempty commutator insertion annihilates the vacuum. Thus that diagonal is precisely $[\operatorname{PE}[-g]]_{H\le K}$.

## One polynomial in the exponential rank

**Proposition 1.** For every $K$, there is a polynomial $\mathscr F_K(x,T;u,v,p)$ in $T$ of degree at most $K$, with Laurent-polynomial coefficients in $x$ at each transverse coefficient, such that
\[
[\mathscr P_m]_{H\le K}=\mathscr F_K(x,x^m;u,v,p)
\qquad(m\ge0).
\tag{5}
\]
No bound on the coefficients of this polynomial is assumed.

Indeed, rewrite (4) using
\[
e_m(S)=m(K-\ell)+\sum_{j\in S}j-K\ell+\ell(\ell+1)/2.
\]
Then the required polynomial is explicitly
\[
\mathscr F_K(x,T)=
\sum_{S\subset\{0,\ldots,K-1\}}
o_S x^{\sum_{j\in S}j-K\ell+\ell(\ell+1)/2}
T^{K-\ell}\prod_{i=0}^{\ell-1}(1-Tx^{-i}).
\tag{6}
\]
Each summand has $T$-degree at most $K$. For $T=x^m$, every summand with $\ell>m$ vanishes because its product contains $1-x^m x^{-m}=0$. All the remaining terms are exactly (4). Possible negative $x$ powers in (6) cause no difficulty at nonzero $x$; after the rank substitution, (3) is the ordinary scalar polynomial already proved upstream.

Equation (5) is not a claim that the original index stabilizes at transverse degree $K$. Dependence on $m$ through $x^m$ remains, and $K$ may grow quadratically with the physical rank.

## Exact finite-difference divisibility

Let $\Delta_k$ act on the rank by $\Delta_k\mathscr P_m=\mathscr P_{m+k}-\mathscr P_m$ for a positive integer $k$.

**Theorem 2.** At every original transverse coefficient, for all $m\ge0$ and $j\ge0$,
\[
\boxed{\Delta_k^j\mathscr P_m\ \text{is divisible by}\ (1-x^k)^j.}
\tag{7}
\]
The divisibility is in the ordinary scalar polynomial ring, coefficient by coefficient in $(u,v,p)$.

For the proof expand (6) as $\sum_{d=0}^K F_d(x)T^d$. Then
\[
[\Delta_k^j\mathscr P_m]_{H\le K}
=\sum_{d=0}^K F_d(x)x^{md}(x^{kd}-1)^j.
\tag{8}
\]
Each term is divisible by $(1-x^k)^j$ in the Laurent ring. The left side is an ordinary polynomial. Since $(1-x^k)^j$ has nonzero constant term, a Laurent quotient with a negative lowest exponent could not produce an ordinary polynomial; therefore its quotient is ordinary as well. This proves (7) at arbitrary $K$ and hence coefficientwise without a cutoff.

This is a statement about the completed signed array. It would not follow by separately evaluating individual scalar-string residues before their cancellations.

## Exact reduction of a cyclotomic normal jet

Let $N=qk+r$, $0\le r<k$, and let $\zeta$ be any primitive $k$th root of unity. Use the local normal coordinate
\[
z=1-x/\zeta,\qquad x=\zeta(1-z).
\]
Because $1-x^k$ has a simple zero at $x=\zeta$, divisibility by its $(s+1)$st power implies vanishing through normal order $s$.

**Theorem 3.** For every $s\ge0$,
\[
\boxed{
\mathscr P_N(x)\equiv
\sum_{j=0}^{\min(q,s)}\binom qj\Delta_k^j\mathscr P_r(x)
\pmod{(1-x^k)^{s+1}}.
}
\tag{9}
\]
Equivalently, their Taylor jets through $z^s$ agree at $\zeta$. The right side involves only ranks
\[
r,\ r+k,\ldots,r+k\min(q,s).
\tag{10}
\]
There is no small-source-order assumption and no large-rank approximation.

The finite identity $E_k^q=(1+\Delta_k)^q$, with $E_k$ the rank shift, gives
\[
\mathscr P_N=\sum_{j=0}^q\binom qj\Delta_k^j\mathscr P_r.
\]
Every term omitted in (9) is divisible by $(1-x^k)^{s+1}$ by (7). This proves the theorem. It also provides an exact polynomial remainder, rather than an asymptotic assertion with an unspecified error.

For fixed $k,r$, the coefficient $[z^s]\mathscr P_{qk+r}(\zeta(1-z))$ is consequently a polynomial in $q$ of degree at most $s$, whose coefficients are complete transverse formal series. This assertion concerns the normalized numerator; the unnormalized index has rank-dependent poles and must not be substituted for it in (9).

## Actual fully assembled leading scalar poles

The zeroth jet gives
\[
\mathscr P_N(\zeta)=\mathscr P_r(\zeta).
\tag{11}
\]
For $k\ge2$ and $k\le N$, the scalar denominator $D_N$ has order $q=\lfloor N/k\rfloor$ at $\zeta$. Direct grouping into blocks of length $k$ gives
\[
\left.z^{-q}D_N(\zeta(1-z))\right|_{z=0}
=q!k^{2q}\frac{\prod_{j=1}^{r}(1-\zeta^j)}{1-\zeta}.
\tag{12}
\]
There are two factors $k^q$: one from differentiating the $q$ vanishing factors, and one from the complete nonzero residue blocks. Confusing the normal coordinates $1-x^k$ and $1-x/\zeta$ would lose one of them.

Define, solely for this formula,
\[
\mathcal I_0^{\mathrm{ext}}(x)=(1-x)\operatorname{PE}[-g],\qquad
\mathcal I_1^{\mathrm{ext}}=1,
\]
and for $r\ge2$ use the original $\mathcal I_{SU(r)}$, continued coefficientwise to $x=\zeta$. Its denominator has no zero there because $r<k$. Equations (11)--(12) prove the exact leading Laurent coefficient
\[
\boxed{
[z^{-q}]\mathcal I_{SU(N)}(\zeta(1-z),u,v,p)
=\frac{\mathcal I_r^{\mathrm{ext}}(\zeta,u,v,p)}{q!k^{2q}}.
}
\tag{13}
\]
The notation $[z^{-q}]$ means the coefficient of the most singular possible power. Its transverse constant term is nonzero, so the pole is present in the full formal series. A particular positive transverse-charge coefficient may still have a vanishing leading layer.

At the scalar root $x=1$ the original SU denominator lacks $1-x$, and the correct order is $N-1$, not $N$. Since $\mathscr P_N(1)=\mathscr P_0(1)=1$, the exact formula is
\[
\boxed{[(1-x)^{-(N-1)}]\mathcal I_{SU(N)}=1/N!.}
\tag{14}
\]
In particular the leading $x=1$ pole has no transverse charged content. For $k\ge2$ and $N\equiv1\pmod k$, (13) is likewise independent of all transverse fugacities. For $k\mid N$, it is the explicit nonzero full source $(1-\zeta)\operatorname{PE}[-g](\zeta)/(q!k^{2q})$.

These identities determine a completely assembled same-scalar-root contribution. They do not identify a full four-fugacity saddle and do not imply black-hole-scale growth. The companion [entropy theorem](cyclotomic-shallow-entropy.md) proves precisely why a broad family of these shallow principal layers cannot supply such growth.

## Boundary and provenance

The finite-head representation and the scalar polynomial degree are inherited from the pinned source, not rediscovered here. The additional deductions are the polynomial in $x^m$, its finite-difference divisibility, all-depth normal-jet reduction, and the full signed leading-pole formulas. These proofs use no numerical optimization, sampled-rank calculation, or conjectural gravitational contribution.

Every evaluation at a scalar root is coefficientwise in the original transverse grading. No assertion of convergence of the full index at a singular scalar fugacity, no exchange of an infinite residue sum with a rank limit, and no bound on the complementary deep principal part is made.
