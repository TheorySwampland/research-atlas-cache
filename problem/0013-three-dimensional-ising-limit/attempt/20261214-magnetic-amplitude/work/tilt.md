# 任意有号无限外场相对于零场的绝对连续性

本页**无需 C、共形端、中心图或任何无振荡输入**。固定题定三维临界自由态 $\mu$。采用[临界谱比较][spec]、[有号次高斯 (1)][sg]、[小分歧簇的强制性 (1)–(5)][small]及各自候选前提。令 $G(x)=E_\mu\sigma_x\sigma_0$，$\widehat G$ 为二点的非负谱密度。对每站有限的任意确定实场 $h$，用 $\mu_h$ 表相应的同温 Gibbs 态，权中磁项为 $+\sum_x h_x\sigma_x$。$h$ 可变号且不需全局有界。

## 定理

令 $\mathcal H_G$ 为实有限支撑权在如下范数下的完备化，
$$
             \|f\|_G^2=\sum_{x,y}f_x G(x-y) f_y
              =\int_{\mathbb T^3}|\widehat f(k)|^2\widehat G(k)\,d_*k ,
                 \qquad d_*k=\frac{d^3k}{(2\pi)^3}.
$$
由于 $\widehat G$ 有正常下界，$\mathcal H_G$ 连续嵌入 $\ell^2$。有
$$
  \boxed{\quad
      \mu_h\sim\mu\ \Longleftrightarrow\ h\in\mathcal H_G,
     \qquad
      \mu_h\perp\mu\ \Longleftrightarrow\ h\notin\mathcal H_G .\quad}       \tag{1}
$$
第一项表示双向绝对连续。等价情形令 $X_h$ 为 $\sum h_x\sigma_x$ 的二次范数延拓，则
$$
        \frac{d\mu_h}{d\mu}=\frac{\exp X_h}{E_\mu\exp X_h}.
                                                                         \tag{2}
$$
无需硬截断级数在任意指定次序下收敛。此外存在与 $h$ 无关的 $c,C>0$，
$$
    c\min(1,\|h\|_G)\le\|\mu_h-\mu\|_{\rm TV}
                 \le C\min(1,\|h\|_G),                               \tag{3}
$$
域外取 $\|h\|_G=\infty$，总变差取事件概率差的上确界。

## 唯一性与二择

任一有限盒，给定外面的全部自旋。按 FKG 夹在全正与全负边界之间。把这两种边界用同一枚辅助自旋的两个值实现，并调辅助自旋自己的一项场，使其公平。内部某站在两个条件下均值差的一半，恰为它与辅助自旋的协方差。由 [Ding、Song、Sun 推论 1.3][DSS]，其上界是把所有外场都置零后的二点，也就是原零场盒的正边界磁化。由[全尺度正壁单臂][arm]，盒壁远去时这个上界趋零。单调耦合与任意有限组上的并界给唯一性，存在性由有限体积子列和局部条件律传递得到。因而 $\mu_h$ 尾平凡，$\mu$ 亦然。

两者整体上或等价或奇异。给一个说明。两份测度在有限自旋更改下均准不变，因为有限条件表逐项严格正。将 $\mu_h$ 关于 $\mu$ 分为绝对连续和奇异两部分，取一份承载奇异部分的 $\mu$ 零集，将所有有限更改像作可数并。所得仍为 $\mu$ 零集，且在有限更改下不变，故为尾事件。若奇异部分非零，则此集 $\mu_h$ 概率一。因此只余 $\mu_h\ll\mu$ 的情形。此时重复交换两者的论证，因已知不奇异，就有反向绝对连续。这里可在自旋构型的未完备乘积资料上取集，有限更改不变的可测集对每个有限盒外均可测。

## 能量有限给出真密度

对 $h\in\mathcal H_G$ 取有限支撑的 $h_n\to h$。则 $X_{h_n}\to X_h$ 于 $L^2(\mu)$，且每个固定阶的指数矩有一致上盖，由[有号次高斯][sg]。因此归一指数在任一有限次范数收敛到 (2)。有限外场时归一指数所给的律正是 $\mu_{h_n}$，局部条件表只用当前盒内场值，而 $h_n$ 在每一站都趋于 $h$。所以极限满足所需条件律。由唯一性得到 (2)，它严格正。

