# 条件电流相交与三维临界两点下界

* **目标**　在原格三维临界最近邻 Ising 自由态中，把两份带远磁源的增广根簇在宽环内反复相遇的机制用于改进轴向两点下界。
* **路线**　按平方和对数的固定增量分段，在双真空余图保留一条磁腿以估计给定旧环未命中后的两访，再用独立标点递推，代回原多环树图。
* **状态**　已证带有限截止振幅代价的指数下尾，并在指定研究稿的原格输入下推出新的轴向历史下界。任意正硬阈值下的统一条件相遇率仍待证明。
* **一句话结论**　存在 $\delta>0$，使每个充分大截止 $X$ 都有 $\max_{1\le r\le X}r^{3/2}G(re_1)\ge c(\log X)^\delta$，将旧下界的指数从 $\sqrt{\log\log X\,\log\log\log X}$ 提高到 $\log\log X$ 的量级。

## 出发点

记 $G(v)=\langle\sigma_0\sigma_v\rangle_{\beta_c}^{\rm f}$，$q(r)=G(re_1)$，$e_1=(1,0,0)$。以最大范数取球，$B_s=\sum_{|v|_\infty\le s}G(v)^2$ 是半径 $s$ 内的两点平方和。每份独立试验由一份源为 $\{0,x\}$ 或 $\{0,z\}$ 的电流加一份无源电流构成。对两份根簇都访问的顶点 $v$ 赋权 $1/B_{|v|_\infty}$，其在环 $(m,b]$ 的期望量级为 $\Theta\asymp\log(B_b/B_m)$。

旧证明在每个宽环使用 $O(1/\Theta)$ 的下尾界，再以幂次隔离的局部事件控制四源根簇交点数的倒数。旧慢因子和本次的对数幂都约束每个截止以前达到的最大值。[加权共同访问](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-lorentzian/work/bubble-weighted-intersection.md) · [标记多环证明](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-lorentzian/work/marked-bubble-annulus.md)

## 证明与范围

* 记 $H$ 为前段确实没有共同访问给定标点的事件。保留原来的两枚远端，下一段加权访问量 $Z$、时钟 $t$ 满足 $P(H,Z<t/2)\le C[(1+t)^{-1}+\xi]P(H)+C\varepsilon$，其中 $\xi$ 是远端二点比误差，$\varepsilon$ 由两段间实际留出的半径比控制。若历史概率大于相应的误差门槛，下一段在该条件律下有固定的相遇机会。[直接条件化与幂次隔离 (2)–(6)](two-annulus.md) · [保留余图磁腿的两段估计 (8)–(16)](target-avoidance.md)
* 令 $M(X)=2+\max_{r\le X}r^{3/2}q(r)$。在远磁源二点比受控的宽环，若 $\Theta=\log(B_b/B_m)\ge K(1+\log M(X))$，全部加权访问量 $Z$ 满足 $P(Z\le\Theta/2)\le C e^{-c\Theta}$。证明计入了每道间隔丢失的平方和。代回原四源根律，反证列上的倒数交点数期望降至 $C e^{-c\log\log X}$，足以支付原四点和精度检验的全部误差。[间隔、负指数递推与原两点 (17)–(24)](annulus-budget.md)
* 达到记录的一列 $r\to\infty$ 满足 $r^{3/2}q(r)\ge c(\log r)^\delta$。对所有指定半径还需控制峰值回落。按任意正阈值直接条件于过去“少访”，仍有阈值附近质量与真实历史概率之比的费用。对于下一轮，历史峰的下界不能支付远端转换所需的振幅上界，任意大的固定对数幂尚未被排除。[硬阈值的条件式 (16)](target-avoidance.md) · [再次回代的预算](annulus-budget.md#增益的量词与下一轮)
