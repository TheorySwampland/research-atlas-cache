# 原格逐站加白噪声后的界面互信息

记 $\chi_R=\sum_{|z|_\infty\le R}G(z)$，$q(r)=G(\lfloor r\rfloor e_1)$，$J_R=\chi_R^2/R^3$，$w_R=\sum_{|z|_\infty\le R}G(z)^2/J_R$。在精确临界零场无限自由态上，每个格点可读取
$$
                 Y_x(s)=\sqrt s\,\sigma_x+Z_x
$$
一次，$Z_x$ 为独立标准高斯，$0\le s\le a=C_0/\chi_R$，各站的强度可以不同。可有未读站点。相同地点的不同强度用高斯通道降噪比作比较；文中的两组读取站点不相交。

设 $A$ 为边长 $N=\lfloor LR\rfloor$ 的立方，$R\ge1,L\ge2$。$B$ 可以是其外的**全部无限格点**。采用[全尺度估计][scale]有
$$
 I(Y_A;Y_B)\le C L^2 [1+\log(1+\log L)].                            \tag{1}
$$
若采用[平方泡相对幂上界][upper]，则还可把方括号换成 $C(1+\log(1+w_R))$；特别在 $w_R$ 有界的所有尺度上有面积阶的统一上盖。此前[区域间的二点平方和上界][old]单独应用于临界远距离时会有体积阶以上的费用。

## 两区域信噪比的连续插值

先取有限站集 $A,B$，允许预先另读完一批格点的独立高斯报告 $U$，包括使用独立仪器重复观测已有站点。$A$ 内统一精度 $s$，$B$ 内统一精度 $t$。记录全部观测后的条件协方差记为 $C_{s,t}(x,y)$，$\overline C_{s,t}=E C_{s,t}$。由[高斯后验公式 (2)](density.md)及高斯信道互信息的一阶导数，
$$
 I(Y_A(a);Y_B(b)\mid U)
  =\frac12\int_0^a\!\!\int_0^b
       \sum_{x\in A,\ y\in B}E C_{s,t}(x,y)^2\,dt\,ds.               \tag{2}
$$
具体地，给定 $\sigma,U$ 两组新报告独立。其条件互信息等于它们分别对 $\sigma$ 提供的信息之和减去联合提供的信息，只有最后一项有混合导数。两区域各自精度为零时左边为零。后验仍是任意实场下的铁磁态，故
$$
 0\le C_{s,t}(x,y)\le G(x-y),\qquad
 \sum_{x\in A',\, y\in B'} \overline C_{s,t}(x,y)
               \le \sqrt{|A'||B'|/(st)}                              \tag{3}
$$
适用于任意 $A'\subseteq A,\ B'\subseteq B$。后一句对两组自旋和的条件协方差用 Cauchy–Schwarz，再以各自的报告和除以信号系数作估计量。因而若两组站间隔至少 $d\ge1$，
$$
 I(Y_A(a);Y_B(b)\mid U)
             \le 2q(d)\sqrt{ab\,|A||B|}.                             \tag{4}
$$
当 $U$ 为空时，各组任意删去站点、减弱精度只会降低互信息。

## 从一条近邻层到全部外部

为证 (1)，数据处理允许整块内部和外部都读到同一个 $a$。外部可由有限盒穷尽。固定 $s,t>0$ 时，条件均值的鞅收敛及 $E C^2\le G\,\overline C$ 可用于每一对站。对无限组的 (2)，先将积分截断为有限外部。有限外部公式中的混合导数核随集合变化，为避免无穷尾积分交换问题，以下先说明两种可以传递的界。

第一种是按距离壳和 (3) 求和。距离 $d=|x-y|_\infty<R$ 时使用 $E C_{s,t}^2\le G^2$。固定位移下的过界起点至多 $C N^2d$。由 $\chi_r/\chi_R\le C(r/R)^{1+\eta}$，有
$$
    \sum_{0<|z|_\infty<R}|z|_\infty G(z)^2
       \le C R J_R\sum_{j\ge0} 2^{-2\eta j}\le C' R J_R .
