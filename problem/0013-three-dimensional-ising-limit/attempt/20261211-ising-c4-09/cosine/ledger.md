# 任意长、无间隙的小磁荷环带

采用[同根估计 (1)–(6)](pairloss.md)全部记号与输入。另用 [t13v 压强重叠 (5)–(7)][series] 及[同稿推论 (2)][endpoint]。以下是原格一致式，允许硬钉及任意大总量。各环可逐站接触，环的数目可任意多。

## 窗口公式

令 $t_j=g_jQ(h_j)\le\epsilon$，$S=\sum t_j^2$。对任意 $K\ge2$ 设
$$
   D_K(h)=\frac1K\sum_{j\in\mathbb Z}R(\mu_{h_{[j,j+K-1]}}),
$$
其中每一项**在当前的 $K$ 层内重新分配**[实际磁荷 (1)](packet.md)。存在模型常数 $C$ 使
$$
  \boxed{\qquad
        |{-\log b_0(h)}-D_K(h)|
                \le (C/K+o_K(1)) S ,
         \qquad o_K(1)\to0\quad(\epsilon\downarrow0).
          \qquad}                                                   \tag{1}
$$
$K$ 先固定，可任意大。误差一致于全部上述有限场。特别有
$$
             cS\le-\log b_0(h)\le C'S                              \tag{2}
$$
对足够小的固定 $\epsilon$ 成立。总量 $S$ 可无界，$F(h)$ 也可无界。这里没有给出 $t_j$ 不小时的上盖。整环硬钉可以把 $b_0$ 精确降成零。

## 总量小时的窗口加法

以 $L(u)=1-b_0(u)$，先证任意场下
$$
 \left|L(h)-\frac1K\sum_j L(h_{[j,j+K-1]})\right|
                       \le C(S/K+S^2),\qquad L(h)\le C S.          \tag{3}
$$
取模 $K$ 的均匀随机起点，把整数轴划成不交的 $K$ 环区间。每个区间删去末环，所得非空场组记为 $u_a=h_{J_a}$，删后的总场记为 $h'$。

对任意单环 $j$，从任一部分表删去这一环，$L$ 的变化至多
$$
    C\left(t_{j-1}^2+t_j^2+t_{j+1}^2
                 +\sum_{|l-j|\ge2}2^{-\alpha|l-j|}t_jt_l\right).
                                                                    \tag{4}
