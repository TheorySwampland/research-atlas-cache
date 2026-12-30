# 单向硬钉响应与两端维数

本页用[非负梯度稿](recover.md)、[磁荷斜率 (2)](../slope.md)、t13v [硬钉磁荷及小胞替换 (1)–(7)][cap]、[正场远端 (1)][far] 和 t13s [远端磁荷][charge]。最后从端点选择回原格，用 10 端[首次退出稿 (1)][exit]及该稿所引的 07 端[固定点附近长度候选][length]。后者的长链未在本端独立核验。**实际硬钉响应的膨胀序仍待证。**

## 条件定理

$X$ 是任一实际切线，允许乘正常数。$D$ 取有限非空、等边长、彼此正距、有理顶点的坐标立方并集。记
$$
   B_X(D;f)=\lim_{t\to\infty}DQ_X(t\mathbf1_D)[f],
        \qquad C_X(D)=\lim_{t\to\infty}Q_X(t\mathbf1_D).
$$
$B$ 与场单位无关。只需测试非负光滑紧支 $f$，其支撑可以要求与 $D$ 有正距。设 $T_r X$ 为 $X(r\,\cdot)$ 按固定高斯窗方差一换回的归一伸缩。则在上述候选输入下，
$$
 \boxed{\quad \text{Comparator C}\quad\Longleftrightarrow\quad
      B_X(D;f)\le B_{T_k X}(D;f)
      \quad(\text{每条实际切线 }X,\ k=2,3,\ D,f\text{ 任意}).\quad}      \tag{1}
$$
核心强制关系是单条轨道上的
$$
        k^{\Delta_-}\le\frac{C_X(kD)}{C_X(D)}
                                 \le k^{\Delta_+},                 \tag{2}
$$
其中 $\Delta_-,\Delta_+$ 为短端和长端唯一聚点各自的尺度维数。左端来自硬钉梯度的微观替换，右端来自远端损失，两端可用不同的图样。只看硬钉**荷**的上下可比不足以给出这个结论。

## 沿任一轨道的两个极限

先假定 (1) 右侧。$B_X(D;\cdot)$ 是 $0\le b\le1$ 的密度，且在 $D$ 上为零，见[零面 (2)](recover.md)。故由删去零测边界的任意小邻域，序自动扩至任意非负紧支有界窗。记 $p_y$ 为平移至 $y$ 的固定非负光滑概率窗。按[远端式 (5)](recover.md)，对每个固定 $D$ 有
$$
        1-B_Z(D;p_{le_1})
          =K_Z(l) C_Z(D)^2(1+o(1)),\qquad l\longrightarrow\infty,       \tag{3}
$$
误差统一于方差一的实际切线 $Z$。$K_Z(l)$ 是轴二点。统一性来自[原格远端式][far]及分离核的统一幂连续性。固定 $D$ 的 $C_Z(D)>0$ 和固定 $l>0$ 的 $K_Z(l)>0$ 在实际切线紧集上连续，前者可用[固定图样极限 (1)][cap]的原格对角选列，后者用分离核收敛。因而对充分大的固定 $l$，(3) 左侧有统一正下界。

取 $Z_n=T_2^nX$，$n\in\mathbb Z$。对每个 $D$ 和充分大的 $l$，(3) 左侧非增，两端各有正极限。与参照图样 $D_0$ 的同一式相除，任意两个同端聚点的 $C(D)/C(D_0)$ 相差至多一个趋于一的因子，令 $l\to\infty$ 即得相同。由[硬钉识别][cap]与共同单位，同端只有一个聚点，且被 $T_2$ 固定。此步不需要预设 $B$ 自身的连续性。

取任一端点 $P=\lim_{n\to\pm\infty}T_2^nX$，固定所选方向。只需对原轨道假设序即可。事实上对每个整数 $j\ge0$，$B_{T_3^j T_2^n X}(D;p_{le_1})$ 沿所选方向有极限，并且这些极限随 $j$ 非减。按 (3) 的一致余项与 $C,K$ 的连续性，把 $n$ 送到所选端后，仍可在这些极限上用 (3) 的主项，场换成 $T_3^jP$。因此在 $j\to\infty$ 时，用上一段的参照图样相除与识别，可知 $T_3^jP$ 的聚点唯一，故其轨道收敛。由 $\log 3/\log 2$ 无理，该轨道必有子列回到 $P$，因此 $T_3P=P$。两倍率生成稠密子群，$P$ 对全部伸缩不变。将任意 $r$ 写成 $2^n t$，$1\le t\le 2$，由紧性与连续性得出 $T_r X$ 在 $r\downarrow0$ 和 $r\to\infty$ 分别有唯一极限 $X_-,X_+$，均对全部倍率不动。由正的连续乘性定义维数 $X_\pm(r\,\cdot)\overset{\mathrm{law}}=r^{-\Delta_\pm}X_\pm$。

## 从硬钉梯度传到软剂量

这里给出会用到的替换细节。设 $U,V$ 为任意两枚实际切线的正倍数，对一切 $D,f$ 有 $B_U(D;f)\le B_V(D;f)$。若一列趋零的有理边长 $\delta$ 上，单立方 $A_\delta$ 满足
$$
           \frac{C_V(A_\delta)}{C_U(A_\delta)}\longrightarrow d
                                                \in(0,\infty),
$$
则对一切光滑紧支 $h,f\ge0$，
$$
      DQ_U(h)[f]\le DQ_V(dh)[f],\qquad
      d Q_U(h)\le Q_V(dh),\qquad
      d C_U(D)\le C_V(D).                                           \tag{4}
