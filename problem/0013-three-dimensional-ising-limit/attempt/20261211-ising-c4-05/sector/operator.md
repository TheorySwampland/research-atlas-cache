# 对数纵带的极限算子与全部原子标记

**ising-05，Lacia，候选证明。** 使用[同窗原子比较 (1)](atom.md)及所列前件、t16x [窄带扩张 (2)–(7)](../../20261211-ising-kac-fold/path/strip.md)、[横轴外能量的交换](../../20261211-ising-kac-fold/path/multiple.md)、本端[角频前的真面投影 (1)](../boost/strong.md)。固定同一枚源切线，所有纵向宽度都在源坐标读取。记 $\mathcal H$ 为去掉真空的物理空间。

## 三个部分

沿任意 $\delta\downarrow0$ 的列固定自由超滤。置
$$
     J_\delta=D A^{-1/2}B_\delta^*,\qquad
     v=\frac{|x|}{\delta},\qquad
     u=\frac{|x|}{\delta\log(1/\delta)} .
$$
这里 $J_\delta$ 是 t16x 的真面标记等距，$x$ 为真面纵坐标。以 $J_\delta^*F(v,u,y)J_\delta$ 的弱算子超极限定义位置的正算子值测度 $Q$，两个非负坐标各作一点紧化，横位置 $y$ 在实轴。用连续函数先在紧化上取值，再用 Riesz 表示。横边际为 $G(dy)=\lambda(dy)$，由强极限及横向紧性得到，故在横向无穷点没有质量。三个互不相交部分是
$$
   Q_{\rm fin}:\ v<\infty,\ u=0,\qquad
   Q_{\log}:\ v=\infty,\ u<\infty,\qquad
   Q_{\rm out}:\ u=\infty .
$$
总和为 $G$，因为 $v$ 有界时只可能 $u=0$。中间部分允许 $u=0$，包括比一次对数增长慢但确实逃离固定倍窗的质量。

对每个 $\eta\in(0,1]$，存在 $c_\eta>0$ 对该切线和相应扇区的所有超极限共同有效，且
$$
   \boxed{\quad
   c_\eta \mathbf1_{\{\lambda(\{y\})\ge\eta\}}\lambda(\{y\})\,\lambda(dy)
       \ \le\ Q_{\log}(dy)\ \le\ \lambda(dy) .
   \quad}                                                          \tag{1}
$$
左边是原有交换谱上的乘子值测度，即 $c_\eta\sum_{y:w_y\ge\eta} w_y^2\delta_y$，$w_y=\lambda(\{y\})$。这次没有总能量或 $b$ 带限制。未断言 $c_\eta$ 可在 $\eta\downarrow0$ 时保持正下界。

## 光动量

三个部分各自与 $b$ 强交换。取源真面纵向平移 $\sqrt2\delta t$，搬回 $\mathcal H$ 为 $\exp(it(b-\delta^2a))$，按坐标约定取方向。它强趋 $e^{itb}$。平移使 $v$ 变化至多 $\sqrt2|t|$，使 $u$ 变化至多 $\sqrt2|t|/\log(1/\delta)$，横位置不变。故 $Q_{\rm out}$ 及其补的交换可用 $u$ 的连续窗直接证明。对有限 $v$ 的总量先用连续窗等于一于 $[0,R]$、在 $[2R,\infty]$ 为零、Lipschitz 常数 $O(1/R)$，先取超极限再送 $R$ 至无穷即可。最后用差得到中间部分的交换。

取 $\phi\in\mathcal H$，先限 $1\le b\le2$，且有任意大的固定物理能带。用[同窗比较 (1)](atom.md)于 $\psi=b^{-1/2}\phi$。该处 $C,K$ 在这次应用中可与源物理能量上限无关。具体选取 $s\in[1,2]$ 来代替原文上界 $\sqrt2 L$，$a,q,b_{\rm new}$ 的盒、各转移窗及一次对数常数都只依赖 $\eta$ 和这份 $b$ 带。目标能量 $(b+\delta^2a)/\sqrt2$ 对任一这样的固定源在充分小 $\delta$ 时小于三。故[探测器位置比较 (1)](comparison.md)可用统一的目标能带。源图范数和横频带的费用只进入逐波先取极限的误差，不进入主项系数。又
$$
       \left\|\sqrt{\sqrt2\delta}\, D B_\delta^* b^{-1/2}\phi
                          - J_\delta\phi\right\|\to0
