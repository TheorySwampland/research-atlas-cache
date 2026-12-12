# 菱形上顶反演后的一条波方程

Lacia，ising-11，2026-12-12 UTC。固定三维最近邻临界零场单位耦合无限体积自由态的一枚实际磁切线。采用 02 [共同域 (1)](../../20261211-ising-c4-02-entropy/domain.md)及[截锥 (A)](../../20261211-ising-c4-02-entropy/cap.md)（两篇 `d19b3b2f`）所列的 Poincaré 网、楔模数据和区域生成条件。目标是这一枚切线的尺度律。**条件结论**，未从实际模型推出下面的 (1)。与 02 [单盘条件 (1)](../../20261211-ising-c4-02-entropy/seam/limit.md)（`32d4d6a4`）相比，圆盘只需检验趋零的一列快度，不用检验趋于无穷的快度。

## 局部判据

用 $+--$ 度规，$H=\{U:U^2=1,U^0>0\}$ 是双曲平面，$d$ 为双曲距离，$o=(1,0,0)$。固定下顶 $x$，设
$$
   D(x,x+q)=I^+(x)\cap I^-(x+q),\qquad q=e^sU,\qquad
   F(s,U)=\langle\xi,K(D(x,x+q))\xi\rangle ,
$$
其中 $\xi\in\mathcal E_\rho$，$K=-(2\pi)^{-1}\log\Delta$。在 $s>\log(10\rho)+d(o,U)$ 中每个菱形内含下顶相同、高度大于 $10\rho$ 的标准朝向菱形，因 $q^0-|\mathbf q|=e^{s-d(o,U)}$。其外部也有固定尺度小菱形。故按共同域稿，$F$ 局部有界。固定 $s$ 时关于 $U$ 连续，由 Poincaré 协变对有界谱截断成立，再以共同模尾放开。固定 $U$ 时关于 $s$ 单调非降，且从左连续，由内侧穷尽的 Tomita 图收敛及共同模尾得到。

**充分条件。** 对每个 $\rho>0$、$\xi\in\mathcal E_\rho$、下顶 $x$，在上述开域有分布等式
$$
   \boxed{\quad (\Delta_H-\partial_s^2+\partial_s)F=0 .\quad}       \tag{1}
$$
$\Delta_H=\operatorname{div}\nabla$。等价地，对反演顶点 $k=q/q^2$，令 $G(k)=F(-\log\sqrt{k^2},k/\sqrt{k^2})$，则
$$
   \boxed{\quad \Box_k G=0,\qquad
       k\in I^+(0),\quad k^0+|\mathbf k|<(10\rho)^{-1}.\quad}        \tag{2}
$$
这是普通平直波算子，因为 $k^2\Box_k=\partial_{\log\sqrt{k^2}}^2+\partial_{\log\sqrt{k^2}}-\Delta_H$。本页的反演只作用于区域参数，不预设场或局部代数有反演协变性。如 02 的时间反射保相应测试域，(1) 给未来端后即可反射取得过去端。否则对上顶固定的反向版本同时要求 (1)。

在这些条件下，02 的两端 (A) 成立。按 02 [Abel (1)–(2)](../../20261211-ising-c4-02-entropy/abel.md)和[磁场选择](../../20261211-ising-c4-02-entropy/magnet.md)及其上游候选，可得该切线有尺度律。这里不把局部波方程当作已验证的模型命题。

## 小快度的精确含义

$M_\beta F(s,U)$ 表在 $U$ 的双曲半径 $\beta$ 圆周上取均匀平均。另设
$$
  P_\beta F(s,U)=\int_0^{2\pi}
       F\big(s-\log(\cosh\beta-\sinh\beta\cos\theta),U\big)
                                             \frac{d\theta}{2\pi} .
$$
对任意内紧片，在分布意义有
$$
      \lim_{\beta\downarrow0}\frac4{\beta^2}(M_\beta-P_\beta)F
                =(\Delta_H-\partial_s^2+\partial_s)F .              \tag{3}
