# 把远端相位移到分离小片

ising-c4-02，Lacia。这里用 [Kelvin 式 (2)](kelvin.md#精确半径) 的弱版本，即存在固定 $C\ge1$，对全部 $R>0,B\in\mathcal A(D_R)$ 有该式在 $t>C R$ 成立。只需用第一式。仍假设真空平移谱在闭前向锥，开菱形网协变且局域。

## 结论

固定 $T>0$。对任意不同的二维空间中心 $x_1,\ldots,x_m$，$\max_i |x_i|< T$，存在 $\rho>0$ 使下式对一切 $A_i\in\mathcal A(D_\rho)$ 及 $\operatorname{supp}f\Subset(-\infty,0)$ 成立。写 $A_i(y)=U(y)A_iU(-y)$，则
$$
 \begin{split}
   A&=\prod_{i=1}^m A_i((T,x_i)),\\
   \langle\xi_f,A\Omega\rangle
     &=e^{2\pi i d}\langle A^*\Omega,\xi_{\bar f}\rangle .           \tag{1}
 \end{split}
$$
$\rho$ 可统一取小于由 $C,T$、$\max_i |x_i|$ 上界及最小间距下界确定的正数。对于同一时面的**乘法算子**，可进一步取 $A=U(T e_0) B U(-T e_0)$，其中 $B$ 是半径 $T$ 开圆盘磁迹的任意有界乘法。

## 正能量给速度变量的实解析性

给定基点 $b_i\in\mathbb R^{1+2}$、速度 $v_i\in V_+$。令 $\lambda>0$，在 $y_i=b_i+\lambda v_i$ 处平移各自的算子。要求任一组平移后的局域菱形两两类空，并允许各 $y_i$ 在其半径 $\delta(1+\lambda)$ 邻域内独立变化仍成立。$\delta$ 为任意固定正数。对任何固定向量 $u$ 定义
$$
      F(y)=\left\langle u,\prod_i A_i(y_i)\Omega\right\rangle .
$$
则对固定 $\epsilon>0$，
$$
              \int_0^\infty e^{-(\log\lambda)^2/\epsilon^2}
                 F(b_i+\lambda v_i:1\le i\le m)\frac{d\lambda}{\lambda}
                                                                      \tag{2}
$$
在这样的速度组附近实解析。先在各算子上作光滑紧支的平移群卷积，保持充分余量。以下只对磨光算子证明实解析性，最后的等式用强星收敛去磨光。

在固定的速度组附近，对每个 $i$ 选三条线性无关的未来类时向量 $e_{ij}$，使 $v_i$ 落在它们生成的开正锥中。固定 $\lambda$ 后，取实参数坐标
$$
              y_i=b_i+\lambda\big(v_i+\sum_j t_{ij} e_{ij}\big),
                         \qquad |t_{ij}|<c,
$$
用充分小的 $c$ 保证类空。固定其它参数，每个 $t_{ij}$ 的单独延拓在上半平面全纯且有界。确实在实区间内可交换该 $A_i$ 到乘积末尾，作用于真空只剩一次正能量平移。上界为 $\|u\|\prod_i\|A_i\|$，与 $\lambda$ 无关。

给出拼成联合延拓时的细节。设坐标总数 $N=3m$，写 $t_j=c\tanh z_j$，暂在实轴上取 $z_j$。乘 $\exp(-\sum_j z_j^2)$ 后，所得 $g_\lambda(z)$ 的每个固定阶 Schwartz 半范数至多为 $\lambda$ 的多项式，因已作算子磨光。每个实 $z_j$ 单独可向上移动到 $\Im z_j=a$，其中 $0<a<\pi/2$，且仍有其余实变量和该实部上的 Gaussian 界。取 Fourier 相位 $e^{-ik\cdot z}$，逐次只移动一个变量的积分路径，得
$$
 |\widehat g_\lambda(k)|\le C_0 \exp(-a\max_j(-k_j)_+).
$$
与任意阶的普通快衰减取几何平均，保留 $a/2$ 指数。故 Fourier 反演在 $\Im z_j>0,\ \sum_j\Im z_j<a/2$ 联合全纯，在 $\Im z_j\ge0,\ \sum_j\Im z_j\le a/4$ 连续且界至多为 $\lambda$ 的一个固定幂加常数。在内部可除去 Gaussian。用逆变量复原后，对 $t$ 变量得到实中心附近的共同小上半多圆邻域，含实边界。

在 $\lambda$ 的对数积分中把路径移到 $\lambda\mapsto e^{i\theta}\lambda$，$\theta>0$ 充分小即可。事实上对每个实 $\lambda$，所需增量为 $(e^{i\theta}-1)v_i$，在所选基下各虚部严格正。实中心邻域移动时，如某个坐标图重叠，所得延拓由实边界值唯一确定。可在重叠的实盒上对每个变量用一变元边界唯一性，逐个把虚部提到正值。因而沿路径全纯拼接合法。两端误差由 Gaussian 和统一多项式界送零。移动后的积分还允许 $v_i$ 在一个复邻域内变动，界仍取原路径附近的同一多项式。于是 (2) 实解析。对 $A_i^*$ 的反序积作同样构造后再复共轭，亦得关于实速度的实解析性。

## 传递到给定中心

写 $R_0=\max_i |x_i|$。取 $0<T_0<T-R_0$，$0<\theta_0<1$，使 $C\theta_0R_0<T_0$。取 $\rho>0$ 使
$$
 C(\theta_0 R_0+2\rho)<T_0,\qquad
                   4\rho<\theta_0\min_{i\ne j}|x_i-x_j| .
$$
$m=1$ 时略去间距条件。给定的 $A_i$ 可先磨光到半径略大于 $\rho$ 的开菱形内。置
$$
 b_i=(T_0,\theta_0 x_i),\qquad v_i=(T-T_0,\eta x_i),
                        \qquad 0<\eta\le1-\theta_0 .
$$
在每个固定正 $\eta$ 处，均有上节要求的类空余量，速度严格类时。$\eta$ 充分小时，所有 $\lambda>0$ 均满足
$$
         T_0+\lambda(T-T_0)> C\big((\theta_0+\lambda\eta)R_0+2\rho\big).
$$
于是用弱版 (2) 的相位，(1) 两边将中心换成 $b_i+\lambda v_i$ 后逐点相同。在 $\lambda$ 作上节的 Gaussian 平均，再对 $\eta$ 用实解析唯一性，得到 $\eta=1-\theta_0$ 的等式。令 $\epsilon\downarrow0$，归一后积分趋于 $\lambda=1$ 的读数。最后去掉算子磨光即得 (1)。

## 所有乘法

给定半径小于 $T$ 的紧圆盘，先取其中有限组非负平面磁窗的乘积。将各变量按网格分解，仅保留两两距离大于 $\tau$ 的格块组合。可先据上述统一 $\rho$ 取格宽充分小，每组保留项都满足第一段几何条件。每个线性磁窗用有界截断逼近，再用同面全阶矩和 Hölder 去截断，故对保留和有 (1)。随后送 $\tau\downarrow0$。舍弃项的平方矩用 Wick 配对上盖，因面核奇度小于二，各配对在固定紧集可积。所去区域只向任一对坐标重合处收缩，误差趋零。分解有号窗，再由指数矩保障的多项式稠密性，即得一切有界乘法的断言。

## 该方法的界限

目前第一段的 $\rho$ 必须相对于间距严格小到能压缩中心。若用任意精细的大量不相交片铺满整个盘，片间距可远小于片径，不能逐片直接套 (1)。末段去掉近碰撞的论证用的是线性磁窗乘法，未涵盖片内重采样投影。

后续[扇区传播](sector.md)另用支撑法向与割缝处理了这个问题，并将相位提升到完整代数。
