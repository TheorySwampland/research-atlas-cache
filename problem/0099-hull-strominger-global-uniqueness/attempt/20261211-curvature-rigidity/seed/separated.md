# Separated matrix profiles with one stationary point or constant off-diagonal part

## Theorem

On a complex three-torus consider the [original system](../../../problem.md) with flat gauge curvature and positive coupling. Use arbitrary constant complex coordinates on the universal cover and write
\[
 \omega=i\sum G_{pq}\,dz_p\wedge d\bar z_q,\qquad
 H=\sqrt{\det G}\,G^{-1},\qquad G=\operatorname{adj} H.
\]
Suppose the positive balanced matrix has the form
\[
 H=H_0+\sum_{i=1}^3 M_i(z_i,\bar z_i)
 \tag{1}
\]
with constant Hermitian \(H_0\) and smooth Hermitian profiles. Assume either that the off-diagonal entries of \(H\) are constant or that **at least one** profile \(M_i\) has a point where its real differential vanishes as a matrix. Then \(H\) is constant at every positive coupling.

This includes arbitrary fixed Hermitian polarizations \(M_i=f_i(z_i,\bar z_i)A_i\) with real scalar profiles, even for indefinite \(A_i\). The \(A_i\) need not commute with \(H_0\). In the constant off-diagonal case the two scalar entries in each varying diagonal profile may trace an arbitrary smooth curve or surface together, with no assumption of a common critical point. The hypothesis (1) is restrictive. In particular this does not cover products or general mixtures of the coordinate dependences.

## Mixed component

Every profile is bounded by fixing the other two coordinates. For a period of \(H\), each summand changes by a constant because the three variables are independent. Iterating the translation and using boundedness makes each constant zero. The projected periods span the corresponding complex coordinate over \(\mathbb R\), so each profile individually has two independent real periods. All extrema and integrations of one profile may be taken on this two-dimensional real torus.

Balance is \(\sum_j\partial_j H_{ij}=0\). By separation each \(\partial_j (M_j)_{ij}\) is constant, and hence zero by periodicity. An antiholomorphic periodic function is constant, so after absorbing constants into \(H_0\), the \(i\)-th row and column of \(M_i\) vanish.

Fix distinct \(i,j,k\) and suppose \(M_k\) has a critical point. Hold \(z_k\) at such a point. For the physical column metric \(g=G^t\), the curvature \(R=\bar\partial(g^{-1}\partial g)\) at these points has no mixed coefficient with one \(k\)-leg, by separation and the chain rule. Thus the coefficient of \(\operatorname{Tr}R^2\) with holomorphic indices \(i,j\) and antiholomorphic indices \(i,k\) is zero. The corresponding left side of the anomaly, up to sign, is
\[
 \partial_i\partial_{\bar i}G_{jk}-\partial_j\partial_{\bar i}G_{ik}
 =-H_{ii}\,\partial_i\partial_{\bar i} H_{jk}
   -\partial_j\partial_{\bar i}G_{ik}
\]
by \(G_{jk}=H_{ji}H_{ik}-H_{ii}H_{jk}\). Integrating over the \(z_j\) variable removes the last term, and \(\partial_i\partial_{\bar i}H_{jk}\) is independent of \(z_j\). Since \(H_{ii}>0\), the varying part of \(H_{jk}\) is harmonic and periodic, hence constant. Interchanging \(i,j\) gives constancy of \(H_{ik}\) too. Thus only the \(k\)-profile can still have a varying off-diagonal entry.

## A rational identity

Write \(h_j=H_{jj}=c_j+\sum_{i\ne j}f_{ij}(z_i,\bar z_i)\) with real profiles, and put \(\Delta_i=\partial_i\partial_{\bar i}\). Draw an arrow \(i\to j\) if \(f_{ij}\) is nonconstant. A vertex with an outgoing arrow is called active. There are no loops.

