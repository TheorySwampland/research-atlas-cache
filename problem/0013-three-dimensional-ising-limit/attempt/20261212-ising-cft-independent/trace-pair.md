# 真实偶热迹投向两枚独立最低带的乘积

采用[末段分解 (1)–(3)](last-step.md)，$\mathcal J_W$ 及 $J_{ij}$ 仍用[面读数 (3)](packet-frame.md)。$W=\lceil L^3\rceil$，格距误差约定见[三迹 (1)](second.md)。则有某个固定有限 $b$，
$$
 \boxed{\quad
   \frac{1}{W^2}
       \left|E_{W,R}(L)-
          \sum_{i,j\in\mathbb Z_W^2}\langle J_{ij},P_L J_{ij}\rangle\right|
                \le C(1+\log L)^b \frac{e^{-2mL}}{L^2}.
                     \quad}
 \tag{1}
$$
不需要 $\mathcal J_W$ 本身等距，不先求出偶扇区在有限柱上的能级。右边足以读取双粒子热迹中 $e^{-2mL}/L$ 乘任意有限次逆对数的项。

## 一次长段闭合

写 $s=C_1\log L$，$v=L-s$，两段格步取和恰为 $\ell_R$。在格上，(1) 的未除面积差为
$$
          e^{-2ms}\operatorname{Tr}
                    P_v^{\rm e} Q_W (e^{2ms}P_s^{\rm e}).
 \tag{2}
$$
确实按迹循环把两段移到一起，再用 $Q_W=1-\mathcal J_W\mathcal J_W^*$。有限格上没有迹类问题。所有后述操作只用实际面边际的核。

两条计价分别如下。

1. 若 $Q_W$ 之后出现二次核误差 $\mathcal E'$，由[偶根 (2)](second.md)，
   $$
       e^{-2ms}|\operatorname{Tr} P_v^{\rm e}\mathcal E'|
                     \le C L^{b_0}e^{-2mL}\|\mathcal E'\|_2 .
   $$
   这里 $b_0$ 与 $s$ 所用的 $C_1$ 无关。$Q_W$ 之前的核误差再乘 $C W^4$ 即够。
2. 若一份核 $K(x,y)$ 在各面只读至多 $N$ 个单位块，可直接用
   $$
        e^{-2ms}|\operatorname{Tr} P_v^{\rm e} K|
               \le C (1+N)^{b_1}\|K\|_\infty\,
                              e^{-2mL}/L^2 .
      \tag{3}
   $$
   这是在 $x,y$ 的积边际上，用 $P_v^{\rm e}$ 的核与 $K(y,x)$ 配对。前者投到实际需读的两片上恰为[局部密度 (1)](two-cross.md)的偶部，$N\le W^2$，$v\ge C\log(2+W^2)$。两端中心化与翻号偶投影可直接省掉。若按若干个 $V_a$ 展开，可逐一用[快速尾 (1)](packet-frame.md)再求和，半径的多项式损失均有余量。

在[末段 (1)](last-step.md)中先选择 $M>b_0+100$，由第一条可舍去该式的误差。以下在 $x$ 上作用 $Q_W$，最后才对 $y$ 居中。这不影响 (2)。下标 $\circ$ 表仅减 $x$ 均值。

## 一块项

对固定 $y$，$[D_i]_\circ$ 经 $Q_W$ 后，除了原项还须减去
$$
        \frac12\sum_{a,b} [V_a V_b]_\circ\,
                              \operatorname{cum}_x(V_a,V_b,D_i).
 \tag{4}
$$
第三阶累积量在 $\pi(dx)$ 下计算，因 $V_a,V_b$ 均为奇，这正是所需的两项配对差。对任意固定 $d>0$，有
$$
       |\operatorname{cum}_x(V_a,V_b,D_i)|
               \le C_d (1+r)^{b_d}
                            (1+\operatorname{diam}(a,b,i))^{-d}.
 \tag{5}
$$
直径取方块群上的周期最短距离，$r$ 见[末段稿](last-step.md)。确实直径 $D$ 大于 $C r$ 时，截两份 $V$ 至半径 $D/100$。余项用任意幂尾。按中心距 $D/4$ 连边，三个点可分两组，截断支撑间距至少 $cD$。由[同层估计 (2)](history.md)的有限柱版，把这两组的联合律换成积律，误差至多多项式乘 $e^{-cD}$。独立后混合累积量为零。$D$ 小时直接用 (2) 型的上确界。对每个 $y$ 一致，系数只读 $i$ 的 $2r$ 邻域内的 $y$ 资料。故 (4) 用 (3) 并先按 $a,b$ 求和，连原项在内，每个 $i$ 的费用至多
$C(1+r)^b e^{-2mL}/L^2$。

## 两块项中精确抵消两个配对

仍对固定 $y$，有
$$
 \begin{aligned}
    Q_W[F_i F_j]_\circ={}&
       [F_i F_j-(\mathcal P_W F_i)(\mathcal P_W F_j)]_\circ\\
       &-\frac12\sum_{a,b} [V_a V_b]_\circ\,
                           \operatorname{cum}_x(V_a,V_b,F_i,F_j).
 \end{aligned}
 \tag{6}
$$
四个变量在 $x$ 上都是奇的。展开四阶累积量，一项由中心化消去，另两项交换 $a,b$ 后相同，合计正好给第一行的乘积，没有额外因子。

第一行在积边际下的核二次范数至多 $C W^2(1+r)^b L^{-M}$。用[各单因子的主带误差 (3)](last-step.md)及 $\|\mathcal P_W F_i\|_\infty\le C W^2\|F_i\|_\infty$ 逐端替换即可。不需要 $y$ 上两个因子独立。故即使按所有 $O(W^4)$ 对求和，第一条计价仍可吸收。

第二行按 (5) 的证明有同样的上盖，把直径换成 $\operatorname{diam}(a,b,i,j)$。四点按 $D/5$ 连边仍不能全部连通，分组后任一混合累积量都为零。系数只读 $i,j$ 附近至多 $C(1+r)^2$ 个 $y$ 块。用 (3) 后取 $d$ 充分大，每个固定 $i$ 可将 $a,b,j$ 三个位置全求和，代价仍为 $C(1+r)^b e^{-2mL}/L^2$。这里要先作 (6) 的配对消除，只对每个乘积用两腿界会多出一个面积因子。由 $r=O(\log L)$ 得 (1)。
