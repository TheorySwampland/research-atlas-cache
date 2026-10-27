# CY₃ Hodge 上界：K3 端点、纤维预算与三次权障碍

目标：判定 [本题](../../problem.md) 的无条件统一 Hodge 和上界，即对全部光滑连通复射影三维簇，若 $K_X\simeq\mathcal O_X$ 且 $H^1(\mathcal O_X)=H^2(\mathcal O_X)=0$，是否存在与 $X$ 无关的 $B$ 使 $h^{1,1}(X)+h^{2,1}(X)\le B$。

路线：接续源单元的共同极化 K3 退化链与加权最小选择子截面环；从混合端点缺口推进到高秩锥曲线端点的完整判别式约束，并推进权 $-3$ 的实际障碍。

状态：已完成四个连续批次，最近接续日期为 2026-10-28（Asia/Shanghai）；原题未解决。新增不同收缩配置的完整根／判别式预算、配套拓扑、共同 pencil 的一般曲面纤维有界性；第四批又在可约 pencil 情形取得绝对亏格与终端拓扑预算、完整判别式拉回预算和有限的底作用群。加权方向以扭曲迹约束强制二阶修正。整链 Hodge 与加权推论明确依赖源单元的既有引理，沿用其待独立数学复核状态。

一句话结论：在源 K3 退化链框架内，将有限群端点控制推广到完整轨道根并集负定，并闭合一个不要求群有限的不可约 genus-one pencil 子类（$M,G\le8$）；可约子类进一步得到 $G\le8$、$b_3\le48$ 与至多 36 个待控根分量；三次权积分判据进一步缩减到中心迹张量与剩余线性元组，尚未得到无条件全局上界。

## 来源

源仓库固定为 [ACACIA0047/calabi-yau-threefold](https://github.com/ACACIA0047/calabi-yau-threefold/tree/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds)，提交 8fd695b4692cba500887221f9a827c61d0c0cb93，读取日期 2026-10-27（Asia/Shanghai）。已完整读取源 ENTRY、题面及 input/README，并依当前 README、continuation 与相关证明接续。源单元的旧暂停记录被本次明确接续请求取代；源仓库本身保持只读。

本尝试遵守目标仓库的 [Problem Attempt](../../../../workflow/problem-attempt.md) 工作流，只提交本目录。目标题面保持原样；未改动其他题目或其他尝试。

首批结果已提交于 [a3169914c2e21453abf5452bfbb98326202daf6a](https://github.com/ACACIA0047/research-cache/commit/a3169914c2e21453abf5452bfbb98326202daf6a)，第二批为 [6f437932e504f209cc8c2f234bc4479b7534ce77](https://github.com/ACACIA0047/research-cache/commit/6f437932e504f209cc8c2f234bc4479b7534ce77)，第三批为 [b2f1ebb95d1fe242f5a76f2457fa8bc0c996a61c](https://github.com/ACACIA0047/research-cache/commit/b2f1ebb95d1fe242f5a76f2457fa8bc0c996a61c)，第四批为 [774b3dc177c691147aa91cbebe74a4fbbac6fd33](https://github.com/ACACIA0047/research-cache/commit/774b3dc177c691147aa91cbebe74a4fbbac6fd33)。本次继续同一尝试，源提交保持不变。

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
| [可约 pencil 的终端拓扑](work/reducible-pencil-topology.md) | 双非平凡底作用时允许全部 Kodaira 可约纤维；判别式节点最多 24，每端终端 $b_3\le48$，不需有限群 | 节点提升＋Kodaira Euler 表；终端光滑性依源引理 |
| [可约 pencil 的加权预算](work/reducible-pencil-weighted-budget.md) | 完整出现项 $G\le8$、根支持最多 36、完整判别式拉回质量 $\le160$；仅出现项根系数质量仍开放 | 实际 joint polarization 的迹能量恒等式；整链转移依源引理 |
| [pencil 底作用](work/pencil-base-dihedral-action.md) | 两非平凡底对合的生成群阶数至多 48；无限部分只能留在纤维向 Jacobian 平移 | Weierstrass 判别式与同调形式；不声称总 deck 群有限 |
| [三次权检测](work/low-weight-window.md) | $r\le w+2$ 时消去 $T_R^1(-3)$；互补分支的四次检测 | 依源乘法、局部结构与完整 HN 引理 |
| [三次障碍与积分](work/cubic-obstruction-kernel.md) | $T_R^2(-9)$ 由权 $9$ 常数和权 $10$ 线性值检测；三次常数核内，一次线性求解与两组三次式给出完整积分检验 | 依实际全环与源移动曲线引理；未产生非零解 |
| [三次扭曲迹规范](work/cubic-trace-centered-correction.md) | 中心规范中 $v_6$ 通过 $\operatorname{Sym}^2C_3$ 因子化；无 primitive cubic 时消去标量三级障碍，并改进充分维数条件 | 只用实际二阶平坦变形；未预设积分或迹矩消失 |
| [结果说明](output/result.md) | 完整结论、证明关键、来源边界与下一步 | 接续入口 |
| [来源记录](output/provenance.json) | 固定提交、输入 blob 与所用证明路径 | 可追溯 |
| [精确检查](output/check.json) | 38 类 ADE 逆 Cartan 常数与权三 HN 恒等式 | 有理数算术检查，不验证几何定理 |

运行复算：uv run --no-project python script/check_identity.py。

## 下一步

1. 共同 pencil 可约纤维的拓扑和亏格现已可控，但至多 36 条有理根的重复出现系数仍无统一界；重点消去 $ε=\min (b_iC/u)$ 可能趋零的机制，或证明新的根能量／位移刚性。不负定轨道根的负性缺口仍在。
2. 对共同 pencil 的混合／平凡底作用，控制尚未有界的竖直预算与水平亏格；终端 cap 上已有 pencil 的情形，还需处理向原 cap、内部 links 和 CY 平滑的延拓。
3. 对实际三次切向核计算主障碍及中心二次迹矩，检验 $\dim K>p+\min\{q,\mu_3(\mu_3+1)/2+q_0\}$，产生一个非零可积方向，或证明该方向不存在。
4. 无论哪条路线，仍需产生覆盖所有目标 CY₃ 的几何归约，或独立取得绝对选择子体积／Chern deficit 上界。

本批次没有新增孤立 CY₃ 的 Hodge 表，也没有声称原命题已被证明或反驳。

