# 时间零上可平移的单粒子读数

采用[热迹 (1)](second.md)及[实际单粒子带 (3)–(5)](pair-space.md)。$\chi$ 取非负、至多一，其支撑还可任意固定缩小。$d\bar p=d^2p/(2\pi)^2$。取实、径向、非负的面窗 $l$，$\widehat l>0$ 于相应小球，记
$$
        b(p)=\widehat l(p)\sqrt{Z/(2\omega(p))}.
$$
在[整数平移纤维 (1)–(4)](fiber.md)的单磁壳上，规定 $v(p)/b(p)$ 表示单位向量。以下的实际面函数均在固定升温态下取值，$v(p)$ 为上述面窗投影的支撑表示。

## 无限面

存在实、有界、翻号奇的面函数 $V_i=\tau_i V_0$，$i\in\mathbb Z^2$，满足
$$
 \begin{aligned}
       (V_i)_p&=e^{ip\cdot i}\chi(p)\,\Phi_p v(p)/b(p),\\
       V_i&=\sum_{d\ge0} V_{i,d},\qquad
         \operatorname{supp}V_{i,d}\subset i+[-d,d]^2,\qquad
          \sum_{d\ge0}(1+d)^a\|V_{i,d}\|_\infty\le C_a
                                               \quad(a<\infty).
 \end{aligned}
 \tag{1}
$$
第二行的支撑按单位方块。只用 $a\ge0$。先对 $\chi(p)v(p)/b(p)$ 在带支撑直和的上确界范数中作 Fourier 反变换，再把各系数按其方块平移到平面。[主带表示的强正则性](pair-space.md#选择实际最低粒子向量)给任意阶分部积分，支撑跨度另有指数权。把位移和跨度之和落在同一整数层的项合并即得 (1)。所有构造可取实共轭下 $p\leftrightarrow-p$，或将反变换后各项取实部和翻号奇部，实际像不变。

设 $\mathcal U:\ell^2(\mathbb Z^2)\to L^2_0(\pi)$ 把第 $i$ 个基向量送到 $V_i$，$\mathcal P=\mathcal U\mathcal U^*$。则 $\mathcal U$ 为收缩，$\mathcal P$ 在单壳上乘 $\chi^2$，其余取零。因此对全格实际转移 $P_v$，有 $\delta_0>0$，
$$
  \boxed{\quad
    \|(1-\mathcal P)P_v|_{\rm odd}\|\le e^{-(m+\delta_0)v},
    \qquad
     \langle V_i,P_v V_j\rangle
          =\int e^{ip\cdot(j-i)}
                    \chi(p)^2 e^{-v\omega(p)}\,d\bar p .
                    \quad}
 \tag{2}
$$
这是[实际壳上正隙](shell.md)和 Parseval。$\mathcal P$ 不必是投影。

## 有限柱的使用约定

在 $W$ 方柱，方块群为 $\mathbb Z_W^2$。截 (1) 至 $d\le W/100$，在相应支持上用同一份翻号奇、上确界不增的连续有界面柱函数逼近，按所有 $i$ 平移。只需在**全格**先作这种逼近，再用完全相同的微观函数到有限格柱上，得到 $V_i^{W,R}$。固定 $W,L$，先取格距上极限再让每一项的均方误差趋零。也可沿给定原列使逼近精度足够慢地增加，以下所有估计按这个次序。此处无须为有限柱本征态选相。

具体地，对固定 $W,L$ 的有限组区域，在可提升且有固定缓冲的图表里，[共同区域比较 (1)](period.md)使原格和有限柱的局部读数概率有双向有界密度比。故全格 $L^2$ 逼近的误差也控制格柱上的后续同一配对。若缓冲为 $cW$ 且只涉及多项式数目的单位块，两种积分的差还是 $O(e^{-c'W})$ 乘一次绝对矩。全格的联合极限用[两面逼近 (1)](two-plane.md)，在单面只需柱函数的矩收敛。固定截断时所有函数有一致上确界。即使表达式中有随 $L,W$ 变大的常数，也可在固定两者后先送逼近误差至零。以上说明这里的 $\limsup_R$ 同时允许有限个局部核与这些函数的乘积。不能由此假设整张柱面与整张平面等价。

省略上标时，以所处几何为准。定义
$$
 \begin{aligned}
      \mathcal P_W F &=\sum_i V_i\langle V_i,F\rangle,\\
      J_{ij} &=2^{-1/2}(V_i V_j-\langle V_i,V_j\rangle),\\
      \mathcal J_W c&=\sum_{i,j}c_{ij} J_{ij},\qquad
        Q_W=1-\mathcal J_W\mathcal J_W^* .
 \end{aligned}
 \tag{3}
$$
双指标用有序计数测度，对称子空间不再乘二。反对称部分映为零。$\mathcal J_W$ 的目标为非真空偶空间。只凭上确界就有 $\|\mathcal P_W\|\le C W^2$，$\|Q_W\|\le C W^4$。在无限面，相应双粒子映射为[两份面窗 (4)](pair-space.md)在每槽乘 $\chi/b$、整体乘 $1/\sqrt2$ 的版本。由[实际波包约定](match.md)，两槽的交换配对恰好消去这个平方范数中的二分之一。
