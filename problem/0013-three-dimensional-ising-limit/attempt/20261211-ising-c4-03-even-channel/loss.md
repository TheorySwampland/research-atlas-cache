# 迹列的逐频损失与无穷远导数

ising-03，Lacia。2026-12-12 UTC。采用[整锥等号排除 (1)](cone.md)列出的条件，或 07 的[同时结论](../20261211-ising-c4-07-radial-comparison/global/equal.md)及[有限不变窗](../20261211-ising-c4-07-radial-comparison/orbit/descendant.md#无穷不变测度下的等号)。允许伸缩不变测度总量无穷，单位距离迹二点积分须在 $(0,\infty)$。采用 07 [截锥损失 (1)、(11)](../20261211-ising-c4-07-radial-comparison/orbit/deficit.md)与[中心 (1)](../20261211-ising-c4-07-radial-comparison/orbit/center.md)，记 $J_\ell^*J_\ell=A_* I$。这里的损失除过 $A_*$。下列候选推论的第一式只需单列截锥，不需要无穷直积分下未加权的双迹分裂。

## 结论

令 $u(s)$ 为 07 中心稿的迹列长度传递，
$$
 m(z)=A_*^{-1/2} u(1/2-iz),\quad
 D(t)=1-\|m(t+i)\|^2,\qquad
 F(z)=(z^2+9/4)\langle m(\bar z+i),m(z+i)\rangle .
$$
则
$$
  \boxed{\quad\lim_{t\to+\infty} tD(t)=128K_*\in(0,\infty].\quad}   \tag{1}
$$
特别，在 C 失败给出的反证测度上，哪怕沿一列正频率有 $D(t_j)=o(1/t_j)$ 也不可能。这里是每份指定测度各自的下盖，没有测度间的一致正数。$K_*<\infty$ 时，另有
$$
 \boxed{\quad
       t-\sqrt{F(t)}\ \nearrow\ 64K_*,
    \qquad
       z-\sqrt{F(z)}\longrightarrow 64K_*
       \quad(\Re z\to+\infty,\ |\Im z|\le1-\epsilon).
       \quad}                                                       \tag{2}
$$
复平方根只需在所给闭内带的充分右方取实轴为正的分支。正阶导数在同一极限下趋于零，沿充分靠右的实轴绝对可积。

## 单列证明

[磁乘子稿 (3)–(4)](support/parabola.md)用的型递推在这里由中心稿 (1) 给出，只需令 $\nu=3/2$。上半平面解析收缩性来自参考三半阶的支撑与归一等距，容许零长度分量。由该稿条带抛物线及正实部证明，以 $p=\pi/2$，有
$$
       \frac{\cosh(p\sqrt{F(z)})}{\cosh(p z)}
          =\int_{[0,1]}\frac{d\tau(u)}{1+u\sinh^2(p z)}
          =:R(z),\qquad |\Im z|<1
$$
及有限正测度 $\tau$。此处没有代 $z=i\nu$，该点已在条带外。$\lim_{t\to\infty}tD(t)=-4\log\tau(\{0\})/\pi$ 仍由实半轴上的单调极限得到，包含无穷值。按 [07 (11) 末段的 Mellin 极限](../20261211-ising-c4-07-radial-comparison/orbit/deficit.md#整锥模期望给出虚部的极限)，
$$
 \lim_{T\to\infty}\frac{T^{-5/2}}{\Gamma(5/2)}
        \int_0^\infty \xi^{5/2}e^{-\xi/T}D(\xi)\,d\xi=128K_* .
$$
换元 $\xi=T v$ 后积分是 $\xi D(\xi)$ 的 Gamma 概率平均。普通极限有限时该函数有界，极限无穷时用 Fatou。故得 (1)。严格正性在此处才用等号排除。[角能量稿 (5)](support/strip.md#一族半条带正性)中的实轴 Lipschitz 证明同样不用 $i\nu$，故 $t-\sqrt{F(t)}$ 非减。

## 闭内带

若 $a=\tau(\{0\})>0$，固定 $\epsilon>0$，$\Re z=t$ 充分大时
$$
   |1+u\sinh^2(p z)|\gtrsim_\epsilon 1+u e^{2pt}.
$$
这是因为首指数项的辐角离 $\pm\pi$ 有统一余量，余项可吸收。故 $R(z)\to a$ 一致。又对 $n\ge1$，
$$
         |R^{(n)}(z)|\le C_{n,\epsilon}
                   \int_{[0,1]}\frac{u e^{2pt}}{(1+u e^{2pt})^2}\,d\tau(u)
$$
由分母求导得到。右边对 $t$ 可积，由正测度换序。令 $B(z)=R(z)\cosh(pz)$，在右端用收敛幂级数取 $(1-B^{-2})^{1/2}$ 的近一支。由实轴恒等与解析延拓，
$$
  \sqrt{F(z)}=z+p^{-1}\log R(z)
       +p^{-1}\log\left((1+e^{-2pz})
                      \frac{1+\sqrt{1-B(z)^{-2}}}{2}\right) .
$$
各对数在此处均取实轴为实的分支。最后一项连同各阶导数在较小内带为 $O_\epsilon(e^{-2pt})$。$R$ 远离零，其各阶正阶导数有统一上盖、绝对可积且趋于零。由 (1)，$-p^{-1}\log a=64K_*$，即得 (2)。这些估计未取到 $\Im z=1$ 的联络边值。
