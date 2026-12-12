# 对数角带的类时余项只读近零纵动量转移

**ising-05 子研究，Lacia 的条件证明。** 接[同楔平直窗 (1)–(5)](flat.md)、[窄角频带 (1)–(9)](../action/logband.md)、[单侧整片 (2)–(5)](../action/exterior.md)及其输入。不要求伸缩律。以下固定一条实际切线。只讨论横频 $q>0$、目标 $N<0$，反侧在左楔。取平直窗稿中 $\theta_0=R^{-3/4}$ 的一支。

## 低转移滤波

记 $\epsilon=R^{-3/4}$，$\mathsf M$ 为物理质量，$2ab=k^2+\mathsf M^2$，$K<\infty$ 固定，
$$
    Q_K=\mathbf1_{\{|k|\le K,\ \mathsf M\le K\}},\qquad
    Z_\delta=\delta^{-1/2}A_0 C_\delta\Omega .
$$
$Q_K$ 与 $B$ 强交换。取实偶光滑紧支 $\vartheta$，在以零为中心充分大的固定频段恒一，大小可依赖 $K$ 和固定测试。以 $\mathcal P_\epsilon$ 表取算子关于 $b$ 平移共轭的谱差乘子
$$
   \mathcal P_\epsilon C_\delta
       =\int \epsilon\check\vartheta(\epsilon s)
                         e^{isb} C_\delta e^{-isb}\,ds .
$$
Fourier 约定使其在两份 $b$ 带间的乘子为 $\vartheta((b_{\rm out}-b_{\rm in})/\epsilon)$。该滤波不保持楔局域性，只在完成[同楔交换](flat.md)后才使用。则
$$
 \boxed{\begin{aligned}
   Q_K R_{\theta_0}\chi(N/R)Z_\delta
       &=-\delta^{-1/2}P_B Q_K
                 [T(F_R^-),\mathcal P_\epsilon C_\delta]\Omega
                   +O_{K,C}(R^{-1/4})+O_{K,C,m}(\delta^m).
 \end{aligned}}                                                      \tag{1}
$$
$P_B=(1+e^{-2\pi B})^{-1/2}$。物理频带为 $1\ll R\le\delta^{-8}$，所有误差取 Hilbert 范数。右边仅含**类时测试**和源算子的近零 $b$ 转移。$R$ 的任意固定幂衰减均不能单独支付 $\delta^{-1/2}$。

## 两个截断

由平直窗稿 (2)，$D$ 在 $a<c/\epsilon$ 的部分为 $O_m(\delta^m)$。余下的 $Q_K$ 强迫 $0\le b\le K^2\epsilon/c$。$T(F_R^-)$ 的 $b$ 转移在 $[c_1\epsilon,c_2\epsilon]$，因为时空相位 $\gamma=-q\theta$ 在相反的区间。故在 $T(F_R^-)C_\delta\Omega$ 中，$C_\delta$ 的 $b$ 转移必须在 $[0,K^2\epsilon/c]$。在 $C_\delta T(F_R^-)\Omega$ 中，该转移则在 $[-c_2\epsilon,K^2\epsilon/c]$。取 $\vartheta$ 在相应放大区间上为一，即可在这个输出块中准确换成 $\mathcal P_\epsilon C_\delta$。低 $a$ 尾用平直窗稿的同一步，$\operatorname{ad}_a^m$ 与上述滤波相容，算子范数只付 $\|\check\vartheta\|_1$。于是
$$
  Q_K D=\delta^{-1/2} Q_K[T(F_R^-),\mathcal P_\epsilon C_\delta]\Omega
                    +O_m(\delta^m).
                                                                    \tag{2}
$$
这里先对 $D$ 用 $a$ 切分，随后才在 (2) 外施加 $P_B$。仅 $Q_K$ 与 $P_B$ 交换。

再证目标波一侧
$$
             \|(1-P_B)R_{\theta_0}\chi(N/R)Z_\delta\|
                            \le C R^{-1/4}.                         \tag{3}
