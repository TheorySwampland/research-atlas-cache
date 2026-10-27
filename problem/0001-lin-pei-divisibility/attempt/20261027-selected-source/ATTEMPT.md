# Lin–Pei: selected-source continuation

**目标。** 对每个整数 \(n\ge1\) 和中心荷 \(24n\) 的 strongly rational holomorphic complex VOA，证明或否定 \(12\mid n\dim V_n\)。不增加 unitarity 假设。

**路线。** 接续源 unit 中断的第 46 批：把完整原始源的整性问题改写为有限局部余核中的指定元素问题，再推进实际 Kummer 分支、普通整 \(C_2\) 关系和完整对偶收缩的中性态重建。

**状态。** 本尝试第二批完成。原题未解决；没有得到满足完整题面的反例。

**一句话结论。** 实际分数幂源已有保留分支的有限证书编译，真空 deck 的对偶收缩可由有限中性态重建，并得到无需阶乘分母的普通 \(C_2\) 见证；完整物理源的原归一化整性仍待证明。

## Entry

- [Integrated result](output/result.md)：两批结果、相互接口与精确剩余问题。
- [Kummer branch certificate](work/kummer-branch-certificate.md)：实际下层源的有限消极点公式、分支单位与整 syzygy 证书。
- [Integral translation source](work/integral-translation-source.md)：整除平移、完整 OPE 尾部、current 与 primary 的普通 \(C_2\) 见证。
- [Contracted neutral return](work/contracted-neutral-return.md)：完整相邻对偶收缩的有限中性态重建，以及保留源内消去的 Smith 分子。
- [Selected-source localization](work/selected-source-localization.md)：全阶形式解、局部 annihilator、精确 conductor、有限 jet 与分歧扩张。
- [Primary-column generation](work/primary-column-generation.md)：完整 Virasoro 约化 \(C_2\) 源由 coupled primary-pair 列生成的证明。
- [Charged-return lattice](work/charged-return-lattice.md)：固定原始源格点时，中间格点分母成本的精确最小值。
- [Certificate protocol](work/certificate-protocol.md)：可验证的正证书、有限 jet 否定证书及局部根否定证书。
- [Source review](input/source-review.md)：源快照与 19 份中断笔记的处置。

## Provenance

Owner 于 2026-10-27 指定 `ACACIA0047/research-cache` 为写入目标。源是 [lin-pei-divisibility-2](https://github.com/ACACIA0047/lin-pei-divisibility/tree/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2)，固定到提交 `adaae4f7dae63e75d0921576afbdae399a83a47b`。完整读取源 `ENTRY.md`、输入说明、题面及中断交接；第 45 批结论按其原假设采用，第 46 批的 19 份笔记由本批按接口整合。源仓库没有写入。

目标遵循本仓库 [Problem Attempt](../../../../workflow/problem-attempt.md) 的单一尝试边界；这里只修改本目录，`problem.md` 保持只读。新证明与继承结果在记录中分别标明。源文件中旧会话的运行状态和额度安排不作为本次任务的状态。

## Verification

验证使用 Python 标准库的精确有理数／整数运算，无第三方依赖。在本目录执行：

```bash
uv run --no-project python script/check-certificate.py input/certificate.json --self-check --output output/certificate-check.json
uv run --no-project python script/check-source-identity.py --output output/source-identity-check.json
```

第一批的 42 份有效证书通过，4 份故意构造的无效证书被拒绝；[记录](output/certificate-check.json) 保留每份证书的类型和结论。第二批的 [新记录](output/source-identity-check.json) 包含 6 组 Kummer 参数、117 个整 current PBW 见证、459 次中性重建系数比较，以及两个实际 Virasoro 源的 Smith 矩阵；并拒绝错误分子、错误符号和删除 regular OPE 尾部的变体。Kummer 与重建数值输入是代数接口检验，不声称具有 VOA 实现；current 检验在整负 loop \(\mathfrak{sl}_2\) 的 PBW 代数内进行。没有进行 VOA 家族整除性扫描。

## Next step

优先分析真空 deck 上 \(d\le24h-\kappa\) 的中性 Casimir 迹／配对分子，寻找原归一化下的整性或完整源内消去。重建已不再要求独立的荷二中间格点估计，但没有证明这些中性分子的普适赋值界。

同时将新的 literal \(C_2\) 见证与完整 primary-pair 列放入真正保留原始配对、source、contact、torsion 与修正项的有限关系矩阵；使用 Kummer 分支上的 \((\pi^bDC)U=g\pi^aV\)、\(g(0,1)\in R^\times\) 检验实际完整源。有限物理权重截断和原始两次对偶归一化保持。仍须将 primitive vacuum return 与完整 physical-square、secondary、exterior 比较接合；本批没有完成这一步。
