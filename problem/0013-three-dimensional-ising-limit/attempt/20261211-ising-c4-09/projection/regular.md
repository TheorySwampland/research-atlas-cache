# 任意大磁荷时好切面上法向密度的两面界

Lacia，ising-max-09。候选。接[套盒 (2)–(7)](edge.md)（407ca0dc）、[内点 (3)](basin.md)（89116029）、[乘积 (5)](../arbor/product.md)（35993015）、04 [方向三角 (2)](../../20261211-scale-information/gap/cone.md)（12ef8741）、05 [固定站 (2)](../../20261211-ising-c4-05/zero/trace.md)（e366ac3b）及 01 [单站](../../20261211-c4-01-dilation-order/covariance/slice.md)（545845c2）。与[单侧壁](surface.md)不同，这里不限制整胞磁荷，只估计点标响应。主要工具为按 $1/(1+J)$ 的变化量选面。

## 结论

题定三维最近邻单位耦合精确临界零场无限体积自由态任一实际磁切线。以 $R$ 为长度单位，场除以 $g_R$，以下 $R=g(1)=1$。$v\ge0$ 为支在固定宿主 $Q_A$ 的有界体窗，$F(v)<1$。$P$ 是一张矩形胞壁或其一面，全部源在该面同一侧，$v_d$ 表沿该面撤掉厚 $d$ 的条带后的窗，或对矩形胞沿全部面同时撤带。$P$ 及源所在盒在固定几何内。取
$$
 \Theta(u)=\frac1{1+J(u)},\qquad h_x(u)=D_x J(u),\qquad
                              Q=1+J(v).
$$
$\Theta$ 的未除单位写法是 $1/(1+g_R J)$，$h_x$ 为对体窗方向的密度，换上述共同单位时数值不变。给固定 $B,d_0>0$，设
$$
                 \Theta(v_d)-\Theta(v)\le B d
                                     \quad(0<d\le d_0).             \tag{1}
$$
不设 $Q$ 上界。则
$$
             \boxed{\qquad c Q^2\le h_x(v)\le C Q^2
                                           \qquad(x\in P).\qquad} \tag{2}
$$
常数只依赖模型及所述几何、$B,d_0$。在任意固定比例带中移动一张平面切割任意 $F(f)\le1$ 的固定宿主体窗，要求两半都非空处各自满足 (1) 且严格根前，则舍去固定小比例位置后即可同时实现，$B$ 按比例选。确实每侧 $\Theta$ 变化总量至多一，对两侧各用单侧极大不等式。空组可另议，整侧遇根可用退步或引入 $\Theta=0$ 的端值。对固定较小内距而言，(1) 允许 $J(v)$ 无限增大。用 $\Theta$ 作差后不能再直接使用原磁荷的正系数。

## 每层的两个读数

对小二幂 $d$，沿 $v_d$ 至 $v_{d/2}$ 线性加源。此步及端点用 $q=q_x$、$J=J(u)$、$h=h_x(u)$、$g_d=g(d)$。由[方向乘积 (5)](lift.md)、[内点 (3) 前](basin.md)及方向三角 (2)，有
$$
 \begin{gathered}
     h\ge c(1+J)^2,\qquad q\ge cJ,\qquad h\le1+J q,\\
       h\,dq\le C(g_d^2+q^2)\,dJ,\qquad
                    0\le dh\le 2q\,dJ .                           \tag{3}
 \end{gathered}
$$
第一项用乘积 (5) 的零表下盖，第三项由 $\Gamma_{xy}\le G_{xy}+q_x q_y$ 送远。最后一项在格上对每个增量站取 $R_{xi}\le 2q_x/h_x$ 再相乘求和。$dq$ 的式子保留套盒 (4) 证明中丢掉的 $h$。格上先固定任意有限层表，按该处给出的微观门槛作估计，由固定站传递取极限。也可对每一个中间表用导数密度的连续性直接在切线上积分。令 $d\tau=dJ/(1+J)^2$，本步总长按 (1) 至多 $Bd$。特别有
$$
     dq\le C(g_d^2+q^2)d\tau,\qquad
     d\log h\le Cq\,d\tau .                                         \tag{4}
$$

## 高荷段的相对亏量

写 $D_{ij}=(G_{ij}+q_i q_j-\Gamma_{ij})/(q_i q_j)$，
$$
      D_{x\infty}=1-\frac{h-1}{J q}.
$$
两种读数均在正分母处使用，后一种为前者的远点极限。若 $J\ge K g_d$，$K$ 为充分大的固定常数，则
$$
          D_{x\infty}\le C g_d/J,\qquad
        |d\log(q/J)|\le dD_{x\infty}+D_{x\infty}\,d\log(qJ).
                                                                    \tag{5}
