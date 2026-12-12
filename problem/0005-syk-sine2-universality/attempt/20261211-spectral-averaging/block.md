# Summing the marked labels before taking norms

The exact [Gaussian local law](equality.md) extends to the wider range
$$
y\ge N^{-3/2+\delta}
\tag{1}
$$
for every fixed $\delta>0$. This includes its uniform high-probability conclusion and the sharp interval counts with length in the same range. As before the energies lie in any fixed compact set. This note proves the extension. We keep the two identities and the equality argument separate so that no estimate for a product of singular resolvents is extrapolated in the regulator.

We use $B,D,G,U_s,[\,\cdot\,],A,C$ and the reflection convention of [the fourth-degree note](lag-four.md). In these variables assume $\eta\to0$, $\eta\ge N^{-1+\delta}$. Write $L=\Im G$ and $L_h=\Im(D-ih)^{-1}$. We may fix $0<\delta<1$ since larger exponents are covered by this range or [the Fourier law](local-law.md). A power $N^\epsilon$ below is available for every fixed $\epsilon>0$ by using sufficiently high fixed moments. All times in estimates are in fixed compact sets. The limits in time in [the two-site note](lag-two.md) come after the size limit.

The important distinction between the two positive weights is
$$
W=\Im A=TL,\qquad Q=S_3 L,\qquad
C_{\rm d}=S_3G,
\tag{2}
$$
where $S_j$ averages $j$ distinct sites and $T^j$ uses replacement. The $A$ norm uses $Q$, while the $C$ norm still uses $W$. In particular we do not estimate the $A$ norm by dropping a repeated site from $T^3L$ against two more singular factors.

## A matrix bound for the exchange error

Let $R,S$ be ordered strings of $a,b$ sites with $a,b$ fixed positive integers. Consider rectangular arrays $\mathcal E_{RS}$ of Clifford matrices. The entries we need are
$$
\Gamma_R(s)\Gamma_S(t)-(-1)^{ab}\Gamma_S(t)\Gamma_R(s),
\tag{3}
$$
their adjoint variants and terms supported on $R\cap S\ne\varnothing$. Here $\Gamma$ denotes ordered multiplication of the letters, evolved by $U_s$ for a time in parentheses. We can multiply on either side by any fixed number of monomials on those labels at bounded times. We may also multiply by bounded signs or indicators depending on the equality pattern, including the equality of two labels in one string. A term supported on intersecting strings may be any such bounded product. Define
$$
\mathbb K_{RS}=N^{-(a+b)/2}\mathcal E_{RS}.
$$
Use **unnormalized** trace on the rectangular index space when taking Schatten norms, and $\mathbb E\tau$ on the other variables. Then for fixed positive integers $p$,
$$
\mathbb E\tau\operatorname{Tr}_{\rm index}(\mathbb K^*\mathbb K)^p
\le C_{p,\epsilon} N^{1-2p+\epsilon}.
\tag{4}
$$
One may restrict rows and columns separately to arbitrary subsets, even ones selected by an extra site parameter, by the norm bound for compressions.

