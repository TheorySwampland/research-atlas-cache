# 单面任意实高度图的几何 Schwarz 不等式

本页用[单面转移][plane]及[面磁酉算子的类空对易][local]，后者为 t13v 在正能谱与单面重建等输入下的候选结论。另用[滑动磁幂][basis]，$1/2<\alpha\le\beta<3/4$。场 $X$ 为本题任意一枚实际切线。$x\in\mathbb R^2$ 是面坐标，取实光滑紧支面窗 $f$，允许任意符号。这里保持面质量 $f(x)d^2x$，将其推到 $(x,v(x))$，不另乘面积因子，记此磁读数为 $X_v(f)$。

## 复高度的共同区域

令 $v_1,\ldots,v_k$ 是定义在包含 $\operatorname{supp} f$ 的有界闭片 $D$ 上的实 Lipschitz 函数，$v_z(x)=\sum_j z_j v_j(x)$。记
$$
         \mathscr M_f(z)=E e^{i X_{v_z}(f)}
                 \qquad(z\ \text{为实向量时}).
$$
所有实参数处以二次均方定义读数即可。以下给出没有频率限制的延拓，
$$
 \boxed{\quad
       \mathscr M_f(z)\ \text{在}\quad
           \operatorname{Lip}_D(\Im v_z)<1\quad
          \text{上全纯},\qquad |\mathscr M_f(z)|\le1 .
       \quad}                                                       \tag{1}
$$
同时给全部实窗分量取同一固定实倍数，模上盖仍为一。对于任意单参数 $v_z=zq$，若 $L=\operatorname{Lip}_D(q)>0$，延拓可扩大到
$$
      \mathscr O_L=\mathbb C\setminus
                   \{iu:u\in\mathbb R,\ |u|\ge 1/L\}.
$$
常值 $q$ 只给整体平移。

**证明。** 把面划分为边长 $h$ 的小方片，选与 $f$ 支撑相交者的中心 $x_j$。可先令 $D$ 含支撑的一个小邻域；若只取支撑上的 Lipschitz 常数，则改用该支撑内的极大 $h$ 分离网及其 Voronoi 分片，每片半径至多 $h$。下文用后一种选择。将各片的有号质量集中到以 $x_j$ 为心、半径 $\delta h$ 的非负光滑概率面窗乘该质量，$0<\delta<1/4$。记所得各窗为 $g_j$，每枚面积密度至多 $C_\delta\|f\|_\infty$。高度在一枚小窗上固定为 $\tau_j=v_z(x_j)$。

在全实参数处，这种近似给 $X_{v_z}(f)$ 的均方极限。因为任意两种网格的投影密度都有共同上盖，近对只需积分 $C|x-y|^{-2\beta}$，其余二点用弱收敛和分离核连续性即可。这也给出直接在三维中磨光的相同极限。按均方极限传给特征函数。

对复高度 $\tau_j$，按实部从小到大排列小窗。面磁酉乘法为 $B_j=\exp(i X_0(g_j))$，取[单轴稿](clock.md)的有序乘积，在相邻者间用热转移
$$
                            e^{-(\tau_{j+1}-\tau_j)H} .
$$
只在此行按重排后的顺序编号。各实部差非负，故真空配对的模至多一。若实部相同的若干小窗换序，先把该组内部的纯虚时间平移移到各个 $B_j$ 上。当
$$
         |\Im(\tau_j-\tau_l)|<|x_j-x_l|-2\delta h
                              \qquad(\Re\tau_j=\Re\tau_l,\ j\ne l) \tag{2}
$$
时，所用酉算子两两类空对易，因此换序不改变配对。区间端点的纯虚平移由相邻因子的时间差或真空消去。于是按实部排序给出的函数在 (2) 成立的开域上连续。严格排序时全纯。在复仿射直线上，各实部相等的界是有限条实直线，沿线的 Morera 定理由连续拼接成立。若某两项沿整条复直线实部相等，它们的差是纯虚常量，可将这种组内的平移先吸收到乘法算子中。故也可逐复坐标用一变量 Morera，再在多圆盘用迭代 Cauchy 公式给出共同全纯性。

