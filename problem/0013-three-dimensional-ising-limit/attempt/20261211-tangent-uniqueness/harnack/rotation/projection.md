# 去掉真实梯度投影后的转动余项

在[联合入域 (1)](domain.md)、[角向生成元 (6)](flux.md)、c4-07 [闭型 (1)–(3)](../../../20261211-ising-c4-07-radial-comparison/shell/form.md)、[全平面尾 (1)](../../../20261211-ising-c4-07-radial-comparison/shell/tail.md)及其候选输入下，给相对面梯度上一个正交分解。末节再用 c4-05 [谱标架 (1)–(5)](../../../20261211-ising-c4-05/evolution/frame.md)、[质量逆波余项 (1)–(3)](../../../20261211-ising-c4-05/evolution/defect.md)及[标量判据 (1)](../../../20261211-ising-c4-05/evolution/scalar.md)。

## 位置乘法与散度

置 $\mathscr H=L^2(\mu)$，$\mu=\pi(d\xi)M_\xi(dy)$。$P_D$ 为 $\mathscr H$ 到 $\overline{\operatorname{Ran}D}$ 的正交投影，$\delta=D^*$。$K$ 为联合闭型的非负自伴算子，$d$ 表其反对称微分。设 $f$ 为任意实 Lipschitz 位置权，允许一次增长。对任一有界正高度紧支读数 $F$，记 $u=u_F$、$b=b_F$，$c_F$ 为条件三点的相对核。则
$$
 \boxed{\begin{aligned}
     f b&\in\operatorname{Dom}\sqrt K,\qquad
           \delta(f b)=L_f u,\qquad
           d(f b)(y,z)=(f(y)-f(z))c_F(y,z),\\
     R_f(u)&=(I-P_D)f b,\qquad
     \|\sqrt K R_f(u)\|^2=\tfrac12 E\iint
                    |f(y)-f(z)|^2 |c_F(y,z)|^2 M(dy)M(dz),\\
     \|R_f(u)\|^2&=\int f^2 |b|^2d\mu-\|A^{-1/2}L_f u\|_2^2 .
 \end{aligned}}                                                       \tag{1}
$$
还有
$$
 \boxed{\quad
   \|R_f(u)\|_{L^1(\mu)}\le\|u_H-Eu_H\|_2\,\|\sqrt K R_f(u)\| .
        \quad}                                                          \tag{2}
$$
这两式中 $H$ 是定标 $M$ 的参考正磁窗。特别 $f(y)=y_i$ 是刚体转动的有号权，$f(y)=|y_i|$ 则给[角向生成元](flux.md)。

**证明。** 先取有界紧支光滑 $f$。$f b$ 可作联合测试，由有界截断逼近和乘积法则。由[联合闭型 (2)](../../../20261211-ising-c4-07-radial-comparison/shell/form.md)，
$$
 \begin{split}
     \|\sqrt K(f b)\|^2
        &=\langle f^2 b,b_{AF}\rangle
            + E\iint k(y,z)(f(y)-f(z))^2 b(y)b(z) M(dy)M(dz) .
 \end{split}                                                           \tag{3}
$$
这是在型中减去 $\mathfrak h(f^2 b,b)$，记录微分及势项均消，仅保留位置跳项的乘积展开。$b,b_{AF}$ 全局有界，$\int (1+|y|^2)d\mu<\infty$ 由[通量高矩 (5)](flux.md)。$E\iint |y-z|^2 k M M<\infty$ 由全平面尾，具体在 $|y-z|\ll 1+|y|\asymp R$ 的档上积得 $O(R^{-3})$，另一区按 $1+|z|\asymp R\gtrsim 1+|y|$ 积得 $O(R^{-2})$。故对 $f$ 先光滑化并截于大圆盘，对逼近差用 (3) 即得联合型 Cauchy。$d(f b)$ 由乘积求导及 $D_z b(y)=c_F(y,z)-b(y)c_H(y,z)$，再用对称性。$\delta(f b)=L_f u$ 对光滑紧支权由链式法则及预测为法向型核，对一般权用[强通量 (1)](flux.md)的 Lipschitz 截断证明。

写 $D=U\sqrt A$ 极分解。由 $e^{-tK}D=D e^{-tA}$ 可知 $U$ 在中心化空间到 $P_D\mathscr H$ 上酉等价，$K$ 在该子空间上对应 $A$。它的正交补亦约化 $K$。因 $\delta(f b)=L_f u$，有 $U^* f b=A^{-1/2}L_f u$，特别逆半幂有定义。故
$$
              \|\sqrt K P_D(f b)\|^2=\|L_f u\|^2 .
$$
在闭型 (2) 的散度平方与反对称差平方中扣去这项即证 (1)。

$1=D u_H\in\mathscr H$，所以
$$
       \int_0^\infty\langle1,e^{-tK}1\rangle dt
            =\int_0^\infty\langle u_H,Ae^{-tA}u_H\rangle dt
            =\|u_H-Eu_H\|^2 .
