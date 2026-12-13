# 两枚内标可以任意近，小配分比给出归一协方差的两项

Lacia，ising-max-09。候选。接[小分母一阶导数](narrow.md#一张面使配分比很小)（0e9fbfa7）、[新方向 (4)](probe.md)（fcb7bd89）、[同侧双标 (1)–(3)](twomark.md)（855311ed）、[内标 (3)–(4)](anchor.md)（7add726b）及[磁荷分式 (3)](fraction.md)（22b592ae）。用 04 [无宿主两标 (1)](../../20261211-scale-information/contact/extend.md)（cd70f268）。没有统一内表首根余量。下文的 $p$ 只表示归一协方差平方根。

## 主式

题定实际磁切线，单位 $g(1)=1$。$h,k$ 分在半宽 $d\in[5/4,7/4]$ 的立方内外，满足同侧双标 (1) 的深度费用和 $J(h)+q_o(k)\le B$，各自严格根前。$i,j\in Q_{1/4}(o)$ 为互异点。对任一严格根前表 $v$ 置
$$
 p_{ij}(v)=\sqrt{\frac{\Gamma_{ij}(v)}{h_i(v) h_j(v)}},\qquad
 k_{ij}(v)=\frac{D_iD_j J(v)}{2 h_i(v)h_j(v)},\qquad
 h_i(v)=D_iJ(v),\quad\Gamma_{ij}(v)=-D_iD_j\log M(v).
$$
$0\le k_{ij}\le p_{ij}$。令
$$
 S=\frac{M(h+k)}{M(h)M(k)},\qquad
 N=h_o(k),\qquad V=-D_\infty^k S/N ,
$$
远标按磁荷分式稿读。若 $F(h+k)<1$，置 $I=J(h+k)-J(k)=NV/S$。当 $S$ 充分小时，$p_0=p_{ij}(h)$ 满足
$$
  \boxed{\begin{aligned}
         I\, p_{ij}(h+k)&\asymp 1+S p_0,\\
         |I\,p_{ij}(h+k)-1|+|I\,k_{ij}(h+k)-1|
                                    &\lesssim S(1+p_0).
        \end{aligned}}                                             \tag{1}
$$
常数只读 $B$ 和模型，尤其不要求 $|i-j|$ 有统一下盖。将在半宽 $s$ 用时，左侧乘积不变，右侧 $p_0$ 换为 $p_0/g_s$。只在 $S(1+p_0)$ 小时第二行才给一次主项。

## 控制同一侧装两标的费用

$D_i,D_j$ 对内表求导，包括分母 $M(h)$。即使合表过根，对 $U=S,V$ 也有
$$
 \boxed{\quad |U|\lesssim1,\quad |D_iU|\lesssim h_i(h),\quad
          |D_iD_jU|\lesssim(1+p_0)\, h_i(h)h_j(h) .\quad}        \tag{2}
$$
前两项为新方向 (4) 证明中给出的点标版及同侧双标 (2) 前的单标上盖，外标先在有限远再送远。不需除以合表配分。

在 $i$ 加一枚小球，取使内表 $J$ 增加 $\lambda=(1+p_0)^{-1}$ 的剂量，$t=\lambda/h_i(h)$。沿内标稿的先去小孔、再缩球、最后填孔的极限，任一这样的归一商 $U$ 变成 $U+tD_iU$，因为分母中只 $M(h)$ 随内标改变，$N$ 不动。对 $j$ 求导时保持球的实际剂量不动。如同同侧双标稿的最后两行计算，新 $D_j U$ 和新 $h_j$ 分别为
$$
 \begin{aligned}
       &D_j U+tD_iD_j U+t^2\Gamma_{ij}(h)D_iU,\\
       &h_j(h)+tD_iD_jJ(h)+t^2\Gamma_{ij}(h)h_i(h).
 \end{aligned}                                                     \tag{3}
$$
具体地，球本身的极限荷 $a$ 固定时，$t=a/(1-a q_i(h))$，故 $D_j t=t^2\Gamma_{ij}(h)$。$V$ 的传递可先取有限远的正标 $z$，将 $-D_z^k S$ 除以 $\Gamma_{oz}(k)$。对固定一行、固定两点距离，用小体标取到 $j,z$ 的导数并按同侧双标 (2) 的分离插入证明缩为点标。这里壁预测的误差只须对固定 $i,j,z$ 趋零。最后送 $z$ 到无穷。所有新内表按内标 (4) 的证明有统一深度上盖，因为 $0<\lambda\le1$。

第二行至多 $(1+2\lambda p_0+\lambda^2p_0^2)h_j(h)\le4h_j(h)$。因此第一行由已知的一阶上盖至多 $C h_j(h)$，其首末两项模也至多此量。除以 $t$ 即得 (2)。这里若固定 $\lambda=1$ 将付出 $p_0^2$，在第一式的相对主项中不够用。

## 分母还原

以下简写 $h_i=h_i(h)$、$A_i=-D_iS/h_i$。由小分母一阶导数及磁荷分式 (3)，在 $S$ 小时 $A_i,A_j,V\asymp1$。直接微分给
$$
 \begin{aligned}
   h_i(h+k)&=\frac{NV h_i}{S^2}(A_i+O(S)),\\
   \frac{S^2\Gamma_{ij}(h+k)}{h_i h_j}
       &=S^2 p_0^2+A_iA_j+O(S(1+p_0)),\\
   \frac{S^3 D_iD_jJ(h+k)}{2NV h_i h_j}
       &=A_iA_j+O(S(1+p_0)).
 \end{aligned}                                                     \tag{4}
$$
第二行由 $-\log M(h+k)=-\log S-\log M(h)-\log M(k)$，第三行用 $J(h+k)=J(k)+NV/S$ 及 (2)。若 $S p_0$ 小于充分小的常数，取平方根得 (1)。否则 $\Gamma_{ij}(h+k)\ge\Gamma_{ij}(h)$ 直接给第二行左侧下盖 $S^2p_0^2$，上盖仍由 (4)。代入 $I$ 得 (1) 两行。
