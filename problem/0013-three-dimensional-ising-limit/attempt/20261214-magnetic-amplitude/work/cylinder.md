# 一份磁四点的圆柱谱能否排除首阶磁修正

用 C、非高斯固定端 $Q$、[径向传递][sphere]、[低谱识别][spec]、[偶热首项][heat]及[热臂严格幂][wedge]的候选输入。归一 $\langle \sigma(x)\sigma(y)\rangle=|x-y|^{-2\Delta}$，$1/2<\Delta<3/4$。最低非真空偶维数为 $d_\epsilon>2\Delta$，球面径向生成元有离散有限重数谱。记 $E$ 为维数三偶初级标量空间，$c\in E^*$ 为[两磁系数](contact.md)。本页试图直接从固定端排除 $\|c\|>0$。若证成，按[有限阶归约](jet.md)，至少在[横面四次对数值有限](layer.md)时，即使有多个边际方向也有纯幂，因为只剩 $O(|x_j|^2)$ 的增益。

## 零角动量

取单位向量 $e$，$d\omega$ 为球面概率面积，$t>0$。把无穷远磁点按 $\lim_{L\to\infty} L^{2\Delta}\sigma(Le)$ 读取，定义
$$
 \begin{aligned}
   V(t)&=\int [2\cosh t-2(e\cdot\omega)]^{-\Delta}\,d\omega,\\
   H(t)&=e^{-\Delta t}\int
      \langle\sigma(\infty)\sigma(e)\sigma(e^{-t}\omega)\sigma(0)\rangle
                                                                  \,d\omega,\\
   K(t)&=2\cosh(\Delta t)+V(t)-H(t).
 \end{aligned}                                                       \tag{1}
$$
$K$ 恰是这两枚固定磁点下的负四阶累积量，另两点已换到圆柱单位。三个函数都作偶延拓。令 $d$ 遍历球面上磁翻号偶、空间正交群不变的能级，$a_d$ 为 $\sigma(e)\sigma(0)$ 在该能级的模方，按径向内积读出。则
$$
 \begin{aligned}
 V(t)&=\sum_{k\ge0} v_k e^{-(\Delta+2k)|t|},
   \qquad v_k=\frac1{2-2\Delta}{2-2\Delta\choose 2k+1}>0,\\
 H(t)&=e^{\Delta|t|}+\sum_{d>0}a_d e^{-(d-\Delta)|t|},\\
 K(t)&=e^{-\Delta|t|}+V(t)-\sum_{d>0}a_d e^{-(d-\Delta)|t|}.
 \end{aligned}                                                       \tag{2}
$$
真空项的系数为一。第一行直接积 $e\cdot\omega$，展开 $(1\pm e^{-|t|})^{2-2\Delta}$。第二行可把两组磁点分别预测到中间两个球面，再用反演与正交投影，如[球面谱和第 2 节][sum]。中间留出正时间使两边代表均为二次向量，因而对任意 $t>0$ 级数收敛。球面平均只留下标量。维数三处不含标量后裔，见[低谱识别][spec]所用的初级态输入。由[三点式](contact.md)，
$$
                           a_3=\|c\|^2 .                            \tag{3}
$$

另有两条具体的正性。由 Lebowitz 和[矩阵场序 (7)][matrix]，
$$
                         K(t)\ge0,\qquad [K(t_i-t_j)]_{ij}\succeq0.
                                                                        \tag{4}
$$
确实固定原点和远点，把有号读数放在各个同心球面，每层乘自身半径的 $\Delta$ 次方，球面均取概率平均。先作光滑壳和固定两端的正光滑磁窗，通过零场四阶矩阵不等式，然后送两端至点及无穷远。伸缩、旋转给出只依赖对数半径差的核。若球面半径重合，先对两层作薄壳平均，Wick 上盖中的 $|x-y|^{-2\Delta}$ 在二维上可积，球面趋近时积分仍一致可积，故 $K$ 在零点连续。$H\le2\cosh(\Delta t)+V$ 还给 $\sum_{d>0}a_d<\infty$。故 $K$ 可积。


## 频率上的约束和一个实数检验

(4) 的第二项在 Fourier 侧给出真正的不等式
$$
   \sum_{d>0} \frac{(d-\Delta)a_d}{(d-\Delta)^2+\xi^2}
      \le \frac{\Delta}{\Delta^2+\xi^2}
         +\sum_{k\ge0}\frac{(\Delta+2k)v_k}{(\Delta+2k)^2+\xi^2},
                           \qquad \xi\in\mathbb R .                \tag{5}
$$
它不要求逆协方差有逐项符号。另一方面，写 $b_*=3-\Delta$，固定任意步长 $h>0$，令 $q=e^{-h b_*}$。以
$$
       \sum_l p_{m,l}X^l=X[1-(X-q)^2]^m
$$
定义一份有限实表，就有对某个 $\eta>0$，
$$
          \boxed{\displaystyle
          \sum_l p_{m,l} K(lh)=-q\|c\|^2+O(e^{-\eta m}).}          \tag{6}
$$
在 (2) 逐项代入。$b_*$ 严格介于 $\Delta$ 和 $\Delta+2$ 之间，故真空列在 $q$ 处没有质量。其它不等于 $q$ 的谱点与 $q$ 有正距离，包括积聚到零的尾部。所有系数绝对可和，得到 (6)。因此对某一固定步长，只要能证左侧的上极限非负就够。系数可能很大，不能先在未知误差的原格读数上放大 $m$，应先取固定端再取 $m$。每个 $l$ 都严格正。

