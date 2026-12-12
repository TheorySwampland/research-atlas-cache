# 平面上任意有号偶乘积和的次高斯上界

Lacia，`ising-trace`。固定题定三维零场临界最近邻自由态。本稿的几率结论直接在原格成立，使用[滑动幂][base]和[接线臂][wired]候选，以及 GKS、GHS、Lebowitz。除前两节控制平面线性耦合外，其余分离副本的步骤只用有限零场铁磁模型。`10` 的[乘积场](../20261211-ising-c4-10-replica-coupling/extension/overlap.md)也使用翻号位的条件模型，那里处理递增读数和三维体磁荷。

## 结论

令 $\mathcal P$ 是固定格层，或相邻固定层数的并，也可用[串联中间层](affinity.md)。以下用 $\sigma$ 统称所选层的站自旋。对任意有限族非空**偶数**站集 $A\subset\mathcal P$ 及任意实系数 $a_A$ 置
$$
         F(\sigma)=\sum_A a_A\sigma_A,\qquad
         b_i=\sum_{A\ni i} 2^{|A|-1}|a_A|.
$$
则
$$
 \boxed{\qquad
            \log E e^{\,F-EF}\ \le\ C\sum_i b_i^2 .
 \qquad}                                                            \tag{1}
$$
常数只允许依赖层数和模型。直径、形状、项数和正负号均任意。特别是对任意有号长短键给 $C\sum_i(\sum_{j}|a_{\{i,j\}}|)^2$，不需要小耦合。对跨两层的格面 $F_{i3}$ 也适用。右边使用系数绝对值，不给对有号矩消去后的频率增益。

将每个 $a_A$ 乘同一个实数，指数 Markov 给双侧高斯尾。对固定阶和可数多项式，若右边有限，中心化部分按有限子和在 $L^p$（有限 $p$）收敛，并保持 (1)。没有把这里的 $b_i$ 换成任意翻号偶函数的逐站振幅。

## 两份副本间的小键

取两份独立同律 $\sigma,\tau$。令 $\xi_i=\sigma_i\tau_i$。有
$$
                  \log E e^{\sum_i h_i\xi_i}\le C\sum_i h_i^2
                                   \qquad(h_i\in\mathbb R).          \tag{2}
$$
逐项展开，$E\xi_A=(E\sigma_A)^2\ge0$，可先用 $|h_i|$。在两份原模型之间加竖键 $0\le s_i\le s$，记拼接模型上的二点为 $K_{\mathbf s}$，$K_0$ 包括异副本间的零二点。则
$$
          \sup_{i,j\in\mathcal P\ \text{的两份}}
                      [K_{\mathbf s}(i,j)-K_0(i,j)]\le C s.          \tag{3}
$$
这里同一站在两份中视为不同顶点。只用有限支撑的 $\mathbf s$，图大小不限。此为[附加键 (3)–(4)](disk.md)相同证明，列出使之适用于两层的细节。取充分小的 $s>0$，在两个被测站的原副本各取半径 $l=\lfloor c/s\rfloor$ 的球。先删掉碰任一球的新增键，再将两球并集外收为一站并钉正。由 GKS 上盖原二点，由 GHS 和接线臂得此上盖至多 $K_0(i,j)+C g_l^2$，其中 $g_l=\sqrt{E\sigma_0\sigma_{l e_1}}$ 用未插层的原格。无碰球键时，来自不同副本的球只通过正钉站相通。恢复至多 $C l^2$ 根键，二点导数由 Lebowitz 及 GKS 上盖于两个最终二点的乘积之和。每份 $K_0(i,\cdot)$ 在所选层平方和有一致上盖，因为 $g_r\lesssim r^{-\alpha},\ \alpha>1/2$。故上式左端 $w$ 满足
$$
                 w\le Cg_l^2+Cs(1+l^2 w^2).
