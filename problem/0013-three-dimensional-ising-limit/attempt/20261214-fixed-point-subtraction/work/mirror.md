# 两个分离内菱形的局域磁窗

接[中心导数 (1)–(8)](center.md)及其中的候选前提。只用**一枚**固定截锥 $C=C_{1/2}$，$u=t-x,\ v=t+x,\ y$，完整抛物线荷 $\mathcal Q=b(Y^2+Q)$，内部 $Q=\Lambda^2$。令
$$
 P=(-a,v,y),\qquad P'=(-d,w,z),\qquad
 L=a+d-ad,\quad V=v+w,\quad
 I=L V+(1-d)y^2+(1-a)z^2-2yz .
$$
两点严格在 $C$ 内，即 $0<a,d<2$ 且 $v>y^2/(2-a),\ w>z^2/(2-d)$。有 $L=1-(1-a)(1-d)>0$。定义
$$
  G_X(P,P')=\langle\Delta_C^{1/4}\Psi(P),
                         \Delta_C^{1/4}\Psi(P')\rangle .
$$
由 [02 两槽 (1) 计算前后][mixed]，对两份实紧支窗这是
$\langle\Psi(f),\mathcal J_C\Psi(g)\rangle$ 的核，$\mathcal J_C$ 为该截锥真空模共轭。局域性在输入两端使用。未断言模共轭像仍为时空小菱形内的磁点。

## 1　两个固定位置

用 $\Box_P=4\partial_u\partial_v-\partial_y^2$。若 C 失败，有一条实际切线 $X$ 在
$$
           P_0=(-1,1/2,1/2),\qquad P'_0=(-1,1/2,0)
$$
同时满足
$$
  \boxed{\qquad
   \partial_u G_X(P_0,P'_0)>0,\qquad
           -\Box_P G_X(P_0,P'_0)>0 .
   \qquad}                                                          \tag{1}
$$
两点严格类空。该 $X$ 可在 [02 端点平衡][bal]测度的支撑内选取。对任何固定切线，两读数精确为零。第 3 节进一步将它们实现为**有限份普通实局域涂抹**的配对，调节保留在有限宽度时，固定点仍精确扣尽。

## 2　焦点消去外部横向积分

写 $u(t)=J e^{-t M^2/4}$，内积右槽线性。点的楔中线波在 $(b,Y)$ 表示为
$$
             e^{-bv}\sqrt{2b/a}\ e^{-b(Y-y)^2/a}u(a/b) .
$$
按[偏心点稿 (3)][cap]将两份中线波各乘 $e^{\mathcal Q/2}$，在同一内积中外酉因子抵消。合并横向高斯得到
$$
 \begin{aligned}
 G_X(P,P')&=2\sqrt\pi\int_0^\infty e^{-\ell I}\,
                \mathcal H_X(a,d,\ell)\,\frac{d\ell}{\sqrt\ell},\\
 \mathcal H_X(a,d,\ell)
       &=\left\langle
            e^{bQ/2}u(a/b),e^{bQ/2}u(d/b)
          \right\rangle,\qquad b=L\ell .                            \tag{2}
 \end{aligned}
$$
确实外指数是 $-b[(Y-y)^2/a+(Y-z)^2/d-Y^2+V]$，$Y^2$ 系数为 $-b L/(ad)$，极值为 $-b I/L$。两点的内含条件使 $I>0$，也可分别对两份平方配方。乘积积分系数为 $2\sqrt{\pi b/L}$，再用 $db/b=d\ell/\ell$。对固定内部几何，式 (2) 内点实解析，可在紧集上任意次微分。两份热波都有严格正的指数余量，因为 $a,d<2$。按[中心稿第 3 节](center.md)换单位和实部小邻域，复化时 $e^{-\ell I}$ 仍供给大端指数衰减，小端用磁滑动幂。因而局域涂抹、微分与内积换序合法。

在 $d=1,z=0$，$L=1,\ I=V$。这给
$$
 G_X((-a,v,y),(-1,w,0))=g_X(a,V)
$$
在内含范围内与 $y$ **完全无关**。这项抵消对每条切线成立。它也可从 $\mathcal J_C=e^{i\mathcal Q}\mathcal J_W$ 的相位看出，楔反射后的中心波含 $e^{i k^2/(4b)}$，横向 Fourier 变换的相位恰为 $e^{-ibY^2}$。两相位相消，剩余内部相位正是[单磁读数 (1)](focus.md)的 $s=1/b$。这里只用 (2) 的普通高斯积分作证明，未把横向常数波看作可归一化的向量。

定义
$$
       D_X(V)=-2\partial_a g_X(1,V),\qquad V>0.
$$
先取 $v=w=V/2,\ y=0$。由两槽对称和[中心稿 (5)](center.md)，
$$
 \boxed{\quad
     D_X(1)=D(X),\qquad
     D_X(V)=K_X(\sqrt V)\,D(\sigma_{\frac12\log V}X),\qquad
     -\Box_P G_X((-1,v,y),(-1,w,0))=-2D_X'(V).
 \quad}                                                            \tag{3}
$$
第二式也可先将坐标变成 $(u,v/V,y/\sqrt V)$，即换单位配一次纵推进，截锥及 $u$ 坐标保持。最后一式用 $\partial_u=-\partial_a$ 和横向常数。$D_X(V)\to0$ 于 $V\to\infty$，因为 $D$ 有界及二点衰减。因此还有
$$
    \int_1^\infty(-\Box_P)G_X((-1,V-1/2,1/2),P'_0)\,dV=2D(X).
                                                                    \tag{4}
$$
由端点平衡选一条支撑内的 $X$ 使 $D(X)\ge J_*(X)>0$。在 $D_X(V)$ 第一次降至一半之前必有一点值为正且导数严格负。按 (3) 换单位至该 $V$，新的 $D(1)$ 与 $-D'(1)$ 仍同时严格正。由支撑不变性和 $y$ 无关性即证 (1)，允许换成这条轨道上的另一个点。没有将 (2) 中内核逐质量定号。

在固定切线上记磁维数为 $1/2+\nu$。长度表示给
$u(t)\propto t^{-\nu} r^{\nu-1/2}e^{-r^2/t}$，$r$ 为真长度。故 $\mathcal H_X$ 是常数乘
$(b^2/(ad))^\nu (b/a+b/d-b)^{-\nu}=(b/L)^\nu$，只依赖 $\ell$。由 $K_X(1)=1$ 和[中心稿第 4 节](center.md)的中心值，得到 $G_X(P,P')=K_X(\sqrt I)$。在焦点即有 (1) 两个精确零。

## 3　有限窗保留固定点等号

原样涂抹 (1) 会使第二点离开焦点。为此在取极限前作多项式修正，系数置于微分左侧，
$$
 \begin{aligned}
    \mathcal U&=-L\partial_a+\big((1-d)V-z^2\big)\partial_v,\\
    \mathcal S&= L^2(-\Box_P)
                    -(1-d)(4I\partial_v^2+6 L\partial_v).
 \end{aligned}                                                      \tag{5}
$$
则在 $d=1,z=0$ 两式分别恢复 (1) 所用的微分。对**任意**光滑的 $F(I)$ 有
$$
           \mathcal U F(I)=\mathcal S F(I)=0 .
$$
第一项直接微分，第二项用
$$
       4 I_a I_v+ I_y^2=4(1-d)I,\qquad
       4 I_{av}+I_{yy}=6(1-d).
$$
在一般切线上，按 (2) 以 $a,d,I$ 作独立变量，在这个类上另有 $\mathcal S G_X=-4L\partial_v\mathcal U G_X$。这是严格代数恒等式。

取充分小的两枚固定内菱形分别围绕 $P_0,P'_0$，使闭包类空分开且留在 $C$。在其中各放一枚非负实的光滑概率窗 $f,g$。对 $\mathcal A=\mathcal U,\mathcal S$ 取
$$
                \iint f(P)g(P')\,\mathcal A G_X(P,P')\,dP\,dP'.      \tag{6}
$$
(1) 所选的 $X$ 上，菱形充分小时对**所有**这样的窗两读数均严格正。可以预定一列趋小的有理尺寸和共同的固定形状，取其中任一充分晚的有限项。每个固定点对每个尺寸均给精确零。把微分移回输入窗，再将 (5) 中的多项式按两点变量展开，(6) 就是有限个 $\langle\Psi(f_j),\mathcal J_C\Psi(g_j)\rangle$ 的实线性组合。两侧都是相应小菱形中的通常实磁场波。由实磁窗的有界自伴谱截断，有限个配对可用有界磁读数逼近。截断本身未必保留固定点等号。

这个局域检验的条件端是完整的截锥模共轭。不能把它换成与两个小窗都类空的外探头，或先把它当成固定点的几何反演。还缺真实网中对 (5)–(6) 的反向控制，未证 Comparator C。

[mixed]: ../../20261211-ising-c4-02-entropy/isolate/mixed.md
[cap]: ../../20261211-ising-c4-02-entropy/isolate/cap.md
[bal]: ../../20261211-ising-c4-02-entropy/balance/return.md