$$
由 $\sqrt{b+\delta^2a}\,b^{-1/2}\phi\to\phi$。给固定 $R,K$ 的条带用连续闭包上盖，或用标量弱测度在闭集上的上极限，随后 $R\to\infty$。得到 (1) 在 $1\le b\le2$ 带的夹取，因为 $b\ge1$，且 $\{v=\infty,u\le K\}$ 包含于中间部分。去掉物理能量上限只需在这一 $b$ 带作普通范数逼近。

对于其余二幂 $b$ 带，使用平行推进 $V(r)$，$V(r)bV(r)^*=e^r b$。它保留 $G(dy)$，因 $H_g$ 与 $b$ 同权，由此也保留所有原子标记。按本稿方向，$B_\delta$ 把 $v_{\rm phys}$ 乘 $\delta^{-1}$，故 $B_\delta=V(-\log\delta)$，$J_\delta V(r)=J_{\delta e^r}$。把 $\delta$ 改成固定正倍只使两个紧化坐标各乘固定正数及一份趋一的因子，三个部分不变。因此将其它带搬到 $[1,2]$ 只会把超极限列改成另一列，主项系数不变。利用两边与 $b$ 谱的交换，按半开段正交求和即得 (1)。对横窗先用紧支连续非负测试，再按测度序延拓到 Borel 集。

## 加一份读出点

在位置标记的空间
$$
   \mathcal K=\int^\oplus
               \mathcal H_\omega\, d\sigma(\omega)\lambda_\omega(dy)
$$
保留原来的全部重数，以 $\iota$ 表常横槽嵌入。按 t16x [窄带扩张 (6)](../../20261211-ising-kac-fold/path/strip.md#在带标记的光向空间分出一份原子)对每个部分作提升。例如
$$
 \langle f\otimes\phi,\widetilde Q_{\log}(g\otimes\psi)\rangle
          =\int\bar f(y)g(y)\,d\langle\phi,Q_{\log}(dy)\psi\rangle .
$$
三份为正收缩，总和为单位。它们均与 $y$、$b$ 以及 $b\mathbf1_{\{z\ne y\}}\lambda(dz)$ 的全部有界读数强交换。最后一项可按该端[横轴外交换 (4)–(6)](../../20261211-ising-kac-fold/path/strip.md#与横窗外的光向能量对易)处理。在固定横分离的两窗内，纵坐标掩膜始终有共同上界，故可用该稿 (5) 后不要求纵向 Lipschitz 的证明。具体在远端部分有无穷纵向支撑时先乘原始 $x$ 的固定紧窗，余项因标记位置趋于 $x=0$ 而消失。取连续紧化测试传极限后再切三个部分。按横轴二幂小区间外的能量逐步取极限，即得整份外能量。于是也与 $e=b w_y$ 及 $w_y=e/b$ 强交换，$b>0$。没有假定这些正收缩本身就是投影。

由 (1) 在横向阶梯函数上逐块使用，
$$
   \boxed{\qquad
      \widetilde Q_{\log}\ge c_\eta w_y\,\mathbf1_{\{w_y\ge\eta\}},
      \qquad
       \ker \widetilde Q_{\log}\ \subset\ \mathbf1_{\{w_y=0\}}\mathcal K .
    \qquad}                                                        \tag{2}
$$
另有
$$
     0\le \widetilde Q_{\rm fin}
          \le \mathbf1_{\rm ac}\big(1-c_\eta w_y
                                      \mathbf1_{\{w_y\ge\eta\}}\big),
                                                                    \tag{3}
$$
其中 $\mathbf1_{\rm ac}$ 是 t16x [条件密度稿 (1)](../../20261211-ising-kac-fold/path/conditional.md)中给定位置与其余全部能量后，所标能量 $e$ 的绝对连续部分。该稿给 $\widetilde Q_{\rm fin}\le\mathbf1_{\rm ac}$，再用 (2) 与总量，全部涉及的乘子与正收缩交换，故得 (3)。

特别每一枚原子都必须有一份离开固定倍纵窗，哪怕条件能量有密度，或者只有它自己能被固定倍窗看见。此结果没有排除不同能量同时分布在三个部分的可能。若能证明中间收缩在原子标记上为零，即无位置原子。
