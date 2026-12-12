# Meeting the forward and backward waves

The scalar trace has two ends that can both use [the computed initial momentum](velocity.md). With inverse-power precision one may double the previous explicit time constant for the scalar and every deterministic contraction. The mark in the square is a random scalar and needs a separate estimate.

## Statement

Let $U_t=e^{itB}$, $B=\sqrt N H$, $\tau$ be the full normalized trace and $\gamma=\pi\rho_4(0)$. For every $a>0$, $0<c_0<\gamma/3$, and fixed $A>0$,
$$
\boxed{\quad
\sup_{a\le|t|\le c_0 N^2}\ \sup_D
\mathbb E|\tau(D U_t)|^2=O(N^{-A})
\quad}
\tag{1}
$$
where $D$ ranges over all deterministic contractions. This includes any such mark restricted to a parity block, using extension by zero with the corresponding trace normalization. For the scalar mean itself,
$$
\sup_{a\le|t|\le c_0 N^2}|\mathbb E\tau U_t|\le C e^{-c\sqrt N}.
\tag{2}
$$
We first prove (1) for marks supported on grades $\le d$ or $\ge N-d$ for any fixed $d$, then use the exact symmetry to remove the restriction.

## Data on the backward side

Use $g^2$ standard Gaussian density, unitary Fourier transform $\mathcal F$ in $J$, and $Y=L_{H(p)/\sqrt N}$. All Fourier Hilbert norms below use $dp$ and $\tau$. Let $f(J)=\tau(DU_t)$ for the target time in (1), and $b(p)=\mathcal F(g f)(p)$. Put $X_r=\mathcal F(g f D^* U_r)$. We prove that for every fixed $R>0$, $\delta>0$ and every $A>0$,
$$
\|\mathbf1_{\{|Y-\gamma_r|>\delta\}} X_r\|=O(N^{-A})
\quad (|r|\le R),\qquad
\gamma_r=\int_0^r f_1(s)^4\,ds ,
\tag{3}
$$
where $f_1$ denotes the limiting single-site characteristic function. The notation $f$ in this note is reserved for the scalar random mark.

First, the good momentum region and finite propagation used for [the first escape estimate](escape.md) apply to $X_r$ through $|r|\le N^2$, allowing a larger fixed propagation distance. At $r=0$ this follows because $b$ is obtained from the wave $\mathcal F(g U_t)$ by the fixed scalar pairing against $D$. Discard the exponentially small mass of this wave outside its expanded initial set. Evolution on the right for another time of magnitude at most $N^2$ expands the support by at most $C N^{3/2}$, preserving the discarded norm. This argument also works with the extra initial conditions of [the improved propagation estimate](sharpen.md). In particular $\|H(p)/\sqrt N\|\le B_0$ on the region for a fixed $B_0$.

For each fixed integer $m$ we have
$$
\|(1+\|p\|/N^2)^m b\|_{L^2(dp)}\le C_m .
\tag{4}
$$
This is (7) of [the moving-mark calculation](dynamic.md) with a constant mark. The proof there needs only $|t|=O(N^2)$ for this bound. Moreover every fixed-order derivative of $g f$ divided by $g$ has $L^4$ norm at most a fixed power of $N$ for each list of coordinates, by the Gaussian derivative formula and Duhamel.

Split a union of low and high grades by the two orthogonal projections on these ranges, and for a high-grade part factor out the unitary parity matrix. After multiplication by parity the remaining part has grade at most $d$. Its normalized Hilbert norm is at most one even if its operator norm has grown. Since parity commutes with every quartet, with $U_r$ and with $Y$, we may work separately with low-grade initial matrix factors $D_0$ of Hilbert norm at most one. The scalar $f$ is kept unchanged.

## Fixed numbers of applications of the momentum

We give the iteration proving (3). Fix an integer $k$ and a target approximation power $K$ much larger than $k+A$. Represent terms on the original side as
$$
\sum_\lambda F_\lambda^\vee(J) D_\lambda(J) U_r(J),
\tag{5}
$$
where $\vee$ denotes inverse coefficient Fourier transform. The $F_\lambda$ are matrix polynomials in $p$ times $b(p)$, of degree at most $k$ in $p$ and bounded Clifford grades at most $4k$. The $D_\lambda$ are polynomials of Gaussian and Clifford degree $O_{k,K,R,d}(\log N)$. Start with one term $F=b I$, $D_\lambda=D_0$. At each step a bounded number of sums of the form (5) is allowed, while their index sets can have polynomial size depending on $k$. We will use
$$
\begin{aligned}
A_m(F)^2&=\int(1+\|p\|/N^2)^{2m}\sum_\lambda\tau |F_\lambda|^2\,dp,\\
B_q(D)&=\left\|\left(\sum_\lambda\tau |D_\lambda(J)|^2\right)^{1/2}\right\|_{L^q(d\mathbb P)}.
\end{aligned}
$$
Here $\mathbb P$ is standard Gaussian measure. By (4), $A_k(F)B_{k+4}(D)=O_k(1)$ initially.

