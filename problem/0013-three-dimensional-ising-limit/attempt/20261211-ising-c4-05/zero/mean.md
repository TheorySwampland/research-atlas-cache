# 只要求子表的平均三点势小

ising-05 · Lacia。条件几何引理。续[标记切分](anchor.md)。与[首根控制摊平窗](carleson.md)的方向互补。下面的三点商取的是每个子表的平均值，允许个别中心自己的平方和很大。

## 记号

在[标记切分 (1)](anchor.md)上，另约定 $d_{iii}=l_i$，令
$$
  \mathcal E=\sup_{S\subseteq I,\ \mu(S)>0}
       \frac{\sum_{i,j,k\in S}g_{d_{ijk}}^2 q_i q_j q_k}
            {\sum_{i\in S}q_i},\qquad
  \Pi_i=\sum_{m\ge0}[g_{2^m l_i}\mu(Q_{2^m l_i}(x_i))]^2 .
                                                                    \tag{1}
$$
$I$ 是中心指标表，$\mu(S)=\sum_{i\in S}q_i$，空上确界取零。$\mathcal E\lesssim\max_i\Pi_i$，因为每个三元组按第一点分层，其直径至少为该点最近邻距。$\mathcal E$ 对各权非减。确实对 $q_i'\le q_i$，在所测子集内按 $q_i'/q_i$ 独立保留各个正权。分母期望恰为缩小后的分母，分子期望至少为缩小后的分子，重复槽只使保留概率更大。

沿用[标记切分](anchor.md)的矩形树、$b_D,H_D,R,K_j$。可指定零、一或两个锚点。对任一子树 $A$，
$$
  \sum_{D\preceq A}g_D^2\mu(D)^3\le C\mathcal E\,\mu(A),\qquad
     \sup_D H_D\lesssim\sqrt{\mathcal E},\qquad
                 R H^3\lesssim\mathcal E H .                        \tag{2}
$$
其余 (5) 的确定求和界不变，特别 $K_j H^j\lesssim H^j$。沿指定锚点 $x_i$，有 $\sum_{D\ni x_i} H_D^2\lesssim\Pi_i$，双锚点共同链仍有 $\sum g_D H_D\lesssim L_{ij}$。

首式逐三元组计数，同一二幂档只遇固定多个共同祖先，单点三重使用时有 $r_D\ge l_i/3$。由首式得 $\sup_D b_D\lesssim\sqrt{\mathcal E}$，再用[标记切分 (5)](anchor.md)的继承面论证得第二式。最后一式按 01 [确定切分 (2)][forest]逐面合并，把 $R H^3$ 在 $A$ 处上盖为
$$
        C H_A^3+C\sum_{D\preceq A}
                   g_{s(A,D)}g_D^2\mu(D)^3 .
$$
具体说，对每张产生于 $D$ 的面，把同代继承者的费用求和后取三次方，按代差的 $(r_B/r_D)^{3a}$ 求和，且 $R(A,B)\lesssim R(A,D)$。原有外壁项并入 $H_A^3$。固定 $A$，每个 $g_{s(A,D)}\lesssim\inf_{x\in D}g_{d_A(x)}$。对右侧下确界作层积分，每个水平上选包含该水平的极大合格节点。它们不交，全部后代的 $g_D^2\mu(D)^3$ 之和由首式上盖，积分所得至多为
$$
            C\mathcal E\int_A g_{d_A(x)}\,d\mu(x)
                  \le C\mathcal E H_A .
$$
这给 (2)。锚点结论逐条沿用[标记切分 (6)](anchor.md)。

## 只计跨团的费用

在每个非空盒 $D$ 删去质量最大的一枚原子，平手按固定次序，所余测度记为 $\mu_D^-$，质量为 $m_D^-$。沿树有 $\mu_B^-\le\mu_D^-|_B$ 于 $B\preceq D$，因为祖先删掉的点只要仍在后代内，就仍被删掉。$H_D^-$ 用本盒的 $\mu_D^-$ 计算。每次切面除 (2) 所用条件外，再要求用 $\mu_D^-$ 的[切面式 (2)](anchor.md)也成立。仍由同一位置平均并取两种费用都合格的位置。对有两个非空儿子的 $D$，其中不含最大原子的一儿 $B$ 有 $H_B\lesssim H_D^-$，因为继承面用旧权，新面用这次附加条件。