Here is the counting proof. As in [conditional transfer](conditional-transfer.md), use the polynomial normalization $\sqrt{N a_N}H_N$ first, and scale all time arguments by a complex scalar $z$. Taylor coefficients of the adjoints mean the analytic continuations from real $z$. In the cyclic trace there are $p$ row strings and $p$ column strings, normalized by $N^{-p(a+b)}$. At total order $2m'$ there are $m'$ Wick edges and a further factor $N^{-3m'}$. Insert one hyperedge for every row and column string. Each exchange error joins its row string to its column string in the resulting hypergraph. Indeed if disjoint evolved supports lie in different components, they have the original parities and the graded difference vanishes term by term in the commutator expansions. A required coincidence itself joins the strings. Any other commutator list is attached to one of the strings. The cycle in the index trace therefore forces one connected component, so the number of labels is at most
$$
1+p(a-1)+p(b-1)+3m'.
$$
The normalized full trace of a word is determined by the equality pattern, using a fixed multiplication order in each string. Summing assignments by falling factorials yields polynomials in $1/N$ of degree at most $p(a+b)+3m'$ divisible by $(1/N)^{2p-1}$.

The strip estimate for fixed products from [conditional transfer](conditional-transfer.md) is uniform since the normalization of the array trace is exactly the uniform average of the $2p$ strings. The time parameters are uniformly bounded, so the same strip of positive width for $z$ suffices. The disk expansion and [reciprocal-size polynomial bound](form-factor.md), with $O(\log N)$ coefficients and a tail smaller than any prescribed inverse power at bounded real $z$, give (4). Rescale the real times back to $B$. This proof also gives the fixed-label $O(N^{-1/2+\epsilon})$ estimate for an individual exchange on distinct sites by the separate path argument of [the fourth-degree note](lag-four.md).

For later use, if $\mathbb X$ is the row of blocks $N^{-a/2}X_R$ and $\mathbb Y$ is the column of blocks $N^{-b/2}Y_S$, then
$$
N^{-a-b}\sum_{R,S}[X_R\mathcal E_{RS}Y_S]
=[\mathbb X\mathbb K\mathbb Y].
\tag{5}
$$
In the norm with $[\cdot]$ and ordinary index trace, (4) gives $\|\mathbb K\|_{2p}\le C N^{-1+\epsilon}$ by choosing $p$ sufficiently large. Each row or column used below has squared Hilbert norm at most $C\eta^{-1}(1+|\log\eta|)$ and a polynomial operator norm bound, including the normalization of its entries. By interpolation we can put each in exponent $4p/(2p-1)$ at cost $N^\epsilon$ compared with the stated Hilbert norm bound. Hölder in (5) now gives
$$
O_\epsilon(N^{-1+\epsilon}\eta^{-1})=o(1).
\tag{6}
$$
This applies also with an outer probability average of extra indices. We give the row and column bounds for each use.

## Two resolvents separated by a quartet

For $\eta\le h\le1$, [the intersection estimate](overlap.md), positivity with replacement and Cauchy–Schwarz imply
$$
[L S_4 L_h]\le C[T^2 L\,T^2 L_h]\le C,\qquad
[L S_2 L_h]\le C[T^2 L\, L_h]\le C h^{-1/2}.
\tag{7}
$$
A dyadic decomposition uses $|G|\le C(I+\sum_h L_h)$, where $h$ doubles from $\eta$ up to unit order, and gives
$$
[L S_4 |G|]\le C(1+|\log\eta|).
\tag{8}
$$
Thus, for a uniform quartet $e$, a row or column containing $|G|^{1/2}\Gamma_e G$ or $G\Gamma_e |G|^{1/2}$ has the squared Hilbert bound required in (5) after averaging its sites. Adjoints and outer unitaries do not change this bound. An $O(1/N)$ fraction of non-quartet labels is allowed here, since their trivial squared norm costs $O(\eta^{-2})$ before multiplying by that fraction.

In particular if a fixed-label error $R$ of size $O(N^{-1/2+\epsilon})$ in every fixed high moment occurs between two resolvents with a uniform quartet on the opposite side of the trace, the averaged error is
$$
O_\epsilon(N^{-1/2+\epsilon}\eta^{-1/2})=o(1).
\tag{9}
$$
To see this, split one resolvent into its absolute-value square roots with a commuting phase. On the quartet side use (8) with the other full resolvent. On the error side use $[|G|]=O(\log N)$ and interpolate the square root as in (5). Extra unitaries on the error side are harmless. In contrast, arbitrary differing two-resolvent products need not have the quartet separation. When collisions are simply counted in such a trace, probability $O(1/N)$ times the Hilbert–Schmidt bound $C/\eta$ still tends to zero.

## Preliminary norm bounds

Use $\|X\|_{2,b}=[X^*X]^{1/2}$. By [the lower-bound calculation](lower.md),
$$
\|T^2G\|_{2,b}+\|S_2 G\|_{2,b}+\|C\|_{2,b}+\|C_{\rm d}\|_{2,b}=O(1),
\qquad \|A\|_{2,b}=O(\eta^{-1/4}).
\tag{10}
$$
Indeed $T^2G$ is bounded in this norm and the $S_j$ corrections cost $O(1/(N\sqrt\eta))$ for fixed $j$. Use $[A^* A]=[G^* T^2 G]$. Moreover
$$
[A^* Q A]+[C^* W C]=O(1).
\tag{11}
$$
For the first term, average $A$ outside the three sites in $Q$ before applying the $H_3$ bound of [the marked note](marked.md). The change costs $O(1/(N\eta))$ in operator norm, hence $o(1)$ in the weighted Hilbert norm. For the second use the $H_1$ bound there, with the same argument excluding repetitions and a specified site. Both $H_3,H_1$ are bounded in the indicated scaling since $N\eta\to\infty$.

The same bounds hold for
$$
A_t^{(N)}=T(U_tG)U_{-t},\qquad
C_t^{(N)}=T^3(U_tG)U_{-t}
$$
in place of $A,C$, using the exact integral (9) of [the two-site note](lag-two.md). For the weighted norms the extra integral has bounded operator norm, and the outer unitary is on the right. For (10), $\|(U_t-I)G\|_{2,b}=O(1)$ by the unit-interval count in $D$ units and the bound $C/(1+|D|)$ for the scalar multiplier. The transfer errors in that integral tend to zero in the weighted norm, since the weights are bounded by $1/\eta$ in operator norm and have bounded trace with $[\cdot]$, while the errors are $O(N^{-1/2+\epsilon})$ in every fixed high moment. Hölder, interpolating the weight just above $L^1$, proves this even when $\eta$ is below $N^{-1/2}$.

## The two-site identity at smaller height

We recheck (4) of [the two-site note](lag-two.md), now with $Q=S_3L$. Its commutator source calculation remains valid. In fact $\|\mathcal Z_s\mathcal Z_tG\|_{2,b}\le\|A_t^{(N)}\|_{2,b}=O(\eta^{-1/4})$ already suffices for the term multiplied by $\eta$, where $\mathcal Z_s X=\mathbb E_i\gamma_i X\gamma_i(s)$. In the derivatives of the translated factors all exchanges on distinct sites and replacements by single-site transfers have a quartet $Q_e P$ on the other side of the two resolvents, where $P=\gamma_i\gamma_j$ and $|e\cap\{i,j\}|=1$. This quartet is uniform after the site averages. Apply (9) before dropping the distinctness restrictions. The scalar factors from the same-site anticommutator are averaged by allowing an independent label, with $O(1/(N\eta))$ collision cost. Thus the two integrals there retain their exact expressions in terms of $M_N$ with replacement.

For the three-resolvent terms (7) of that note, write $I$ for the three sites other than the chosen active site in $e$. The only interchange needed is to reverse $\gamma_j(t)\gamma_i(s)$ in one of the two terms. In fact for $e$ containing $i$ the error, up to sign, is
$$
[G^*\gamma_j G^I\gamma_i G\{\gamma_j(t),\gamma_i(s)\}].
$$
For $e$ containing $j$ it is the same expression with $(G^I)^*$ in the middle, by writing the two terms directly. For fixed $I$, split $G^I$ into two square roots with phase, using (5) on the indices $i,j$ outside $I$ and setting the diagonal blocks to zero. The two sides are $|G^I|^{1/2}\gamma_i G$ and $G^*\gamma_j |G^I|^{1/2}$ up to phases. Each satisfies the required bound by (8) since $I\cup\{i\}$ and $I\cup\{j\}$ are uniform quartets. The average over distinct indices only changes the normalization in (5) by a bounded factor. Thus (6) handles the three-resolvent error.

It remains to free $i,j$ in the main terms without changing the distinct triple $I$. The diagonal $i=j$ outside $I$ costs $O(N^{-1}\eta^{-1}(1+|\log\eta|))$ by splitting the middle $G^I$ as just done. Write $A_{t;I}$ for the average of $\gamma_jG\gamma_j(t)$ over $j$ outside $I$. In the resulting products
$$
\mathbb E_I[(A_{t;I})^* G^I A_{s;I}]
$$
and their adjoint variants, restore the full averages by expanding
$$
A_{t;I}=\frac{N}{N-3}\left(A_t^{(N)}-\frac1N\sum_{j\in I}\gamma_j G\gamma_j(t)\right).
$$
The term with two subtractions costs $O(N^{-2}\eta^{-2})$. A term with one subtraction has an explicit factor $O(1/N)$ times an average with one index in $I$. Use $|G^I|\le C(I_{\rm op}+\sum_h L_h^I)$, where $I_{\rm op}$ denotes the identity operator. More explicitly, write $G^I=R^I(I_{\rm op}+\sum_h L_h^I)$ by functional calculus. The multiplier $R^I$ commutes with these positive summands and has norm bounded by an absolute constant. Split the summands individually before summing their estimates. For each $h$ the Cauchy–Schwarz bound is at most
$$
C\left([(A_t^{(N)})^* S_3 L_h A_t^{(N)}]\,
\eta^{-1}[L S_2 L_h]\right)^{1/2}
\le C\eta^{-1} h^{1/4}.
\tag{12}
$$
Here the second factor before the inequality uses that conjugation by the index in $I$ leaves a uniform pair, and the first uses $L_h\le(h/\eta)L$ and (11). For the identity operator use (10) and $\|G\|_{2,b}=O(\eta^{-1/2})$. These bounds suffice even after summing the scales. The leading products with full averages are bounded in absolute value by $C\eta^{-1}$, by splitting the middle factor and using $L_h\le(h/\eta)L$ on both sides together with (11) and (10), so their normalization change also costs $o(1)$. This proves the derivative calculation with $C_{\rm d}$ and its adjoint as middle factors. Taking the stated symmetric imaginary part gives $Q$.

We have therefore proved the finite-time equation (4) of [the two-site note](lag-two.md), using (11) to replace $A_s^{(N)}$ by $(A+K_s)U_{-s}$ as there. Before sending both times to negative infinity we justify the needed integral limits for $M_N$ below.

## The fourth-site derivative at smaller height

For (11) of [the fourth-degree note](lag-four.md), keep the original triple $R$ with replacement and use $i,J$ for the active site and the distinct triple completing $e$. The derivative of $\Gamma_R(s)^*$ is negligible by (9) on disjoint sites, since the other side connects $G^i$ and $G^*$ via $\Gamma_R$, giving a quartet. If the sets intersect or a repeated label occurs, the two-resolvent estimate times the probability of collision suffices.

For the derivative of $G^*$ use $Z=\Gamma_R(s)^*$ and $\Gamma=\Gamma_R$. The exchange error before averaging has the form
$$
[\Gamma G^* Q_e G^* [Z,Q_e]_{\rm com} G^i]
\tag{13}
$$
up to sign, where the inner bracket denotes a commutator. Write $Q_e=\epsilon_e\gamma_i\Gamma_J=-\epsilon_e\Gamma_J\gamma_i$ for the appropriate sign, to get
$$
[Z,Q_e]_{\rm com}=
-\epsilon_e\{Z,\Gamma_J\}\gamma_i+\epsilon_e\Gamma_J\{Z,\gamma_i\}.
$$
The two signs $\epsilon_e$ cancel in (13). For the first summand fix $i$ and apply (5) to $J,R$ with array $\{Z,\Gamma_J\}$. Split the first $G^*$ into square roots. The row and column are, up to phases,
$$
|G|^{1/2}\gamma_i\Gamma_J G^*,\qquad G\gamma_i\Gamma |G|^{1/2}.
$$
The first satisfies (8) directly. The second does also, allowing the $O(1/N)$ fraction of non-quartet words as after (8). Thus (6) applies.

For the second summand average $J$ first. Write $C_{-i}$ for the mean of $G^J$ over distinct triples avoiding $i$. The average of $\Gamma_J G^*\Gamma_J$ is $-C_{-i}^*$. Substitute $G^i=\gamma_i G\gamma_i$, move the last $\gamma_i$ past $\Gamma$ by cyclicity and the exact Clifford sign, and use (5) with the indices $i,R$. The array contains $\{Z,\gamma_i\}\gamma_i$ and an equality-pattern sign. The row and column are
$$
(G^i)^* C_{-i}^*,\qquad G\Gamma .
$$
The first squared Hilbert norm is $\eta^{-1}\mathbb E_i[C_{-i}L^i C_{-i}^*]\le C/\eta$ by the $H_1$ bound or (11) and the operator norm correction, using transposition. The second squared norm is $[G^*G]$. This proves (6) for the whole commutator error (13).

In the remaining main term conjugate by $\gamma_i$ as in the earlier proof. If $\gamma_i\Gamma\gamma_i=\sigma(i,R)\Gamma$ with $\sigma(i,R)=\pm1$, the discrepancy from commuting the two graded signs is
$$
\sigma(i,R)\gamma_i Z\gamma_i-Z
=\sigma(i,R)\{\gamma_i,Z\}\gamma_i-(1+\sigma(i,R))Z.
$$
This is another allowed array since $\sigma=-1$ when $i$ does not occur in $R$. The two sides in (5) are exactly the preceding row and column after averaging $J$. Consequently this exchange also costs $o(1)$.

The two main terms are now conjugates with opposite signs, with joint average over disjoint $i,J$. Freeing $i$ costs $o(1)$. In detail, for the unrestricted product the first factor $Y_s^3G$ is bounded in $\|\cdot\|_{2,b}$ by (10) and the bounded-time correction. If $i\in J$, the average of $G^J$ given $i$ is the conjugate by $\gamma_i$ of a two-site average excluding $i$. Its $\|\cdot\|_{2,b}$ norm is bounded by (10) and the $O(1/(N\sqrt\eta))$ correction. Put $G^i$ in operator norm to get $O(1/(N\eta))$ after the collision probability. The same bound holds for normalization. Finally the product averaged over $J$ can use $C$ in place of $C_{\rm d}$, since their operator-norm difference is $O(1/(N\eta))$ and, more sharply, their $\|\cdot\|_{2,b}$ difference is $O(1/(N\sqrt\eta))$. For the substitution it is useful to take account of the exact expansion
$$
C-C_{\rm d}=p_N(A-C_{\rm d}),\qquad p_N=O(1/N).
$$
The term with $C_{\rm d}$ costs $O(1/(N\eta))$ by putting $A$ in operator norm. For the term with two $A$ factors we give a bound below.

By (10) and $\|A\|_{\rm op}\le1/\eta$ we have $[|A|^3]^{1/3}\le C\eta^{-1/2}$. Also
$$
[|Y_s^3G|^3]^{1/3}\le C(1+|\log\eta|).
\tag{14}
$$
Indeed both Hermitian parts of $U_{-s}G$ are bounded above and below in order by $\pm|G|$. On $|D|\le1$ use the dyadic decomposition into $L_h$ and the bound $[(T^2L_h)^3]\le C$ of [the positive identity](positive-identity.md). A Hermitian matrix between $-V,V$ for $V\ge0$ has Schatten $3$-norm at most that of $V$ by factoring it as $V^{1/2} K V^{1/2}$ with $K$ contractive. Apply the order bound after $T^3$ and use its final contraction. On $|D|>1$ the original $|G|$ already has bounded $[\cdot]$ third moment by the unit-interval count. This proves (14). Hence the error with two $A$ factors costs $O((1+|\log\eta|)/(N\eta))$ by Hölder. This completes the extension of the derivative identity (11) of [the fourth-degree note](lag-four.md).

## Relative time and the same-half-plane term

We record the necessary changes to the other estimates in [the fourth-degree note](lag-four.md). Only one repeated time and one single time occur in the moment $M_N$. No exchange of the $Y$ operators is needed.

1. The mixed projections in (2) there are unchanged. Use $Q$ in the norm bounds for $A$, and replace $\Im C$ by $Q$ in the linear pairings at uniform cost $O((1+\log N)/(N\eta))$ by $[|A|]\le[|G|]$. In particular the identification $c(0)=2(w-m\pi d)$ persists, as does the relation between the two mixed projections. For (8) of that note the distinctness correction to $S_N$ involves only two resolvents, costing $O(1/(N\eta))$. Smooth transfers are otherwise used against one resolvent there.
2. For the error in (9) of that note paired with $C A$ use (10) and (14). In the exponents for $[\cdot]$, put the transfer error in $L^p$ with $p$ large, $C$ in $L^2$ and $A$ in $L^{2p/(p-2)}$. Interpolating $A$ with its operator bound gives cost $O_\epsilon(N^{-1/2+\epsilon}\eta^{-1/4})=o(1)$. Paired with just $A$ it costs $o(1)$ by the trace norm estimate and high moments. The manipulations leading to (12) there are now justified with the same $C$ in both factors. The reference regulator $(\log N)^{-1/2}$ still lies in the already proved range.
3. For the common-shift derivative of $M_N(s,s,s,t)$ use the exact differentiation formula of [the field note](field.md) and the approximation of $Y$ words applied to the identity by their transfer factors, against one resolvent. The term $\eta M_N$ vanishes uniformly on compact times since $\|Y_s^3G\|_{2,b}\le C$ and $\|Y_tG\|_{2,b}=O(\eta^{-1/4})$ by (10). Thus (10) of [the fourth-degree note](lag-four.md) still follows distributionally. The same argument translates the moment in (3) of [the two-site note](lag-two.md) to a term with a zero last argument, as used there.

There is one additional endpoint issue because we have not used a uniform pointwise bound on the fourth moment here. The two-site formula integrates $M_N(s,s,s,0)$ over bounded intervals against smooth amplitudes. Its distributional limit in [the fourth-degree note](lag-four.md) is valid against all such tests, including nonzero values at either endpoint. To check this directly put $\Phi_N(s)=[U_sG]$. In the reflected convention $\Phi_N(0)=i[\Im G]$ and
$$
\Phi_N'=i[U_s]-\eta\Phi_N.
$$
For every fixed compact time interval the $L^1$ norm of $[U_s]$ is bounded, and away from zero tends to zero on that interval, by the first line of (1) of [the Fourier law](local-law.md) and its expectation bound after the substitution $u=\sqrt N s$. The phase introduced by $x$ has modulus one. Hence $\Phi_N$ is uniformly bounded there and its distributional convergence in (7) of [the fourth-degree note](lag-four.md) extends to bounded interval tests. Also $(f-1)[U_s]$ tends to zero in $L^1$ there. By the derivative identity just displayed, the same-half-plane formula (8) of that note consists of terms with this interval convergence plus the distributional derivative of a uniformly $o(1)$ smooth function, from $[U_s A]-f(s)\Phi_N(s)$. The latter integrates to $o(1)$ against a piecewise smooth compactly supported amplitude by parts, retaining the endpoint values. The decomposition following (9) of that note now gives the required interval convergence for $M_N(s,s,s,0)$. The common-shift equation then supplies all the interval integrals used in passing to fixed lag.

It follows that [the two-site formula](lag-two.md) holds with $Q$ as in (2), and [the fourth-degree identity](lag-four.md) holds with the same $C=T^3G$ as before. In particular $c$ is a bounded continuous transform of a finite measure, and both residual measures have bounded masses, with the $A$ measure tight.

## Conditional average with a distinguished site

Use [the equality argument](equality.md) with $H_{A,N}(k)=[k(D)\alpha^*Q\alpha]$, keeping $H_{C,N}$ unchanged. The Fourier calculation giving $H_A=r H_C$ needs no further estimates. To justify the nonnegative square (6) there, first choose a uniform $i$ and then an ordered uniform distinct pair $P$ outside $i$. Put $W_i=L^i$ and average the weighted norm with $W_i$ over both $i,P$. The first equality concerning squared norms is now exact with the desired triple,
$$
\mathbb E_{i,P}[k(D^P)(\alpha^P)^* W_i \alpha^P]
=[k(D)\alpha^*Q\alpha].
$$
The conditional average of $\alpha^P$ given $i$ differs from $T^2\alpha$ in operator norm by $O(1/(N\eta))$. The analogous correction for $k(D^P)$ with bounded $k$ is $O(\|k\|_\infty/N)$. In the cross term of the square the first error is negligible by (11) and $[W_i]$ averaged over $i$ being bounded. In the final term the second error is multiplied by the bounded squared norm of $\chi u(D)^{-1}$ for fixed regularization. After taking the $i$ average the weight is precisely $W=TL$.

For the smooth test replacement (5) in [the equality argument](equality.md), the crude three-resolvent bound is unnecessary. Each of $X^* W Y$ used there has bounded trace norm with $[\cdot]$ by (11) and Cauchy–Schwarz, and a polynomial operator norm bound. Interpolate to exponent $p/(p-1)$ and put the transfer error in exponent $p$ with $p$ sufficiently large. Uniform approximation then applies as before. The same replacements apply in (8) of that argument, since conjugating by $P$ now puts $Q$ on the first linear pairing, which agrees in the limit with the earlier one. This proves every step of (6)–(9) there in the new range.

We conclude $c=0$ and $m=m_*$. The concentration and interval proof of [the equality theorem](equality.md) applies with $y_0=N^{-3/2+\delta/2}$, using the [fixed-moment estimate](fluctuation.md) since $N^{7/4}y_0$ grows by a positive power. This proves (1) and its interval version.
