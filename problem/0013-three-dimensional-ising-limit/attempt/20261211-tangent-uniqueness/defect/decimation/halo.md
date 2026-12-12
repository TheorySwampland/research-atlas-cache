# 以边带的磁荷作共同参照

采用[正规阵列](net.md)的几何。$T=N q_R$ 充分小固定，最小站距至少为 $c_0 h$，$h=R/N^{1/p}$，$p=2$ 或 $3$。以下常数可依赖该几何和固定 $k$。表 $S$ 上读出和标签，$J$ 为[两批改动](mixed.md)中的条件远端荷。对于 $A\subset S$ 记
$$
                    J_A(z)=E[O\mid Z_A=z] .
$$
$A$ 为空时取零。$0\le\lambda\le1$。所有条件磁荷仍先用有限远站，除以相应完整格二点后送远。

取边长在 $[l,3l]$ 的坐标长方块 $P$，亦以 $P$ 表其中站集。$l\le C R$，取整后仍保持固定倍数长宽比。$p=2$ 时给长方形补成同宽的三维盒，站均在中央面。设 $0<\theta<1/20$，$\theta l$ 至少为充分大固定常数，$l\ge c_1 h$。沿内侧去掉厚度 $\theta l$ 的边带 $H$，留下内部站 $A=P\setminus H$。外部为 $D=S\setminus P$，令
$$
             m=\max(1,(l/h)^p),\qquad
                 C_\theta=\exp(C\theta^{-C}).
$$
可以增大 $C$，后文同类常数记作 $C_\theta$。

## 同一份内部标签，任意外表

对给定的 $Z_H=v$，定义只读块内标签的量
$$
      U_P(z_A,v)
       =\max_{w}\left|J_S(z_A,v,w)-J_{H\cup D}(v,w)\right| ,
$$
最大值遍及任意 $Z_D=w$。则
$$
 \boxed{\quad E[U_P(Z_A,v)\mid Z_H=v]\le C_\theta\sqrt m .\quad}     \tag{1}
$$
左边再给定任意完整的块外双层自旋也有同一上盖。故在只给定任意块外完整自旋时，仍有 $E[U_P\mid x_D]\le C_\theta\sqrt m$。这里的上确界在平均**之内**，没有对每一个外表重新选择满足上盖的内部标签。

## 两张实体壳

令 $\Sigma,\Theta$ 分别为距块边界向内约 $2\theta l/3,\theta l/3$ 的两张长方壳，每张都给出两层的全部边界自旋。第一层取整格面，第二层取相应坐标乘 $k$ 的格面。壳上有和标签时照常保留，壳的可取值只遍及相容的图样。第二层翻号后，给定和标签即合并两号或固定两号，竖向合并永远不跨过这两张壳。因此最近邻 Markov 分隔在给出壳自旋后保持。

给定任意 $Z_H=v$，下列两项一致成立。
$$
 \begin{aligned}
  \frac{d\operatorname{Law}(\Sigma\mid v,\Theta)}
       {d\operatorname{Law}(\Sigma\mid v)}&\le C_\theta,\\
  \sup_{w}\operatorname{osc}_{\Sigma} E[O\mid v,w,\Sigma]
                                &\le C_\theta/g_l .
 \end{aligned}                                                      \tag{2}
$$
第一项也适用于给定 $v$ 后再指定任意块外完整自旋或和标签，因可混合 $\Theta$ 的条件值。振幅只对到达的实体壳图样计算。

实体壳的位置要与站集配合。每个面距其名义位置可移动 $\theta l/30$。在这段格位置内均匀取值，对每枚固定观察站 $i$，
$$
      E_{\Lambda}g_{1\vee\operatorname{dist}(i,\Lambda)}
                            \le C g_{\theta l}.                    \tag{3}
$$
确实 $b<1$ 使 $\sum_{j\le a}g_j\le C a g_a$。对有限个面求和，故可同时使两张壳均满足
$$
        \sum_i g_{1\vee\operatorname{dist}(i,\Lambda)}
                                \le C\theta^{-C} m g_l .            \tag{4}
$$
这里仅对 $S$ 在边长 $O(l)$ 的固定倍盒内的站求和，第二层按对应的第一层距离计算，仍可用此界。选面后两壳间、内壳到 $A$ 以及外壳到 $D$ 均保持 $c\theta l$ 以上的间距。任意预定格面可能穿过许多同面的观察站，故没有对其直接假设 (4)。

### 相对密度

先给出 $v$ 后再给出两张壳的一份图样。隐号 $\zeta$ 只剩 $H$ 内零标签上不属于壳的站。在固定 $\zeta$ 时，两层各自为原格，另留固定的共同有号钉值。两壳权的对数四角差至多为 $C\theta^{-C}$，可用[共同实场的交叉比 (3)](../../box/posterior.md)，将一壳分成 $O(\theta^{-C})$ 个直径至多 $c\theta l$ 的小片，逐片换值。各片到另一壳离开固定大倍数片宽，按单片接线界。两份图样若部分壳站同时是已给的标签，仍只在相容的完整壳图样间比较；共同固定部分可删除，改变的壳自旋总属于相应片，两层各付上述代价。

