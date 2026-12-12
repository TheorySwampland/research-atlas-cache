# 从二次位置首态到磁场的选择

固定题定原格和[完整 C](../../../../../../../Lean/constructive-qft-comparator/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。以下均为数学工作稿，逐篇列出上游，未全链独立核验，未形式化。**仍未证明 C。**

## 主要判据

在每枚实际切线各自的真面磁迹上，$P_t=e^{-tA}$ 是法向预测，$D^*D=A$，$v$ 是二次位置生成元 $B=D^*(1+|y|^2)D$ 的单位递增非真空首态。记 $J_i$ 为自伴推进，$\partial_i$ 为移动支撑的水平导数。

* [全律选择 (1)–(4)](selection.md)把 C 化为 $\|J_1v\|\|\partial_1v\|\le\langle v,A v\rangle/2$。反向不等式无条件成立。待证的是两向量线性相关。
* [推进与两中心 (2)–(4)](boost.md)给算子域及比例正确时的全部首态配对。[比例 (1)–(7)](ratio.md)排除比例不正确。水平平移的解析性和 07 建议的轴上负时间半宽给固定长宽比 $k\ge1$。当 $k>1$，同一零水平动量谱的两端同时要求 $b_0-d_0/2\ge a$ 及 $b_0-d_0/2\le2b-1$。$a,b$ 为原格两端滑动指数，故矛盾。07 核过指数及局部半宽，05、t16y 分别核过后一步和推进号差。只算抽核。05 [正质量单粒子](../../../20261211-ising-c4-05/boost/massive.md)是删去临界输入后的反例。

## 远区与紧性的边界

[整个远区的时间平移 (1)–(2)](remote.md)给任意角度并集的外域代数估计。[相位积 (1)](infrared.md)与[自旋零版本 (1)](../../harnack/rotation/soft.md)解释了为什么排掉零能仍可能遗留多个相隔很远的低能层。对[经典欧氏角模 (3)](../../harnack/rotation/classical.md)则有强结论。反测未同时构造满足两楔条带条件的算子。

## 首态平均的无条件入口

这里的无条件只指不用上节的等号。核心联合结果是 07 [磁归一 (1)–(2)](../../../20261211-ising-c4-07-radial-comparison/exterior/record.md)，本端[强局部性](compact.md)和[平移平均](../../harnack/rotation/window.md)。任一固定正面窗下的首态平均按自身二次范数定标，半径降到零时一致趋于相应磁迹。对固定正物理时间的点预测也成立。这不等于每枚固定正半径的首态已是该高度磁点。

1. [递增楔实空间 (1)](cone.md)用带平方根重采样投影的交换子和孔上两条件律的 FKG。仅有楔实空间条件并不提供经典面支撑。
2. [一孔 (2)、(6)](hole.md)用同一正号和共同场的清洁中转，将弱极限的局部性变为任一固定孔的二次误差消失。再用[二次位置权的远端 (1)、(3)](tail.md)、[两时刻外部 (1)](../stationary/exterior.md)及[平方尾 (2)](../../harnack/rotation/count.md)得[跨切线强收敛 (2)](compact.md)。
3. 07 [一次位置误差 (3)](../../../20261211-ising-c4-07-radial-comparison/exterior/boundary.md)将小半径首态平均的弱极限放入楔标准实空间。该页与本端推导相同，直接引用。短时间条件可用 07 [纪录法](../../../20261211-ising-c4-07-radial-comparison/exterior/time.md)，也可用本端[单磁窗](../stationary/probe.md)和[短时间](../stationary/short.md)，或[三面预紧](../../harnack/rotation/compact.md)和[最坏尺度](../../harnack/rotation/window.md)。后两组已有交叉顺读，尚未独立通审。第一、二组无需先接受第三组的一般预紧。
4. 另一条未证的充分条件是 07 [首态射线 (1)](../../../20261211-ising-c4-07-radial-comparison/pole/transport.md)。两种判据的共同出口为 t16y [正高度磁点 (3)](../../../20261211-scale-rigidity/lacunary/pole.md)、07 [尺度固定点选择](../../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)与既有量词归约。
