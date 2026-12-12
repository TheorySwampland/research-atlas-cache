# 临界格柱的端面赔率与离散传递谱

在临界最近邻格上取横截面 $\Lambda$，两条边长在 $[n,An]$ 内，$A$ 固定，每个横向各可取自由或周期边界。以下 $n\ge4$。纵向取无限格柱，允许各横向站上有任意实背景场，但同一横向位置的场沿纵向恒定。使用[主稿](../paper/statement.tex)的全尺度正臂上界和[基本尺度比较](../../20261211-critical-magnetic-path/paper/scale.tex)。端面结论不需要[多标融合](fusion.md)。

设 $T$ 为标准对称传递矩阵除以最大本征值，$u$ 为其范数一的正 Perron 向量。对一层的两份图样 $\xi,\zeta$，归一前的矩阵元正比于
$$
 \exp\left(\tfrac12 V(\xi)+\beta_c\sum_{i\in\Lambda}\xi_i\zeta_i+
                 \tfrac12 V(\zeta)\right),
$$
$V$ 为单层的内边及外场指数。中间因子为正定二阶矩阵的张量积，故 $T$ 严格正定。记
$$
                \pi(\xi)=u(\xi)^2,\qquad
                R_l(\xi,\zeta)=\frac{T^l(\xi,\zeta)}{u(\xi)u(\zeta)} .
$$
$R_l$ 正是相隔 $l$ 层两端图样的联合律对 $\pi\otimes\pi$ 的密度，由有限柱纵向耗尽和 Perron 定理得到。

**结论。** 存在只依 $A$ 和全尺度输入的常数，使 $1\le l\le n$ 时
$$
                |\log R_l(\xi,\zeta)|\le C(n/l)^2.                   \tag{1}
$$
若 $\lambda_2$ 是 $T$ 的第二大本征值，则任意上述背景都有
$$
              \lambda_2\le e^{-c/n},\qquad
                 \log\operatorname{Tr}T^l\le C(n/l)^2.               \tag{2}
$$
式中迹界仍取 $1\le l\le n$。零场时有反向界
$$
          \lambda_{\rm odd}\ge e^{-C/n},\qquad
                 \log\operatorname{Tr}T^l\ge c(n/l)^2,               \tag{3}
$$
$\lambda_{\rm odd}$ 指翻号奇子空间的最大本征值。记缩放能量 $E_j=-n\log\lambda_j$ 和包含重数的 $N(E)=\#\{j:E_j\le E\}$。零场时对足够大的固定 $E_0$ 有
$$
       c\min(E^{2/3},n^2)\le\log N(E)\le C\min(E^{2/3},n^2)
                                      \qquad(E\ge E_0).              \tag{4}
$$
由此得到的每条缩放谱切线都有唯一的零能态和严格谱隙，热迹在正实部上正常收敛。不同切线是否有相同谱仍待证明。

对两边长 $a,b\ge4$ **比例任意**的横截面，以下证明还给出绝对常数 $c_0,c,C>0$ 使
$$
 \begin{array}{ll}
 |\log R_l(\xi,\zeta)|,\ \log\operatorname{Tr}T^l\le C ab/l^2
                                   & (1\le l\le\min(a,b)),\\
 \log\operatorname{Tr}T^l\ge c ab/l^2
                                   & (1\le l\le c_0\min(a,b),\ \text{零场}).
 \end{array}                                                        \tag{4a}
$$
上界只须将方片数换成 $O(ab/l^2)$。下界直接用信息量证明，此时实际可放的方片数至少 $c ab/l^2$，无需使用奇本征值下界。

## 任意实场的端面赔率

先在任意有限铁磁图上给定两组不交顶点 $U,W$。把每组都接成一个自由点，在**零场**所得图上记两点为 $d$。原图允许任意有限实背景场。写 $p$ 为两组图样的联合律，$+,-$ 表示对应组全正和全负。则
$$
 0\le \log\frac{p(+,+)p(-,-)}{p(+,-)p(-,+)}
                        \le 4\operatorname{arctanh}d.               \tag{5}
