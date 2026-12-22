# 九次权的临界乘子

[入口](ATTEMPT.md) · atlas-69

此处给出用于 $SU(3)$ 全通道的标量恒等式。目标是九维相对运动在阈值处的临界平方质量衰减 $r^{-5}$。取九次而只在当前检验环带要求严格正余量，避免将次临界常数取极限。方法借鉴[旧单元临界树权及自适应正则化](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/fixed-rank-mellin-plateau-current.md)，下文的端点构造、变斜率截断和起始方式另作证明。

## 要求

在三单体的正交 Jacobi 空间 $Z=\mathbb R^9\oplus\mathbb R^9$ 上写 $\rho=|z|$。对每个二分用 $(x,y)$ 表示二聚体内部和外部相对向量，$s=|x|$，$r=|y|$，$t=s/r$。不同二分的 $s^2$ 之和至少是 $\rho^2/2$，这是两条 Jacobi 内轴夹角的余弦绝对值为 $1/2$ 的结果。因此取充分小的 $\delta$ 时三条锥 $t<2\delta$ 互不相交。

令 $L\ge1$ 是检验尺度，设

$$
h(u)=(1+u/L)^{-7},\qquad b(u)=u^8h(u),\qquad
j(u)=u/(L+u).
$$

要构造光滑正一次齐次凸函数 $q\asymp\rho$（光滑性只在原点外），势函数 $g$ 和正辅助权 $W$。记 $H_g=\nabla^2g$，$\mathcal R_W[g]=-W^{-1}\operatorname{div}(H_g\nabla W)-\Delta^2g/4$。结论是

$$
g=\int_0^q b(u)\,du,\qquad
H_g\ge0,\qquad
\mathcal R_W[g]\ge c\rho^5 h(\rho)j(\rho).
\tag{1}
$$

常数 $c>0$ 不依赖 $L$。$q=\rho$ 在锥外，每条锥深处 $q=c_0 r$，其中 $c_0$ 是同一个固定常数。更深处 $W=s^{-9/2}W_y$，$W_y=r^{-7}h(c_0r)^{-1/2}$，所以在此 $g$ 和 $W$ 的所有需要的宏观对数导数与九维外运动的一致。$W$ 的奇点 $s=0$ 仅在三体公式中出现，物理分片在到达该处以前已切换到二分。

将运动的起点设为 $S\ge1$。取 $\zeta$ 为非减光滑截断，在 $[0,1]$ 为零，在 $[2,\infty)$ 为一，取成光滑函数的平方。以

$$
g_{S,L}=\int_0^q\zeta(u/S)b(u)\,du
\tag{2}
$$

代替 $g$。在 $q\ge2S$ 仍有 (1)，在 $q\le S$ 所有导数为零。在 $S<q<2S$，Hessian 仍非负且 $\mathcal R_W[g_{S,L}]\ge-C\rho^5 h(\rho)$。同样的断言适用于二分的 $q=c_0r,W=W_y$。

## 径向恒等式

先在九维上取径向势导数 $b_*(r)>0$ 和径向权 $w$。写 $D=r\partial_r$，$\mu=D\log b_*$，$a=-D\log w$。径向 Hessian 的本征值是 $b_*'$、$b_*/r$，代入可得

