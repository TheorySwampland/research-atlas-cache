# 固定移动磁窗表的逆质量成本与全体尺度律

本端 `ising-c4-06`，候选推导。采用 t13t [迹二点判据][trace]、[点壳代表][point]、[平移微分][translation]、[偶混合与严格滑动幂][base]，t13s [开壳分隔][shell]及[单面 Markov 性][plane]，07 的[半空间逆质量][mass]和本端[远球解析与压缩][patch]。本页加强[一次伸缩的成本下界](cost.md)，**不假设外响应存在，也不取伸缩不变概率**。所需的是全部实际切线上的最坏成本，因而同样覆盖游走轨道。证明不依赖实时间网的其它结论。

## 目标及量词

记 $\mathcal K$ 为单位轴距二点等于一的实际磁切线紧集。$g_X(s)^2=E[X(0)X(se_1)]$，$b_X(s)=\langle\Theta_X(0)\Theta_X(se_1)\rangle$。采用严格幂

$$
    c(r/s)^\gamma\le g_X(s)/g_X(r)\le C(r/s)^\alpha ,
        \qquad 0<r\le s,\qquad 1/2<\alpha\le\gamma<3/4 .
$$

$Q=Q_0$ 为该条 $X$ 的半空间逆质量平方迹，满足 $\Delta_x Q_x(F)=\langle\Theta_X(x) F\rangle$ 于分离半空间。固定远球 $D=B_{1/4}(5e_1)$。

存在一个**与 $X$、$N$ 无关的固定有限表**，其读数形如

$$
 \begin{split}
       T_{\lambda,s}
           &=\prod_{i=1}^{n_\lambda} X\big(
                         \psi_{\lambda i}(\,\cdot-s t_{\lambda i} e_1)\big),
              \qquad 0<t_{\lambda1}<\cdots<t_{\lambda n_\lambda},\\
       F_{\lambda,s}&=\left.\Delta_z \tau_z T_{\lambda,s}\right|_{z=0}.
 \end{split}                                                       \tag{1}
$$

$\tau_z$ 同时平移全部窗口。每个 $\psi_{\lambda i}$ 是固定实光滑紧支窗，允许带符号。$s$ 在一个固定非退化闭区间 $J$ 内，$1\in J^\circ$，窗口支撑两两有正距且都在 $D$。只移动窗心，窗形、窗宽固定。$F_{\lambda,s}$ 是有限个同样分离的磁积之和。这里的 $\lambda$ 仅作模板编号。

给定 $0<r\le1$，取 $J$ 内任意 $N$ 个互异实数 $s_j$。令 $C_{X,N}(r)$ 为满足

$$
        U\in L^2(\mathcal F_X(B_r)),\qquad
        E[U F_{\lambda,s_j}]=Q(F_{\lambda,s_j})
                             \quad\text{对全部 }\lambda,j          \tag{2}
$$

