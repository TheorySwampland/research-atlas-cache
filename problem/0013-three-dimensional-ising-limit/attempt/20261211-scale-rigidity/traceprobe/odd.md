# 质量奇次项是有限宽下剩余的障碍

固定[时间轴与角矩 (1)–(8)](turn.md)的实际切线，保留 $K(r)=r^{-2d}$ 和该稿 (1)。用 02 [全角 Hankel (3)][all]在静止自旋零的单磁分量上的必要条件。记 $m>0$ 为质量，$\mu=m/E$，$\omega=\mathbf p/E$，$a=2d$。这里始终只投影到单磁，未把整个静止自旋零空间当作单磁。

## 奇偶分解

取 $v\in\mathcal B_\lambda$。则[角矩稿 (7)](turn.md)中的每个系数恰有如下形式
$$
  \boxed{\qquad
      A_k(\omega)=B_k(\omega)+\mu C_{k-1}(\omega),\qquad
         \deg B_k\le k,\qquad \deg C_{k-1}\le k-1 .
        \qquad}                                                     \tag{1}
$$
两项都是用 $\omega_1,\omega_2$ 的多项式，第二项另乘 $\mu$，$C_{-1}=0$。分解唯一。由[角矩稿 (8)](turn.md)，
$$
      \mathbf1_{E>R}\mathsf I\Pi_\sigma v=0
       \quad\Longleftrightarrow\quad
                    C_{k-1}=0\quad(k\ge1).                         \tag{2}
$$
这里质量奇偶是关于零点处**解析展开**的称呼，物理谱只用 $m>0$。

### 两种展开的交

按普通空间转动取 $j$ 次 Fourier 系数，$l=|j|$，记
$$
       \Pi_\sigma v(E,\omega)=\sum_j f_j(m,E)e^{ij\phi},
                  \qquad
       A_k(\omega)=\sum_j a_{k,j}(\mu)e^{ij\phi},
$$
$\phi$ 为 $\omega$ 的极角。由 02 [全角 Hankel (3)][all]的静止自旋零情形，几乎每条质量上，
$$
       f_j(m,E)=(E^2-m^2)^{l/2}\,F_j(m,E),
$$
其中 $F_j$ 在 $E$ 上整。对 $0<m<1$ 有
$$
    \sup_{|E|\le 2}|F_j(m,E)|
                  \le C_{\lambda,l}\|f_j(m,\cdot)\|_{L^2(m,\infty)}
                  =:D_j(m).                                       \tag{3}
$$
确实该稿在两根角差均为 $l$ 时，最高项为 $r^l F_j(m,m+r)$，是阶 $2l$ 的 Hankel 带函数，范数至多 $\|f_j(m,\cdot)\|_2$。逆核除以 $r^l$ 后在 $|r|\le3$、$h\in[0,\lambda]$ 上有界，由 Bessel 幂级数即可。此处只取角投影后读该必要条件，不需假设投影和内部长度对易。

取任意紧区间 $I\subset(1,\infty)$，令 $E=mt$，$t\in I$。由[角矩稿 (7)](turn.md)，几乎每个充分小的 $m$ 上有 $L^2(I,dt)$ 中的等式
$$
       m^l(t^2-1)^{l/2} F_j(m,mt)
               =\sum_{k\ge0}m^k t^k a_{k,j}(1/t) .                  \tag{4}
$$
换元可先在 $m$ 离零的紧段作。右边级数由 (7) 在 $m$ 的复紧集上一致绝对收敛于该二次空间，因为 $\mu$ 的密度是 $(a-1)\mu^{a-2}$。故足以在实参上按 Fubini 识别。

由单磁范数，$\int_0^1 D_j(m)^2 m^{a-2}dm<\infty$，故能沿良好列 $m\downarrow0$ 使 $m D_j(m)\to0$。对每个 $k$ 令
$$
       V_k=(t^2-1)^{l/2}
                       \{\text{次数至多 }k-l\text{ 的多项式}\}
                       \subset L^2(I),
