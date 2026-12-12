# 负三次加五次时的逐分量正性

本文用[共同着色](color.md)的附加鬼点处理一个自旋 Fourier 系数允许有负号的读数。这里输入就是原自旋，不再预先乘任何独立读出符号。下文为有限图恒等式及估计。

## 多线性延拓到立方外

给有限站集 $B$ 非负权 $a_i$ 和数 $0<v_i\le1$，置
$$
  x=\sum_i a_i\sigma_i+U,\qquad
  F=E_U[x-\epsilon x^3+256\epsilon^2x^5],\qquad
  F^+=E_U[x+\epsilon x^3+256\epsilon^2x^5],
                                                                  \tag{1}
$$
其中 $U$ 独立、对称、有有限五阶矩。两枚读数均奇且递增，$F^+$ 的所有自旋 Fourier 系数非负。写 $K_0=\max_i a_i/v_i$。以下取 $\epsilon\ge0$，$\epsilon K_0^2\le1/12288$。

任给 $B$ 上的分划，给每块 $C$ 独立公平符号 $\xi_C$。每站 $i$ 的块记 $C_i$。记 $F_{\rm mult}$ 为在离散立方顶点上等于 $F$ 的多线性多项式。对任取的一块 $H$，任取 $0\le r_i\le1/v_i$，有
$$
 \boxed{\quad
   \frac13 E_\xi[\xi_H F^+_{\rm mult}((r_i\xi_{C_i})_i)]
     \ \le E_\xi[\xi_H F_{\rm mult}((r_i\xi_{C_i})_i)]
     \ \le E_\xi[\xi_H F^+_{\rm mult}((r_i\xi_{C_i})_i)] .
 \quad}                                                           \tag{2}
$$
最左项非负。此处并未断言 $F_{\rm mult}$ 在立方外递增。

## 带权计数

对 $p=1,3,5$，记 $\mathfrak M_p$ 为 (2) 中将 $F$ 换成 $E_U x^p$ 后的中间期望。每次展开一个单项式，都将每站的重复次数先按模二约去，再代入 $r_i\xi_{C_i}$。各系数非负，配 $\xi_H$ 只保留在 $H$ 中奇、其它块偶的项。写
$$
 b_i=a_i r_i,\quad A=\sum_{i\in H}b_i=\mathfrak M_1,\qquad
 B_2=\sum_C\sum_{i\ne j\in C} b_i b_j,\qquad
 D_2=\sum_i a_i^2+E U^2 .
$$
内部求和按有序对。三次项中若三站互异，必有一站在 $H$、另外两站同块。若两站重复，在那两个位置读到 $a_i^2$ 即可。故
$$
                 \mathfrak M_3\le 3A(B_2+D_2).
$$
五次项至少保留位置形如 $(i,j,j,l,l)$ 的全部项，另保留 $5 E U^4$ 乘一次读数的项。因此
$$
                 \mathfrak M_5\ge A\left[
                       \left(\sum_j a_j^2\right)^2+5 E U^4\right]
                                    \ge A D_2^2/2.
$$
若 $B_2\ge1024K_0^2>0$，每块的 $b$ 总质量至多 $\sqrt{B_2}+K_0$，因为同站平方和至多 $K_0$ 乘块质量。剔除不超过三站时，$B_2$ 下降至多 $6K_0(\sqrt{B_2}+K_0)\le B_2/2$。先选一站在 $H$，再依次选两对同块站，每次避开先前已选的站，五站互异。故 $\mathfrak M_5\ge A B_2^2/4$。小 $B_2$ 直接用阈值，$K_0=0$ 时均为零。总得
$$
             \mathfrak M_3\le 3072 K_0^2\mathfrak M_1
                                  +11\sqrt{\mathfrak M_1\mathfrak M_5}.
$$
于是
$$
     \epsilon\mathfrak M_3
               \le \tfrac12\mathfrak M_1+121\epsilon^2\mathfrak M_5
               \le\tfrac12(\mathfrak M_1+256\epsilon^2\mathfrak M_5).
$$
相减、相加即证 (2)。若三次和五次都只用互异站，取 $U=0$，去掉全部 $D_2$ 项即可。故同一论证也适用于[正源点表 (3)](points.md)的阶乘版本，站改为槽，$b_i$ 为槽权，$K_0$ 取槽权上盖。

## 有号电流及单点代价

把[共同着色](color.md)的图记为 $L,L_h$，其中 $v_i=\tanh h_i$。对任意一站 $y\in L$，第一份电流在 $L$ 取源 $\{y\}\triangle A$，按 $F$ 的 Fourier 系数 $\widehat F(A)$ 对所有 $A\subset B$ 求和，暂用未归一电流权。第二份在 $L_h$ 取任意一个固定偶源集，只有内部边参与两色合并。对每一张给定的内部多重边 $T$，将两色分法和鬼边的可能次数合计后，得到的权介于相应 $F^+$ 权的 $1/3$ 和一倍之间。