$$
乘 $N^2 a^2$ 即给 $O(L^2)$。对 $r\le d<2r$、$R\le r\le N$ 的二幂距离壳，两侧参与点数均至多 $C N^2 r$，用 (3) 及 $q(r)r\lesssim q(R)R$，每壳积分前至多
$$
          C N^2 r q(r)/\sqrt{st}\le C N^2 R q(R)/\sqrt{st}.           \tag{5}
$$
对 $r>N$，两侧分别至多 $N^3$ 和 $C r^3$ 个候选点，直接 (3) 得 $C N^{3/2}r^{3/2}q(r)/\sqrt{st}$，在 $q(r)$ 衰减不足 $r^{-3/2}$ 时不宜对此求和。

第二种是全格等精度的积分。这里先证明对无限外部的求和公式，再用它和 (5) 共同处理全部距离壳。

对 $A$ 内固定强度 $s>0$，其外全部 $a$，记后验均值 $\hat\sigma$。按 (2) 首次微分而不再微分外部，有
$$
 I(Y_A(a);Y_{A^c}(a))
   =\frac12\int_0^a\sum_{x\in A}
       [E \hat\sigma_x^2 - E\hat\sigma_{x,A}^2]\,ds .                \tag{6}
$$
这里第二个条件均值只用内部精度 $s$ 的资料。有限 $A$ 给有界被积函数，故无穷外部可直接用有界收敛。若对外部统一强度 $t$ 的预测可在 $0$ 处连续，则从 $t=0$ 再积分得到 (2) 的无穷版。对该连续性用临界自由态的尾平凡性：先免费揭出某个大盒以外的全部自旋，固定盒内额外强度趋零。这样给上极限，外部自旋所增的预测随盒扩大而消失，因为给定内部有限高斯报告后，自旋律等价于原律，尾仍平凡。可对每份固定报告先作反向鞅收敛，再取平均。

进一步，在每个 $t$ 的正紧区间上，外部导数求和也可以控制空间尾。对所有格点都给同一个 $\zeta>0$ 的观测，$\overline C^\infty_\zeta$ 平移不变，且
$$
             \sum_z \overline C^\infty_\zeta(0,z)\le1/\zeta .        \tag{7}
$$
事实上给定全部报告后，一个大盒的自旋和的平均条件方差至多体积除以 $\zeta$，以 (3) 同一估计量即可。除体积送盒长趋无穷，用非负性及 Fatou。条件协方差的**平均**按每个精度逐项非增，因为导数是两个非负条件协方差乘积的负平均。因而在正 $s,t$ 的无限报告下，$\overline C_{s,t}\le\overline C^\infty_{\min(s,t)}$。为将 (7) 用到无限报告的导数，下一段用分批加精度的方式证明，避免把有限外盒的行和直接换成 (7)。

固定 $s$，取 $0<t_1<t_2\le a$。从已有的全部 $t_1$ 外部报告开始，在有限外部集 $F$ 内加到 $t_2$，用 (2) 的单次微分公式积分 $t$。先将已有报告的区域增至全格，$F$ 固定，用有界收敛。此时每个被积项由
$G(x-y)\overline C^\infty_{\min(s,t_1)}(x-y)$
上盖，它可和。再把 $F$ 增至全部外部，条件均值的均方收敛和有界性给逐项收敛，支配收敛使全和及 $t$ 积分通过。最后 $t_1\downarrow0$ 用 (6) 后的连续性及单调收敛。故 (2) 在 $A$ 有限、$B=A^c$ 时成立，且 (7) 可以合法用于其被积函数。


## 计算面积费用

令 $u=\min(s,t)$，$v=\max(s,t)$。对 $R\le d\le 2N$，固定过界位移，先用 (7) 及 $dq(d)\le C R q(R)$，再与 (5) 逐壳相加的上盖取小，合计为
$$
 C N^2 R q(R)\,
           \min\left\{\frac{1+\log L}{\sqrt{uv}},\frac1u\right\}.
$$
对 $A\ge1$，
$$
       \int_0^v\min\{A/\sqrt{uv},\,1/u\}\,du=2+2\log A.
$$
在 $0<v<a$ 上积分并乘 $N^2 R q(R)$ 给 (1) 的中间距离项。若使用[平方泡上界][upper]给出的
$B_r/B_R\le C(r/R)^{1-2\eta_0}$，则 $r q(r)\le C R q(R)\sqrt{w_R}(R/r)^{\eta_0}$，因为 $r^3q(r)^2\lesssim B_r$。对 (5) 逐壳取小再加，可把 $1+\log L$ 改为 $C[1+\log(1+w_R)]$，因此 (1) 的改进甚至可取双重对数。

