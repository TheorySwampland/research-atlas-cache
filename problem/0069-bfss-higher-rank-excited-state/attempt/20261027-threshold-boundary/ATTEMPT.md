# BFSS threshold and core continuation

**目标：** 判定 [第 69 题](../../problem.md) 的断言：每个固定 \(N\ge3\) 的未形变、去质心、规范单态 BFSS Hamiltonian 是否都有无界正点谱。

**路线：** 从源单元第 108 批接续，研究实际二体通道通量、SU(2) 核心尾幅、完整规范投影下的谱计数，以及原物理源的辐射响应。

**状态：** 已完成本尝试的三个自然研究批次，最新为 batch 003。原问题仍未解决，未建立任何新秩的正能本征值。新增结论明确列出继承性物理假设；对新推导作了定向交叉检查，尚未单独复核全部继承输入。

**一句话结论：** 在前两批的谱计数与核心判据之上，第三批得到固定能量阈值通量的完整超自旋选择规则，并在保持准入维数下进一步放宽辐射物理比较的误差预算；原高秩正点谱仍未解决。

## Source

只读接续源：固定于提交 [104716666422a5bb310d009b335baf713fea58a5](https://github.com/ACACIA0047/bfss-matrix-model/tree/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states) 的源研究单元。其 [batch 108](https://github.com/ACACIA0047/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/output/batch-108.md) 明确记录原命题未解。

本尝试只修改本目录。题面、注册表、其它尝试和源仓库均保持原状。[首批来源记录](input/source.json) 与 [第二批来源记录](input/source-batch-002.json) 与 [第三批来源记录](input/source-batch-003.json) 固定输入版本、依赖文件及 blob SHA。

源单元的输入规则允许直接采用两篇固定基线论文。它们与后续研究笔记采用不同的证据层级；本尝试的 BFSS 推论均逐项列明后续研究假设。新证明中的规范 Gaussian 估计、四次势体积积分、自由辐射界、临界 Newton 核和残差矩阵论证在各笔记内展开。

## Latest results: batch 003

[第三批报告](output/batch-003.md) 将实际阈值通量的完整超荷交织提升为 Spin(9) 超自旋选择规则：只在子态能量 \(e\) 的超自旋与中心 Clifford 因子 \(44\oplus84\oplus128\) 的有限张量谱中允许非零单极；若母态第一最高权坐标超过所有子态对应坐标加 2，则单极消失，固定提取系数获得三阶空间权重。[证明](work/threshold-superspin-selection.md)。

[纵向参数改进](work/longitudinal-admission-optimization.md) 将新准入矩形沿传播方向的宽度取为 \(b/55\)，不降低 \(\dim\mathscr K\ge2^{49}\)；整个辐射分量平方范数严格小于 \(9\kappa_*/40\)，所需实际物理比较界可放宽到 \(\|B_zD_{55}\|\le\sqrt{\kappa_*}/5\)。[精确算术检查](output/aspect-ratio-certificate.json)。这些结论均不足以控制完整物理互补输入，也没有建立新的高秩正本征值。

## Earlier result: batch 002

完整报告见 [batch-002.md](output/batch-002.md)。

| 新结果 | 具体结论 | 对原问题的边界 |
| --- | --- | --- |
| [四次势与规范捕获](work/gauge-capture-asymptotic.md) | \(N_2^+(M)\le C(1+M)^{18}\)，包含完整物理重数；只需继承的固定三阶矩。SU(3) 阈值避让区间宽度可达 \(cM^{-17}\)，相应标量流裕量可达 \(cM^{-35}\) | 未给出高秩矩估计、数值阈值位置或物理 LAP 范数界 |
| [纵向波包修正](work/longitudinal-radiation-repair.md) | 保持原物理源、半径和谱参数，把纵向边长改为原来的 \(1/32\)，保留至少 \(2^{49}\) 维的准入空间；整个空间的辐射响应平方小于 \(25\kappa_*/64<\kappa_*/2\) | 实际物理比较 \(B_zD_\parallel\) 与互补输入仍未控制 |
| [完整超荷与阈值通量](work/threshold-charge-flux.md) | 固定实际列的 \(\mathscr T_eQ_\alpha=q_{e,\alpha}\mathscr T_e\)，对全部 16 个超荷成立；非零奇异值重数与秩均为 \(256\) 的倍数 | 完整电荷相容性仍允许非零 monopole；未确定实际通量是否消失 |
| [核心尾幅残差判据](work/core-incidence-certificate.md) | 完整电荷 Gram 与精确边界矩阵之差是正的 PDE 残差二次型；给出可认证 \(GT\ne0\) 的有限严格裕量，并保留全部高边界返回 | 实际矩阵、外部逆常数和正裕量尚未计算；非零尾幅仍未认证 |

谱计数的端点指数 18 取代首批的 \(36+\eta\)。新的波包估计改变了系数空间，因此与首批对旧空间证明的辐射下界相容。阈值通量与核心尾幅是两个不同的未知量。

## Earlier results retained: batch 001

首批报告为 [batch-001.md](output/batch-001.md)，已在 [608d15df703ab21d22a7a84adb26bc4275e3d9e3](https://github.com/ACACIA0047/research-cache/commit/608d15df703ab21d22a7a84adb26bc4275e3d9e3) 发布。

- [实际临界通道](work/threshold-aperture.md) 给出
  \[
  v=\frac{2Q}{7|S^8|}\kappa(r)r^{-7}+\mathcal R,
  \qquad \mathcal R\in L^2_3,
  \]
  以及 \(R^{-1/2}\) 的有限壳通量误差、临界对数系数和 \(Q=0\) 的临界可积性判据。
- [核心精确系数](work/core-incidence.md) 将 \(L^{-11}\) 尺度提升为
  \[
  L^{11}\lambda_d(L)=\frac{11}{2}\|\mathsf A\|^2
  +O_\delta(L^{-\delta}),\qquad0<\delta<1/2.
  \]
  在获准采用的唯一基态结论下，
  \(\lim L^{11}\lambda_1(L)=(2/11)\|GT\|^2\)。
- [全秩规范投影](work/symmetry-route.md) 给出九个伴随坐标的捕获迹界
  \(C_N\dim F(RK)^{8(N^2-1)}\)。该全秩辅助估计继续保留；其 SU(2) 点谱后果已被第二批改进。
- [旧辐射空间的下界](work/radiation-response-floor.md) 证明其中某单位输入的辐射响应平方大于 \(9\kappa_*/16\)，排除了旧空间的半裕量目标。完整物理比较项仍可能相干抵消。

## Verification

本尝试以解析推导为主。第三批进一步核对完整 Clifford 分解、Spin(9) 选择规则、固定列的旋转协变及准入矩形的严格有理数常数。第二批针对新的奇异轨道积分、径向壳误差、矩阵主部交换子、实际快真空的二阶导数、完整 Weyl 交叉项以及高边界残差预算作了检查。阈值证明初稿中仅有一阶源正则性的不足已通过新的二阶投影、相位、Gaussian 和实际坐标论证补足。

两个自由辐射结果配有精确有理数检查：[下界脚本](script/check-radiation-floor.py) 与 [下界结果](output/radiation-floor-certificate.json)，以及 [修正脚本](script/check-radiation-repair.py) 与 [修正结果](output/radiation-repair-certificate.json)。从本尝试目录运行第二批脚本：

~~~bash
UV_CACHE_DIR=/tmp/bfss-0069-uv-cache uv run --offline python script/check-radiation-repair.py
~~~

这些脚本核对有限常数和指数，不是 BFSS 数值对角化。尚无已完成的实际核心非零证书。第一批报告另修正了一处 LaTeX 定界符，其数学内容不变。

## Next step

1. 对第三批改进后的准入空间证明实际比较界
   \(\|B_zD_{55}\|\le\sqrt{\kappa_*}/5\)，并继续控制完整互补源。波算子的强极限不能直接提供这个固定半径的定量界。
2. 为核心判据建立一个实际物理有限边界框架，计算完整电荷 Gram、残差矩阵与紧源行；首先数值化固定外部逆和 collar 系数预算，再检验严格裕量。
3. 对阈值通量经超自旋选择后的有限允许重数映射寻找动力学消失恒等式、非零下界或真实核心匹配计算。仅靠超荷代数不能决定该映射。
4. 后续增长能窗与阈值分割采用端点计数 18 和新的完整子谱带预算，同时保留连续谱、母态点谱及全部非对易耦合。