$$
把所有增量乘 $\lambda\in[0,1]$，沿途有相同估计。先取充分大的 $B$，再取充分小的 $c>0$，因 $g_l^2=o(s)$，右边在 $w=Bs$ 时严格小于左边。由连续性得 (3)。非小 $s$ 由有界性。

沿路 $s_i=\min(s,|h_i|)$ 加键。每个仍在增加的键的压强导数至多 $Cs$，由 (3) 及零起点。积分即得 (2)，使用
$$
                \int_0^\infty s\,\#\{i:|h_i|>s\}\,ds
                                    =\tfrac12\sum_i h_i^2 .
$$

## 分区与条件正性

这一步先在任意有限铁磁零场图证明。写
$$
      D=\{i:\xi_i=1\},\qquad
      U_i=(\sigma_i+\tau_i)/2,\quad V_i=(\sigma_i-\tau_i)/2 .
$$
给定 $D$，$U$ 在 $D$ 上取值、$V$ 在余集取值，各在另一组为零；两者在本组上分别为独立的双耦合自由图。$D$ 的权为 $Z_{2J}(D)Z_{2J}(D^c)$，因而对包含序正关联。具体 $Z_{2J}(D)$ 可先在固定顶点集上只开 $D$ 内部键，添孤立站的幂二因子为模函数。对两个顶点子集，内部边指标的交是交集内部边，并包含于并集内部边。GKS 给配分函数对数关于边的非负一阶和不同边的非负混合二阶导数，故有格条件；取余保持格条件。于是 $\xi$ 是翻号对称的 FKG 场。

对任意两列允许重复的指标 $S,T$，写 $G(S)=E\sigma_S$。则
$$
       0\le E[U_S V_T]\le E U_S\,E V_T\le G(S)G(T).                 \tag{4}
$$
给定 $D$ 后，$E[U_S\mid D]$ 非负且随 $D$ 递增，包括所有出现的站必须落在 $D$ 的条件；另一份非负递减。用条件独立和正关联得中间不等式。再将 $\sigma=U+V$ 逐项展开，每项条件期望非负，得末式。

## 两次分离

以 Jensen 起步，
$$
             E e^{F-EF}\le E e^{F(\sigma)-F(\tau)} .
$$
对每个 $A$，$\sigma_A-\tau_A$ 的展开仅保留 $2U_B V_{A\setminus B}$，其中 $B\subset A$ 为奇数集，补集也为奇数集。用 (4) 逐项上盖指数展开得到
$$
   E e^{F(\sigma)-F(\tau)}
       \ \le\ E\exp\!\left(2\sum_A |a_A|
              \sum_{\substack{B\subset A\\ |B|\ {\rm odd}}}
                             \sigma_B\tau_{A\setminus B}\right).
$$
再作一次分离。对 $m$ 次项，同一列选择 $(A_k,B_k)$ 的期望是
$G(B_1\cdots B_m)G((A_1\setminus B_1)\cdots(A_m\setminus B_m))$，并排表示列拼接。按共同非负系数用 Cauchy，选择 $B_k\leftrightarrow A_k\setminus B_k$ 保持全表，故上盖恰是仅取前一因子平方的和。于是
$$
      E e^{F-EF}\le E e^{H(\xi)},\qquad
      H(\xi)=2\sum_A |a_A|\sum_{\substack{B\subset A\\ |B|\ {\rm odd}}}
                           \xi_B .                                  \tag{5}
$$
置 $L(\xi)=\sum_i b_i\xi_i$。固定 $i\in A$，有 $2^{|A|-2}$ 份奇 $B$ 含 $i$。故 $(L+H)/2,(L-H)/2$ 都是递增奇函数。由 FKG 和翻号，
$$
        E e^L-E e^H
             =2 E\left[\sinh((L+H)/2)\sinh((L-H)/2)\right]\ge0 .
$$
将固定支撑传到无限自由态，再用 (2) 即得 (1)。

[base]: ../20261211-tangent-uniqueness/rigidity/upper.md
[wired]: ../20261211-tangent-uniqueness/core/wired.md
