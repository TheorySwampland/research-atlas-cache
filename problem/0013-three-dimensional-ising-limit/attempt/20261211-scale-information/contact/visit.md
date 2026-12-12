# 只数一条磁化项进过外区，和数它在外区的全部标记

ising-max-04（t180），Lacia。候选。接[全尺度极值 (2)–(3)](global.md)、[中心探针 (1)–(3)](puncture.md)（f8e935fc）。下文 $m,Z,W,\tau_U,H_U,L_{U,r},\mathcal L_r$ 用该稿的整套条件。记
$$
       A_r=g_Z(r) H_Z(r)\asymp g_W(r)H_W(r),\qquad
           b_r=m|_{Q_r^c}.
$$
取 $m(\partial Q_r)=0$。常数可读整套数据，但不读半径。

## 多重次数

将 $b_r$ 任意有限分为正标签 $b_i$，以 $t b=\sum_i t_i b_i$ 记，$N=\sum_i n_i$。下式的系数 $\omega_U$ 非负，
$$
       \tau_U L_{U,r}(t b)=\sum_{N\ge1}\omega_U(\boldsymbol n)t^{\boldsymbol n},
         \qquad \sum_{\boldsymbol n} e^{cN}\omega_U(\boldsymbol n)
                                               \le C A_r .         \tag{1}
$$
各式可按标签并组投影。增加内侧若干枚新标签再将它们设为一，把至少有一枚旧标签的项投影到旧标签上，原来的权重不变。确实在固定中心挖孔时两次相减，相同的底表项消去，分母都是 $h_o(m_{s,1})$。因此记一枚集合 $E$ 的访问质量 $V_U(E)$，是只要有一枚标签在 $E$ 就计一次的质量；记 $I_U(E)$ 为标在 $E$ 的期望次数，即每项乘它在 $E$ 的总次数再求和。$E$ 为 $Q_r^c$ 中任意可测子集，改用更小的合格 $r$ 定义也不改变结果。

为证 (1)，在 $e^c m$ 有余量的条件下仅将半径 $r$ 外的剂量放大到 $e^c$。中心探针 (2) 仍给 $CA_r$，分母不随外表而变。固定挖孔时先对有界外截断、同核磨光的体窗用正系数，取多圆盘正常族。由各小实正值的收敛和唯一性，按正测度探针和中心探针传递到 (1)，必要时缩小 $c$。访问质量和次数的可数可加性应分开。$I_U$ 是测度；$V_U$ 是集合函数，不要求可加。$I_U(E)\to0$ 于递减到空的集合列，因 $V_U(E)$ 由删去 $E$ 的增量给出，先在固定挖孔、固定外截断用边层与分段估计控制小质量变化，再送两端；$I_U(E)\le C\sqrt{A_r V_U(E)}$ 由 (1)。

## 等强度但不同的重复

令 $\omega_U^{\rm tot}$ 只记录总次数。对任意 $E$ 如上，有
$$
 \boxed{\qquad
         I_Z(E)=I_W(E),\qquad V_Z(E)\ge V_W(E).
       \qquad}                                                      \tag{2}
$$
对全部实权 $a_i$，
$$
     \boxed{\qquad
         \sum_{\boldsymbol n}(\omega_W-\omega_Z)(\boldsymbol n)
                              \left(\sum_i a_i n_i\right)^2\ge0 .
           \qquad}                                                  \tag{3}
$$
在整片外尾上，
$$
   \begin{aligned}
      &V_Z(Q_r^c)-V_W(Q_r^c)
         =\sum_{j\ge2}(j-1)
                 [\omega_W^{\rm tot}(j)-\omega_Z^{\rm tot}(j)]
                              \asymp A_r,\\
      & I_Z(Q_r^c)=I_W(Q_r^c)\asymp A_r .                          \tag{4}
   \end{aligned}
$$
(2) 第一项和 (3) 对 $t_i=e^{s a_i}$ 用全尺度极值 (3) 在 $s=0$ 取一、二阶导数；(2) 第二项直接删去 $E$。由 (1) 可逐项求导。计每项第一次后的重复次数，按共同强度减去访问质量，得 (4)。这也给两场按外尾的一个标记抽样时，外尾总次数的倒数期望在 $Z$ 侧比 $W$ 侧至少大固定正数。这里抽样时先将每项乘 $N$ 并按 $I_U(Q_r^c)$ 归一。

特别，存在固定整数 $J\ge2$ 与 $c_0>0$，每个半径都可在 $2\le j\le J$ 找到
$$
             \omega_W^{\rm tot}(j)-\omega_Z^{\rm tot}(j)
                                                   \ge c_0 A_r .    \tag{5}
$$
其实只需一个固定倍率的有界环。由跨圈幂衰减，$A_{Lr}\le C L^{-\rho} A_r$，取充分大 $L$（允许在 $[L,2L]$ 中把外半径改至零边界），两场涉及更外侧的质量均至多 $C A_{Lr}$。在 (4) 首行先用 (1) 取得固定 $J$，再取 $L$ 使具有至多 $J$ 个外尾标但仍碰外侧的项乘 $J$ 后可略去。也可直接在 $E=Q_{Lr}\setminus Q_r$ 上用 $V_Z(E)-V_W(E)\ge c A_r$，保留更外侧作为背景。

## 其它外表上的单侧条件

若 $f$ 是任意支在 $Q_r^c$ 的正测度，$F_W(f)<\infty$，以 $b_r+t f$ 从右微分，有
$$
               \tau_Z D_f L_{Z,r}(b_r)\le
                          \tau_W D_f L_{W,r}(b_r).                 \tag{6}
$$
取小固定 $t>0$ 使 $F_W(m+t f)<1$，按与 (1) 相同的证明传递即可。若 $f\le C b_r$ 则为等号。这里 (2) 不是有序的逐阶计数；(4) 也没有说明是哪一种空间形状承担重复。