$$
利用 $e^{-tK}$ 保正，任意有界 $c(\xi,y)$ 于是有
$$
                    \|K^{-1/2}c\|\le \|c\|_\infty\|u_H-Eu_H\|_2.
$$
常数及全部有界读数对 $\ker K$ 都正交，故此核为零。取 $c$ 为 $R_f(u)$ 的符号，配对得 (2)。同一证明其实给所有联合型向量的 $L^1$ 界。

## 对质量逆波的检测

令 $\Theta$ 为真实应力的迹，$\mathsf M^2=A^2-|\mathbf P|^2$ 为质量平方，$g$ 为光滑紧支面窗。$u_{h,g}=u_{\Theta(g,h)}$，$h>0$。对任一实多项式 $P$ 取
$$
            u=P(\mathsf M^2)u_{h,g}.
$$
它有正高度有界壳代表 $F$，由分离应力点导数得到。以下 $R_i=R_{y_i}$。保持 $P,h$ 不动，将 $u$ 对 $g$ 的依赖写为 $u[g]$。则
$$
      \boxed{\quad R_i(u[g])=
                y_i D u[g]-D u[y_i g]+h D A^{-1} u[\partial_i g].\quad}          \tag{4}
$$
确实仿射法向权 $B_i=L_{y_i}$ 对标量点插入是 $x_i A+h\partial_{x_i}$，见谱标架稿 (5) 前的刚体式。$P(\Delta)$ 是标量微分，故同一式适用。对点积分并分部得 $B_i u[g]=A u[y_i g]-h u[\partial_i g]$。由 $|\mathbf P|\le A$，$A^{-1}u[\partial_i g]$ 存在。按 (1) 的投影即为 (4)。

为清楚说明 (4) 所见的余项，对每个 $h>0$，取一列实多项式 $P_n$ 在 $u_{h,g}, u_{h,y_i g}$ 的 $1+\sqrt A$ 图范数中同时逼近 $\mathsf M^{-2}$；$i=1,2$。此逼近按 c4-05 [逆波稿 (3)](../../../20261211-ising-c4-05/evolution/defect.md)的同一偶多项式稠密性，对有限个谱测度相加即可。若 $C\in\mathscr H$ 有界且位置紧支，则
$$
 \begin{split}
   \lim_{n\to\infty}\langle C,R_i(P_n(\mathsf M^2)u_{h,g})\rangle
     =\left\langle C, y_i D q_h(g)-D q_h(y_i g)
                          +h D A^{-1}q_h(\partial_i g)\right\rangle,
 \end{split}                                                            \tag{5}
$$
$q_h=\mathsf M^{-2}u_h$。右边首项只按位置局部二次向量解释。末项范数不超过 $h\|Dq_h(g)\|=O_g(\sqrt h)$，来自逆波稿的质量谱。

在单点能量标架中写 $D q_h(g)$ 时，逆波稿 (2) 给 $g(y)Q_h+\mathcal D_X g(y)+O_{L^2}(\sqrt h)$。在 (5) 的前两项同一 $Q_h$ 精确消去。故 $h\downarrow0$ 后 (5) 表示的局部向量正是
$$
                     y_i\mathcal D_X g-\mathcal D_X(y_i g).           \tag{6}
$$
这里使用的两种梯度标架等距相容。确实对任意位置有界权乘预测梯度的有限和，其范数平方由 $e_y(F,G)d^2y=E[b_F b_G M(dy)]$ 决定。故先在这种有限和上将 $D$ 与单点标架逐项对应，再取二次闭包；乘有界位置权相容。因而 (6) 的消失可在标记空间用所有位置紧支的有界 $C$ 检测。

特别，若某条实际切线无尺度律，则**至少一枚** $i,g$ 和一枚位置紧支有界 $C$ 使 (5) 在 $h\downarrow0$ 时非零。否则 (6) 恒为零，水平 Fourier 变换说明符号 $D_X(-p)$ 的两份分布导数都为零。具体地先乘 $\widehat g(p)$ 后得到零，每点可选一枚 $\widehat g$ 在其附近无零的窗。因 $D_X$ 连续且 $D_X(0)=0$，就有 $D_X\equiv0$，与[标量判据 (1)](../../../20261211-ising-c4-05/evolution/scalar.md)矛盾。

于是对这枚 $g$ 和任意上述质量多项式逼近，令 $F_{n,h}$ 为相应的有界壳代表，由 (1)–(2) 得
$$
  \liminf_{h\downarrow0}\liminf_{n\to\infty}
              E\iint |y-z|^2 |c_{F_{n,h}}(y,z)|^2 M(dy)M(dz)>0 .      \tag{7}
$$
常数可由 (5) 的非零极限除以 $\|C\|_\infty\|u_H-Eu_H\|_2$ 后平方取两倍。这是对非尺度切线的一条具体限制，尚未证明 (7) 的反面。它只使用已全体标定的条件三点核，既不要求把质量逆算子本身放进角向生成元域，也未将不受控的多项式极限直接送入条件三点核。
