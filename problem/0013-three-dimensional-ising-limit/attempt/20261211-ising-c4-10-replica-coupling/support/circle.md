# 在角能流上解除同侧和分离限制

ising-max-10，Lacia。接 [两列之间 (1)–(3)](module.md) 的有限角向磁权、同向双光线及其候选前提，特别采用 07 [静止角标架 (1)、(2) 和强极限 (5)](../../20261211-ising-c4-07-radial-comparison/metric/shape.md)（blob cfdc1e92）、[圆周协变性 (1)–(7)](../../20261211-ising-c4-07-radial-comparison/metric/celestial.md)（00aacce1），用[单切线角能流](../../20261211-ising-c4-03-even-channel/outgoing.md)及 [02 的磁权版](../../20261211-ising-c4-02-entropy/ray/shape.md) 的同一约定。

## 结论

沿用上一页 $U_1=\mathfrak A l$、$U_2=\mathfrak A\bar h$ 及各复本的共同直和记号。$\mathsf P$ 是静止标架的归一化圆周能流。若有上一页 (1)，则对任意
$$
             \xi=(\xi_j)_j\in D_+ U_1,\qquad
             \eta=(\eta_j)_j\in D_+ U_2
$$
均有
$$
       \boxed{\qquad
       \sum_j\langle \eta_j,\mathsf P(d\theta)\mathsf P(d\phi)
                               \xi_j\rangle=0
              \quad\text{在 }S^1\times S^1\text{ 上}.\qquad}          \tag{1}
$$
特别，作用一次任意有界角窗后，两组所生空间相互正交。没有将两份角能流分别取静止零自旋压缩；使用完整的乘积。结论只在无穷远角能流上给出重合角与相反角的消去。

## 改用正频端的质量波

$T\to\infty$，取 $b$ 在正紧段，按质量窗 $f$ 支在正紧段作
$$
                   e^{-iT M^2/(2b)} f(M)\xi .
$$
这批波距 $\mathcal L_1$ 一致趋零。确实其对数质量 Fourier 变换在负频 $-t$ 集中于 $t\asymp T$，可先取光滑窗，对相位 $t\ell-T e^{2\ell}/(2b)$ 在上述带外分部。对每个 $t\to+\infty$，由上一页 (4) 的证明，若 $\xi=D_+u$ 且 $u\in U_1$，只须把质量标签改成 $(D_+-\bar\alpha e^{-\pi t}D_-)u$，所得长度频率即在 $\mathcal L_1$ 的像内，差一致趋零。第二槽对 $D_+U_2$ 同样。

故对两个横窗 $g,h$ 光滑紧支、同在开正半轴、支撑不交，上一页 (2) 给出
$$
 \sum_j\left\langle f_2(M)\eta_j,\,
       e^{iT M^2/(2b)}\mu(g(y/T))\mu(h(y/T))
                      e^{-iT M^2/(2b)} f_1(M)\xi_j\right\rangle
                        \longrightarrow0 .
$$
先在 $b$ 上作正紧带积分，允许任意有界权。由 07 位置强极限 (5) 的乘积版，右边检验的是无量纲位置 $\eta_{\rm pos}$ 上的
$g(My/b),h(My/b)$。真实位置乘子有共同上盖，$g,h$ 可用绝对可积的 Fourier 反演。两个质量窗及 $b$ 带任意，读数关于正比例连续，故可把比例取一。这里 $\xi_j,\eta_j$ 都是零静止自旋。

## 补齐其余方向

将 $\eta_{\rm pos}$ 换成 $y=\tan(\theta/2)$ 及权 $1+\cos\theta$ 下的 $\mathsf P$。上述检验给 (1) 的有号测度在同一开半圆内的不同两点附近为零。因为槽均为静止自旋零，该测度在同时转动下不变。任意两个不重合且不互为对径的点同在某一开半圆，故其余支撑只在 $\phi=\theta$ 及 $\phi=\theta+\pi$。

写这两条线上的测度为 $a(d\theta)$ 及 $b_*(d\theta)$。对第二坐标取总量，结果为零，因为 $\mathsf P(S^1)=I$，单自旋一次压缩为 Haar 测度，且两组标签相互正交，后者由上页 (2) 的单位读数及正频端逼近得到。因此 $a+b_*=0$。对第二坐标取一阶字符，因静止角能流的一阶方向矩为零，得 $e^{i\theta}(a-b_*)=0$。故二者皆零，证 (1)。

此处乘积有限复测度由交换正算子值概率在共同谱点上的乘积给出。一次压缩不能单独确定 (1)，补齐两条特殊线必须先知道其外的联合读数。