For distinct \(i,j,k\), suppose \(H_{ik},H_{jk}\) are constant. The \(ij\) coordinate-plane coefficient of the anomaly, measured against \((i\,dz_i\wedge d\bar z_i)\wedge(i\,dz_j\wedge d\bar z_j)\), has left side
\[
 \Delta_i G_{jj}+\Delta_j G_{ii}
 -\partial_i\partial_{\bar j}G_{ji}
 -\partial_j\partial_{\bar i}G_{ij}
 =h_i\Delta_i f_{ik}+h_j\Delta_j f_{jk}.
 \tag{2}
\]
Indeed \(G_{jj}=h_i h_k-|H_{ik}|^2\), and \(G_{ij}\) is affine in \(h_k\) with coefficients independent of \(z_i,z_j\). The same identity also holds if **just one** of \(H_{ik},H_{jk}\) is constant. For example, the possibly varying \(H_{jk}\) is independent of \(z_j\), so it does not enter \(\Delta_j G_{ii}\), and \(H_{ik}H_{kj}\) still has zero mixed derivative.

Suppose the \(k\)-profile is diagonal up to constants. At fixed \(z_i,z_j\), the right side is rational in \(a=f_{ki}, b=f_{kj}\) and stays bounded along any continued values for which \(H^{-1}\) stays bounded. To see this use \(K=H^t\), so that \(g=(\det K)K^{-1}\). Then
\[
 g^{-1}\partial_p g
 =\operatorname{tr}(K^{-1}\partial_p K)I-(\partial_p K)K^{-1}.
\]
For \(p,q\in\{i,j\}\) all first derivatives of \(K\) in these directions and their mixed second derivatives are independent of \(a,b\). Differentiating once more expresses each curvature coefficient on the plane as a polynomial in entries of \(K^{-1}\) with these fixed derivatives as coefficients. This proves the assertion, also for complex values of \(a,b\) in the polynomial continuation. Only common denominator powers of \(\det H\) are needed.

## Mutual dependence of two diagonal profiles

We prove the following implication. Suppose the \(i,k\) profiles are both diagonal up to constants and the arrows \(i\to k\), \(k\to i\) both occur. Then \(M_i\) has a stationary point. If all three profiles are diagonal up to constants and the arrow \(j\to k\) occurs too, this configuration is impossible.

Under these hypotheses \(H_{ij}, H_{jk}\) are constant, so (2) applies. There is a complex sequence \((a_n,b_n)\), independent of \(z_i,z_j\), with \(a_n\to+\infty\) on which all the cleared polynomial identities (2) hold. Here is the elementary elimination argument. Their degrees in \(a,b\) are uniformly bounded by the rational formula above, so choose a finite spanning set of these polynomials. If they all vanish identically the assertion is immediate. Otherwise their greatest common divisor over the field \(\mathbb C(a)\), as polynomials in \(b\), has positive degree. A constant greatest common divisor would yield a Bézout identity with a nonzero polynomial of \(a\) alone on the right after clearing denominators. This is impossible because the actual \(k\)-profile takes infinitely many \(a\)-values. Outside finitely many \(a\) the common divisor and the quotient polynomials specialize, with the divisor retaining positive degree. Choose any complex root \(b\) there. This proves the assertion.

Pass to a subsequence with either \(|b_n|\to\infty\) or \(b_n\to B\in\mathbb C\). In the first case the inverse stays bounded for each fixed \(z_i,z_j\), since the \(ij\) principal block has inverse tending to zero and \(h_k>0\) is fixed. Divide (2) by \(\max(a_n,|b_n|)\) and take another subsequence so the two normalized entries tend to \((\lambda,\mu)\ne(0,0)\). Then
\[
 \lambda\Delta_i f_{ik}+\mu\Delta_j f_{jk}=0
\]
for all \(z_i,z_j\). If \(\lambda\ne0\), independence and periodicity force \(f_{ik}\) constant, a contradiction. Otherwise \(f_{jk}\) is constant, in which case (2) divided by \(a_n\) again forces \(f_{ik}\) constant.

In the second case write \(h_j=c_j+f_{ij}+b\). The inverse stays bounded at every fixed pair \(z_i,z_j\) where
\[
 (c_j+f_{ij}(z_i)+B)h_k(z_i,z_j)-|H_{jk}|^2\ne0 .
 \tag{3}
\]
Indeed the limiting \(jk\) block is invertible there and \(h_i\to\infty\). Dividing (2) by \(a_n\) forces \(\Delta_i f_{ik}(z_i)=0\) at every such pair. Consequently on the nonempty open set where \(\Delta_i f_{ik}\ne0\), the expression in (3) must vanish for every \(z_j\). Its derivative in \(z_i\) also vanishes on the closure of this set. The closure contains some maximum point of \(f_{ik}\), since otherwise \(f_{ik}\) is harmonic near every maximum and its maximum set is open. At that point \(d_i h_k=d_i f_{ik}=0\), and differentiation of the expression in (3) gives \(h_k\,d_i f_{ij}=0\). This proves stationarity of \(M_i\).