写 $d_{ij}=|x_i-x_j|_\infty$。则
$$
 \boxed{\quad
 \begin{aligned}
     \sum_{D\ {\rm 非叶}} H_D H_D^-
                &\lesssim \sum_{i\ne j}g_{d_{ij}}^2 q_i q_j,\\
     \sum_{D\ {\rm 非叶}}\frac{H_D^2 H_D^-}{g_D}
                &\lesssim \sum_{i,j,k\ {\rm 不全同}}
                                   g_{d_{ijk}}^2 q_i q_j q_k .
 \end{aligned}
 \quad}                                                            \tag{3}
$$
对单锚点 $i$，改为每盒只去掉 $i$，所余量记作 $H_D^{-i}$。同样增设去掉 $i$ 的切面条件，则
$$
 \begin{aligned}
    \sum_{D\ni x_i}g_D H_D^{-i}
          &\lesssim\sum_{j\ne i} g_{d_{ij}}^2 q_j,\\
    \sum_{D\ni x_i} H_D H_D^{-i}
          &\lesssim\sum_{(j,k)\ne(i,i)}g_{d_{ijk}}^2 q_j q_k.
 \end{aligned}                                                       \tag{4}
$$
(4) 只需用锚点链上的继承面来自固定代数内，随后按各共同祖先求和，见[标记切分 (6)](anchor.md)。

## 最早的一张继承面

为证 (3)，记 $m_D=\mu(D)$。对每个 $D$，将六面中产生最早的一面固定为 $F$，产生处为 $A$，初始外壁算在根处。按 $A,F$ 与相差的代数 $j$ 分组。对这一组有
$$
       \sum_D H_D\le C(1+j)\theta^{a j}g_A m_A,\qquad
       \sum_D H_D^-\le C(1+j)\theta^{a j}g_A m_A^- ,
                                                                    \tag{5}
$$
其中 $0<\theta<1$ 固定。确实 $r_D/r_A\le C\theta^j$。对每个 $D$ 的任一面，令其产生处为 $B$，于是 $D\preceq B\preceq A$。在 $B$ 相对 $A$ 的代差固定为 $h$ 时，先合并同一个 $B$ 下该面继承者的费用。对原量或删后量统一记 $\lambda_D$ 为相应测度，$\lambda_D\le\lambda_B|_D$。继承者不交，故合计至多
$$
               C\theta^{a(j-h)} g_B |\lambda_B| .
$$
若 $B\prec A$，面 $F$ 在 $B$ 上仍存在，所有 $x\in B$ 到该面所在平面的距离至多 $r_B$。因此
$$
      g_B|\lambda_B|
        \le C\theta^{ah}\int_B g_{d(x,F)}(r_A/d(x,F))^a
                                                   \,d\lambda_A(x).
$$
对同代 $B$ 求和用 $A$ 处的该面费用。$B=A$ 时只用该代的切面上盖，初始外壁则用根中心半盒。再对 $h=0,\ldots,j$ 求和得 (5)。

对同组的非负乘积和用各自和的乘积上盖，$1/g_D\lesssim1/g_A$。对 $j$ 求和后，(3) 两项只需分别支付
$$
              C\sum_A g_A^2 m_A m_A^- ,
                      \qquad C\sum_A g_A^2 m_A^2 m_A^- .
$$
各自的质量乘积不超过 $A$ 内有序异对、非全同三元组的总权，因为 $\sum_{i\in A}q_i^s\le(\max_{i\in A}q_i)^{s-1}m_A$。再按共同祖先求和，得 (3)。此步在某个单团压倒所有其余团时仍只付跨团费用。

[forest]: ../../20261211-c4-01-dilation-order/rank/forest.md
