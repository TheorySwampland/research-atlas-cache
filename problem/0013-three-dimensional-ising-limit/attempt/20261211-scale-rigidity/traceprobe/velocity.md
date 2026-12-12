# 把尺度变化分到每枚面磁腿

沿用[磁标记与通量](aperture.md)的前提、符号和单位。记 $S_n$ 为磁场分离点矩，$\partial_{3,i}$ 是第 $i$ 点的法向微分，$D_{ij}S_n=\partial_{3,i}\partial_{3,j}S_n$ 限于共面互异构形。只用一条实际磁切线。下述 $V$ 是由整张平面生成的随机分布，暂不要求它在该面上局域。

## 结论

设 $f$ 为光滑紧支实面窗。存在由 $\xi$ 决定、翻号奇且关于 $f$ 线性的 $V(f)\in L^2(\pi)$，使对任意光滑紧支实面窗 $\phi_1,\ldots,\phi_n$，有
$$
 \boxed{\quad
  E\!\left[V(f)\prod_{j=1}^n\xi(\phi_j)\right]
   =\frac12\int f(x_0)\prod_{j=1}^n\phi_j(x_j)
       \sum_{j=1}^n|x_0-x_j|^2 D_{0j}S_{n+1}(\mathbf x)
                              \prod_{j=0}^n d^2x_j .
   \quad}                                                          \tag{1}
$$
允许磁窗重叠。$n=0$ 时两边为零。混合二点核为 $-r K'(r)/2$，其中 $r=|x_0-x_1|$、$K=g^2$。对支撑半径 $R$ 的 $f$ 有
$$
             \|V(f)\|_2\le C R^2 g(R)\|f\|_\infty .                 \tag{2}
$$
此构造关于面平移、正交变换和改长度单位协变。用 $\xi_s(x)=\xi(e^s x)$ 记移动坐标下的迹，依相同记号定义 $V_s$，二者都不改磁单位。对任意光滑紧支面窗表和多项式 $\Psi$，
$$
 \boxed{\quad \frac{d}{ds} E\,\Psi(\xi_s(\phi_1),\ldots,\xi_s(\phi_n))
      =-E\sum_i\partial_i\Psi(\xi_s(\phi_1),\ldots,\xi_s(\phi_n))
                                     V_s(\phi_i).\quad}            \tag{3}
$$
这里只取概率律的导数。固定样本上 $\xi_s$ 的导数通常不等于 $-V_s$。

在[所引候选输入](README.md)下有
$$
       \boxed{\quad X\ \text{有维数 }\Delta\ \text{的尺度律}
         \quad\Longleftrightarrow\quad
         V(f)=\Delta\,\xi(f)\quad\forall f .\quad}                  \tag{4}
$$
下面给证明。尤其，先构造出平方可积的 $V(f)$，再在 $\pi$ 下作等号检验，无须赋予整个面上的伸缩得分以二次范数。

## 分离磁腿

用[前稿 (1)](aperture.md)的 $J(f,q)$，暂要求 $f,q$ 互隔。两端分部积分的单位取 [03 两端稿](../../20261211-ising-c4-03-even-channel/plane/chain.md) 的 $D_x,M_1,k$，以 $H_x$ 为动参考。设 $P=\prod_{j=1}^n\xi(\phi_j)$，$P_{\hat j}$ 删去相应因子。有
$$
 \begin{aligned}
 E[J(f,q)P]
     &=2\sum_j E\iint f(x)q(y)\phi_j(y)P_{\hat j}
                                  k(x,y)M_1(dx)M_1(dy)\\
     &=\int f(x_0)\prod_{j=1}^n\phi_j(x_j)
           \sum_{j=1}^n q(x_j)D_{0j}S_{n+1}(\mathbf x)
                                  \prod_{j=0}^n d^2x_j .           \tag{5}
 \end{aligned}
$$
第一行用 [03 单端分部积分 (1)](../../20261211-ising-c4-03-even-channel/boundary.md) 于 $J_h$，以
$$
        D_y A_h^x=w_h(x)[k(x,y)+O(h^\eta)]