对于 $\operatorname{Lip}_D(\Im v_z)\le c<1$，取 $2\delta<1-c$ 即有 (2)。对单参数 $zq$，只要 $\Re z\ne0$，发生实部相等时两小窗高度必完全相同；在虚轴处只需 $|\Im z|L<1$。故任一紧子域各有合适的共同 $\delta$。令 $h\downarrow0$，按正规族及全实参数集的唯一性，先在 $\operatorname{Lip}_D(\Im v_z)<c<1$ 的连通域取极限，再递增 $c$；单参数用去掉两条相应虚射线的连通域。证明了 (1) 和扩域。这里没有为全体微观磁点逐点赋予 Hilbert 空间上的有界算子。

## 单参数的精确几何变量

写 $M_q(z)=\mathscr M_f(z)$，这里 $v_z=zq$。由法向反射，$M_q$ 是偶函数，在 $\mathscr O_L$ 上有分解
$$
             M_q(z)=P_q\!\left(\sqrt{1+L^2 z^2}\right),
                 \qquad |P_q(w)|\le1\quad(\Re w>0).               \tag{3}
$$
根号取正实部。事实上令 $z^2=(w^2-1)/L^2$，两个原像都在 $\mathscr O_L$，且给同一值，$w=1$ 处由偶全纯性延拓。$P_q$ 在正实轴实值，由 $w>1$ 时实值延拓即可。记 $M=E e^{i X_0(f)}$，于是
$$
 \boxed{\qquad
      |M_q''(0)|\le \tfrac12 L^2(1-M^2),\qquad
      \left|\frac{M_q(z)-M}{1-M M_q(z)}\right|
        \le\left|\frac{\sqrt{1+L^2 z^2}-1}{\sqrt{1+L^2 z^2}+1}\right| .
       \qquad}                                                      \tag{4}
$$
若 $|M|=1$，延拓恒定，仅保留导数界。这就是在 $w=1$ 对 (3) 使用 Schwarz 引理。$q=x_1$ 时，图为同一平面绕第二轴转动加第一轴伸长，$P_q$ 正好是[单轴稿](clock.md)的面窗函数。

特别地，$\mathrm{Lip}$ 只用窗支撑上的几何，$q$ 可在互隔小片上分别取常数。若有若干光滑紧支面窗 $f_j$ 的支撑互隔，选实数 $b_j$，则在各片取 $q=b_j$，得到
$$
 \left|\frac{d^2}{ds^2}\bigg|_{s=0}
       E\exp\!\left(i\sum_j X_{s b_j}(f_j)\right)\right|
     \le \frac{1-\big(E e^{iX_0(\sum_j f_j)}\big)^2}{2}
          \max_{j\ne l}\frac{|b_j-b_l|^2}
             {\operatorname{dist}(\operatorname{supp} f_j,
                                    \operatorname{supp} f_l)^2} .  \tag{5}
$$
左边的 $X_{s b_j}$ 表高度为常量的平面迹。右端既不按片数累加，也不把各窗先取绝对值。每个固定阶的导数同样有独立于片数的估计，直接对 (4) 左侧非线性分式解回 $M_q(z)-M$，在固定 $|Lz|=1/2$ 上用 Cauchy 估计。

## 任意图的割线及零点

$P_q$ 由一个**几何**变量确定。对任取 $\Re w,\Re w'>0$，它有[单轴稿 (3)](clock.md)对应的双曲距离收缩，且 $1-P_q$ 与 $(1-P_q)/(1+P_q)$ 在非恒定时均有非负实部。若 $q$ 为分片常数，$P_q(+\infty)$ 通常不是一，不能直接套用该稿的零点总预算。非临界水平集的一版见[曲线积分](level.md)。

[plane]: ../../20261211-tangent-uniqueness/fk/single.md
[local]: ../../20261211-ising-kac-fold/modular/energy.md
[basis]: ../../20261211-tangent-uniqueness/REFERENCE.md
