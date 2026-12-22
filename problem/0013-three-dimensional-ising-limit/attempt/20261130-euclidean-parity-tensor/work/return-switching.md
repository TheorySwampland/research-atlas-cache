# A lower bound for a native excursion by switching two crossing sources

Take a finite free zero-field ferromagnetic graph \(D\), an edge subgraph \(H\) containing two distinct vertices \(u,v\), and a second edge subgraph \(K\) with no edge in \(H\). All retained bonds have their original couplings. For \(a,b\in K\), sample two independent physical currents with sources \(ua\) and \(vb\) on \(D\). Write
\[
 p_{ab}=\Pr^{ua,vb}_{D,D}
        \{u\not\leftrightarrow v\text{ in }(n_1+n_2)|_{H}\}.
\]
All distinctness assumptions on external sites can be met by the separated windows below. For the ordinary \(uv\) source and any fixed exploration priorities, set
\[
 L=G_D(u,v)\Pr_D^{uv}\{\Gamma\text{ uses a bond outside }H\}.
\]
If \(H\) is the cube of radius \(r\) about \(u\) and \(v\) is near \(u\), this is the unnormalized weight of an actual excursion out of the cube followed by a return to \(v\). Then
\[
 L\ge G_D(u,a)G_D(v,b)G_K(a,b)\,p_{ab}.                             \tag{W1}
\]
In particular \(p_{ab}\ge1-\Pr^{ua,vb}_{D,D}(\text{four sources join})\). The latter joining probability is the negative truncated four-point function divided by \(2G_D(u,a)G_D(v,b)\). Thus (W1) subtracts an ordinary four-source cost, and the cut \(H\) retains information about the location of its connection.

## Two switches with a preserved total-current event