$$
后两条分别沿非负直线段积分及逼近指示窗后饱和得到。

证第一条。以 $q_\delta=C_U(A_\delta)$，在有理立方中按[小胞替换 (7)][cap]选有理网格中心 $x_i$，中心之间的距离至少为胞宽 $a_\delta\asymp q_\delta^{1/3}\gg\delta$，满足 $q_\delta\sum_i\delta_{x_i}\to h\,dx$。令 $D_\delta$ 为这些中心处边长 $\delta$ 的小立方之并。若 $h=0$，结论直接成立。记
$$
      P_Z(D,w)=\lim_{t\to\infty}Q_Z(t\mathbf1_D+w),\quad w\ge0.
$$
此极限存在，由固定支撑磁荷上盖及单调性。$P_Z(D,0)=C_Z(D)$，改动 $w$ 至多付 $L^1$ 变化量。声称对固定 $s\ge0$，
$$
   P_U(D_\delta,s f)\longrightarrow Q_U(h+s f),\qquad
   P_V(D_\delta,s f)\longrightarrow Q_V(dh+s f).                     \tag{5}
$$

固定很小的 $\tau>0$。先将 $f$ 在每一入选胞中心半径 $\tau a_\delta$ 内挖空，记 $f_\tau$，此举对上述磁荷的代价至多 $C s\tau^3$，与 $\delta$ 无关。现可在这些无背景的小盒内逐个用[小胞替换 (4)–(5)][cap]。在距中心 $\tau a_\delta/2$ 的界面作比较，将硬钉替换为半宽 $\tau^2 a_\delta$ 的均匀软源，质量分别为
$$
            (1\pm C_*\tau^\gamma) C_Z(A_\delta),\qquad Z=U,V .
$$
先固定 $\tau,\delta$ 取该切线的原格极限，再送 $\delta\downarrow0$。相对投影余项用 $C_*\tau^\gamma$ 支付，软源自身强度误差为 $O_\tau(q_\delta a_\delta^{-\beta})=o_\delta(1)$，其中 $\beta<3/4$ 为滑动上幂。界面外的 $s f_\tau$ 是共同的非负背景，比较仍可用 FKG 逐一替换。固定图样与共同有界软背景的格极限等于 $P_Z$，也可直接先按[固定硬钉外律 (1)][fixed]在分离外记录上逼近，再用远端磁荷的一致误差送远。

在两份软源上补回 $f$，代价仍为 $C s\tau^3$。对固定 $\tau$ 脉冲密度有一致上界，其弱极限为 $(1\pm C_*\tau^\gamma)h$ 或 $d(1\pm C_*\tau^\gamma)h$。分离核连续、近对角可积、Wick 和局部磁荷一次上盖将这种弱收敛传给磁荷。最后送 $\tau\downarrow0$，得 (5)。

由[斜率 (2)](../slope.md)及非负方向凹性，对任一 $D$ 和 $s>0$，
$$
    0\le B_Z(D;f)-\frac{P_Z(D,s f)-P_Z(D,0)}s
                 \le s\Big(\int f\Big)\sqrt{K_Z(f,f)} .             \tag{6}
$$
先在有限 $t$ 用此估计再取饱和极限即可。由 (5)–(6) 得 $B_U(D_\delta;f)\to DQ_U(h)[f]$，$V$ 侧同理。对每个 $D_\delta$ 用假定的序即得 (4)。

## 长端上界与短端下界

回到 $U=X,V=X(k\,\cdot)$。留意这里 $V$ 未换单位，$C_V(D)=C_X(kD)$，$K_V(l)=K_X(kl)$。由 (3) 与 (1) 得
$$
             \frac{C_X(kD)}{C_X(D)}
             \le\lim_{l\to\infty}\sqrt{K_X(l)/K_X(kl)}
             =k^{\Delta_+}.
$$
最后一项用 $T_l X\to X_+$。对短端，$T_\delta X\to X_-$ 及固定图样磁荷连续性给出
$$
    \frac{C_X(k A_\delta)}{C_X(A_\delta)}
      =\frac{C_{T_\delta X}(k A_1)}{C_{T_\delta X}(A_1)}
       \longrightarrow k^{\Delta_-},
$$
其中立方以原点为心。应用 (4) 即得 (2) 的另一侧。

因此 $\Delta_-\le\Delta_+$。若取等，(2) 使 $C_{T_k X}(D)/C_X(D)$ 对全部 $D$ 是同一常数，故 $T_2X=T_3X=X$，即 $X$ 固定。反之任何非固定 $X$ 必有 $\Delta_-<\Delta_+$。在全固定点集上维数连续，可由固定非零参考窗标准差的二倍比读出。用[首次退出 (1)][exit]取该维数为端点函数，就排除了非固定轨道及多个固定聚点，并按[格宽与单位归约][unit]给出 C。反向若 C 成立，归一伸缩不变，(1) 两边自然相等。

本页只需向同一方向比较 $B$。若 (1) 全部反向，交换 (4) 中两场及 (3) 的两边，得 (2) 反向，首次退出取维数的负数即可。若只知 (1) 右侧对**某一条轨道**成立，仍得该轨道的两端唯一、不动及 (2)，这部分不依赖首次退出或局部长度。

[cap]: ../../20261211-ising-kac-fold/extremal/capacity.md
[far]: ../../20261211-ising-kac-fold/amplitude.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
[fixed]: ../../20261211-tangent-uniqueness/box/fixed.md
[exit]: ../../20261211-ising-c4-10-replica-coupling/hinge/exit.md
[length]: ../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md
[unit]: https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md
