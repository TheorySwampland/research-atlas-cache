# BFSS threshold and core continuation

**目标：** 判定 [第 69 题](../../problem.md)：每个固定 \(N\ge3\) 的未形变、去质心、规范单态 BFSS Hamiltonian 是否都有无界正点谱。

**路线：** 接续源单元第 108 批，研究通道通量、核心尾幅、完整物理残差与超自旋扇区内的谱认证。

**状态：** 已完成九个自然研究批次，最新为 batch 009。原问题仍未解决；没有新的高秩正能本征态或实际排除区间。第九批的代数谱隙由规范超荷关系直接推导；正本征态应用另需实际扇区本质谱阈值与成功的完整试探不等式，两者尚未形成数值证书。

**一句话结论：** 第九批将全部 16 个超荷放入局部多重态残差，得到不匹配 Clifford 分支的显式谱隙，并用局部对角 Spin(9) 标签实现真正超自旋；在有效扇区阈值下，一个严格有限矩阵上界即可认证正本征态，但尚未找到通过该测试的试探空间。

## Source

只读源固定于 [104716666422a5bb310d009b335baf713fea58a5](https://github.com/ACACIA0047/bfss-matrix-model/tree/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states)。所有研究文件只写本尝试；题面、其它题目/尝试及源仓库不修改。

来源记录：[首批](input/source.json)、[第二批](input/source-batch-002.json)、[第三批](input/source-batch-003.json)、[第四批](input/source-batch-004.json)、[第五批](input/source-batch-005.json)、[第六批](input/source-batch-006.json)、[第七批](input/source-batch-007.json)、[第八批](input/source-batch-008.json)、[第九批](input/source-batch-009.json)。规范算子代数、已给截断估计和继承的外部动力学命题分开列明，未声称独立审计整条源证明。

## Latest result: batch 009

报告：[batch-009.md](output/batch-009.md)。证明：[完整超荷匹配](work/complete-charge-matching.md)与[有限多重态束缚证书](work/multiplet-binding-certificate.md)。

取完整 256 维 Clifford 模 \(F\)，对映射 \(U:F\to\mathcal H_N\) 定义局部残差

\[
\mathfrak l_a[U]=\frac1{16}\sum_{\alpha=1}^{16}
\|Q_\alpha U-aU\gamma_\alpha\|_{\rm HS}^2.
\]

在正能分解 \(H_N=1_{256}\otimes h\) 后，其完整辅助算子的分支为

\[
(\sqrt h-a)^2+\frac{ak}{4}\sqrt h,
\qquad k=0,\ldots,16,
\]

重数为 \(\binom{16}{k}\)。\(k=0\) 是真正归一化超荷交织分支；所有不匹配分支以及原零能态分支都有统一下界

\[
\mathcal L_a\ge\frac{15a^2}{64}(1-P_{\rm match}).
\]

局部对角作用 \(R_N(g)UV_F(g)^*\) 在匹配分支上恰为实际超自旋作用。因此可以先在有限 Hermite 空间内精确施加对角 Spin(9) 标签，而不在试探空间中计算 \(H_N^{-1/2}\)。非匹配分支在证明中由上述谱隙支付。全部超荷残差仍只需两层额外输出；辅助纤维本身增加了维数，未宣称总复杂度降低。

若某个实际超自旋扇区的本质谱阈值有可靠下界 \(T_\lambda>0\)，且 \(0<a<\sqrt{T_\lambda}\)，则一个完整、归一化、具有相应对角标签的物理试探映射只要满足

\[
\mathfrak l_a[U]\le q<
\min\{15a^2/64,(\sqrt{T_\lambda}-a)^2\},
\]

就能推出原 BFSS 算子在

\[
[(a-\sqrt q)^2,(a+\sqrt q)^2]\subset(0,T_\lambda)
\]

中存在真实正本征值。该有限正证书不需要未知能带矩常数或小惩罚极限；它依赖真正的扇区本质谱隙，不能用于没有该隙的一般嵌入本征值情形。

源单元对 SU(3)、\(\lambda_3>6\) 有定性的全算子扇区阈值结论，继承其审阅状态。不能把其另一个通道模型阈值替代为全算子阈值。**本批没有数值化 \(T_\lambda\)，也没有给出通过该严格测试的实际矩阵。** 更高秩不能自动获得同样的正阈值。

## Earlier result

[第八批](output/batch-008.md)：[空间超荷双侧界](work/spatial-charge-enclosure.md)给精确 IMS 恒等式及完整有限球高频包围；[固定半径判据](work/finite-radius-charge-exclusion.md)在有效整体一阶矩上界下，用第 128 个单超荷局部残差能级排除原子。未求得实际严格裕量或矩常数。

[第七批](output/batch-007.md)：[占据局域化](work/charge-occupation-localization.md)与[紧性超荷证书](work/compact-charge-certificate.md)给两层完整超荷输出、显式高占据误差及惩罚谱双侧界。统一振子矩下的持续小残差推出原子，但序列未构造。完整 Yukawa 界为 \(4\sqrt{2N(N^2-1)}|X|\)。

[第六批](output/batch-006.md)：[完整点谱检测](work/complete-hermite-atom-detector.md)在继承一阶矩下得到统一有限 Hermite 可见性；[全 Hamiltonian 残差](work/hermite-full-residual.md)需四层输出。历史 Gaussian 列计算不构成本征值证书，也未继续扩展算例。

[第五批](output/batch-005.md)：[固定准备的能量选择](work/frozen-preparation-energy-selection.md)控制所选好能量和大维输入的完整响应，不覆盖被舍弃方向。

[第四批](output/batch-004.md)：[零平均辐射](work/zero-average-radiation.md)保留真实能壳曲率与 Weyl 交叉项；[物理比较分解](work/physical-comparison-leakage.md)保留通道内外正谱项。

[第三批](output/batch-003.md)：[固定阈值超自旋选择规则](work/threshold-superspin-selection.md)；禁止单极并非全通道点谱排除。

[第二批](output/batch-002.md)：[四次势规范捕获](work/gauge-capture-asymptotic.md)、[完整超荷通量](work/threshold-charge-flux.md)、[核心残差判据](work/core-incidence-certificate.md)。

[首批](output/batch-001.md)：[临界通量](work/threshold-aperture.md)、[核心精确谱系数](work/core-incidence.md)、[全秩规范捕获](work/symmetry-route.md)、[旧立方体辐射下界](work/radiation-response-floor.md)。核心尾幅非零裕量仍未计算。

## Verification

第九批为解析推导，内部检查了平均系数、右 Clifford 作用的顺序、联合字符重数、\(15a^2/64\) 下界、零能分支、对角旋转与实际超自旋的区别、正谱原像和完整输出域。没有独立审阅、形式化证明或新的数值算例。旧研究脚本及输出未改动。

## Branch maintenance

Owner 要求清理本尝试临时分支。已核对 8 个分支对应 PR #1--#8 均已合并，且当前分支头与已合并 PR 的头一致。**尚未执行删除**：当前连接无删分支动作，浏览器只有读取能力，容器的 Git 网络测试无法解析 github.com。

清单：[branch-cleanup-pending.json](output/branch-cleanup-pending.json)。[清理脚本](script/cleanup-branch.sh)只操作这 8 个精确分支，检查合并提交仍在当前 main、逐项核对 SHA，并以原子带租约事务删除。默认 dry-run，`--apply` 才删除；本轮只通过 shell 语法检查，未运行远端删除。本批发布不另建临时分支。

## Next step

1. 在实际对角超自旋标签内构造可处理的完整有限试探空间，并把严格残差上界与可靠的全算子扇区阈值比较；需要真正满足不等式，而非仅保留未求值公式。
2. 没有正扇区阈值时，继续寻求有统一紧性预算的完整多重态残差分支或其它嵌入点谱机制；不得把秩三阈值直接外推到全部秩。
3. 保留先前的物理源补空间、核心尾幅、允许阈值通量块及完整能带矩常数问题。无必要时不增加算例。

第九批给出局部、完整超荷、超自旋保持的有限正证书接口；原始高秩正点谱断言尚未决定。