确实，记第二份内部站的给定源为 $B_0$，置 $D=\partial T\triangle\{y\}\triangle B_0$。若 $D\not\subset B$，无可行分法。否则鬼边奇站集恰为 $D\triangle A$，在 $g$ 的奇偶要求自动由总源的奇偶满足。每个分量内第一色源必须为偶数，且可行时等数。提取共同因子 $\prod_{i\in D} v_i$ 及鬼边的 $\cosh$ 因子后，余下正是 (2) 中 $H=C_y$、$r_i=v_i^{1-2\mathbf1_{\{i\in D\}}}$ 的配对。$C_y$ 若无任何 $B$ 站，权为零。此证明只在给定**内部合并图**以后汇总，并未把每个带号的源集单独作为正权。

置 $y=o\notin B$，第二份无源，假定 $A_F=E_L[\sigma_o F]>0$，$H=C_o$。对内部合并图用上述非负权归一成概率 $\Pr_F$。写
$$
     m_i=E_L[\sigma_i F],\qquad
     K_h(A)=\left\langle\prod_{j\in A}\sigma_j\right\rangle_{L_h},
             \qquad M_h=E_L e^{\sum_i h_i\sigma_i}.
$$
以下同站多次出现均按模二计。对每枚 $i\in B$，有
$$
 \boxed{\quad
 m_i\left(K_h(o,i)-3\left[K_h(o,i)-
                 K(o,i)\frac{\prod_j\cosh h_j}{M_h}\right]\right)
      \le A_F\Pr_F(i\in H)\le m_i K_h(o,i).
 \quad}                                                           \tag{3}
$$
前提是 $h_i$ 有限，无穷情形可按极限。事实上在 $i\in H$ 上沿内部路径换色，得到第一份使用 $y=i$，第二份源 $oi$ 的权。反向保留同一连通事件，忽略该条件由刚证的正性给上界。反向漏项是该权下 $i\notin H$ 的部分，可用 $F^+$ 代替以作上盖。对 $F^+$ 各源系数均非负，若第二份所有鬼边流量均为偶数，则其 $oi$ 源必在内部相连，故漏项至多
$$
            E_L[\sigma_i F^+]\left[K_h(o,i)-
                       K(o,i)\frac{\prod_j\cosh h_j}{M_h}\right].
$$
刚证的总权比较给 $E_L[\sigma_i F^+]\le3m_i$，得 (3)。鬼边全偶只在改用 $F^+$ 后施加。

对三枚站 $i,j,l\in B$，由原合并图的权先换成 $F^+$，再用[三标换源](../extension/third.md)，得
$$
             A_F\Pr_F(i,j,l\in H)
                  \le E_L[\sigma_i\sigma_j\sigma_l F^+]\,
                                                K_h(o,i,j,l).       \tag{4}
$$
此处逐个 Fourier 单项式换色即可。第二份多出的鬼边始终不参与换色，去掉换色后的内部连通条件只在两份权都非负后使用。

## 一项均匀估计及其限制

例如在临界原格取宽度 $R$ 的准均匀正窗权 $a_i$，即 $\sum a_i=u_R$、支撑直径 $O(R)$、每点 $a_i\le C u_R R^{-d}$，$d=3$ 或面窗的 $2$。去掉零权站。令 $v_i=\delta a_i$，$\delta>0$ 固定充分小，再取 $\epsilon\le\delta^2/12288$。在大 $R$ 上 $h_i\le 2\delta a_i$，故 Wick 及二点行和给 $1\le M_h\le e^{C\delta^2}$。$K_h(o,i)$ 按 GKS 至少为 $K(o,i)$。另一方面在原图对两个自旋和指数展开用 Wick，
$$
 K_h(o,i)\le
       \big[K(o,i)+(Kh)(o)(Kh)(i)\big]
                         e^{\frac12 E_L(\sum h_i\sigma_i)^2}.
$$
对 $i$ 在支撑上，$(Kh)(i)\le C\delta/u_R$，远端 $(Kh)(o)\le C\delta u_R K(o,i)$，最后一式在每个固定 $R$ 后送远站成立。由此 (3) 的中项相对 $m_i K(o,i)$ 的误差为 $O(\delta^2)$。这些常数保留 t13s [全尺度比较](../../20261211-tangent-uniqueness/transport/sum.md)和[磁荷传递](../../20261211-tangent-uniqueness/transport/charge.md)的候选核验状态。

本页解决了单个负三次修正的内部正性，在这个例子里直接比较 $F^+$ 已能得到磁荷的常数下界。若逐层复合，$F$ 的各个因子不再是原自旋上的线性槽，分量符号的奇偶计数会改变。不能把 (2) 的常数三按任意深度无损传递，也没有由此证明实际两层的所需磁荷比。
