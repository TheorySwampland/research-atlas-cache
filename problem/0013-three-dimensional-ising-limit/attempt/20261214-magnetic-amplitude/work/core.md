# 一枚长跳周围的局部似然展开

沿用[三跳平方和](tripod.md)的 $S_i,Z_i,g_r,\mathcal C_r$ 和候选前提。另用[任意实场比较][odds]及[高斯分母的凸性估计][shield]。本页只需在半径 $A k$ 的局部盒里计算，$A$ 固定，可以很大。所有估计对跳长 $k$ 一致。下文的 $q\ge2$ 是矩次数。

## 报告和两条起步估计

每站可读一枚跳和一枚单点，报告为
$$
         Y_j=\xi_j+\alpha_j T_j,\quad
          \begin{cases}
            T_j=S_j,\quad |\alpha_j|\le w k^{-3/2},\\
            T_j=Z_j,\quad |\alpha_j|\le C_* w^3 k^{-3/2},
          \end{cases}                                             \tag{1}
$$
各噪声独立标准正态，$0<w\le1$。下标 $j$ 包括报告类型。允许任取子表。虽有 $k^3$ 枚，信号是单点或两个单点的差，单独的 $T_j$ 并无共同二次上盖。

在任意先验外冻结以及额外冻结孔的情形，给定真外图样后加独立报告，给一站目标 $Z_i$ 或一跳目标 $S_i$。只读半宽 $Ak$ 内的报告，记 $M$ 为预测，$\mu$ 为无报告的先验均值。则
$$
     \|M(T_i)-\mu(T_i)\|_q\le C_A\sqrt q\,w .                       \tag{2}
$$
确实这些数据都能由相邻区域的独立站报告模拟，站精度为 $C w^2/\mathcal C_k$。差分和单点的线性算子范数有一致上盖，补入独立高斯噪声即可。对强报告按精度揭示，使用[预测鞅 (5)][B]。给定站报告仍只加实场，每个条件协方差绝对值由 $G$ 上盖，故平方变差由
$$
       C w^2 (\mathcal C_k g_k^2)^{-1}
                        \sum_{|z|\le C_A k}G(z)^2\le C_A' w^2
$$
控制。目标与报告相距更远时同样可取此上盖。由条件收缩得 (2)。

另一项用于较大区域。给半宽 $t\ge k$ 内的报告，从未报告开始。对任意有界固定先验读数 $F$，
$$
       \|M(F)-\mu(F)\|_q
           \le C\min\{1,\sqrt q\, w\sqrt{\mathcal C_t/\mathcal C_k}\}
                                                        \|F\|_\infty .
                                                                    \tag{3}
$$
同样先换成独立站。给定站报告的协方差阵限制到 $O(t)$ 盒，算子范数至多 $C\mathcal C_t$，用行和及实场比较。故 $\sum_j\operatorname{Cov}(F,\sigma_j\mid\text{报告})^2\le C\mathcal C_t\|F\|_\infty^2$，使用平方变差得 (3)。本页的换报告只比较单个先验的预测增益，不宣称上精度后两个先验之间的差也单调。

## 对远外图样的精细展开

本节为全格先验，$\omega$ 给出距 $i$ 至少 $r$ 的外图样，$r\ge C_A k$，可取立方外或可比的偏心长方体外。无报告时的中心磁化记为 $m_i^\omega=E[\sigma_i\mid\omega]$。只读半宽 $Ak$ 内的 (1) 型表，$M^\omega$ 是另给外图样时的预测。记 $z_r=g_r/g_k$，$a_r=(k/r)z_r$，$\lambda_j=k^{3/2}\alpha_j/w$，$J$ 为其中的跳报告。置
$$
    T_{i,A}(y)=\frac1{2k^3}
           \sum_{j,l\in J}\lambda_j\lambda_l L_{ijl}
                               (y_j y_l-\mathbf1_{j=l}).
$$
则有某个固定 $\eta>0$，在 $C_A q^{10}w$ 充分小时，
$$
 \boxed{\begin{aligned}
  &\left\|M^\omega(S_i)-M(S_i)-E^\omega S_i
                      -w^2 T_{i,A}(Y)\,m_i^\omega/g_k\right\|_q\\
  &\hspace{10mm}\le C_A q^6
         [w z_r^2+w^2 z_r(k/r)^\eta+w^3 z_r],\\
  &\|T_{i,A}(\xi)\|_q\le C q,\qquad
           \|T_{i,A}(Y)-T_{i,A}(\xi)\|_q\le C_A q^2 w .
 \end{aligned}}                                                       \tag{4}
$$
第一行对固定 $\omega$ 及其真报告平均成立，亦可对无条件真报告平均。由[格梯度][grad]有 $|E^\omega S_i|\le C a_r$。若目标换单站 $Z_i$，只需
$$
        \|M^\omega(Z_i)-M(Z_i)-m_i^\omega/g_k\|_q
                                              \le C_A q^3 w z_r.    \tag{5}
$$

## 碰撞不能按单点上确界处理

以 $P,N$ 表报告的白噪声密度及带一个 $T_i$ 的分子。对 $P^\omega,N^\omega$ 同样记号。将全部 $\alpha_j$ 乘参数 $s$。第 $n$ 阶 Hermite 核为
$$
     E\left[T_{j_1}\cdots T_{j_n}\right]\prod_{\nu}\alpha_{j_\nu},
$$
分子多一枚 $T_i$，Wiener 积分前另有 $1/n!$。每一阶密度或分子项的高斯二次范数至多
$$
                        C_A^{n+1}\sqrt{n+1}\,w^n .                  \tag{6}
