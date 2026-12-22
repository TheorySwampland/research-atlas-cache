# CY₃ Hodge 上界：K3 端点、纤维预算与三次权障碍

目标：判定 [本题](../../problem.md) 的无条件统一 Hodge 和上界，即对全部光滑连通复射影三维簇，若 $K_X\simeq\mathcal O_X$ 且 $H^1(\mathcal O_X)=H^2(\mathcal O_X)=0$，是否存在与 $X$ 无关的 $B$ 使 $h^{1,1}(X)+h^{2,1}(X)\le B$。

路线：接续源单元的共同极化 K3 退化链与加权最小选择子截面环；从混合端点缺口推进到高秩锥曲线端点的完整判别式约束，并推进权 $-3$ 的实际障碍。

状态：已完成十一个连续批次，最近接续日期为 2026-10-28（Asia/Shanghai）；原题未解决。本批把有限群界推广到任意双覆盖线丛产生的光滑 bundle 端帽；构造实际共同极化的正熵 SNC 配对，排除一条错误的有限群推广方向；零熵乘积自动产生共同纤维化，其混合底作用分支得到绝对界。加权方向从源 canonical 性强制真实二次关系，缩小局部迹残余。依用户要求，本批以探索为主，仅作作者基本检查和提交完整性检查，未安排新的独立互审；源依赖及外部独立数学审查状态保留。

一句话结论：任意双覆盖 bundle 端帽的反不变法丛项可由有限群轨道和消去，同一对合下保留 $6200$ 界；实际共同极化允许正熵，零熵的双平凡底作用缺口则归结为一个内禀位移参数；源加权奇点在嵌入维数七、八分别强制至少三、六条二次关系，但一般 CY₃ 的统一界仍未解决。

## 来源

