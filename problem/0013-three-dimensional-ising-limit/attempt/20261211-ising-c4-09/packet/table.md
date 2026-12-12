# 有限表中同一行同一阶的双侧差

Lacia，ising-09。保留[分离平移稿](translate.md)的磁荷、实际切线及[07 端停留图表][stay]、[10 端首次退出][exit]所列候选输入。只在全倍率固定点处使用[有限阶共轭][conjugacy]，未另行复核上游。下面的有限表由无符号分离选取。表的大小、阶数和余量没有给出数值。**原格的符号仍待证明。**

## 有限表

固定任一非负光滑概率窗 $p$，支在最大范数单位球，取 $\operatorname{Var}X(p)=1$。记 $\mathcal K$ 为实际切线紧集，$T_r$ 为重新归一的放大，$\phi_t=T_{e^t}$，$\mathcal F$ 为全倍率固定点集。取行 $i=(k_i,\mathbf z_i)$，其中 $k_i=2$ 或 $3$，$\mathbf z_i$ 是有限非空的有理三维向量表，加上零以后的任意两个位置有最大范数间距大于三。写
$$
 \begin{aligned}
  w_i&=\sum_{z\in\mathbf z_i}\tau_z p,\qquad
  f_i(X,s)=b_X(s w_i)[p],\\
  a_{ij}(X)&=[s^{2j}]f_i(X,s),\qquad
  g_{ij}(X)=a_{ij}(T_{k_i}X)-a_{ij}(X).
 \end{aligned}
$$
存在有限非空行表 $I$、有限整数 $m\ge1$，每行至多 $2m$ 个平移，满足以下结论。若 C 失败，则有**同一个** $i\in I,\ 1\le j\le m$，两枚实际切线 $X^+,X^-$ 和常数 $c>0$，使
$$
 \boxed{\begin{aligned}
    &g_{hl}(\phi_t X^\pm)=0
         &&(h\in I,\ 1\le l<j,\ t\in\mathbb R),\\
    &g_{ij}(X^+)\ge 2c,\qquad g_{ij}(X^-)\le-2c .
 \end{aligned}}                                                     \tag{1}
$$
因此对所有充分小的同一正剂量 $s$ 有
$$
   \pm\big[f_i(T_{k_i}X^\pm,s)-f_i(X^\pm,s)\big]
                   \ge c s^{2j}\ge c s^{2m}.                       \tag{2}
$$
这里和下文的双号各自配对。辅助伸缩只用于选表和证明，检验时无需再遍历它们。[有限距离原格版](ratio.md)只用同一张有限表、一个固定非零剂量和一个固定远窗距离，亦可直接使用零场矩。

## 固定点集附近没有完整的非固定轨道

先核对所用的局部性质。在上述候选前提下，有 $\mathcal F$ 的相对开邻域 $U\subset\mathcal K$ 使
$$
       \phi_{\mathbb R} Z\subset U \quad\Longrightarrow\quad
                              Z\in\mathcal F .                     \tag{3}
$$
$\mathcal F$ 为空时取 $U=\varnothing$。其余情形用[停留图表][stay]的同一磁律度量。07 端的固定归一窗可异于 $p$，在紧切线集上连续换元即可。

固定该稿容许的充分大整数 $b$。对格宽 $R_h=R_0 b^h$，记磁律为 $Y_h$。按[停留图表][stay]，对所有充分晚的有限段，只要每层离 $\mathcal F$ 的距离小于某个统一 $\varepsilon_b>0$，就在这段开始重新启动，全段可用同一份图表。扣除固定预热步数后，条件比 $q_h$ 落在[局部长度 (5)–(6)][length]的邻域中。所选图表可以依段而异，只须从有限组中取。这里使用的是该稿的区间论证，未使用假定全体切线固定的末节结论。

若 $\phi_{\mathbb R} Z$ 全部离 $\mathcal F$ 不超过 $\varepsilon_b/2$，将实现 $Z$ 的格宽列圆整到相邻 $R_{h_n}$，沿子列有 $Y_{h_n}\to T_u Z$，$u\in[b^{-1},1]$。对每个固定整数 $l$ 有 $Y_{h_n+l}\to T_{b^l u} Z$。对角选取 $N_n\to\infty$，使 $h_n-N_n\to\infty$ 且在 $[h_n-N_n,h_n+N_n]$ 上各层距离均小于 $\varepsilon_b$。按上段选图，取子列使图表固定。

局部长度 (5) 给 $E_{l+1}-E_l\ge c_0 v_l^2$ 和 $|E_l|^{p_0}\le C v_l$，$p_0<1$。局部 $E$ 有界，故扣除预热后 $\sum_l v_l^2$ 一致有界。两侧各在距中心 $N_n/2$ 至 $3N_n/4$ 的区间内选一步使 $v_l\to0$。这两步的 $E_l$ 均趋零，由 (6) 得两步之间的条件比总变差趋零。特别对每个固定正整数 $a$，
$$
           \|q_{h_n-a}-q_{h_n+1-a}\|_\alpha\longrightarrow0 .