$$
左式由 FKG。四个指定图样的相对权正是两组各自接线后两个自旋的相对权，接线时将组内场加和。其对数权可写为常数加 $J_*\sigma\tau+a\sigma+b\tau$，故中间对数为 $4J_*$。在两个接线点分别施加补偿场 $-a,-b$，两点边际均无偏，协方差等于 $\tanh J_*$。由 [Ding–Song–Sun 推论 1.3](https://arxiv.org/pdf/2107.09243#page=2)，在同一接线图上它不超过无场的 $d$，得 (5)。一般实场不要求同号。

若 $U$ 分成若干组 $U_j$，将其从全负逐组改为全正，对数赔率逐步相加。每一步先固定其它各组，此为删去这些站并在邻点上增加实场。由 (5)，再用 GKS 将无场图恢复，得
$$
       \log\frac{p(+,+)p(-,-)}{p(+,-)p(-,+)}
             \le4\sum_j\operatorname{arctanh} d(U_j,W).             \tag{6}
$$
这里 $d(U_j,W)$ 只需在无场图上将 $U_j,W$ 各自接线。没有把所有 $U_j$ 接在一起。由联合表的对数超模性，
$$
 1\le \frac{p(\xi,\zeta)p(-,-)}{p(\xi,-)p(-,\zeta)}
       \le \frac{p(+,+)p(-,-)}{p(+,-)p(-,+)} .
$$
若最右边至多为 $e^b$，将中间表相对于乘积权 $p(\xi,-)p(-,\zeta)$ 归一，除回两个边际，得到联合律对边际乘积的密度及其倒数均至多 $e^{2b}$，见[联合表估计](../fk/mixing.md)。

在格柱中令 $U,W$ 为纵向距离 $l$ 的两层。先在足够长的有限柱中计算。将 $U$ 划成 $O((n/l)^2)$ 个边长至多 $\delta l$ 的方片，$\delta>0$ 足够小且固定。设 $l$ 大于一个固定常数。每个方片包含在半径 $s=\lceil 2\delta l\rceil$ 的完整小盒中。若接近自由侧面，可先恢复缺失的外侧格点和键。限定到方片周围半径 $L=\lfloor l/8\rfloor$ 时周期方向可直接展开，新增部分只须把该盒补完整，外部仍允许任意铁磁图，$W$ 仍在盒外。

此时将 $W$ 接为自由点 $w$，再把小盒接成一个自由点。所得二点至多为
$$
                      C\sqrt{q(L)/q(s)}\le C'\sqrt{s/L}.            \tag{7}
$$
这是[外图单端吸收](extension.md)的同一估计。具体地，接小盒前，在距中心 $O(s)$ 的分隔壳上到 $w$ 的二点至多为 $C\sqrt{q(L)}$，因为钉正 $w$ 后可再钉正以观察点为心的 $L/2$ 盒边界。小盒单独钉正的磁化在某个半径 $\rho\asymp s$ 的壳上至多为 $\epsilon\sqrt{q(\rho)}$，由[多壳预算](../scale/shell.md)及外图增加至多 $C\sqrt{q(L)}$ 得到。先取 $\epsilon$ 足够小，再令 $\delta$ 小。用[正补偿场 (5)](../core/barrier.md)于小盒接线点和 $w$，以 GHS 将接线后壳至 $w$ 的二点上盖为原二点加磁化积，吸收后即得 (7)。这一步只用一个壳，与另一端 $W$ 的站数无关。

取 $\delta$ 使 (7) 至多为 $1/2$，由 GKS 同样上盖 $d(U_j,W)$。有界 $l$ 时把 $U$ 逐站分组，单站到 $W$ 接线点的二点至多为 $\tanh(6\beta_c)<1$，由条件于近邻得到。由 (6) 和联合表归一化即得 (1)，先有限柱再耗尽，任意纵向恒定的实背景场都允许。

## 迹、谱隙和奇本征值

代入 $\zeta=\xi$ 后以 $\pi$ 求和，得到 (2) 的迹上界。令 $P(\xi,\zeta)=T(\xi,\zeta)u(\zeta)/u(\xi)$，这是 $\pi$ 可逆的转移概率。由 (1) 在 $l=n$ 时的下界，$P^n(\xi,\cdot)\ge c\pi(\cdot)$。减去该公共部分，归一后的 Markov 矩阵仍保持 $\pi$，从而 $P^n$ 在中心化 $L^2(\pi)$ 上范数至多为 $1-c$，给出 (2) 的谱隙。

此后取零场。选横截面中心站 $x$，令 $S_x$ 为乘以 $\xi_x$ 的算子。若 $s=\lfloor\delta_0 n\rfloor$，其中 $\delta_0>0$ 足够小固定，则
$$
   \langle S_xu,T^{2s}S_xu\rangle\asymp q(s),\qquad
   \langle S_xu,T^{4s}S_xu\rangle\asymp q(s).
$$
内点下界用[完整自由盒](local.md)，上界用[任意外图 (2)](extension.md)。两量的比至多为 $\lambda_{\rm odd}^{2s}$，得 (3) 的第一式。有界小 $n$ 用严格正定性和有限种截面。该奇本征值也已给出 $l/n$ 有固定正下界时的迹下界。

## 真实两层的信息量下界

记相隔 $l$ 的两个完整层为 $U,W$。由 (1) 的密度表达和 Jensen，
$$
 I(U;W)\le \log E_{\rm 联合} R_l
       =\log\sum_{\xi,\zeta}T^l(\xi,\zeta)^2
       =\log\operatorname{Tr}T^{2l}.                                 \tag{8}
$$
取 $l\le c_0 n$，其中 $c_0$ 足够小。可在横截面内选至少 $c(n/l)^2$ 个边长 $l$ 的方片，相互距离及到截面边界的距离都至少为 $D l$，$D$ 为充分大的固定常数。取在 $U$ 的方片为 $U_j$，在 $W$ 的对应平移为 $W_j$。记
$$
 X_j=\frac{\sum_{x\in U_j}\sigma_x}{l^2\sqrt{q(l)}},\qquad
 Y_j=\frac{\sum_{y\in W_j}\sigma_y}{l^2\sqrt{q(l)}}.
$$
由完整自由盒下盖，
$$
       E X_jY_j\ge c,\qquad E X_j^4+E Y_j^4\le C.                    \tag{9}
$$
上界先由[外图比较](extension.md)和横截面行和
$\sum_{t\le 2l}(t+1)q(t)\le C l^2 q(l)$ 控制二矩，再用 Wick。这里的横截面行和对 $q(0)=1$ 成立，因为[滑动尺度估计](../../20261211-critical-magnetic-path/paper/scale.tex)给 $q(s)/q(l)\le C(l/s)^{2-\epsilon}$。这些常数在 $D$ 足够大后与 $D$ 无关。

逐片读 $U_j$，记已读部分为 $\mathcal H_j$。给定此前的任意图样，每个正在测量的站到它至少有 $D l$ 的距离。用该站周围的原格完整盒和正负边界夹住条件均值，可得
$$
   |E(X_j\mid\mathcal H_j)|+|E(Y_j\mid\mathcal H_j)|
               \le C\sqrt{q(\lfloor D l/2\rfloor)/q(l)}
               \le C'/\sqrt D .
$$
因此对足够大的 $D$，由 (9) 有 $E\operatorname{Cov}(X_j,Y_j\mid\mathcal H_j)\ge c'>0$。将 $X_j,Y_j$ 截至 $[-B,B]$，由四阶界和 Cauchy，平均条件协方差的误差为 $O(1/B)$。取固定 $B$ 足够大，对截断变量的乘积在条件联合律和条件边际乘积律下的差使用 Pinsker 不等式和 Jensen，得 $I(U_j;W_j\mid\mathcal H_j)\ge c''>0$。链式法则与数据处理给
$$
       I(U;W)\ge\sum_j I(U_j;W_j\mid\mathcal H_j)
                         \ge c(n/l)^2 .
$$
由 (8) 和 $\operatorname{Tr}T^l\ge\operatorname{Tr}T^{2l}$ 得 (3)。

## 能级计数

由 $N(E)e^{-l E/n}\le\operatorname{Tr}T^l$，在 $1\le E\le n^3$ 时取 $l\asymp n E^{-1/3}$ 得 (4) 的上界，$E\ge n^3$ 直接用总维数。反向有
$$
        \operatorname{Tr}T^{2l}\le N(E)+e^{-lE/n}\operatorname{Tr}T^l .
$$
对 $1\le l\le n/2$，取 $E=K(n/l)^3$，$K$ 足够大固定。由 (2)、(3)，右边最后一项至多为 $e^{-(K-C)(n/l)^2}$，而左边至少为 $e^{c(n/l)^2}$。故 $\log N(E)\ge c'(n/l)^2$。相邻这些阈值之比至多为八，$N$ 单调，给出 (4) 的下界。超出最大阈值只须使用 $l=1$ 时的下界。允许增大 $E_0$ 及调整常数以处理有限种小截面。

对任一增长的截面序列，按能量非减排序抽取每个 $E_j$ 的极限。(4) 下界保证每个固定编号有界，上界保证任意有界能量窗仅含有界多个本征值。于是得到离散缩放谱，$\sum_j e^{-zE_j}$ 沿该列在 $\operatorname{Re}z>0$ 的紧集上一致收敛，导数也如此。这里只取了子列，没有预先选定其极限。