源仓库固定为 [TheorySwampland/calabi-yau-threefold](https://github.com/TheorySwampland/calabi-yau-threefold/tree/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds)，提交 8fd695b4692cba500887221f9a827c61d0c0cb93，读取日期 2026-10-27（Asia/Shanghai）。已完整读取源 ENTRY、题面及 input/README，并依当前 README、continuation 与相关证明接续。源单元的旧暂停记录被本次明确接续请求取代；源仓库本身保持只读。

本尝试遵守目标仓库的 [Problem Attempt](../../../../workflow/problem-attempt.md) 工作流，只提交本目录。目标题面保持原样；未改动其他题目或其他尝试。

首批结果已提交于 [a3169914c2e21453abf5452bfbb98326202daf6a](https://github.com/TheorySwampland/research-atlas-cache/commit/a3169914c2e21453abf5452bfbb98326202daf6a)，第二批为 [6f437932e504f209cc8c2f234bc4479b7534ce77](https://github.com/TheorySwampland/research-atlas-cache/commit/6f437932e504f209cc8c2f234bc4479b7534ce77)，第三批为 [b2f1ebb95d1fe242f5a76f2457fa8bc0c996a61c](https://github.com/TheorySwampland/research-atlas-cache/commit/b2f1ebb95d1fe242f5a76f2457fa8bc0c996a61c)。本次继续同一尝试，源提交保持不变。

第四批期间发现并行提交 [774b3dc177c691147aa91cbebe74a4fbbac6fd33](https://github.com/TheorySwampland/research-atlas-cache/commit/774b3dc177c691147aa91cbebe74a4fbbac6fd33)。本次合并完整保留其三篇证明与来源记录，并以新的分支权重补齐其留下的根出现质量，进一步加强终端拓扑；它的完整判别式预算与有限底作用结果继续保留。两组新增稿均归入第四批接续。

第四批合并接续已发布于 [f29d2ee8f4a7aa18ac0b557721f770eedd51437e](https://github.com/TheorySwampland/research-atlas-cache/commit/f29d2ee8f4a7aa18ac0b557721f770eedd51437e)。第五批继续保留这些历史证明，新增下列全部底作用预算、拓扑、竖直收缩推广及固定截面障碍四篇稿件；源提交不变。

第五批已发布于 [c4a69a0d7900bd731aca79290736e34ee744ac26](https://github.com/TheorySwampland/research-atlas-cache/commit/c4a69a0d7900bd731aca79290736e34ee744ac26)。第六批新增水平例外预算、实际收缩几何、矩代数商和局部完全交中心四篇稿件；全部历史证明与并行贡献保留。

第六批已发布于 [f9777efee59996260c0ef73ed24ac0535ff827b4](https://github.com/TheorySwampland/research-atlas-cache/commit/f9777efee59996260c0ef73ed24ac0535ff827b4)。第七批新增固定椭圆曲线约化、非平凡底作用的 Coble 例子、全部 pencil 优化后的次数障碍、三次生成元与 septic 模块四篇稿件，以及 Coble 格计算脚本和精确输出。历史证明及并行稿保持原样。

第七批已发布于 [41a5df193447fd8d4e73c72265beb73a39cf6fb4](https://github.com/TheorySwampland/research-atlas-cache/commit/41a5df193447fd8d4e73c72265beb73a39cf6fb4)。第八批新增负定支撑匹配预算、精确限制秩、Coble 共同极化排序、余维三固定中心局部迹四篇证明；未增加数值例子或计算脚本。全部历史证明与并行贡献保留。

第八批已发布于 [9f39128fbd7b0e19243e684234d658e0bf081d9b](https://github.com/TheorySwampland/research-atlas-cache/commit/9f39128fbd7b0e19243e684234d658e0bf081d9b)。第九批新增各向同性法丛的完整纤维预算、全部分歧类型的双覆盖端帽界、分歧接触向量与实际投影极化、非不变切向超额与有限 Tor 四篇证明。未新增算例或算术脚本，历史正文与并行稿保持原样。


第九批已发布于 [042bb5a148a190f4d1f36c4ae48af147f4dbe0d5](https://github.com/TheorySwampland/research-atlas-cache/commit/042bb5a148a190f4d1f36c4ae48af147f4dbe0d5)。第十批继续同一尝试，没有新增算例、数值实验或算术脚本。

第十批已发布于 [4c43a42ab6612c763045dd576a772baa3cc99fb9](https://github.com/TheorySwampland/research-atlas-cache/commit/4c43a42ab6612c763045dd576a772baa3cc99fb9)。第十一批继续同一尝试，新增下列四篇探索性证明。仅在否定不成立的推广所必需处给出实际几何构造，没有新增数值实验或算术脚本。

## 结果入口

| 内容 | 增量 | 证明状态 |
| --- | --- | --- |
| [一般 bundle 端帽与轨道法丛迹](work/tautological-cap-orbit-trace-bound.md) | 对任意 $A\in\operatorname{Pic}(S)$，$\mathbb P_Y(\pi_*A)$ 的法丛为 $2R+(1-\sigma^*)A$；有限群轨道和消去新项，同一对合保留 $6200$，一般有限群亦有绝对界 | 包含额外限制像方向；普通边界修正与内部 link 保留，Hodge 推论依指定源平滑 |
| [新修正支撑与实际正熵配对](work/general-correction-polarization-constraint.md) | 边界修正 ampleness 引理和成对中心准则构造实际射影 d-semistable SNC 配对，其共同极化真实存在而 deck 乘积正熵 | 明确阻断“数值匹配加共同极化强制有限群”的推广；未断言平滑或无界 Hodge 族 |
| [抛物乘积与共同纤维化](work/parabolic-deck-product-reduction.md) | 无限阶零熵乘积自动给共同 primitive nef fiber 类；canonical 端帽的非平凡／混合底作用分支分别闭合，双平凡分支归结为内禀位移 $s$ | 格论与纤维曲线预算直接推导；$s$ 尚未统一有界，源平滑条件保留 |
| [canonical 性强制二次关系与字符](work/cubic-jet-character-rigidity.md) | 非零积分源类的局部四维环为 rational Gorenstein，二次关系数至少 $\binom{e-4}{2}$；嵌入维数七的约化中心局部迹绝对值至多二，另给可检验的等变 reduction 强化 | 完整 Veronese 商图与覆盖桥；强化条件未被自动推出，单字符二迹残余仍保留 |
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
| [水平例外曲线的定量预算](work/common-pencil-horizontal-exceptional-budget.md) | 对 $H=F(E_1+E_2)$ 给出质量、亏格、完整判别式及整链 Hodge 显式界；固定除子含高亏格分量的一侧有 $FE_i\le171$ | 保留实际底项；关键根估计及高亏格推论已交叉复核 |
| [水平收缩的实际几何](work/common-pencil-horizontal-contraction-geometry.md) | pencil 的不变底商经双有理边界收缩下降，当且仅当例外曲线竖直；构造九条水平 sections 的实际光滑 cap，并证明固定给定 pencil 的例外次数可无界 | 明确仅为实际单 cap／标记例子；未构造共同极化完整链，也未证明最优 pencil 次数无界 |
| [固定椭圆曲线的共同 pencil](work/common-pencil-elliptic-fixed-locus-reduction.md) | 单端例外次数：双椭圆固定集至多 $9$，单椭圆且无有理固定分量至多 $18$，一般含椭圆固定分量至多 $36$；给出 $H\le18,27,36,72,180,207$ 的实际附加假设子类 | 按真实商面例外像计数；逐条保留共同类条件与源整链假设 |
| [非平凡底作用的 Coble 例子](work/common-pencil-nontrivial-base-exceptional-bound.md) | 构造光滑有理 cap、实际 scaling MMP、只有一个根的边界收缩；固定非平凡底作用 pencil 仍有 $FC_n=8n^2$ | 完整单 cap 实现；未构造满足联合极化与平滑条件的双端链 |
| [优化全部 pencil 的次数障碍](work/common-pencil-optimized-degree-obstruction.md) | 同一 K3、同一对合、同一 cap 的成对标记满足 $\min_F F(C_{-n}+C_n)\ge(q_n-2)/4\to\infty$，$q_{n+1}=34q_n-q_{n-1}$ | 对整个 Néron–Severi 格中的 nef 等向整类证明；不是实际共同极化链的无界例子 |
| [负定支撑锁定匹配预算](work/negative-support-normal-matching-budget.md) | 法丛和由负定有效配置支撑时，全部边界吹起与 link 缺陷的实际总除子等于该配置；质量直接控制整链拓扑 | 负定有效代表唯一性直接证明；极化和拓扑转移依源实际 link 引理 |
| [负定支撑的精确限制秩](work/negative-support-restriction-rank.md) | 个别法类及端帽限制像满足明确支撑条件时，$\operatorname{rank}\delta=22k+\dim(I_-+I_+)$；有理分歧单节点双覆盖端帽子类有 $h^{1,1}+h^{2,1}\le62$ | 补集、Thom 与丛上同调证明；无需假设中间传递可逆，也不要求共同 pencil |
| [Coble 共同极化的严格排序](work/coble-common-polarization-ordering.md) | 实际极化使所选例外曲线成为唯一最小次数曲线；负定匹配保持比较，故同一 Coble 商的两端必须选择同一收缩曲线 | 允许全部普通光滑边界曲线吹起；不假设吹下的极化仍 ample，也不声称平滑存在 |
| [各向同性法丛与完整线性系](work/isotropic-normal-fiber-budget.md) | $F\alpha=0$ 且 $\alpha$ 有有效整代表时，整个线性系恰为固定有理除子加 $M$ 个完整 scheme fibers，$h^0(\alpha)=M+1$；实际拓扑满足 $A+33G\le K+34M$ | 直接纤维交矩阵与整性证明；允许无 section、分数负部及一般负半定初始支撑 |
| [全部分歧类型的双覆盖端帽界](work/canonical-double-cover-cap-topology-bound.md) | 两端分歧类相同的单节点 canonical 双覆盖端帽，在任意允许修正及合格平滑下有 Hodge 和 $\le6200$；不要求实际分歧除子或限制像相同 | 联合根投影范数、亏格预算及单侧限制秩下界；覆盖有理、椭圆和高亏格三种情形 |
| [分歧接触向量与投影极化](work/ramification-profile-polarization-reduction.md) | 全部分歧分量有理时，对固定同商 K3 和实际投影极化 $J$，候选收缩曲线至多 $55$ 条；逃离全部有限集迫使归一化 $J^2\to0$，另给实际系数的相对交数界 | 不把 $J$ 固定时的有限性升级为全局有限；不把实各向同性极限当作有理 pencil |
| [有限阶乘积与混合分歧拓扑](work/finite-product-ramification-topology.md) | 允许零个或多个节点的 canonical 端帽中，两 deck 对合之积有限阶即有 Hodge 和 $<15\,000\,000$；不要求分歧类相同，允许实际修正的新支撑；另以混合交数给一般线性界 | 最大 nef 子除子、原始根系数及有限 symplectic 固定点数；条件于源实际平滑 |
| [原始修正除子与共同极化](work/mixed-ramification-polarization-bound.md) | 实际修正除子恰等于 $2R_-+2R_+$ 时，共同极化强制 deck 群有限；同纯有理分歧除子进一步强制对合相同；exact cycle 的直接 Hodge 和界为 $70$ | 真实曲线测试及共同不变大类；区分实际除子相等与仅数值匹配 |
| [不同分歧类的共同纤维预算](work/mixed-ramification-isotropic-bound.md) | 上述 canonical 端帽在源框架合格平滑中，若两端分歧均垂直于同一 primitive nef fiber 类，则 Hodge 和 $\le450$，分别有 $h^{1,1}\le448,\ h^{2,1}\le20$；不要求分歧类相等或预设两对合保持该类 | 完整 scheme fiber、二色支撑与 Euler 数预算；联合支撑负半定且不负定时自动得到共同 $F$，负定时界为 $62$ |
| [三次权检测](work/low-weight-window.md) | $r\le w+2$ 时消去 $T_R^1(-3)$；互补分支的四次检测 | 依源乘法、局部结构与完整 HN 引理 |
| [三次障碍与积分](work/cubic-obstruction-kernel.md) | $T_R^2(-9)$ 由权 $9$ 常数和权 $10$ 线性值检测；三次常数核内，一次线性求解与两组三次式给出完整积分检验 | 依实际全环与源移动曲线引理；未产生非零解 |
| [三次扭曲迹规范](work/cubic-trace-centered-correction.md) | 中心规范中 $v_6$ 通过 $\operatorname{Sym}^2C_3$ 因子化；无 primitive cubic 时消去标量三级障碍，并改进充分维数条件 | 只用实际二阶平坦变形；未预设积分或迹矩消失 |
| [三次移动中心关联簇](work/cubic-moving-center-incidence.md) | $\tau\ne0$ 下给出捕获全部可积类的有限关联簇，每类至多 $\mu_3+1$ 个中心；优化后计数为 $p+\min\{q,\nu+q_0-\Gamma\}$，$\Gamma\ge0$ | 必要性仅对已积分族使用 $t=1$；未证明实际维数不等式 |
| [三次迹根与奇异固定截面](work/cubic-fixed-section-obstruction.md) | 三阶提升必满足 $\beta_\xi L_\xi\vert _{\ker\rho}=0$；非零局部迹中心数为 $1+\operatorname{rank}\beta_\xi$，光滑中心局部迹为 $1$；给出有限 Jacobian 排除证书 | Frobenius 配对、双 Koszul 与矩矩阵秩直接证明；未构造非零可积类 |
| [矩代数商与整数谱](work/cubic-moment-algebra-quotient.md) | 新三次对称条件与四次结合条件构造有限中心商；固定商将充分计数降至 $\dim M>p_M+q_0+d(d-1)/2$；给出任意秩的有限整数谱及秩一排除式 | 区分候选 Frobenius 商与积分后的半单商；原始残余三级障碍仍保留 |
| [局部完全交固定中心](work/cubic-lci-fixed-center-bound.md) | lci 中心局部迹为 $0$ 或 $\pm$中心长度；$\vert \tau\vert >\operatorname{length}H_\xi$ 强制非 lci 中心及切空间维数 $\ge7$，得到更强 Jacobian 子式证书 | 双 Koszul 直接计算；Gorenstein 上升与低余维事实已核对，未排除一般非 lci 奇点 |
| [三次生成元数与 septic 模块](work/cubic-numerical-fixed-center-budget.md) | 证明 $\mu\le\min\{V-r+2+k_Z,\ r-4+\Gamma_Z\}$ 并得到新非 lci 数值条件；有限模块 $\mathcal M_\xi$ 使保留四次相对切向的中心至多 $w$ 个 | 保留完整固定除子、全部基点及不完全限制空间；保留 $x$–$w$ Jacobian 耦合，未构造实际排除证书 |
| [余维三非 lci 固定中心](work/cubic-codimension-three-fixed-index.md) | 嵌入维数七的全部非约化固定中心仍有 $\vert c_a\vert \le\ell_a$；同为嵌入维数七的约化中心有精确关系字符公式，$\vert c_a\vert \ge3$ 迫使最小局部理想包含于 $\mathfrak m^4$，不变二次初始关系恢复长度界 | 有限 Tor、等变对偶与原始 Pfaffian 定理；实际低次方程给必要检验证书，未排除全部候选 |
| [非不变切向超额与有限 Tor](work/cubic-excess-koszul-fixed-index.md) | 任意总嵌入维数下，非不变切向维数 $N\le6$ 即有局部迹长度界；$N=7,8$ 有精确中间 Tor 字符公式，新增嵌入维数八、固定切向一维的中心的有限关系模截断 | 等变对偶与 DVR 分解；给全局带符号必要证书，未假设高余维 Gorenstein Betti 数有界 |
| [低阶方程与 Tor 长度障碍](work/cubic-low-jet-tor-obstruction.md) | 完整 Jacobian／Hessian 给真实二次初始关系；嵌入维数八、固定切向一维、长度二的中心可仅用二阶方程数据及其三次乘法缩小 Tor 字符区间，容量饱和时直接确定相应模 | 候选阶段的关系模估计与积分后的迹条件分开；保留真实方程及完整切空间 |
| [结果说明](output/result.md) | 完整结论、证明关键、来源边界与下一步 | 接续入口 |
| [来源记录](output/provenance.json) | 固定提交、输入 blob 与所用证明路径 | 可追溯 |
| [精确检查](output/check.json) | 38 类 ADE 逆 Cartan 常数与权三 HN 恒等式 | 有理数算术检查，不验证几何定理 |
| [Coble 格复算](output/coble-lattice-check.json) | 全 Picard 格模二条件、反射分解、双曲矩阵、递推与全部 pencil 次数下界的数值项 | 整数／有理数精确检查；几何存在性与 Hodge 推论仍由证明承担 |

运行复算：uv run --no-project python script/check_identity.py；uv run --no-project python script/check_coble_lattice.py。

## 下一步

1. 研究实际共同极化能否控制零熵双平凡底作用的内禀位移 $s$，并另行控制正熵配对的实际修正预算。实际正熵 SNC 配对已经存在，不能继续把共同极化强制有限／零熵作为一般归约。
2. 把任意光滑双覆盖 bundle 端帽的法丛与限制像公式接到更一般含奇异纤维的锥曲线模型及其实际双有理修改。有限群的反不变项已由轨道和消去；共同边界 pencil 仍未延拓到一般 CY 平滑。
3. 用源强制的二次关系下界和完整 Jacobian／Hessian 检验实际加权候选，争取认证两个 $\chi$、两个 $\chi^2$ 线性参数构成 minimal reduction，或排除其失败分支。嵌入维数七的单字符二迹残余与更高维中心仍需控制；尚未排除全部候选或构造非零可积方向。
4. 无论哪条路线，仍需产生覆盖所有目标 CY₃ 的几何归约，或独立取得绝对选择子体积／Chern deficit 上界。

本批以新命题、必要的几何反机制及剩余缺口的精确化为主，没有声称原命题已被证明或反驳。

