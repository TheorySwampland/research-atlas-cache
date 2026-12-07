# 两磁源的平移 Ward 恒等式

- **目标。** 对精确临界三维最近邻 Ising 自由态，在两个相隔固定宏观距离的磁源下，证明接触已归一化的通量满足平移 Ward 恒等式。
- **路线。** 沿纵向邻点的中面折叠原测度，比较带符号的局部累积量与原两点函数的一阶格差，再在同一列尺度上涂抹两条磁腿。
- **状态。** 部分推进。四次体项的两族真实分裂贡献已分别定号、定量。四次与六次体项合计的 \(o(1)\) 仍未证明。
- **结论。** 同一组固定磁源可给出 \(O(1)\) 且绝对值有正下界的相对平移接触，同时在无穷多个尺度上，两族四次分裂贡献分别是 \(+\Theta(\chi_R)\) 与 \(-\Theta(\chi_R)\)。两族相加后的余额、全连通项和六次项之间的抵消决定了这项 Ward 检验。

这里 \(\chi_R=\sum_{|z|_\infty\le R}\langle\sigma_0\sigma_z\rangle\)，整个推导使用 \((R/2)\sum_xh(x/R)\) 的 Ward 权重。关键点态结果是：在外源所在半空间，直角三点组的反射四点累积量夹在原两点函数反射差的两个固定正倍数之间。下界系数可写成一个严格正的局部四自旋协方差。由此可直接处理真实偏移处的单点腿。宏观下界只用临界二点估计和二进尺度选择。

[反射三点组与四次分裂项](work/reflected-split.md) 给出点态比较、符号、选尺度及非零接触检验。[完整带符号余项](work/folded-bulk.md) 保留四次的六点全连通项以及六次的八点全连通、\(5|1\)、\(3|3\) 分裂和通量修正。反射后原八点响应与其分裂项可合并为最高六阶的条件累积量。完整读数有 \(O(\chi_R)\) 上界；大块含纵向差的分裂项中，单点腿作二阶位置展开的误差为 \(O(\chi_R/R^3)=o(1)\)。最后的式 (8) 给出尚未闭合的同权重估计。

## 起点与区别

- 指定 Ward attempt 给出一自旋条件方差归一化的接触、消去单独附着局部槽的有界程修正，以及直角删除形状不能由局部散度逐系数消去的障碍。本次固定其四次与六次标准修正，估计该形状在原临界态中的实际响应。[状态](https://github.com/ACACIA0047/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/ATTEMPT.md) · [接触](https://github.com/ACACIA0047/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/exact-spin-ward-contact.md) · [通量修正](https://github.com/ACACIA0047/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/native-ward-multipole.md) · [直角形状](https://github.com/ACACIA0047/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/native-ward-split-orbit.md)
- Ising 主仓给出了平移得分、七点星的局域算符分解和归一化审查。维数二的 virial 插入到本题的 Ward 插入之间相差 \(a^{-2}\)。[得分](https://github.com/ACACIA0047/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/ward-bridge.md) · [局域分解](https://github.com/ACACIA0047/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/virial-transfer.md) · [归一化](https://github.com/ACACIA0047/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/msg/ward-normalization-audit.md)
- Ising cache 已对一般反射奇局部记录给出单磁腿偶极**上界**，并对另一应力代表元给出双源有符号电流与端点接触。这里对指定三点连通响应给出严格正的偶极**下界**，并在同一组磁源上估出相反符号的两个分裂族。[反射偶极](https://github.com/ACACIA0047/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/rooted-dipole-response.md) · [双源电流](https://github.com/ACACIA0047/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/two-source-current-stress.md)
