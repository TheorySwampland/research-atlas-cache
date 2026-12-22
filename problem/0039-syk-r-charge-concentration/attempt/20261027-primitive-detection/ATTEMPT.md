# Primitive detection

- **目标：** 判定[完整 RC 命题](../../problem.md)，保留所有奇数 $q\ge3$、所有 $N\ge q$ 和完整复系数空间的量词。
- **路线：** 接续四系数 primitive 检测及投影幂行列式；优先一般论证，保留实际系数和商空间约束。
- **状态：** 第十一批（中断后接续），2026-10-28。完整 RC 尚未证明或反驳，未新增完整 RC 参数范围。
- **一句话结论：** 利用负 Fock 项必含偶数模式的支撑结构，证明更强的乘法伴随范数估计，将稳定提升算子的正实性范围由渐近 $29n/28$ 推进到 $2n-2n^{3/4}+O(1)$，其中 $n=p-1$；有限变量中的候选核仍须通过 rectangle 允许性检验。

## Result

当前[成果入口](output/RESULT.md)和[第十一批完整证明](work/parity-sensitive-accretivity.md)。前十批完整成果以原始字节保存在 [RESULT-10.md](output/RESULT-10.md)，其中全部证明链接仍有效；没有删除旧证明文件。

第十一批的实质增量是振子支撑范数引理、显式有理损失界、接近 $2n$ 的统一正实性次数范围，以及该范围内的中心化评价缺陷和最高权检测空间。稳定提升可逆不等于有限变量映射单射；尤其 $d=n+1$ 的单条候选核线仍未排除。

## Continuation

最新[续研入口](work/continuation-11.md)优先处理候选线的精确标量 $\gamma_n$，并保留实际碰撞二阶法向与 pencil 商空间目标。此前的[完整续研记录](work/continuation.md)仍保留。

## Provenance

只读源单元固定于 `TheorySwampland/syk-r-concentration` 的 `6a5d7c246b392972ddbc4c51fea1fe70cc464d35`，路径 `research/syk-r-charge-concentration-2`；本次读取远端 main 时仍为该提交。目标仓库前十批以 `f0a605ed864c90ad3f231cf00d12be5004b3ee4d` 为已发布基线，继续时读到的 main 为 `520d11a71d31f4ead628c40173cb1fea976e5cc1`。

本批只修改当前 attempt。旧的 top-injection 等条件仍按[来源清单](source.md)和前十批成果保留，不因本批而消失。上一轮中断后只恢复到进度摘要，未恢复四份未提交草稿的证明文本；这些摘要不作为本批证明输入，也不声称已经发布它们。

## Check

[五项符号代数检查](check/parity_accretivity.py)及其[结果](check/parity_accretivity.json)只核验新公式的代数化简，不构成形式化证明。为探索候选标量做过小参数的精确对称函数运算，脚本和限制见 [candidate_probe.py](check/candidate_probe.py)及[记录](check/candidate-probe.md)；它不参与一般性证明，也不是物理外代数实例的数值秩证书。未重跑未改变的旧检查。
