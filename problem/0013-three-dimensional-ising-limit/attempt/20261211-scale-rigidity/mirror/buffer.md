# 清洁盒中用本站虚磁化控制热插入

本页将 05 端[全正相位 (1)–(2)][barrier]的上盖改成**局部单站**的上盖。主要输入为该端的[复鞅差 (1)、(3)–(5)][martingale]、[正钉覆盖 (1)][cover]及[中转 (2)–(3)][relay]，t16x [有序图样 (1)][order]，t16v [偶混合 (2)][mix]、[热首项 (1)–(2)][rank]和[双臂准乘 (2)][product]。本轮已逐段查看 05 端的三份新稿，未独立通审更早的输入。按这些候选前提使用。

## 设定

在题定三维单位最近邻精确临界零场无限自由格上，取非负有限支撑站表 $v$，$W=\sigma(v)$。在 $0\le u\le t$ 假设 $M(u)=E e^{\mathrm i u W}>0$。用 $Q_R(x)$ 表半宽 $R$ 的最大范数格盒，下文 $R\ge1$ 取整数。设 $Q_R(i)$ 中没有源。对于其中任意站集 $A$，记
$$
 \begin{gathered}
    L_A+\mathrm i U_A=E[e^{\mathrm i t W}\mid\sigma_A]/M(t),\\
    \Phi_A=\arg(L_A(+)+\mathrm i U_A(+)),\qquad
    D_A=\partial_t\Phi_A .
 \end{gathered}
$$
相位从零起提升，$+$ 指全正条件。以下函数及导数均在剂量 $t$ 计算。记
$$
 q_x=E[\sigma_x\sin(tW)]/M(t),\qquad w_x=\partial_t q_x,\qquad
 B_F=-\operatorname{Cov}(F,\cos(tW))/M(t).
$$
记 $g_s^2=G(0,\lfloor s\rfloor e_1)$，$P(s,R)$ 为[双臂稿][product]的归一双臂。只用固定倍径比较、准乘及 $g$ 的滑动幂。$\ell$ 和 $\mathscr L$ 分别为原格的远端磁荷与热荷，最近邻自旋积的热荷为一。$e_i$ 表从 $i$ 沿第一轴正向的一条最近邻边上的自旋积。$C,c,\gamma$ 为统一正常数，可逐式改变。

## 结论

假设 $\Phi_{Q_R(i)}\le b_0$，其中 $b_0>0$ 为充分小的绝对模型常数。存在固定 $\rho>0$，使 $A\subset Q_{\lfloor\rho R\rfloor}(i)$ 时
$$
 \boxed{\quad
         \Phi_A\le C q_i/g_R,\qquad
             D_A\le C w_i/g_R .
       \quad}                                                       \tag{1}
$$
对距离 $l=|x-i|_\infty\le\rho R$ 的站还有
$$
  |q_x-q_i|\le C(l/R)^\gamma q_i,\qquad
  |w_x-w_i|\le C(l/R)^\gamma w_i.                                  \tag{2}
$$
无需两份右端有任何下界。若仅已知 [05 清环 (1)][barrier]的假设，在该环中固定比例的小盒可用本稿，只须减小原稿的 $c_*$。相位的假设是对整个盒，不是对各站分别要求。

设实偶函数 $F$ 只读 $Q_s(i)$，$1\le s\le cR$。对 $k=0,1$，分别置
$$
                 a_0=q_i^2/g_R^2,\qquad a_1=q_iw_i/g_R^2.
$$
则
$$
 \boxed{\begin{aligned}
     |\partial_t^k B_F|
       &\le C P(s,R)a_k E|F|,\\
     |\partial_t^k(B_F-\mathscr L(F)B_{e_i})|
       &\le C (s/R)^\gamma P(s,R)a_k E|F|.
 \end{aligned}}                                                     \tag{3}
$$
特别当 $F=\sigma_i\sigma_j$，$1\le l=|i-j|_\infty\le cR$ 时，
$$
 \boxed{\begin{aligned}
      0\le\partial_t^k B_F
           &\le C g_l^2 P(l,R)a_k,\\
      |\partial_t^k(B_F-\mathscr L(F)B_{e_i})|
           &\le C(l/R)^\gamma g_l^2 P(l,R)a_k .
 \end{aligned}}                                                     \tag{4}
$$
因此即使 $w_i$ 很小，余项中也没有以远端磁荷导数换掉它。第一行的非负性用 t16w [逐键删图 (2)–(3)][delete]。

