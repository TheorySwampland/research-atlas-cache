# Lin–Pei: selected-source continuation

**目标。** 对每个整数 \(n\ge1\) 和中心荷 \(24n\) 的 strongly rational holomorphic complex VOA，证明或否定 \(12\mid n\dim V_n\)。不增加 unitarity 假设。

**路线。** 接续源 unit 中断的第 46 批：保留完整源与原始清分母，推进完整编译的有限差分正规形、权重三返回的外幂成本、闭式电流根矩与实际物理平方中的 native 圈放置。

**状态。** 本尝试第五批完成，更新于 2026-10-28（Asia/Shanghai）。原题未解决；没有得到满足完整题面的反例。

**一句话结论。** 已消除完整编译的截断歧义并缩小实际载体，保留不可删去的对角真空修正；权重三末系数和原物理平方低输入块均已显式计算，得到有条件的五观测值判据及真实二进系数增益，完整源的普适整性仍待证明。

## Entry

- [Integrated result](output/result.md)：五批结果、相互接口与精确剩余问题。
- [Complete compiler normal form](work/complete-compiler-normal-form.md)：完整截断差的局部性证书、实际连续差分正规形、最高真空行及更小物理窗口。
- [Weight-three top return](work/odd-primary-top-return.md)：完整非交换范数、原始逆 Gram 三阶子式成本、带因子六的五观测值判据。
- [Closed three-current root moments](work/three-current-root-moments.md)：闭式模迹生成核、完整根矩卷积、额外二进因子及 current-content 条件判据。
- [Native physical-square placement](work/native-low-casimir-placement.md)：原 higher-Zhu slot 的整 Ward 证书、含真空行的真实低输入块、反射迹与原始记录。
- [Actual weight-two moments](work/actual-weight-two-moments.md)：完整 \(F_h-X_h\) 的三个实际系数矩、零级返回与同一有限窗口内的编译依赖。
- [First odd neutral source](work/neutral-odd-source.md)：真实权重三奇 primary、完整导数电流项与六观测值返回编译。
- [Three-current reconstruction](work/current-three-point-reconstruction.md)：完整非交换三电流迹、原始轨道因子与权重三真空通道的条件整性。
- [Neutral return interpolation](work/neutral-return-interpolation.md)：任意实际同质中性态的整系数返回插值，保留零高度与物理截断。
- [Actual native-circle contact](work/native-circle-contact.md)：完整 Kummer 源的零接触、九圈 native 见证及实际耦合 annular 修复。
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
uv run --no-project python script/check-actual-moments.py --output output/actual-moments-check.json
uv run --no-project python script/check-neutral-odd-source.py --output output/neutral-odd-check.json
uv run --no-project python script/check-native-circle-contact.py --output output/native-circle-contact-check.json
uv run --no-project python script/check-neutral-return.py --output output/neutral-return-check.json
uv run --no-project python script/check-complete-compiler.py --output output/complete-compiler-check.json
uv run --no-project python script/check-odd-primary-top.py --output output/odd-primary-top-check.json
uv run --no-project python script/check-three-current-moments.py --output output/three-current-moments-check.json
uv run --no-project python script/check-native-low-casimir.py --output output/native-low-casimir-check.json
```

第一批的 42 份有效证书通过，4 份故意构造的无效证书被拒绝；[记录](output/certificate-check.json) 保留每份证书的类型和结论。第二批的 [新记录](output/source-identity-check.json) 包含 6 组 Kummer 参数、117 个整 current PBW 见证、459 次中性重建系数比较，以及两个实际 Virasoro 源的 Smith 矩阵；并拒绝错误分子、错误符号和删除 regular OPE 尾部的变体。Kummer 与重建数值输入是代数接口检验，不声称具有 VOA 实现；current 检验在整负 loop \(\mathfrak{sl}_2\) 的 PBW 代数内进行。没有进行 VOA 家族整除性扫描。

第三批的 [记录](output/contact-circle-casimir-check.json) 通过 96 个 literal 圈见证、45 行整端点逆矩阵、6 个保留接触与原始 clearing 的 Kummer 证书、5 组精确循环代数根矩，以及 1,360 次完整真空标量的整性等价检查。另以实际 tensor-loop \(\mathfrak{sl}_2\) 模作用检查 6 组非交换电流融合，覆盖 level \(1,2,3\) 与循环长度 \(5,7\)，保留 Killing 项和原始配对分母。所有计算使用精确整数／有理数；合成维数输入不声称是 holomorphic VOA 的特征标。

第四批的实际系数记录比较了两种合法完整编译，均保持原 \(22h+1\) 模窗口与 \(24h-\kappa\) 中性权重截断。另通过 97 个奇 Casimir 检查、40 个完整 native 圈多项式恒等式、96 组实际 Virasoro 自返回与 300 组混合返回，以及 250 次独立仿射 \(\mathfrak{sl}_2\) PBW 模迹比较。三电流的矩阵／交替张量收缩与原始配对赋值界也均通过。各条证明和可复现 JSON 记录分别链接在结果文件中。

第五批的四个新脚本全部通过：204 个编译一步恒等式；完整小参数源的 4,740 个非零原始行、43,944 个局部性商系数、11,090 个正规形系数及独立奇异插入重建；5 组根范数与 4 组直接非交换顶模作用；21 次旧模迹／新生成核比较、212 个精确 Fourier 矩、12 组原始轨道矩；以及 4,239 个 native 核、完整低输入系数和反射矩阵检查。新证书覆盖原始奇异尾部和保留的 33 个对角真空行，未把代数输入当作 holomorphic VOA 实现。

## Next step

接下来直接估值完整有限差分正规形及其对角真空修正，不再用孤立低权重系数代替完整源。新的统一模窗口为 \(21h-\varepsilon_3-1\)，中性截断为 \(23h-\varepsilon_3-\kappa-2\)。这缩小了所需实际数据，但并未证明其 canonical 配对成本普遍足够。

权重二／三返回的最后一个系数已有完整公式；五观测值判据须保留原始外幂成本条件，剩余低观测值可在权重至多四的 Virasoro-current 代数中继续精确计算。普通物理 \(U_h\) 上的反射迹与 twisted seed-vacuum 观测仍须区分。

native Ward 修正已放入原物理平方 slot，完整加权圈组合的 first row 为零，secondary row 保留；单个圈列的实际记录、反射交换子及偶数 \(h\) 的未除二余项不能删除。还需控制其余低／高与高／高输入块，以及完整 positive、secondary、exterior 比较。原始 magnetic 清分母 \(c\) 与 seed／current 配对成本没有自动等同。