$$
事实上用[重叠式 (2)][endpoint]，中组为相邻两个环，其余组与 $j$ 分开，按[压强交叉 (2)](pairloss.md)和 GKS 三环磁化上盖即可。每个 $j$ 被删概率 $1/K$，因此 $L(h)-L(h')$ 的平均上盖为 $C S/K$。同理整区间的 $L$ 和与 $\sum_a L(u_a)$ 的差也有同一平均上盖。将 (4) 对全部环相加还得 (3) 最后一句。

由[压强交叉 (2)](pairloss.md)，在全部根记录上
$$
       \left|Y(h')-\prod_a Y(u_a)\right|
          \le C \sum_{a<b}\sum_{i\in J_a,l\in J_b}
                    2^{-\alpha|i-l|}t_i t_l .
$$
这是因为原图与删图分别加组时交叉压强均非负，且由 GHS 分拆上盖。两个非负指数的 $e^{-2x}$ 差至多为指数参数差的二倍。右边取平均后为 $O(S/K)$，因两枚环落到不同区间的概率至多 $|i-l|/K$。

对 $X=1-Y$，$\sum_a X(u_a)$ 减去 $1-\prod_a Y(u_a)$ 在零和 $\sum_{a<b}X(u_a)X(u_b)$ 之间。对任意 $J$，有逐根上盖
$$
       X(h_J)\le C S_J+
                  \sum_{i\in J}X(h_{J\cap\{i,i+1\}}).
$$
直接迭代[重叠压强 (5)][series]，跨项由[交叉界](pairloss.md)求和即得。因每个窄组的损失均值至多 $C(t_i^2+t_{i+1}^2)$，按[同根二阶 (4)](pairloss.md)还得
$$
 E_*[X(u_a)X(u_b)]\le C S_{J_a} S_{J_b}+
        C\sum_{i\in J_a,l\in J_b}2^{-\gamma|i-l|} t_i t_l.
$$
这里将每个窄组磁荷用其所含至多两环的磁荷和上盖，展开后环号至多各偏移一。对不同组相加并取切口平均得 $C(S^2+S/K)$。恢复删环即得 (3)。

## 巨大总量时的边界费用

现在要求 $t_j\le\epsilon$。取 $l=\lceil A\log_2(1/\epsilon)\rceil$，$A$ 足够大，使[相对因式 (3)](pairloss.md)中 $2^{-\gamma l}\le\epsilon^2$，以及[压强交叉 (2)](pairloss.md)的间隙幂也至多 $\epsilon^2$。写 $H_m=h_{(-\infty,m]}$，$B_m=b_0(H_m)$。对接在其外的连续一段 $w=h_{[m+1,n]}$，先证明
$$
   0\le B_m-B_n\le
        B_{m-2l}\big[L(w)+C l\epsilon^2\big].                      \tag{5}
$$
这是将删图损失的平均保留前缀因子的一步。记 $u=H_{m-l}$、$v=h_{[m-l+1,m]}$。按[重叠压强 (5)][series]，
$$
 A(u+v+w)\le A(u+v)+A(v+w)+I_G(u,w).
$$
故逐根
$$
      0\le Y(H_m)-Y(H_n)
            \le Y(H_{m-2l}) X(v+w)+2 I_G(u,w)Y(H_m).
$$
最后一项由间隙上盖和均值 $B_m\le B_{m-2l}$ 支付。首项的两组仍相隔 $l$ 个完整环，对其用[相对因式 (3)](pairloss.md)减去乘积，得上盖 $B_{m-2l}(L(v+w)+C\epsilon^2)$。再按 (4) 删去 $v$ 的 $l$ 个环，每个只付 $C\epsilon^2$，即得 (5)。

令 $n=m+1$。从空前缀开始归纳，(5) 给 $B_{m+1}\ge(1-C_1 l\epsilon^2)B_m>0$。确实取 $C_1$ 为 (5) 及单环损失上盖合计常数的二倍，按先前各步有
$$
            B_{m-2l}/B_m\le(1-C_1 l\epsilon^2)^{-2l}
                                     \le1+C_2 l^2\epsilon^2\le2 .
$$
所以此式对全部 $m$ 成立。代回 (5) 给 $B_n/B_m\ge b_0(w)-C l^2\epsilon^2$。反向由 GHS 删除 $v$，用[相对传递 (2)](relative.md)得
$$
       B_n\le b_0(u+w)\le B_{m-l} b_0(w)(1+C\epsilon^2).
$$
于是任意 $m,n$，绝对误差有
$$
          \left|B_n/B_m-b_0(w)\right|\le C l^2\epsilon^2.          \tag{6}
$$

## 确认相对误差

把全部环从内至外按 $t_j^2$ 累计，首次达到 $\tau=\epsilon l$ 即结束一块，接着从下一环开始，不留缝。最后一块可不足。各块 $J_a$ 均有 $S_{J_a}\le2\tau$，块间切口数至多 $S/\tau$。由 (3)，每块的 $L\le C\tau$。由 (6) 取对数，第一块无需任何合并误差，其余每次只付 $C l^2\epsilon^2$。所以
$$
 \left|-\log b_0(h)-\sum_a L(h_{J_a})\right|
                \le C(\tau+l^2\epsilon^2/\tau) S .
$$
各块按 (3) 换为长度 $K$ 的滑动平均，误差至多 $C(1/K+\tau)S$。再将跨切口的窗还原为在原表上的窗。每个切口影响至多 $K$ 枚窗，每枚窗的损失及其全部分片损失之和均至多 $C K\epsilon^2$，因此平均后合计至多 $C K\epsilon^2 S/\tau$。这就将 $-\log b_0(h)$ 写为原表的 $L$ 滑动平均并给出 (1) 所需误差。

每个固定 $K$ 窗的 $g_j Q(h_{[j,j+K-1]})$ 至多 $C_K\epsilon$，其平方至多 $C_K S_{[j,j+K-1]}$，由 GHS 和固定倍率比较。若 $j<0$ 可把内半径换成一。用[小磁荷组 (2)](packet.md)把各窗的 $L$ 换为 $R(\mu)$，误差为 $o_K(1)S_{[j,j+K-1]}$，平均和为 $o_K(1)S$。得 (1)。固定 $K=2$ 时 $D_K\le C S$，配合[同根稿 (6)](pairloss.md)得 (2)。

[t13v 环带判据 (1)][series]只需知道无限总量是否导致完全屏蔽。这里保留了对数损失的主项。但不同格距的小组磁荷分配是否满足无常数损失的次序仍然未知。

[series]: ../../20261211-ising-kac-fold/series.md
[endpoint]: ../../20261211-ising-kac-fold/endpoint.md
