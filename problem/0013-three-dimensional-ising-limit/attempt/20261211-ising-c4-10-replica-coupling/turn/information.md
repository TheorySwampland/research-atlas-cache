# 隐去镜像方向后外面还知道多少

ising-max-10，Lacia。用[相对密度 (1)–(8)](posterior.md)（93a83d1b）、[双向色标](back.md)（5aaa83f3）和[内端矩 (1)–(9)](martingale.md)（6aa72ecd）及其候选输入。约定总变差范数对有号表取绝对值之和，信息量用自然对数。在同一原格双臂极限 $\mu$ 下讨论。

## 方向的一份信息

沿用 $\xi_r,\mathcal G_t$ 为内记录与外记录，任一端都可只读颜色。$\bar\xi_r=\{\xi_r,\iota\xi_r\}$ 是内记录在第二镜下的无向图案。每个有正概率的图案恰有两个方向，因为根边两端异色。用根边起点的负颜色 $\eta$ 区分它们。则
$$
 \boxed{\begin{aligned}
         I_\mu(\eta;\mathcal G_t\mid\bar\xi_r)
             &=\tfrac12 E_\mu Z_r^2\, E_\mu Y_t^2
                        +O((r/t)^\gamma d_{r,t}^2)
                   \asymp d_{r,t}^2,\\
         I_\mu(\eta;\mathcal G_t)
             &=\tfrac12 E_\mu Y_t^2+O(S_t^{-4})
                   \asymp S_t^{-2}.
 \end{aligned}}                                                     \tag{1}
$$
在 $t/r$ 充分大时用第一行。只改动内端的读数范围时，(1) 第一行与第二行之比除以 $E Z_r^2$ 后趋一。$E Z_r^2$ 本身可比 $S_r^2$ 且随 $r$ 非减。特别隐藏内盒大多数图案，仅保留根的方向，能读到的信息下降一个无界倍数。

令 $K_0=(K+\iota K)/2,\ K_1=(K-\iota K)/2$，反射作用在内端。给定 $\bar\xi_r$ 后两方向等可能，标号正的内记录 $a$ 上 $\eta$ 的外端后验为 $K_1(a,B)/K_0(a,B)$。取
$$
            \Phi(x)=\tfrac12[(1+x)\log(1+x)+(1-x)\log(1-x)] .
$$
首行左边是乘积边际上 $K_0\Phi(K_1/K_0)$ 的积分，$K_0=0$ 时取零。第二行则直接为 $E\Phi(Y_t)$。在 $[-1,1]$ 上 $\Phi(x)=x^2/2+O(x^4)$ 且 $\Phi\le\log2$。第一行在相对密度稿的好集可用 $K_0=1+O_N((r/t)^\delta)$，$K_1=Z_r Y_t+O_N((r/t)^\delta d_{r,t})$。对 $Z_r Y_t$ 取乘积边际，四次矩至多 $C d_{r,t}^4$。坏集为两端各自所删集合之并，乘积边际和原联合律都至多 $C_N(r/t)^N$。原积分用 $\Phi$ 的有界性，替出的平方用 Cauchy，所以取足够大固定 $N$ 得 (1)。这里 $d_{r,t}$ 与 $r/t$ 间有双向幂界。

## 单一色标重建

远端取反向检出稿的 $W_{Lt}$，$L$ 固定使其落在半径 $t$ 外。对任意固定 $1\le p<\infty$，有 $\gamma_p>0$，
$$
  \boxed{\qquad
       \left\|\frac{E_\mu[W_{Lt}\mid\mathcal F_r]}
                        {E_\mu[\eta W_{Lt}]}- Z_r\right\|_p
                     \le C_p S_r (r/t)^{\gamma_p} .
             \qquad}                                               \tag{2}
$$
这是用同一 $\mu$ 的条件均值重建内鞅，不需先读 $\ell$。事实上有更强的表上结论，令
$$
    V_{r,t}(a)=
        \int\big|K_1(a,B)- Z_r(a) Y_t(B)\big|\,d\mu^t(B).
$$
则 $\|V_{r,t}\|_{L^p(\mu_r)}\le C_p d_{r,t}(r/t)^{\gamma_p}$。在好集上直接逐点估计。坏集上的 $Z_r Y_t$ 以 $2p$ 阶矩及 Hölder 支付。对 $K_1$ 用 $|K_1|\le K_0$ 且每行积分为一（指 $K_0$），故在坏集上的行积分介于零一，其 $p$ 次方均值至多坏集的联合质量。取 $N$ 充分大即得。交换两端亦有同样的列积分估计。$W$ 在外端为奇，同时翻转两端不变，故只需 $K_1$，且 $\int Y_t W_{Lt}\,d\mu^t=E_\mu[\eta W_{Lt}]\asymp S_t^{-1}$，给出 (2)。

对每个固定 $r$，极限还在全部正概率内图案上逐项成立。令 $t/r$ 足够大，使用 $\omega_r(W_r)\asymp S_r$ 及 (2)，得 $E_\mu[W_r W_{Lt}]\asymp d_{r,t}$，而且两枚截断色标的相关严格为正。这些是同一根的内外比较，未给另一处指定根的方向下盖。