$$
替换 $\operatorname{supp}q$ 上的梯度。这是 [05 两点核 (1)](../../20261211-ising-c4-05/energy/kernel.md) 在分离紧集上的一致收敛及动参考换元。$(g(h)/h)w_h(x)d^2x$ 按[前稿](aperture.md)的镜像差定标及 [03 曲线稿 (1)](../../20261211-ising-c4-03-even-channel/curve.md) 收敛到 $M_1(dx)$。为换序，先以固定有限分片近似 $k$，利用其确定的 Hölder 上盖及上界。每一片可用一次标记积分的二次收敛，另一端 $M_1(|q\phi_j|)P_{\hat j}$ 属于二次空间，由 [03 质量 (1)](../../20261211-ising-c4-03-even-channel/mass.md) 和 Wick 矩。近似误差也由同一上盖控制。

证明第二行时先让所有窗的支撑互隔。在 [03 两端稿 (1)](../../20261211-ising-c4-03-even-channel/plane/chain.md) 取纯面磁乘积，光滑分离权只在 $x_0,x_j$ 两片活动。由 [03 面密度 (1)](../../20261211-ising-c4-03-even-channel/plane/score.md) 逐对比较，正好得到
$$
  2E\iint f(x)q(y)\phi_j(y)P_{\hat j}\, k(x,y)M_1(dx)M_1(dy)
     =\int f(x_0)q(x_j)\prod_i\phi_i(x_i)
                   D_{0j}S_{n+1}(\mathbf x)\prod_i' d^2x_i .
$$
这里无撇号积取 $1,\ldots,n$，有撇号积含 $0$。可在第零槽另取一枚面磁窗，在 $f$ 上恒一、与其余窗分离。光滑截断后使用分部积分，再由固定片的高矩去截断。

对一般磁窗，固定 $j$，把 $\phi_j$ 切成半宽 $l$ 的小片，在 $P_{\hat j}$ 中去掉与该片相距小于 $K l$ 的部分。再把 $f$ 作同样处理。下面说明余下碰撞也可忽略，避免假定原始乘积在随机标记的对角自动可积。

