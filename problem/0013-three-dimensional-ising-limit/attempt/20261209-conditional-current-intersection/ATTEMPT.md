# 条件电流相交与三维临界两点下界

* **目标**　在原格三维临界最近邻 Ising 自由态中，把两份带远磁源的增广根簇在宽环内反复相遇的机制用于改进轴向两点下界。
* **路线**　按平方和的对数增量切环，先计算前一环共同访问偏少时后一环的条件概率，再核算递推所需的远端、局部化和环间隔预算，将可证估计代回旧多环证明。
* **状态**　已得到给定前环标点未命中后的两段估计，在结算多段的物理间隔与轴向增益。
* **一句话结论**　在双真空余图的两访链中保留一条磁腿，可以把真实的前环未命中概率乘回方差预算；所需间隔的对数物理宽度有显式上界。

## 出发点

记 $G(v)=\langle\sigma_0\sigma_v\rangle_{\beta_c}^{\rm f}$，$q(r)=G(re_1)$，$e_1=(1,0,0)$。以最大范数取球，$B_s=\sum_{|v|_\infty\le s}G(v)^2$ 是半径 $s$ 内的两点平方和。每份独立试验由一份源为 $\{0,x\}$ 或 $\{0,z\}$ 的电流加一份无源电流构成。对两份根簇都访问的顶点 $v$ 赋权 $1/B_{|v|_\infty}$，其在环 $(m,b]$ 的期望量级为 $\Theta\asymp\log(B_b/B_m)$。

旧证明在每个宽环使用 $O(1/\Theta)$ 的下尾界，再以幂次隔离的局部事件控制四源根簇交点数的倒数。将逐半径的 $r^{3/2}q(r)$ 与截止前的最大值分别追踪。记录所得界的量词、可复用的条件以及第一条仍需新输入的不等式。[加权共同访问](../../../../../Topic/ising-model-cache/research/critical-3d-ising-lorentzian/work/bubble-weighted-intersection.md) · [标记多环证明](../../../../../Topic/ising-model-cache/research/critical-3d-ising-lorentzian/work/marked-bubble-annulus.md)

先用原混合定理核算[两段条件律与保护环递推](two-annulus.md)，再以[靶簇余图和远端转换](target-avoidance.md)缩短间隔。
