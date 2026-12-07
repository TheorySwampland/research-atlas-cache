# 两磁源的平移 Ward 恒等式

- **目标。** 对精确临界三维最近邻 Ising 自由态，在两个相隔固定宏观距离的磁源下，证明接触已归一化的通量满足平移 Ward 恒等式。
- **路线。** 用单点条件期望归并原四次、六次体项，保留归一化接触。双反射控制无迹通量的分裂项，再把全连通项的局部自旋分为介观平均与涨落。
- **状态。** 部分推进。一般分离两源的完整 Ward 余项为 \(o(\chi_R)\)。无散度相对平移及单方向双翼检验的完整余项为 \(O(1+\chi_R/R)\)。其绝对误差 \(o(1)\) 仍未闭合。
- **结论。** 在紧支无迹通量的六点全连通项中，只保留至少两个局部自旋减去其介观平均的项，绝对误差可达 \(O((\log R)^{-3})\)。此结论沿全部尺度成立。沿 \(\delta_R=\chi_R/R^2\to0\) 的尺度，四点与六点通量共用同一半径后，完整余项为 \(\mathcal C_R+H_4+H_6+O(\sqrt{\delta_R})\)，两个 \(H\) 均只含至少两枚局部涨落。

[介观六点分解 (1)–(7)](work/mesoscopic-six-point.md) 证明上述绝对界。六点项的配对上界必须留下一条连接两个局部自旋的二点线；平滑其中一端给 \(\chi_{Cb}/b^3\)，无迹和反演再给 \(b^{-2}\)。四点项没有这条剩余二点线。对已固定的非零接触，尚缺 \(H_4+H_6=-\mathcal C_R+o(1)\)。

[平面切口的固定系数 (1)–(5)](work/flat-flux-calibration.md) 以同一原生通量检验两个固定正磁源。横向剪切系数含一个严格小于一的配分函数比 \(r=-2B/\sinh(2\beta_c)\)：若平移电荷匹配，真实磁源在切口的行电流必须补出 \((r^{-1}-1)\mathcal C_R+o(1)\) 的正响应。已在 Ward 精度扣除了翻转数和行电流的谱尾。[矩形耗尽与平面四点式](work/flat-flux-exhaustion.md) 把这个检验传到无限自由态，并在整个切面控制交叉配对。全平面的带符号四点系数和紧支通量的匹配均未确定。

[双反射推导 (2)–(5)](work/double-reflection-split.md) 给出逐锚点 \(O(a^2u_R^2)\) 的分裂项估计。它使用原态二点的混合格差，对三局部槽与一外源组成的连通腿也适用。仅用通常红外界，求和后得到所有尺度的 \(O(1)\)。Ising cache 将全尺度 \(\chi_R/R^2\to0\) 列为待独立复核的研究结果；采用该输入才把这里的所有乘积项在全尺度降为 \(o(1)\)。[磁化率输入的状态](https://github.com/ACACIA0047/ising-model-cache/blob/44f72c23089c2549d3640db83075ee4fb706f925/research/critical-3d-ising-lorentzian/output/status.md)

[六键星上的电流读数 (3)–(6)](work/plaquette-star-response.md) 给出互补的精确表达。在与磁源有缓冲的应变区，整个四次对角差可用普通四点响应和一份原生两源电流中的两个平面构形概率差表示。这个概率差在局部不能逐构形化为二次多项式；它在带符号空间和中应给出多大的响应仍未知。

[固定近根下的族内抵消](work/fixed-root-cancellation.md) 给出两族的六点全连通项与自身分裂项之比趋于 \(-1\)，并分别估计原六次体项及多极修正。这里采用 Ising cache 对固定近根、两个远端的原生双电流接通结果，没有假设临界指数。[标量与剪切投影](work/shear-projection.md) 进一步在绝对 Ward 精度上把固定无散度检验归结为双线性通量和四次通量的无迹部分。剩下的是这些通量与已知平移接触的阶一匹配。

这里 \(\chi_R=\sum_{|z|_\infty\le R}\langle\sigma_0\sigma_z\rangle\)，整个推导使用 \((R/2)\sum_xh(x/R)\) 的 Ward 权重。关键点态结果是：在外源所在半空间，直角三点组的反射四点累积量夹在原两点函数反射差的两个固定正倍数之间。下界系数可写成一个严格正的局部四自旋协方差。由此可直接处理真实偏移处的单点腿。宏观下界只用临界二点估计和二进尺度选择。

[反射三点组与四次分裂项](work/reflected-split.md) 给出点态比较、符号、选尺度及非零接触检验。[完整带符号余项](work/folded-bulk.md) 保留四次的六点全连通项以及六次的八点全连通、\(5|1\)、\(3|3\) 分裂和通量修正。反射后原八点响应与其分裂项可合并为最高六阶的条件累积量。首次估计给出完整读数的 \(O(\chi_R)\) 上界；大块含纵向差的分裂项中，单点腿作二阶位置展开的误差为 \(O(\chi_R/R^3)=o(1)\)。式 (8) 记录原始分拆。

## 起点与区别

- Ising cache 的区域平移构造已在磁场矩收敛子列上给出闭区域的 Ward 响应，并指出从闭通量缩到单个有限面片的困难。本次检验的是给定有界程 Wick 通量的具体系数能否恢复同一接触。两镜的四色正权分解也已有原格先例；这里用它把三局部槽的一条外磁腿换端到原二点的双反射差。[区域平移](https://github.com/ACACIA0047/ising-model-cache/blob/6f168062cc88dcb2f5d594d99ee2066e2114be95/research/critical-3d-ising-stress-reconstruction/STATUS.md) · [四色分解](https://github.com/ACACIA0047/ising-model-cache/blob/6f168062cc88dcb2f5d594d99ee2066e2114be95/research/critical-3d-ising-yang-mills-transfer/work/shear-magnetic-return.md)
- 指定 Ward attempt 给出一自旋条件方差归一化的接触、消去单独附着局部槽的有界程修正，以及直角删除形状不能由局部散度逐系数消去的障碍。本次固定其四次与六次标准修正，估计该形状在原临界态中的实际响应。[状态](https://github.com/ACACIA0047/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/ATTEMPT.md) · [接触](https://github.com/ACACIA0047/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/exact-spin-ward-contact.md) · [通量修正](https://github.com/ACACIA0047/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/native-ward-multipole.md) · [直角形状](https://github.com/ACACIA0047/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/native-ward-split-orbit.md)
- Ising 主仓给出了平移得分、七点星的局域算符分解和归一化审查。维数二的 virial 插入到本题的 Ward 插入之间相差 \(a^{-2}\)。[得分](https://github.com/ACACIA0047/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.5/work/ward-bridge.md) · [局域分解](https://github.com/ACACIA0047/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/virial-transfer.md) · [归一化](https://github.com/ACACIA0047/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/msg/ward-normalization-audit.md)
- Ising cache 已对一般反射奇局部记录给出单磁腿偶极**上界**，并对另一应力代表元给出双源有符号电流与端点接触。这里对指定三点连通响应给出严格正的偶极**下界**，并在同一组磁源上估出相反符号的两个分裂族。[反射偶极](https://github.com/ACACIA0047/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/rooted-dipole-response.md) · [双源电流](https://github.com/ACACIA0047/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/two-source-current-stress.md)
