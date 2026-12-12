# 按站点势排序的外壁奇投影

Lacia，ising-09。与 04 端[奇投影 (1)–(4)][04]讨论后写出复剂量证明。题定三维最近邻、单位耦合、精确临界、零场、无限体积自由原格。采用本端[三点首根 (2)、(7)](../radius.md)、[整盘条件导数 (1)](disk.md)、05 端[清环估计 (1)][barrier]与[方向 (3)][direction]及各自的上游。允许有号源。以下为候选。

## 结论

源 $u$ 是支于 $B_r(o)$ 的有限实站表，$r\ge1$，$h_i=|u_i|$。记 $L\ge M r$，$M$ 为充分大绝对常数，投影 $\pi$ 是在零场下给定 $P=\partial B_L(o)$ 上图样的条件期望。取整数半径，球按最大范数。令 $g_s^2=G(0,\lfloor s\rfloor e_1)$，
$$
     W_u=\frac{\exp\sigma(u)}{E_0\exp\sigma(u)},\qquad
     Q(h)=\lim_{y\to\infty}E_0[W_h\sigma_y]/G(0,y),\qquad
     D(h)=|h|-Q(h),\qquad |h|=\sum_i h_i .
$$
则
$$
 \boxed{\qquad
 \left\|\pi\left(\frac{W_u-W_{-u}}2-\sigma(u)\right)\right\|_\infty
                  \le C g_L D(h).
 \qquad}                                                           \tag{1}
$$
常数一致于 $L/r$、场强和点数。与 04 端的实轴证明相比，下面还保留了复剂量下的单站导数及按**任意阶**读的源势。

## 单站的复圆盘

对原格任一非负有限表 $w$ 定义
$$
      V_i(w)=\sum_{s\in 2^{\mathbb N_0}}
                         g_s^2\, w(B_s(i))^2,\qquad
                  V(w)=\sup_i V_i(w) .
$$
若 $w$ 支于 $B_r(o)$ 且 $V(w)\le c_0$ 足够小，则任意 $|a_j|\le w_j$ 的复表有
$$
 \boxed{\quad
    \|\partial_{a_i}\pi W_a\|_\infty+
             \|\partial_{a_i}\log(\pi W_a)\|_\infty\le C g_L,
                          \qquad i\in B_r(o).
 \quad}                                                            \tag{2}
