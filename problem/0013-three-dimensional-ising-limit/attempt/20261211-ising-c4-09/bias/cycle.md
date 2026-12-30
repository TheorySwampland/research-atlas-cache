# 两个环的互换与四段余弦平均

沿用[原站双法向差分 (1)–(3)](station.md)和[逐腿稿 (2)–(3)](mark.md)的候选前提。由每条实际切线有尺度律推出 C 时，另用 07 端[固定点选择](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)的候选链。本页不用复合函数，不在一个环中放入小尺度副本，不改变任何键。只用原格同一条整数半径子列、原点与一枚面站的上下两侧最近邻。仍缺式 (2) 的顺序比较或式 (5) 的单侧上界。

## 两个环

$B,O,M,N$ 均按[原站式 (1)](station.md)，场单位 $1/c_R$ 按同一枚题定参考窗的标准差。任取非负实光滑紧支面窗 $h,k$，支撑均离原点有正距。记
$$
     H(d)=\cos d(h),\qquad J(d)=\cos d(k),\qquad
     H_R=\cos D_R(h),\qquad J_R=\cos D_R(k).
$$
任选一列趋于一条实际切线 $X$ 的整数半径 $\mathcal S$。先使外半径 $R$ 在 $\mathcal S$ 中趋无穷，再使内半径 $r$ 在 $\mathcal S$ 中趋无穷。定义
$$
 \begin{aligned}
    q_X(H)&=N_X(H)-M_X(H),\\
    A_{\mathcal S}(h,k)
      &=\lim_{r\to\infty}\lim_{R\to\infty}
                         \big[B(H_R J_r)-B(J_R H_r)\big]\\
      &=B_X(H)q_X(J)-B_X(J)q_X(H).
 \end{aligned}                                                       \tag{1}
$$
最后一行由两次三角公式直接给出。以下三个条件等价。
$$
 \boxed{\quad
 \begin{aligned}
 &\text{Comparator C},\\
 &A_{\mathcal S}(h,k)\le0\quad\text{对全部 }\mathcal S,h,k,\\
 &A_{\mathcal S}(h,k)=0\quad\text{对全部 }\mathcal S,h,k .
 \end{aligned}\quad}                                                 \tag{2}
$$
两窗的质量和上确界均可要求小于任意事先给定的正常数。式 (2) 约束一枚连续尺度极限中两类原站响应的顺序，不要求两套格距下存在某个共同磁背景。

**证明。** 末两项由反对称等价。若 C 成立，共同切线有尺度律，维数 $\Delta$。由[逐腿稿](mark.md)的反向论证，$V_X=\Delta X$，远端 $\alpha(l)=\Delta$，故
$$
                        B_X(H)=\Delta q_X(H)                        \tag{3}
$$
对任一上述 $H$ 成立。确实可先以非负位置窗在原点附近磨光，利用原点与各测试槽有正距，按分离核及 Wick 上盖再将磨光宽度送零。因而 (1) 为零。

