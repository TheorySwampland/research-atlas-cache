# 原图差表的两磁腿控制全部奇奇读数

回到[两磁腿](pair.md)的**同一张**原图。以下是[给定实簇](pivot.md)的一个不同用法。现在外部的一枚和场磁端始终保留，内部读数在和场、差场下**各自为奇**。因此两个磁点已经足够，且右侧用的是同一差表的真实长键响应。候选输入同[一阶与三阶稿](pivot.md)。

## 原格

有限零场铁磁图在 $Q_R(o)$ 内完整，取两份同律独立自旋。用
$$
              T=(\sigma+\tau)/2,\qquad S=(\sigma-\tau)/2.
$$
令 $b$ 是盒外一站，$J(S)$ 是盒外任意递增表。记
$$
   \nu(F)=E[T_b J(S) F],\qquad
   w(i,j)=\nu(T_i S_j),\qquad
   Q(i,j)=\nu(\sigma_i\sigma_j)=w(i,j)+w(j,i).
$$
最后一式可先取 $J$ 的奇部，$T_iT_j$ 与 $S_i S_j$ 项均在 $T$ 翻号下消失。$w$ 的定义也只用 $J$ 的奇部。允许对不同 $b$ 和不同递增表作正和。放到正确定单位下归一不会改变下述式子。

对任一只读 $Q_{R/2}(o)$ 内且在 $T$ 与 $S$ 翻号下各自为奇的 $F$，
$$
 \boxed{\quad
       w(i,j)\ge0,\qquad
       |\nu(F)|\le C q_R^{-1}
          \left[R^{-6}\sum_{i,j\in Q_R(o)}Q(i,j)\right]E_{0,0}|F| .
         \quad}                                                     \tag{1}
$$
第一条无须点在内区。这里 $q_R=g_R^2$，与逐站乘积标签 $q_i$ 区分。费用是两点的平均，允许它远小于线性测试的对应量。

## 正号与内端上盖

给出全体乘积标签及两域的无号 FK 实键。两域完全不相交。若 $b$ 在 $T$ 域，记其簇为 $c$，否则涉及 $c$ 的量取零。对每枚 $S$ 簇 $d$ 定义
$$
               w_d=E[\xi_d J\mid\mathcal R]\ge0
$$
如[上一稿](pivot.md)，$\mathcal R$ 为无号记录，$\xi_d$ 为簇号。则
$$
 \begin{aligned}
  w(i,j)&=E\left[\mathbf1_{\{i\in c\}}
                     \sum_{d:j\in d} w_d\right],\\
  L(U)&=E\left[\mathbf1_{\{c\cap U\ne\varnothing\}}
                     \sum_{d:d\cap U\ne\varnothing} w_d\right].
 \end{aligned}
$$
给定 $\mathcal R$ 且 $c$ 不碰 $U$ 时，独立翻转 $c$ 的号得零。否则将碰到 $U$ 中 $S$ 站的簇逐个翻号，用 $F$ 在 $S$ 下的奇性、递增表的非负变化及公平号的望远镜，得
$$
              |\nu(F)|\le L(U)\|F\|_\infty .
$$
这里 $F$ 只读 $U$ 内，可使用局部实键。置 $U_s$ 为至多两只半宽 $s$ 的格盒之并，$U_{a s}$ 仍用相同中心。有固定 $K$ 使对读 $U_{3s}$ 内的同类 $F$，
$$
               |\nu(F)|\le C L(U_{Ks}) E_{0,0}|F|,                \tag{2}
