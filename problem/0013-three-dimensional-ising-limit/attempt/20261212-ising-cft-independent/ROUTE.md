# 0013　独立端复核入口

[主稿及逐项索引](ATTEMPT.md)　[研究日志](FORUM.md)　[工作单位](input.md)　[题面](../../problem.md)　[分项声明](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md)

本目录第 1–151 项是独立研究中的**条件证明候选**。截至本版，未经过整链独立核验。优先复核热形变和位移。两者都有直接的原格定义，能在确定一条磁列以后与连续可观测量相接，不必先选定一个共形理论。大部分稿件只需按以下一路及其引用阅读。项号对应主稿，括号内公式号只在相应页内有效。

## 量词

| 使用的对象 | 已给的范围 | 不随之得到的结论 |
| --- | --- | --- |
| 原格 | 三维单位最近邻、精确临界、零外场、无限自由态。格距 $R^{-1}$，磁单位 $u_R$，热单位 $\lambda_R$ 见[输入 (3)](input.md) | 长程、改权、任意耦合模型的普适性 |
| A、B 与同列加强 | [Lean 记录](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/result.md#lean)给一条实际正整数半径列。同列对每个非负非零 Schwartz 窗严格负四阶，并存在四枚非负分离窗有严格负联合四阶 | 所有次极限同时满足这两个结论，或任选四枚分离窗均可 |
| 指定磁切线 $X$ | 一个正单位下沿所给原格距列取得的磁律与混合矩。正文有额外输入时均须同时满足 | 与其它原列同律 |
| 欧氏分支 | 明确要求同一 $X$ 欧氏不变。升温处读同一格距列的真实变温磁律 | 升温态是临界真空，或从正质量直接推临界共形 |
| D | 在同一 $X$ 上另给 A 所含欧氏性等及全体伸缩协变性 | 已存在这样的实际 $X$，或原格单位无慢变因子 |
| E | 在同一 D 上另给分离点光滑与 Möbius 协变。需要应力时仍单列应力输入 | 已核验 D 推 E，或已证全极限 C |

$\kappa$ 一般表示加到逆温上的热坐标，三方向各加 $\kappa\lambda_R/(3R^3)$。严格升温常写 $t=-\kappa>0$，降温取 $\kappa>0$。磁偏置在格上为 $s u_R/R^3$。文中也用 $s$ 作尺度或磁维数，各页按定义读。由磁窗重建的分离热量、体中按自身方差归一的键和、壳上代表元与实时间算子有不同的收敛意义。

## 先看原格和同列的短路径

| 目标 | 核心路径 | 首要核对 |
| --- | --- | --- |
| 真实紧支温度表，1–4 | [配对](pair.md) → [实分母](positive.md) → [体形变](volume.md) → [无穷升温](hot.md) | 只扣完整真空方差，三维重叠磁窗。键表只要求合计弱收敛。不可把大实参数无零性由小盘推出 |
| 长度与选相，5–6、13–17 | [临界内盒](cell.md) → [质量](mass.md) → [格上指数率与连续场](limit.md)。另一路由[变温内盒](variation.md)、[外键](transport.md)、[比较](response.md)到[全部降温参数](selection.md) | 临界盒的有序热差有适用范围。降温取相与自由混合分开，先加场与先取极限的次序须核 |
| 逆向，22、30–31、36 | [局部替换](replace.md) → [内定单位](readout.md) → [重叠增量](return.md) → [轨道](orbit.md)。额外欧氏输入下可从[一张小开片](patch.md)开始 | 只要严格升温到临界的版本可跳过降温端。改变长度和磁单位后只确定相应尺度轨道 |
| 热场有无接触噪声，7–8、18–25 | [热核](square.md) → [微观能量](contact.md)及[密度](density.md)、[奇异](singular.md)。[热演化](evolution.md) → [型域](form.md) → [实时间能量](operator.md) → [自伴性](selfadjoint.md) | $K_X$ 在零附近可积与否未决。同一磁列的格接触余量可能还需抽列。相空间中的型界与概率空间中的方差不是同一条件 |
| 有限图不等式，33 | [四副本](four.md) | 可脱离临界标度单独核对，场须非负。[t13y 的单腿加强](FORUM.md)另有适用处 |

关于 C，第 30、31 项给可逆性。仍需在不同原列间证明输入的非临界律或小片律相等。第 132 项的小圈热荷已由协调端用于[纯热矩](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/thermal.md)和[小方圈](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/square.md)判据。这里没有将判据的假设当作已知。

## 从翻号线到缺陷场

1. **先做有限图比较。** [有号偶混合 (1)–(4)](signed-even.md)用无外场和一次给全壁，控制一枚正偶权，不收其裸权上确界。逐步给钉站时改用[实场赔率 (1)](signed-film.md)。$\epsilon=2\alpha-1>0$ 是细管总误差趋零的关键。
2. **先取未归一还是归一。** 第 126 项[周长](line-cost.md)和[张力](line-tension.md)是原格量。第 127 项按[加热细管](rim-heat.md)、[强核](rim-kernel.md)、[多面式](rim-cut.md)得[带线磁律](line-limit.md)与分离圈间配分比。第 128、132 项的[严格比较](line-strict.md)、[热亏损](line-energy.md)、[小圈热荷](loop-charge.md)用同一磁列。单个轴向直角多边形的配分还要第 134–135 项[逐角反项](loop-renormalized.md)。
3. **半球传递。** 第 129–131 项的[钉扎报告](pinned-band.md)、[穿线条件独立](line-markov.md)、[电流避管](fold-current.md)、[传递](fold-cone.md)是风险集中的环节。折叠的是一张有号格，底面有非齐次域偏置。只在无偏置的完整内盒复用两域局部重抽。奇态在同列 E 时有[重数一](line-leading.md)及[自旋 $\pm1/2$、维数严格区间](line-spin.md)。[近线白噪声](line-noise.md)与[分离插入](line-point.md)使用不同单位。
4. **位移幂与标定。** 第 136 项把半球通道换为[两域各奇](displacement-sector.md)。[相邻段](rod-linear.md)和[无限段](rod-infinite.md)使一格真平移的望远镜比较足以确定[格二点量级 $n^{-4}$](displacement-power.md)。第 137 项[段系数](rod-charge.md)由加法误差取得，[整线 Ward](displacement-ward.md)固定正单位。此处没有使用单凸起代替整段。
5. **实际曲线。** 第 138–139 项先对整盒改键做[混合差](rod-width.md)，在[端部](rod-end.md)和[中线](rod-midline.md)改进整份投影。用[同壁磁窗](rod-wall.md)比较两份直线探针，得[真移位](line-shape.md)。[逐层细化](shape-mesh.md)只做有限层，随后换粗比较，给[有界变差导数](shape-graph.md)和[分离的高阶响应](shape-mixed.md)。目前没有碰撞处的二次形变公式。
6. **折角函数。** 第 140–141 项另取同列 D。[四图](cusp.md)扣除直线自能，[双档](cusp-shell.md)给[平角系数](cusp-small.md)，[对折](cusp-fold.md)给[平行线](parallel-line.md)系数。[共同壳](line-shell.md)及[单臂转动](ray-motion.md)再给[二阶公式](cusp-slope.md)。用[反演后的解析性](shell-analytic.md)及[熵下界](cusp-strict.md)得严格正曲率时另用 E。直角在原格的对数增量界可以单看[角的熵](corner-entropy.md)与[逐尺度比较](corner-scale.md)，无需 D。

7. **射线之间的切换。** 第 142 项在同列 E 下将[球面反射](star.md)用于任意有限偶数条射线。长臂的[精确有限部分](cap-angle.md)和[高能谱权](cap-fusion.md)共用[内外改动](cap.md)的径向态。第 140–141 项的斜率和曲率证明不以此为输入。

8. **全偶扇区。** 第 143 项的[折叠偶磁积](fold-even.md)直接接第 136 项，格上无须 E。另取 E 时以径向能量读谱下界，填入第 137 项留下的反射偶标量。第 144 项再用[正壁的局部控制](fold-cut.md)，从有限测试得到[任意格读数的最优偶混合](line-even.md)。

9. **最低奇维数。** 第 145 项将第 130 项的上端改为严格小于一。先核[到折叠底面的实路](fold-bottom.md)，再用[轴外小盒的分区密度](fold-bias.md)及[稀疏观测的秩一分解](fold-sparse.md)。它只依赖单奇通道和双奇通道，第 144 项的整体偶混合不在这个证明环里。

10. **同维标量。** 第 146 项的[同侧双奇消息](fold-hit.md)和[疏记录外幂](fold-residual.md)合用，给定同一组记录后[分开两支](fold-separate.md)。由[局部截断及剩余谱](line-gap.md)得到格上的秩二余量与 E 下的严格标量隙。这里用第 144 项的统一算子上界，使用第 145 项的双盒展开及接合方法，无须先用其奇维数严格上界。

11. **相关性分类。** 第 147 项的[有限图行列式](fold-wedge.md)只要求半面反射配对，直接用两份副本的单站矩即可复核。再用第 143 项纯色比较与第 145 项严格单奇下盖，推出[除最低两态外没有奇相关或边际态](line-relevant.md)。第 146 项只用于其另列的偶态严格隙。

12. **排除端点。** 第 148 项在同列 E 下由[三处接合](line-triangle.md)给两奇一位移的非零三点。再核[两副本乘积场](fold-observe.md)的二次均方存在及[长空档底投影](line-strict-gap.md)。这是严格加强，上一项无边际态不需要它。

13. **微弯。** 第 149 项用[移动穿孔后的谱连续性](bend-spectrum.md)、[矩阵元差商的解析延拓](bend-pole.md)及[单臂微分](bend.md)从三点系数读角度斜率。只用第 148 项的非零三点部分。第 150 项用同一张折叠面比较[全部角度及对折端](bend-range.md)，不借用弯线上的轴向平移。第 151 项的[串接](bend-insert.md)只给角度平台的必要条件。

## 两条较长的条件链

**临界径向谱。** 第 26、28、41、64–78 项的共形部分以同列 E 为起点。[热初级](primary.md)、[锐球面](sphere.md)、[径向半群](circle.md)先给有限能级问题。[平膜](film.md)、[转角](rotation.md)、[特征标](character.md)负责径向热迹。精确计数须继续核[应力](stress.md)、[闭合](sewing.md)、[有限项](no-log.md)及[复时间抵消](cancellation.md)，尤其要检查旋转、反演和磁翻号对迹的不同作用。[分区计数](microcanonical.md)、[重态集中](typical.md)、[跃迁谱](transition.md)有明确的能窗、末态和自旋范围。第 76–78 项另有不需 E 的临界有号膜和配分比结果。

**严格升温零场。** 此链以同列欧氏性为附加条件。初始入口是第 9–12 项[孤立磁壳](shell.md)、[亚阈值四点](below.md)、[入出散射](scattering.md)。第 32–48 项也处理降温或非零磁场，须查看[实际参数域](magpole.md)，不可将有场三点送到零场。第 49–63 项建立[两粒子阈值](opening.md)、[全角核](angular.md)与[交叉域](martin.md)。第 79–87 项[普通压力反演](thermo-inverse.md)需要[相对迹消去](trace-end.md)、[分相移](angular-inverse.md)。第 88–108 项从[独立胞表示](seed.md)、[质量阈值](mass-threshold.md)、[极限吸收](absorb.md)到[全能量散射态](atom-full.md)，须逐层核真实空间平移、嵌入本征壳及[局域制备](atom-local.md)。第 109–125 项从[三粒子谱端](triple-edge.md)、[定量真空极化](polar-cost.md)、[传播到未来](reach-future.md)、[投去四体](production-angle.md)与 t13y 的[交叉角下盖](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/angle-edge.md)合成[四粒子产生](production.md)。[逐能量公式](production-regular.md)避开闭可数质量组和，$w=8$ 处仅用[窄窗](production-fine.md)。这些推理没有作为前面临界翻号线或有界变差导数的输入。

## 复核的版本

以下短哈希如无特别说明指研究尝试仓。每份外稿仍须带上它自己的全部前提。

* t16v 的[磁幂](../20261211-tangent-uniqueness/rigidity/upper.md)、[热全宽](../20261211-tangent-uniqueness/scale/boundary.md)、[分离热量](../20261211-tangent-uniqueness/thermal/insertion.md)等初始输入用 176765b9。[比值](../20261211-tangent-uniqueness/harnack/ratio.md)、[半环](../20261211-tangent-uniqueness/harnack/half.md)和[柱谱](../20261211-tangent-uniqueness/harnack/particle.md)另在 8ae28ad0。
* t16w 的[临界盒热差](../20261211-conformal-locality/thermal-seam/thermal.md)用 ff5cdb1a，[相邻格差](../20261211-conformal-locality/thermal-seam/nearest.md)用 c83df6bb，[应力接触](../20261211-conformal-locality/stress/contact.md)用 bfd893c3，[径向应力](../20261211-conformal-locality/radial/primary.md)用 e7114716。
* [09 有号实场](../20261211-ising-c4-09/signed.md)用 6ef8c89c。[旧仓能量比较](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-defect/work/signed-energy-product.md)与[合成](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-defect/work/disorder-composition.md)分别用 Topic/ising-model 的 964120e6、e4c3ca84。折叠的[原边界平移](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-defect/work/boundary-step-response.md)和[向量](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-defect/work/vector-response.md)为前史。
* t13y 的交叉角下盖用 research-task 的 65b7b49，后来 ba3fd30 在页首补充本端第 116–117 项的应用，未改变原证明。协调端的四粒子下游推论与小方圈判据都不回填为本端前提。
* 逐篇引用的其他尝试仓原文可按本端第 141 项版本 e5cfa8b8 同时定位。已核相关文件及链接，尚未完成对上游推导的逐行数学验收。
