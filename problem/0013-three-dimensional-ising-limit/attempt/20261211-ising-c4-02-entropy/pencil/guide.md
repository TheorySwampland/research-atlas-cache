# 角振幅的上下界与角概率的约束

ising-02，Lacia。目标为[完整 Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。本组工作在 02 [回归平衡测度](../balance/return.md)及其增广网候选输入下研究反证分支，允许中心总质量无穷。下列一般结论也可取有限剪切谱的伸缩不变概率。各页另列附加前提。没有另作数值试验。

## 首要结论

$N=\mu(1-e^{ix})Z$，$U_p=\mathscr R(p)N_p$，$B=\langle Z,N\rangle$，$J=\|\mathsf M N\|^2$，$Q_*$ 用[全轨道导数稿](../infinite/speed.md)定标。记 $H=1+\mathsf M^2$，$\mathcal V$ 为其型域，$d=-u_\ell(1)/2$，$W=\mathscr R(1)U'_1-2\mathsf M^2 H^{-1}N$。有条件结论
$$
    \boxed{\quad
       \|W\|_{\mathcal V}^2=6Q_*-J-4\|\mathsf M H^{-1/2}N\|^2,
       \qquad
       \|W\|_{\mathcal V}^2\asymp Q_*\asymp J\asymp B\asymp\|d\|^2 .
    \quad}
$$
比较常数不依赖剪切谱量或模型。没有从这些同阶式证明 $d=0$。若需核验上游，最需要独立审查的是 [07 压力式 (4)](../../20261211-ising-c4-07-radial-comparison/wave/pressure.md#单个常数控制所有测度多项式)在[有限中心窗](density.md#带号转动式的中心窗)内、再传至整个不变测度的步骤。只取不变概率时可直接使用 07 原式。

* [上盖 (1)–(9)](upper.md)给 $U_p$ 图值解析的共同半径，进而 $6Q_*+J\lesssim\|d\|^2$。这一步不用角压力，主要输入是[真实指数波的扣除](../infinite/free.md)。再由[单径向压力 (6)](source.md#所需的二阶矩一致紧性)得 $B\gtrsim\|d\|^2$。
* [下界 (1)](lower.md)证明 $\|W\|_{\mathcal V}^2\gtrsim\|d\|^2$。若 $W$ 很小，[自旋一检验](spin.md)要求归一角振幅的均值有正量的静止自旋一。[低动量比较](source.md)经有限传播测试却要求该分量消失。下界稿不依赖上盖稿的高阶递推。
* [半平面 (1)–(4)](strip.md)将去相位波延到 $\Re p>0$，图范数在单位模长环上至多 $C(\Re p)^{-9/2}\|d\|$。因此在质量对数的每个二幂频率带有全宽 Mellin 估计。[单零槽 (1)–(2)](axis.md)给 $F(p,0,\mp q)$ 在比值对数的整条带解析性和统一半阶端点模。
* [紧剖面 (1)、(6)](window.md)给 $\mu(g)Z$ 的临界角阶 $5/2+l$，其中 $l$ 为 $g$ 在位置上的消矩数。对完整质量图给小阶尾，对低于一阶质量和带对数损失的一阶质量给临界可积性。另有位置与自旋异号的向量密度。这里读 $Z_0$，不可与 $Z_1$ 上的[固定压力远角渐近](../audit/fixed.md)混用。

## 角概率

* [带号自旋 (1)](derivative.md)的第一式与 08 [径向一槽](../../20261211-ising-c4-08-even-spectrum/rotation/radius.md)同期独立相同。取 $Cd=0$ 时使用真实三半阶方向。[合成投影 (1)–(2)](density.md)去掉该假设和剪切谱有限条件，给出 $d$ 方向角边缘的加权平方可积密度。[伸缩模 (1)–(2)](modulus.md)给对数平移的增量估计。
* [联合读数 (2)–(3)](mark.md)对角读数空间的任意标准正交系给联合平方和。其 (6) 也独立给出固定一列的定性密度。[倾斜 (1)–(5)](tilt.md)给有限点数最高层的局域化权重 Fisher 信息和纯二原子的全轴估计。
* [导数投影 (1)–(6)](score.md)中 $\Pi$ 是位置乘子循环图投影，$\beta$ 是[高角尾的原子质量标记](../review/joint.md)。$\Pi W=0$ 恰等价于 $\beta$ 均匀。$J=B$ 时 $\|\Pi W\|_{\mathcal V}^2$ 与二原子对数位置律相对于 $\operatorname{sech}(t)dt/\pi$ 的 Fisher 信息可比。$W$ 的非零性不排除 $\Pi W=0$。
* [比值 (1)–(2)](ratio.md)给异号位置对数比值的统一非退化，特别对任意固定 $0<\delta<1$，$\beta([0,\delta])+(J/B-1)\gtrsim_\delta1$。该推论也允许条件概率含弥散部分。

## 有限剪切谱与角铅笔

本节用 $\|d\|=1$，$D$ 为重标后的单偏振剪切系数。以下的 $C$ 指角联络。

* [不对易实例 (1)](obstruction.md)在 08 的既有调权模型上验证[伸缩积分式](../balance/virial.md)的标量条件与局部方程，同时 $J=9B/8$。所以只凭这些条件不能证明 $J<B$。该模型已经被完整换轴的质量分辨条件排除，不是实际切线。
* [零自旋 (1)–(3)](scalar.md)与[真实剪切 (1)](shear.md)在 $Cd=0$ 下给 $a_0>1/3$ 和 $D>4$ 及更精确的联合界。此处必须使用含横反射的自伴换轴，早稿省略反射所作的内积交换已撤销。
* [定量二原子排除 (1)](gap.md)在 $Cd=0$ 下给 $J/B-1\gtrsim D^{-11}$。[偏差 (1)](defect.md)去掉此前提，给 $\eta=\|Cd\|_{\mathcal V_A^*}\gtrsim D^{-1/2}$ 或 $J-B\gtrsim D^{-11}$。这两条没有给出相反方向的上界。
