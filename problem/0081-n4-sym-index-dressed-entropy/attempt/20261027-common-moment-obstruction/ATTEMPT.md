# Attempt

- **目标：** 判定第 81 题原始带符号 SU(N) 超共形指数的局部系数窗口熵是否在整个指定区域等于 dressed 黑洞熵。
- **路线：** 以原始 signed 系数及标量高斯范数的下界为主线；用原电荷格上的有限插值分离不同物理 fugacity 的贡献，再研究同一 fugacity 内的完整带符号合并与原轮廓余项。
- **状态：** 第十一批解析推导完成。得到系数插值与精确范数下界证书机制；尚未建立物理指数所需的完整鞍点展开或实际目标下界。原题仍未解决。
- **一句话结论：** 对具有受控余项的可分离有限贡献族，邻近原始电荷的多项式组合可提取单支幅度，避免秩依赖的相位抵消破坏窗口下界；该组合恰是原 SU 指数的 Laurent 插入，并直接控制局域化 signed 范数。

## Entry

开始日期：2026-10-27。本批日期：2026-10-28。只写当前尝试目录；[problem.md](../../problem.md) 只读。源仓库 `ACACIA0047/n4-sym-superconformal-index` 只读，来源固定于 `fa83ee2114784bf15feb4deebdc192b9a7d71d37`。本批开始读取的目标 main 为 `2d2bfc3e3546dbc78fc9fd1231966ae08b6742a0`；上一批本尝试提交为 `a2f203614234f41de18f68e4e5f0a2616430b7ef`。发布时保留并行提交。

优先阅读 [第十一批报告](output/eleventh-continuation.md)、[系数分离定理](work/charge-stencil-noncancellation.md)、[原始指数与范数下界](work/coefficient-detector-lower-bound.md) 和 [来源及研究决策](work/charge-stencil-source.md)。

## Current result

对不同的原始四维乘子向量 \(\zeta_j\)，构造总次数至多 \(J-1\) 的多项式 \(Q_r\)，满足 \(Q_r(\zeta_j)=\delta_{rj}\)。若实际完整系数在邻近电荷上具有
\[
 c_N(a_N+k)=\sum_{j=1}^J A_{j,N}\zeta_j^k+R_N(k),
\]
则精确有限秩代数给出
\[
 \max_k|c_N(a_N+k)|\ge
 |A_{r,N}|/\|Q_r\|_1-\max_k|R_N(k)|.
\]
固定个数、统一分离的贡献只需相对于最大幅度为 o(1) 的余项，不需要单支严格占优，也不需要对余弦相位施加数论假设。合适的近邻电荷可以随秩改变，所有整数秩仍由原题窗口覆盖。增长或碰撞的贡献族需要额外核对明确的插值代价与余项关系；未自动推广低阶鞍点近似。

该组合是原始指数的精确 Laurent 插入
\[
 \mathfrak D_{N,a}[Q]=[X^a]Q(X^{-1})\mathcal I_N(X).
\]
完整保留 \(q=x_1x_2x_3/p\)、原 SU 因子及每个系数内部的抵消。加权 Cauchy--Schwarz 给出实际标量高斯范数的有限秩**下界**，并将任何已证明的、具有次二次插入代价的 signed 插入下界传给第九批所需的中央下压力。这不是从规范总变差推导下界。

另有有限 Hermite 版本处理实际出现的多项式电荷 jet。相同 fugacity 的各项必须先合并；若完整合并消失，插值不能恢复其中任意一项。不同 Bethe 标签或不同化学势对数分支不等于不同原始四维乘子。

## Scope

上述代数、插入与范数不等式均有解析证明，但**物理应用的前提未被证明**：本批没有建立原始指数的完整局部系数展开，没有给出目标指数幅度的 contributing cluster，也没有控制其补轮廓。

若今后在 \(\alpha_A=(A,3,3,0)\)、\(A\ge4\) 上证明插入系数下率 \(\pi\sqrt{15}/2\)，本批即给出任意固定正高斯强度下的所需下压力 \(\pi\sqrt{15}/10\)。第九批的上切线条件仍是独立输入，不能用比较几何代替物理压力。

因此本批移除的是受控有限族的**不同物理相位之间**的干涉障碍，而不是已完成原模型的非抵消证明。同一 fugacity 内的合并、原轮廓 incidence、完整余项以及最终上界仍须推进。

## Research record

本批未细化局部数值上界，未新增数值优化、采样算例或旧证书复跑。一般插值与 Hermite 方法是既有数学，来源记录已明确；这里给出原四电荷格、原窗口次序及高斯范数所需的具体解析转移。内部检查仅限新增推导的归一化、误差条件和适用范围，未声称形式化验证或外部独立复核。

## History

[第十批](output/tenth-continuation.md) 的完整乘积无极点域、一致总变差压力与向量零点穿越工具保留。其下极限仍是总变差下率，不是 signed 下率；第八批的解析核凸纤维定理也未自动延伸到跨零点域。

[第九批](output/ninth-continuation.md) 的原系数充分判据、固定强度标量高斯局域化与几何暴露保留，是当前下界路线的最终转移目标。[第八批](output/eighth-continuation.md) 及 [累计报告](output/report.md)、[第三批](output/signed-continuation.md)、[第四批](output/fourth-continuation.md)、[第五批](output/fifth-continuation.md)、[第六批](output/sixth-continuation.md)、[第七批](output/seventh-continuation.md) 均保留原证明及适用域。

## Continuation

下一项实质任务是找出并控制原始系数积分中的非零、完整合并的 same-fugacity cluster，连同插入一致的余项与原轮廓贡献。若得到可分离有限族，本批定理会自动处理其跨族秩依赖相位干涉。不能把孤立形式鞍点、规范总变差下率或不同标签的未合并项当作已经满足这些物理输入。原始全区域熵等式仍未证明或反驳。
