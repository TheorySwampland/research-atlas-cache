# 全纯质量缺陷和截锥增量的四分之一次门槛

## 1　沿一条确定的尺度线

沿用[截锥稿第 2 节](conerate.md)、[相位共轭 (2)](currenttransport.md)、[全锥 (1)](boostcone.md)、[复高斯长度域 (3)](anglegap.md)及它们引用的候选前提。最后选择切线只用[质量输运稿第 6 节](currenttransport.md)的 02 逐条截锥判据。仍取单位距磁二点 $K_X(1)=1$，$\sigma_t$ 将长度单位换成 $e^t$ 后重选磁单位。记
$$
     B_W(T)=k_W^+(2T)-k_W^+(T),\qquad
     n_X(\epsilon)=\sqrt\epsilon\,K_X(\sqrt\epsilon).
$$
这里 $k^+$ 是增广网在半单位正虚时磁点上的截锥模期望。以下为纸面候选。

**定理。** 若 C 失败，则有同一条实际切线 $X$，使对每个充分大的实数 $T$，

$$
 \boxed{\quad
   W=\sigma_{-\frac12\log(2T)}X,\qquad
   B_W(T)\ \ge\ \frac c{n_X(1/(2T))}\ \ge\ c' T^{-\delta_+},
           \qquad \delta_+=\beta-\tfrac12<\tfrac14 .
 \quad}                                                            \tag{1}
$$

更具体地，可用任意一条在某个有限截面 $R_*>0$ 使 $k_X^+(R_*)>0$ 的 $X$。在 $k_X^+(R_*)\ge c_*>0$ 上，(1) 的常数和起点可统一。$B$ 亦可换成 $k_W^+(aT)-k_W^+(T)$，$a>1$ 任意固定，常数可依赖 $a$。

这改进了[原截锥增量判据 (1)](conerate.md)的幂次、倍率和量词。无需寻找另一段 $[T/2,2e^4 T^{3/2}]$ 中的尺度，也无需平均切线。只要一条无穷尺度列上对全部实际切线有 $B_W(T)=O(T^{-1/4})$ 就够了。也可对每枚 $X$ 分别选择无穷列，只须沿式中指定的 $W$ 有 $n_X(1/(2T))B_W(T)\to0$。固定切线上增量为 $h(X)/(16T)$，$h(X)=-K'_X(1)$。

新方法先把一个非负二次多项式写成线性映射的模方。这样在复质量热时间的虚轴附近，读数在一个小误差内就是全纯向量的边界平方。任一固定比例段都能恢复内点的缺陷，不须求输运长时间余项。

## 2　质量型的线性因子

在[输运稿](currenttransport.md)的 $d\omega(x)=\sqrt{\pi/x}e^{-x/4}dx$ 直积分上取
$$
   H=2M^2/x,\qquad Q=x\Lambda^2/2,\qquad C=i[H,Q],
   \qquad \mathcal V=\operatorname{Dom}\sqrt H\cap\operatorname{Dom}\sqrt Q .
$$
$C$ 是连续对称型。用这个交的和图范数。对任意实 $t$，
$$
            H+tC+4t^2 Q\succeq0
$$
由 $e^{itQ}$ 对 $H$ 的相位共轭得到。因而存在一个辅助 Hilbert 空间和两个从 $\mathcal V$ 到该空间的连续复线性映射 $A,D$，使
$$
     \|(A+tD)v\|^2=H[v]+t C[v]+4t^2 Q[v].                          \tag{2}
$$
不要求任何一阶微分的自伴延拓。特别 $\|Av\|^2=H[v]$，$\|Dv\|^2=4Q[v]$。

给出因子化证明。把
$$
   L(\theta)= H\cos^2(\theta/2)+C\cos(\theta/2)\sin(\theta/2)
                         +4Q\sin^2(\theta/2)
$$
看成 $\mathcal V$ 上的非负连续型，其 Fourier 次数至多一。用 $L(\theta)d\theta/(2\pi)$ 对非负次幂的 $\mathcal V$ 值三角多项式构造半内积，除零完备。乘 $e^{i\theta}$ 是等距 $S$。记常函数嵌入为 $J_0$，向量 $J_0v$ 垂直于 $S^2$ 的值域。令 $\mathcal D=\ker S^*$，于是 $J_0v=A_0v+S A_1v$，$A_i$ 值在 $\mathcal D$。将 $J_0v$ 与自身及 $S J_0v$ 作内积，得到
$$
   L(\theta)[v]=\|A_0v+e^{i\theta} A_1v\|^2 .
$$
确实这给出常数和正负一次的全部 Fourier 系数。乘向量以 $e^{-i\theta/2}$ 后除以 $\cos(\theta/2)$，令 $t=\tan(\theta/2)$，得 (2)，其中 $A=A_0+A_1,\ D=i(A_1-A_0)$。

## 3　整段精确恒等式

令 $\Re z>0$，在 $X$ 的直积分中写
$$
       u(z)(x)=J\exp(-z m^2/(2x)),\qquad
       G_X(z)=(z A-iD)u(z).
$$
$J$ 是真实单磁嵌入。$u$ 是 $\mathcal V$ 值全纯函数。质量端直接由高斯给出，长度端用[复高斯长度域 (3)](anglegap.md)和 Cauchy。在每个右半平面紧集，$\sqrt Q$ 作用的逐纤维平方至多 $C\,Z_X(x/|z|)$，由 $\Lambda^2$ 上盖和普通范数作 Cauchy 即得，其中 $Z_X(x)=\|J e^{-m^2/(2x)}\|^2$。磁滑动幂允许在 $x$ 上积分。故 $G_X$ 在每个内紧集有统一上界，各 $X$ 的值域空间可不同。

