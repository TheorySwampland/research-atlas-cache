# 两个交换正生成元的向内包含

以下是独立引理。它只用联合正谱和 von Neumann 代数的闭性，不用真空、模作用或空间协变。

**命题。** 设 $\mathcal N\subset B(\mathcal H)$ 是 von Neumann 代数，$A,B$ 为强对易的非负自伴算子。写
$$
                 U(x,y)=\exp(i x A+i y B).
$$
若 $\operatorname{Ad}U(x,y)\mathcal N\subset\mathcal N$ 对 $0<x<y$ 成立，则对全部 $x,y\ge0$ 成立。特别地，若 $P,R$ 强对易，$0\le R\le P$，且 $e^{itP},e^{itR}$ 在 $t\ge0$ 时都将 $\mathcal N$ 向内共轭，则
$$
             \boxed{\quad
              \operatorname{Ad}e^{it(P-R)}\mathcal N\subset\mathcal N
                                                \qquad(t\ge0).\quad}   \tag{1}
$$
最后取 $A=P-R,B=R$ 即可，差在共同谱中定义。

## 两个半管

取 $X\in\mathcal N,Y\in\mathcal N'$，取 $\xi,\eta$ 有紧联合谱支撑。对实 $(x,y)$ 写
$$
 \begin{aligned}
 F_-(x,y)&=\langle\xi,U(x,y)XU(-x,-y)Y\eta\rangle,\\
 F_+(x,y)&=\langle\xi,YU(x,y)XU(-x,-y)\eta\rangle.
 \end{aligned}
$$
$F_-$ 对两个虚部均负的复参数全纯，连续至闭管。确实把最左侧 $U$ 移到第一槽，成为 $U(-\bar x,-\bar y)\xi$，此向量因紧谱处处有定义。右边 $U(-x,-y)$ 在该管收缩。同理，$F_+$ 保留中间 $U(x,y)$，另一份酉作用在紧谱 $\eta$ 上，故在正管全纯且连续至闭管。两者在各自闭管的每个紧集上有界。这里未要求 $X,Y$ 保持任何能量域。

## 固定端点的积分延拓

给定目标 $(x_*,y_*)$，两个坐标均正。选两个端点 $(x_0,y_0),(x_1,y_1)$ 都在 $0<x<y$ 内，且
$$
             x_0<x_*<x_1,\qquad y_0<y_*<y_1 .
$$
记 $s_*=(x_*-x_0)/(x_1-x_0)$、$t_*=(y_*-y_0)/(y_1-y_0)$。取
$$
    \lambda=\frac{s_*(1-t_*)}{t_*(1-s_*)}>0,\qquad
    f(s)=\frac{s}{\lambda+(1-\lambda)s}.
$$
它固定零与一，$f(s_*)=t_*$。作曲线族
$$
   \gamma_r(s)=
   \big(x_0+(x_1-x_0)s,
          y_0+(y_1-y_0)((1-r)s+r f(s))\big).
$$
$r=0$ 的线段紧含在已知相等区内，$r=1$ 的曲线经过目标点。对任意一元多项式 $p$ 和 $r\in[0,1]$ 考虑
$$
        I_p(r)=\int_0^1 p(s)
                    (F_+-F_-)(\gamma_r(s))\,ds .                     \tag{2}
$$
这个函数在整个 $[0,1]$ 的同一复邻域有全纯延拓。分别将 $F_+,F_-$ 对应的积分移到两弧
$$
                 s=t\pm i\epsilon t(1-t),\qquad 0\le t\le1,
$$
$\epsilon>0$ 充分小且固定。实 $r\in[0,1]$ 时两弧和实轴之间的开域分别落在对应开管内，因为
$$
          \Im f(s)=\frac{\lambda\Im s}{|\lambda+(1-\lambda)s|^2}.
$$
分母在两弧围成的闭域有正下界。由边界连续性，Cauchy 变形有效，可先将端点退缩再取极限。

弧上两坐标的虚部绝对值都有 $c\epsilon t(1-t)$ 下界。另一方面
$$
        f(s)-s=\frac{(1-\lambda)s(1-s)}{\lambda+(1-\lambda)s}
                         =O(t(1-t))
$$
在两弧上一致成立。因此 $r$ 取离 $[0,1]$ 充分近的复值时，弧内点仍在各自的开管内，两个端点不变。沿两弧的积分对 $r$ 全纯，由闭管紧集上界及 Morera 定理即可。这里端点的一阶消失保证了统一的复邻域。无需先知道两边在实点附近有共同的复延拓。

近 $r=0$ 的实参数下 $\gamma_r([0,1])$ 仍在原相等区，故 (2) 为零。唯一性给 $I_p(1)=0$。所有多项式矩为零且被积差连续，于是沿整条 $\gamma_1$ 逐点相等，特别是在 $(x_*,y_*)$。任意紧谱 $\xi,\eta$ 的稠密性给共轭后的算子与 $Y$ 交换。变动 $Y$ 并用双交换子定理，即得整个正象限的包含，边界再用酉群强连续性。