$$
\mathcal R_w
=-b_*'''/4+(a-4)b_*''/r+
\big(a(7-a)+Da-12\big)b_*'/r^2+12b_*/r^3 .
\tag{3}
$$

当 $a=(6+\mu)/2$ 时，$r^3\mathcal R_w/b_*$ 等于

$$
Q(\mu)=\tfrac14\big((\mu+6)(8-\mu)+(\mu-1)D\mu-D^2\mu\big).
\tag{4}
$$

对 $b_*(r)=c_0 b(c_0r)$，$\mu=1+7u$，$u=L/(L+c_0r)$。有

$$
4Q=7(1-u)\big(\mu+6-u(\mu-2u)\big)\ge42(1-u).
\tag{5}
$$

这证明二分结论。另一个要用的恒等式是从 $a_0=(6+\mu)/2$ 改为 $a_0+d$ 时，(4) 增加

$$
d D\mu+\mu(Dd-d^2).
\tag{6}
$$

在十八维，锥外取

$$
W_{\rm ext}=\rho^{-7}\big(\textstyle\sum_{i=1}^3 s_i^{-9/2}\big) h(\rho)^{-1/2}.
\tag{7}
$$

此处 $s_i$ 是三种内部 Jacobi 半径。写 $W_{\rm ext}=w(\rho)\omega(z/\rho)$。$h=1$ 时径向次数为 $-23/2$。对每个 $\rho^{-7}s_i^{-9/2}$ 作 Laplace 运算，利用 $\nabla\log\rho\cdot\nabla\log s_i=\rho^{-2}$ 得

$$
-\Delta(\rho^{-7}s_i^{-9/2})/(\rho^{-7}s_i^{-9/2})=(45/4)s_i^{-2}.
$$

对一般径向 $g$，角项对 $\rho^3\mathcal R_W/b$ 贡献 $-\Delta_{S^{17}}\omega/\omega$。径向部分用 $a=(15+\mu)/2$，在 (4) 中将 $(\mu+6)(8-\mu)$ 换成 $16^2-(\mu-1)^2$；这是将 $\Delta f=f''+17 f'/\rho$ 代入定义的结果。由刚算出的 Laplace 恒等式，角项恰去掉新增常数 $(16^2-7^2)/4$ 并添上

$$
\frac{45}4\rho^2\frac{\sum_i s_i^{-9/2}s_i^{-2}}{\sum_i s_i^{-9/2}}.
$$

于是 (5) 亦给出锥外结论。

## 平滑过渡

在一条锥中设

$$
q=r f(t),\qquad f=(1+2F)^{1/2},\qquad
F'=t H(t),\qquad F=t^2/2\quad(t\ge\delta/4).
\tag{8}
$$

$H$ 是非减光滑函数，$0\le H\le1$。取 $\beta=17/4$。先在 $\log t$ 轴上选对数斜率 $\lambda=D_t\log H_0$，$D_t=t\partial_t$。使 $\lambda$ 单调从左侧的 $\beta$ 降到右侧的零，到 $\log(\delta/4)$ 已经恒零，两个端点之外为常数。将过渡区预先取得足够长，使 $|D_t\lambda|+|D_t^2\lambda|$ 任意小。由从右侧的 $H_0=1$ 积分，得到在原点附近 $H_0=c_\delta t^\beta$。过渡长度先固定，$\delta$ 缩小时只是平移对数区间，所有对数导数界均一致。最后取 $\eta$ 很小，令 $H=H_0\zeta(t/\eta)$。在 $t<\eta$ 有 $q=c_0 r$，$c_0=f(0)$。

有 $1\le f\le1+C\delta^2$，$f'=tH/f$，$f-t f'\ge 1/f$，且

$$
f''=(H+D_tH)/f-t^2 H^2/f^3\ge0.
$$

最后两式使用 $2F\ge t^2$。正齐次透视 $r f(s/r)$ 在 $r,s$ 上凸且分别非减，复合两个范数仍凸。在各锥边缘与 $\rho$ 完全相同，合成后整体凸。$b$ 非负非减，故 Hessian 断言成立。

在 $t\le\delta/2$ 取

$$
W=s^{-9/2}r^{-7} e^{-P(t)} h(q)^{-1/2},\qquad
D_tP(t)=t^2\zeta(4t/\eta),\quad P(0)=0.
\tag{9}
$$

在 $\delta/2<t<\delta$ 将其对数用固定的 $t/\delta$ 光滑截断插值到 (7)。相对 (9)，插值所添的对数及至二阶缩放导数均为 $O(t^2)$。理由是 $\rho/r=1+O(t^2)$，另两内半径与 $r$ 可比，它们在括号和中的相对项只有 $O(t^{9/2})$。此处缩放导数包括 $s\partial_x,r\partial_y$。常数与 $L,\delta,\eta$ 无关。

## 端点处的正性

以下将余量除以 $r^5h(r)$。估计的常数可在对数过渡选好之后、$\delta$ 变小之前固定。把 Hessian 的散度部分及双 Laplace 部分拆为纯 $x$、纯 $y$ 和混合项。先考虑未插值的 (9)。

**纯外变量。** 在计算 $y$ 导数时先把 $f$ 冻结为当前值，仍然微分 $P(s/r)$。冻结的径向斜率为 $\mu=8-7j(q)$，权指数相对 $(6+\mu)/2$ 增加 $d=-D_tP$。这里 $D_r\mu\le0$，$D_r d=D_t^2P\ge2 D_tP$，故由 (5)–(6) 得下界 $c(j(r)+D_tP)$。恢复 $f$ 的导数引入的误差至多 $C t^2 H$，在 $\eta\le t\le2\eta$ 以 $C t^2 H_0$ 代替。因为每一项至少含一次 $D_t^k f$，而 $1\le k\le4$ 时 $|D_t^k f|\le C t^2 H$，起步区用 $H_0$。对 $b,h$ 而言固定阶 Euler 导数除原函数一致有界。$t<\eta$ 时这里完全没有冻结误差。

**纯内变量。** 其径向势导数为 $b_x=b(q)f'=r^8 t H f^7 h(q)$。$2\eta\le t\le\delta$ 时若只保留 $s^{-9/2}$ 这个内变量权，式 (3) 在乘 $s^3/b_x$ 后的主值为

$$
C(v)=\tfrac14\big((v+6)(8-v)-v(3-v)^2\big),\qquad v=1+\lambda.
\tag{10}
$$

代入 $D_t\log b_x=1+\lambda+O(t^2H)$ 即见差值不超过 $C(|D_t\lambda|+|D_t^2\lambda|+t^2)$，其中 $C$ 为绝对有限常数。$v\in[1,21/4]$，三次式 $C(v)$ 最小值在端点，且两端均大于一。其余内变量对数权的前两阶 Euler 导数为 $O(t^2)$。因此对数过渡足够慢、$\delta$ 足够小时，归一后的纯内项至少为 $c H/t^2$。在 $\eta\le t\le2\eta$ 不除以 $H$，直接用 $|D_t^j H|\le C H_0$，$0\le j\le3$，纯内项的绝对值至多 $C H_0/t^2$。更小 $t$ 时该项为零。

**混合项。** 在 $r,s$ 的比例尺度上，$g$ 的一至四阶导数有界于 $C r^9 h(r)$，只要有一次内变量微分还可乘 $t^2H$（起步区用 $H_0$）。这里的微分指 $s\partial_x,r\partial_y$。相同尺度上 $W$ 的一、二阶导数除 $W$ 一致有界。混合项恰有两次内变量、两次外变量微分，故其归一化绝对值为 $O(H)$，起步区为 $O(H_0)$。此计数直接覆盖 $\partial_x(H_{xy}\partial_yW)$、$\partial_y(H_{yx}\partial_xW)$ 和 $\Delta_x\Delta_y g$。在插值区 (7) 所增加的纯外项误差为 $O(t^2)$，纯内及混合项的估计不变，那里 $H=1$。

先固定足够小的 $\delta$，则 $cH/t^2$ 吸收全部 $O(H)$ 及插值误差。再固定足够小的 $\eta$。起步区 $H_0/t^2=c_\delta t^{\beta-2}=o(t^2)$，而 $D_tP=t^2$，也可吸收。更深处只有非负的纯外项。因此 (1) 在整个锥内成立。辅助权中的 $P$ 专门支付起步区代价，在实际物理交接区 $t<\eta/4$ 又恰为零。

## 使用方式

对 (2) 记 $v=\nabla g_{S,L}$，$D v=H_{g_{S,L}}$。在 $\rho$ 可比的环带上有

$$
\begin{aligned}
&|\nabla^j v|\le C_j \rho^{8-j} h(\rho),\qquad
0\le Dv\le C\rho^7h(\rho) I,\qquad
v v^{\mathsf T}\le C \rho^9h(\rho)\,Dv.
\end{aligned}
\tag{11}
$$

最后一式使用 $b'(q)\ge b(q)/q$ 及 $Dv\ge\zeta b'\nabla q\otimes\nabla q$。起始区的下界由固定球面的导数控制，奇点所在的深锥只使用纯 $y$ 导数。在 $q=c_0 r$ 的区域有 $D_y v\ge c\zeta r^7h(r)I$，$|\nabla\zeta|\le C\sqrt{\zeta}/r$。这些界在所有 $L,S$ 上一致。

若 $\theta$ 是非负分片函数，$f$ 是可取 Hilbert 值的紧支撑光滑场，直接分部积分给出

$$
\begin{aligned}
\int\theta\left(\nabla f^* H_g\nabla f-\tfrac14\Delta^2 g\,|f|^2\right)
&=\int\theta\,|\nabla f-f\nabla\log W|_{H_g}^2\\
&\quad+\int\left(\theta\mathcal R_W[g]-
\nabla\theta\cdot H_g\nabla\log W\right)|f|^2.
\end{aligned}
\tag{12}
$$

$|V|_H^2=V^*HV$。公式中亦可取 (2) 的势。交接区 $H_g$ 只作用于 $y$，且 $W$ 的宏观对数导数与二分一致。所以最后的分片导数项可先作有符号的跨图相消。此处没有对每个分片单独略去一个不定号项。