## 局部相位

以下先取 $0<b\le1/32$，假设 $\Phi_{Q_R(i)}\le b$，最后统一选小。所有估计先在充分晚的自由盒并留严格余量，或按 [05 端的耗尽说明][barrier]逐个固定集传到原格。由[正钉覆盖][cover]和相位单调，内任意子集的相位均不超过 $b$。以下用 [05 复鞅差][martingale]，在任一站集 $S$ 上同时有
$$
  \begin{aligned}
    &U_S,\quad H_S=\partial_t U_S+K b D_S U_S
                 \quad\text{中心化且递增},\\
    &\|U_S\|_\infty\le C b,\qquad
                 (\partial_t U_S)(+)\ge cD_S,\qquad L_S(+)\asymp1 .
  \end{aligned}                                                     \tag{5}
$$
$K$ 为该稿常数。

若 $S=\partial Q_r(x)$，盒含于清洁盒，记 $P=Q_{\lfloor\alpha r\rfloor}(x)$，$\alpha$ 固定充分小，$r$ 足够大。给定 $S$ 后，源和 $P$ 内部条件独立，故 $U_P,\partial_t U_P$ 分别为 $U_S,\partial_t U_S$ 给定 $P$ 的条件期望。对 (5) 的两枚递增函数用 [05 中转 (3)][relay]，给定 $P$ 全正，便有
$$
 \begin{aligned}
     \Phi_P&\le C E[U_S\mid P+]\le C q_x/g_r,\\
     D_P&\le C E[H_S\mid P+]
             \le C(w_x+K b D_S q_x)/g_r,\\
     q_x&\le C b g_r .
 \end{aligned}                                                      \tag{6}
$$
第一行用 $U_P(+)=L_P(+)\tan\Phi_P$。第二行第一步用 $E[U_S\mid P+]\ge0$。其中 $\operatorname{Cov}(\sigma_x,H_S)=w_x+K b D_S q_x$ 是精确式，$K b D_S$ 在该式固定，并未对它求导。第三行用盒心在给定 $S$ 下的磁化绝对值至多 $C g_r$。一切协方差在原零场取值。

## 消去外层导数

只用 (6) 还会留下 $D_S$。为此令 $x$ 遍取 $Q_R(i)$，
$$
        d_x=1+R-|x-i|_\infty,\qquad P_x=Q_{\lfloor\delta d_x\rfloor}(x),
$$
$\delta$ 为固定小常数。取 $d_0$ 足够大，$d_x\ge d_0$ 时令 $r=\lfloor d_x/4\rfloor$，$S_x=\partial Q_r(x)$。可先按 (6) 选择 $\alpha$，再固定 $\delta$，使 $P_x\subseteq P$。当 $d_x<d_0$ 希望 $P_x$ 为单站。可先按 (6) 的最小 $r$ 以及下文移动一步所需的 $d_0$ 选 $d_0$，再将 $\delta<1/d_0$ 固定。于是
$$
 D_{P_x}\le C w_x/g_{d_x}+C b^2 D_{S_x}\quad(d_x\ge d_0),\qquad
 D_{P_x}\le w_x\quad(d_x<d_0).                                     \tag{7}
$$
小距离式用单站 $\Phi=\arctan q_x$。$S_x$ 可被有界枚 $P_y$ 遮盖，中心 $y$ 取在 $S_x$，此时 $d_y\asymp d_x$。分成不交片，由[正钉覆盖 (1)][cover]在已知整面相位小的版本及正钉包含单调性，
$$
                   D_{S_x}\le C\sum_y D_{P_y}.                      \tag{8}
$$

再在 $d_x\ge d_0$ 时，将[中转 (2)][relay]用于 $S_x$ 上的 $H_{S_x}$。对 $|y-x|_\infty\le\kappa d_x$、$\kappa>0$ 固定充分小，
$$
       \frac{w_x}{g_{d_x}}
         \le C_1\frac{w_y}{g_{d_y}}+C_1 b^2 D_{S_x}.                \tag{9}
$$
使用 $q_y\le C b g_{d_x}$，由同一外壁给定后的正臂上盖。若 $|x-i|_\infty\le\kappa d_x$，取 $y=i$。否则向 $i$ 移动 $\lfloor\kappa d_x\rfloor$，使 $d_y\ge(1+\kappa/2)d_x$，选 $d_0\ge2/\kappa$ 即可。对于 $d_x<d_0$ 且 $x\ne i$，只沿一条最短最大范数步向中心移动，使 $d_y=d_x+1$。此时 $w_x\le C w_y$ 由 09 端[三站传递 (2)][transfer]配非负方向 $v$ 得到，两站的二点有固定正下界。故小距离也有 (9)，无末项。

