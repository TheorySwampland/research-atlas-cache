# Lin–Pei: selected-source continuation

**目标。** 对每个整数 \(n\ge1\) 和中心荷 \(24n\) 的 strongly rational holomorphic complex VOA，证明或否定 \(12\mid n\dim V_n\)。不增加 unitarity 假设。

**路线。** 接续源 unit 中断的第 46 批：把完整原始源的整性问题改写为有限局部余核中的指定元素问题；同时建立 primary-pair 源的完整域上生成式，以及有限荷场中间格点的精确优化。

**状态。** 本尝试第一批完成。原题未解决；没有得到满足完整题面的反例。

**一句话结论。** 已把有限统一载体上的整体单位子式充分条件强化为指定完整源的充要判据，并补足两个实际 VOA 接口；普适的原归一化整性仍待证明。

## Entry

- [Integrated result](output/result.md)：三个新结果、相互接口与精确剩余问题。
- [Selected-source localization](work/selected-source-localization.md)：全阶形式解、局部 annihilator、精确 conductor、有限 jet 与分歧扩张。
- [Primary-column generation](work/primary-column-generation.md)：完整 Virasoro 约化 \(C_2\) 源由 coupled primary-pair 列生成的证明。
- [Charged-return lattice](work/charged-return-lattice.md)：固定原始源格点时，中间格点分母成本的精确最小值。
- [Certificate protocol](work/certificate-protocol.md)：可验证的正证书、有限 jet 否定证书及局部根否定证书。
- [Source review](input/source-review.md)：源快照与 19 份中断笔记的处置。

## Provenance

Owner 于 2026-10-27 指定 `ACACIA0047/research-cache` 为写入目标。源是 [lin-pei-divisibility-2](https://github.com/ACACIA0047/lin-pei-divisibility/tree/adaae4f7dae63e75d0921576afbdae399a83a47b/research/lin-pei-divisibility-2)，固定到提交 `adaae4f7dae63e75d0921576afbdae399a83a47b`。完整读取源 `ENTRY.md`、输入说明、题面及中断交接；第 45 批结论按其原假设采用，第 46 批的 19 份笔记由本批按接口整合。源仓库没有写入。

目标遵循本仓库 [Problem Attempt](../../../../workflow/problem-attempt.md) 的单一尝试边界；这里只修改本目录，`problem.md` 保持只读。新证明与继承结果在记录中分别标明。源文件中旧会话的运行状态和额度安排不作为本次任务的状态。

## Verification

验证使用 Python 标准库的精确有理数运算，无第三方依赖。在本目录执行：

```bash
uv run --no-project python script/check-certificate.py input/certificate.json --self-check --output output/certificate-check.json
```

本批结果为 42 份有效证书通过，4 份故意构造的无效证书被拒绝。证书验证的是有限代数命题，不是对 VOA 家族的整除性抽查，也不声称例子具有 VOA 实现。[完整记录](output/certificate-check.json) 保留了每份证书的类型和结论。

## Next step

先使用完整 primary-pair 列和 literal Virasoro witness，为一个真正保留原始配对、source、contact、torsion 与修正项的有限参数载体建立矩阵 \(C(t)\) 和指定源 \(h(t)\)。再求 \(\operatorname{Ann}[h]\)，或直接构造 \(Cu=g\pi^a h\)、\(g(0)\in R^\times\) 的全阶证书。有限物理权重截断、原始两次对偶归一化以及不同源记录都必须保持。

若无法直接构造关系，先计算有限两步荷场返回矩阵，以区分中间格点选择造成的分母与原返回本身的分母。仍须将 primitive vacuum return 与完整 physical-square、secondary、exterior 比较接合；本批没有完成这一步。
