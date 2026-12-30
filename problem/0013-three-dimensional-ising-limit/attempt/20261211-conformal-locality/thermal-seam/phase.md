# 同一枚有界相位的稀疏环带检验

采用[格环乘法 (2)](ring.md)及其全部候选输入。下面的结论把每条实际切线的尺度律接入 07 端[排除慢漂移](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)时，再用该长链及[固定归一到完整 C](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)的候选前提。这里给出检验，**不声称已经证明所需上盖**。

## 一组环上的单一乘积

任取固定 $H=\sum_{j=1}^k t_j\cos D(f_j)$，实系数，允许常数。$f_j$ 都支在同一个避开原点的紧环带。用 $K_H=\sum |t_j|$ 作上确界。$H_R$ 为[原格实现](ring.md)。对正整数 $l$ 和任意相距充分远的递增整数半径 $R_1,\ldots,R_l$，写

$$
      F_l=\prod_{i=1}^l
                \frac{1+\mathrm i H_{R_i}/\sqrt l}
                         {\sqrt{1+K_H^2/l}},\qquad |F_l|\le1 .      \tag{1}
$$

对 (1) 计算 $A(F_l)$，这里 $A$ 指[原格零点 (1)](ring.md)，含一枚中心反号半差与其余面标签的逐站法向真实格移。若存在一条没有尺度律的实际磁切线 $U$，则存在一枚固定上述 $H$ 和 $c>0$，对每个充分大 $l$，

$$
 \boxed{\quad
 \operatorname{Im} A(F_l)\ge c\sqrt l .
 \quad}                                                          \tag{2}
$$

半径可在趋向 $U$ 的同一列上依次任取充分晚的项，第一项和以后各个倍率可超过预先规定的任意有限门槛。因而拉开各环不会削弱这一反例。

证明由[单环见证 (5)](mark.md)选 $m(H)=n(H)=0,\ a(H)=1$。把 $R_1$ 放在内端，先送最外的 $R_l\to\infty$，然后 $R_{l-1}\to\infty$，直到最内。对固定 $l$，每个未除分母的单环因子在 $U$ 上给

$$
                       (m,n,a)=(1,1,\mathrm i/\sqrt l).
$$

按[环乘法 (2)](ring.md)，迭代极限的 $A$ 精确为 $\mathrm i\sqrt l(1+K_H^2/l)^{-l/2}$，而 $M,N$ 均为 $(1+K_H^2/l)^{-l/2}$。按有限个极限选半径，使虚部不小于迭代极限的一半即可。由第一个到最后一个的选取顺序是由内到外。

因此只要对每个固定模板及每条实际原格子列，能在其任意稀疏的环上取得 $|A(F_l)|=o(\sqrt l)$ 的子列上盖，便可排除无尺度律切线。精确地说，要求对每个模板、每个趋向同一切线的半径列，给任意有限门槛函数 $T_i(l,R_1,\ldots,R_{i-1})$，有无界的长度列和各长度的一组半径满足 $R_i\ge T_i$、环互离且该比趋于零即可。若满足本页前述输入，就得完整 C。

## 不使用复数时的线性门槛

有另一项只读正值的检验。令

$$
             P_l=\prod_{i=1}^l (1+\epsilon H_{R_i}),\qquad
                0<\epsilon K_H<1/2 .
$$

固定同一个 $H$，各环因子严格正。对上述无尺度律 $U$，

$$
             M(P_l)\longrightarrow 1,\quad N(P_l)\longrightarrow1,
                   \quad A(P_l)\longrightarrow l\epsilon             \tag{3}
$$

均指每个固定 $l$ 的迭代极限。因此只需在 $M(P_l)+N(P_l)\le3$ 的此类读数上得到 $o(l)$，但 $P_l$ 本身没有与 $l$ 无关的逐样本上盖。

## 既有识别法也给有界实读数

若希望保留实数、有界性和线性门槛，可对同一条切线选取**三**枚环带余弦组合 $H_i$，$\sum_i H_i=1$，$1/6\le H_i\le1/2$ 在所有输入上成立。由 [单环 (5)](mark.md)，可取两个使 $n-m,a$ 的两行成秩二的实余弦组合。分别乘同一个小正常数加在 $1/3$ 上，最后一路减去两项，得所需三枚。$p_i=n(H_i),d_i=m(H_i)$ 为相异的严格正概率向量，$b_i=a(H_i)$ 满足 $\sum b_i=0,\ b\notin\mathbb R(p-d)$。

对词 $\omega$ 以**最外层在前**排列，把各环上相应 $H_{i,R}$ 的乘积记作 $F_\omega$。全部词和为一。由 (2) 的同一迭代，这些乘积的 $A$ 所得有号表趋于

$$
              \sum_{j=1}^l d^{\otimes(j-1)}
                                \otimes b\otimes p^{\otimes(l-j)} .
$$

直接用 t15q [切换位置的辨认 (1)](../../20261211-ising-c4-10-replica-coupling/boundary/branch.md)，存在一个词集使其和 $0\le V_l\le1$ 有 $A(V_l)\ge c l$。这个版本与 t15q 的区别是只在同心环带逐个读一次，没有平滑和回送前一层的输出，也不需要 $V_l$ 在差表上递增。选 (1) 的单一乘积则不需要识别器，但反例的增速降为平方根。
