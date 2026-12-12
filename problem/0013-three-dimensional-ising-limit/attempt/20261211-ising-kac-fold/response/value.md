# 弥散磁荷的相对三次变分公式

本页采用 09 端的[三次变分 (1)–(5)][value]的能量表达、[停胞 (1)–(4)][stop]以及[径向导数稿 (2)–(5)][power]的极端子表法，并用本端[原格容量 (1)][pack]。给出另一条独立于[矩形树](tree.md)的候选推导。改进在于小量是**实际局部荷**，误差按**实际总磁荷**计。允许总质量远大于磁荷。以下固定三维最近邻单位耦合、精确临界零场无限自由态，另加的场均为读数用的局部倾斜。

## 原格版本

$H$ 为非空有限支撑站表，$p_i=\tanh h_i\in(0,1]$，$Q(h)$ 为原格远端磁荷。$p_i=1$ 表示硬钉。写 $g(r)^2=G(0,\lfloor r\rfloor e_1)$，$\rho(i,j,k)$ 为原格[三标核][stretch]，定义
$$
 \begin{aligned}
   A(v)&=\tfrac16\sum_{i,j,k\text{ 不全相等}}\rho(i,j,k)v_iv_jv_k,\\
   \mathcal V(p)^{-2}
        &=\min_{v\ge0,\ \sum_i v_i=1}
              \left\{\sum_{i\in H}v_i^3/p_i^2+2A(v)\right\}.
 \end{aligned}
$$
变量只在 $H$ 上。刻意丢弃三标全同的项，使单站值恰为 $p_i$；两枚重合的项保留。若不同站的最大范数间距至少 $L$，且
$$
                e=\sup_{x,\,s\ge L}g(s)Q(h_{B_s(x)}),
$$
则有
$$
    \boxed{\qquad Q(h)=(1+o(1))\mathcal V(p)
                          \quad (L\to\infty,\ e\to0).\qquad}       \tag{1}
$$
同一误差适用于任意非空子表及任意更弱的非负场。单站表的 $L$ 可任选。此处没有假定格上 $A$ 凸。

## 常数比较与极小方向

写 $V=\mathcal V(p)$。若 $v$ 为任一极小方向，置 $w=Vv$。由三次齐次性和正坐标上的驻点方程，
$$
  \frac{w_i^2}{p_i^2}+\tfrac23\partial_i A(w)=1
                  \qquad(w_i>0),\qquad \sum_i w_i=V .
$$
故 $0\le w\le p$，对每个子表 $D$ 有
$$
            w(D)\le V_D,\qquad V_D=\mathcal V(p\mathbf1_D).        \tag{2}
$$
事实上将上式乘 $w_i$ 并在 $D$ 上相加后，删去 $A$ 的外部贡献，只能减小左端；用 $D$ 上的最小单位质量代价即得 $w(D)^3/V_D^2\le w(D)$。零表置 $V_D=0$。

还有两侧常数比较 $V_D\asymp Q_D$，常数一致。按[全几何四点 (2)][growth]送远，三标直径 $l\ge1$ 时 $\rho\asymp g(l)^2$。故在 $w_i>0$ 处
$$
       \sum_{n\ge0}g(2^n)^2 w(B_{2^n}(i))^2
                   \le C(\partial_i A(w)+w_i^2)\le C
$$
用滑动幂及重合补项。移至最近支撑站得全部中心上盖。将 $w$ 乘小常数，用[容量 (1)][pack]得 $V\le C Q$。反过来用该容量的任一可行质量 $m$ 试算，$m\le p$，且 $2A(m)\le C\sum_i m_i$，归一后得 $V\ge c\sum_i m_i$。这证明比较，子表同理。

## 停止切割

固定小 $\tau>0$，下文 $o(\tau)$ 指先送 $L\to\infty,e\to0$，再送 $\tau\downarrow0$，按此顺序除以 $\tau$ 趋零。采用[停胞稿][stop]和[径向稿][power]的同一切割，重述所需性质。对 $i\in H$ 置
$$
     T_i(r)=\sum_{n\ge0}[g(2^nr)Q(h_{B_{2^nr}(i)})]^2,
\qquad s_i=\min\{2^n L:n\ge0,\ T_i(2^n L)\le\tau\},
\qquad r_i=\min_{j\in H}(s_j+|i-j|).
$$
则 $r_i\ge L$ 且一阶 Lipschitz，$T_i(r_i)\le C\tau$，在 $T_i(L)>\tau$ 时有 $T_i(r_i)\ge c\tau$。按随机平移二幂格网在每个非空胞边长首次不超过胞内 $r_i$ 最小值的 $1/10$ 时停止。记末胞为 $D$、含 $i$ 的为 $D(i)$，则边长在 $r_i/22$ 和 $r_i/10$ 之间。所有 $T_i(L)\le\tau$ 的点必独自成胞，称为低势点。

