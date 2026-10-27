# CY₃ Hodge 上界：K3 端点、纤维预算与三次权障碍

目标：判定 [本题](../../problem.md) 的无条件统一 Hodge 和上界，即对全部光滑连通复射影三维簇，若 $K_X\simeq\mathcal O_X$ 且 $H^1(\mathcal O_X)=H^2(\mathcal O_X)=0$，是否存在与 $X$ 无关的 $B$ 使 $h^{1,1}(X)+h^{2,1}(X)\le B$。

路线：接续源单元的共同极化 K3 退化链与加权最小选择子截面环；从混合端点缺口推进到高秩锥曲线端点的完整判别式约束，并推进权 $-3$ 的实际障碍。

状态：已完成五个连续批次，最近接续日期为 2026-10-28（Asia/Shanghai）；原题未解决。第五批统一共同 pencil 的双非平凡、混合、双平凡底作用，控制水平出现项，并允许全部竖直例外边界收缩。加权方向新增三次迹张量障碍、固定中心精确计数和 Jacobian 不可积分证书。整链 Hodge 与加权推论明确依赖源单元的既有引理，沿用其待独立数学复核状态。

一句话结论：在源 K3 退化链框架内，共同 genus-one pencil 且边界例外曲线均竖直时，三种底作用均得到统一质量、亏格和终端拓扑界；可积分三次类还必须满足 $\beta_\xi\circ L_\xi|_{\ker\rho}=0$，其非零局部迹固定中心数恰为 $1+\operatorname{rank}\beta_\xi$，尚未得到无条件全局上界。

## 来源

