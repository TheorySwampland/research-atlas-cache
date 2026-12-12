# 精确三次幂的续接

2026-12-12 07:15 UTC，Lacia，ising-c4-09/audit_radius。按主端转达的 Owner 指令交接。此目录均为候选推导，未提交，长链未重验。

## 已写结果

* [compact (1)–(4)](compact.md) 用非减有界权的 Baire 微扰排除三次能量或分胞磁荷损失的积分逃逸。可把 $t$ 加为紧化坐标，需另核对扰动与局部代换的兼容性。
* [power (1)–(6)](power.md) 对 $p_i=\tanh h_i$，$M=\sum p_i$，$Q=Q(h)$，$E=\sum p_i\partial_{p_i}Q$，所有局部荷 $e=\sup_{x,s\ge L}g(s)Q(h|_{B_s(x)})\to0$、站距 $L\to\infty$ 时，一致有 $E/M\ge(1-o_\kappa(1))(Q/M)^{3+\kappa}$，每个 $\kappa>0$ 固定。硬钉也可。低外势点直接停止在单站，用 Jensen 近等号排除其占比。
* [tree (1)–(4)](tree.md) 有固定大间隙的分离树上可不限制强度，$E/M\ge(Q/M)^a$，但只得有限 $a$，依赖几何。
* [vector (1)、(7)–(9)](vector.md) 原格任意有限组正整数倍率和各站剂量的共同极限可达域，及 $Q/M\to0$ 时各坐标与基准坐标之比的可达域。使用所有实际切线的同窗三次向量，闭凸包与同时流交替。另见本端 [deform/tree](../deform/tree.md)、[deform/value](../deform/value.md)，其实际切线结论允许同一树上全部子窗，(3) 的精度是 $o(M)$。

## 交接时的目标

主端与 polar 刚提出新的强输入，参照[磁化代价](../polar/magnet.md)和[弱层 (2)、(4)–(6)](../polar/weak-scale.md)。固定很小 $e_0$，取一枚局部荷都至多 $e_0$ 的表。$t\downarrow0$，$p>2$ 固定，$A$ 固定。候选条件为所有有关尺度的胞 $C$ 与它的活跃点 $i$ 都有
$$
                  b_i(h|_C)\,[g_C Q(h|_C)]^p\le A t^3 .
$$
主端考虑用 $X$ 侧 $\sum_{j,C}(g_j Q_C)^{2+\sigma}Q_C$ 的一阶导数取得这一式。polar 的版本用球和较内四层的梯度。需要
$$
            E\ \ge\ c Q^3/M^2-Ct^3 M                              \tag{H}
$$
或允许以 $C\sum_i p_i\sup_j q_j(i)^p b_{i,j+4}$ 替代末项，其中 $q_j(i)$ 为该球归一磁荷。**截至交接 (H) 未证。** 不能把 power.md 中 $\kappa$ 固定再取 $t$ 极限，$(Q/M)^\kappa$ 会丢尽所需常数。只靠各站磁化小不足，近临界有序侧 Curie–Weiss 的双窄峰可逼近 $\tanh$。

## 逼近精度的路线

若在从内向外 $b$ 降一固定倍的每段内能取得幂误差 $O(e^c)$，由上式可在 $b\asymp a\gg t^3$ 的段取 $e\lesssim(t^3/a)^{1/p}$。按 $a$ 的二幂求和有限。应先把 [cosine/exterior (3)](../cosine/exterior.md) 的 $o(\tau)$ 量化为 $O(\tau^{1+c}+e^c)$，然后按 $e$ 的小幂选 $\tau$。原稿的 $1/K$ 误差搭配依赖 $K$ 的窗口常数不够。以下是刚整理的替代步骤，尚未写成完整证明。

记 $L(H)=1-b_0(H)$，取 $u,w$ 为第 $i,j$ 两端的单环，$v$ 为其间所有环。对 [pairloss (1)–(4)](../cosine/pairloss.md) 的共同双流删根记录，$A=P_G-P_D$、$Y=\exp(-2A)$、$X=1-Y$。令
$$
     a=A(u+v)-A(v),\quad b=A(v+w)-A(v),\quad
     d=A(u+v+w)-A(u+v)-A(v+w)+A(v).
$$
则 $|d|\le I_G(u,w)+I_D(u,w)$，因为两个图上非负背景的交叉压差由 FKG、GHS 在零与无背景交叉压差之间。故逐根
$$
 |\Delta_u\Delta_w Y(v)|
     \le 2|d|+Y(v)(1-e^{-2a})(1-e^{-2b}).
