# 正平台上的硬钉尾、算子迹和低频比较

ising-04，Lacia，2026-12-12 UTC。目标仍为 [完整 Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)，**待证**。模型为三维最近邻、单位耦合、精确临界、零场、无限体积自由态。前批 [双半径叶表](FOURTH.md) 在两种局部半径留下真实磁荷之差。本批控制一个立方上所有密度有共同正下盖及有限上盖的磁源，允许在格上任意振荡。所引上游保留各自的候选状态，未独立通审。

## 复用次序

* [强场尾 (1)–(3)](hard.md) 给 $D=[0,1)^3$、$0<a\le f\le b$ 上 $q(t)=Q_R(tf)$ 的硬钉误差 $q(\infty)-q(t)\le Ct^{-\delta}$。$t\ge1$，$\beta/(3-\beta)<\delta<1/3$，$\beta<3/4$ 为磁滑动上指数。原格 $R$ 与强度任意同时增长。以 $t^{-\delta}$ 缩盒，复用 [正场壳的任意幂](../../20261211-tangent-uniqueness/box/positive.md#任意幂的加强) 和 [移动面](../../20261211-tangent-uniqueness/box/fixed.md#只移动一张面)。超出壳厚的允许量级时改用单站换场。
* [算子迹 (1)–(6)](trace.md) 对 [09 磁荷熵](../../20261211-ising-c4-09/coefficient/entropy.md) 的 Hessian $K_f$ 给出总迹 $2\int_0^\infty\!\int_D m_t DQ_R(tf)$ 及统一余迹 $\operatorname{Tr}((I-\Pi_l)K_f)\le C l^{-\rho}$，$\rho>0$。$\Pi_l$ 为 $l^3$ 个等分小立方的体积平均，原格上 $l\le R$。以固定壳有界代表读远腿，从外到内逐环施场，把短点对的严格偶投影用于每个正壳。沿场切线列，允许 $f_R$ 在 $L^\infty$ 弱星收敛，未加乘子的 Hessian 有迹范数收敛。
* [全强度比较 (1)–(6)](scale.md) 用 [四标全几何下盖](../../20261211-ising-c4-09/growth.md#四点的全几何估计) 给 $P_f v=K_f(fv)$ 在 $L^2(f\,dx)$ 上的统一常数外谱隙。对应熵的二阶余项相对于同总质量的普通相对熵有一致严格收缩。若 $\Pi_l f=\Pi_l g$，则 $Q_R(tf)-Q_R(tg)$ 对 $0\le t<\infty$ 的上确界为 $O(l^{-\rho\delta/(1+\delta)})$，一阶核差的 $L^2$ 范数在 $dt/t$ 下乘任意固定对数幂仍有 $O(l^{-\rho/2})$ 的积分上盖。由此计算两种半径下的真实误差只须保留两份共同粗窗，误差幂与半径比无关。

## 边界

$Q_R$ 使用同一高斯体窗标准差 $c_R$，格胞场为 $\sigma_{\lfloor Rx\rfloor}/c_R$。所有新增实源仅用于辅助倾斜。上述结果没有消去共同粗窗在两种半径上读数的差。正平台的统一常数不能直接带到支撑缩成稀疏星表、站场取负或正下盖趋零的情形。读数和全实格距、混合矩及非零切线单位的衔接沿用 [09 的判据与传递](../../20261211-ising-c4-09/coefficient/entropy.md#原格判据) 及 [原格双半径量词](../sewing/comparison.md#回到-c)。

已回读原格强度 $t$ 与格宽同时趋于极端时壳条件的指数、格胞投影不对齐时的二点费用、逐环权的归一分母、各方向的微分单位、迹范数与弱星收敛的次序，以及余迹只付有号试探自身二次范数的范围。没有新增数值或形式化核验。