置
$$
 T=\max_{x\in Q_R(i)} (d_x/(1+R))^p\, w_x/g_{d_x},\qquad
 L=\max_{x\in Q_R(i)} (d_x/(1+R))^p\, D_{P_x}.
$$
固定充分大的 $p$，使每个移步的 $C_1(d_x/d_y)^p\le1/2$，直达中心的步除外。由 (7)–(9) 得
$$
         L\le C T+C_p b^2L,\qquad
         T\le C w_i/g_R+\tfrac12 T+C_p b^2L .
$$
先选 $p$ 再令 $b_0$ 小，使含 $L$ 的两笔可吸收。故 $T+L\le C w_i/g_R$。对 $P_i$ 使用此式与 (6) 第一行，正钉包含单调即得 (1)。$R$ 有界时可缩小 $\rho$ 使允许的内盒仅有中心站。

## 有序读数和热方向

取 $S=\partial Q_{\lfloor c_1 R\rfloor}(i)$，$c_1$ 为 (1) 可用的固定小常数。由 (1) 及 [05 复鞅差的振幅式][martingale]，
$$
     \|L_S-1\|_\infty\le C\Phi_S^2\le C a_0,\qquad
     \|\partial_t L_S\|_\infty\le C\Phi_S D_S\le C a_1 .             \tag{10}
$$
第二式来自 $\partial_t L_S=-U_S X_S-L_S(Y_S-Q)$ 及该稿 $\|Y_S-Q\|_\infty\le C\Phi_S D_S$，这里小量取 $S$ 自身的相位。

对 $U_S$ 用 [06 端清洁盒相对连续性 (2)][regular]，得到 (2) 第一式。该结论的零场部分也可直接用 t16x [相对投影 (1)][order]，把单站先在自身半径 $l$ 的小壁上投影以免损失 $1/g_l$。对 $H_S$ 作同样的事给出
$$
 |w_x+K b D_S q_x-w_i-K b D_S q_i|
    \le C(l/R)^\gamma(w_i+K b D_S q_i).
$$
由 (1) 及 $q_i\le C b g_R$，可代回第一式消掉补偿项，得到 (2) 第二式。$\rho$ 可统一减小。

对 (3)，给定 $S$ 后内外分离，$B_F=-E[F(L_S-1)]$，$\partial_t B_F=-E[F\partial_t L_S]$。分别将 (10) 的两份读数送入[偶混合 (2)][mix]及[热首项 (1)][rank]，以 $s$ 为内半径、固定倍 $R$ 为外半径即得两行。若 $F=\sigma_i\sigma_j$，先在各自半宽 $\lfloor l/8\rfloor$ 的小盒内用给定自己小盒壁的预测替代，$l$ 小时保留原变量。两预测的积仍是偶函数，绝对值上盖 $C g_l^2$，与 $S$ 的配对和自身热荷完全保留。故 (4) 成立。

## 限制

(4) 是同一尺度上的相对上盖，完整小盒必须在无源区，且全正相位小。若将剂量送到第一根，给定外侧的 $q_i$ 本身可能无界，不能固定 $R$ 后继续假定 (1) 的小相位。放大 $R$ 以满足 [05 清环][barrier]时，热与磁的单位需分别换算。故本页没有证明[磁谱端无原子](../../20261211-c4-01-dilation-order/rank/mass.md)必然带来热留数消失。

[barrier]: ../../20261211-ising-c4-05/zero/barrier.md
[martingale]: ../../20261211-ising-c4-05/zero/martingale.md
[cover]: ../../20261211-ising-c4-05/zero/cover.md
[relay]: ../../20261211-ising-c4-05/relay.md
[order]: ../../20261211-ising-kac-fold/extremal/order.md
[mix]: ../../20261211-tangent-uniqueness/thermal/even.md
[rank]: ../../20261211-tangent-uniqueness/thermal/rank.md
[product]: ../../20261211-tangent-uniqueness/thermal/product.md
[delete]: ../../20261211-conformal-locality/choice/magnetic/delete.md
[transfer]: ../../20261211-ising-c4-09/deform/transfer.md
[regular]: ../../20261211-c4-06-exterior-response/selection/relative.md
