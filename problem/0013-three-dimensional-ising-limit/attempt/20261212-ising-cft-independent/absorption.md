# 前向色散测度的全部吸收来自真实波包

取[高能实角核 (1)–(4)](angular.md)及[前向正测度](dispersion.md)。$s$ 为总能量平方，$I_n=\operatorname{Im}M_n$，$n$ 偶。以下等式先对每个 $s>4m^2$ 的紧内区间推导。则
$$
 \boxed{\begin{gathered}
      \int_J\sum_n(1+|n|)^k
                     (I_n(s)+|M_n(s)|)\,ds<\infty
            \quad(k\ge0,\ J\Subset(4m^2,\infty)),\\
       I(s):=\operatorname{Im}
              \mathscr M\big((s-2m^2)/(2m)+i0\big)
                    =\sum_n I_n(s),\qquad
       \int_{4m^2}^\infty \frac{I(s)}{s^3}\,ds<\infty .
 \end{gathered}}                                                    \tag{1}
$$
第二行从边缘分布成为局部可积函数。并且[色散 (1)](dispersion.md)中 $\gamma$ 在整个 $[0,\infty)$ 绝对连续，
$$
             \boxed{\qquad
                \gamma'(v)=\frac2{\pi v}
                   I\big(2m^2+2m\sqrt{m^2+v^2}\big),
                               \qquad v>0 .
                       \qquad}
 \tag{2}
$$
该处允许有更高粒子产生，未将 $I_n$ 全部当成弹性截面的平方。

## 先以正能量测试取角导数

这里正测试指非负光滑紧支函数 $\chi(s)$，支在阈值以上。取
$u_n=\int\chi(s) I_n(s)\,ds\ge0$。由[角核的最后一节](angular.md#将两种分布坐标对齐)，在前向邻域，分布
$U(\varphi)=\sum_n u_n e^{in\varphi}$
是光滑函数。用圆上的热核，或一枚偶小窗与自身卷积所得的非负 Fourier 乘子作逼近单位，得到
$$
                       \sum_n u_n=U(0).
$$
例如选归一的非负实偶小窗，自卷积的 Fourier 系数在 $[0,1]$ 中逐个趋一。先 Fatou 得有限和上盖，再支配收敛即得相等。对 $(-\partial_\varphi^2)^k U$ 的 Fourier 系数同样非负，故任意偶次角矩有限。由[部分波收缩 (3)](angular.md)及 Cauchy，
$$
     \int_J\sum_n (1+|n|)^k|M_n(s)|\,ds
       \le C_{J,k}
          \left(\int_J\sum_n(1+|n|)^{2k+2} I_n(s)\,ds\right)^{1/2}.
$$
于是 (1) 第一行成立。角级数在几乎处处能量为光滑函数，在 $J$ 上以 $L^1(ds)$ 计有各阶一致角界。它与[原角分布 (1)](angular.md)的测试配对相同。因前向处两种变量的限制已有证明，故 $U(0)$ 正是 [Breit 稿 (4)](breit.md)中全格 $\mathscr M$ 的虚部边缘配 $\chi$。这证明第二行首式。实部也同样按绝对可积角级数识别。

尤其对固定足够小的实负动量转移 $t$，在 $s\ge s_0>4m^2$ 的物理域有
$$
          \operatorname{Im}A(s+i0,t)
              =\sum_n I_n(s)\,
                   T_{|n|}\left(1+\frac{2t}{s-4m^2}\right),
             \qquad
             |\operatorname{Im}A(s+i0,t)|\le I(s),
 \tag{3}
$$
$T_j$ 是 Chebyshev 多项式。用镜像 $I_n=I_{-n}$ 和[前向角识别 (2)](angular.md)。此式在一切紧内段上可对 $t=-h^2$ 的每个固定 $h$ 使用，这是因为角级数的积分绝对收敛及连续性给同一联合分布，再按连续的一参数分布族逐点认同。

## 全切口的权

按[零端密度计算 (5)](momentum.md)，$w\to-i v$、$v>0$ 时，$H(w)$ 的实部边缘给 $\pi\,d\gamma/2$。同一计算在任意远离零的紧段按分布适用，不需预设 $\gamma$ 有密度。[右半面换元](dispersion.md#从切口上的收缩进入割域)给
$\operatorname{Re}H(0^+-i v)= I(2m^2+2m\sqrt{m^2+v^2})/v$，
由第一节为局部可积。得 (2)，再用[无原子 (1)](no-atom.md)排除零端。由 $\int(1+v^2)^{-1}d\gamma<\infty$，在大 $s$ 处可将 $v$ 与 $s$ 以固定倍比较，Jacobian 也有正上下界，于是 $\int^\infty s^{-3} I(s)\,ds$ 有限。小能端由[零端 (5)–(6)](momentum.md)给出。得 (1)。