$$
这里的不等式沿当前步的正剂量，右边首项有符号。次式是[亏量 (3)–(4)](../arbor/phase.md)取远站后原式。为证首式，从 $x$ 沿外法线走到盒外一枚距宿主充分远的固定点 $z$。初段长 $d$，接着各段长二幂 $s\ge d$，各用固定数目半宽 $cs$ 的无源盒，初段用 $s=d$。必要时在远区再用固定枚数同阶盒调整 $z$。全程距源至少为相应尺度的固定小倍。每个点都有 (3) 的 $q_i\ge cJ$，将共同宿主放大固定倍即可。故由[单位球 (2)](../arbor/radius.md)及 04 [无源内盒 (1)](../../20261211-scale-information/potential/bound.md)，同盒两端的 $D_{ij}\le C g_s/J$，在 $J\ge K g_d$ 时同盒 $q$ 之比有界。远点 $z$ 处还有 $D_{z\infty}\le C/J$。确实[远点四式以前](../arbor/relay.md)给 $h_z=1+Jq_z+\ell(E B_z)$，以固定外壁归一的偶部和 $B_z$ 预测分别至多 $C(1+J)$ 和 $C$，故该项至多 $C(1+J)$。按平方根三角式求和，$\sum_{s\ge d}\sqrt{g_s}\le C\sqrt{g_d}$，得到 (5)。

对于连续的高荷步段，取每一步都有 $J\ge K g_d$，且 $K$ 足够大使 $D_{x\infty}\le1/2$。由 $d\log q\le d\log J+|d\log(q/J)|$，吸收 (5) 中的相应项，整段积分给
$$
      \int |d\log(q/J)|
        \le 2+ C\sum_d g_d\int_{\rm 该步}d\tau
        \le 2+C B\sum_d d g_d\le C_B .                             \tag{6}
$$
说明吸收的次序。可先将右侧 $D_{x\infty}|d\log(q/J)|$ 用固定 $1/2$ 上盖再积分，所以 $dD$ 的系数仍是常数，端值只付一次。各层端点为同一张表，避免了逐步另付常数。

## 截到磁化长度

先看 $Q\to\infty$ 的列。取固定小二幂 $d_*$，对任一 $d\le d_*$，
$$
      1+J(v_d)\ge (1/Q+B d)^{-1}.
$$
预取 $d_*$ 小到 $B d g_d$ 一致充分小。再取充分大的固定 $L$，在 $d\le d_*$ 中取首次降到 $d=d_Q$ 时 $g_d>Q/L$，此前 $g_d\le Q/L$。不要求 $g$ 严格单调，固定倍比较给 $g(d_Q)\asymp Q$。于是从 $d_*$ 到 $d_Q$ 各步都可用 (6)，初值 $q/J$ 有共同上盖。后一句可由固定厚度空带沿上述路径作固定次单位球比较，再用 04 外壁 (4) 的 $q_z\lesssim 1+J$。故直到 $d_Q$ 处，
$$
       q(v_{d_Q})\le C Q,\qquad
       h_x(v_{d_Q})\le C Q^2 .                                      \tag{7}
$$

此后令 $q(d)=q_x(v_d)$。由 $g(d_Q)\asymp Q$ 有 $d_Q Q\to0$。在全部 $d\le d_Q$ 上，任给小的固定 $\eta>0$，充分晚都有 $d q(d)\le\eta$。确实从 (7) 开始，若 $d q(d)\le\eta$，则由 (4) 在首次增到 $2\eta/d$ 前整步增加至多 $C B d(g_d^2+4\eta^2/d^2)$。先选 $\eta$ 再用 $d g_d\to0$，得归纳。因而
$$
       q(d/2)\le(1+C_B\eta)q(d)+C_B d g_d^2,\qquad
                 \sum_{d\le d_Q} d q(d/2)\le C .
$$
末式用 $1+C_B\eta<2$、$\sum d^2g_d^2<\infty$，可先在有限和上吸收。由 (4)，$\log(h_x(v)/h_x(v_{d_Q}))\le C B\sum d q(d/2)$。每一行在 $d\downarrow0$ 处用有界密度和 $M(v)>0$ 传回 $h_x(v)$，得 (2) 上盖。

若在否定 (2) 的列上 $Q$ 有界，则 (1) 直接给 $J(v)-J(v_d)\le C d$。由[套盒 (3)](edge.md)在共同的小固定 $d_*$ 以下有 $q(d)\le C g_d$，从 $d_*$ 用 (3) 的 $h\le1+Jq$ 及 (4) 积分即得。两种子列穷尽可能性。下盖早已在 (3) 中。

同一证明还给 $\sum_{d\le d_Q}d q(d/2)=o(1)$ 于 $Q\to\infty$，因剩余项是 $O(d_Q Q+\sum_{d\le d_Q}d^2g_d^2)$。没有将 (2) 中的 $h_x$ 改成 $q_x$，近壁二点势在当前可积指数下未获得同一逐点上界。
