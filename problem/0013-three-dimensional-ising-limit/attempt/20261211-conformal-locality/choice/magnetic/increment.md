# 平面法向增量的整缝一次响应

使用[局部首项](profile.md)、[格上镜像奇估计](../../fold/vector.md)与磁、热投影。令接缝键强 $\beta_c-t w_i/\mathcal D_R$，$|w_i|\le1$，先取任意有限片。给定一片宽 $O(R)$ 的平面格站和绝对值至多一的权 $f_i$，对偶数 $l$ 写

$$
     M_l=\frac1{R^2g_R}\sum_i f_i\sigma_{(i,l)},\qquad 1\le l\le R .
$$

**实际的一阶估计。** 有

$$
   \boxed{\quad
       \left|\left.\frac d{dt}\right|_{0} E_t(M_l-M_0)^2\right|
                         \le C\,\frac{l^2q_l}{R^2q_R} .
   \quad}                                                          \tag{1}
$$

常数独立于热片大小，故相应的全平面逐键一次响应也绝对可和。这里不把在零强度的一阶界直接外推到有限非零强度。

## 远水平对只需一条法向增益

记 $\delta_x=\sigma_{(x,l)}-\sigma_{(x,0)}$，$Y_i=\varepsilon_{e_i}-E_0\varepsilon_{e_i}$。设 $d=|x-y|_\infty\ge 100l$。则

$$
       \sum_i |E_0[Y_i\delta_x\delta_y]|
                           \le C q_d\mathcal D_d (l/d).              \tag{2}
$$

若 $s=1+|i-x|_\infty\le c d$，先将 $\delta_y$ 投到以两站中点为心、半宽 $d/8$ 的完整盒面，付 $C(l/d)g_d$。$Y_i$ 投到其半宽 $c' s$ 的盒面支付 $C p_s$，由[热秩一 (2)](../../../20261211-tangent-uniqueness/thermal/rank.md)。对 $\delta_x$ 的每个单腿分别计算，令 $u$ 为该腿到 $e_i$ 的距离加一，$u\asymp s$ 或 $u\asymp\max(s,l)$。在半宽 $c' u$ 的独立小盒先投磁腿，付 $C g_u$。这些投影盒互不相交，$s$ 或 $u$ 有界时用单站上盖。$Y_i$ 与该磁腿的积为奇，支在半宽 $O(u)$ 的共同盒内，故再投至半宽 $c'' d$ 的盒面，按[图样相对混合](../../../20261211-tangent-uniqueness/fk/mixing.md)付 $C g_d/g_u$。若 $u$ 已与 $d$ 可比，则直接用一。合计 $C p_s q_d(l/d)$。以 $y$ 为近端同理。其余距两端都与 $d$ 可比的位置，三枚互不相交的固定比例投影即给同一上盖。按二幂求和用 $\sum_{s\le C d}s^2p_s\lesssim\mathcal D_d$，求和只取二幂。

若 $s=1+|i-x|_\infty\gg d$，先各自投两条磁半差得 $C(l/d)^2 q_d$，其积为偶，热标居中。再留两端的 $s$ 比例缓冲，用热投影得到

$$
               |E_0[Y_i\delta_x\delta_y]|
                      \le C(l/d)^2 q_d\,P(d,s)p_s.
$$

由[热幂上盖](../../../20261211-tangent-uniqueness/thermal/wedge.md)有 $P(d,s)\asymp p_s/p_d\lesssim(d/s)^{2\alpha}$，$\alpha>1/2$。故 $\sum_{s\ge d}s^2 P(d,s)p_s\lesssim\mathcal D_d$，仍只取二幂。得 (2)。

## 近对与面积求和

若 $d<100l$，展开两枚差，重合站的平方项没有响应。每一其它对的协方差非负，近端 $O(l)$ 片内按[两磁标稿 (4)](../seam/trace.md)的一阶上盖为 $C q_{1\vee d}\mathcal D_l$。更远的热标先将磁对分别投影到其点距固定比例的小盒面，组合成半宽 $O(l)$ 的偶读数，再用上段的偶估计。所得总量仍为 $C q_{1\vee d}\mathcal D_l$。每枚固定 $x$ 求和 $\sum_{d\le100l} q_{1\vee d}\lesssim l^2 q_l$，这里按二维站计数。

远对按 (2)，在除去 $\mathcal D_R$ 后，每个二幂壳的行和至多

$$
            C d^2 q_d(l/d)
                 \le C l^2 q_l(d/l)^{1-2\alpha}.
$$

可和性正用 $2\alpha>1$。再求全部 $x$ 并除 $R^4 q_R$ 即得 (1)。

## 未获的有限强度控制

零阶同量级见[接触平方和 (3)](../../../20261211-tangent-uniqueness/fk/contact.md)或直接对远对两腿均投法向差。对有限非零热强度，二阶起可以有两个热标分别靠近两端，此时上述另一腿完整缓冲不再自动存在。一个可能的补偿是让 $M_0$ 的各站先乘局部系数，消去近端磁首项，再用[次奇模态 (2)](../../../20261211-tangent-uniqueness/thermal/wedge.md)。希望出现的额外代价满足

$$
        \frac{\mathcal D_l}{\mathcal D_R}
                   \frac{P(l,R)}{q_R/q_l}
                  \asymp (l/R)^2 q_l/q_R .
$$

这条数量级关系本身直接由准乘得到。尚缺在同一组平面系数上同时实现两端的消去及全阶求和，未由此推出有热缝时的单面条件独立。