Take respective upper bounds $C N^u$ for $A_0$ and $C_q N^v$ for $B_q$ for every fixed finite $q\ge4$, with exponents independent of $q$. A term of form (5) has $L^2(dJ;\tau)$ norm at most $C_\epsilon N^{u+v+\epsilon}$ for any fixed $\epsilon>0$. The inverse transforms $F_\lambda^\vee/g$ have fixed Clifford grade bound and the square sum of their Hilbert norms has square root of $L^2(d\mathbb P)$ norm $A_0$. Its $L^4(d\mathbb P)$ norm is bounded by some fixed polynomial in $N$. Indeed every occurrence of $p$ is a derivative of $g f$, and the polynomial coefficients, number of terms and index sizes of the $F$ below are at most polynomial for fixed $k$. Thus any available inverse-power or polynomial bound $C N^u$ for $A_0$ also bounds this array in $L^{2+\xi}$ up to $N^\epsilon$ by interpolation with sufficiently small fixed $\xi$. In the matrix factors, use fixed high Schatten norm for $F_\lambda^\vee/g$ by [Boolean comparison](rank.md), and Schatten norm slightly above two for $D_\lambda$ by interpolating the pointwise Clifford bound $\|D_\lambda\|_{4,\tau}\le3^{O(\log N)}\|D_\lambda\|_{2,\tau}$ with the Hilbert norm. For the outer probability variable use $L^{2+\xi}$ on $F$ and a fixed sufficiently large exponent on $D$, chosen after the interpolation on $F$. The polynomial degrees and the polynomial bound on $F$ do not depend on this exponent. Cauchy–Schwarz in $\lambda$ after matrix Hölder proves the claimed terminal estimate under this convention.

### The four terms of a step

Apply $Y-\gamma_r$ in Fourier variables. Each of the following terms decreases the product bounds on $A_m,B_q$ by a factor at most $C N^{-1/2+\epsilon}$, consuming one unit of $m$ and using at most $q+1$ on the preceding $D$ array. Initially $B_q(D)\le1$ for all $q$, so every fixed finite exponent is available throughout. We track upper bounds for the two arrays separately as powers of $N$.

1. The derivative on $F^\vee$ amounts to replacing $F_\lambda$ by $H(p)F_\lambda/\sqrt N$. Boolean comparison at bounded grade and matrix Hölder give $A_{m-1}(YF)\le C_k N^{-1/2} A_m(F)$, since $\|H(p)/\sqrt N\|_{2,\tau}=\|p\|/\sqrt{NM}$.
2. The derivative on $D$ appends an index $e$, with $F_{\lambda,e}=Q_e F_\lambda/\sqrt M$ and $D_{\lambda,e}=-i\partial_e D_\lambda/\sqrt N$. The first norm is unchanged and the new $B_q$ costs $O_q((\log N)/\sqrt N)$ times the old one. Indeed for any Gaussian polynomial $D$ of degree $L$ with values in the Hilbert direct sum of the matrix spaces, the $L^q$ norm of the Hilbert length of its gradient is at most $CL\|D\|_{L^q}$. Rotate the input by $J\cos s+J'\sin s$, use the vector trigonometric derivative estimate in [the column strip argument](strip.md), and condition on $J$ at $s=0$. The Gaussian directional derivative has conditional second moment the squared Hilbert length, bounded by its conditional $q$-th moment to the corresponding power.
3. Differentiating $U_r$ gives $\int_0^r\mathbb E_e Q_e F_\lambda^\vee D_\lambda V_e(v)\,dv$ before the final $U_r$, with $V_e(v)=U_v Q_e U_{-v}$. For the commutator with $F$ append the index $e$ with $F_{\lambda,e}=[Q_e,F_\lambda]/\sqrt M$ and $D_{\lambda,e}=M^{-1/2}\int_0^r D_\lambda V_e(v)\,dv$. The first norm gains $C_k/\sqrt N$ by grade orthogonality and the odd-intersection probability. The other costs at most $R$ by unitarity.
4. In the remaining term move $Q_e$ through $D_\lambda$ as well. The averaged commutator with $D_\lambda$ is absorbed in the $D$ array, at cost $C_R\sqrt{\log N/N}$ in $B_q$ by the same grade argument, Cauchy in $e$ and unitarity. After the scalar subtraction the final part is right multiplication of $D_\lambda$ by
$$
\int_0^r \big(S_4(U_v)U_{-v}-f_1(v)^4 I\big)\,dv .
$$
It costs $C_{q,\epsilon} N^{-1/2+\epsilon}$ in $B_q$ measured from $B_{q+1}$. Apply pointwise matrix Hölder with an exponent just above two for the array as in the terminal estimate. Use Hölder in disorder with $q+1$ on that array, and [the growing-moment bound](entropy.md) in a sufficiently high fixed exponent for the multiplier. This last use costs $O_{q,\epsilon,R}(N^{-1/2}\log N)$ before the arbitrarily small power from the matrix interpolation.