## 重抽内盒时的振幅

取有限坐标立方 $\Lambda$，$F=\Lambda^c$，在 $\mu$ 下先取盒外，再按条件独立重抽盒内两次，得到 $\sigma,\sigma'$。设
$$
        V_\Lambda=\inf_{\operatorname{supp} b\subset F}
                       \|h{\bf1}_\Lambda-b\|_G^2,\qquad
        D_\Lambda=\sum_{x\in\Lambda}h_x(\sigma_x-\sigma'_x),
$$
下确界只用有限支撑的 $b$。则
$$
   \boxed{\displaystyle
      c V_\Lambda\le E D_\Lambda^2\le 2 V_\Lambda,\qquad
                         E D_\Lambda^4\le C V_\Lambda^2 .}           \tag{4}
$$
上界直接在两份磁和中各减 $X_b$，差不变。二次用条件方差，四次用有号次高斯及两边相同的无条件边际，再取下确界。

说明下界，这里要区分**条件独立重抽**与下文用于给下界的**两份无条件独立样本**。另取 $\xi,\zeta$ 独立同律 $\mu$，按[分歧簇赋号][color]读出同异号区域和两域中双倍键的实键。保留这些资料以及所有同号簇和触及 $F$ 的分歧簇的符号，甚至可以再读掉[小簇稿 (2)][small]中不合格的所有簇的符号。剩余符号在给定资料下独立公平。已读资料确定 $\xi_F$，所以
$$
 \begin{aligned}
       \tfrac12 E D_\Lambda^2
        &=E\operatorname{Var}(X_{h{\bf1}_\Lambda}(\xi)\mid \xi_F)\\
        &\ge E\sum_{C\ {\rm 合格}}
                   \left(\sum_{x\in C} h_x\right)^2
          \ge c V_\Lambda .
 \end{aligned}
$$
末步用[小簇稿 (3)][small]，取该稿 $A=1$。$F$ 是六个坐标半空间的并，故所需 Hardy 常数一致。这个下界允许完全有号的 $h$。同一证明对满足该稿 Hardy 条件的任意集合给实际非线性预测误差与最优线性预测误差的双侧比较。

## 密度存在迫使能量有限

若 $\mu_h\sim\mu$，令 $Y=\log(d\mu_h/d\mu)$，在 $\mu$ 下几乎处处有限。按给定外盒的两份条件表之比，
$$
                   Y(\sigma)-Y(\sigma')=D_\Lambda .
$$
右边因左边是两个同分布有限随机变量之差而随 $\Lambda$ 一致紧。若 $V_\Lambda$ 无界，由 (4) 对 $D_\Lambda^2$ 使用 Paley–Zygmund，在一列盒上有共同正常概率使 $|D_\Lambda|\ge c'\sqrt{V_\Lambda}\to\infty$，矛盾。

最后 $V_\Lambda$ 正是所有在 $\Lambda$ 上等于 $h$ 的 $\mathcal H_G$ 元素的最小平方范数。确实先取任意逼近有限表，再按有限多个坐标以单点权修正，费用趋零。若沿立方耗尽时这些最小值有界，就能选一份有界范数序列，通过 Hilbert 弱紧性及逐坐标连续性得到一个元素在每一站等于 $h$。这证明 (1) 的必要性。

## 总变差尺度

设 $s=\|h\|_G\in(0,\infty)$，$Z=X_h/s$。在 $\mu$ 下 $Z$ 对称，方差一，四阶矩一致有界，故 $\Pr(Z\ge1/2)\ge c_0>0$。以 $Z\le-1/2$ 为事件，由 (2) 且分母至少为一，总变差至少 $c_0(1-e^{-s/2})$。上界在 $s\le1$ 时用 $|e^{sZ}-1|\le s|Z|e^{|Z|}$ 与有号次高斯，其余用一。这就给 (3)。

[spec]: ../../20261211-critical-magnetic-path/paper/scale.tex
[sg]: ../../20261211-tangent-uniqueness/rigidity/subgaussian.md
[small]: ../../20261211-tangent-uniqueness/rigidity/coercive.md
[color]: ../../20261211-tangent-uniqueness/box/sector.md
[arm]: ../../20261211-tangent-uniqueness/core/wired.md
[DSS]: https://arxiv.org/pdf/2107.09243#page=2