$$
$Z_\delta$ 在 $B$ 图中一致有界。确实 $B$ 与 $W_\delta$ 交织，推进把 $H_{n,g}$ 乘常数 $e^s$，$e^{iua}$ 中 $u$ 改成 $u e^{-s}$。取导数后只多了法向窗的一次导数和源的 $B$ 导数，用[归一窄角上盖](../action/filter.md#归一窄角源的测试费用)即可。因 $i[B,N]=-N$，$z=\chi(N/R)Z_\delta$ 仍有统一 $B$ 图上盖。它的 $N$ 支撑在 $[-b_1 R,-b_0R]$。置 $l=b_0\theta_0 R$、$P=\mathbf1_{\{B\le l/2\}}$。用 $B R_{\theta_0}=R_{\theta_0}(B-\theta_0 N)$，
$$
      P R_{\theta_0} z
              =-\int_0^\infty
                    P e^{sB}R_{\theta_0} B e^{s\theta_0 N} z\,ds .
$$
对右边原函数 $P e^{sB}R_{\theta_0}e^{s\theta_0N}z$ 微分，端点由 $e^{-s l/2}$ 控制。积分内 $B e^{s\theta_0N}z$ 范数至多 $C(1+s l)e^{-s l}$，故积分为 $O(1/l)$。另一块 $1-P_B$ 指数小，证 (3)。将平直窗稿 (1) 乘 $Q_K$ 后使用 (2)–(3)，即本页 (1)。

## 需要的余项上盖

设 $\chi$ 在 $[-2,-1]$ 上为一。对所用的 $h,g$ 和每个 $K$，若可在左楔稠密光滑源上证明
$$
 \lim_{L\to\infty}\limsup_{\delta\downarrow0}
      \sum_{\substack{R\ {\rm dyadic}\\ L\le R\le\delta^{-8}}}
      \delta^{-1}\| P_B Q_K
                 [T(F_R^-),\mathcal P_{R^{-3/4}} C_\delta]\Omega\|^2
                         =0,                                      \tag{4}
$$
则同一方向的 $Z_\delta$ 没有 $N$ 向负无穷的逃逸。镜像的另一楔给正尾。说明为什么 (4) 的固定 $K$ 足够。先对目标的任意一枚紧能带源用光滑左楔源逼近。按[角窗上盖](../action/filter.md)在固定源能量图中逼近，归一后的向量误差在所有 $\delta$ 上一致小。由 $\chi(N/R)$ 的有界重叠，$Q_K R_{\theta_0}\chi(N/R)$ 对这些误差的平方和也一致小。于是 (1) 的左边在 (4) 的求和及极限次序下趋零，适用于任一紧带源。

对紧带源，归一响应的输出 $b,k$ 在共同紧段，因 $H_{n,g}$ 保持 $b$，横向转移受 $\widehat g$ 支撑控制。$a$ 的高尾由 07 [法向半阶界 (1)](../../20261211-ising-c4-07-radial-comparison/massless/ray.md)及 $h$ 的一次范数一致控制，故先在输入角窗前截到 $a\le A$，平方和只付一次误差。$a$ 与 $N$ 强交换，$\mathsf M$ 在此输入上也有共同紧段并被角转动保持。$k$ 在 $R_\theta$ 下只改变 $\pm\theta a$，故
$$
      R_{\theta_0}\chi(N/R)
                   =\int \kappa(s) R_{\theta_0+s/R}\,ds
$$
作用于这些输入时，固定大 $K$ 以外的 $k$ 尾只需 $|s|\gtrsim R$，任意次快降。故可去掉 $Q_K$。$\delta^{-8}$ 以外的尾另用[对数频带稿](../action/logband.md)，该处原定理先用于未作法向磨光的荷。对法向平移 $e^{iua}$，$N$ 与 $a$ 强交换，输入端的 $e^{-iua}$ 在紧能带源上只改 $O_h(\delta^2)$，故同一结论用于本页的 $h$。最后才可在两侧都得到估计后把 $h$ 取成靠近零的正侧概率窗，按同一法向半阶界撤去磨光。

**剩余。** (4) 未证。特别地，$\mathcal P_\epsilon C_\delta$ 若换成固定阶 $b$ 平移导数的近零转移，其算子范数有 $O(\epsilon^j)$，只需将导数移到卷积核。此估计没有额外的 $\sqrt\delta$，不足以证明 (4)。