$$
负次数时为零。把 (4) 左边的 $F_j$ 按 $E$ 展到 $k-l$ 阶，乘上前因子后到 $V_k$ 的距离至多 $C_{I,k,l} m^{k+1}D_j(m)$，这是 (3) 的 Cauchy 余项；若 $k<l$ 则直接估整项。由 $V_{k-1}\subset V_k$，对右边逐阶归纳，除以 $m^k$，沿该列取极限得 $t^k a_{k,j}(1/t)\in V_k$。因此
$$
       a_{k,j}(\mu)=(1-\mu^2)^{l/2}p_{k,j}(\mu),\qquad
                                 \deg p_{k,j}\le k-l .              \tag{5}
$$
在 $I$ 穷尽正段后多项式由重叠识别。特别 $|j|>k$ 的项全零。把 $(1-\mu^2)^{l/2}e^{ij\phi}$ 改写成 $(\omega_1\pm i\omega_2)^l$，再以 $\mu^2=1-|\omega|^2$ 消去所有偶次，得 (1)。若多项式等于 $\mu$ 乘另一非零多项式，两边平方后在单位圆的消失重数奇偶不同，故分解唯一。

## 只检查普通角零

对所有 $v\in\mathcal B_{\lambda'}$ 的时间轴已有 (1) 的上游假设，即[角矩稿 (1)](turn.md)。对其中每个更小门槛的普通角零向量，在 (5) 只读 $j=0$。若这些多项式在每一阶都是 $\mu$ 的偶函数，便有
$$
        \boxed{\qquad
        \mathbf1_{E>R}\mathsf I\Pi_\sigma P_{\lambda}=0
                                      \quad(0<\lambda<\lambda').
             \qquad}                                                \tag{6}
$$
为证这点，取任意 $v\in\mathcal B_\lambda$，允许一次足够小的实 Lorentz 变换 $g$。因门槛留量，可用 (1) 于 $U(g)v$，再取普通角零。同阶齐次部分写在原变量中为
$$
          \mathcal B_k(E,\mathbf p)+m\,\mathcal C_{k-1}(E,\mathbf p)
$$
其中 $\mathcal B_k,\mathcal C_{k-1}$ 为将 $B_k,C_{k-1}$ 齐次化所得。这两部分分别按标量变换，因 $m$ 不变。沿每个固定 $g$ 比较幂级数合法，正能方向换元对 $\omega$ 是球盘的光滑分式变换，能量只乘一枚有正上下界的光滑因子，角密度比也有界。用 (7) 的绝对收敛后可逐项取普通角零。由奇偶分解唯一性，$\mathcal C_{k-1}(g^{-1}p)$ 在固定 $E$ 和 $|\mathbf p|$ 的圆平均恒零。使 $|\mathbf p|\downarrow0$，就有 $\mathcal C_{k-1}(g^{-1}e_0)=0$。让 $g$ 变动，齐次性给该多项式在一个实开锥上消失，遂恒零。由 (2) 得 (6)。

## 原模型的条件

固定任意实际切线 $X$。以下两项合起来在全部实际切线上成立，等价于完整 C。

1. 在该切线的换元轨道上有共同的有限 $A$，使对每枚换元后的场 $Y$ 都有 $(1-E_A^{S_Y})\Pi_t P_1=0$。也可改为在每枚 $Y$ 上用一枚真实门槛三的缩盘弱极限替代 $P_1$。
2. 对原切线所有共同有限谱带内的普通角零向量，单磁投影的 (5) 在每阶 $k$ 都只有 $\mu$ 的偶次。

确实第一项由[任意有限谱宽](width.md)给出二点幂，换元后对原场的门槛 $\lambda'$ 即得输出宽 $A\lambda'$。真实门槛三的版本用[角矩稿](turn.md)所述 12 小盘下盖。于是第二项有定义，(6) 在 $\lambda'=2\lambda$ 给出完整单磁的上界 $2A\lambda$，由[类时相位 (1)–(7)](phase.md)及其所引 02、07 的上游便得完整 C。反向由[固定情形 (4)](inversion.md)给第一项，真实小盘版用同稿 (1) 的等号，第二项由[角矩稿 (8)](turn.md)与 (1) 的唯一分解得到。

这里的两项仍待实际模型证明。第一项即使成立也只使各个反演角矩在大能量区成为有限个幂，第二项才消去这些幂。

[all]: ../../20261211-ising-c4-02-entropy/front/hankel.md