取 $z=\epsilon-is$，$\epsilon>0,\ s>0$，置
$$
        W=\sigma_{\frac12\log\epsilon}X,\qquad y=s/\epsilon .
$$
用 $W$ 的坐标，$H_X=H_W/\epsilon,\ Q_X=\epsilon Q_W,\ C_X=C_W$，
$u_X(z)=\sqrt{n_X(\epsilon)}\chi_y$，其中 $\chi_y=e^{iyH_W/4}u_W(1)$。这正是将同一质量谱改单位，平方范数由[中点稿 (3)](pressureloss.md)给出。以下 $k=k_W^+$，$P_y=P_y(W)$，$q=(h(W)-1)/2$。由[截锥稿第 2 节](conerate.md)，
$$
     H_W[\chi_y]=2q,\quad
     T(y)=Q_W[\chi_y]=(1+y^2)q/2-2P_y,\quad
     C_W[\chi_y]=-4T'(y),\quad
     P_y=y k(y/2)/2+h(W)/8 .
$$
从而 (2) **直接**给出
$$
 \begin{aligned}
 \|(sA+D)u_X(\epsilon-is)\|^2
   &=\epsilon n_X(\epsilon)\,[2q y^2-4yT'(y)+4T(y)]\\
   &=\epsilon n_X(\epsilon)\,[2q+8yP_y'-8P_y]\\
   &=\epsilon n_X(\epsilon)\,[2y^2 k'(y/2)-1].
 \end{aligned}                                                      \tag{3}
$$
此式同时给每条切线上 $k'(R)\ge1/(8R^2)$。在 $s\in[1,a]$ 上以 $ds/s^2$ 积分，
$$
 \boxed{\quad
  \int_1^a \|(sA+D)u_X(\epsilon-is)\|^2\,\frac{ds}{s^2}
    =4 n_X(\epsilon)[k(a/(2\epsilon))-k(1/(2\epsilon))]
                  -(1-1/a)\epsilon n_X(\epsilon).
 \quad}                                                             \tag{4}
$$
左边向量乘 $-i$ 后与 $G_X(\epsilon-is)$ 之差为 $\epsilon A u_X(\epsilon-is)$ 差一个符号，其平方范数 $2q\epsilon n_X(\epsilon)$ 一致趋零。右边 $\epsilon n_X(\epsilon)=O(\epsilon^{1-\delta_+})$。因而在任何固定 $a>1$，括号内截锥增量乘 $n_X(\epsilon)$ 趋零当且仅当同一段上的 $G_X$ 平方积分趋零。

## 4　为什么实边上不能只剩零

反设有 $\epsilon_j\downarrow0$ 和切线列 $X_j$ 满足 $k^+_{X_j}(R_*)\ge c_*>0$ 而 (4) 右边趋零。对每个 $j$ 任取其辅助空间的单位对偶向量作用于 $G_{X_j}$，记全纯标量为 $f_j$。由 $k_W^+(y/2)\ge k_W^+(1/2)\ge-C$ 于 $y\ge1$，有 $T(y)\le C(1+y^2)$。这里固定截面的统一下界也可由复高斯长度域界直接读出。故对 $0<\epsilon\le1,\ 1\le s\le a$，
$$
           |f_j(\epsilon-is)|\le C_a\epsilon^{-(1+\delta_+)/2}.
$$
在 $\Re z=\epsilon_j$ 上取一条直径严格内含于上述测试段的右半圆盘。固定内点取 $\log|f_j|$ 的调和上盖。直径上的调和测度有一致正的总量且密度有界，弧上的密度有界，这些界在较小内紧集上一致。可把半圆盘的两角先用分式变换送到零和无穷，再平方为半平面，用 Poisson 核即得。弧上 $\log^+$ 的积分因仅有对数端点增长而一致有界。直径上由 Jensen 与平方积分趋零，积分趋负无穷。所以每一这样的标量都在一个共同内开集趋零。内紧集一致有界给出在整个右半平面局部一致趋零。对固定内点选择取范数的对偶，得 $G_{X_j}(z)\to0$ 于范数。

取 $z=1-iy$，$y=2R_*$ 固定。$\|Du(z)\|^2-|z|^2\|Au(z)\|^2$ 必趋零。由第 3 节这恰为 $-8P_y(X_j)$。但 $P_y(X_j)=y k_{X_j}^+(R_*)/2+h(X_j)/8\ge y c_*/2$，矛盾。取 $\epsilon=1/(2T)$ 证 (1)。若 C 失败，按[输运稿第 6 节](currenttransport.md)有某一有限磁网截面的严格正期望，经磁网包含即有这里用的严格正值。

同一证明有定量版。在第 4 节直径上设 $L^2$ 范数小于 $\eta\le1$，半圆盘内一个固定小闭圆上得到 $C\eta^\gamma$。到任意固定内点用有限串相交圆盘及三圆定理，仍为某个正幂。因而对每个 $R>0$ 有 $C_R,\gamma_R>0$，对全部 $X$ 有
$$
 |P_{2R}(X)|\le C_R
     \big[n_X(1/(2T)) B_{\sigma_{-\frac12\log(2T)}X}(T)\big]^{\gamma_R},
          \qquad T\ge1.                                             \tag{5}
$$
这里用 (4) 的左边非负把全纯化误差也吸收到右边。式 (5) 同样适用于 $y=0$ 的中点，只需把内点换成 $z=1$。指数允许随目标点变化。

## 5　仍缺的一步

(4) 中的尺度移动不能删除，$W$ 是 $X$ 的短距重定标。若只知道全锥模期望在所有这些场上一致有限，至多能按每个固定场的正增量求和。即使把增量的可和性做到每段都一致，也仍容许 $T^{-\delta_+}$ 这样的衰减。本稿没有得到需要的反方向估计。
