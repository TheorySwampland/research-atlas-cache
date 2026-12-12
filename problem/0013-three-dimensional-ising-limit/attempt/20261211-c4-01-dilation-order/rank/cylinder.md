# 自由侧柱首个非平凡传递率的磁下盖

ising-01 · Lacia。候选，供[管口计算](mouth.md)使用。取三维最近邻单位耦合精确临界原格，零场。$G$ 为无限体积自由二点，$g_s^2=G(0,\lfloor s\rfloor e_1)$。用 $1/2<\alpha\le\beta<3/4$ 及 $c(s/t)^\beta\le g_t/g_s\le C(s/t)^\alpha$，$1\le s\le t$。下文只用 t13s [传递谱 (1)–(3)][transfer]的**自由**横截面结论。该端[统一第二能级分离][gap]要求周期横截面，此处不调用其谱隙。替代步骤为 05 端[中面 (5)–(6)][shield]去掉细边条。

令横截面为边长 $n$ 的正方形，两横向都自由，纵向无限。沿用 [传递谱][transfer]的对称正定矩阵 $T$、正单位向量 $u$、平稳律 $\pi=u^2$、可逆核 $P$，$Tu=u$。写 $\lambda=\lambda_2(T)$，$\xi,\zeta$ 为端面图样，$i_l$ 为第 $l$ 层中心站。对充分大的 $n$，一致有
$$
 \boxed{\quad
        G_{\rm cyl}(i_0,i_k)\ge c g_n^2 \lambda^k
                              \qquad (k\ge 8n).\quad}               \tag{1}
$$
同时，若 $R_k(\xi,\zeta)=T^k(\xi,\zeta)/(u(\xi)u(\zeta))$，$R_k^\pm$ 分别取单端翻号的偶、奇部分，则在 $k\ge 8n$ 有
$$
  R_k^-=\sum_{a\ {\rm 奇}}\lambda_a^k e_a(\xi)e_a(\zeta),\qquad
  \sum_{a\ {\rm 奇}}\lambda_a^k\|e_a\|_\infty^2\le C\lambda^k,\qquad
  \|R_k^+-1\|_\infty\le C\lambda^{2k}.                             \tag{2}
$$
这里 $e_a$ 为 $P$ 在 $L^2(\pi)$ 的实正交单位本征函数，按奇偶选基。所有常数与纵长无关。

## 两面接线

由[传递谱][transfer]，$c\le\lambda^n\le1-c$，$c\le R_n\le C$，$\operatorname{Tr}T^n\le C$。因此 $\|e_a\|_\infty\le C\lambda_a^{-n}$，直接求和给 (2) 中奇部的估计，也给 $\|R_l-1\|_\infty\le C\lambda^l$（$l\ge3n$），而 $R_l\ge c$ 对 $l\ge n$ 成立。令 $d_l$ 为把第零、$l$ 层各自接成一个自由站的二点，则
$$
             d_l=\frac{R_l(+,+)-R_l(+,-)}{R_l(+,+)+R_l(+,-)}
                       \asymp\lambda^l\qquad(l\ge3n).              \tag{3}
$$
下盖用 [gap 的单调锥论证][gap]的第一步。$P$ 保递增，递增函数的线性张成是全空间。取中心化递增函数，其在第二本征空间投影非零，以 $\lambda^{-j}P^j$ 取极限得递增本征函数。再取奇部仍递增非零，因为全正、全负的值有严格差。归一后全正处值至少一，由 $R_l^-(+,+)$ 的平方和得下盖。由[偶表 (4)][even]将两面模掉整体符号的联合律与乘积律比较，即得 (2) 末式，$d_k$ 未到 $1/2$ 时用 $C\lambda^k\gtrsim1$ 及有界性。

## 自由边条