$$
只要 $U_{Ks}$ 完整并避开外端。证明用[上一稿 (6)](pivot.md#吸收薄簇尾)的 Markov 投影。额外的内部 FK 键按相同规则消去。两种奇性分别保持。

## 一次吸收

给定任意 $\epsilon>0$，有
$$
   L(U_s)\le
         \frac{C_\epsilon}{s^6 q_s}
                     \sum_{i,j\in U_{3s}}w(i,j)+\epsilon L(U_{Ks}).
                                                                    \tag{3}
$$
事实上令 $F_T,F_S$ 为[上一稿](pivot.md)的两色局部穿越簇符号之和。分别在每只格盒的 $3s$ 盒中读取，允许重复。若 $c,d$ 同时命中且 $w_d>0$，则对应的两块局部簇均穿越。因而有任一局部薄簇时，取同页的 $E_\zeta$，
$$
    E\left[\mathbf1_{E_\zeta}
      \mathbf1_{\{c\cap U_s\ne\varnothing\}}
          \sum_{d:d\cap U_s\ne\varnothing}w_d\right]
       \le \nu(\mathbf1_{E_\zeta}F_TF_S)
       \le C e^{-c'\zeta^{-a}}L(U_{Ks}).
$$
最后一步只用 (2) 和原格上的无标薄簇尾。其余记录对每一组命中都有至少 $\zeta^2 s^6 q_s$ 枚有序点对计入 (3) 首项。令 $\zeta$ 足够小即得 (3)。

于 $P=Q_{\lfloor3R/4\rfloor}(o)$ 内取两中心，按[上一稿 (7)](pivot.md#可用盒平均替代逐点上确界)取共同半径 $s$。最大化
$$
                         U=\max (1\vee s)^6 L(U_s).
$$
$U_{Ks}$ 中的两枚命中可以各自在半径 $\lfloor s/2\rfloor$ 的小盒取到，所需盒对总数只依赖 $K$。这些小盒中心的共同半径仍至少为 $\lfloor s/2\rfloor$，故 $s^6 L(U_{Ks})\le C_K U$。选 $\epsilon C_K<1/2$。在 (3) 中只将 $1/q_s$ 换成 $C/q_R$，两点求和的范围扩大到 $Q_R$。$s=0$ 直接用至多两站的 $w$ 求和，即得
$$
                  U\le C q_R^{-1}\sum_{i,j\in Q_R} w(i,j).
$$
用固定数目内盒覆盖 $Q_{5R/8}$，按两枚命中各选一个覆盖盒，得到该内区 $L$ 的上盖为 $C R^{-6} U$。再投影一次得 (1)。这里迫近边界的细格不产生额外上确界代价。

## 传到同一实际磁切线

记 $X,Y$ 为两份独立同律磁场，$G$ 是[两磁腿稿](pair.md)中递增的光滑奇柱函数。对固定三维小盒 $B=Q_h(z)$，要求 $2B$ 与面窗支撑有正距。取
$$
       \nu_G(F)=\mathcal L_+[F G(D)],\qquad
       \mathcal P_G(2B)=\frac1{h^6 K(h)}
                \int_{2B\times 2B}Q_G(x,y)\,d^3x\,d^3y .
$$
由 (1) 及线性换单位，
$$
       \boxed{\qquad
          |\nu_G(F)|\le C\mathcal P_G(2B)\,E|F|
           \quad(F\text{ 只读 }B\text{ 且和、差各奇}).
               \qquad}                                             \tag{4}
$$
只要 $G$ 对固定有限阶面窗有至多多项式增长即可，无须控制其高阶导数。先用原格远窗作 $b$ 的正平均，取格极限、再送远。右边用两枚三维盒积分磁窗的乘积，故只需固定阶 Wick 上盖、盒指标的二次逼近及[磁荷传递 (3)](../../20261211-tangent-uniqueness/transport/charge.md)。原格端 $q_{\lfloor 2Rh\rfloor}/q_R$ 与 $K(h)$ 可比。左边先取有界连续柱测试，随后按 $L^1$ 稠密性传 (4)，也可用固定支撑的远荷代表和 $G$ 的固定矩在截断后作 $L^2$ 逼近。取和、差各奇部即为对称群的有号平均，参考两层律保持这些对称性。

例如用本端[点应力 (1)–(2)](../local/point.md)的分离代表及[平移微分](../local/translation.md)，对 $z$ 处的应力及 $B/4$ 内任意两枚跨层点，有
$$
 \begin{aligned}
  |\nu_G(T_{ij}^X(z)-T_{ij}^Y(z))|
                           &\le C h^{-3}\mathcal P_G(2B),\\
  |\partial_x^I\partial_y^J C_G(x,y)|
                           &\le C_{I,J} h^{-|I|-|J|}K(h)
                                                  \mathcal P_G(2B).
 \end{aligned}                                                      \tag{5}
$$
首行的 $T_{ij}$ 是应力，与原格的和场 $T$ 区分。它关于原自旋翻号为偶，交换两层变号，故有两种奇性。次行各层只投一枚磁点，即使 $x=y$ 也可以使用同一尺度的小壳；乘积的相应奇部不增参考一次范数。各层壳均放在 $B$ 内，再用 (4) 即得。若点在面内但避开全部观测支撑，以上核仍按相同分离代表定义。

**与 C 的距离。** (5) 的右侧是实际正长键响应。即使它在每个固定面外小盒上都随读数趋零，靠向观测面时仍缺可求和的一致小量。尤其[两磁腿稿 (2)](pair.md)按线性包络给的热上盖，尚不够对全部高度直接求和。此页不主张从跨层核本身的趋零可无损传到贴面角速度。
