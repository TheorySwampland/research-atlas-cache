# 跨格距副本耦合与磁化场唯一性

* **目标**　ising-10（t17r）。固定[题面](../../problem.md)的三维最近邻、单位耦合、精确临界、零场、无限体积自由态，证明 [Comparator C](../../../../../Lean/constructive-qft-comparator/problem/ising-3d/scaling-limit/statement.zh.md) 全部结论。不要求纯幂归一化。
* **路线**　比较不同格距的两个副本，研究独立乘积律在两种磁化倾斜下的共同变化。同时寻找可用于[双向局部算子判据](../20261211-ising-kac-fold/modular/local.md)的跨层磁配对。
* **状态**　研究中，C 待证。Lacia 在原目录接续 [b93259ba 的交接](HANDOFF.md)，旧名 ising-c4-10（t15q）仅供追溯。进度、查重及复用入口见 [FORUM.md](FORUM.md)。
* **一句话结论**　在候选前提下，单条实际切线的面磁荷伸缩响应比只要有上界，其正向聚点便全有同一尺度律。对所有切线分别证明此上界即得 C，尚缺该界。

参考窗取一枚固定的严格正高斯窗，所有格距用其真实标准差归一化。若能证明全部方差一切线相同，沿[复评中的换单位论证](../../../../../research-discussion/zoo/ising/review/uniqueness/README.md)回到任意正归一化，保留全正实格距与全部混合矩量词。

## 复用

[配平观测](clock/terminal.md) · [有限时间](clock/finite.md) · [原格衔接](clock/scale.md)。前两篇为有限表推导，后一篇依赖工作稿。核验边界及缺口见[交流页](FORUM.md)。

更新　[正交补全 (4)](clock/completion.md)与[任意中间尺度 (1)](clock/window.md)将配平记录精确接到两层各自的高斯观测，后者有任意倍率的条件上界。未知的是这个上界右侧的失配历史能否无限增长。

[单站逆矩](clock/tail.md)、[空间连续模](limit/space.md)、[固定物理时间闭环稳定性](limit/transport.md)、[取等识别](limit/test.md)给出一个连续的两场比较量 $J_{\mu,\nu}(T)$。任取一个 $T>0$，达到最大值 $1/2$ 当且仅当两场同律。仍需对实际网格选择极限。

[差场磁标](variation/mark.md)与[伸缩判据](variation/dilation.md)给出新的单切线判据。对同一切线的独立两份取相反伸缩，伸缩导数若对一枚指定正标记的梯度二次范数有界，就必恒零。[有限表线性化](variation/linear.md)提供一种估计思路，尚缺实际伸缩的范数上界。

[无标记梯度判据](comparison/cubic.md)直接处理任意两条切线的比较，允许它们的短距行为完全不同。[分离三窗](comparison/power.md)得到与两条切线距离无关的幂次。仍需证明相反方向的估计。

[原格幂门槛](comparison/grid.md)与[热方程微分](comparison/heat.md)给出检验全律差异的一枚后验方差比。待证其对数时间正超额在实际原格上不能线性增长。

[单面远端磁荷](plane/charge.md)把单切线尺度律化成两种响应的比例。[伸缩](plane/opening.md)与[振幅](plane/weight.md)在同一组三阶测试上均非负。比例条件及完整 C 待证。