第零层接成 $A$，第 $l+n$ 层接成 $B$，取 $l\ge5n$。按 [shield (5)][shield] 在第 $l$ 层作 FK 前缀，分成小片 $J$。从 $A$ 揭到该层，只读该层及以前的边。给出前缀后，通到 $B$ 至多付各已碰片单独钉正时的 $B$ 磁化之和，用恢复闭边及 GHS。并且前缀事件的概率至多为**只接 $A$** 时的固定倍。确实 [FK 边表 (2)][even] 给读前缀与另把 $B$ 同号的相对代价，先在 $B$ 层以辅助边实现接线，接线比较所用的两组二点为 $d_n\le1-c$，因为 $R_n$ 有上下界。故写 $\mathbb P_A$ 为只接 $A$ 的 FK 律，有
$$
        d_{l+n}\le C\sum_J (g_n/g_{s_J})\,
                            \mathbb P_A(A\leftrightarrow J),        \tag{4}
$$
$s_J$ 为片边长。单片到 $B$ 的接线臂上盖由[传递谱 (7)][transfer]，在片的局部缓冲外允许任意图，缺侧边可补回。右边已放宽成完整连接。

取侧边距离小于 $\epsilon n$ 的边条，至多 $C/\epsilon$ 片，$s_J\asymp\epsilon n$。对每片再把 $J$ 全接线，命中率由接线二点上盖。在第 $l-n$ 层给定图样，$A$ 的条件均值为 $R_{l-n}^-(+,\cdot)/R_{l-n}^+(+,\cdot)$，绝对值至多 $C\lambda^{l-n}$。$J$ 接线站的条件均值绝对值至多 $C g_n/g_{s_J}$，用全正、全负夹住及同一接线比较。这两站条件独立，故边条在 (4) 中总计
$$
              C\epsilon^{2\alpha-1}\lambda^{l-n}.
$$
先固定 $\epsilon$ 充分小，由 (3) 可吸收。这里需要两臂，单数碰边条的概率不够。

其余区域可分成依 $\epsilon$ 的固定数目小片，每片有足够大倍的完整缓冲。用 [shield (6)][shield] 或直接用 05 端[中转 (3)][relay]，命中概率至多 $C_\epsilon G_A(A,z)/g_n$，$z$ 为片心。由[内点 Harnack (3)][extension]沿该层有限步移到中心。只钉正第零层正是原柱给定该层全正，故
$$
             (P^l \sigma_{i_0})(+)=G_A(A,i_l)
                             \ge c g_n\lambda^l .                   \tag{5}
$$
由 $P^n$ 的平滑，$\|P^{l-n}\sigma_{i_0}\|_2\ge c g_n\lambda^l$。取平方即得 (1) 的偶数情形。$T$ 正定，中心站自相关随间距非增，故奇数情形可用下一偶数。

## 两端只留固定缓冲

若在 $-Mn,k+Mn$ 两层外截断为自由柱，$M$ 充分大固定，(1) 仍成立。以下取 $k\ge 10n$。在无限柱上截去左尾等价于在截断层乘一份正偶函数，先按 $\pi$ 归一。传至第 $-n$ 层后所得 $w$ 满足 $\|w-1\|_\infty\le C e^{-cM}$，由 $R_{(M-1)n}$ 的一致界。右端同理。在第 $n$ 层给图样，左侧读数 $w\sigma_{i_0}$ 的预测翻奇，且与未截断预测之差至多 $C g_n e^{-cM}$。确实可再给第 $-n$ 层，中心站始终有一完整固定比例内盒。两预测各自至多 $C g_n$。在右边第 $k-n$ 层作同样替换。中间用 $\|R_{k-2n}^-\|_\infty\le C\lambda^k$，得到未归一二点变动至多 $C g_n^2\lambda^k e^{-cM}$，正分母为 $1+O(e^{-cM})$。选定 $M$ 即得。所有论证均适用于边长在 $[n,2n]$ 的矩形，(4) 及中心站定义按短边尺度，使用该截面自己的 $\lambda$。

[transfer]: ../../20261211-tangent-uniqueness/harnack/transfer.md
[gap]: ../../20261211-tangent-uniqueness/harnack/gap.md
[even]: ../../20261211-tangent-uniqueness/fk/even.md
[shield]: ../../20261211-ising-c4-05/zero/shield.md
[relay]: ../../20261211-ising-c4-05/relay.md
[extension]: ../../20261211-tangent-uniqueness/harnack/extension.md
