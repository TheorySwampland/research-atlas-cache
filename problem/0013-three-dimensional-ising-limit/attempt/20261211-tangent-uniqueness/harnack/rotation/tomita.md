# 整个楔上慢变化算子的向量半圈

固定一枚实际切线。只用[整楔稿的输入 1、2](wedge.md#输入及几何)及该稿所引 t16x 楔对偶、半圈，沿用其符号。这里不要求 $z_n$ 有梯度尾或推进模。**第 2 条是有界局域元的图交换。** 仅有应力交换时须先另证第 2 条，例如按 c4-07 [趋零降频稿](../../../20261211-ising-c4-07-radial-comparison/bending/doppler.md)中所引的有界算子版本。下文给出向量关系与单边任意有界插入的 KMS 关系，保留涂抹实平移。没有把[整楔稿 (3)](wedge.md)的一点期望误差用于撤掉向量中的涂抹。

## 实时间和快度

取 $\|C\|\le1$，$C\in\mathcal W_+(L)$。记 $1\le D\le L/4$。任取
$$
                  |q_0|+|q_1|\le L-3D,\qquad q_2\in\mathbb R .
$$
取支在三维单位球中的固定实光滑概率核 $\phi$。定义
$$
  C_D=\int \phi(v)\tau_{q+Dv}C\,d^3v,\qquad
  F(w)=\int_{\mathbb R} k(u-w)\alpha_u(C_D)\,du .
$$
这里 $k$ 整，任一固定水平条带上比任一实指数衰减快，例如方差 $\sigma^2>0$ 的概率高斯。允许以弱积分定义，$F$ 算子范数整，$F(w+t)=\alpha_t F(w)$ 对 $t$ 实成立。反射 $F(w)^\sharp=J F(w)^* J$ 是 $w$ 的整函数，平移中心变为 $jq=(-q_0,-q_1,q_2)$。亦可从 $C\in\mathcal W_+(0)$ 开始，将卷积核整体向正纵向挪 $3D$，使卷积后的算子在 $\mathcal W_+(D)$ 内。

给定 $b<\infty$，对 $w=s+i\theta$，$|\theta|\le b$，$h=e^{|s|}/D\le1$，有
$$
 \boxed{\begin{aligned}
    \|E^{-m}(F(w+i\pi)-F(w)^\sharp) z_n\|&\le C_b(\delta_n+h),\\
    \|(F(w+i\pi)-F(w)^\sharp) z_n\|&\le C_b\sqrt{\delta_n+h}.
 \end{aligned}}                                                       \tag{1}
$$
常数另依赖固定核及输入的固定上盖，独立于 $C,L,q,D,s$ 及 $M_n$。左楔将 $+i\pi$ 换为 $-i\pi$。对**任意** $H\in\mathcal W_+(0)$，$\|H\|\le1$，有
$$
 \boxed{\quad
     |\omega_n(HF(w+2i\pi))-\omega_n(F(w) H)|
                           \le C_b\sqrt{\delta_n+h}.
       \quad}                                                         \tag{2}
$$
$H$ 可依赖全部参数，无须能量条件。故 $D\to\infty$ 时在整个实时间区间 $|q_0|\le L-3D$（取 $q_1=0$），以及 $|s|\le\log(D/M)$，误差上盖为 $C_b\sqrt{\delta_n+1/M}$，$1\le M\le D$。可使 $D=o(L)$、$M\to\infty$，没有 $L$ 与 $n$ 的相对速度限制。这里比较同时反射的两侧时间，未主张同侧零时与 $q_0$ 时的态等同。

## 实平移图与交换

令 $R_u=\alpha_u C_D$，$h_u=e^{|u|}/D$，$p$ 在输入规定的固定紧集。对 $R_u$、$R_u^*$ 和二者的反射均有
$$
 \begin{aligned}
    \|E^m R_u E^{-m}\|&\le C(1+h_u)^m,\\
    \|E^m(\tau_p R_u-R_u) E^{-m}\|&\le C h_u (1+h_u)^m .
 \end{aligned}                                                        \tag{3}
$$
由[整楔稿 (2)](wedge.md)的平移核换元，时间微分 $j$ 次支付 $C_j h_u^j$，固定平移差多付一个 $C h_u$。核的中心 $q$ 和 $C$ 支撑的大小均不进入此界。由于 $h_u\le h e^{|u-s|}$，(3) 积分后，对 $X=F(w+i\pi)$、$Y=F(w)^\sharp$ 及其伴随，第一行图至多 $C_b$，第二行至多 $C_b h$。按对偶也有相同的负图估计。

先取 $C$ 为严格含于原楔中的有界局域收缩。每个实 $u$ 时，$R_u$ 为严格含于正楔中的平移光滑元，反射在负楔。积分 (3) 并用[输入 2](wedge.md#输入及几何)，有负图等式
$$
       B_{n,p}^+X\Omega=X B_{n,p}^+\Omega,\qquad
       B_{n,p}^-Y\Omega=Y B_{n,p}^-\Omega.                           \tag{4}
$$
确实每个实 $u$ 时可先在较大的内菱形上作交换，再按 (3) 取积分。在固定 $n$ 可用 $M_n$ 说明收敛。一般 $C$ 由内菱形的收缩作强星逼近。平移卷积及各固定阶核微分在强星拓扑收敛，由 (3) 和核衰减，$X\Omega,Y\Omega$ 在 $E^m$ 图中收敛。对偶侧可先配固定图向量，故 (4) 保留。无需对 $C$ 作推进微分。

在真空上有精确半圈 $X\Omega=Y\Omega$。事实上 $U_{u+i\pi} C_D\Omega=\alpha_u(C_D^\sharp)\Omega$，由真空模半圈及 $U_u\Omega=\Omega$。乘 $k(u-w-i\pi)$ 后移围道至 $\operatorname{Im}u=\pi$ 即得等式，半圈向量在闭带有界。任意固定的复 $w$ 都适用。

## 从真空到响应向量

先配负图。把 $X$ 移过输入的 $T(p)$，用 (3) 以及 $\|E^{-m}B_{n,p}^+\Omega\|\le C$，再用 (4)，得到
$$
   X z_n^+
      =\int T(p) B_{n,p}^+ X\Omega\,dp+O_{E^{-m}}(C_b h) .
$$
把型换为 $B_{n,p}^-$，只多付 $C_b\delta_n$，因 $\|E^m X\Omega\|\le C_b$。用 $X\Omega=Y\Omega$，按 (4) 及 (3) 逆序回到 $Y z_n^-$。最后用 $Y$ 的负图有界性和 $\|E^{-m}(z_n^+-z_n^-)\|\le C\delta_n$。得到 (1) 第一行。另一方面，$X z_n,Y z_n$ 的 $E^m$ 图均不超过 $C_b$，插值得第二行。若涂抹后的响应有全部固定正图一致有界，同一证明可将第二行的 $1/2$ 换成任意固定的 $a<1$。

为证 (2)，对 $w+i\pi$ 使用 (1)，先把右槽 $F(w+2i\pi)z_n$ 换为 $F(w+i\pi)^\sharp z_n$。后者中的算子与 $H$ 对易。把它移到左槽，再对右楔整函数 $G(v)=F(\overline v)^*$ 用 (1)，参数 $v=\overline w-i\pi$。得到
$$
       \|(F(w+i\pi)^\sharp)^* z_n-F(w)^*z_n\|
                       \le C_{b+\pi}\sqrt{\delta_n+h}.
$$
合并即得。全部估计也可给两个不同固定涂抹波的矩阵元，只须两份输入同时成立。

## 一侧的快度频率

对实 $s$ 和 $\lambda\ge0$，记 $\gamma_\sigma$ 为方差 $\sigma^2$ 的概率高斯。有
$$
 \boxed{\quad
  \left\|\int \gamma_\sigma(u-s)e^{i\lambda(u-s)}
                      \alpha_u(C_D) z_n\,du\right\|
   \le e^{-\pi\lambda+\pi^2/(2\sigma^2)}\|z_n\|
                         +C_\sigma\sqrt{\delta_n+h}.
         \quad}                                                       \tag{5}
$$
确实取 $k(v)=e^{-\pi\lambda+\pi^2/(2\sigma^2)}
\gamma_\sigma(v)e^{i(\lambda-\pi/\sigma^2)v}$，则
$k(v-i\pi)=\gamma_\sigma(v)e^{i\lambda v}$。在 (1) 的证明中，用于图上盖和交换的只有两条积分线 $k(v)$ 及 $k(v-i\pi)$，在这两条线上核的绝对值均由 $C_\sigma\gamma_\sigma(v)$ 上盖，一致于 $\lambda\ge0$。真空移围道只需每个固定 $\lambda$。再用 $\|F(s)^\sharp\|\le e^{-\pi\lambda+\pi^2/(2\sigma^2)}$。

(1)、(5) 适用于有限族 $C_j$ 取输出的平方和范数，只须两项
$\sum C_j^*C_j\le1$、$\sum C_j C_j^*\le1$ 同时成立。实平移核与推进积分在列算子范数做 (3)，反射交换列和行。型替换在每分量用同一型作用，按平方和范数估计 $X_j\Omega$，其余各项同理。常数不随列数增长。单有第一项时反射列未必有同一上盖。

**限度**　(5) 消去一侧的大快度频率。对于固定的快度频率，玻尔兹曼因子不随距离衰减。尤其不能据此消去全部恰为 $1/L$ 阶的实时间降频。