在更远的 $r\le d<2r$ 壳，写 $z=r/N\ge1$。(3) 的两个体积可取 $N^3,Cr^3$，而 (7) 用起点数至多 $N^3$；除去公共因子 $CN^2 Rq(R)$，得到
$$
 \min\left\{\frac{z^{1/2}}{\sqrt{uv}},\frac1{zu}\right\}
   \le z^{-1/4} u^{-3/4}v^{-1/4}.
$$
故所有远壳可和，积分为 $O(a)$，费用 $O(L^2)$。界面估计得证。

对一条半径列上的固定 $L$，使用[原格白化后的密度收敛](density.md)还可把 (1) 传入连续场 $W+\sqrt\lambda X$。只需用 $s=\lambda R^3 b_R^2$，它与 $1/\chi_R$ 可比。在外部取有限区域后送格距极限，再穷尽外部。单调有界收敛给上界；近场和远场的不同求和已在格上完成。

[scale]: ../../20261211-critical-magnetic-path/paper/scale.tex
[upper]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-uniqueness-source-flow/work/susceptibility-power-bound.md
[old]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-uniqueness-source-flow/work/matched-noise-classification.md


## 同一几何的面积下界

若全部格点均取 $a=c_0/\chi_R$，任意固定 $c_0>0$ 时，
$$
                   I(Y_A;Y_{A^c})\ge c(c_0)L^2 .                   \tag{8}
$$
关键是对距 $d\asymp R$ 的一对确定格点，在全格同一精度 $a$ 的观测下有
$$
 0\le G(x-y)-\overline C^\infty_a(x,y)
        \le C\sqrt{a\chi_R}\,q(R),\qquad 0<a\chi_R\le1 .            \tag{9}
$$
此式不假设 $w_R$ 有界。

记 $g_s(x-y)=\overline C^\infty_s(x,y)$。和 (6)–(7) 的极限交换相同，先在全域已有正精度 $s_1$ 时向有限集增加精度至 $s_2$，再穷尽该集。每个微分项 $E[C(x,z)C(z,y)]$ 由 $G(x-z)g_{s_1}(z-y)$ 上盖，可和。令 $s_1\downarrow0$ 时，先揭出任意大盒以外的真自旋，盒内弱仪器趋向无信号，再用尾平凡性消去外部信息，故 $g_{s_1}\to G$。从而
$$
 G(x-y)-g_a(x-y)=\int_0^a\sum_z E[C_s(x,z) C_s(z,y)]\,ds .
$$
对 $T\ge CR$，距 $x$ 不超过 $T$ 的部分保留两个零场上界 $G$。在 $O(R)$ 邻域内每个 $z$ 到两端至少有一端距离 $\gtrsim R$，贡献至多 $Cq(R)\chi_R$。其余二幂壳用 $rq(r)\le C R q(R)$ 得总上界 $C J_R T/R$。距 $x$ 超过 $T$ 的部分用一个零场上界和 (7) 给 $C q(R)R/(Ts)$。取 $T=C R(s\chi_R)^{-1/2}$ 并积分即得 (9)。

现在只在内部和某一面以外各取厚度 $\asymp R$ 的报告。选择 $s,t\le c_1/\chi_R$，$c_1$ 充分小且不超过 $c_0$。条件协方差的平均按精度逐项非增，因此在 (2) 的任意一对相隔 $\asymp R$ 的跨面站点上，(9) 和 Jensen 给 $E C_{s,t}(x,y)^2\ge c q(R)^2$。这种有序点对至少有 $c L^2 R^6$ 对。代入 (2) 即得 (8)。

同一比较给所有小 $s$ 的平均后验磁化率
$$
                  c/s\le \sum_z g_s(z)\le 1/s.                     \tag{10}
$$
上界为 (7)。下界选使 $s\chi_R$ 介于两个充分小正常数间的二幂 $R$，由倍宽比较可行。在其定比壳中对 (9) 的下界求和。由 (8) 的证明可只用有限的两侧薄片，下界也传到每枚实际切线的白噪声观测。
