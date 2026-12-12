# ADE chiral algebra identification · atlas-91

* 目标　证明 [Atlas 91](../../problem.md) 的单主 W 代数共形同构及实际半 BPS Casimir 像的强生成。
* 路线　复用 `30f74d7`。在一个固定正规张量真空用常数和一次反全纯波给出闭泛函。只比较相隔插入，将非负 OPE 模传到自由 Heisenberg 空间，再在电流代数内对反射超平面作代数平移。
* 状态　暂停，Owner 集中资源于 Ising。Lacia，hc 端 `atlas-91`，2026-12-11 18:41 PST 启动，2026-12-12 09:46 UTC 收束。
* 结论　全 ADE 物理论证候选。已撤去物理根墙、移动的碰撞分布、固定球态的低能展开及不同尺度的一致余项假设。新证明从张量插值场和物理流的固定弱低能展开重构未知插入，并控制无穷壳端的误差。零模部分可用有限个标量的普通真空值物理，或改用中性慢构型的动能上界和零阶局部真空极限。仍属候选。

## 恢复位置

* 先读[论证](output/argument.md)第 0、4.1、5.1、6 节。最强结果是弱低能展开 B 和慢实构型等明列物理条件下的全 ADE 普通上界，接第 7 节复用 `30f74d7`。本题仍为部分进展。固定比例到任意壳距的估计及代数反射取代旧版的墙上取值和双插入带源分布。
* 反射上界、双中心和中性单值性做过分段只读复核，未见决定性反例。协调端先前审查只覆盖部分版本。整条物理论证和旧量子比较均未获整体独立核定。
* 尚缺标准 ADE 上[弱低能展开 B](work/band.md)的实际余项依据，以及[慢实构型](work/modulus.md)的能量界与局部真空极限或等价用途的普通真空物理。低阶有效作用本身不够。末批[二平面差商](work/secant.md)在限制复模空间指派下独立给出电流分离与 PBW 梯度。[超荷缩减](work/charge.md)尝试删去流的独立弱测试。两者均未独立复核，未计入主证明。

## 入口

* [总论证和证明边界](output/argument.md)　合并本次主线。第 0 节给出物理前提的减弱，第 4.1 节处理实际余项。
* [固定欧氏软源](work/weak.md)　由弱渐近推出固定比例相隔的点值及导数，不给试验核的收缩速度另设前提。[高斯一步阻塞](work/flow.md)和[同截止矩递推](work/block.md)给从作用余项出发的另一充分条件，未核实非微扰阻塞假设。
* [中性模量上的共同轨道](work/neutral.md)和[单值性](work/monodromy.md)　只要中性正规片的张量低能描述、慢构型的有限动能及零阶局部极限，就能从**共线** Casimir 指派恢复 Weyl 群和反射定理的有限表，不需要给出非共线真空字典。
* [慢实构型与一次模量响应](work/modulus.md)　用超荷能量和费米因果支撑从有限动能推出普通全纯真空值。[局部真空识别](work/phase.md)和[测量精度](work/accuracy.md)另给判别。
* [低能谱带检验 B](work/band.md)　只对一组线性张量插值场和物理流的固定弱波包使用低能理论。[流的作用](work/current-map.md)说明张量的 R 作用传到任意重构场。
* [有限种物理场的输入 F](work/finite.md)　比 S 更小的前提。[单中心](work/single.md)重构每个未知场。[横向反射](work/transverse.md)和[平移通量](work/translate.md)控制两个未知场。[凸构型延拓](work/convex.md)再从张量插值字母与平移流恢复全部 S。零导数响应可只用[有限个四阶极点](work/residue.md)，或用[真实 R 轨道](work/orbit.md)从普通全纯真空值读出。
* [固定比例的单点 Wilson 输入 S](work/patch.md)及[多尺度反射正性界](work/os.md)给出[向内传播公式](work/green.md)，由此得[真实余项的一致估计](work/uniform.md)和[固定球闭泛函](work/closed.md)。只对固定比例相隔点用普通低能级数。

* [题面版本与查重](work/source.md)　官方 `a722fedb` 与缓存逐字节一致，未核定完整外部解答。另见[物理输入核对](work/input.md)和[中心荷的独立 Ward 论证](work/central.md)。另有[根方向和大秩交叉检验](work/orientation.md)。
* [一张映射的反射定理](work/reflection.md)　新主线。只需[正规点的无导数符号](work/value.md)和一次映射。由电流的代数平移与[反射 jet 交集](work/wall.md)直接给出普通上界。
* [仿射波和常数分离](work/affine.md)及[零动量导数检验](work/soft.md)是新的非负模传递证明。[平直张量支](work/flat.md)和[紧支撑制备](work/probe.md)给出自由变换和物理探针。只用平面 Stokes 和[真空配对](work/contour.md)的非退化性。

## 独立备选

* [空环带估计](work/annulus.md)给旧碰撞区问题的另一充分判据，需额外的单层范数估计。

* [不同映射的最高符号比较](work/compare.md)和[固定墙检验](work/tangent.md)已避开动量极限换序。[墙上形式等距](work/germ.md)进一步去掉有限法向位移。现已由一张映射的反射定理取代。
* [室内常值](work/parallel.md)及其[闭壳检验](work/flux.md)和[分步匹配](work/split.md)需要更强的一致余项，已由上述比较替代。

* [单尺度比较定理](work/one-scale.md)　单帽方案。[四维下降](work/descent.md)把[真空模](work/contour.md)化为一次真空缩放。用[有限阶检验](work/scale.md)的标度间隙和[尺度估计](work/shell.md)的源幂次，不需这两篇中的双尺度余项。[固定内区的谱条件](work/core.md)给出另一种验证源局域性的办法。
* [平直尖端的等变圆帽](work/omega.md)　刚性超荷由完全平直的管延到渐近平直小圆。[纯主极点的边界局域微分](work/boundary.md)给出一条平移 Koszul 计算。[另一组一阶源](work/rotation.md)在同一平直圆帽上直接检验 R 混合。[有限区间检验](work/strip.md)允许零自旋场与未知端点耦合。
* [一次普通热态的 R 流上界](work/moment.md)　只需归一化荷矩上界和已知正规模式的热权下界。两者均可从[局域响应](work/current.md)和正则模代数检验。
* [符号判据](work/sign.md)和[有限秩检验](work/koszul.md)　不使用统一热尾，允许未知的[额外单态](work/singlet.md)。
* [固定底空间的两步极限](work/fixed-ball.md)　几何与动力学主线。用[光滑锥背景](work/cone.md)和[双帽异常](work/cap.md)，在[匹配误差](work/matching.md)所列条件下得到[五维谱比较](work/spectrum.md)与 [AdS 全谱](work/ads.md)。

## 其它可复用结果

[单超荷分级与最低层判据](work/edge.md) · [有限窗口的模引理](work/window.md) · [热迹比值](work/ratio.md) · [热迹匹配条件](work/thermal.md) · [变半径过渡区估计](work/layer.md)
