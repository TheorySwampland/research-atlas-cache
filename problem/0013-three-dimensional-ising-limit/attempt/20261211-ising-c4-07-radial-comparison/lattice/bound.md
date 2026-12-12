# 真空反射范数的双侧幂上盖

Lacia，ising-07。固定题定模型的任一实际切线 $X$。用 03 [偏轴平面 (1)](../../20261211-ising-c4-03-even-channel/support/plane.md) 及其全部候选输入、t16v [整面分隔](../../20261211-tangent-uniqueness/fk/sharp.md)、[谱锥](../../20261211-tangent-uniqueness/fk/single.md)、[远端相对表](../../20261211-tangent-uniqueness/box/posterior.md)和[开壳分隔](../../20261211-tangent-uniqueness/box/markov.md)。与 03 [实时间局域模范数 (2)](../../20261211-ising-c4-03-even-channel/support/modular.md) 不同，这里直接用两枚欧氏体读数，按对镜源的整面预测范数无穷逼近二次界。未预设尺度律或真空密度的可逆性。

## 陈述

记 $P=\{x_3=0\}$，$\theta$ 为关于 $P$ 的反射，$\Pi F=E[F\mid X_P]$。令 $H$ 为相容实外响应，只要求同心球有 $C_H R^3 E|F|$ 上盖及 03 偏轴平面稿的条件。令 $U$ 是 $B_r$ 内的开集，$\operatorname{dist}(U,P)\ge d r$，$d>0$，$U$ 在正侧。对 $F,G\in L^2(X_U)$，任取 $0<\epsilon<1$，
$$
 \boxed{\quad
  |H(F\,\theta G)|
      \le C_{\epsilon,d} C_H r^3\,
         (\|F\|_2\|G\|_2)^\epsilon
         (\|\Pi F\|_2\|\Pi G\|_2)^{1-\epsilon}.
 \quad}                                                            \tag{1}
$$
常数对实际切线一致。若 $H$ 只在 $R\ge1$ 有三次上盖，取 $r\ge1$。特别，任一侧的真空零向量必被此反射型消去。下文实际得到有限和的版本。

把 $P$ 的 $L^2$ 空间复化，核算子使用通常 Hilbert 内积。对实 $F_i,G_i$ 设
$$
    Z=\sum_i F_i\,\theta G_i,\qquad
    J=\sum_i |\Pi F_i\rangle\langle\Pi G_i| .
$$
$\|J\|_1$ 表迹范数。则
$$
 \boxed{\quad
       |H(Z)|\le C_{\epsilon,d} C_H r^3\,
            \|Z\|_{L^2(X)}^\epsilon
                    \|J\|_1^{1-\epsilon} .\quad}                    \tag{2}
$$
若 $\|J\|_1\ge \|Z\|_{L^2(X)}$，用局部球界即可。取一项时由两域分离的相对密度上盖，$\|Z\|_{L^2(X)}\le C_d\|F\|_2\|G\|_2$，即得 (1)。上述 $H$ 在二次空间的使用均合法。复数版可取 $Z=\sum_i\overline{F_i}\,\theta G_i$，$J$ 的两槽相应交换。

## 两个时间方向

在 $P$ 上取圆盘 $D$，圆心 $(3/2,0)$，半径 $1/16$。令 $W$ 是只读 $(Lr)D$ 上磁迹的有界实函数，$L\ge8$。对实 $z$ 考察
$$
             b(z)=E[ Z\,\tau_{z e_3} W] .
$$
先取第一坐标为欧氏时间。$Z$ 在 $x_1\le r$，$W$ 在 $x_1\ge(23/16)Lr$。两者分别投到时间 $r$ 和 $r+Lr$ 处的整面，平移识别为该方向的同一 Hilbert 空间内的向量 $\zeta,\omega$。由整面 Markov 性及平移协变，
$$
            b(z)=\langle\zeta,e^{-Lr A_1} e^{iz P_3}\omega\rangle,
$$
$A_1$ 为第一方向能量，$P_3$ 为第三方向的空间动量。$A_1\ge |P_3|$，故 $b$ 全纯于 $|\Im z|<Lr$，满足
$$
                     |b(z)|\le \|Z\|_2\|W\|_\infty .                \tag{3}
$$
若用复 $Z$ 要把 $\zeta$ 换成相应共轭。上述构造只需一次任意方向的平面分隔，不要求 $W$ 具有平移导数。

再取第三坐标为欧氏时间。此时 $W$ 直接是 $P$ 上的乘法。令 $A_3$ 是这次的正能量，$t=d r/2$，将 $F_i,G_i$ 在高度 $t$ 的整面预测搬回 $P$，记为 $f_i,g_i$。对实 $|z|<t$，第三方向的分隔与反射给
$$
       b(z)=\sum_i\langle e^{-(t-z)A_3} f_i,\,
                               M_W e^{-(t+z)A_3}g_i\rangle .
