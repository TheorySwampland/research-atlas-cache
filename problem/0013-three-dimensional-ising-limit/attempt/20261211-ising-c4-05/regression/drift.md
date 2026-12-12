# 一阶位置差的非线性项只在碰到磁窗时出现

**第二批，候选条件证明。** 用[两个散度 (1)–(3)](divergence.md)、t13t [共面逐边式 (1)–(4)](../../20261211-conformal-locality/choice/magnetic/planar.md)和 t16x [单环的双法向配对 (7)](../../20261211-ising-kac-fold/generator/annulus.md)。下文仍在任一实际归一切线上。$i=1,2$。定义
$$
       T_i(f)=\delta B_i f-\tfrac12\partial_i\xi(f)
                     =(1-\Pi)\delta B_i f .
$$
本页的 $T_i$ 是标量二次空间的翻号奇向量，不是应力张量分量。它等于[扣除稿 (3)](compensate.md)中 $C_i(f)$ 的物理散度，因为 $D^*D A^{-1}\partial_i\xi(f)=\partial_i\xi(f)$。这是在谱锥中将 $A^{-1}\partial_i$ 取成有界乘子、再用 $\partial_i\xi(f)$ 二次可积得到的。

## 局部测试

对光滑紧支实窗 $f$ 和面磁多项式 $F$，有
$$
 \boxed{\quad
 E[T_i(f)F]
   =\tfrac12 E\iint(y_i-x_i)\big(f(x)\nabla_x F-f(y)\nabla_y F\big)
                                   k(y,x) M_1(dx)M_1(dy).
 \quad}\tag{1}
$$
因此若 $\mathcal F_O$ 由开集 $O$ 内的光滑紧支磁窗生成，$f=0$ 于 $O$，则
$$
                   E[T_i(f)\mid\mathcal F_O]=0 .                  \tag{2}
$$
这不是 $T_i(f)$ 只读 $\operatorname{supp} f$ 的断言。即使有尺度律，$T_i(f)$ 仍会非零，见后两节。对任何由真面平移及正交运动得到的窗，$T=(T_1,T_2)$ 均按向量变换。取 $f_d(x)=d^{-2}f(x/d)$，还有
$$
             T_{X_{[d]}}(f)=\frac{d}{g(d)} T_X(f_d),
       \qquad X_{[d]}(z)=X(dz)/g(d).                               \tag{3}
$$

证明 (1) 时先取 $F=\prod_{j=1}^n\xi(h_j)$。在互异点上按共面逐边公式，对 $x$ 槽求导，得到 $\sum_j (y_{j,i}-x_i)D_{0j}S_{n+1}$。将 $f(x)\prod_j h_j(y_j)$ 乘以全部两点距离大于 $\epsilon$ 的光滑置换对称截断。作分部积分，截断的导数只涉及 $x$ 与某个 $y_j$。这一对交换后求平均，导数换号，余下测试差为 $O(|x-y_j|)$，抵消截断导数的 $O(\epsilon^{-1})$。由 Wick 上盖的局部可积性，该项趋零。于是
$$
 E[\partial_i\xi(f) F]
      = E\iint(y_i-x_i)
                \big(f(x)\nabla_y F-f(y)\nabla_x F\big)
                                    k(y,x) M_1(dx)M_1(dy).
 \tag{4}
$$
具体地，每一项在去截断前先交换 $x,y_j$ 并平均，两窗差给额外一个距离。再用 $D_{0j} S_{n+1}\le K_0(|y_j-x|)S_{n-1}$ 及单环稿 (7) 后的重权密度 $\tfrac12 D_{0j}S_{n+1}$，就给 (4) 的系数。奇数总阶直接为零。$f,h_j$ 无须互隔。

对[散度稿 (3)](divergence.md)中 $B_i$ 的配对也作同一交换，两式相减得 (1)。右侧在近端靠差值给 $|x-y|^2$，远端只用 $|x-y|$，绝对积分如散度稿末节。由磁多项式在指定开集的二次空间稠密得 (2)，稠密性可先用磁指数矩及 Fourier 唯一性做有限个窗，再穷尽。平移、正交变换和单位换算由 (1) 的双法向矩式得到，因两次法向求导配一枚位置差只留一次长度倒数。

## 四点核留下的接触项

对不同的面点 $x,z,w$ 定义向量分布
$$
       H(x;z,w)=\tfrac12\operatorname{pv}\int (y-x)
                                D_{xy}S_4(x,y,z,w)\,d^2 y .
$$
取径向截断 $|y-x|>\epsilon$ 后送 $\epsilon\downarrow0$。定义等价于对任一光滑紧支测试 $\psi(x,z,w)$ 取
$$
 \langle H,\psi\rangle=
     \tfrac14\int (y-x)
        \big(\psi(x,z,w)-\psi(y,z,w)\big)
           D_{xy}S_4(x,y,z,w)\,d^2x\,d^2y\,d^2z\,d^2w .
 \tag{5}
