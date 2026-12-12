# 单层方差在随机分块上的逼近

**条件证明，ising-c4-05。** 用[正梯度核 (1)](kernel.md)、[条件层 Poincaré 界](../layer.md)，仍取给定 $\xi$ 后第一层律 $\mu=\nu_\xi$。均方范数相对于 $\mu$。设
$$
 d_j(f)=\|D_j f\|_2,\quad d_{jk}(f)=\|D_jD_k f\|_2,\quad
 M_\theta(f)^2=\sum_j d_j(f)^2+
               \sum_{j\ne k}(1+|j-k|)^\theta d_{jk}(f)^2 .
$$
取 $0<\theta<\min(1,2p-2)$。将整面按边长 $L\in\mathbb N$ 的不相交方块 $B$ 划分，格点平移量在 $\{0,\dots,L-1\}^2$ 中均匀，记平移平均为 $\mathbb E_*$。对有界 $f,g$，若右侧有限，则
$$
\boxed{\quad
 \left|\operatorname{Cov}_\mu(f,g)
   -\mathbb E_*\sum_B E_\mu\operatorname{Cov}_\mu(f,g\mid\eta_{B^c})\right|
       \le C_\theta L^{-\theta/2} M_\theta(f)\|d(g)\|_{\ell^2}.
 \quad}                                                          \tag{1}
$$
这里允许不同块在 $\mu$ 下相关。所用误差来自跨块导数，只有 $f$ 需二阶导数。

## 条件投影的导数

写 $P_A f=E_\mu[f\mid\eta_A]$。对 $j\in A$，
$$
 \begin{aligned}
 d_j(P_A f)&\le C\sum_{k\in A^c\cup\{j\}}H_{jk}d_k(f),\\
 \|D_jP_A f-D_j f\|_2
     &\le C\Big(\sum_{k\notin A}d_{jk}(f)^2\Big)^{1/2}
         +C\sum_{l\notin A} H_{jl}\{d_j(f)+(H d(f))_l\}.
 \end{aligned}                                                     \tag{2}
$$
证明时令 $\rho$ 为给定 $\eta_{A\setminus\{j\}}$ 的条件律，$m_j=E_\mu[\eta_j\mid\eta_{\ne j}]$，$V_j=1-m_j^2$。$\operatorname{Var}_\rho\eta_j$ 一致离零，且
$$
 (\operatorname{Var}_\rho\eta_j)D_jP_A f
      =\operatorname{Cov}_\rho(\eta_j,f)
      =E_\rho[V_j D_j f]+\operatorname{Cov}_\rho(m_j,f).             \tag{3}
$$
首个等号用半差。对中间协方差直接用[正梯度核 (1)](kernel.md)及 Jensen 得 (2) 首行。另有 $b_l(m_j)\le C H_{jl}$ 对 $l\ne j$，由给定其余站后二站的实场比较和有限能。$b_j(m_j)=0$。只保留 $\rho$ 中未钉站，末项由同一核引理上盖为
$$
 C\sum_{l\notin A} H_{jl}\sum_{k\in A^c\cup\{j\}} H_{lk}E_\rho|D_k f| .
$$
又 $\operatorname{Var}_\rho(\eta_j)=E_\rho V_j+\operatorname{Var}_\rho(m_j)$，最后一项至多 $C\sum_{l\notin A}H_{jl}$，由条件 Poincaré 即可。首项中减去 $E_\rho[V_j]D_j f$ 的二次范数至多 $2(E_\mu\operatorname{Var}_\rho(D_j f))^{1/2}$。对 $D_j f$ 的条件 Poincaré 界给右边 (2) 第二行，因它不读 $j$。无限条件取给定图样后删点所得版本，有限能使逐站翻号保持零测集。$m_j$ 的条件核可由任意底图样版本处处定义。

## 跨块余项

令 $B(j)$ 为含 $j$ 的块，$j\nsim k$ 表示所在块不同。定义
$$
     f_B=P_B f-E_\mu f,\qquad U=\sum_B f_B,\qquad
                V=\sum_B P_{B^c} f_B .
$$
两个和都在 $L^2(\mu)$ 收敛。确实 $d_k(f_B)\le C\mathbf1_{k\in B}(H d(f))_k$，而
$$
              d_j(V)\le C\sum_{k:j\nsim k} H_{jk}(H d(f))_k .
$$
对有限子和先用 (2) 首行得同一界，尾和再把 $k$ 限于相应块。由 $H$ 在 $\ell^2$ 上有界以及 Poincaré，两个和都满足 Cauchy 条件。

有 $\mathbb P_*(j\nsim k)\le C L^{-\theta}(1+|j-k|)^\theta$。将 (2) 末行的最后一个和平方，以行和与 Cauchy 上盖，先对平移再对 $j$ 求和。由于 $H$ 的 $\theta$ 阶矩有限，得到
$$
 \begin{split}
 \mathbb E_*\sum_j\|D_jP_{B(j)}f-D_j f\|_2^2
                      &\le C L^{-\theta} M_\theta(f)^2,\\
 \mathbb E_*\sum_j d_j(V)^2&\le C L^{-\theta}\|d(f)\|_{\ell^2}^2 .
 \end{split}                                                       \tag{4}
$$
$D_j U=D_j P_{B(j)}f$，对无穷和可用有限能下单站翻转在 $L^2$ 的有界性。由 (4) 与 Poincaré 得 $f-E_\mu f-U$ 和 $V$ 的均方相同上盖。

现在
$$
 \operatorname{Cov}_\mu(U-V,g)
   =\sum_B E_\mu\operatorname{Cov}_\mu(P_B f,g\mid\eta_{B^c}) .
$$
右侧把 $P_B f$ 换成 $f$ 的绝对误差至多
$$
 C\left(\sum_j\|D_jP_{B(j)}f-D_j f\|_2^2\right)^{1/2}
              \|d(g)\|_{\ell^2}
$$
，由各块条件 Poincaré 及 Cauchy。相同理由给出协方差和的绝对收敛。左侧把 $U-V$ 换为 $f$，用 $\operatorname{Var}_\mu(g)\le C\|d(g)\|_{\ell^2}^2$ 与 (4)。平均得到 (1)。