令 $\mu=\mu_h$ 为[磁荷分配][packet]，其总质量 $Q=Q(h)$。对三标直径 $l$，设 $\chi=\mathbf1_{2l\ge\max(r_i,r_j,r_k)}$。称 $A^*$ 为 $A$ 加此截断，$P=A^*(\mu)$。有
$$
    \begin{aligned}
       0\le P&\le C\tau Q,\qquad
              P\ge c\tau\mu(\{i:T_i(L)>\tau\}),\\
       \mathbb E\left|S-Q-P\right|&=o(\tau)Q,
                     \qquad S=\sum_D Q_D .                         \tag{3}
    \end{aligned}
$$
第二行及上下盖分别用[停胞 (3)–(4)][stop]在[低势点修改][power]后的版本。硬钉若涉及分配，按相等的大实场同步截断。固定每张有限表和停胞几何，先送截断到无穷，外势上盖对截断表保持，高势下盖在极限表应用。以下只用这份分配的总质量、$\mu(D)\le Q_D$ 及 (3)。

## 截断代价的两项比较

以 $A^\times$ 表 $A$ 中三标不全在同一末胞的部分。凡 $\chi=1$ 都属于此部分，所以 $A^\times\ge A^*$。以下只在满足 $S=Q+P+o(\tau)Q$ 的网格上使用。

一、在满足下文 (5) 的附加条件时，设非负表 $z$ 的胞质量按固定倍受 $Q_D$ 上盖，且 $\sum_D|z(D)-Q_D|\le C\tau Q$。则
$$
                        A^*(z)=P+o(\tau)Q .                        \tag{4}
$$
先说明估计中不需要 $z$ 在胞内的平滑性。$r_i$ Lipschitz，使 $l$ 级、$\chi=1$ 且首标为 $i$ 的另两标所在胞均在 $B_{Cl}(i)$ 内；此时 $l\ge r_i/2$。将每胞 $Q_D$ 分成 $\mu(D)$ 与余量时，不宜只付全局余量。

具体地，记 $\mu^{\rm sep}=\sum_D\mu_{h_D}$。由[外部损失 (1)–(2)][exterior]，对每枚 $j$ 有
$$
       \frac{\mu^{\rm sep}(j)}{\mu(j)}
        \le\exp\{C\tau+C e^2(1+\log_+(r_j/d_j))\},
$$
$d_j$ 为距胞外其它支撑的距离，$\Pr(d_j<v r_j)\le Cv$。因此
$$
       \mathbb E\sum_j(\mu^{\rm sep}(j)-2\mu(j))_+=o(\tau)Q.
$$
下文 (4) 的第一种应用要求
$$
      z(B_l(i))\le C Q(h_{B_{Cl}(i)})
                \quad(l\ge r_i/2)                                \tag{5}
$$
。若原表不满足 (5)，上面的总量估计单独不足。下文第一种应用本身满足 (5)，第二种将用期望和截断补齐。

对满足 (5) 的表，三次核在每个首标处对另两槽的积分至多 $C\tau$，直径至多 $N r_i$ 的部分至多 $C_N e^2$，由 $T_i(r_i)$、全几何上盖和滑动幂即得。逐胞把 $z$ 与 $\mu$ 删到公共胞质量，费用 $O(\tau^2 Q)$。在各胞内耦合，两组三标若直径超过 $N$ 倍最大 $r_i$，两边截断均为一，用[碰撞连续性][stretch]得核的相对变化一致为 $o_{N\to\infty}(1)$（先送 $L\to\infty$）。其余项用刚才 $C_N e^2$，也适用于耦合后才变成近距的项，因为移动量不超过胞径。得到 (4)。

二、为给出 $Q/V$ 的上盖，需用
$$
        z|_D=\frac{Q_D}{V_D}w^D,                                  \tag{6}
$$
$w^D$ 为 (2) 的各子表极小质量。因此 $z(D)=Q_D$ 且 $z|_D(F)\le C Q(h_{D\cap F})$。在随机切割上可同时取得
$$
                       A^\times(z)\le P+o(\tau)Q .                \tag{7}
$$

证明 (7)。在每个末胞内将 $z$ 的质量移到 $\mu^{\rm sep}$，总量相同，可任意耦合。先看 $l\ge\max r_i/2$ 的三标，最大值取该三标的三份半径。移动后，三份半径分别可比，直径改变至多 $\max r_i/5$。若 $l\ge N\max r_i$，移动后仍有 $\chi=1$，核相对改变量不超过 $o_{N\to\infty}(1)$。若 $\max r_i/2\le l<N\max r_i$，移动后直径仍介于最大半径的两个固定倍之间。对任意三标，前述外部损失和距离尾界由 Hölder 给
$$
       \mathbb E\prod_{x=i,j,k}\mu^{\rm sep}(x)
               \le (1+C\tau+C e^2)\prod_{x=i,j,k}\mu(x).