$$
取 $v=2w$。按[逐阶估计 (7)](../radius.md#逐阶上盖)，对 $0\le t\le1$ 有
$$
          \Gamma_{iy}(\mathrm i tv)\le C g_{1\vee|i-y|_\infty}^2 .
$$
确实该稿 $D(v)^2\le C V(v)$，两端的局部指数均由 $\exp(C V(v))$ 上盖。这里的 $D(v)$ 专指该稿三点范数。可先在有限自由图上使用全格二点的上包络，令 $c_0$ 充分小使整段严格在首根前。取自由耗尽，另端送远，记 $J(v)=\ell(\sin\sigma(v))/E_0\cos\sigma(v)$，$\ell$ 为定义 $Q$ 所用的远端泛函。得到
$$
       D J(tv)[e_i]\le C,\qquad J(v)\le C |v|,\qquad
                 g_L J(v)\le C \sqrt{c_0}.                         \tag{3}
$$
最后一步用半径 $2r$ 到 $4r$ 的一个二幂。把 $c_0$ 取小。由[清环估计][barrier]，包住 $P$ 的整个 $[3L/4,5L/4]$ 闭环的全正相位小于任意预定小量。用固定数目中心在 $P$ 上、半径 $s\asymp L$ 的盒覆盖 $P$，每枚二倍盒仍在闭环内。因 $i$ 在它们之外，[方向 (3)][direction]给每枚盒的全正相位在 $e_i$ 方向上的导数至多 $C g_L DJ(v)[e_i]$。按[覆盖 (1)][cover]及 (3)，
$$
                         D_{P,i}(v)\le C g_L .
$$
此处需要方向 $e_i$，单有沿 $v$ 自身的径向导数不够。[整盘稿 (1)](disk.md)给 $\pi W_a$ 距一小及其导数上盖，故 (2) 成立。固定 $L,v$ 时所有条件场、方向和图样都是有限站表，所用相位门槛均可留严格余量。

## 去掉高损失站

在原格取 $b_i(h)=D_iQ(h)$。如 04 端[奇投影 (2)–(4)][04]，有小常数 $\epsilon>0$ 使保留 $1-b_i(h)\le\epsilon$ 的各站后所得 $h'$ 满足
$$
       |h-h'|\le C_\epsilon D(h),\qquad
       V(h')\le c_1,\qquad
                  \sum_i h'_i V_i(h')\le C D(h).                   \tag{4}
$$
$c_1>0$ 可先给定再选 $\epsilon$。简述共同前提。$1-b_i(\sqrt t h)$ 非负凹且在零取零，故 $D(h)\ge\frac13\sum h_i(1-b_i(h))$。由[单站弱损失 (3)](../polar/shell.md#一站弱损失)的原格证明，$V(h')$ 足够小时 $1-b_i(h')\asymp V_i(h')$。全格最大势由支撑站最大势乘模型常数上盖，取离目标点最近的支撑站并将非空球放大二倍即可。若保留表的最大势仍超过 $c_1$，则同乘小于一的正数使它刚到 $c_1$，有一枚保留站的损失至少为 $c c_1$，按 GHS 与 $\epsilon$ 的选法矛盾。最后对保留站求和得 (4)。

取 $u'$ 为相应保留的有号源。对任意支于原盒的实场 $a$，
$$
                  \|\partial_{a_i}\pi W_a\|_\infty\le C g_L .
$$
第一因子 $\pi W_a$ 由[任意图样相对混合 (4)][mix]有共同上盖。另一因子为带场单站在给定图样前后的均值差。由 [DSS 实增量比较](../signed.md#无穷格与切线)夹在全正、全负端点间的振幅至多零背景全正壁磁化的两倍，后者按全正臂至多 $C g_L$。同样 $\|\pi\sigma_i\|_\infty\le C g_L$。因此从 (1) 左侧删去高损失站只付 $C g_L D(h)$。

## 势的顺序

将保留站按 $V_i(h')$ 非减排序，平手任意。在已加入的部分后沿第 $i$ 枚从零加入至 $u'_i$，场记为 $a$，当前所有已出现站的 $h'$ 限制记为 $w$。写 $t_i=V_i(h')$。由排序及 (4) 所用的最近站论证，
$$
                    V(w)\le C t_i .
$$
忽略零剂量。取 $T_i=c_2 t_i^{-1/2}$，$c_2>0$ 足够小，事先使 $c_1$ 小到 $T_i\ge2$。对 $|\zeta|\le T_i$，(2) 可用于包络 $T_i w$ 及复场 $\zeta a$。解析函数
$$
                 f_i(\zeta)=\left.\partial_{z_i}
                              \pi W_z\right|_{z=\zeta a}
$$
因此在整盘至多 $C g_L$。$f_i(0)=\pi\sigma_i$，Cauchy 求偶次的二阶以上余项得到
$$
        \left\|\frac{f_i(1)+f_i(-1)}2-f_i(0)\right\|_\infty
                               \le C g_L t_i .                     \tag{5}
$$
正是 (1) 的奇部差在本次加站方向上的导数。积分再求和，只需 $\sum h'_i t_i$，由 (4) 支付。证得 (1)。同理，若开始时 $V(h)\le c_1$，则 (1) 中的奇部可以改成 $\tfrac12[\log(\pi W_u)-\log(\pi W_{-u})]$ 后再减 $\pi\sigma(u)$，用 (2) 次项。对数版本在低势时亦允许 $u$ 复，取零点处为零的分支。

## 每阶的绝对和

给定 $P$ 的图样 $\xi$。以 $F_\xi(z)$ 表 $(\pi W_z)(\xi)$ 或其在零处取零的解析对数。用[鬼点稿 (1)–(2)][wire]的范数 $\mathcal N$，即对图样取上确界范数再加沿有序链的最大总变差。对**任意**非负有限表 $h$ 支于 $B_r(o)$，$m\ge1$ 为整数，记
$$
         B_m(h)=\sum_{|\nu|=m}h^\nu\,
                           \mathcal N([z^\nu]F_\xi(z)).
$$
则
$$
 \boxed{\qquad B_m(h)\ \le\
    \begin{cases}
      C^m g_L\sum_i h_i V_i(h)^{(m-1)/2},&m\text{ 奇},\\
      C^m g_L^2 |h|\sum_i h_i V_i(h)^{(m-2)/2},&m\text{ 偶}.
    \end{cases}\qquad}                                             \tag{6}
$$
取每个多元系数的最坏图样及最坏链后再相加。$m=1,2$ 时零次幂取一。无须 $V(h)$ 小。这里与 04 端[有号三标 (1)][triple]的区别是 (6) 取零场级数，允许任意次数，同时给定一个首根内小量时可再绝对求和。

对非负 $w$ 满足 $V(w)\le c_0$，按前述 (3) 和覆盖有
$$
           \Phi_P(w)\le Cg_L |w|,\qquad D_{P,i}(w)\le Cg_L .
$$
由[全盘稿][full]及[鬼点稿][wire]，把 $\partial_i F$ 系数按 $\mathcal N$ 求和，来源于 $F$ 奇次者在 $w$ 的总量至多 $C g_L$，来源于偶次者则至多 $C g_L^2 |w|$。对数版本也成立。确实 $F=\log(\pi W_z)$ 的导数等于 $\partial_i(\pi W_z)$ 乘 $(\pi W_z)^{-1}$，后者按非恒定部分的几何级数展开。$\mathcal N$ 对乘积次乘，逆的偶部范数有界、奇部至多 $C g_L|w|$。全盘稿与鬼点稿对 $\mathrm i$ 的全局替换不影响系数模。

现在按 $V_i(h)$ 从小到大排列全部站。对每个非恒定单项式以其最后出现的站 $i$ 归组，以 $w_i^*$ 表截至这站的原表。$T_i=c_2 V_i(h)^{-1/2}$ 仍给 $V(T_i w_i^*)\le c_0$，此时不要求 $T_i$ 大于一。对归到 $i$ 的单项式取该站偏导，在 $T_i w_i^*$ 上按上段求和，再乘 $h_i T_i^{1-m}$。因 $\nu_i\ge1$，这是原组总量的上盖。偶数 $m$ 时另有 $|T_i w_i^*|\le T_i|h|$。相加得到 (6)。零质量站不用参与分组。

特别地，$V(h)$ 足够小时，所有次数至少三的奇项以及至少四的偶项都可一次求和。其上盖分别为
$$
         C g_L\sum_i h_i V_i(h),\qquad
         C g_L^2 |h|\sum_i h_i V_i(h).
$$
这是对源多重指标取绝对值的上盖。未在任意强源上断言零场 Taylor 级数收敛。

[04]: ../../20261211-scale-information/gap/odd.md
[triple]: ../../20261211-scale-information/gap/triple.md
[barrier]: ../../20261211-ising-c4-05/zero/barrier.md
[direction]: ../../20261211-ising-c4-05/zero/direction.md
[cover]: ../../20261211-ising-c4-05/zero/cover.md
[mix]: ../../20261211-tangent-uniqueness/fk/mixing.md
[full]: ../rank/full.md
[wire]: ../rank/wire.md
