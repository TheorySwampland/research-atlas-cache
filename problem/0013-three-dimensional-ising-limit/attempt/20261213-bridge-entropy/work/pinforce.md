# 两枚相邻正磁针的定向响应在两个指定位置严格反号

## 1　一个原格可测的符号

固定题定零场原格，沿用[两键稿 (1)–(6)](curved.md)、[固定标尺][unit]、[力 (1)–(2)][force]所引的候选前提及分离任意阶差分。用 $P_i,B_{ij},W_j$ 的同一定标，特别
$$
        P_i(z)=\sigma_z(\sigma_{z+e_i}+\sigma_{z-e_i})/2,\quad
        B_{ii}=-(P_i-\bar P)/l_D,\quad
        W_3=-3\sum_i\delta_i B_{i3},\quad
        \delta_i=(\tau_{e_i}-\tau_{-e_i})/2 .
$$
$l_D>0$，$B_{ij}$ 的非对角元由四枚方格对角差和固定常数 $l_F$ 得到。令 $\mathbb E_i$ 是在 $0,e_i$ 以及 $0,-e_i$ 分别放两枚正磁针之后的两份期望的**平均**，不是同时放三针。每次两站无量纲场强分别为 $u,v\in(0,\infty]$，正无穷即钉成正自旋。记
$$
  Z_R(t)=R^8(\mathbb E_1-\mathbb E_2)
             [\delta_3 W_3(R e_1+\lfloor Rt\rfloor e_3)] ,
                          \qquad t\ge0 .                           \tag{1}
$$
$t=0$ 时读数仍与磁针相隔 $R-O(1)$。两个方向的改动完全相同，远端为同一固定有限键模板。各值均可由零场四点和二点直接计算。

**结论。** 沿任一实际磁切线列 $X_R\to X$，(1) 在 $t$ 的有界区间有一致极限 $Z_X(t)$。固定切线上恒为零。在**每条非固定切线**上，同时有
$$
 \boxed{\qquad Z_X(0)<0,\qquad Z_X(t)>0
                         \quad(1/\sqrt3\le t<\infty).\qquad}       \tag{2}
$$
特别在高度零与高度 $R$ 上响应本身严格反号，任意针强均可。有限格不要求固定符号。更细地说，$Z_X$ 是一个严格完全单调函数复合 $1+t^2$ 再取二阶导数，且可以由这一个位置族反演全部真空迹二点。第 4 节还给出**无需两方向相减**的单一正面磁场反号，代价是不再指定反号的两高度。

## 2　只有迹进入这个对比

对任意翻号偶远端 $D$，展开两份单站密度得精确恒等式
$$
  (\mathbb E_1-\mathbb E_2)D
      = c_{u,v}\langle(P_1-P_2)D\rangle,\qquad
     c_{u,v}=\frac{\tanh u\tanh v}{1+\tanh u\tanh v\,\langle P_1\rangle}.
$$
记 $S_{ij}=T_{ij}-\delta_{ij}\Theta/3$，$\Theta=\operatorname{tr}T$。在分离极限中，$R^3(P_1-P_2)$ 给 $-l_D(S_{11}-S_{22})$，$R^5\delta_3W_3$ 给 $\partial_3^2\Theta$，由守恒 $-3\sum_i\partial_i S_{i3}=\partial_3\Theta$。使用[力稿][force]的两端差分收敛，或先在固定尺度作差后用再一阶的一致上盖撤去差商。因此
$$
 Z_X(t)=-c_{u,v}l_D \partial_t^2
       \langle(S_{11}-S_{22})(0)\Theta(e_1+t e_3)\rangle .         \tag{3}
$$
$t=0$ 不遇接触项，任意紧段也有同一缓冲。

设 $b(r)=\langle\Theta(0)\Theta(r e_1)\rangle$。由欧氏协变、迹为零和分离守恒，在 $y=r n$ 有
$$
 \langle S_{ij}(y)\Theta(0)\rangle=(n_i n_j-\delta_{ij}/3)f(r),
           \qquad 2 f'(r)+6 f(r)/r=-b'(r).
