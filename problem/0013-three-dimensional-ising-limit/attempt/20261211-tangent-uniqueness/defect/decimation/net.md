# 全表条件二点的分层网格

沿用[先平均标签](marginal.md)的原格、输入及 $E,E_r$。在 $Q_R(o)$ 中有 $N\ge2$ 枚站。取 $p=2$（坐标平面阵列）或 $p=3$（体阵列），两站间距至少 $c_0 R N^{-1/p}$。$\xi=p-2b>0$，$T=N q_R$，以下常数可依赖 $c_0$。远根 $y$ 离盒中心至少 $D R$，$D$ 充分大固定，亦可用无限远版本。

**同时估计。** 有常数 $\epsilon,c,C>0$，只要 $T\le\epsilon$，就有
$$
 \boxed{\quad
       \Pr(E^c)\le C e^{-c/T},\qquad
       \Pr(E_r^c)\le C\exp\big[-c(R/r)^{\xi/2}/T\big].
       \quad}                                                        \tag{1}
$$
尤其，所有站及所有站对同时良好的例外概率至多 $C e^{-c/T}$，不付 $N$ 的幂。证明对每个固定远根一致，没有对所有远根同时取上确界。保留[有号磁投影 (1)–(2)](../../higher/signed.md)、[任意实场差比较](../../box/posterior.md)、[同号场最小有效键 (4)](../../entropy/mass.md)、[实场三阶 (2)](../../../20261211-ising-c4-09/third.md)等候选输入。

## 清洁内盒中的端点移动

