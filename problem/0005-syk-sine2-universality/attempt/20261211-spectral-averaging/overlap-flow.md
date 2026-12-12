# A Cauchy law for overlaps along the stationary Gaussian flow

The weighted mean-square estimate in [the response note](response.md) allows a dynamical conclusion for the actual Gaussian process of quartic couplings. We prove a transition law on the precise energy scale of the perturbation. The law is for squared eigenbasis overlaps, with the initial level averaged over a shrinking shell. It describes neither the ordered motion of the eigenvalues nor level statistics at mean spacing.

## Scale and statement

In the positive block use
$$
B_t=\sqrt{N/M}\sum_e J_e(t)Q_e,\qquad M=\binom N4,\qquad
dJ_e=N^{-1/2}\,dW_e-(2N)^{-1}J_e\,dt
$$
with independent real standard Brownian motions and an independent standard Gaussian initial vector. Thus the motion is stationary, and
$$
B_{t+s}=e^{-s/(2N)} B_t+\sqrt{1-e^{-s/N}}\,B',
$$
in conditional law, with an independent copy $B'$. Put $\bar\tau=\sqrt N\,D_N^{-1}\operatorname{Tr}_+$, $\|R\|_{1,b}=\bar\tau |R|$, and
$$
\gamma=\pi\rho_4(0)=\int_0^\infty f(u)^4\,du>0
$$
for the [transfer profile](transfer.md). In this note both time increments and energy increments for $B$ use a common scale
$$
h\to0,\qquad h\ge N^{-1+\delta},\qquad x/\sqrt N\to E_0\in\mathbb R
\tag{1}
$$
for a fixed $\delta>0$. The interval width in the original Hamiltonian is $h/\sqrt N$. For $v>0$ let $\mathsf C_v$ be the centered Cauchy law with density $v/(\pi(u^2+v^2))$, and use $\mathsf C_0=\delta_0$. Denote its averaging action by
$(\mathsf C_v g)(y)=\int g(y+u)\mathsf C_v(du)$.