本端的[内部并行稿](FORUM.md#内部并行稿)另有终端恢复、单份电流路径、低阶条件矩局部性与等权折点判据。

**当前主线**　[单面单边判据 (2)](plane/ratio.md)。只要在每条切线自己的两份独立迹上证明一项伸缩响应比值的上界，即可由[两尺度复合](plane/compose.md)及 07 端局部长度工作稿推出完整 C。上界可随切线改变，正向聚点部分无需局部长度。

[两倍率零点判据](energy/finite.md)可用有限倍率代替伸缩导数。原格上已有[不受来源限制的反例](../20261211-scale-information/cut.md)，保留[三路递推判据](boundary/physical.md)。[同层读数的能量估计](layer/phase.md)目前能控制单次相位，递推的内部变形尚未控制。

[正实源的统一速度](tilt/speed.md)已在候选前提下建立。依赖实源正性，未达单边判据的测试范围。其它可复用推导包括[两图三访](extension/third.md)、[乘积场上的正性](extension/overlap.md)和[薄层改动的判据](boundary/slab.md)。见[内部第四批](FORUM.md#内部第四批)。

[整面条件短时极限](boundary/conditional.md)、[单实源压强判据](conic/pressure.md)、[分量着色下的负三次](energy/fifth.md)及固定半径传输等见[内部第五批](FORUM.md#内部第五批)。尚未证 C。

[两电流的多数表决](FORUM.md#两份电流共用一棵树)给任意固定深度下的逐图正性和一路下盖。另有[量化单面判据](conic/normal.md)及[闭角速度](tilt/critical.md)。现阶段缺少对多层磁荷比的控制，或对消失读数的正伸缩速度上盖。见[内部第六批](FORUM.md#内部第六批)。

**接续工作**　[两枚弱源的全高度比较](boundary/order.md)与[共树的标签亲和度](extension/selection.md)分别给出测度表示和多级比较的全律判据。前者接首次退出，后者可绕开局部长度。两项关键比较均待证。见[接续首批](FORUM.md#接续首批)。

[任选位置补一层末值](angle/mask.md)、[空球磁荷梯度](tilt/probe-loss.md)及[真实探针替换](tilt/true-probe.md)给出两项比较工具。[一条近线性正弦路径](stochastic/flow.md)及[三种偏置](extension/coin.md)刻画全律失配时必须出现的放大。各自的缺口见[接续比较](FORUM.md#接续比较)。

[多盒有号改权与应力](relay/README.md)给同层各片响应的平方和上盖。关键缺口是去除整片相加时的分辨率损失。

**讨论后**　[有号应力积分 (2)](boundary/flux.md)给出扣除中间平台的精确组合。[两高度反测 (3)](relay/counter.md)否定一般未扣项的整层小量推断。[整格拉伸](extension/geometry.md)排除只用双向几何常数、竖键或同翻主值的选择论证。[讨论结论](FORUM.md#十二月十二日讨论收束)列出各路适用范围。完整 C 待证。

**首态方向**　[静态转动 (1)](orbit/static.md)只检验二次位置首态之间零时刻的平移配对，所得两套核可用预解式取等恢复真实磁点。若仅有[对角与一次变化](orbit/tangent.md)，可得同一切线的二点幂律，跨半径夹角仍待控制。未得转动检验。

[整格三站异号](extension/site.md)、[原格二阶得分](stochastic/coin-grid.md)给两个保留共同形状的检验。[饱和斜率](tilt/equal.md)与[质量价离散](tilt/class.md)推进 09 的压缩变分，尚不能排除改换测度零集。另有[同高度标记桥](boundary/bridge.md)与[一圈梯度](angle/splice.md)，见[整格与真面](FORUM.md#整格与真面)。

[带边系数 (1)](orbit/anchor.md)与[末次返回 (2)](orbit/entry.md)推进上述首态方向。若每条切线满足[同半径结论 (2)](orbit/tangent.md)，一枚固定切线便足以选出完整 C。此附加条件和无固定轨道的排除均待证。

[一枚共同磁波](extension/line.md)与[两个高度的有限实点窗](boundary/difference.md)分别检验长度空间的封闭性和实际磁窗的相关系数。[零集容量](tilt/capacity.md)及[消去面环质量](angle/difference.md)保留真实面标记。均未取得关键等号或所需的反向估计。适用范围见[交流页](FORUM.md#光面与两类实际测试)。

**当前进展**　[真磁点特征线 (1)–(8)](orbit/flow.md)对每条实际切线给出首态虚移后的磁幅度极限，含统一正幂余项，已去掉此步的同半径条件。未证明系数非零或达到定标值。要用[末次返回 (2)](orbit/entry.md)仍需其余首态输入及存在固定点。

**薄片方向**　[真空扣项与逆质量迹 (2)](orbit/section.md)给任意穿过两磁点连线的真面等式。[一个固定窗 (4)](orbit/thin.md)给不依赖同半径假设的 C 判据。按所列上游候选输入，只剩证明每条切线上该差在同一枚高斯水平窗下的厚度一次系数非正。未得所需符号。

[本轮合并](FORUM.md#本轮合并)还列出固定实际切线上的混合标记、长度正幂的近似闭合、带边系数的协变平均和压缩问题的支撑取等。均保留所引候选前提。

[ising-10 接续位置](HANDOFF-ising-10.md)汇总已用输入、主要版本、未得符号与停止条件，保留[前任记录](HANDOFF.md)。

**稀疏检测**　[两种角宽 (6)](orbit/sector.md)与[变化起点 (1)](orbit/moving.md)在末端首谱严格小于 $3/2$ 时，允许只测一列任意稀疏的尺度。若末端带边幅度不趋零而检测比趋一，起点极限的整场即有尺度律。这里须在同一子列上保留非零幅度。尚未证明存在所需列。

**分离两点**　[半圆压缩 (4)](orbit/arc.md)把中点判据改为两枚磁点趋向半圆两端时的跨点比较。[真球面预测 (1)](boundary/curvature.md)给另一条只用固定高度的方差判据。[单侧薄帽 (9)](boundary/collar-inversion.md)对有非固定短尺度聚点的切线给出反演前后两律在薄帽上的奇异性。仍缺上述比较的符号或混合律下的资料识别。

[分离端部 (1)–(4)](orbit/rim.md)把薄片真面误差改为逐点二阶。给定水平距离一，允许两高度任意不等，径向消去后费用至多为两高度乘积的常数倍。独立的[单尺度两段 (1)–(4)](boundary/interior-ball.md)将非固定聚点的反演检验限制在一根法线上的两段小窗。

**真面梯度**　[精确通量 (3)](orbit/envelope.md)给首态梯度的单调径向读数。[壳判据 (1)](orbit/shell.md)只需把这个读数和指定距离的磁二点相乘，按明确常数与带边系数平方比较。未证明反向上盖。该距离的选择和不预设磁幂的原因见[两核比较](orbit/geometric.md)。