令 $P$ 为在原格上给定有限个任意符号后的条件律，$\Gamma_P$ 为其截断二点。给定点都在 $Q_t(x)$ 外，$|x-x'|_\infty=h\le t/C_0$，$|j-x|_\infty\ge C_0t$，$j$ 未给定。取 $C_0$ 为足够大固定数，则
$$
     |\Gamma_P(x,j)-\Gamma_P(x',j)|
            \le C (h/t)^\eta G(x,j)                                 \tag{2}
$$
其中 $\eta>0$。半径取整不改变常数，$h=0$ 不用估计。

确实，取原零场中的 $H=E[\sigma_x-\sigma_{x'}\mid\partial Q_{4h}(x)]$。由最近邻 Markov 性，它也是任意外部给定后取同一内壳条件均值所得的函数。两端正负边界夹逼给 $\|H\|_\infty\le C g_h$。再用 Markov 性配对任意外点并送远，得 $L(H)=1-1=0$。于是由[有号投影 (2)](../../higher/signed.md)，
$$
    \big\|E[H\mid \partial Q_{\lfloor t/2\rfloor}(x)]\big\|_\infty
                   \le C g_t (h/t)^\eta .
$$
这里在原格用该式，外壳图样可任意指定，内核与 $P$ 相同。给出外壳后 $\sigma_j$ 的条件均值随外壳图样的振幅至多
$$
                         C G(x,j)/g_t ,
$$
用[任意共同实场差](../../box/posterior.md)、撤去外部已给点以及[单盒接线](../../higher/corridor.md#环带内的比较)即可。两侧给定外壳后条件独立，故得到 (2)。特别 (2) 同时适用于 $G$ 自身。由 $0\le\Gamma_P\le G$，$\Gamma_P/G$ 移动同一端点时误差至多 $C(h/t)^\eta$。若 $j$ 只要求离 $x$ 至少 $t/M$，$M$ 任意固定，缩小清洁盒到 $t/(2C_0 M)$ 仍有同一结论，常数和 $h/t$ 的上限可依赖 $M$。

## 两端都在清洁盒深处

若 $d=|i-j|_\infty\le t/4$，所有给定点在 $Q_t(i)$ 外，则
$$
                  \Gamma_P(i,j)\ge G(i,j)-C q_t .                 \tag{3}
$$
先在有限自由宿主中证明，再取自由耗尽。写 $J_P$ 为两站边际半对数赔率中相乘项的系数，即四角交叉比对数的四分之一。由[同号场最小有效键 (4)](../../entropy/mass.md)及[任意实场交叉比 (3)](../../box/posterior.md)，
$$
          \tanh J_+\le \tanh J_P\le G(i,j),
$$
其中 $+$ 表所有已给定符号改为正，有限宿主的右端可用完整无限格。正钉时 $E_+\sigma_i\sigma_j$ 至少为宿主无场二点，由 GKS。两均值的绝对值在 $+$ 及 $P$ 下均至多为 $C g_t$，用清洁盒正臂界。故 $\tanh J_+\ge\Gamma_+(i,j)$ 在耗尽后至少为 $G(i,j)-Cq_t$。

为还原 $P$ 的协方差，记 $z=\tanh J_P$，$v$ 为二站边际中 $i$ 的单点场的双曲正切，$m_i,m_j$ 为两均值。直接对 $j$ 两号平均，
$$
        m_i=\frac{v(1-z^2)+m_j z(1-v^2)}{1-v^2z^2},\qquad
        \Gamma_P(i,j)=(1-m_j^2)\frac{z(1-v^2)}{1-v^2z^2}.
$$
由单站有限能量，$z\le \sup_{i\ne j}G(i,j)<1$。故 $|v|\le C g_t$，$\Gamma_P(i,j)\ge z-C q_t$，得到 (3)。

## 逐层端点和已经报告的符号

只须处理有限远根，最后可在每一固定有限表上取极限。下文用 $i,j$ 表 $S$ 的两站，或 $i\in S,j=y$。总尺度取 $t_n=4R\,2^{-n}$，$n=0,1,\ldots$。取 $\kappa>0$ 充分小固定。在第 $n$ 层按边长 $h_n=\kappa t_n 2^{-n}$ 的半开立方作嵌套剖分，划分原点固定。每个含 $S$ 的格胞选一枚代表点。用 $I_n,J_n$ 表 $i,j$ 所在盒，代表为 $i_n,j_n$。若 $j=y$，则 $J_n=\{y\}$、$j_n=y$。置
$$
         V_n=\{l\in S:\ \operatorname{dist}_\infty
                                     (l,I_n\cup J_n)\ge t_n\}.
$$
这些集合依站对而定，$V_0=\varnothing$，随 $n$ 增大而嵌套，最后恰为 $S$ 中除去被测端点的全体。

对 $i,j$ 距离为 $d$ 的一对，选 $M$ 充分大固定。若 $M d>4R$，从 $n_*=0$ 开始。否则从满足 $t_{n_*}\ge M d$ 的最大 $n_*$ 开始。远根也从零开始。整个计算中 $t_n\le 2 M d$ 对 $n\ge n_*$ 成立，代表点始终互异，因 $\kappa$ 可依 $M$ 选小。起始量
$$
        R_n=\frac{\operatorname{Cov}(\sigma_{i_n},\sigma_{j_n}
                                        \mid\sigma_{V_n})}
                         {G(i_n,j_n)}
$$
在 $n=n_*$ 时至少为 $7/8$。确实，$V_0$ 为空时等于一，其余情形用 (3) 及 $q_{t_n}/q_d\le C M^{-2a}$。

由 $n$ 转到 $n+1$ 时，先保持同一份报告 $V_n$，只换成两枚子盒代表。用 (2) 的定倍版本依次移动两端，代价至多
$$
                    C_M \kappa^\eta 2^{-n\eta}.
$$
选 $\kappa$ 使全部这些代价之和小于 $1/16$。

## 各条边上依次给出一批自旋

在新的两端 $i',j'$ 上，依固定次序给出 $V_{n+1}\setminus V_n$。这些站各在两端之一 $2t_n$ 范围内。每给出一站 $l$ 时，当前 $\Gamma/G$ 的条件均值下降量及中心化增量上盖的平方都至多为
$$
        C\,\frac{G(i',l)G(j',l)}{G(i',j')}
            \ \le\ C' G(x_l,l),                                  \tag{4}
$$
$x_l$ 为两端中最近的一枚。由[保留方向 (3)](direction.md)的逐站计算，及较远距离至少为两端距离的一半即得。有限远根离整个 $S$ 足够远，故从不会是 $x_l$。每个 $x\in S$ 有
$$
     \sum_{\substack{l\in S\\0<|x-l|_\infty\le2t_n}} G(x,l)
                   \le C T\, 2^{-n\xi}.
$$
确实，低于最小间距时没有贡献，以上由体或面的装箱界及滑动磁幂逐环求和。故 (4) 所有漂移之和、中心化上盖的平方和都至多为 $C T\,2^{-n\xi}$。

取 $u_n=c_1 2^{-n\xi/4}$，$c_1$ 使全部 $u_n$ 之和小于 $1/8$。选 $\epsilon$ 充分小使漂移和至多为 $u_n/2$。由 Azuma，对这一条父子转移，
$$
     \Pr(\text{新报告造成下降超过 }u_n)
                        \le C\exp[-c\,2^{n\xi/2}/T].
$$
每层至多 $C_\kappa 2^{12n}$ 条待查的父子转移。因为两枚子盒已决定两枚父盒、全部代表和报告集合，穿过 $Q_R$ 的单盒数至多为 $C_\kappa 2^{6n}$。选择远根时只需要一个子盒。故对所有 $n\ge n_0$ 同时有效的例外概率至多为 $C\exp[-c\,2^{n_0\xi/2}/T]$。

对间距 $r\le d<2r$ 的所有站对，$2^{n_*}\ge c_M R/r$，于是取最小可能的 $n_*$ 即得 (1)。对远根取 $n_0=0$。上述良好时每份最终协方差比至少 $7/8-1/16-1/8>1/2$，给远根的单翻下盖时再用条件方差不超过一及 $G(i,y)\asymp G(o,y)$。在各固定 $S$ 上将远根送往无穷，可保留稍小的同一阈值。

## 由一份典型和表出发

(1) 与[先平均标签 (2)](marginal.md)合并。若 $T\le\epsilon,\ k\ge k_0$，则存在良好和表集 $\mathcal G$，满足
$$
 \boxed{\quad
   \Pr(Z\notin\mathcal G)\le C e^{-c/T},\qquad
   z\in\mathcal G,\ z'\ge z
       \ \Longrightarrow\ J(z')-J(z)\ge c' C(\{i:z_i<z'_i\}).
       \quad}                                                       \tag{5}
$$
取 $\mathcal G$ 为给定 $Z=z$ 后各 $E_r^c$ 概率至多 $C\exp[-c(R/r)^{\xi/2}/(2T)]$，且 $E^c$ 概率至多 $p_0/2$ 的和表。Markov 不等式及二幂求和给例外概率。对 $A=\{i:z_i<z_i'\}$，在[先平均标签 (2)](marginal.md)中，每环的 $\sum_j C(A_{jr})\le N C(A)$，且 $N q_r\le C T(R/r)^{2b}$ 对 $r\le 2R$ 成立。故这些损失至多 $C T e^{-c'/T} C(A)$，可以吸收。这就是保留近距离较强概率的用处。

特别，对任意正概率上集 $\mathcal U$，可由正关联和有限偏序上的随机支配耦合 $Z'\ge Z$，两边际分别为 $\operatorname{Law}(Z\mid\mathcal U)$ 和 $\operatorname{Law}(Z)$。任何这样的耦合都有
$$
           E[J(Z)\mid\mathcal U]\ge
                    c' E C(\{i:Z_i<Z'_i\})-C e^{-c/T}/g_R .       \tag{6}
$$
在不良好基点用 $|J|\le C/g_R$ 和 $C(S)\le C/g_R$，均由[单盒效应](../../core/hit.md)及[有限根比较](hidden.md#全部单站响应同时良好)。这里当 $T$ 为小固定正数时，坏表的概率已与站数无关，误差仍可大过小幅上移的容量。因此 (5) 尚未把[全部上集 (1)](marginal.md)的对数限制消去。