For the next step replace $V_e$ in these terms by disk polynomials of degree $C_{k,K,R}\log N$. On the good strip event their error is $O(N^{-K'})$ in operator norm for any needed $K'$ by increasing the coefficient of $\log N$. Off the event the polynomial's fixed moments cost $N^{O(\log N)}$, absorbed by the exponentially small probability as in [the sharpened estimate](sharpen.md). In particular for every fixed $q$ the $B_q$ errors cost $O_q(N^{-K'})$ measured from $B_{q+1}$ by Hölder, with $K'$ independent of $q$. The terminal estimate then bounds the total function error at each step by $O(N^{-K})$, increasing $K'$ first. The same estimate applies to the error arrays even without a Clifford degree bound by using operator norm for the error multiplier and the degree bound on the preceding $D_\lambda$. Thus no derivatives of a small remainder need to be estimated.

### Conclusion of the iteration

After $k$ steps the terminal bound is $O(N^{-k/2+(k+1)\epsilon})$, with at most $C^k$ branches absorbed in its constant. As in [the fixed-time iteration](velocity.md), telescope on the momentum set $\|H(p)/\sqrt N\|\le B_0$ where $Y-\gamma_r$ is bounded. This costs $O_{k,R}(N^{-K})$ in the final estimate. The omitted part of $X_r$ has exponentially small norm as explained above. Apply the spectral bound, with fixed tolerance $\delta$, and take $\epsilon$ sufficiently small and $k$ sufficiently large. This proves (3).

## The meeting time

It suffices to take $t>0$ by adjunction. Put $s=t/2$. The exact identity is
$$
\mathbb E|\tau(DU_t)|^2=\langle X_{-s},\mathcal F(g U_s)\rangle .
$$
Indeed in the original variable the trace in the pairing is $\bar f\,\tau(U_s D U_s)$ times $g^2$. Since $s\le c_0 N^2/2$ and $c_0/2<\gamma/6$, the forward wave has all but $O(e^{-c\sqrt N})$ mass above a fixed positive threshold of $Y$ by [the improved propagation proof](sharpen.md). For the backward wave reverse momentum, so that negative time becomes forward time and $Y$ changes sign. Equation (3) at negative fixed time supplies precisely the initial threshold for the same propagation. The norm is bounded by one, and the support and derivative estimates hold for this input as explained above. Its mass outside the strictly negative side is therefore $O(N^{-A})$ for every fixed $A$, also covering bounded $s\ge a/2$ directly by (3). Cauchy proves (1). For (2) the identical pairing uses $\mathcal F(g U_{-s})$ on the left, with no scalar mark, so both errors are square-root exponential.

## Removing the restriction on the mark

The Gaussian law is invariant under conjugations implementing independent sign changes of the Clifford generators and arbitrary permutations. Under sign changes a coefficient of $U_t$ in the full orthonormal monomial basis transforms by the character of its index set. Hence the uncentered matrix of second moments of the coefficients, with conjugation in one slot, is diagonal. The diagonal is constant within each grade by permutation symmetry. Since $\tau|U_t|^2=1$, the second moment for each coefficient at grade $j$ is at most $\binom Nj^{-1}$. For any requested power $A$, take an integer $d>A$. All middle grades $d<j<N-d$ then already have the required bound. The argument above treats each monomial in the two outer ranges with constants uniform in the labels. For a general deterministic contraction pair with its adjoint in the Clifford basis. The weights in this diagonal second-moment formula are its squared coefficients, of sum at most one. This proves (1) as stated.
