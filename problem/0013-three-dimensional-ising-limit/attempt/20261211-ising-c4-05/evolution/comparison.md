# 原 Doob 核与可逆链的单步型比较

**条件证明，ising-c4-05。** 用[一步位置与密度 (1)、(6)](jump.md)、[实幂交换 (2)](balance.md)和[可逆比较链](reversible.md)。以下把位置移回原点，$\tau_j$ 是平移，$\rho=\rho_{2,0}$，$\mathscr P$ 是原 Doob 环境核。对实有界 $f$，写
$$
       D_P(f)=E_\rho\sum_j\int P_{0j}(\xi,d\eta)
                                |f(\tau_j\eta)-f(\xi)|^2,
$$
$D_0(f)$ 为同一初态下[可逆比较链](reversible.md)的一步差平方期望。亦写 $D_{0,q}(f)$ 为把比较链的差平方改为 $2q$ 次方。对任意 $q>1$，
$$
 \boxed{\quad
        \|(I-\mathscr P)f\|_{L^2(\rho)}^2
                 \le C D_0(f)\le C' D_P(f),\qquad
           D_P(f)\le C_q D_{0,q}(f)^{1/q} .
 \quad}                                                            \tag{1}
$$
特别 $\mathscr P$ 在 $L^2(\rho)$ 有界。这里没有假定 $\rho$ 对 $\mathscr P$ 平稳，$D_P$ 也未换成 $2\langle f,(I-\mathscr P)f\rangle_\rho$。

## 分成水平与竖直两步

令 $K_{00}=1$，其余 $K_{0j}$ 沿用[可逆链](reversible.md)，$B_j=Q_{jj}T$。记 $p_j=P_{0j}(\xi,\Omega)\asymp K_{0j}(\xi)$，$P^j=P_{0j}/p_j$。对任意 $s>1$，
$$
      \int \left|\frac{dP^j}{dB_j}\right|^s\,dB_j\le C_s .
$$
这是[给定位移后的密度 (6)](jump.md)和 $Q_{jj}^{-1}$ 的全部有限行矩，或直接用 $Q_{0j}=r_{j0}(\xi)Q_{jj}$ 与核矩。另有 $P_{00}\ge c B_0$，因为[披露核 (1)](reveal.md)的对角密度一致离零。

记 $a_j=f(\tau_j\xi)-f(\xi)$，$b_j=f(\tau_j\eta)-f(\tau_j\xi)$。则
$$
 \begin{split}
   \left|\int b_j\,dP^j\right|^2&\le C\int |b_j|^2\,dB_j,\\
         \int b_j^2\,dP^j&\le C_q
                         \left(\int |b_j|^{2q}dB_j\right)^{1/q}.
 \end{split}
$$
对任意 $a>0$，由水平率的详细平衡、平移协变及行和有界，
$$
      E_\rho\sum_j p_j\int |b_j|^a\,dB_j
           \le C E_\rho\int |f(\eta)-f(\xi)|^a\,B_0(\xi,d\eta).
$$
确实先把 $p_j$ 上盖到 $C K_{0j}$，按 $\rho_{2,0}K_{0j}=\rho_{2,j}K_{j0}$ 换位置，再把 $j$ 移回原点，求和即可。

对 $\sum_j p_j(a_j+\int b_j\,dP^j)$ 平方，按 $p_j$ 用 Jensen 后用第一界得 (1) 首项。反向写 $a_j=\int(a_j+b_j)dP^j-\int b_j dP^j$，同样控制，竖直项由 $P_{00}\ge c B_0$ 直接吸收进 $D_P$，得第二项。最后对 $|a_j+b_j|^2$ 用两项上盖和第二界，按 $p_j$ 与初态再用 Jensen 即得 (1) 末式。$D_0(f)\lesssim\|f\|_2^2$ 由比较链平稳性，故原核有界。

这些不等式不提供 $\sup_n\|\mathscr P^n\|_{2\to2}<\infty$，不能以此传递比较链的多时刻位移尾。