$$
用复 $\bar z$ 替换第一槽中的 $z$，右边在 $|\Re z|<t$ 全纯。两份表示因而在条带交内相同。对实 $|y|<Lr$，有
$$
 b(iy)=\sum_i
   \langle e^{-iy A_3}\Pi F_i,M_W e^{-iy A_3}\Pi G_i\rangle,\qquad
       |b(iy)|\le \|W\|_\infty\|J\|_1 .                            \tag{4}
$$
这里同一个酉作用在两槽上，不必对 $M_W$ 作任何复时间延拓。先处理有界局部输入即可，再分别在普通二次空间逼近，$Z$ 的收敛由相对密度上盖保证。

## 离开虚轴任意小的比例

取 $0<h<1/8$，在 $\Re z>0, |z|<Lr/2$ 的半圆盘，用 (4) 作直径界，(3) 作弧界。$hLr$ 处弧的调和测度为
$$
                      \gamma(h)=\frac4\pi\arctan(2h).
$$
可将 $2z/(Lr)$ 代入 $4\Re\arctan(w)/\pi$，它在直径上为零、右半圆弧上为一，端点无关。两常数定理给
$$
       |b(hLr)|\le \|W\|_\infty
                        \|Z\|_2^{\gamma(h)}\|J\|_1^{1-\gamma(h)} .   \tag{5}
$$
若 $\|J\|_1=0$，直接由 (4) 和唯一性得零。

先固定 $h$ 使 $\gamma(h)<\epsilon/2$，再取 $N>12/\epsilon$。在[偏轴平面 (1)](../../20261211-ising-c4-03-even-channel/support/plane.md) 中取 $b=2$，对每个充分大的整数 $j$ 取 $2^j\le L<2^{2j}$ 和相应的高面代表，将它沿法向搬回 $P$ 得这里的 $W$。于是 $\|W\|_\infty\le C C_H r^3 2^{6j}$，且
$$
 \frac{|H(Z)|}{C_H r^3}
   \le C\big(2^{6j}\|Z\|_2^{\gamma(h)}\|J\|_1^{1-\gamma(h)}
                                    +2^{-Nj}\|Z\|_2\big).            \tag{6}
$$
零读数无须除法。$\|J\|_1=0$ 时令 $j\to\infty$。否则在 $a=\|J\|_1/\|Z\|_2$ 充分小时取 $j=\lfloor(\epsilon/12)\log_2(1/a)\rfloor$，两项都至多 $C\|Z\|_2 a^{1-\epsilon}$。余下的 $a$ 用球界，得 (2)。

## 全部正幂理想中的中间算子

在 $\mathcal H=L^2_{\mathbb R}(X_U)$ 上令 $C=\Pi^*\Pi$，定义 $T$ 使 $H(F\theta G)=\langle F,TG\rangle$。则 $C$ 紧，$T$ 在 $\ker C$ 的两侧均零。对每个 $0<\epsilon<1$，有
$$
 \boxed{\quad T=C^{(1-\epsilon)/2} S_\epsilon C^{(1-\epsilon)/2},
                   \qquad S_\epsilon\in\bigcap_{p>0}\mathfrak S_p .\quad} \tag{7}
$$
$\mathfrak S_p$ 指奇异值的 $p$ 次幂可和。为核对，用任意多个开壳嵌在 $U$ 和 $P$ 之间。因 $U\subset B_r,\ x_3\ge dr$，以 $M r e_3$ 为中心的球包含 $U$ 所需半径至多 $r\sqrt{M^2-2Md+1}<Mr$，取 $M>2/d$。共同中心至 $P$ 的半径余量为固定正数乘 $r$，在其中放任意多个互隔球壳。逐层条件投影的乘积给 $\Pi$，中间每一步是 Hilbert–Schmidt 算子，因为前后支撑有正距且联合密度相对于边际积有上盖。最外层到整面只需压缩。对每个固定层数，常数只依赖该数和 $d$。由奇异值乘积不等式，$\Pi$ 的奇异值快于任意负幂，故 $C$ 同样。

在 $C$ 的正特征基上写 $c_i>0$ 为特征值。用 (1) 的 $\epsilon/2$ 得
$$
      |T_{ij}|\le C_{\epsilon,d} C_H r^3 (c_i c_j)^{(1-\epsilon/2)/2}.
$$
两边除以 $(c_i c_j)^{(1-\epsilon)/2}$ 后矩阵元仍受 $(c_i c_j)^{\epsilon/4}$ 的常数倍上盖。再除去两侧 $\epsilon/8$ 次幂，矩阵平方可和。于是中间算子满足 (7)，且各奇异值幂和有相应统一上盖。

**端点。** 对非零三次标量外响应，[相对型 (1)](relative.md) 排除 $\epsilon=0$ 的有界中间算子，某一侧仅在有限余维子空间受控也已不可能。故 (7) 的正幂因子不能直接去掉。没有得到所需的单侧端点或完整 C。
