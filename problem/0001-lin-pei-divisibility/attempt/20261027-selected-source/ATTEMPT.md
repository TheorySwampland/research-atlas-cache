# Lin–Pei: selected-source continuation

**目标。** 对每个整数 \(n\ge1\) 和中心荷 \(24n\) 的 strongly rational holomorphic complex VOA，证明或否定 \(12\mid n\dim V_n\)。不增加 unitarity 假设。

**路线。** 接续源 unit 中断的第 46 批：以保留原始源的有限局部余核为框架，计算实际中性 Casimir 返回，保留完整电流融合、圈端点和 Kummer 边界接触数据。

**状态。** 本尝试第三批完成，更新于 2026-10-27 UTC。原题未解决；没有得到满足完整题面的反例。

**一句话结论。** 完整权重二 Casimir 的直接真空通道已有可实现的整性增益，全部两步返回已归结为两个显式实际标量，并建立保留原始系数的圈端点与边界接触证书；完整物理源的整性仍待证明。

## Entry

- [Integrated result](output/result.md)：三批结果、相互接口与精确剩余问题。
- [Casimir vacuum arithmetic](work/casimir-vacuum-arithmetic.md)：完整权重二态、真空分母消去、允许的辅助素数同余类与实际返回障碍。
- [Current fusion return](work/current-fusion-return.md)：非交换电流的完整融合、Killing 收缩与全部两步返回的两个显式标量。
- [Coupled circle endpoint](work/coupled-circle-endpoint.md)：完整 OPE 尾部的整圈见证、有限端点编译与对称准初级源的原始融合端点。
- [Contact-preserving certificate](work/contact-preserving-certificate.md)：固定边界接触、整 syzygy 歧义与不除关系系数的有限证书。
- [Kummer branch certificate](work/kummer-branch-certificate.md)：实际下层源的有限消极点公式、分支单位与整 syzygy 证书。
- [Integral translation source](work/integral-translation-source.md)：整除平移、完整 OPE 尾部、current 与 primary 的普通 \(C_2\) 见证。
- [Contracted neutral return](work/contracted-neutral-return.md)：完整相邻对偶收缩的有限中性态重建，以及保留源内消去的 Smith 分子。
- [Selected-source localization](work/selected-source-localization.md)：全阶形式解、局部 annihilator、精确 conductor、有限 jet 与分歧扩张。
- [Primary-column generation](work/primary-column-generation.md)：完整 Virasoro 约化 \(C_2\) 源由 coupled primary-pair 列生成的证明。
- [Charged-return lattice](work/charged-return-lattice.md)：固定原始源格点时，中间格点分母成本的精确最小值。
- [Certificate protocol](work/certificate-protocol.md)：可验证的正证书、有限 jet 否定证书及局部根否定证书。
- [Source review](input/source-review.md)：源快照与 19 份中断笔记的处置。

## Provenance

用户于 2026-10-27 指定 `ACACIA0047/research-cache` 为写入目标。源是 [lin-pei-divisibility-2](https://github.com/ACACIA0047/lin-pei-divisibility/tree/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2)，固定到提交 `adaae4f7dae63e75d0921576afbdae399a83a47b`。完整读取源 `ENTRY.md`、输入说明、题面及中断交接；第 45 批结论按其原假设采用，第 46 批的 19 份笔记由本尝试按接口整合。源仓库没有写入。

目标遵循本仓库 [Problem Attempt](../../../../workflow/problem-attempt.md) 的单一尝试边界；这里只修改本目录，`problem.md` 保持只读。新证明与继承结果在记录中分别标明。源文件中旧会话的运行状态和额度安排不作为本次任务的状态。

## Verification

验证使用 Python 标准库的精确有理数／整数运算，无第三方依赖。在本目录执行：

```bash
uv run --no-project python script/check-certificate.py input/certificate.json --self-check --output output/certificate-check.json
uv run --no-project python script/check-source-identity.py --output output/source-identity-check.json
uv run --no-project python script/check-contact-circle-casimir.py --output output/contact-circle-casimir-check.json
```

第一批的 42 份有效证书通过，4 份故意构造的无效证书被拒绝；[记录](output/certificate-check.json) 保留每份证书的类型和结论。第二批的 [新记录](output/source-identity-check.json) 包含 6 组 Kummer 参数、117 个整 current PBW 见证、459 次中性重建系数比较，以及两个实际 Virasoro 源的 Smith 矩阵；并拒绝错误分子、错误符号和删除 regular OPE 尾部的变体。Kummer 与重建数值输入是代数接口检验，不声称具有 VOA 实现；current 检验在整负 loop \(\mathfrak{sl}_2\) 的 PBW 代数内进行。没有进行 VOA 家族整除性扫描。

第三批的 [记录](output/contact-circle-casimir-check.json) 通过 96 个 literal 圈见证、45 行整端点逆矩阵、6 个保留接触与原始 clearing 的 Kummer 证书、5 组精确循环代数根矩，以及 1,360 次完整真空标量的整性等价检查。另以实际 tensor-loop \(\mathfrak{sl}_2\) 模作用检查 6 组非交换电流融合，覆盖 level \(1,2,3\) 与循环长度 \(5,7\)，保留 Killing 项和原始配对分母。所有计算使用精确整数／有理数；合成维数输入不声称是 holomorphic VOA 的特征标。

## Next step

先从完整 \(F_h-X_h\) 编译中提取权重二两步返回的两个实际系数矩，将它们与本批算出的 \(\mathcal A,\mathcal B\) 合并后再估值；同时保留 \(d\le24h-\kappa\) 的更高中性态及混合返回。直接真空通道的同余增益不控制全部非真空中间态，而要求整个 Casimir 态整性在部分情形已包含待证整除因子，不能作为自动引理。

将新的 literal 圈见证放入保留原始配对、source、contact、torsion 与修正项的实际有限关系矩阵。若消极点只在商中成立，必须先由原构造确定边界接触 \(\beta\)，再用本批的块矩阵证书；没有给定接触时保留 \(Q[x^K]\) 歧义，不选择有利代表。有限物理权重截断和原始 \(c^2\) 保持。仍须将 primitive vacuum return 与完整 physical-square、secondary、exterior 比较接合。