* 在 $x,y$ 附近避免碰撞时，可先将 $P_{\hat j}$ 的其它各槽限制在与这两小片分离的开集内。该开集内不同槽可相互重叠。证明时只把这些槽的磁积逼近为互隔小片上的磁积之和。去掉碰撞带的误差在每个固定偶次范数中趋零，因为平方或更高偶幂展开后只须用可积的 Wick 乘积上盖及支配收敛。左侧的其它乘子有固定高矩。右侧用 [t13t 逐边 (4)](../../20261211-conformal-locality/choice/magnetic/planar.md) 的 $0\le D_{0j}S_{n+1}\le(-K'(r)/r) S_{n-1}$ 以及 $r$ 的正下盖。各槽的紧支 Borel 截断可先在固定有限分片上光滑逼近。
* 恢复 $x,y$ 周围的小片时，左侧需估计 $M_1$ 赋在两小片上的质量乘任一漏片磁腿。两处可同时用有界重数的光滑分割。所有半宽 $C l$ 的漏片磁窗在固定 $L^p$ 范数中均为 $O_p(l^{2-\beta})$，其中 $p<\infty$、$\beta<3/4$，由 $g(l)\lesssim l^{-\beta}$ 及 Wick 界。因此 $O(l^{-2})$ 个备选漏片中最大者的二次范数或任一固定有限阶范数仍趋零，先取充分大的 $p$。其余槽可用整窗与漏片之和控制。对两处的小片求和后，标记乘子只付 $C M_1(K_*)^2$，$K_*$ 为固定紧集，由高矩可用 Hölder。右侧仍按逐边上盖作支配收敛。

故 (5) 对允许的全部面磁窗成立。奇数阶磁矩自动为零。各分离矩形上的 $J$ 由 (5) 唯一决定，因为面磁柱多项式在 $L^2(\pi)$ 中稠密，后者由指数矩和柱函数稠密得到。

## 消去对角与移除大截断

用 $\chi\in C_c^\infty((1/2,2))$ 作二幂分割，$\sum_{r\in2^{\mathbb Z}}\chi(u/r)=1$ 于 $u>0$。设
$$
        W_r(x,y)=f(x)\,|x-y|^2\chi(|x-y|/r),\qquad
        2V(f)=\sum_{r\in2^{\mathbb Z}} J(W_r).
$$
对于分离权，$J(f\otimes q)$ 表 $J(f,q)$。一般光滑权在互隔矩形上分割，只对 $y$ 作 Fourier 展开。在各矩形上用支撑仍有余量的光滑截断，系数关于频率有任意多次幂衰减；$y$ 端只付 $C^1$ 范数，$x$ 端用 $N_\rho$。故由[前稿 (1)–(2)](aperture.md)得 $J(W_r)$ 的二次定义，和式替换后的 (5) 说明这一定义与分割无关。

先让 $f$ 支在单位盘。常数取共同的严格滑动幂 $1/2<\alpha\le\beta<3/4$ 和 $\rho<1$。有
$$
 \boxed{\qquad
     \|J(W_r)\|_2\le C\|f\|_\infty
           \begin{cases}
             r g(r),&r\le1,\\
             r^{\rho/2}g(r),&r\ge1 .
           \end{cases}\qquad}                                     \tag{6}
$$
以 $r$ 为长度单位，磁场除以 $g(r)$。在这个单位下 $q$ 端的法向通量每次多 $r^{-1}$，磁标记端的 $h^{-1}$ 多 $r^{-1}$，两者由 $|x-y|^2$ 抵消。$x$ 端还有面积和磁幅度，所以整个因子为 $r^2 g(r)$。亦可对 (5) 直接作两条法向微分的换元。

$r\le1$ 时，按面格把缩放后的 $x$ 端分为 $O(r^{-2})$ 片，每个邻伴 $y$ 的数目有界；片宽为小固定常数。每对片在新单位下的代价为 $C\|f\|_\infty$。由[前稿 (2)](aperture.md)，任给一片与全部其它片的协方差绝对值之和有界，因 $2p>2$。取平方根后共付 $O(r^{-1})$，乘回 $r^2g(r)$ 得小尺度上盖。$r\ge1$ 时只需有限片。$x$ 端支持半径 $r^{-1}$，故该端的 $N_\rho$ 至多 $C\|f\|_\infty r^{-2+\rho/2}$。乘回单位得大尺度上盖。

(6) 在两头都绝对可和。由逐边上盖及 $-r K'(r)\lesssim K(r)$，(5) 在去掉距离截断后仍由 Wick 乘积支配，得到 (1)。由 (1) 和稠密性，等式不依赖 $\chi$，并给出所称协变性。对任意 $R$ 按单位换元得到 (2)。上述工作只需线性映射 $f\mapsto V(f)$ 取值于二次空间。若要求逐样本的分布版本，在各单位片用紧支截断的 Fourier 基。由 (2) 每项二次范数有共同上盖，乘频率和片位置的足够高次逆幂后，绝对和几乎处处有限。由可数片的光滑分割得到温和分布版本，测试配对与二次版本相同。

## 尺度与单个磁腿

按 [t13t 共面逐边式 (2)](../../20261211-conformal-locality/choice/magnetic/planar.md)，对平面磁矩同时伸缩的负导数为 $\sum_{i<j}|x_i-x_j|^2D_{ij} S_n$。在 (1) 对每个被抽出的槽求和，每一对恰好计算两次，乘 $1/2$ 给 (3)。导数和积分可交换，由相同比例区间上的逐边上盖或测试窗直接微分即可。

若 $V=\Delta \xi$，则 (3) 给所有面矩沿伸缩的常系数方程，解出 $n$ 阶因子 $e^{-n\Delta s}$。由矩决定性与 [t13s 单面重建](../../20261211-tangent-uniqueness/fk/single.md)，整场同样有尺度律。反向若实际磁切线已有尺度律，按 [t13t 迹判据](../../20261211-conformal-locality/stress/trace.md) 可用 Möbius 协变。对任意互异的共面点，取中心在第零点、参数方向为 $e_3$ 的特殊共形速度
$$
               v(z)=|z|^2 e_3-2 z_3 z,\qquad \lambda_v=-2 z_3 ,
$$
这里 $z$ 已减第零点的**固定**初值。将 $\sum_i(v(x_i)\cdot\nabla_i+\Delta\lambda_v(x_i))S_{n+1}=0$ 对第零点法向坐标求导后再回到原构形。中心固定，所以零槽产生 $-2\Delta S_{n+1}$，其余槽恰给 $\sum_{j>0}|x_0-x_j|^2D_{0j}S_{n+1}$。由 (1) 和稠密性即得 $V=\Delta\xi$。

(4) 只检验一条切线。要据此前进到 Comparator C，需要全部实际切线上分别满足等号，再用 [07 条件主稿](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)。这里未假定或证明 $V$ 是局部磁场的倍数。