$$
所以第一部分在期望中至多是 $(1+o_N(1)+C\tau+Ce^2)P$，第二部分至多 $C_N e^2 Q$，按移动后半径最大的那一标分组即可。这避免 (6) 对所有大球的点态要求。

再看跨胞但 $l<\max r_i/2$ 的三标。固定半径最大的首标 $i$，其余两点在 $B_{r_i/2}(i)$，该球碰到的末胞只有固定数目，因为各自包含一枚距 $i$ 至多 $r_i/2$ 的支撑点，故胞径可比于 $r_i$，且内部互不相交。由 (6) 的子表上盖，任意 $L\le s\le r_i/2$ 有 $z(B_s(i))\le C Q(h_{B_s(i)})$。跨胞要求 $l\ge d_i$，按直径分二幂层，总费用至多
$$
                 C e^2\sum_i z_i(1+\log_+(r_i/d_i)).
$$
这里 $z$ 依赖网格，须另外证明和式期望为 $O(Q)$。对 $0<v<v_0$，在每枚胞 $D$ 中取 $F_D=\{i\in D:d_i\le v r_i\}$。令 $N_D$ 为 $F_D$ 到 $v$ 倍胞边长以内的全部支撑点（可在 $D$ 外）。有
$$
       z(F_D)\le C Q(h_{F_D})\le C v^{-Ce^2}\mu(N_D).
$$
后式沿 $h_{F_D}$ 积梯度，在有无 $h_{H\setminus N_D}$ 时，梯度之比按[外部损失 (1)][exterior]至多 $C v^{-Ce^2}$；若距离下限小于 $L$ 则取 $L$。加入该外场时的荷增量至多 $Q(h)-Q(h_{H\setminus N_D})\le\mu(N_D)$。各 $N_D$ 的重数有固定上盖，因为碰到同一支撑点时相应胞径均可比于该点的停止半径。又 $j\in N_D$ 即有 $d_j\le C v r_j$，因为 $j$ 在 $D$ 内时可用 $F_D$ 外侧邻点，$j$ 在 $D$ 外时直接用 $F_D$ 本身。因此
$$
            \mathbb E\sum_{i:d_i\le v r_i} z_i\le C v^{1-Ce^2} Q.
$$
积分给出所需对数上盖。

上述计算实际控制了 $(A^\times(z)-P)_+$ 的期望为 $o(\tau)Q$。因为远距部分去掉 $\mu^{\rm sep}$ 的增量后逐项由 $P$ 控制，而该增量非负、均值至多 $O(\tau+e^2)P$。故可和 (3) 同时选择一张网格，得 (7)。

## 被迫出现的外部三次项

若 (1) 在某一侧失败，在每张表的所有非空子表中极大化 $V/Q$ 或 $Q/V$，保留极大者，极值记 $a\ge1+\delta$。各子表继承间距与局部荷上盖。仍有 $a\le C$。低势点的 $Q_D=V_D=p_i$。若极大的是 $V/Q$，则
$$
     aQ=V\le\sum_D V_D
                 \le a S-(a-1)\sum_{\rm low}p_i .
$$
若极大的是 $Q/V$，则要先估计 $\sum_D V_D$。取各胞 $w^D$ 合并作试验。其跨胞三次项至多 $C A^\times(z)=O(\tau)Q$，由两侧常数比较及 (7)。令 $T=\sum_D V_D\asymp Q$，归一后给
$$
     V^{-2}\le T^{-2}+O(\tau)/Q^2,\qquad
     T\ge S/a+(1-1/a)\sum_{\rm low}p_i .
$$
因此两种情形下 $\sum_{\rm low}p_i=O_\delta(\tau)Q$。由 (3) 均得
$$
                        c\tau Q\le P\le C\tau Q.                 \tag{8}
$$

## 比值排除

先设 $a=V/Q$。用 $z=w/a$，其中 $w$ 是整表极小质量。由 (2) 有 $z(D)\le Q_D$、$\sum z=Q$，且任意球上 $z(B)\le C Q(h_B)$，故 (5) 成立。由 (4)，$A^\times(z)\ge P-o(\tau)Q$。分别在每胞内优化单位质量代价，给
$$
 \begin{aligned}
    \frac1{a^2 Q^2}
       &\ge\sum_D\frac{(z(D)/Q)^3}{V_D^2}
                                    +\frac{2P}{Q^3}-o(\tau)/Q^2\\
       &\ge\frac1{a^2 S^2}+\frac{2P}{Q^3}-o(\tau)/Q^2 .
 \end{aligned}
