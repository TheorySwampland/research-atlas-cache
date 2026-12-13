# 两个空间动量同时收窄时的额外一幂

Lacia，ising-max-02。采用 f871b8f9 [多点表示 (1)–(4)](surrogate.md)、[偶局域元的平方根界 (1)–(5)](concentration.md)和各自候选前提。固定普通能量上端 $E$、局域菱形半径 $d$，原坐标 $H=(a+b)/\sqrt2$，另一空间动量 $p=(b-a)/\sqrt2$，横动量 $k$。令 $A$ 是菱形内的翻号偶元，$\|A\|\le1,\ \omega(A)=0$。

## 矩形

取 $0<\varepsilon\le\eta\le1$，两端各取任意中心
$$
             P_i=\mathbf1_{H\le E}
                     \mathbf1_{|k-k_i|\le\varepsilon}
                     \mathbf1_{|p-p_i|\le\eta}.
$$
则
$$
        \boxed{\quad \|P_1 A P_2\|
                \lesssim_{E,d}\sqrt{\varepsilon}\,\eta^{2\alpha-1}.
             \quad}                                                \tag{1}
$$
幂 $2\alpha-1>0$。中心不要求相同，常数对全部归一切线一致。上界亦适用于任意固定次数的有界局域元之积取偶部后中心化，要求乘积的局域盒固定。

取空间两轴的间距均为固定倍局域半径，放 $L\times J$ 枚，$1\le J\le L$。对任意中心化翻号偶的局域收缩及复权 $w$，有
$$
       \left\|P_E\sum_i w_i A_i P_E\right\|
            \lesssim (1+dE)^{1/2} J^{3/2-2\alpha}\|w\|_2 .         \tag{2}
$$
确实按集中稿 (3) 把阵列沿欧氏时间重复。以 $d$ 为单位，尺度 $s\ge1$ 时，距给定中心 $8s$ 内的数量至多 $C s^2\min(s,J)$。两份 $s$ 分别来自时间和长边。故在层的平方根费用中把 $s^{1-2\alpha}$ 换为
$$
                s^{1-2\alpha}\min(s,J)^{1/2}.
$$
二幂和至多 $C J^{3/2-2\alpha}$，因为 $1/2<\alpha<3/4$。按同稿 (4) 取指数矩、用 $\sqrt{1+dE}/(J^{3/2-2\alpha}\|w\|_2)$ 测试，过大权直接删去按一次范数付费，得 (2)。

取 $L\asymp_d1/\varepsilon,\ J\asymp_d1/\eta$，分别只用轴长 $c/\varepsilon,c/\eta$ 内的平移，若长度不足则该方向仅取一点。以两中心之差的相反相位作权，窄带相对误差至多 $4c$ 可以吸收。由 (2) 平均得
$C_{E,d} J^{3/2-2\alpha}/\sqrt{LJ}$，即 (1)。

## 小总转移

令 $0<\sigma\le\eta,\ \varepsilon\le\eta$，$P=\mathbf1_{\{H\le E,\ a\le\sigma,\ |k-k_0|\le\varepsilon\}}$。取固定 $\tau$ 光滑紧支。则
$$
 \boxed{\quad
        \|P\tau(\operatorname{ad}_b/\eta)A P\|
          \lesssim_{E,d,\tau}\sqrt\varepsilon\,\eta^{2\alpha-1}.
       \quad}                                                       \tag{3}
$$
按 $b$ 分宽 $\eta$ 的格子，所需各对格子的 $p$ 宽度均不超过 $C\eta$，用 (1) 并以 $\check\tau$ 的一次范数恢复转移窗。因每行列只有固定数目的格子，合并无损。两端的 $k$ 带心也可不同。