源仓库固定为 [ACACIA0047/calabi-yau-threefold](https://github.com/ACACIA0047/calabi-yau-threefold/tree/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds)，提交 8fd695b4692cba500887221f9a827c61d0c0cb93，读取日期 2026-10-27（Asia/Shanghai）。已完整读取源 ENTRY、题面及 input/README，并依当前 README、continuation 与相关证明接续。源单元的旧暂停记录被本次明确接续请求取代；源仓库本身保持只读。

本尝试遵守目标仓库的 [Problem Attempt](../../../../workflow/problem-attempt.md) 工作流，只提交本目录。目标题面保持原样；未改动其他题目或其他尝试。

首批结果已提交于 [a3169914c2e21453abf5452bfbb98326202daf6a](https://github.com/ACACIA0047/research-cache/commit/a3169914c2e21453abf5452bfbb98326202daf6a)，第二批为 [6f437932e504f209cc8c2f234bc4479b7534ce77](https://github.com/ACACIA0047/research-cache/commit/6f437932e504f209cc8c2f234bc4479b7534ce77)，第三批为 [b2f1ebb95d1fe242f5a76f2457fa8bc0c996a61c](https://github.com/ACACIA0047/research-cache/commit/b2f1ebb95d1fe242f5a76f2457fa8bc0c996a61c)。本次继续同一尝试，源提交保持不变。

第四批期间发现并行提交 [774b3dc177c691147aa91cbebe74a4fbbac6fd33](https://github.com/ACACIA0047/research-cache/commit/774b3dc177c691147aa91cbebe74a4fbbac6fd33)。本次合并完整保留其三篇证明与来源记录，并以新的分支权重补齐其留下的根出现质量，进一步加强终端拓扑；它的完整判别式预算与有限底作用结果继续保留。两组新增稿均归入第四批接续。

第四批合并接续已发布于 [f29d2ee8f4a7aa18ac0b557721f770eedd51437e](https://github.com/ACACIA0047/research-cache/commit/f29d2ee8f4a7aa18ac0b557721f770eedd51437e)。第五批继续保留这些历史证明，新增下列全部底作用预算、拓扑、竖直收缩推广及固定截面障碍四篇稿件；源提交不变。

## 结果入口

| 内容 | 增量 | 证明状态 |
| --- | --- | --- |
| [混合端点](work/mixed-endpoint.md) | 闭合点／曲面、曲线／曲面两种缺失配对；曲面基底的 Picard 数为一 | 表面定理直接证明；几何推论依源引理 |
| [共同底映射](work/higher-rank-conic.md) | 相同实际底映射；有限底映射且覆盖对合交换，均允许高 Picard 数 | 新几何约化；整链转移依源引理 |
| [有限覆盖群](work/finite-deck-group.md) | 对合生成任意有限群，阶数自动不超过 $16$；允许两个底映射有相同的非空收缩配置 | 商曲面与有限覆盖拓扑直接推导；整链转移依源引理 |
| [不同收缩配置](work/orbit-root-discriminant-budget.md) | 有限群下完整轨道根并集负定即可；同时控制出现项与完整判别式总拉回，包括被共同收缩的分量 | exceptional trace 修正与有效补项直接证明 |
| [判别式根拓扑](work/conic-discriminant-root-topology.md) | 在 K3 上控制归一化与收缩接触点，闭合不同收缩配置的终端 Betti 和整链 Hodge 推论 | 新曲线／商／双有理拓扑证明；整链转移依源引理 |
| [高秩数值障碍](work/base-term-diagnostic.md) | 固定 K3、固定测试类和单位出现项仍可有无界分配质量 | 完整反例；明确不实现为实际 CY 端点 |
| [完整判别式分配](work/full-discriminant-allocation.md) | 排除非零齐次分配方向；固定 K3、对合对与 trace 上界下，无界预算迫使共同 genus-one 边界纤维化 | 完整固定数据定理；不声称跨几何数据统一 |
| [共同 pencil 的 cap 纤维](work/common-pencil-cap-fiber.md) | 有限边界映射下，pencil 实际下降到终端 cap；一般曲面纤维对有界，退化 conic 至多 $16$ 个 | 保留两种底作用；未延拓到 CY 平滑 |
| [不可约 pencil 的竖直预算](work/irreducible-pencil-vertical-budget.md) | 双非平凡底作用、全部 K3 纤维不可约时，$M,G\le8$，终端 $\rho=11,b_3=0$；不要求对合群有限 | 新绝对预算与终端计算；整链推论依源引理 |
| [并行稿：可约 pencil 的节点拓扑](work/reducible-pencil-topology.md) | 节点提升与 Kodaira Euler 表给出每端节点数 $\le24$、$b_3\le48$ | 原稿完整保留；本次下述 scheme-fiber 论证加强至 $b_3=0$ |
| [并行稿：可约 pencil 的加权预算](work/reducible-pencil-weighted-budget.md) | 未修正的实际迹能量给出 $G\le8$、完整判别式拉回质量 $\le160$，并定位根系数问题 | 原稿完整保留；其根出现质量缺口由下述完整预算补齐 |
| [并行稿：pencil 底作用](work/pencil-base-dihedral-action.md) | 两非平凡底对合的生成群阶数至多 $48$；无限部分可留在纤维向 Jacobian 平移 | 不等同于整个 K3 deck 群有限；与本次预算相容 |
| [可约 pencil 的完整预算](work/reducible-pencil-vertical-budget.md) | 有限边界、双非平凡底作用下允许全部 Kodaira 纤维，$M\le272,\ G\le8$；以统一正权重和竖直修正保留整个纤维方向 | 数值恒等式直接证明；整链推论依源引理 |
| [可约 pencil 的终端拓扑](work/common-pencil-reducible-topology.md) | 上述有限边界情形仍有 $b_3(W_i)=0$；每个连通判别式的算术亏格为一，并控制后续收缩所需 Euler／接触点 | scheme fiber、有限商与 conic Euler 直接计算 |
| [竖直例外边界与半定轨道](work/vertical-exceptional-pencil.md) | 允许两边界映射非有限，只要例外曲线均竖直；$M\le416432,\ G\le12248$；有限负半定奇异轨道配置在双非平凡底作用下进入此分支 | signed trace 与拓扑结合；保留源指数／MMP 假设 |
| [全部底作用的共同 pencil 预算](work/common-pencil-all-actions-budget.md) | 有限边界下，令 $m$ 为平凡底作用数、$T_m=8+12256m$，则 $M\le34T_m,\ G\le(1+8mr)T_m$；保留实际底项并控制水平出现项 | 新修正等向类与非负位移能量恒等式；不要求群有限或 section |
| [全部底作用的终端拓扑](work/common-pencil-all-actions-topology.md) | 有限边界下 $\tfrac12\sum b_3(W_i)\le(68+32m)T_m$；另给竖直双有理收缩的判别式接触点接口 | 在 K3 上控制归一化亏格及缺陷；奇异终端转移依源引理 |
| [全部底作用与竖直边界收缩](work/common-pencil-vertical-contractions-all-actions.md) | 非有限边界只要例外曲线竖直，令 $L_m=12248+12256m$，同得 $M\le34L_m,\ G\le(1+8mr)L_m$ 及整链条件界；半负定轨道推论不再限制底作用 | 保留 signed trace 与原始系数下界；已作定向团队交叉复核 |
| [三次权检测](work/low-weight-window.md) | $r\le w+2$ 时消去 $T_R^1(-3)$；互补分支的四次检测 | 依源乘法、局部结构与完整 HN 引理 |
| [三次障碍与积分](work/cubic-obstruction-kernel.md) | $T_R^2(-9)$ 由权 $9$ 常数和权 $10$ 线性值检测；三次常数核内，一次线性求解与两组三次式给出完整积分检验 | 依实际全环与源移动曲线引理；未产生非零解 |
| [三次扭曲迹规范](work/cubic-trace-centered-correction.md) | 中心规范中 $v_6$ 通过 $\operatorname{Sym}^2C_3$ 因子化；无 primitive cubic 时消去标量三级障碍，并改进充分维数条件 | 只用实际二阶平坦变形；未预设积分或迹矩消失 |
| [三次移动中心关联簇](work/cubic-moving-center-incidence.md) | $\tau\ne0$ 下给出捕获全部可积类的有限关联簇，每类至多 $\mu_3+1$ 个中心；优化后计数为 $p+\min\{q,\nu+q_0-\Gamma\}$，$\Gamma\ge0$ | 必要性仅对已积分族使用 $t=1$；未证明实际维数不等式 |
| [三次迹根与奇异固定截面](work/cubic-fixed-section-obstruction.md) | 三阶提升必满足 $\beta_\xi L_\xi|_{\ker\rho}=0$；非零局部迹中心数为 $1+\operatorname{rank}\beta_\xi$，光滑中心局部迹为 $1$；给出有限 Jacobian 排除证书 | Frobenius 配对、双 Koszul 与矩矩阵秩直接证明；未构造非零可积类 |
| [结果说明](output/result.md) | 完整结论、证明关键、来源边界与下一步 | 接续入口 |
| [来源记录](output/provenance.json) | 固定提交、输入 blob 与所用证明路径 | 可追溯 |
| [精确检查](output/check.json) | 38 类 ADE 逆 Cartan 常数与权三 HN 恒等式 | 有理数算术检查，不验证几何定理 |

运行复算：uv run --no-project python script/check_identity.py。

## 下一步

1. 处理存在非竖直例外曲线的实际边界映射，以及尚未导出共同 pencil 的端点配对。共同 pencil 下混合／平凡底作用和水平出现项的预算已闭合，不再列为该类内部缺口。
2. 处理带正方向的完整轨道根配置；将 pencil 延拓到原 cap、内部 links 和 CY 平滑仍需几何论证，不能从边界 pencil 自动推出。
3. 对实际三次切向核计算主障碍、$L_\xi$、$\beta_\xi$ 及三次张量 $\beta_\xi L_\xi|_{\ker\rho}$；检验原维数条件或中心代数、Jacobian 的新排除证书。若迹与秩迫使奇异固定中心，尚需实际几何排除该截面；奇异性本身不与 canonical/Gorenstein extension 矛盾。
4. 无论哪条路线，仍需产生覆盖所有目标 CY₃ 的几何归约，或独立取得绝对选择子体积／Chern deficit 上界。

本批次没有新增孤立 CY₃ 的 Hodge 表，也没有声称原命题已被证明或反驳。

