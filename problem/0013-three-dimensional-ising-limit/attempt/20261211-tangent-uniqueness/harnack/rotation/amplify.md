# 随阶数增长的欧氏小球代表

Lacia，t16v。用[整壳观测 (1)](observe.md)、[硬点 (1)–(6)](hard.md)、07 [能量截断 (1)–(4)][weight]及其所列候选输入。在 07 [反向推进 (1)][small] 的位置补一份定量替换。可以多付硬横频的任意小固定正幂。高阶对象只取正次相对频率导数。

## 结论

任给 $0<\epsilon<1$，存在共同 $C_\epsilon,B$。沿用[硬点稿](hard.md)的 $T_{m,Q},P_4$，对 $m,N\ge1$、$Q\ge Q_0$，有球心高度二、半径至多 $1/2$ 的欧氏有界读数 $B_{m,Q}$，真面预测记为 $z_{m,Q}$，满足
$$
 \boxed{\begin{aligned}
     \|P_4(T_{m,Q}-e^{2A} z_{m,Q})\|
             &\le \exp(C_\epsilon(1+m+N)^B)Q^{-N},\\
    \|B_{m,Q}\|_\infty+\|\mathcal R B_{m,Q}\|_\infty
             &\le \exp(C_\epsilon(1+m)^B)Q^\epsilon .
 \end{aligned}}                                                     \tag{1}
$$
$\mathcal R$ 为水平旋转导数。$e^{2A}$ 只在所取输出带上读。反号横频同样成立。这一步未使用 t16y 全角阶的常数关于 $m$ 的任何增长假设。所用 07 的复扇区只需一处固定复圆盘的上盖。

## 投到圆壳

取 $\xi=\epsilon/8$，$\rho=Q^{-1+\xi/(m+2)}$，$F=F_{m,Q,\rho}$ 如[硬点 (1)](hard.md)。取 $Q_0$ 使 $3\rho<1/128$，采用该稿半径 $2\rho$ 的球外条件代表。绕横轴 $y$ 旋转 $(\tau,x)$ 平面时，$\mathfrak n$ 是特征向量，$\chi$、$e^{iQy}$ 及 $X(0)$ 不变，故 $F$ 乘一个相位。具体在球外一切测试上由欧氏张量协变得出，球外条件代表的唯一性给二次向量上的等式。因此沿[整壳稿 (1)](observe.md)所需的斜半空间读取 $F$，二次范数与同距离的普通时间半空间相同。这里没有对水平旋转也假设同一角频率。

用该稿 $a=3\rho,\ d=m+2+\beta$，$R=1/32$。由[硬点 (3)、(6)](hard.md)得
$$
                 L_F(1/32)\le e^{C_\epsilon(1+m)^B} Q^{2\xi}.
$$
$3\rho\le s\le12\rho$ 段只用 (6) 和普通范数。按[开壳分隔][open]，这个投影可替换为只读半宽 $1/24$ 内的方壳读数。再按[固定倍分块赔率][odds]，其给定半径 $1/4$ 以外全部资料的条件均值有上确界上盖
$$
       \|\Pi_{\{|z|>1/4\}}F\|_\infty
                          \le e^{C_\epsilon(1+m)^B} Q^{2\xi}.
                                                                    \tag{2}
$$
此处 $|z|$ 是欧氏半径。令 $B_{m,Q}$ 为这个投影移到高度二。圆壳分隔使它只读所需小球，见 t16w [球壳分隔][sphere]及[外侧代表 (2)][point]。与整张真面读数配对不变，因此 (1) 首项由硬点 (2) 给出。

## 水平导数插值

以 $R_\theta$ 表水平旋转，$P$ 为 (2) 的圆壳投影。则 $R_\theta P F=P R_\theta F$，由 (2)，对全体 $\theta$ 其上确界有同一较小上盖。另有粗界
$$
       \sup_\theta\|\partial_\theta^l P R_\theta F\|_\infty
            \le e^{C(1+m+l)^B}Q^{2m+2}\rho^m g_X(\rho)
                                             (1+Q\rho)^l .          \tag{3}
$$
将插入的坐标旋回，微分只作用在动量方向、应力极化与 $m$ 次多项式上。第 $l$ 次导数按乘积律至多多付 $e^{C(1+m+l)^B}(1+Q\rho)^l$，再用[硬点 (5)](hard.md)。这可在任意外部一次可积测试上验证，并用多一阶余项确认上确界的差商极限。特别无需微分任何外部记录。右端至多
$e^{C(1+m+l)^B}Q^{m+2+\beta+2\xi+l\xi/(m+2)}$。

对 $l\ge2$ 及任意有界光滑标量函数，若函数与 $l$ 阶导数上盖分别为 $D_0,D_l$，则一阶导数上盖可取
$$
           e^{C(l+1)^2} D_0^{1-1/l}D_l^{1/l}.
$$
确实在任一点前向用间距 $t$ 的等距 $l$ 节点，Taylor 展开到 $l-1$ 阶，Lagrange 插值多项式在首节点微分的系数绝对和至多 $e^{C(l+1)^2}/t$，余项至多该系数和乘 $(lt)^l D_l/l!$。取 $t=(D_0/D_l)^{1/l}$，零值用逼近。对一次可积测试配对应用即可。选 $l=\lceil(m+4)/\xi\rceil$，由 (2)–(3)，$Q$ 的指数至多
$$
           2\xi+(m+2+\beta)/l+\xi/(m+2)<\epsilon .
$$
其他费用在 (1) 的指数内。得第二项。

**界限。** 若不允许任何 $Q$ 正幂，仍须另付角阶常数。这里的 $\epsilon$ 先固定，只对阶数和频率一起取量。上游的单磁分裂和实角比较未逐篇复核。

[weight]: ../../../20261211-ising-c4-07-radial-comparison/pole/weight.md
[small]: ../../../20261211-ising-c4-07-radial-comparison/pole/small.md
[open]: ../../box/markov.md
[odds]: ../../box/posterior.md
[sphere]: ../../../20261211-conformal-locality/radial/space.md
[point]: ../../../20261211-conformal-locality/local/point.md