$$
两核皆为 $O(r^{-6})$，来自应力外预测上界。以无穷远为端点积分得到
$$
  f(r)=-\frac12 b(r)-\frac{3}{2r^3}\int_r^\infty z^2 b(z)\,dz .
$$
令 $s>0$，
$$
 B(s)=\frac12\left[b(\sqrt s)+
          3\int_1^\infty l^2 b(l\sqrt s)\,dl\right],
            \qquad F(s)=B(s)/s .
$$
于是
$$
 \boxed{\quad
      Z_X(t)=c_{u,v}l_D\frac{d^2}{dt^2} F(1+t^2).
 \quad}                                                            \tag{4}
$$
这里 $B(s)$ 是标量函数，勿同微观张量 $B_{ij}$ 混用。

由[力稿 (2)][force]及迹判据，非固定时 $b$ 非零，沿任一时间轴有正 Laplace 表示，衰减排除零频常数。对 $m>0$，
$$
    e^{-m\sqrt{s}}=\frac{m}{2\sqrt{\pi}}\int_0^\infty
              a^{-3/2}\exp(-m^2/(4a)-as)\,da .
$$
故 $B,F$ 都严格完全单调。积分与微分可在 $s$ 的正紧区间用较小参数的 Laplace 上盖控制。用 $F=B/s$ 得
$$
  F''=-2F'/s+B''/s,\qquad
  \frac{Z_X(t)}{c_{u,v} l_D}
     =2(-F'(s))\left(\frac{4t^2}{s}-1\right)
                   +\frac{4t^2}{s}B''(s),\qquad s=1+t^2 .
$$
$t=0$ 及 $t\ge1/\sqrt3$ 分别给 (2)，等号端点靠 $B''>0$。这没有断言在中间区只换号一次。对 $X$ 固定用 $b=0$。证毕。

## 3　总量及反演

由 (4) 有
$$
 \int_0^\infty Z_X(t)\,dt=0,\qquad
 \int_0^T Z_X(t)\,dt=2c_{u,v}l_D T F'(1+T^2)<0
                       \quad(0<T<\infty,\ X\text{ 非固定}).
$$
全积分消去与格点差分一致。对无穷尾可直接用分离差分上盖 $C(1+t)^{-8}$。已知全部读数，令 $a=\sqrt{s-1}$，则
$$
       F(s)=\frac1{c_{u,v}l_D}\int_a^\infty(t-a)Z_X(t)\,dt
                     \qquad(s\ge1).
$$
由 $f(r)=-B(r^2)$ 和 $b'=-2f'-6f/r$、$b(\infty)=0$ 恢复 $r>1$ 的 $b$，再由 Laplace 解析性恢复全部。该反演没有给出噪声稳定性。

在[两键稿](curved.md)所用的 07 选择前提下，若 C 失败，必在同一列 $R$ 上看到 (2) 的两个严格符号。仅需 $Z_R(0)Z_R(1)$ 的下极限非负即可推出 C。与普通谱判据的差别是可以**预先指定两个观测位置并直接检查同号**。目前没有同号不等式。对各个原始键可用的 GKS 不等式在两次方向相减及散度中都失去定号。全积分虽严格守恒，恰容许两个符号相消。

## 4　一枚面源，反号发生在响应本身

这节改用宏观面场。新增[正源平移 (3)–(4)](signshift.md)、[任意开区的磁预测解析性 (2)](spherecyclic.md)、[临界短弦 (2)](hotpair.md)、[等腰稿第 2 节 (6)](bisector.md)的候选输入。只用该节的短弦融合，它单独由临界定标取得，不用面积取等、不变概率或热正交条件。

在零面预选任意非空有界开片 $U$，满足 $0\notin\overline U$。**对每个非固定 $X$** 可选单独一枚 $0\le h\in C_c^\infty(U)$，使除了正轴的离散例外剂量外，下面的**同一正源**在某两个正高度给严格相反的极限符号。可固定这两个高度用于所有充分小的正剂量。写
$$
     M_j=\frac1{R^2g_R}\sum_i h(i/R)\sigma_{(i,j)},\qquad
     d\Pr_{R,u}=e^{uM_0}d\Pr/E e^{uM_0},
$$
其中 $g_R$ 为原格距 $R$ 的磁单位。看一张相邻面与远端力的混合响应
$$
     Y_R(t;h,u)=R^5 E_{R,u}
                \Gamma_\eta(M_1,W_3(\lfloor Rt\rfloor e_3)),
                         \qquad t>0,\ u>0 .                       \tag{5}
$$
这里 $\eta$ 是零面自旋表。也可精确改用 $R^5 E_{R,u}[(M_1-M_{-1})W_3]$，由给面分隔和反射即可。由正源平移稿 (3) 取远端 $A=R^4 W_3$，在正高度以小壳预测替代，在各固定正高度上有
$$
 \boxed{\quad
       u\lim_R Y_R(t;h,u)=-2\,\frac{d^2}{dt^2}H(t;h,u),
       \qquad H(t;h,u)=
       \frac{\langle\Theta(t e_3)e^{u\xi(h)}\rangle}
             {E e^{u\xi(h)}} .
 \quad}                                                            \tag{6}
$$
确实平移式左侧的格差给 $-2R^5 E_{R,u}\delta_3 W_3$。分离预测和磁窗 Wick 指数矩将它传到 (6)，可先测试面窗的固定阶多项式，再由远端有界壳替身撤截断。此式先取实际切线，再改变高度。由于水平分离，$H$ 在 $t=0$ 也光滑，关于 $t$ 偶，在无穷为 $O(t^{-3})$，导数为 $O(t^{-4})$，二阶为 $O(t^{-5})$。这些界可用[分离应力][sep]的点上盖、或用迹力的任意阶外预测界后由无穷远积分得到。故右边在正半轴绝对可积且积分为零。若 $H$ 不恒为零，就有两种严格符号。

最后证明总能选出 $h$。若对 $y,z\in U,\ y\ne z$，
$$
          \langle\Theta(e_3)X(y)X(z)\rangle=0,
$$
则对整个面上任意不同的两点同样为零。在包含整面、避开 $\Theta$ 的薄开层中对两磁点使用[球面循环稿 (2)](spherecyclic.md)，限制到面上，两个有标号互异点的平面构型空间连通。取水平中心 $x=e_1$ 的两条短弦，方向分别为 $e_1,e_2$。按[等腰稿 (6)](bisector.md)取差后除以非零的 $\gamma(s)\asymp s^3$（这里只用绝对值双侧界），送弦长 $s\to0$，得到
$$
        \langle\Theta(e_3)(S_{11}-S_{22})(e_1)\rangle=0 .
$$
但第 2 节算出它为 $-F(2)<0$。因此存在一对互离非负光滑面窗使两窗的混合配对非零，再以非负系数极化得到单窗 $h$ 满足
$\langle\Theta(e_3)\xi(h)^2\rangle\ne0$。这一步允许 $h$ 有两个分离的分支。

$H(1;h,u)$ 实解析，二阶系数非零，所以除离散集外均非零。对充分小剂量还可直接以 $\langle\Theta(t e_3)\xi(h)^2\rangle$ 代替 $H$ 使用同一个积分消去，选出两处严格相反的二阶导数，再在这两处作小剂量展开即可。与[正源稿第 1 节](signrule.md)不同，此处换号的是读数本身，源和剂量不变，改变高度。所测对象也从整层剪切换成了局部迹力。

[unit]: ../../20261212-ising-trace-ward/unit.md
[force]: ../../20261212-ising-trace-ward/force.md
[sep]: ../../20261211-conformal-locality/stress/separated.md