$$
末步用 Hölder 及 $V_D\le a Q_D$。代入 $S=Q+P+o(\tau)Q$ 得 $0\ge 2(1-a^{-2})P/Q-o(\tau)$，与 (8) 矛盾。

若 $a=Q/V$，用 (6) 的 $z/S$ 试验。每胞的代价恰是相应单位最小值乘分到质量的立方。由 (7) 和 $Q_D\le a V_D$，
$$
      \frac{a^2}{Q^2}
            \le \sum_D\frac{(Q_D/S)^3}{V_D^2}
                              +\frac{2(P+o(\tau)Q)}{S^3}
            \le \frac{a^2}{S^2}+\frac{2P}{Q^3}+o(\tau)/Q^2 .
$$
于是 $0\le 2(1-a^2)P/Q+o(\tau)$，再次矛盾。证明 (1)。

## 实际切线

取任一实际磁切线 $X$ 的任意正倍数，非负有界紧支密度 $h\ne0$，写
$$
 \begin{aligned}
     A_X(v)&=\tfrac16\iiint\rho_X(i,j,k)v(i)v(j)v(k)\,di\,dj\,dk,\\
     V_X(h)^{-2}&=\inf_{\int v=1,\ v\ge0}
               \left\{\int v^3/h^2 + 2 A_X(v)\right\}.
 \end{aligned}
$$
零分母只允许零分子。若 $e_X(h)=\sup_{x,s>0}g_X(s)Q_X(h_{B_s(x)})\to0$，密度和切线均可变化，则
$$
              \boxed{\qquad Q_X(h)=(1+o(1)) V_X(h).\qquad}         \tag{9}
$$

说明从原格传递的细节。固定切线、密度、正整数 $L$。取给出切线的格宽分母 $R$、磁单位 $u_R$，满足 $u_R^2G(0,\lfloor Rx\rfloor)\to K_X(x)$。先把每枚边长 $L/R$ 格胞内的输入总质量乘 $u_R$ 集中到该格胞角点，作真实剂量 $h_i^R$。$L$ 固定，最大剂量趋零，$p_i^R=\tanh h_i^R=h_i^R(1+o(1))$ 一致。与连续 $h$ 对应的磁窗二次差趋零，直接用远对角一致收敛和近对角 $C|x-y|^{-2\beta}$ 控制非同站项，同站总费用 $O_{h,L}(u_R^2/R^3)$。用 Wick 和固定大盒的磁荷算子一次界，得 $Q(h^R)/u_R\to Q_X(h)$。上述操作可同时用于任一固定球限制。对全体球，半径在固定正紧区间内先取有限球网夹逼，或用均匀薄壳质量和 $Q$ 的质量 Lipschitz 性；极小半径由 $g(r)Q\le C_h (r/R)^{3-\beta}$（$L\le r\le R$），巨大半径由质量上盖和滑动幂。因此原格 $e$ 的上极限至多 $C e_X(h)$。

$\mathcal V(p^R)/u_R$ 的同一极限是 $V_X(h)$。确实用极小方向的质量 $w_i$，由 (2) 前的方程有 $w_i\le p_i^R$。将 $w_i/u_R$ 在对应格胞内按 $h$ 比例摊开，对应密度至多 $h$。局部三次代价与格上的 $\sum w_i^3/(u_R (p_i^R)^2)$ 之比趋一。三标项用[全几何比较][growth]、[固定位置传递及碰撞][stretch]，非全同格胞的核在摊开后由 $C_L\operatorname{diam}^{-2\beta}$ 支配，原格核乘 $u_R^2$ 在三点互异处趋于 $\rho_X$。全同格胞内连续积分的遗漏也趋零。由此在连续变分式用摊开质量试验得一个方向。反向取[连续极小方向][value]的最优质量密度 $w\le h$，按格胞聚合，用 Hölder 上盖聚合局部代价，核项同前。等价地两边均用 $\sup_{w\ge0}\{3|w|/2-\tfrac12\int w^3/h^2-A_X(w)\}$ 及其离散式，避免对小质量作除法。由三次齐次性，优化沿射线的倍数即得这些等价表达。最后逐个固定 $X,h$ 后选任意 $L\to\infty$ 和足够大的 $R$，若 (9) 失败，便构成 (1) 的反例。

[handoff]: ../../20261211-ising-c4-09/audit/handoff.md
[value]: ../../20261211-ising-c4-09/deform/value.md
[stop]: ../../20261211-ising-c4-09/cosine/stopping.md
[power]: ../../20261211-ising-c4-09/audit/power.md
[pack]: ../packing.md
[stretch]: ../../20261211-ising-c4-09/cosine/stretch.md
[growth]: ../../20261211-ising-c4-09/growth.md
[packet]: ../../20261211-ising-c4-09/cosine/packet.md
[exterior]: ../../20261211-ising-c4-09/cosine/exterior.md
