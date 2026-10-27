# BFSS threshold and core continuation

**目标：** 判定 [第 69 题](../../problem.md) 的断言：每个固定 \(N\ge3\) 的未形变、去质心、规范单态 BFSS Hamiltonian 是否都有无界正点谱。

**路线：** 从原单元第 108 批接续，以实际二体通道的临界尾、紧致核心的谱系数、精确规范投影以及辐射响应的定量障碍推进。

**状态：** 本次自然研究批次已完成；原问题仍未解决，未建立任何新秩的正能本征值。新增推导依赖的既有物理估计均逐项列明，尚未经过单独的独立复核。

**一句话结论：** 将临界通道未知量压缩为可提取的有限维通量，将核心 \(L^{-11}\) 谱尺度提升为带精确系数的渐近式，改进完整 SU(2) 正点谱重数计数，并证明现有辐射分量的目标在原参数下不可满足。

## Source

只读接续源：[`ACACIA0047/bfss-matrix-model`](https://github.com/ACACIA0047/bfss-matrix-model/tree/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states)，提交 `104716666422a5bb310d009b335baf713fea58a5`，其最新 [batch 108](https://github.com/ACACIA0047/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/output/batch-108.md) 明确记录原命题未解。

本轮按继续推进的指令在本目录开展接续研究。题面、注册表、其它尝试和源仓库均未修改。[来源记录](input/source.json) 固定输入版本和文件 blob SHA。

原单元 `input/README.md` 授权直接采用两篇固定版本的基线论文；它们与原单元后续研究笔记采用不同的证据层级。本次的通道、核心和 BFSS 计数推论均明确列出所用的后续研究假设。独立的加权 Newton 核引理、规范投影捕获估计及自由辐射下界附完整证明。

## Result

| 新结果 | 具体结论 | 对原问题的边界 |
| --- | --- | --- |
| [实际临界通道](work/threshold-aperture.md) | 固定实际有限正能通道后，\(v=\frac{2Q}{7\lvert S^8\rvert}r^{-7}+\mathcal R\)，\(\langle C\rangle^3\mathcal R\in L^2\)；给出 \(R^{-1/2}\) 通量误差和临界对数系数 | 未计算 \(Q\) 的值，未重构完整母态 |
| [核心精确系数](work/core-incidence.md) | \(L^{11}\lambda_d(L)=\frac{11}{2}\Vert\mathsf A\Vert^2+O_\delta(L^{-\delta})\)，\(0<\delta<1/2\)；在获准采用的唯一基态结论下 \(d=1\) | \(\mathsf A\) 是否非零仍未知；Dirichlet 核心本征值不等于全空间正本征值 |
| [规范投影与计数](work/symmetry-route.md) | 任意固定秩的九个伴随坐标有捕获迹界 \(C_N\dim F(RK)^{8(N^2-1)}\)；结合既有 SU(2) 矩估计，\(N_2^+(M)\le C_\eta(1+M)^{36+\eta}\) | 未给出高秩矩估计，也未证明高秩存在正本征值 |
| [辐射响应下界](work/radiation-response-floor.md) | 原参数与原系数空间中，某单位输入满足 \(\Vert B_zW_{\rm C}Ta\Vert^2\ge\frac{2\sqrt2}{5}\kappa_*>\frac{9}{16}\kappa_*>\kappa_*/2\) | 否定的是单独辐射分量的既定目标；完整物理比较项仍可能发生相干抵消 |

详细推导入口和依赖关系见 [本批报告](output/batch-001.md)。其中 \(Q\) 是九维外部分离坐标中的源总量，\(\mathsf A\) 是 SU(2) 基态的 \(r^{-9}\) 尾幅，两者不是同一个量。

## Verification

本批以解析推导为主。对新增式子的定义域、完整物理源、规范投影、Weyl 交叉项、临界权重和零幅情形作了针对性检查。未重新审计不变的源仓库证明，也未进行 BFSS 数值对角化。

自由辐射下界的窄能壳、误差指数与严格常数有 [精确有理数脚本](script/check-radiation-floor.py) 和 [运行结果](output/radiation-floor-certificate.json)。运行命令：

```bash
UV_CACHE_DIR=/tmp/bfss-0069-uv-cache uv run --offline python script/check-radiation-floor.py
```

## Next step

1. 为实际临界通量 \(Q\) 建立非零下界或结构性消失定理。现已具备不取未知场导数的有限壳通量及其误差预算；仅有准模还不够。
2. 将核心渐近式的余项常数显式化，再研究 \(L^{11}\lambda_1(L)\) 的解析下界或认证包围，以评估实际尾幅 \(\mathsf A\)。有限多个半径上很小的值不能证明幅度为零。
3. 修订原辐射比较的定量方案。保持原几何与参数时，不能同时要求辐射分量低于 \(\kappa_*/2\)，又把其完整比较项当作 \(o(\sqrt{\kappa_*})\) 的误差。
4. 将改进后的完整子谱计数用于增长能窗及阈值分割；继续保留连续子谱、母态实际点谱和所有非对易耦合余项。