$$
对给定与未给定的差，右边可再乘 $C_A z_r$；若包括可能的标记 $T_i$ 在内的总腿数偶，则可乘 $C_A z_r^2$。

为此先将所在盒的乘积向一个外隔 $C_A k$ 的面预测。任意面图样下的自旋积绝对均值不大于全正面下的对应值。可由有限图中把有号场逐站换成绝对值的 Griffiths 比较得到。直接证明是用两份分别带正场及有号场的自旋，取和与差变量；所有边项和两类场项系数均非负，每站和差变量的混合矩非负，原自旋积的和及差按保留差变量的偶次或奇次展开，系数也非负。全正时接自由鬼点，奇数乘积添鬼点，应用零场 Wick。单腿接鬼点至多 $C_Ag_k$，两条真腿至多 $G(x-y)+C_A g_k^2$，后者也由实场比较得到。将各腿除以 $g_k$ 并展开差后，每个配对因子至多[三跳稿 (3)](tripod.md)的 $C_A B_{ij}$，单腿为 $O_A(1)$。在每个活动指标上用 $k^{-3}$ 计数，每个匹配的二次范数至多 $C_A^{n+1}$，因为至多一枚腿预先固定。计入匹配数、$1/\sqrt{n!}$ 和 $w^n$ 得 (6)。再用[有号首项][rank]及[偶部上盖][even]于中间面读数，得到差的额外因子。

用高斯超压缩，(6) 在 $L^q$ 多付至多 $(q-1)^{n/2}$。分母的负矩也一致。先对覆盖本表的独立站白报告验证，记密度为 $P_0$。无条件先验下 $\log P_0$ 偶凸，Hessian 的 Hilbert–Schmidt 范数由实场比较及平方泡上盖不超过 $C_A w^2$。梯度的高斯二次范数由 Poincaré 也至多 $C_A w^2$；(6) 且奇次零给 $\|P_0-1\|_2\le C_A w^2$。故在某个高斯概率至少一半的集合上，两者的偏差及梯度均为 $O_A(w^2)$。由凸性向外延长下盖，再用到该集合的距离的高斯集中，如[错配稿 (4) 后][shield]，得 $\|1/P_0\|_q\le C$。模拟通道把参考白噪声仍送到参考白噪声，对条件平均用 Jensen 即可。$P^\omega/P$ 由更外一层的相对密度比在固定正紧段。所有有限次 Hölder 升阶均可在前述 $q,w$ 条件下吸收，亦可换真报告平均。

## 比值的系数

以 $\Delta_\omega$ 表两先验之差。对报告数值 $y$，展开 $N^\omega/P^\omega-N/P$ 至二次得
$$
  E^\omega T_i+
  \sum_j\alpha_j y_j\,\Delta_\omega\operatorname{Cov}(T_i,T_j)
   +\frac12\sum_{j,l}\alpha_j\alpha_l(y_jy_l-\delta_{jl})
                             \Delta_\omega\kappa(T_i,T_j,T_l)
   -\sum_j\alpha_j^2(E^\omega T_j)\operatorname{Cov}^\omega(T_i,T_j).
                                                                    \tag{7}
$$
无条件奇矩为零。余项的 $L^q$ 范数为 $O_A(q^6 w^3 z_r)$。具体先合到同一分母，分子每项有一份差；(6) 给总次数三以上几何尾。分母倒数只作有限次恒等展开，最后余项保留真分母，按上一节的负矩上盖即可。不能按 $\sum_j \alpha_j^2 T_j^2$ 的逐样本上界取 Taylor 余项。

一次项有 $C_A\sqrt q\,w z_r^2$ 上盖。最后项对跳指标用 $|E^\omega S_j|\le C_A a_r$，行和由 (3) 的 $B_{ij}$ 界控制，故为 $O_A(w^2a_r+w^6z_r)$。二次中心混沌中含站报告的部分至多 $C_A q w^4 z_r$。对三跳项，用同一中间面及[有号首项][rank]，
$$
   \Delta_\omega\kappa(S_i,S_j,S_l)
     =L_{ijl}\,m_i^\omega/g_k+
         O_A\!\left(z_r(k/r)^\eta(B_{ij}+B_{il}+B_{jl})\right).
$$
三个均值乘积及均值与二点的分拆由梯度的 $k/r$ 支付。对 $j,l$ 作归一计数平方积分得 (4) 的第一行，$\eta$ 可减小到不超过一。(5) 只需保留常数项，用 (6) 估其余。最后，$T_{i,A}(\xi)$ 的界来自[三跳平方和 (1)](tripod.md)，与 $A$ 无关。换成真报告时，一份或两份噪声腿换为信号，各多出 $w$。对两份信号的项，取绝对值核 $|L|$，用 Wick 配对后的 $B_{ij}$ 界，每条配对在归一计数下是有界的二次算子；两条信号落在同一 $L$ 时用核的二次范数即可。混合一份噪声的项先对噪声积分。等价地，每个偶矩中不同 $L$ 由成对的腿接成圈，二个 Hilbert–Schmidt 因子可取迹，其余用算子范数。由此得 (4) 最后一式。

[odds]: ../../20261211-tangent-uniqueness/box/posterior.md
[shield]: ../../20261211-tangent-uniqueness/box/mismatch.md
[B]: ../../20261211-scale-information/colored/block.md
[grad]: ../../20261211-tangent-uniqueness/rigidity/subgaussian.md
[rank]: ../../20261211-tangent-uniqueness/higher/signed.md
[even]: ../../20261211-tangent-uniqueness/fk/even.md
