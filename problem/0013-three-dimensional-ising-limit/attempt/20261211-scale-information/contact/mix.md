# 首根有余量时，任意穿源的两点比在远处趋于一致

ising-max-04（t180），Lacia。候选。用[乘法估计 (1)–(4)](route.md)、[两圈与三圈命中 (1)–(4)](transit.md)、[选择源标与体标 (1)–(6)](active.md)。本页取题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的任意实际磁切线及其正倍数。沿用各稿的候选输入，特别有 09 的逐站微分、01 的二阶删根、05 的点传递、同 09 合作的共同外标和一层估计。

## 结论

$v$ 为非负有界紧支体窗，$F(v)\le1-d$，$0<d<1$。在最大范数下取 $x,y\in Q_r(o)$，$z,w\notin Q_R(o)$。有
$$
 \boxed{\qquad
   \lim_{R/r\to\infty}\ \sup
      \left|\log\frac{\Gamma_{xz}(v)\Gamma_{yw}(v)}
                         {\Gamma_{xw}(v)\Gamma_{yz}(v)}\right|=0 .
 \qquad}                                                           \tag{1}
$$
上确界对上述全部数据，包含 $v$、场和四标。允许点在源中，也允许外标距离没有共同上盖。$\Gamma_{ij}=-D_iD_j\log M$。任意一枚外标可以换成无穷远的磁标，即
$$
          \frac{\Gamma_{xz}(v)}{\Gamma_{yz}(v)}
                   =\frac{h_x(v)}{h_y(v)}\,[1+o_d(1)] .             \tag{2}
$$
确实先固定所有数据，将 (1) 对第四枚外标乘一份远体概率再积分，用 09 [小球 (6) 后](../../20261211-ising-c4-09/projection/jump.md)（81d5246e）的远标传递即可。(1)–(2) 也直接允许四处各自用非负窗平均，以交叉相乘的形式积分。不同场之间尚无这些结论。

## 反证列一定有许多标记

设 (1) 不成立，沿一列绝对对数比至少为 $\delta>0$。记 $p$ 为四种端点对中的一种。在 $32r$ 与 $R/32$ 之间取最大整段二幂圈 $I$，写 $n$ 为圈数。按乘法估计 (4)，存在固定正整数 $k$ 和 $\eta>0$，每 $k$ 枚连续圈中至少一枚有
$$
                    g(s)v(Q_{2s}\setminus Q_s)\ge\eta ,
$$
否则该段用作 (4) 的空带即可违反 $\delta$。由[截顶势 (3)](moment.md)（f2248b16）和 $J(a)\ge|a|$，在孤立该段时有 $\log h_o(v|_I)\ge c_* n$，其中 $c_*>0$ 可读 $\delta$。故适用选择稿 (3)–(6)。

## 稀选同一比值的圈

固定 $0<\epsilon<1$，先不令它趋零。取选择稿给出的许多圈，圈序按由内至外，$P_m,B_m$ 分别为第 $m$ 圈的所选源集与体集。对任意两圈 $m<l$、$i\in P_m\cup B_m,j\in P_l\cup B_l$，考虑
$$
                 K_{ij}^{xz}
                  =\frac{\Gamma_{xz}\Gamma_{ij}}
                          {\Gamma_{xj}\Gamma_{iz}},
$$
其它三对同样。由选择稿 (5)，同一对圈中单换 $i$ 或 $j$，上述对数的改动至多 $\epsilon$。由乘法估计 (2)，这四个比值都落在固定正紧段。对每对圈，在各圈选任一点作代表，按四个对数所在的宽 $\epsilon$ 格同时着色。用有限 Ramsey 定理取同色子列，圈数仍趋无穷。这里只用对每一固定颜色数和固定目标长度的有限阈值，允许取出的圈数增长任意慢。

因而每一行各有四个 $K_p\asymp1$，满足在所有选中的不同圈 $m<l$ 上
$$
                |K_{ij}^p-K_p|\le C\epsilon .                      \tag{3}