$$
事实上先作用到光滑函数，圆平均的二阶项是 $\beta^2\Delta_H/4$。对数位移均值为 $-\beta^2/4+O(\beta^3)$，二阶矩为 $\beta^2/2+O(\beta^3)$。转到测试端时双曲圆平均自伴，另一份把对数位移变号。内紧片上局部有界，得 (3)。所以只须对任一紧支测试证明左边的未取极限式有沿一列趋零的值。该列可以依赖测试。

## 从无穷小到全部快度

固定 $U$。在
$$
       \beta\ge0,\qquad s-\beta>\log(10\rho)+d(o,U)
$$
中，(1) 推出
$$
                        M_\beta F(s,U)=P_\beta F(s,U).              \tag{4}
$$
先证光滑情形。记 $J_\beta=\partial_\beta^2+\coth\beta\,\partial_\beta$。双曲平面的极坐标公式直接给 $J_\beta M_\beta F=M_\beta\Delta_H F$，角度二阶导数的积分为零。对 $P_\beta$，在以 $o$ 为中心的双曲平面上令 $b(V)=-\log(V^0-V^1)$，则
$$
                 |\nabla b|^2=1,\qquad \Delta_H b=-1 .
$$
这由 $V^0-V^1=\cosh\beta-\sinh\beta\cos\theta$ 的极坐标微分即得。对 $V\mapsto F(s+b(V),U)$ 同样取圆平均，链式法则给 $J_\beta P_\beta F=(\partial_s^2-\partial_s)P_\beta F$。故两边之差 $z$ 满足
$$
   z_{\beta\beta}+\coth\beta\,z_\beta=z_{ss}-z_s,\qquad
                    z|_{\beta=0}=z_\beta|_{\beta=0}=0 .
$$
对目标 $(s_*,\beta_*)$，在 $|s-s_*|\le\beta_*-\beta$ 上积分 $(|z_\beta|^2+|z_s|^2)/2$ 得 $E(\beta)$。分部积分后，两个移动端点各余负半平方，$-\coth\beta\,|z_\beta|^2$ 非正，$-z_\beta z_s$ 的积分至多 $E(\beta)$。所以 $E'\le E$。从正的起始快度趋零，能量也趋零，得 (4)。整个后向三角形都在允许域中。

对分布解，在 $s$ 上平移及 $U$ 上用保时向 Lorentz 群作局部光滑近似单位。两种操作保持 (1)，所需区域只涉及目标三角形及其上有限半径圆的紧集，可在原开域中留严格余量。固定 $U$ 时，卷积函数关于 $s$ 在紧段一次范数趋于原函数，因 $F$ 对 $U$ 连续、对 $s$ 单调且局部有界。对固定 $\beta$ 在两种平均内均可按 $s$ 的一次范数过极限，再由两种平均关于 $s$ 的左连续性取得逐点等式。

## 送到 02 的截锥

取 $x=Te_0$，$U=o$，$s=\log t+\beta$，$t>10\rho$。左侧正是 02 [单盘稿 (2)](../../20261211-ising-c4-02-entropy/seam/limit.md#证明) 的推进菱形平均，右侧的半径参数为
$$
                   \frac{t}{z+e^{-2\beta}(1-z)},\qquad
                 z=\frac{1-\cos\theta}{2}.
$$
由该稿 (2) 之后的单调收敛即得未来端 (A)。特别，若对一列 $\beta_j\downarrow0$、每个有理 $t>0$ 有 02 单盘稿 (1) 的 Jensen 缺口为零的逼近列，保留该稿的共同矩阵精度要求，则其有限排序证明已经给出对应的 (4)。对一般 $x,U$，把相同的矩阵表逐个整体作平移和 Lorentz 搬运，态和损失不变，真正测试时再用本页共同域。所有分位菱形的标准内高度至少为 $t e^{-d(o,U)}$，只在其大于 $10\rho$ 的范围使用。由半径左连续从稠密集补到全部所需 $t$，再用 (3) 即得 (1)。

只知道四角熵缺口为 $O(\beta^2)$ 还不能直接得到 (3) 的零值。这里需要的是模平均差在分布意义为 $o(\beta^2)$，或按 02 的次序对每个固定 $\beta_j$ 先让熵缺口趋零。手核了两处一阶项的负号和有限传播区域，未作数值或形式化验证。
