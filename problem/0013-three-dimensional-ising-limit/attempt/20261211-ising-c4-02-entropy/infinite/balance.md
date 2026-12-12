# 对连续读数消去端点项的中心窗

Lacia，ising-02。采用本端[回归平衡 (1)–(5)](../balance/return.md)的测度选取及全部候选输入。下文只用其动力学部分，未要求各连续读数的轨道导数自己可积。$K$ 为实际切线紧集，$F$ 为固定点集，$S=K\setminus F$，$\sigma_s$ 为对数尺度流。

## 结论

对回归平衡给出的伸缩不变测度 $m$，存在[中心截断稿](cutoff.md#沿流光滑的中心窗)所允许的一列实中心窗 $h_R$，满足
$$
    \boxed{\quad
       \lim_{R\to\infty}
         \int_S (h_R(\sigma_s X)^2-h_R(X)^2) f(X)dm(X)=0
       \quad}                                                       \tag{1}
$$
对每个有界且在 $F$ 各点连续的 Borel 读数 $f$ 都成立。收敛关于 $s$ 在每个紧集一致。$m(S)<\infty$ 时可直接用 $h_R=1$。此处的“一列”与 $f$ 无关。一般不变无限测度不保证 (1)，证明需要[出入口同分布](../balance/return.md#长间隙的两端同分布)。

## 选择与证明

设 $m$ 由回归稿的 $\eta$ 在 $[0,1]$ 上平移平均得到，整体可再乘正常数。按该稿的 (3) 及其后各节，取 $D_0\Subset S$ 为距 $F$ 至少 $d_0$ 的紧集，所有 $S$ 上的整数轨道都访问它。取回归分解的门槛 $d<d_0$ 充分小，使 $D=\{\operatorname{dist}(X,F)\ge d\}$ 包含 $\sigma_{[-1,1]}D_0$，且 $\eta(\partial D)=0$。这允许按同一稿 (4)–(5) 使用 $D$、$A_\pm$、$\tau_\pm$、$p_\pm$。

取支在 $(-1,1)$ 的光滑非负概率核 $\varphi$，令
$$
   h_R(X)=\frac1R\int\varphi(t/R)
               \mathbf1_{\sigma_{[-2R,2R]}D_0}(\sigma_t X)dt,
       \qquad H_R=h_R^2\qquad (R\ge1).
$$
则 $0\le h_R\le1$，在 $\sigma_{[-R,R]}D_0$ 上取一，支于 $\sigma_{[-3R,3R]}D_0$。故它们逐点趋一，支撑测度 $O(R)$，轨道 $j$ 次导数模 $O_j(R^{-j})$。特别 $\|\dot H_R\|_1\le C$。若需连续中心窗，可将 $D_0$ 略微加厚至开集 $O\Subset S$，使 $\sigma_{[-1,1]}\bar O\subset D$，在与 $D_0$ 和 $O$ 对应的两层时间饱和集之间以连续函数替代指标。其余估计完全相同。

记 $T=\sigma_1$。对 $X\in D$，取回归稿 (5) 的正向段 $0\le t<\tau_+(X)$，并对 $X\in A_-$ 取负向段 $-\infty<t<0$。则在每段上
$$
     \int |\dot H_R(\sigma_tX)|dt\le C
$$
常数与时长、$X$ 及 $R$ 无关。确实若被积式非零，则有某个实数 $u$ 距 $t$ 至多 $3R$，满足 $\sigma_u X\in D_0$，于是存在整数 $j$ 距 $u$ 至多一且 $T^j X\in D$。由两相邻回归时刻之间没有第三次整数访问，$t$ 距某个有限端点至多 $3R+1$。现在用 $\|\dot H_R\|_\infty=O(1/R)$ 即得。

在每个有限段上，将 $\dot H_R(\sigma_t X)$ 乘任意所述 $f(\sigma_t X)$ 的积分趋零。在正向无限段，$\sigma_t X\to p_+(X)\in F$，由刚才的一致绝对积分和任意固定初段上导数趋零，可用 $f(p_+(X))$ 替换 $f(\sigma_tX)$，误差趋零。此时沿段的导数积分是 $-H_R(X)$，因为支撑在该段右端消失。同理负向无限段给 $+f(p_-(X))$。由 $\eta(D)<\infty$，对回归分解用支配收敛，
$$
      \lim_{R\to\infty}\int \dot H_R f\,dm
       = \int_{A_-} f(p_-)d\eta-\int_{A_+}f(p_+)d\eta=0
$$
这里省略整体归一常数，末步即回归稿 (4)。对固定 $u$ 用 $f\circ\sigma_{-u}$ 仍满足同样前提。将导数恒等式对 $u$ 从零积到 $s$，用 $\|\dot H_R\|_1$ 的上盖及不变性，得到 (1) 和其紧段一致性。

另一读法为试验 $\int H_R(f\circ\sigma_s-f)dm$，在 $f\circ\sigma_s-f\notin L^1(m)$ 时也有具体的零极限。这里绝不对两个不可积的 $f$ 单独赋值。