Write $b_i(t),u_i(t)$ for eigenvalues and a measurable orthonormal eigenbasis of $B_t$ from the past up to time $t$. Fix a starting interval $I$ in the rescaled variable $y_i(t)=(b_i(t)-x)/h$ of positive finite length. The map from $i$ to a later level $j$ is the stochastic matrix
$$
K_{ij}(s,t)=|\langle u_i(s),u_j(t)\rangle|^2 .
$$
At deterministic observation times with $t-s=h l$ and $l>0$ fixed, let $\pi_i$ put mass $K_{ij}(s,t)$ at $y_j(t)-y_i(s)$. Then
$$
\boxed{\qquad
\frac{1}{\#\{i:y_i(s)\in I\}}\sum_{y_i(s)\in I}
d_{\rm K}(\pi_i,\mathsf C_{\gamma l})
\longrightarrow0
\quad\text{in probability and in }L^1.
\qquad}
\tag{2}
$$
Here $d_{\rm K}$ is the supremum distance of cumulative functions. The average can be set to zero on empty shells, whose probability tends to zero. The absolute error in (2) is taken **before** averaging the starting level. Both the initial and final bases are those of the same realization of the flow.

For any fixed $0=t_0<t_1<\cdots<t_m$, choose a starting label uniformly on $y_i(0)\in I$, then move between labels by $K(ht_{j-1},ht_j)$ using fresh choices after conditioning on the path. Record the scaled energies $y_i(ht_j)$ of these labels. Their joint law conditional on the path converges weakly in probability to that of
$$
X_0,\quad X_0+Z_1,\quad\ldots,\quad X_0+\sum_{j=1}^m Z_j
\tag{3}
$$
where $X_0$ is uniform on $I$ and the independent increments $Z_j$, also independent of $X_0$, have laws $\mathsf C_{\gamma(t_j-t_{j-1})}$. The transition matrices are evaluated at each step. Their product need not be $K(0,ht_m)$.

## A resolvent following the imaginary height

It suffices by stationarity to start at time zero. Fix $a\in\mathbb R$, $b>0$ and $l>0$, and set
$$
z_s=x+h a+i\big(h b+\gamma(h l-s)\big),\qquad
G_s=(B_s-z_s)^{-1},\quad L_s=\Im G_s,\qquad 0\le s\le h l.
$$
Write $\eta_s=\Im z_s$ and $V_s=S_4(G_s)$. Here $S_4$ is conjugation averaged over the same quartics as in the noise. The exact matrix Itô equation is
$$
dG_s=-\frac1{\sqrt M}\sum_e G_s Q_e G_s\,dW_e
+\left(G_s(V_s-i\gamma I_{\rm op})G_s+\frac1{2N}B_s G_s^2\right)ds .
\tag{4}
$$
Indeed the contraction of $dB_s$ on the two sides of $G_s$ is $V_s ds$, the derivative in $z_s$ is $G_s^2$ and the height decreases at speed $\gamma$. All integrals are well defined since the resolvent norm is bounded by $1/(hb)$.

By stationarity and (1) of [the response note](response.md),
$$
\mathbb E\bar\tau L_s |V_s-i\gamma I_{\rm op}|^2=o(1)
$$
uniformly along this segment, by taking arbitrary sequences of intermediate times with a slightly smaller exponent in (1). The full-trace result applies to the positive block by positivity and the factor-two comparison. The same holds in the reversed adjoint order if needed. The trace-norm bound
$$
\mathbb E\|G_s(V_s-i\gamma I_{\rm op})G_s\|_{1,b}
\le \eta_s^{-1}(\mathbb E\bar\tau L_s)^{1/2}
(\mathbb E\bar\tau L_s |V_s-i\gamma I_{\rm op}|^2)^{1/2}
=o(1)/\eta_s
$$
uses $G_s G_s^*=L_s/\eta_s$ and noncommutative Cauchy–Schwarz. The stationary restoring drift costs $O((\log N+\sqrt N/\eta_s)/N)$ by $B_sG_s^2=G_s+z_s G_s^2$ and [the absolute trace bound](lower.md). Both drift terms therefore contribute $o(1)$ to the expected trace norm after integration. In particular
$$
\mathbb E\left\|
\mathbb E\big[(B_{hl}-x-ha-ihb)^{-1}\mid J(0)\big]
-(B_0-x-ha-ih(b+\gamma l))^{-1}
\right\|_{1,b}\to0 .
\tag{5}
$$

## Diagonal martingales on the starting shell

The conditional expectation in (5) can be removed if we test absolute diagonal entries in the starting basis. Put $v_i=u_i(0)$, $\mathcal I=\{i:y_i(0)\in I\}$ and let $M_i$ denote the integrated stochastic term of (4) between $v_i$ and itself. For any positive-block vectors $u,v$, the estimate
$$
\frac1M\sum_e|\langle u,Q_e v\rangle|^2
\le \frac{C}{N^2}\|u\|^2\|v\|^2
\tag{6}
$$
follows from (2) of [the partial-transpose note](rank.md) applied to $uu^*,vv^*$, or by polarization of its rank-one bound. Consequently Itô isometry gives
$$
\begin{aligned}
\frac{\sqrt N}{D_N}\mathbb E\sum_{i\in\mathcal I}|M_i|^2
&\le \frac C{N^2}\int_0^{hl}\eta_s^{-2}\,\frac{\sqrt N}{D_N}
\mathbb E\sum_i\langle v_i,L_s v_i\rangle^2\,ds\\
&\le \frac C{N^2}\int_0^{hl}\eta_s^{-3}\mathbb E\bar\tau L_s\,ds
\le \frac{C_{b,l}}{N^2h^2}.
\end{aligned}
\tag{7}
$$
The starting labels and vectors are adapted, and $\|G_s v_i\|^2=\|G_s^* v_i\|^2=\langle v_i,L_s v_i\rangle/\eta_s$. The [expected upper count](overlap.md) and Cauchy in (7) yield
$$
\frac{\sqrt N}{D_N}\mathbb E\sum_{i\in\mathcal I}|M_i|
\le \frac C{N\sqrt h}=o(1).
$$
The trace norm controls the sum of absolute diagonal entries of the integrated drift in any basis. Combining and using $\sqrt N|\mathcal I|/(D_N h)\to\rho(E_0)|I|$ in probability by [the scalar law](endpoint.md), we obtain
$$
\frac1{|\mathcal I|}\sum_{i\in\mathcal I}
\left|\sum_j\frac{K_{ij}(0,hl)}{y_j(hl)-a-ib}
-\frac1{y_i(0)-a-i(b+\gamma l)}\right|\longrightarrow0
\tag{8}
$$
in probability. The factor $h$ from converting each resolvent into scaled coordinates has been included. The second term is the Stieltjes transform at $a+ib$ of the Cauchy law translated to $y_i(0)$. This is the Poisson semigroup identity.

## The limiting kernels

For a uniformly sampled starting label, the difference in (8) tends to zero in probability for each rational $a,b$ with $b>0$, by boundedness. To see the implication for the whole measure, from any subsequence take one along which all countably many assertions hold almost surely by diagonal extraction. On each such realization take arbitrary convergent subsequences of starting energies in $\overline I$. Every vaguely convergent subsequence of the transferred probability measures has the translated Cauchy transform at every rational test because the resolvent test vanishes at infinity. Analytic uniqueness and Stieltjes inversion identify the vague limit. Its mass is one, so convergence is weak and, by continuity of the limit, uniform in cumulative functions. The same holds after subtracting the varying starting energy. This compactness argument gives convergence in probability for the randomly sampled label, hence in mean by boundedness. Averaging out the label proves (2).

For (3), the initial measure converges to the uniform law by [the sharp count](endpoint.md). At each later step the weight on any one label is at most $1/|\mathcal I|$ by double stochasticity. Thus the average error (2) accumulated on any fixed bounded rescaled interval is negligible since its cardinality divided by $|\mathcal I|$ is bounded in probability at each fixed time. The portions outside a large interval have small mass by induction from tightness at the preceding step and the Cauchy kernel tails. More explicitly, on a compact set of previous energies, (2) allows replacement against any fixed bounded continuous test of the next energy by the translated Cauchy kernel, using uniform tightness for the approximating rows with small cumulative error and uniform continuity on compact sets. The remaining rows have total weight tending to zero in probability. The Cauchy replacement is continuous in the previous energy. Iterating on products of bounded continuous tests proves convergence of the finite-dimensional distributions, with the same tail argument supplying tightness. This argument does not take an increasing number of observations.

The proof controls only energy neighborhoods containing exponentially many levels. The drift used the one-sided limit of the quartet transfer in a weighted squared norm. An extension to a height on the scale of one spacing would require new estimates in both this drift and the diagonal martingales.