$$
$C$ 及正紧段不读 $\epsilon$。以下取前 $N$ 圈和后 $N$ 圈，$N\to\infty$。所有圈的间隔倍率及至内外标的倍率均趋无穷。

## 只在后半重复

暂固定 $p$。在相应的重权双流根律，$T_j$ 按两圈命中稿 (1) 归一，$S_m$ 取 $B_m$ 上 $T_j$ 的体积平均。令
$$
          S=\frac1N\sum_{m=N+1}^{2N} S_m .
$$
由两圈命中稿 (1)–(3)，
$$
    E S=1,\qquad E S^2\le C+o_\epsilon(1).
$$
同一个根用来读所有圈。对任意前半 $i\in P_m$，$m\le N$，有
$$
 \begin{aligned}
    E T_i S &= K_p+O(\epsilon)+o_\epsilon(1),\\
    E T_i S^2 &\le K_p^2+C\epsilon+o_\epsilon(1),\\
    E T_i(S-K_p)^2 &\le C'\epsilon+o_\epsilon(1).
 \end{aligned}                                                       \tag{4}
$$
第一行是两圈主项，第二行中不同两枚后圈按顺序应用三圈上盖。相同后圈的贡献只需命中稿 (3)，总计 $C_\epsilon/N$。第三行展开平方并用 $E T_i=1$。这里 $o_\epsilon(1)$ 始终先固定 $\epsilon$ 再送行号。有限图读这些式子时，先取每行实现格和自由盒足够大，使所用误差趋零；读数可按每份固定标签积分。前半源集从未用作重复的两枚后圈。

## 用前半的实际剂量去掉权

设 $u$ 为 $v$ 限制到前 $N$ 个 $P_m$ 的并，写 $r_m$ 为相应内半径。记
$$
      Y=\int\Delta_i\,du(i),\qquad
            D=\sum_{m=1}^N g(r_m)v(P_m).
$$
按选择稿 (1)、(4) 及其关于 $M,c_1$ 的加强，
$$
           D\ge c_\epsilon N,\qquad
           E Y\ge c_1 D/2,\qquad
           \operatorname{Var}Y\le C N^{2-2\xi}.
$$
关键是 $c_1$ 不依赖 $\epsilon$。又 $b_i(r_m)\le M$，故 $\sqrt{A_i}\le C g(r_m)$，$C$ 不读 $\epsilon$。于是用两圈命中稿 (1) 和 (4) 有
$$
 \begin{aligned}
    |E[Y(S-K_p)]|
       &\le\int \sqrt{A_i}\big[E T_i (S-K_p)^2\big]^{1/2}\,du(i)\\
       &\le [C\sqrt{\epsilon}+o_\epsilon(1)]D .
 \end{aligned}                                                       \tag{5}
$$
另一方面，$|\operatorname{Cov}(Y,S)|\le C N^{1-\xi}=o_\epsilon(D)$。因 $E S=1$，(5) 给
$$
                         |1-K_p|\le C\sqrt\epsilon+o_\epsilon(1).
$$
这一步只用了源标上的 $\Delta_i$ 线性积分浓缩，不要求按该源平均的 $T_i$ 本身有一致二阶矩。

最后固定任意两枚所选圈的代表 $i,j$。约去四式的中间标恰得
$$
           \frac{\Gamma_{xz}\Gamma_{yw}}{\Gamma_{xw}\Gamma_{yz}}
                =\frac{K_{ij}^{xz}K_{ij}^{yw}}
                        {K_{ij}^{xw}K_{ij}^{yz}} .
$$
由 (3) 和刚得的估计，先送行号再令 $\epsilon\downarrow0$，与 $\delta$ 矛盾，证毕。

(1) 目前没有幂速率，常数依赖固定的首根余量，亦未把同场远端的相对误差直接当作两场间首根次序的严格性。