For a tuple of currents write \(E=\{u\not\leftrightarrow v\text{ using the total on }H\}\). Start with the two sourced currents above and a third independent \(ab\) current on \(K\). The unnormalized mass of \(E\), after division by the three vacuum partition sums, is the right side of (W1) because the third current has no edge in \(H\). Switch \(a,b\) between colors two and three on \(K\). This gives the assignments \((ua,va,\varnothing)\) on \((D,D,K)\), weighted by their original normalized spin factors, with the additional event \(a\leftrightarrow b\) inside \(K\) in the sum of colors two and three. The total defining \(E\) is preserved. Dropping that additional event and switching \(v,a\) between colors one and two on \(D\) yields assignments \((uv,\varnothing,\varnothing)\), with the condition \(a\) belongs to the \(uv\) source cluster in the first two colors. The event \(E\) is still determined by their restriction to \(H\). On \(E\) every path of the first \(uv\) current must leave \(H\); in particular its native backbone does. Dropping the last visit condition proves (W1). Both switches follow by flipping labeled current units along a path at fixed total. The third current has served only to account for the magnetic weight in \(K\); the measured excursion has a single ordinary sourced current. [Mixed-domain switching and backbone weights](https://arxiv.org/html/2510.23423v2#S5).

## Summing the two far marks

The price of naming two individual far sites in (W1) can be recovered with two second moments. Let \(A,B\subset K\) be finite. For each \(a\in A\) one may choose a different predetermined \(B_a\subset B\). Put
\[
 S=\sum_{a\in A}\sum_{b\in B_a}G_D(u,a)G_D(v,b)G_K(a,b)p_{ab}.
\]
Define the explicit magnetic sums
\[
\begin{split}
 V_1={}&\sum_{a,a'\in A}G_D(a,a')
    [G_D(u,a)G_D(v,a')+G_D(u,a')G_D(v,a)],\\
 V_2={}&\sum_{a\in A}G_D(u,a)\sum_{b,b'\in B_a}
     G_K(b,b')\,\langle\sigma_v\sigma_a\sigma_b\sigma_{b'}\rangle_D .
\end{split}
\]
For positive denominators,
\[
                           L\ge \frac{S^4}{V_1 V_2^2}.               \tag{W2}
\]
The unnormalized form \(S^4\le L V_1 V_2^2\) also covers zero denominators.

Indeed after the first switch the number of allowed far marks is
\(Y_a=\sum_{b\in B_a}\mathbf1_{\{a\leftrightarrow b\ {\rm in}\ (n_2+n_3)|_K\}}\)
in the \(va,\varnothing\) law on \(D,K\). Cauchy–Schwarz over both the mark \(a\) and the currents gives \(S^2\le M V_2\), with
\[
 M=\sum_a G_D(u,a)G_D(v,a)\Pr_D^{ua,va}(E).
\]
For the second-moment factor in this application, on a double visit by \(Y_a\) one can switch \(b,b'\) on the common graph \(K\), then drop all remaining indicators. This bounds \(G_D(v,a)E Y_a^2\) by the inner sum defining \(V_2\). Repeated labels \(b=b'\) obey the bound directly. This argument does not require comparing the connectivity of mixed-domain and full-domain vacuum currents.

The second switch gives \(M=G_D(u,v)E_{D,D}^{uv,\varnothing}[\mathbf1_E N]\), where \(N\) counts sites of \(A\) in the first two colors' source cluster. Cauchy–Schwarz gives \(M^2\le L\,G_D(u,v)E N^2\). To bound the last factor, switch at a visited \(a\). Conditional on that visit the total has the law of currents with sources \(ua,va\). The unnormalized mass in this law with \(a'\) also in the source cluster equals
\[
 G_D(u,a)G_D(v,a)-
 E_{00}[G_{D-C}(u,a)G_{D-C}(v,a)],\qquad C=C_{00}(a').
\]
Here \(C\) is the whole \(a'\)-cluster in two independent vacua; a two-point with a deleted endpoint is set to zero. This is the cluster-removal expansion for the event that \(a'\) does not belong to the two sourced currents' common cluster. For one magnetic factor the same removal identity and one-visit switching give \(G_D(u,a)-E_{00}G_{D-C}(u,a)=G_D(u,a')G_D(a',a)\). Domain monotonicity bounds the loss of the product by the sum of the two single losses times the other full magnetic factor. Summing over \(a,a'\) proves \(G_D(u,v)E N^2\le V_1\), including diagonal labels. Combining the inequalities proves (W2). [Full-domain two-visit deletion identity](https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-yang-mills-transfer/work/current-encounter.md).

## Lower exponent for a bridge that returns to its starting region

At exact criticality on the square-marginal branch let the spatial scale be \(r\to\infty\), \(1\le |v-u|_\infty\le r/4\), and \(H=Q_r(u)\) with only its internal bonds. A free cube \(K\) centered at \(u+4r e_1\) of half-width \(r\) lies strictly outside \(H\). Work in free exhaustion of the whole lattice at each fixed \(r\). For example take \(A\) to be the central cube of half-width \(r/8\) in \(K\), and \(B_a\) the sites at distance between \(s\) and \(2s\) from \(a\), with \(s=r^{1-o(1)}=o(r)\) chosen as below. Over all these positions the homogeneous cross correlations from \(u,v\) are \(r^{-3/2+o(1)}\).

Choose \(s\) slowly enough below \(r\) that \(q(6s)/q(\lfloor r/3\rfloor)\to\infty\). This is possible with \(\log s/\log r\to1\) since \(q(n)=n^{-3/2+o(1)}\): first take each fixed power \(s=\lfloor r^{1-1/k}\rfloor\), \(k\ge2\), then increase \(k\) diagonally. The axial lower comparison gives \(G(a,b)\ge q(6s)\). The [six-plane confinement bound (M2)](reflected-native-excursion.md) implies \(G_K(a,b)\ge G(a,b)-6q(\lfloor r/3\rfloor)\). In detail, paths contained in a radius-\(\lfloor r/3\rfloor\) cube about \(a\) have total whole-lattice magnetic weight at most \(G_K(a,b)\) by monotonicity of the high-temperature weight of an allowed individual path under domain deletion. One may use a cube one lattice spacing smaller so unvisited outside bonds need no boundary convention. Formula (M2) controls the complementary weight; both steps also follow by first taking finite free exhaustion. Thus \(G_K(a,b)\ge r^{-3/2-o(1)}\) uniformly.

Let \(\bar p\) denote the average of \(p_{ab}\) with weights \(G(u,a)G(v,b)G_K(a,b)\) over these specified sums. There are \(r^{6-o(1)}\) pairs, giving \(S\ge r^{3/2-o(1)}\bar p\). For the denominator use \(u_{Cr}=\sum_{Q_{Cr}}G=r^{3/2+o(1)}\) and \(B_{Cr}=\sum_{Q_{Cr}}G^2=r^{o(1)}\). Since each of the two external \(A\)-legs in \(V_1\) costs \(r^{-3/2+o(1)}\), \(V_1\le r^{3/2+o(1)}\). In \(V_2\) use the Wick upper bound for the four-spin factor, \(G_K\le G\), and the common outer-leg estimates. The pairing \(va\mid bb'\) costs at most \(r^{o(1)} r^3 B_{Cr}\). In each other pairing there are two \(u\)- or \(v\)-to-far legs, each at most \(r^{-3/2+o(1)}\), and two internal legs summable over their two variables at cost at most \(u_{Cr}^2\) per \(a\). These bounds give \(V_2\le r^{3+o(1)}\). Consequently
\[
 r^{-3/2-o(1)}\bar p^{\,4}
 \ \le\ G(u,v)\Pr^{uv}\{\Gamma\text{ exits }Q_r(u)\}
 \ \le\ 6q(r)=r^{-3/2+o(1)} .                                       \tag{W3}
\]
The right side again uses (M2). For \(|u-v|_\infty=r^{\alpha+o(1)}\), \(0\le\alpha<1\), a subpower value of \(\bar p\) yields an actual native excursion probability \(r^{-3(1-\alpha)/2+o(1)}\) in the logarithmic-exponent sense. Conversely, if this probability is bounded by \(r^{-3(1-\alpha)/2-\delta}\), the two independent crossing currents connect \(u\) to \(v\) **inside \(Q_r(u)\)** with weighted probability at least \(1-r^{-\delta/4+o(1)}\). The construction keeps its original two-point factors, including the cost of the far joining source. It determines the sharp return exponent under the stated separation input.

The mouths \(u,v\) in (W3) are the endpoints of a single bridge. Transferring the estimate to the middle of a longer native path requires its preceding deletions and the terminal continuation weight. Also, at \(|u-v|\ll r\) the integrated four-source sector need not have scale-independent Wick weight for a fixed broad probe. Equation (W3) therefore gives a physical return/near-side-joining tradeoff, not the subpower four-window return needed for a non-Gaussian limit. Equation (W2) itself applies on an inherited graph with its actual magnetic sums.

## Four fixed separated windows on a subsequence

There are fixed disjoint source windows and an unbounded sequence of radii on the same branch for which the four-source alternative has positive Wick fraction. Set \(J_r=u_r^2/r^3\). For two near windows \(U,V\) and two far windows \(A,B\), give each endpoint a fixed nonnegative smooth profile rescaled by \(r\), positive on a subcube. Let \(P_{\rm join}\) be the four-source joining probability in the original independent \((u,a),(v,b)\) law, with its two normalized magnetic endpoint weights. Let \(P_{\rm exc}\) be the probability in the original \(uv\) magnetic endpoint law that its native bridge exits \(Q_r(0)\). Then along the sequence, for an absolute fixed enlargement \(C\),
\[
 P_{\rm exc}\ \ge\ c\left(\frac{J_r}{B_{Cr}}\right)^2
                    (1-P_{\rm join})^4 .                             \tag{W4}
\]
The four windows are macroscopic at the scale \(r\); the near source separation can be any sufficiently small fixed fraction of \(r\). In particular, on an all-Gaussian subsequence that includes these radii, the exit probability is bounded below by \(c(J_r/B_{Cr})^2\). Under the all-Gaussian hypothesis every sequence obeys the joining limit used here.

For the radius selection, take \(m=8\), \(\lambda=5/2\), and use records of \(2^{\lambda m j}q(2^{mj})\), whose values tend to infinity. From each record go forward to the first index \(k\) with \(q(2^{m(k+1)})\le q(2^{mk})/16\). Such an index exists by the exponent \(-3/2\), and \(k\) remains a record since each preceding step multiplied the record quantity by at least \(2^{m\lambda}/16\). Put \(s=2^{mk}\), \(r=3\,2^m s\), and \(h=q(s)\). Monotonicity between grid points and the record imply \(q(i)\le C(s/i)^\lambda h\) for \(1\le i\le s\). The positive axial transfer representation gives convexity of \(\log q\) in the lattice coordinate. As \(q(s/2^m)\le 2^{m\lambda}h\), the secant from \(s/2^m\) to \(s\) bounds subsequent slopes from below. Thus \(q(Dr)\ge c_D h\) for each fixed \(D>0\). MMS and shell summation (using \(\lambda<3\)) give \(u_{Dr}\asymp_D r^3 h\), \(J_r\asymp r^3h^2\), and \(G(x,y)\asymp h\) at any prescribed fixed macroscopic separation. This constructs arbitrarily large radii with both \(q(s)\ge16q(r/3)\) and the required leg bounds. [Axial log-convexity](source-rooted-return.md).

Choose the supports of \(U,V\) in \(Q_{r/8}(0)\), for example with separations between \(r/100\) and \(r/50\). Take \(K=Q_r(4re_1)\) and two disjoint small cubes \(A,B\) in its central eighth whose mutual \(\ell^1\) distances lie between \(s/8\) and \(s\). Their sizes are fixed fractions of \(r\). Confinement as in (W3) gives \(G_K(a,b)\ge q(s)-6q(r/3)\ge (5/8)h\). The protected interior allows the confinement cube together with its boundary neighborhood to lie inside \(K\). Every full cross leg among the four supports is comparable to \(h\).

Use fixed \(u,v\) in (W2) and \(B_a=B\) for every \(a\). We may multiply the far summands by the two profiles scaled to lie in \([0,1]\), keeping the same upper bounds on the second moments (or use the counts of the whole support). With \(p_{uv}\) the average of \(p_{ab}\) under the two far profile weights and their two full cross legs, we have \(S\ge c r^6h^3p_{uv}\). The preceding bounds on \(V_1,V_2\), retaining their factors, read
\[
 V_1\le C r^6h^3,qquad V_2\le C(r^6h^2B_{Cr}+r^9h^4)
                         \le C' r^6h^2 B_{Cr} .
\]
The last step uses \(r^3h^2\le C B_{Cr}\) by summing a macroscopic shell. Dividing (W2) by \(G(u,v)\asymp h\) gives the right side of (W4) with \(p_{uv}^4\). The marginal law of \(u,v\) in the crossing experiment and the magnetic \(uv\) endpoint law have density ratios bounded above and below by fixed constants, since each full leg is comparable to \(h\). Jensen's inequality and the implication of four-source separation for \(E\) yield (W4). The separated windows have positive Wick fraction for a fixed smooth nonnegative broad probe: each restricted pairing is of order \(r^{12}h^2\), and \(u_{Cr}\le C r^3h\) bounds its total Wick mass at the same order. This makes the Gaussian implication an assertion about fixed probes. The lower bound may still decay when the bubble dominates \(J_r\).