$$
该式绝对收敛，$\psi$ 可在分离域外作零延拓。用 $K_0(|x-y|)K_X(|z-w|)$ 上盖即可。此处只用分布，不要求逐点主值。

令 $P=\xi(h_1)\xi(h_2)\xi(h_3)$，三窗光滑紧支且支撑两两分离，$\mathbf x=(x_1,x_2,x_3)$，$H_j(\mathbf x)=H(x_j;x_k,x_l)$，$\{k,l\}$ 是另两枚标号。按 (1) 和双法向密度，
$$
 \boxed{\quad
       E[T(f)P]=\sum_{j=1}^3\left\langle H_j(\mathbf x),
                             f(x_j)\prod_{r=1}^3 h_r(x_r)\right\rangle .
 \quad}\tag{6}
$$
式 (6) 只显式使用 $f$ 在各磁窗槽上的乘法。此处 $H_j$ 是分布，未声称它是函数或对 $f$ 的一致范数连续。

$H$ 对每一枚实际切线都非零。采用[双镜四分量 (1)](../../20261211-scale-rigidity/mirror/quadrant.md)、[逐边严格性 (1)](../../20261211-conformal-locality/choice/magnetic/positive.md)及 t16x [位置偏移稿 (9)–(10)](../../20261211-ising-kac-fold/generator/offset.md)的思路。固定面内单位向量 $e$，令 $\theta$ 为过 $x$、法向为 $e$ 的面内直线反射。若 $y,z,w$ 都在 $e$ 正半面，且各点分离，则
$$
        D_{xy}S_4(x,y,z,w)-D_{x,\theta y}S_4(x,\theta y,z,w)
                            \le 0 .                               \tag{7}
$$
在两张正交镜中，第一张为上述直线竖起的镜，第二张为原面。$x$ 的正法向半差在第一镜上，$y$ 取两镜的双半差，$z,w$ 在第二镜上，沿第一镜分成偶与奇之和。双半差带负号，其余分量系数非负，送两高度趋零即得 (7)。

若 $H=0$，在 $z,w$ 同处上述开半面的分离构形上取非负测试，先在 (5) 的径向截断定义中把 $y$ 与 $\theta y$ 配对。$e$ 分量的被积式 是 (7) 乘正数。若有一次严格不等，由[分离核连续性](../../20261211-conformal-locality/stress/kernel.md)可取一个分离开片与测试，使所有充分小截断都给严格负的统一上盖。故 (7) 处处取等。

令 $z,w,x$ 在同一直线上，$x$ 在另外两点右边至少 $2b$，$b>0$，取 $e$ 向左。等号使配对 $x$ 与 $x-b$ 或 $x+b$ 给相同值。交换两根并继续向右平移，即一对间距 $b$ 的根同时向右平移任意整数倍 $b$ 都不改变 $D_{xy}S_4$。趋无穷时由[两盒混合](../../20261211-tangent-uniqueness/fk/mixing.md)和分离壳代表，其值趋于 $K_0(b)K_X(|z-w|)$。也可在固定小壳作差商，先聚类再用统一分离导数上盖送步长趋零。与原构形的逐边严格上盖矛盾。

## 两个方向都不能消失