$$
第一项在 $j-i\ge3$ 时至多 $C2^{-\alpha(j-i)}t_it_j$。用[三组压差](../../20261211-ising-kac-fold/series.md)把 $a$ 上盖成 $A(u+h_{i+1})+I_G(u,v-h_{i+1})$，$b$ 对称。故第二项取期望可用同根两窄环 (4)，再用压差几何和。设 $S=\sum t_j^2$，预期得到
$$
       \sum_{j-i\ge K}|\Delta_{h_i}\Delta_{h_j}L(h_{(i,j)})|
                     \le C(S^2+2^{-\gamma K} S).
$$
这里 $t_j=g_j Q(h_j)$ 是环量。压差乘窄环损失均值、两压差之积在全表相加至多 $C S^2$。以上可先全有限剂量操作。对任意集合函数，按区间两端作二次望远镜，每个区间只留上述双差和单环。若 $D_K^L$ 表长度 $K$ 的 $L$ 滑动和除以 $K$，则 $2D_{2K}^L-D_K^L$ 对距离 $\le K$ 的双差权恰为一，其余权在零与一间。相同的外推也把二次核的窗口边缘误差从 $1/K$ 降到指数级。这一步不需平滑场。

余下须量化[packet (2)、(3)](../cosine/packet.md)。希望宽比 $B$、$\theta=g(r)Q$ 的单窗有
$$
        |L(h)-R(\mu_h)|\le C B^C \theta^{2+c}
$$
或允许加上 $C B^C r^{-c}\theta^2$，以便先送格极限再选 $K$ 为 $\log(1/e)$ 的充分小倍数。直接使用固定比例图样密度会出现指数大的几何常数。可尝试如下：

1. 对互距至少 $a r$ 的源与记录，在源上加叶、把叶全部接成自由鬼点，记录用 $O((B/a)^3)$ 个小盒覆盖。由 [amplitude (2) 的证明](../../20261211-ising-kac-fold/amplitude.md)及 GHS，接线鬼点二点至多 $C(B/a)^C \theta$；足够小时由[任意背景赔率 (3)](../../20261211-tangent-uniqueness/box/posterior.md)给投影偏一的多项式常数上盖。对删一条带的操作，可把其余场作为共同背景，按删带**自身**的磁荷支付。无需对每片乘一个固定大密度。
2. 为使删带自身磁荷小，可在网格每个轴上选 $O(1/\eta)$ 个离散等距平移，相应宽 $\eta$ 倍的带两两留出同阶间隔。把这些带的投影权相乘，若总数乘上述偏一上盖小，则均值展开与远端 $\ell$ 的误差均仅损多项式常数。可望得到各带荷和至多 $2Q$，选一平移使带荷为 $O(\eta Q)$。三个轴分别选，最后用 GHS。要核对格宽取整。
3. 先对线性投影 (3) 用一次分胞，再对二次式 (2) 用另一次分胞。每次按比全部既有几何参数更慢的小幂选新误差。产品余项用 $\sum\|Z_a\|_\infty\ll1$ 后的几何和，不要使用与胞数指数相关的粗界。核在小位移下的幂模可用[单点奇投影 (3)](../../20261211-tangent-uniqueness/higher/odd-projection.md)与两近点融合，远三标近碰撞时先按最短边是否小于位移的小幂分类。

## 与 (H) 仍隔的一步

建议沿[停胞树](../cosine/stopping.md)递归。父胞 $C$ 荷 $Q_C$，子荷和 $S_C$。以概率 $Q_D/S_C$ 走向子胞 $D$，得叶概率 $\nu_i$。若叶均为单站，
$$
   T_i=\sum_{C\ni i}\log(S_C/Q_C),\qquad
   \nu_i=(p_i/Q)e^{-T_i},\qquad
   D_{\rm KL}(\nu\Vert p/M)=\log(M/Q)-E_\nu T .
$$
写 $\widetilde b_i=\partial_{p_i}Q$。Jensen 给
$$
   \log(E/M)\ge E_\nu\log\widetilde b_i-D_{\rm KL}(\nu\Vert p/M).
$$
故若 $-E_\nu\log\widetilde b_i\le3 E_\nu T+C$ 即得精确三次幂。每一固定弱段中，三标外损失的按荷均值应为 $3P/Q$，而 $\log(S_C/Q_C)$ 主项为 $P/Q$。按胞荷下行避免另一次 Jensen 近等号损耗。尚要核对**不同路径上 $e$ 的局部化、切口随机化和停时截断**。原始条件在全源球上，递归子表梯度可能因删去外站而上升，不能原样转用。随机切口附近的放大形如 $(r/d(i,\partial C))^{C e^2}$，须按站质量或分荷流平均后支付；低梯度终端可将损失转成 (H) 的加法项。以上是方向及核对点，并非完成的精确幂证明。