**Line test.** If all off-diagonal entries are constant and the \(k\)-profile takes infinitely many distinct \(a\) at one fixed \(b\), there is no arrow \(i\to k\). In fact (2) equals its rational right side identically in \(a\) along that line after denominators are cleared. At \(a\to+\infty\), \(H^{-1}\) stays bounded, since starting at any realized value of this pair the matrix increases by a nonnegative diagonal matrix. The coefficient of \(a\) in (2) vanishes, so \(\Delta_i f_{ik}=0\).

Now suppose also that all off-diagonal entries are constant and the arrow \(j\to k\) occurs. The function \(h_k=c_k+f_{ik}+f_{jk}\) varies with \(z_j\). Thus vanishing in (3) gives \(H_{jk}=0\) and \(f_{ij}=-c_j-B\) on the open set where \(\Delta_i f_{ik}\ne0\). On a disk therein, \(f_{ik}\) takes infinitely many values since its Laplacian is nonzero. Applying the line test now to the \(i\)-profile forbids the arrow \(k\to i\), again a contradiction.

## Reduction to one outgoing arrow

If one profile has a stationary point, the mixed component argument already showed that the other two profiles are diagonal up to constants. Should neither of those two have a stationary point, both would have two outgoing arrows, since a single real scalar profile has an extremum. Their mutual arrows then imply stationarity by the preceding result. Hence a second profile has a stationary point. Repeat the mixed component argument with this second profile to make every off-diagonal entry constant.

We now have constant off-diagonal entries under either hypothesis of the theorem. If some \(k\) is inactive, every curvature coefficient with a \(k\)-leg vanishes. Applying the \(ik\) version of (2) gives \(h_i\Delta_i f_{ij}=0\) for the remaining index \(j\). Thus every vertex has at most one outgoing arrow. Suppose all three are active. A vertex with only one outgoing arrow cannot have a reverse arrow by the line test. With two vertices of outdegree two this would leave the third nowhere to point, and with just one such vertex the other two would have to point to each other. Having all three vertices of outdegree two is impossible by the proved result on mutual dependence.

## Final minimum argument

Every active vertex now has just one outgoing arrow, say \(i\to j(i)\). Denote its real profile by \(f_i\). The derivative of \(G\) in this variable is nonnegative of rank two. In fact for \(P=e_{j(i)}e_{j(i)}^t\),
\[
 G_{f_i}=(\det H)\left(\operatorname{tr}(H^{-1}P)H^{-1}-H^{-1}P H^{-1}\right)
\]
by differentiation, and conjugation by \(H^{1/2}\) gives the assertion. For the index \(k\ne i,j(i)\) we also have \((G_{f_i})_{kk}=h_i>0\).

Take simultaneous minima of all active profiles on the universal cover. At such a point let \(t_i=\Delta_i f_i\ge0\) and \(\epsilon_i=i\,dz_i\wedge d\bar z_i\), with the imaginary unit in front. All first derivatives vanish. The two sides of the anomaly at this point are
\[
 \sum_i t_i\epsilon_i\wedge\omega_{f_i},
 \qquad
 -2\alpha'\sum_{i<j}t_i t_j
 \operatorname{tr}(g^{-1}g_{f_i}g^{-1}g_{f_j})
 \epsilon_i\wedge\epsilon_j .
\]
The sums are over active profiles. Every displayed trace is nonnegative by positivity after conjugation by \(g^{-1/2}\). The left side is nonnegative on every coordinate two-plane and the right side nonpositive. If \(t_i>0\) the \(ik\) plane above gives strict positivity on the left, so all \(t_i=0\).

Hold all other coordinates at these minima and vary \(z_i\). The other profiles have zero first derivatives and zero Levi entries. Only curvature with \(dz_i\wedge d\bar z_i\) legs remains, with wedge square zero. The \(ik\) coefficient of the left side is \(h_i\Delta_i f_i\), so \(f_i\) is constant by periodicity. This excludes every active vertex and proves the theorem.
