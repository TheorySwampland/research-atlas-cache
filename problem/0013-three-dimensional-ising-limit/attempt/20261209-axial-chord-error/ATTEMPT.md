# 原格轴向三距离的单侧弦差

* **目标**　在三维最近邻、单位耦合、零场、精确临界的无限自由 Ising 态中，估计 $q(n)=\langle\sigma_0\sigma_{ne_1}\rangle$ 的加权弦差负部。
* **路线**　在原轴转移谱和带源 FK 图上直接比较 $n,2n,3n$，并从较短轴距构造 $q(3n)$ 的下界。
* **状态**　已得到能按题设权重求和的短区间重建误差。原模型的弦差负部可和性仍待证明。
* **结论**　单靠已发表的原格估计，就能在每个充分大 $n$ 用 $[n,2n]$ 内 $O(\log n)$ 个轴两点下估 $q(3n)$，并使对数误差在整个目标级数中绝对可和。[短区间下界](short-interval.md)

取 $\theta=\log 2/\log 3$，所有对数均为自然对数。记

$$
c_n=(1-\theta)\log q(n)+\theta\log q(3n)-\log q(2n),\qquad
P(N)=\sum_{n=2}^{N}\frac{\log n}{n}(-c_n)_+ .
$$

旧稿式 (5) 正是 $\sup_N P(N)<\infty$。它先由不带 $\log n$ 的带号和选择协方差，再用负部的一阶矩控制纯幂振幅的上端。结合仓内的 $\limsup n^{3/2}q(n)=\infty$，得 $p_*=\liminf[-\log q(n)]/\log n<3/2$。此后非高斯子列使用分离四窗的四点下界。这些蕴含保留原稿的证明状态。[旧稿式 (1)–(5)](https://github.com/ACACIA0047/ising-model-cache/blob/d372d229/research/critical-3d-ising-uniqueness-scale-path/work/axial-chord-curvature.md) · [严格幂分支及其非高斯子列](../20261205-four-source-bubble/four-point.md)
