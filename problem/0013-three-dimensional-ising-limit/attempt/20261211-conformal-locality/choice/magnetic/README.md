# 磁响应与热响应的比较

* **目标**　[题面](../../../../problem.md)中三维临界最近邻自由态的方差归一整场律唯一性，即 Comparator C。
* **进展**　同一磁场长度以下的偶观测已有热首项和相对幂余量。热核沿坐标方向每一步严格增加，连接磁四点的负值对非退化四面体每条边严格递减。均为下列输入下的工作推导。
* **待补**　已比较不同真实外场下的同一微观尺度。仍缺两种测量半径上归一化后的变化系数比较，不能据此声称磁场切线唯一。
* **核验**　各证明给出原格及取极限的步骤，未作独立全文审查或形式化。引用[同端](../../ATTEMPT.md)和[唯一性端](../../../20261211-tangent-uniqueness/ATTEMPT.md)的工作稿，情况随上游稿件而变。

## 主结果

记 $G$ 为零场二点，$q_r=G(re_1)$，$g_r=\sqrt{q_r}$，$p_r=P(1,r)$ 是[原格热臂](../../../20261211-tangent-uniqueness/thermal/product.md)，$L$ 是[热首项泛函](../../../20261211-tangent-uniqueness/thermal/rank.md)。令 $A(x)=L(\sigma_0\sigma_x)$，$A_*(r)=q_r/p_r$。在齐次正场 $H$ 用单站磁化 $m(H)$、$s=(Hm(H))^{-1/3}$、$Q_H(x)=E_H(\sigma_0\sigma_x)$、$e(H)=Q_H(e_1)-G(e_1)$。所有半径比较中的格点取整不影响量级。

| 证明 | 准确范围 |
| --- | --- |
| [热首项](thermal.md) | $e(H)\asymp p_s$。半径 $r\ll s$ 内的偶读数在扣去 $e(H)L$ 后，误差至多 $C P(r,s)(r/s)^\eta$ 乘零场二范数。固定 $n$ 个分离磁点时可换成 $g_r^n$，由[分离热系数](../comparison/heat.md)给出相对误差 |
| [正场导数](derivative.md) | $H e'(H)\asymp p_s$。$Q_H'(x)=e'(H)A(x)[1+O((r/s)^\eta)]$，$r=\lvert x\rvert\ll s$。有限图上先证明 $H^2\lvert Q_H''\rvert\lesssim Q_H-Q_0$ |
| [高频带](band.md)、[逐点密度](density.md)、[任意方向](direction.md) | [正场谱](../../../20261211-tangent-uniqueness/scale/spectrum.md) $\Pi_H$ 除以单步损失 $k_H=e'(H)/(2m m')$，以及 $(\widehat G-\widehat\Gamma_H)/e(H)$，在 $\lvert k\rvert\asymp1/r,\ 1\ll r\ll s$ 同时逼近 $A$ 的正谱密度 $N(k)$。第 $j$ 阶导数误差至多 $C_j r^{3+j}A_*(r)(r/s)^\eta$。归一后在穿孔紧带上有小负阶矩，每枚固定非空光滑正带有相对幂误差。尚未断言每个单独动量的正下界 |
| [镜面扰动](strict.md)、[逐格增量](step.md) | 不预设尺度律。所有径向热核切线均有 $a'(r)>0$。$x_i\ge0,\ \lvert x\rvert=R$ 足够大时 $\Delta_i A(x)\asymp (1+x_i)A_*(R)/R^2$，单格增量仍保留正场热首项的相对幂误差 |
| [四点形状](shape.md) | 每枚实际磁切线的 $-\kappa_4$ 在任一非共面四点构形上，对六条边各自的偏导均严格负。固定其余五边。在非退化紧族上一致。未断言共面边界或所有高阶累积量同样严格 |

主输入是[热投影](../../../20261211-tangent-uniqueness/thermal/rank.md)、[两侧滑动幂](../../../20261211-tangent-uniqueness/thermal/wedge.md)、[Simon–Lieb 热下界](../../../20261211-tangent-uniqueness/scale/boundary.md)、[原格镜像奇增益](../../fold/vector.md)、[磁切线的分离解析性](../../stress/kernel.md)及各自引用的上游结论。核的径向性及四点形状还用磁切线欧氏不变性。四点严格性单独使用镜面方法，不依赖动量谱的单点估计。

## 选择的等价条件

| 证明 | 所需比较与未决项 |
| --- | --- |
| [单窗磁荷](window.md) | 一枚显式处处正 Schwartz 窗及一个远站。远磁化除以线性响应，在预定强度 $t_j=n_j^j$ 上的半径振荡为 $o(n_j)$ 等价于 C。多个任意强度远隔正源有可加误差，尚未得到振荡上盖 |
| [齐次弱场](uniform.md)、[稀疏奇阶](odd.md) | 在同一真实正场 $H=\exp(-\max(R,R'))$ 上用该窗的两个放大倍率，只比较任意无穷多个奇阶累积量除以均值及相应方差幂。全部所选比值差趋零等价于 C。用 Lee–Yang 正实部和离散正权，未证明实际比值趋同 |
| [相反倾斜](opposite.md) | 两份独立原格以各自参考方差定标。在相反方向固定正源下，若 C 不成立，和场的一个线性或单次正弦局部读数可出现至少 $ct^{a/(3-a)}$ 的均值，$a>1/2$。同格同权的对称性不能移到未归一的异格原自旋 |

## 双层运输

[硬报告](hard.md)逐对固定或合并，精确保留当时两站最大同翻概率。[唯一性端固定与合并](../../../20261211-tangent-uniqueness/transport/contract.md)也有此构造，并给出稀疏取样估计。[差场运输](distance.md)把[多尺度分解](../../../20261211-tangent-uniqueness/transport/tree.md)改为加权 $W_1$ 下界，允许原坐标反向翻号。有逐键次序的两张图上保留正费用差。不同格宽的临界原图一般没有逐键次序。未证明适应性报告前两层归一磁响应能保持足够共同部分。