## 为什么正好在三

定义双边变换 $\mathcal V(z)=\int_{\mathbb R} e^{zt} V(t)\,dt$ 及 $\mathcal K(z)$，先取 $|\Re z|<\Delta$。两者由 (2) 亚纯延拓，另有
$$
 \mathcal V(z)=\frac{\sqrt\pi\,\Gamma(3/2-\Delta)}{4\Gamma(\Delta)}
   \frac{\Gamma((\Delta+z)/2)\Gamma((\Delta-z)/2)}
        {\Gamma((3-\Delta+z)/2)\Gamma((3-\Delta-z)/2)}.             \tag{7}
$$
事实上左侧是 $(4\pi)^{-1}\int_{\mathbb R^3}
|x|^{z+\Delta-3}|x-e|^{-2\Delta}\,d^3x$。令 $p=(3-\Delta-z)/2$，把两幂写成参数 $s,t$ 的 Gaussian 积分，积 $x$ 后得到
$$
 \frac{\sqrt\pi}{4\Gamma(p)\Gamma(\Delta)}
       \int_{s,t>0}\frac{s^{p-1}t^{\Delta-1}}{(s+t)^{3/2}}
                             e^{-st/(s+t)}\,ds\,dt .
$$
用 $s+t$ 和 $s/(s+t)$ 积得 (7)。在 $b_*$ 处 $\mathcal V$ 有简单零点，且 $\mathcal V(z)=-d_*(b_*-z)+O((b_*-z)^2)$，$d_*>0$，因为 $\Gamma(\Delta-3/2)<0$。故
$$
   \boxed{\displaystyle
     \lim_{z\to b_*}(b_*-z)^2
                    \frac{\mathcal K(z)}{\mathcal V(z)}
                    =\frac{\|c\|^2}{d_*}.}                          \tag{8}
$$
这解释了磁逆协方差为什么会对维数三产生额外一阶极点。此处只是圆柱时间上除去一份磁协方差的变换，不能把它当成已经满足反射正性的局域场。


## 非负与反射正的差别

把[一腿符号问题][source]放到这里时，要注意即使已经得到除法后圆柱核在每个时间非负，配合 (4) 也不够。给出一个只检验上述必要条件的模型。选 $2\Delta<d_0<2\Delta+1$，令 $a_0=d_0-\Delta$。取 $m_0,m_1>0$，$m_0+m_1=1$，设 $a_1=b_*$，
$$
       K_{\rm test}(t)=
             2e^{-\Delta|t|}-\sum_{i=0}^1
                      \frac{2\Delta m_i}{a_i}\,e^{-a_i|t|}.          \tag{9}
$$
相应 $H$ 由 (1) 反解。其非真空谱全为正，第一能级 $d_0$，还含 $a_3=2\Delta m_1/b_*>0$ 和以 $2\Delta+2$ 起的 $V$ 余列。由于 $a_i>\Delta$，$K_{\rm test}>0$，原点一阶导数为零，且
$$
   \frac{\mathcal K_{\rm test}(i\xi)}{\mathcal V(i\xi)}
       =\frac1{(\Delta^2+\xi^2)\mathcal V(i\xi)}
                \sum_i\frac{4\Delta m_i(a_i^2-\Delta^2)}
                              {a_i^2+\xi^2} .                       \tag{10}
$$
故有 (4)、(5)。而 (10) 还确实是非负时间核的 Fourier 变换。记 $s=\xi^2$，第一因子的分母为
$$
             2\Delta+\sum_{k\ge1}2v_k(\Delta+2k)
                           \frac{s+\Delta^2}{s+(\Delta+2k)^2}.
$$
先留有限项。每项分式是常数减正常数除以 $s+\lambda^2$，故这个分母的负 $t$ 倍取指数后是非负有限测度的 Fourier 变换，$t>0$。直接展开指数，使用 $(\xi^2+\lambda^2)^{-1}$ 对应非负双边指数核。再将指数对 $t$ 从零积到无穷即得第一因子，与 (10) 正和相乘仍对应非负测度。撤截断时全部乘积均由 $C/(1+\xi^2)$ 支配，Fourier 逆变换一致收敛，得正性。

(9) 仅检验径向正谱、热首项、两种正性和磁除法后的逐点非负，不构造 Ising 态，也没有实施完整共形块及交叉对称。不能从中提取实际 $Q$ 的例外谱，更不能把 (10) 当作已证的有限图逐项符号。下一步需要使用不同角阶或实际 Markov 条件。仅为得到径向非负而去证明全部有限图的逆符号，不能单独堵住 (8)。

[sphere]: ../../20261211-conformal-locality/radial/space.md
[spec]: ../../20261211-ising-c4-07-radial-comparison/spectrum/value.md
[heat]: ../../20261211-tangent-uniqueness/thermal/rank.md
[wedge]: ../../20261211-tangent-uniqueness/thermal/wedge.md
[sum]: ../../20261211-conformal-locality/choice/spectrum/sum.md
[matrix]: ../../20261213-bridge-entropy/work/matrixghs.md
[source]: ../../20261211-c4-06-exterior-response/inverse/equivalence.md