反过来，若 $A_{\mathcal S}$ 恒零，取任意固定的 $X$。所有 $q_X(H)$ 不会全为零。否则由余弦 Taylor 系数和非负窗极化，$N_X=M_X$ 在固定位置对全部避开原点的偶柱多项式成立。平移到任一位置 $z$，然后挖去每枚面窗在 $z$ 的小邻域再恢复，得到位置积分后的相等。$N_X$ 的恢复用删图的完整图 Wick 上盖，$M_X$ 另有 $S_X(z)$ 需与一枚面腿或远腿配对，近对的积分费用 $O(\delta^{2-2\beta})$，故也可恢复。对精确梯度便有 $p_X=d_X$ 恒等，与 10 端[三次非零](../../20261211-ising-c4-10-replica-coupling/plane/opening.md#用三次矩核对系数)及[三近一远缺口](../../20261211-ising-c4-10-replica-coupling/energy/plane.md)矛盾。

于是有实数 $\lambda$ 使 $B_X(H)=\lambda q_X(H)$ 在全部上述余弦成立。沿任一射线只需参数趋零的区间，因为各阶 Taylor 绝对可和，$B_X$ 只额外付一阶导数及至多一次远端配对。非负窗极化给避开原点的全部偶柱多项式。将窗在标记点挖去再恢复对 $B_X$ 也成立，因一阶导数所在位置 $w$ 只有 $|z-w|^2 K_0(z,w)\le C K(|z-w|)$ 的可积奇点，余下删图的面腿只用固定次数 Wick。积分后套在 $\nabla G$ 上，得 $b_X(G)=\lambda(p_X(G)-d_X(G))$。由[10 端单面比例](../../20261211-ising-c4-10-replica-coupling/plane/charge.md#比例与尺度律)，该实际体切线有尺度律。每条实际切线都能由整数半径列给出，故可用上引固定点选择及[量词归约](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)完成 (2)。

## 四段算术平均

在同一列 $\mathcal S$ 内，从外向内安排 $4n$ 个半径 $R_1,\ldots,R_{4n}$，记
$$
       F_n=\frac1n\left(
        \sum_{i=1}^n H_{R_i}
         +\sum_{i=n+1}^{2n} J_{R_i}
         -\sum_{i=2n+1}^{3n} H_{R_i}
         -\sum_{i=3n+1}^{4n} J_{R_i}\right).
$$
$\lim_{\mathrm{圈}}$ 表先使 $R_1$ 在 $\mathcal S$ 中趋无穷，再依次使 $R_2,\ldots,R_{4n}$ 趋无穷。可以使所有相邻半径比任意大，窗支撑两两不交。则
$$
 \boxed{\begin{aligned}
      \lim_{\mathrm{圈}}\mu(F_n^2)
        &=\tfrac2n\big[\operatorname{Var}_{\mu_X} H
                         +\operatorname{Var}_{\mu_X} J\big],
                       &&\mu=O,M,N,\\
      \lim_{\mathrm{圈}}B(F_n^2)
        &=2 A_{\mathcal S}(h,k)
                  +\tfrac2n\big[D_X(H)+D_X(J)\big],\\
       D_X(H)&=B_X(H^2)-B_X(H)\big[N_X(H)+M_X(H)\big] .
 \end{aligned}}                                                       \tag{4}
$$
这里 $D_X(H)$ 仅在此式表示余项，不作差场解读。若 $X$ 有尺度律，则 (3) 同样作用在 $H^2$ 上，一般不能据此断言 $D_X(H)=0$。

第一行由乘法公式及总均值严格相消。第二行逐项展开，记每一圈带号且已除 $n$ 的读数为 $U_i$，在 $X$ 中相应的三个数为 $b_i,p_i,d_i$，分别代表 $B_X,N_X,M_X$。每份总和均为零。对 $i<j$，两圈乘积给 $b_i p_j+d_i b_j$。扣去各单圈的 $D_X(U_i)$ 后，平方的值为
$$
   \sum_i b_i(p_i+d_i)+2\sum_{i<j}(b_i p_j+d_i b_j)
             =\sum_{i<j}\big[b_i(p_j-d_j)-b_j(p_i-d_i)\big].
$$
同段内部各项为零，四段的带号对恰余两次 (1)，证得 (4)。

因此 C 也等价于
$$
      \boxed{\quad
             \limsup_{n\to\infty}\lim_{\mathrm{圈}} B(F_n^2)\le0
                       \quad\text{对全部 }\mathcal S,h,k .
            \quad}                                                   \tag{5}
$$
若 C 失败，有一对固定模板和同一列半径使 (5) 左边严格为正。每个 $n$ 内只用有限次极限，因此可直接选到有限的原格半径表，使三种正测度下的平方均值都是 $O(1/n)$，$B(F_n^2)$ 却有严格正下界。始终 $\|F_n\|_\infty\le4$，各环读数的一阶系数为 $\pm1/n$，每站只受一环影响。两模板对调即有相反符号。也可把两模板换成固定次数的偶多项式，去掉一致有界性，反设时某个固定次数就能得到同一结论，因为 (1) 在两模板的剂量上是整函数。

## 核验边界

(1) 是相隔任意远的两个真实格环的极限式。(5) 只把其有号差换成一个能在三种测度下同时趋零的非负平方。它没有证明 $B$ 在这样的平方上也趋零。某一圈落在导数所在处时，内侧各圈按 $N$、外侧各圈按 $M$ 读出，两种均值先后出现，故不能把三种纯测度下的二次小量直接代入 (1)。
