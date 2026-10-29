# Actual Pfaffian eta compound

- **目标：** 对所有奇数 $q\ge11$，证明 $N=3q+3$ 的 $H_C^{q+1}=0$；最终保留原始全奇数 $q$、全 $N$ 的 generic RC 命题。
- **路线：** 实际 Gaussian/Pfaffian 复形、同一 ternary net 的二阶 compound、完整 coefficient-span incidence，以及保留全部 primitive corrections 的微分转移。
- **状态：** 本批完成，2026-10-28。完整二阶单射、第一壁和完整 RC 均未解决；未新增完整 RC 参数范围。
- **一句话结论：** 统一排除 conic common-Pfaffian 分支的 first-interior 通道，并对奇数 $q\ge171$ 排除 invariant 与 $V_{(2)}$ 两类之和上的全部系数秩；另证明完整微分的条件桥接和高阶 primitive 的 binomial 检测界。

## Results

[成果与范围](output/RESULT.md)列出四项完整推导及确切剩余。重点证明：

1. [实际 conic 分支与 Krylov 排除](work/rank-two-geometry.md)：奇数 $q\ge9$，同一 generic net 对 conic 上所有点同时成立，覆盖真正剩余的 rank-two common-vector 源。
2. [径向检测与全系数秩 incidence](work/body-and-incidence.md)：奇数 $q\ge171$，在两个完整低体型之和上获得实际 $\eta$-cohomology 的二阶 compound 单射，允许两类混合。
3. [完整 corrected differential 的桥接](work/transfer-and-filtration.md)：全部所需实际 compounds 同时单射足以推出第一壁；只闭合二阶后保留精确 Schur 剩余。另证明 literal 二阶 raw cycles 注入完整 Pfaffian 家族的第一壁 cohomology。
4. [高阶 primitive 的 binomial 界](work/binomial-primitive-detector.md)：将损失 $(2r+1)^s$ 改为 $\binom{2r+s}{s}$；第三 compound 的四形式 primitive 对奇数 $q\ge19$ 被统一排除，并给出显式增长宽度范围。

没有把这些局部单射、条件桥接或特殊族障碍写成完整 RC 证明。没有进行有限 $(q,N)$ 外代数验秩。

## Sources and continuation

[来源与准确范围核查](source-audit.md)保留指定四份证明、历史总结、当前交接和关键原始证明的固定提交链接。[交接](work/HANDOFF.md)给出下一批应处理的真实剩余。

本次只写当前尝试目录。参考仓库固定于 `41e72e3ce8b1713e56ea117ba3e3da4ea839ecea`；工作仓库开始读取的 main 为 `00a653727ca9a942994dd60e4f560813fb56fb67`。提交以提交时最新 main 为父节点，并仅加入本目录。