$$
由[字母唯一性及单射的证明][fixed]，两端的这两份字母律在每个固定记录上的差趋零。确实条件比相对紧，任意共同极限的有限记录边缘唯一。从两处各用 $b^a$ 倍的[局部读数 (3)][local]，按同一参考窗各自取单位，可分别恢复 $Y_{h_n},Y_{h_n+1}$ 的任意固定有限窗向量，均方根误差为 $O(b^{-a\zeta})$。所用字母记录在固定 $a$ 时有限，归一分母在该 $a$ 充分大且固定时有正下界。先送 $n\to\infty$ 再送 $a\to\infty$，得 $T_b T_u Z=T_u Z$，即 $T_b Z=Z$。这里没有对 $Z$ 先用固定点单射。

对两个充分大的乘法独立整数分别如此，取两个邻域的交，用伸缩连续性得 (3)。论证只适用于双向完整轨道，允许有限段进出。若全部实际切线都固定，则由[首次退出][exit]或[共轭稿][conjugacy]的末节已得 C。

## 无符号选表

对每个非固定 $Z$，必存在一行 $i$、一阶 $j$ 和一个实数 $t$ 满足 $g_{ij}(\phi_t Z)\ne0$。否则对每一行的位移表及每一阶，该读数沿轨道同时以 $\log2,\log3$ 为周期，连续性使它为常数。由[分离平移稿 (2)](translate.md#这些读数如何检出非固定轨道)的全阶版本得 $Z$ 固定。这里对每阶 $j$ 只需长度至多 $2j$ 的表，因该稿 (4) 只用 $2j$ 个位置的子集。此证不需要有限磁矩速度输入。也可用该稿的有限速度版本预先限制最高阶。

在紧集 $\mathcal K\setminus U$ 上取有限子覆盖，得到上述 $I,m$ 和有限多个辅助时间，且某个 $\delta>0$ 使
$$
 \max_{(i,j,t)\text{ 被选中}} |g_{ij}(\phi_t Z)|\ge\delta
                    \qquad(Z\in\mathcal K\setminus U).             \tag{4}
$$
可取辅助时间有理。补集为空时任取非空表，此时已得 C。按 (3)，每条非固定轨道上必有某个所选 $g_{ij}$ 在某一时刻非零。表在定向前选定。只要各所选系数在 $\mathcal K$ 上连续并保持这一检出性质，以下论证就适用。特别地，若将全部系数分别改动小于 $\delta/4$ 的一致误差，(4) 仍有 $\delta/2$ 的余量。

## 逐行逐阶独立取向

反设 C 失败而不存在 (1)。对每个 $j$ 记
$$
   K_j=\{Z\in\mathcal K:\,
       g_{hl}(\phi_t Z)=0\ \text{对所有 }h\in I,\ l<j,\ t\in\mathbb R\}.
$$
这是证明中使用的紧不变子集，$K_1=\mathcal K$。因不存在 (1)，对每个 $(i,j)$ 可独立取 $\sigma_{ij}\in\{-1,1\}$，使 $\sigma_{ij}g_{ij}\ge0$ 在 $K_j$ 上成立。令
$$
       H_j(Z)=\sum_{i\in I}\sigma_{ij}
                    \int_0^{\log k_i} a_{ij}(\phi_t Z)\,dt .
$$
只用读数的连续性便有
$$
           \frac d{du}H_j(\phi_u Z)
                =\sum_{i\in I}\sigma_{ij}g_{ij}(\phi_u Z).         \tag{5}
$$
沿任一非固定轨道，取全表首个有非零差的阶 $j$。则低阶的 $H_l$ 全部恒定，$H_j$ 非减且在某段严格增加。

因此每个非空紧不变集都含固定点。否则取其中一个非空极小紧不变集，任一轨道的正端聚点集仍为整个极小集，与 (5) 的严格增加和有界单调性矛盾。在 $\mathcal F$ 上依次极大化 $H_1,\dots,H_m$，选出一枚按此顺序极大的 $P$。

因 C 失败，$\mathcal K\ne\{P\}$。用[首次退出][exit]从 $P$ 得到非固定 $Z$，它的负端聚点集含有 $P$。为明确所需量词，首次退出前的负整数 $b$ 倍步都在 $P$ 的小闭球里。若退出极限自身固定，则按该稿的两端长度及单射它必等于 $P$，与退出半径矛盾。否则负端聚点集含一枚固定点 $Q$，这是上段的极小集结论。因 $Q$ 固定，逼近它的倍率可圆整为 $b$ 的负整幂，仍趋于 $Q$。按该稿「负端只能为起点」对这一列使用局部长度与单射，即得 $Q=P$。不需要假设负端其余聚点也固定。

正端聚点集也含一枚固定点 $P'$。沿 $Z$ 的轨道取上面的首阶 $j$，则 $H_l(P')=H_l(P)$ 对 $l<j$ 成立，而 $H_j(P')>H_j(P)$，与极大化矛盾。故 (1) 必成立。同一行在两枚场上的常数项均为一，低阶差恰为零，实解析性给 (2)。

(4) 是无符号检出的余量，(1) 的 $c$ 可以更小。此处没有从 (4) 直接推算 $c$，也未对 $\mathcal K$ 以外的模型断言统一正下界。

[stay]: ../../20261211-ising-c4-07-radial-comparison/orbit/length.md#靠近固定点集的区间
[length]: ../../20261211-ising-c4-07-radial-comparison/drift/length.md
[conjugacy]: ../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md
[fixed]: ../../20261211-ising-c4-07-radial-comparison/flow/fixed.md
[exit]: ../../20261211-ising-c4-10-replica-coupling/hinge/exit.md
[local]: ../../20261211-tangent-uniqueness/transport/local.md