的最小二次范数。也可以只取 $s=1$，把 $N$ 项换成 $\partial_s^jF_{\lambda,s}|_{s=1}$，$0\le j<N$。每个 $X,N,r$ 下成本有限，见[固定表的有限成本](cost.md#有限表的有限成本)。以下的共同常数不依赖所选倍率之间的最小间距，也不依赖 $r$。

**结论。** 有固定 $C,c>0$ 及 $R_0$，使 $R=4^k R_0$，$k\ge0$ 时

$$
 \boxed{\displaystyle
   R^6 b_X(4R)
      \le C\left[e^{-cN/R}
               +(1+C_{X,N}(r))\,R g_X(R)^2\right].}              \tag{3}
$$

因此只有以下两种情形。

* 全部实际切线各有尺度律，此时所有成本均为零。
* 某一条实际切线 $X_*$ 没有尺度律。则对全部充分大的 $N$，

$$
   \boxed{\displaystyle
      \sup_{X\in\mathcal K} C_{X,N}(r)
          \ \ge\ c_*\frac{g_{X_*}(1/N)^2}{N}
          \ \ge\ c_*' N^{2\alpha-1}.}                            \tag{4}
$$

(4) 中左侧的见证可以随 $N$ 改变。特别地，**只须**固定 $r=1$，对一列 $N\to\infty$ 把上述最坏成本压到 $o(N^{2\alpha-1})$，即得所有切线各自尺度律。甚至可直接用 (3) 测 $R g_X(R)^2$ 加权的成本。该上盖待证。此判据本身不作尺度协变切线间的选择。

## 内球的剩余插入

取 (2) 的一个实现 $U$，可先中心化并翻号偶化，因为 $Q$ 翻号偶且消去常数，且对共同平移作 Laplace 算子后各测试均值为零。置 $M=1+\|U\|_2$。按[两道壳 (5)](cost.md)，有中心化、只读 $B_2$ 的 $W_U$，$\|W_U\|_2\le C M$，在外读数中实现 $\Delta_z\tau_z U|_0$。令

$$
        V=\theta_0-W_U,\qquad P(R)=\|E[V\mid\mathcal E_R]\|_2 ,
$$

$\theta_0$ 是 $B_1$ 内的有界应力迹代表，$\mathcal E_R$ 为球外资料。在 (1) 的全体支撑都位于 $x_1>4$ 时，

$$
        f_\lambda(s):=E[V T_{\lambda,s}]
                       =Q(F_{\lambda,s})-E[U F_{\lambda,s}].       \tag{5}
$$

本页使用物理坐标的共同平移，故没有[伸缩稿 (6)](cost.md)的 $s^{-2}$。在 $Q_x$ 中把 $x$ 平移转给全部窗只产生相反平移，二阶后符号为正。因而这些函数在指定的 $N$ 个点有零点，单点微分版本则有一个重数至少 $N$ 的零点。

以下反复用到较大的壳。对于 $R$ 足够大，在距原点 $cR$ 以外的读数中，可将 $W_U$ 改为一枚半径小于 $cR$ 的代表，二次范数至多

$$
                           C_c M\,g_X(R)^2 R^{-2}.                \tag{6}
$$

确实，先将 $U$ 投到半径 $cR/8$ 的球外。由翻号偶、中心化及[偶混合 (3)][base]，投影上确界至多 $C_c M g_X(R)^2$，由[开壳分隔][shell]仅读稍大的开壳。小平移时该投影跟随 $U$ 一起移动，仍给出同一配对。再用[平移微分 (2)][translation]的两层过渡代表，每层多 $C_c/R$，得到 (6)。同类区域上，$\theta_0$ 本身可用二次范数 $C_c R^{-3}$ 的点壳代表。

取 $G=R^3\Theta_X(4Re_1)$ 的有界小比例壳代表，$\|G\|_\infty\le C$，只读 $\mathcal E_R$。由 (6) 与 $V$ 的定义，

$$
              R^6 b_X(4R)\le C R^3 P(R)+C M R g_X(R)^2 .           \tag{7}
$$

第二项的严格小幂来自 $2\alpha>1$。与[外响应下盖](cost.md#外投影的递推)相比，(7) 可以把切线本身随 $R$ 改动。

## 一批共线位置的导数表

设 $A$ 只读 $B_1$，记 $h_{n,A}(z_1,\ldots,z_n)=E[A\prod X(z_i)]$ 的外部磁核。由[远球稿][patch]，各固定阶在分离紧集上有共同实解析界，乘以 $\|A\|_2$。每个 $n\ge1$ 先选**一组**共线点 $t_{n1}e_1,\ldots,t_{nn}e_1$，$t_{ni}$ 互异、递增且全在 $(5-1/16,5+1/16)$。取这些点上 $h_{n,A}$ 的所有混合偏导，允许对每一坐标单独求导，也包括零阶项。

给定任意 $\delta>0$，可选其中一个固定有限表 $L_\lambda$，使对每条切线及每个这样的 $A$，

$$
   \|E[A\mid\mathcal E_2]\|_2
       \le \delta\|A\|_2+C_\delta\max_\lambda |L_\lambda(A)| .    \tag{8}
$$

这里先限 $A$ 中心化，或在表中补常数。若不能，逐步穷尽这张可数表，抽出单位二次球内的反例列，全部指定偏导分别趋零而左侧一致离零。对每个 $n$ 的任意局部解析聚点，全 Taylor 系数在该组互异点为零，连通性使整个外域分离核为零。于是[远球稿 (1)][patch]的任何固定有限磁窗表都趋零，矛盾。这个论证要求各点各自的偏导，未从共线构形上的函数值单独作多变量延拓。

在 (8) 固定 $\delta=4^{-6}/2$。每项写成 $\partial^{\beta_1}_{z_1}\cdots\partial^{\beta_n}_{z_n}h_{n,A}$，令 $m_\lambda=\sum_i|\beta_i|$。在每一腿取固定小球内的光滑概率窗 $\rho_i$，令 $\psi_{\lambda i}=(-1)^{|\beta_i|}\partial^{\beta_i}\rho_i$。窗宽足够小，使在不同腿的时间投影上即有正间距，甚至 $s\ge 3/4$ 时也保持分离。$J$ 取为充分小的一段使 (1) 所述支撑条件成立。这就固定了窗口表。

对 $s=2R$，将 $V$ 投到 $\mathcal E_R$，再按 $X_{[s]}$ 换单位。所得 $A$ 只读单位球内的开壳，范数为 $P(R)$。由分部积分，$s^{m_\lambda}g_X(s)^{-n_\lambda} f_\lambda(s)$ 正好是 $L_\lambda(A)$ 所用偏导在各自半径 $O(1/s)$ 的窗口内的平均。由再多一次导数的统一界，两者之差至多 $C_\lambda P(R)/s$。在 (8) 取足够大的 $R_0$ 将误差并入首项，得

$$
        P(4R)\le 4^{-6}P(R)+
           C\max_\lambda (2R)^{m_\lambda}
                   g_X(2R)^{-n_\lambda}|f_\lambda(2R)|.           \tag{9}
$$

## 右半平面的界

固定一项，缩写 $m=m_\lambda,n=n_\lambda$。函数 $f_\lambda(z)$ 可在 $\Re z>3/4$ 全纯延拓。对 $\sigma=\Re z\ge 4/5$，有

$$
        |f_\lambda(z)|\le C \sigma^{-3-m} g_X(\sigma)^n
                                      (1+M \sigma g_X(\sigma)^2).
                                                                    \tag{10}
$$

详细说明这个联合复时间估计。以 $e_1$ 方向为时间。按[单张平面 Markov 性][plane]，两侧在给定界面记录后独立。两张相距 $t>0$ 的空平面间的转移为自伴压缩半群 $P_t=e^{-tA_0}$，$A_0\ge0$。这由平移强连续、反射和条件期望复合得到，也见[半群稿][semigroup]。在一段固定厚度的层中插入一枚有界读数 $Z$，两端平面上的双线性型 $E[f_{\rm left} Z g_{\rm right}]$ 的算子范数至多 $\|Z\|_\infty$，由 Cauchy。先在实时间逐面条件化，有限多个这样的层可按时间先后用空隙的 $P_t$ 串接。左端 $V$ 在第一个切面投影后只花二次范数，右端最后乘常向量。各层沿时间刚性移动时其算子不变，只有每个空隙长度改变。于是只要所有空隙的实部为正，就得到共同参数 $z$ 的全纯延拓，范数上盖为这些固定层的范数乘积。

磁窗虽非有界，可先在每一固定小壳用[磁点代表][point]及条件独立取有界替身，平移时壳一同移动。用充分小的固定层即可从时间 $2$ 之后开始，给出 $\Re z>3/4$ 的延拓和上盖 $C M$。这也覆盖 $\sigma$ 留在有界区间的情况。

对充分大的 $\sigma$，重新取各插入的层宽为 $c_\lambda\sigma$，$c_\lambda>0$ 足够小，使在 $z$ 的邻域中所有空隙实部为正。中心磁窗 $X(\rho_i)$ 的局部代表上确界为 $C_\lambda g_X(\sigma)$。对 $\psi_{\lambda i}$ 所含的 $|\beta_i|$ 个空间导数，逐个取壳内固定比例的分离平移 Ward 过渡，额外费用为 $C_\lambda\sigma^{-|\beta_i|}$。这表示对整个已磨光磁窗作平移微分，且只需与更远处读数配对。各腿合计至多 $C_\lambda \sigma^{-m}g_X(\sigma)^n$。左端用 (6) 和大壳的迹代表，二次范数至多 $C(\sigma^{-3}+M g_X(\sigma)^2 \sigma^{-2})$。这些替换先在 $\sigma$ 附近的实区间上同时成立。再用前段的层算子与全纯唯一性，给这条竖线上的 (10)。没有在复数位置给 $X$ 取值，也没有要求磁窗插入本身是有界乘子。

## 零点的传播

由 (10)，对实 $S$ 充分大，

$$
       |f_\lambda(S)|
          \le C S^{-3-m} g_X(S)^n
                    (1+ M S g_X(S)^2)\exp(-c N/S).               \tag{11}
$$

取圆心 $S$、半径 $S-4/5$ 的复盘，$J$ 取在 $(9/10,11/10)$ 内。每个指定零点到圆心的距离除以半径至多 $1-c/S$，按重数计入 Jensen 公式给因子 $\exp(-cN/S)$。若在圆心已为零则无需此步。还须保留 (10) 在圆心的幂数。沿圆周写
$\sigma=S-(S-4/5)\cos\theta$。由滑动幂，(10) 的上盖除以 $S^{-3-m}g_X(S)^n(1+ M S g_X(S)^2)$ 至多 $C(1+S/\sigma)^C$。而 $\sigma/S\ge c\theta^2$ 于 $|\theta|\le\pi$，故后一个倍数的对数平均有与 $S$ 无关的上界。Jensen 公式即给 (11)。零点可任意聚近。这里若先取整盘上确界再应用零点界，就会损失 (11) 的幂数。

## 迭代与选取切线

令 $a(R)=R g_X(R)^2$，$Z(R)=R^3P(R)$。由 (9)、(11)，

$$
       Z(4R)\le4^{-3} Z(R)+ C(1+M a(R))e^{-cN/R}.
$$

在 $R=4^k R_0$ 上迭代。$a(R/4^j)\le C4^{(2\gamma-1)j}a(R)$，且 $a(R)\ge c R^{1-2\gamma}$。故几何和及初值给

$$
                     Z(R)\le C e^{-c' N/R}+C M a(R).
$$

代入 (7) 即为 (3)。

若无尺度律的 $X_*$ 存在，按[迹判据][trace]有 $b_{X_*}(1)>0$。取 $R$ 为不超过 $\lambda_0 N$ 的最大 $4^kR_0$，$\lambda_0>0$ 充分小且固定。对

$$
                 X=(X_*)_{[1/(4R)]}
$$

应用 (3)。按[应力单位换算][compact]，左边是 $4^{-6}b_{X_*}(1)$。先使指数项小于这个常数的一半。于是

$$
       1+C_{X,N}(r)\ge \frac{c_*}{R g_X(R)^2}
         =\frac{c_* g_{X_*}(1/(4R))^2}
                        {R\,g_{X_*}(1/4)^2}.
$$

实际切线族对所有正倍率闭合，故这一步没有重新选择模型或温度。由 $R\asymp N$ 和严格滑动幂得到 (4)。若全部切线各有尺度律，$\Theta$ 和 $Q$ 消失，取 $U=0$ 即可。

## 尚缺

各固定有限表的配对相容只给出逐 $X,N$ 的某个有限成本，不提供 (4) 所需的反向增速。此页没有证明可选择 $U$ 满足次幂成本。若该界成立，仍需另行调用或证明全体尺度律下的全律选择。

[base]: ../../20261211-conformal-locality/field/base.md
[trace]: ../../20261211-conformal-locality/stress/trace.md
[point]: ../../20261211-conformal-locality/local/point.md
[translation]: ../../20261211-conformal-locality/local/translation.md
[shell]: ../../20261211-tangent-uniqueness/box/markov.md
[plane]: ../../20261211-tangent-uniqueness/fk/sharp.md
[mass]: ../../20261211-ising-c4-07-radial-comparison/metric/halfspace.md
[patch]: ../audit/patch.md
[semigroup]: ../../20261211-conformal-locality/stress/kernel.md
[compact]: ../../20261211-conformal-locality/trace/compact.md
