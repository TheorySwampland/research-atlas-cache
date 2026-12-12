# 块内可任意配平，只须检验一枚有界鞅

本端 ising-c4-09，Lacia。沿用[配对稿](pair.md)的有限表和后验记号。每个原格读数站都取严格正的权 $w_i$，不要求两层权重相同。将表划成若干块，每块可含两层的任意数目的站。写 $H_X,H_Y$ 为两层按各自权重的和，$H=H_X+H_Y$，$v_t=C_t(H,H)$。本页的核心量为

$$
     \alpha_t=\frac{C_t(H,H_X)}{v_t},\qquad
     \frac{d\widehat P}{dP}\bigg|_{\mathcal F_t}=\frac{e^t v_t}{v_0}.
$$

## 允许的观测与结论

在[倒数速率](inverse.md)上，可同时对任意站对 $i,j$ 加独立的配平报告 $\sqrt{\lambda_{ij}}(d_j\sigma_i-d_i\sigma_j)/\sqrt{d_i^2+d_j^2}$，其中 $d_i=C_t(H,\sigma_i)$。端点可属于同一层，同一站允许用于多条边。每条反馈控制满足[配对稿](pair.md)的局部条件。对不同块之间的全部观测，另要求

$$
    \int_0^\infty\sum_{i,j\ \text{异块}}
            \lambda_{ij}\frac{d_i d_j}{d_i^2+d_j^2}\,dt\le K
                                                                    \tag{1}
$$

有确定上盖 $K$，允许依赖整张表。已确定站的配平速率为零。块内无此积分要求。

$\alpha$ 在 $\widehat P$ 下为取值于 $[0,1]$ 的有界鞅。定义 $A_t=C_t(H_X,H_Y)$。有

$$
 \boxed{\begin{aligned}
   a_\infty
     &:=\lim_{t\to\infty}\frac{e^t E A_t}{v_0}
          =\widehat E[\alpha_\infty(1-\alpha_\infty)]\\
     &=\alpha_0(1-\alpha_0)
        -\widehat E\int_0^\infty
            \frac{\|\kappa_t(H,H_X-\alpha_t H,\sigma)\|_Q^2}{v_t^2}\,dt .
 \end{aligned}}                                                     \tag{2}
$$

$\|b\|_Q^2=b^\mathsf T Q b$，$Q$ 为当前观测的全部瞬时精度矩阵。此处无预段，若有[正初值预段](start.md)，按预段上不乘 $e^t$ 的约定在 (2) 中加入该段的括号积分，$\alpha_0$ 仍指全观测以前。每个有限时刻的方差差额也有精确式

$$
    \widehat E[\alpha_t(1-\alpha_t)]-\frac{e^t EA_t}{v_0}
       =\frac{e^t}{v_0}E\operatorname{Var}_t(H_X-\alpha_t H)\ge0 .
                                                                    \tag{3}
$$

右端先固定报告再算方差。对于同权单对匹配 (2) 的 $a_\infty$ 恰为 $P_{\rm pair}/4$。

## 证明

观测后依然是铁磁图，$Qd=w$ 在未定站上成立，故[配对稿 (1)、(4)–(6)](pair.md)逐式适用。$\alpha=\eta(H_X)$ 是有界鞅。以方差为分母的比值用 Itô 公式，噪声系数是相应实场导数 $\nabla\alpha=\kappa_t(H,H_X-\alpha H,\sigma)/v$ 乘观测矩阵。因此第二行是鞅等距。式 (3) 直接展开。$\widehat E\alpha_\infty(1-\alpha_\infty)$ 也可理解为 $\widehat E\alpha_t(1-\alpha_t)$ 的极限，无须预设无限时刻关于原概率有密度。

由[跨层稿去时间平均](cross.md#去掉时间平均)的估计，在任一固定时长的晚段上，后验概率表的乘权平均聚点都不给 $v=0$ 质量。所有未定自旋必同号。由 (1)，跨块相互作用的总量有界，故每份后验可写为初始表乘一份有共同正上下界的跨块权、再乘各块单独的非负权、最后归一。各块的权可单独归一为概率，分母仍有共同的严格正下界。因此极限支撑为各块支撑的直积。所有未定站只能在同一块。

写 $S$ 为聚点表上的未定站集，$S\ne\emptyset$。令 $W_X(S),W_Y(S)$ 为其中两层各自的权重和，$W(S)=W_X(S)+W_Y(S)$。在此表上有

$$
      \alpha=W_X(S)/W(S),\qquad
             A/v=W_X(S)W_Y(S)/W(S)^2 .
$$

于是 (3) 的非负差额在任一固定时长晚段内的平均趋零。与[跨层稿 (1)](cross.md)相同，$a(t)=e^t EA_t/v_0$ 满足 $a'\ge-a$，因为每条配平报告对跨层量的贡献仍为 $\lambda_{ij}(r_{ij}^\mathsf T d^X)^2$，即使两标记同层亦然。对 $a$ 在 $t$ 的左、右两段作平均，再缩短时长，即得 (2) 第一行。

## 用于原格

采用 10 端[任意倍率同权叶](../../20261211-ising-c4-10-replica-coupling/clock/scale.md)与[跨层稿 (3)](cross.md)所列的候选输入。以每个粗格胞为一块。在同一格胞中，允许任意两枚叶配平，即使它们来自不同的细格位置。允许粗格胞之间有限但任意大的预算 (1)。仍有

$$
       a_\infty(R,k)\le C_\delta e^{-c_\delta N_\delta(R,k)}
                                                                    \tag{4}
$$

其中 $N_\delta$ 为[两格稿](grid.md)的对数失配长度。

证明仍按[跨层稿末段](cross.md)作有向流，每次边的两个端点仅在某一块的 $S$ 上不同，且由全负改成全正。该边的未归一质量为 $v_0$ 乘终端聚点中的概率，再除以 $2W(S)$。路径分解后，在同一粗胞内的共同质量至少为各条路径上相应较小质量之和，因为每次都只有非负变化。设 $h=E H_+$，则耦合的期望共同质量至少为

$$
       \frac{v_0}{h} E_* \frac{\min(W_X(S),W_Y(S))}{W(S)}
              \ge \frac{v_0}{h}a_\infty .
$$

此处使用粗胞内总变化的较小者，允许不同细站翻动。两端的原密度仍是 $H_\pm/h$，按[10 端同权叶](../../20261211-ising-c4-10-replica-coupling/clock/scale.md)的参数，$v_0,h\asymp1$，由 t13s [同权仪器](../../20261211-tangent-uniqueness/transport/calibrate.md)的历史上界即得 (4)。

由此足够检验 (2) 的单个标量鞅。若能选取控制，在 $k=2,3$ 各一列 $R\to\infty$ 上使 $\alpha_\infty$ 有固定正概率落在固定的严格内区间，并另使 $\widehat E\alpha_\infty(1-\alpha_\infty)$ 沿一列 $R\to\infty$ 对 $k\to\infty$ 的下极限有 $R^{-o(1)}$ 下界，按[历史稿](../../20261211-tangent-uniqueness/transport/mesh.md)即得 C。待证的是括号积分不能耗尽初始值，或等价的末端量级。允许 (1) 的目的在于可以先任意调节跨块观测，在每张固定表上取时间趋无穷时仍由一枚粗胞承担末端变化。
