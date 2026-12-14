# 回到题定无壁原格，任意四站的连通缺口恰是最小 Wick 项的量级

## 1　全格距结论

只用题定三维最近邻单位耦合、精确临界、零外场、无限体积自由态。采用[定量 GHS (1)](dghs.md)、[偶传递余幂](quartic.md)、[磁滑动幂](lineentropyfield.md)、[实场相对赔率][post]及结果库 `fusion-distance-crossed-wick-ratio` 所用的随机流换源恒等式。以下为纸面候选。令 $G_{ab}=E\sigma_a\sigma_b$，
$W_{ab|cd}=G_{ab}G_{cd}$，$W_{\min}$ 为三份配对积的最小值，$U=-\kappa_4$。存在统一 $c>0$，对全部格站，允许重合，
$$
 \boxed{\quad
          c W_{\min}\le U(a,b,c,d)\le 2 W_{\min}.
       \quad}                                                       \tag{1}
$$
不需要提取尺度列，不损对数。特别四端互异时，对于任何指定的配对，
$$
       \Pr^{ab,cd}\{a,b,c,d\text{ 在两份电流之和中同通}\}
                           \asymp W_{\min}/W_{ab|cd}.               \tag{2}
$$
两独立流分别带这两对源，按换源公式的自由耗尽意义。对任意实际磁切线的四个分离点，(1) 逐点成立，常数相同。由非负权积分还可直接给非负磁窗下盖，此时右侧积分的是**逐点最小项**。这比在四组固定正窗上取得严格缺口多出位置和倍率的一致性。

## 2　第四站作任意微弱的励磁

上盖和 (2) 由 $U=2 W_{ab|cd}\Pr^{ab,cd}(\text{同通})$。有重合如 $a=b$ 时 $U=2G_{ac}G_{ad}$，且 $G_{cd}\ge G_{ac}G_{ad}$，由 GKS 得到 (1)。以下排除重合。

换标使 $a,b$ 是最近对，距离为 $l$，$a$ 到其余两点的距离为 $s\le R$，相应点记 $c,d$。用最大范数。由最近对及三角不等式，
$$
 |b-c|\asymp s,\qquad |b-d|\asymp R,\qquad
                  W_{\min}\asymp g_s^2 g_R^2 .                    \tag{3}
$$
最小项的下盖对 $W_{ab|cd}$ 用 $l\le s,\ |c-d|\le2R$。若 $l$ 有固定上盖，用带源配对 $ac,bd$，在一条有界长 $a,b$ 路上强迫第一流每条边计数为正。给定奇偶骨架后各边计数独立，奇边自动满足，偶边概率至少 $1-1/\cosh\beta_c$。故有固定正概率四端同通。先在包含路径的有限自由盒操作即可。

若 $l\ge\epsilon s$，固定 $\epsilon>0$ 且 $s$ 充分大，在 $d$ 处加任意单站正场 $h$。三点 $a,b,c$ 有宽 $c_\epsilon s$ 的清洁连通区域，只有 $d$ 需绕开，因为 $|d-c|\ge l$，另外两距都有同样下盖。磁化为 $m_a(h)=\tanh(h)G_{ad}$。按[清洁区 (1)](dghs.md)，除以 $h$ 后送 $h\downarrow0$，
$$
          U(a,b,c,d)=-\partial_h\kappa_{abc}(0)
                                 \ge c_\epsilon g_s^2 G_{ad}.
$$
求导只是用零场律乘 $1+\tanh(h)\sigma_d$。这里第四站可以任意远，定量 GHS 的常数不看磁化大小。

## 3　唯一剩下的几何，最近两站单独靠拢

设 $l\le\epsilon s$，$\epsilon$ 稍后固定。此时还得到接近完整两项的估计
$$
   0\le W_{ac|bd}+W_{ad|bc}-U
         =\operatorname{Cov}(\sigma_a\sigma_b,\sigma_c\sigma_d)
              \le C(l/s)^\xi g_s^2g_R^2,\qquad \xi>0.               \tag{4}
$$
左侧用 GKS。把中心化磁对 $a,b$ 投到半径 $c_0s$ 的外壁，得到偶读数 $V$，模上盖 $C(l/s)^\xi g_s^2$，完全同[清洁区第 4 节](dghs.md)的原格近对估计。

若 $R\le10s$，且 $|c-d|\ge c_1 s$，把 $c,d$ 分别投到半径小常数倍 $s$ 的壁，各付 $C g_s$。两点更近时将中心化的 $c,d$ 当作第二个磁对，一同投到半径小常数倍 $s$ 的壁，付 $C g_s^2$，用同一近对估计并先选小 $c_1$。各壁与第一对均隔开，可去常数因 $EV=0$。

若 $R>10s$，把 $c$ 投到自身半径小常数倍 $s$ 的壁，得奇读数 $Y$，模至多 $C g_s$。$VY$ 为奇，支撑在半径 $2s$ 内，将它投到半径 $R/3$ 付 $C g_R/g_s$，用[相对赔率][post]和零均值。$d$ 端另投到自身半径 $R/4$ 外付 $C g_R$。固定倍率时可缩小壁或直接用常数。故仍得 (4)。选 $\epsilon$ 使误差小于交叉两项和的一半，配 (3) 即证 (1)。

## 4　对唯一性的意义

旧有 `four-source-common-scale-inverse-log-deficit`、`fusion-distance-crossed-wick-ratio` 的单列下盖曾需要接线概率预算。本证明对最近三站同阶的情形只用一个外场导数，决定性的正下盖来自重叠扰动与近对的严格偶余幂。此处沿用的滑动幂和偶余幂是后续候选输入，故不把本证明解释为独立于这些进展的非高斯证明。

[四点单窗判据](single.md)仍需某种**等式**来控制尺度变化。即使把 $U$ 除以同列最小 Wick 项，(1) 只把相对强度限制在一个固定正紧段，未证明它在全格距有极限，也未证明同一切线上的四点齐次。

[post]: ../../20261211-tangent-uniqueness/box/posterior.md