用[单面重建的谱锥 (1)](../../20261211-tangent-uniqueness/fk/single.md)及[面谱密度的局部化](../../20261211-ising-kac-fold/generator/spectrum.md#线性投影与谱密度)。存在与实际切线无关的 $0<c<C<\infty$，使对任意一对实或复 Schwartz 窗，
$$
 \boxed{\quad
       c\int |p|^2 c_X(p)|\widehat{\mathbf f}(p)|^2
                         \frac{d^2p}{(2\pi)^2}
       \ \le\
       \left\|\sum_i T_i(f_i)\right\|_2^2
       \ \le\
       C\int |p|^2 c_X(p)|\widehat{\mathbf f}(p)|^2
                         \frac{d^2p}{(2\pi)^2}.
 \quad}\tag{8}
$$
因此扣去全部面磁线性投影后，[散度稿 (1)](divergence.md)的第二个量仍保留同阶下界，且是矩阵意义下的结论。

上盖从该稿直接得到。按平移协变局部化得矩阵谱密度 $G_X(p)$，它是实对称的，因为 $T_i$ 作用于实窗时为实随机变量，且面内中心反射同时改变两个分量的符号。也可将上盖给出的二次型看成 $L^2(|p|^2c_X(p)d^2p;\mathbb C^2)$ 上与所有平移乘子对易的有界算子。以下给 $1/2\le|p|\le2$ 上两个实方向的一致下盖。

固定 (6) 的一组三窗，仍写 $P$ 为该乘积。定义
$$
                m_{P,X}(p)=
                  \sum_j\langle H_j,e^{ip\cdot x_j}\prod_r h_r(x_r)\rangle .
$$
这是连续复向量，且在紧动量集上对切线连续。确实 (5) 的对角与远尾有统一可积包络，分离核及其导数在分离紧集上随切线连续，由分离磁矩传递和[分离解析上盖](../../20261211-conformal-locality/stress/kernel.md)得出。其它碰撞用逐边上盖及 $K_X(|z-w|)$ 的局部可积性去掉。对 $\widehat f$ 紧支的窗，将 (6) 作 Fourier 反演给
$$
                  E[T(f)P]
                     =\int \widehat f(p)m_{P,X}(p)\frac{d^2p}{(2\pi)^2}.
$$
故 $m_{P,X}(p)$ 是与 $P$ 的交叉谱密度，按 $E[\overline P T_i(f)]$ 的次序。

$P$ 的自谱密度在上述环带有只依赖三窗的共同上盖 $C_P$。核对这个宽度固定的估计。设 $F(r)=E[P\,\tau_r P]$，$\tau_r$ 平移支撑。有限 $r$ 下由磁矩界，$F$ 的全部固定阶导数有统一上盖，只需微分三个窗。$|r|$ 大时，取沿 $r$ 的方向为物理时间，以两组窗离开各自支撑固定正距的平面切开。两侧预测的二次范数至多 $\|P\|_2$。中间长度至少 $|r|/2$。改变 $r$ 的分量时可保留这对平面方向，用时间传递和横向平移的联合谱锥。于是每个三阶空间导数有 $C_P |r|^{-3}$ 的上盖，因为 $\sup_{a\ge0}a^3e^{-a|r|/2}\le C|r|^{-3}$。正时间侧的预测可先对有界柱测试使用，再由二次逼近传至 $P$。所以第三阶导数可积，Fourier 变换在环带有一致上界，原点的分布不参与。由谱测度矩阵正半定，对几乎处处环带内的 $p$ 有
$$
             |e\cdot m_{P,X}(p)|^2
                      \le C_P\,e^\top G_X(p)e
                      \qquad(e\in\mathbb R^2).
 \tag{9}
$$
可在该环带取一枚 Fourier 变换恒一的共同窗把 $T_i$ 先做成普通二次向量。

对任意固定 $X,p\ne0$ 和实单位向量 $e$，存在一组上述三窗使 $e\cdot m_{P,X}(p)\ne0$。反设所有三窗都给零。由分离测试的稠密性，互异三点的开域内有分布等式
$$
             \sum_j e^{ip\cdot x_j} e\cdot H_j(\mathbf x)=0 .
$$
确实可在任一互隔的三枚小开片上用乘积测试，再以分割穷尽。由旋转协变，$(p,e)$ 可同时变为 $(R_\theta p,R_\theta e)$。固定三个不同的 $x_j$，六个系数函数
$$
   \theta\longmapsto e^{i(R_\theta p)\cdot x_j}(R_\theta e)_i,
                             \qquad j=1,2,3,\quad i=1,2 ,
$$
在复数上也线性无关。写 $\zeta=e^{i\theta}$，若线性组合恒零，解析延拓得到
$$
     \sum_j(a_j\zeta+b_j/\zeta)\exp(\alpha_j\zeta+\beta_j/\zeta)=0
                                \quad(\zeta\ne0).
$$
因 $p\ne0$ 且三点不同，$\alpha_j$ 两两不同。沿一条使 $\operatorname{Re}(\alpha_j\zeta)$ 严格排序的射线送模趋于无穷，先后消去每个 Laurent 多项式。$e\ne0$ 保证每处的两条系数同时为零。这就给出六个角度使系数矩阵可逆。在此三点附近仍可逆，故以光滑逆矩阵乘分布恒等式，得各 $H_j=0$。穷尽互异构形后与上节矛盾。

最后在实际归一切线紧集、闭环带和单位圆的乘积上，由连续性取有限组三窗，使相应 $|e\cdot m_{P,X}(p)|$ 的最大值有统一正下界。把这有限组代入 (9)，得到 $G_X(p)\ge c I$ 几乎处处。复方向由实对称性恢复。按 (3) 的尺度变换，
$$
                 G_X(p)=g(d)^2 G_{X_{[d]}}(dp)
$$
作为密度等式。取可数二幂 $d$ 覆盖全部非零动量，用 $|p|^2c_X(p)\asymp g(1/|p|)^2$ 即得 (8)。

这里的 $T_i$ 与[平均谱稿](white.md)的 $N=(1-\Pi)V$ 有本质不同的消失条件。(8) 的下界对尺度切线也成立。要排除 $\lambda>0$，仍需利用关于第二次位置交换差的约束。