将 $\zeta$ 积掉时用[两批改动 (5)–(8)](mixed.md)的有号对数插值。具体地，两份壳变化引起的两对数权差，在隐号 $i$ 的振幅分别至多为
$$
              u_i=Cg_{1\vee\operatorname{dist}(i,\Sigma)},\qquad
              t_i=Cg_{1\vee\operatorname{dist}(i,\Theta)} .
$$
由正臂和任意共同场交叉比，近处用有限能量。所有中间律的影响矩阵仍有小行列和。因此对数差的新增代价至多为
$$
                 C\left(\sum_i u_i t_i+
                            \sum_{i\ne j}u_i G(i,j)t_j\right).
$$
对角项中至少一侧至多 $C_\theta g_l$，另一侧用 (4)。二站相距至少 $\theta l/20$ 时用 $C_\theta q_l$ 及两总和，其余项仍有一侧至多 $C_\theta g_l$，再用行和。故总代价至多为 $C\theta^{-C}(m q_l+(m q_l)^2)$，其中 (4) 的系数这里只为 $\theta$ 的固定负幂。这是 $C'\theta^{-C'}$，因 $m q_l\le C T$ 由装箱尺度及 $p>2b$。两壳交叉比给 (2) 第一式。

### 远端荷的振幅

两份壳给值不同但全部隐号相同时，两层远端荷的差至多为 $C_k/g_l$，用[有号钉值的全正夹逼](flip.md)及整盒容量。壳变化对任一隐号单站条件率的影响，在固定倍盒内至多为 $C g_{1\vee\operatorname{dist}(i,\Sigma)}$；在其余地方至多为 $C_k q_d/g_l$，$d$ 为到盒心距离，用[单盒接线](../../higher/corridor.md#环带内的比较)。现在允许外部 $D$ 的零标签也有隐号。由 (4)、全表行和及 $m q_l\le C T$，这些影响之和至多为 $C_\theta/g_l$。用[共同热浴耦合](hidden.md#给定和表后耦合隐藏符号)，所有隐号的期望错配数至多为同一量级，逐站支付磁荷，完成 (2) 第二式的择面版本。

## 内部标签与内壳的平均信息

记 $p_v$ 为给定 $Z_H=v$ 的概率，条件 $\Sigma$ 后的版本为 $p_{v,\Sigma}$。对每一份内壳给值，
$$
       \left\|\operatorname{Law}(Z_A\mid v,\Sigma)
                         -\operatorname{Law}(Z_A\mid v)\right\|_{\rm TV}
                               \le C_\theta\sqrt m\, g_l .          \tag{5}
$$
确实，依次给出 $A$ 上两层的**真实自旋**，比较任两份内壳。在任一共同前缀后，余下 $H$ 隐号在相同输入时，各站条件率的变化至多 $C g_{1\vee\operatorname{dist}(i,\Sigma)}$。若有壳上隐号已经固定为不同值，它的影响也已计入整壳变化。其余的隐号按照[两批改动 (8)](mixed.md)中影响矩阵的几何级数，平稳错配概率向量至多为 $C(I+G_{\rm off})u$，其中 $u_i=Cg_{1\vee\operatorname{dist}(i,\Sigma)}$，$G_{\rm off}$ 为非对角部分。下一枚真实自旋 $j\in A$ 到壳相距至少 $c\theta l$，在固定隐号时两份条件均值差至多为 $C_\theta g_l$。改变隐号还需支付
$$
                   C\sum_i G(i,j)u_i\le C_\theta g_l .
$$
此处先乘矩阵再用同一几何级数，求和中靠近 $j$ 的 $u_i\le C_\theta g_l$，离 $j$ 较远的用 $C_\theta q_l$ 和 (4)。该论证允许其余一层同站的自旋已给出。每枚真实自旋的条件正负率有固定正下盖，故条件相对熵至多 $C_\theta q_l$。对最多 $C m$ 个坐标用链式法则，再用 Pinsker 及取和标签的压缩，得 (5)。

## 把上确界放在平均以内

对 $p_v$ 中内部每张和表 $z$ 写
$$
          f_z(\Sigma)=\frac{p_{v,\Sigma}(Z_A=z)}{p_v(Z_A=z)} .
$$
则 $E_v f_z=1$，由 (5)
$$
       \sum_z p_v(Z_A=z)\,E_v|f_z-1|
                              \le C_\theta\sqrt m\,g_l .           \tag{6}
$$
对外部任一标签 $w$，由两壳密度界及 Markov 分隔，$E_{v,w}|f_z-1|\le C_\theta E_v|f_z-1|$。同时 $E_{v,w}f_z\ge1/C_\theta$，用同一双向交叉比的下界。因此
$$
 \begin{aligned}
   |J_S(z,v,w)-J_{H\cup D}(v,w)|
     &=\left|\frac{\operatorname{Cov}_{v,w}
                         (E[O\mid v,w,\Sigma],f_z(\Sigma))}
                          {E_{v,w}f_z(\Sigma)}\right|\\
     &\le \frac{C_\theta}{g_l}E_v|f_z-1|.
 \end{aligned}
$$
取 $w$ 的上确界再用 (6) 即证 (1)。若另给完整外部自旋，内部标签的分布相对 $p_v$ 的密度也有 $C_\theta$ 上盖，仍由同一两壳比较。
