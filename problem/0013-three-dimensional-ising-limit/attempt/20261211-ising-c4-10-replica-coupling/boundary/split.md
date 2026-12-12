# 真面高度的共同热时与独立热时

ising-10（t17r）内部稿，Lacia。固定题定原格的一枚实际切线。采用[单热窗](heat.md)及 t16w [单条线段 (1)](../../20261211-conformal-locality/light/single.md)、[磁质量与长度 (1)–(3)](../../20261211-conformal-locality/light/scalar.md)的候选输入。末段用[斜切口 (2)](../orbit/section.md)。下文将大水平动量下两份相消的读数保留到下一阶。所需的物理不等式仍待证。

## 两个次阶系数

水平 Fourier 约定为 $f(h)=\int e^{i\mathbf p\cdot h}\widehat f(\mathbf p)\,d^2\mathbf p$。写 $p=|\mathbf p|>0$、$E=\sqrt{p^2+m^2}$。取 $B>0$，置
$$
        r=2pB,\qquad 0<w<1,\qquad s=rw,\quad t=r(1-w),
           \qquad R=\sqrt{r^2+|h|^2}.
$$
$f_u(m)=e^{-u m^2}$，$g_c(m)=e^{-c(E-p)}$。沿用 t16w 的
$$
 \mathfrak d(f,g)=\langle f',g'\rangle_{\rho_X}
       -\langle\Lambda Jf,\Lambda Jg\rangle,\qquad D(u,v)=\mathfrak d(f_u,f_v).
$$
撇号只对质量变量微分，$J$ 是单磁等距嵌入。以 $P_X(R,w)$ 记该端线段式的双原函数。定义
$$
 \begin{aligned}
   \mathcal H_p(B,w)&= e^{rp}\widehat{[2rP_X(R,w)]}(\mathbf p)
                                          -\mathfrak d(g_s,g_t),\\
   G(w,y)&=\min(w,y)-wy,\qquad
          \eta_y(w)=G(w,y)/(w(1-w)).
 \end{aligned}
$$
有如下极限，参数 $B$ 在任意正紧段，第一式的 $w$ 及第二式的 $y$ 各在 $(0,1)$ 的任意紧段。取 $\gamma=(1-\delta_+)/2$，其中 $\delta_+=\beta-1/2<1/4$ 为滑动幂给出的上指数。
$$
 \boxed{\begin{aligned}
  p^2\mathcal H_p(B,w)
    &=-\frac{w(1-w)}{4B}\,\partial_w^2 D(wB,(1-w)B)+O(p^{-1}),\\
  p^2\int_0^1\eta_y(w)\mathcal H_p(B,w)\,dw
    &=\frac{D(yB,(1-y)B)}{4B}+O(p^{-2\gamma}).
 \end{aligned}}                                                    \tag{1}
$$
在同一高度取 $w=1/2$，第一式主项就是 08 [热压力](../../20261211-ising-c4-08-even-spectrum/cluster/heat.md#差方向的二阶导数)的 $B j_X^{\rm heat}(B)/16$。若用 $y=1/2$，第二式的密度只有 $1/(2\max(w,1-w))$，它有界且无须切掉两端。$B=1$ 时第二式主项为[单热窗 (1)](heat.md#记号和结论)的 $D(X)/4$。若 C 失败，由[回归反测](bridge.md#极限和必要反测)，在 02 回归测度的正测度集这项有共同的严格正下盖。特别在纯磁二点但整场非固定的每一条切线上都严格正。

## 从水平 Fourier 到两种分配

令
$$
    d\mu_c(u)=\frac{c}{2\sqrt\pi}u^{-3/2}
              e^{cp-c^2/(4u)-p^2u}\,du,\qquad u>0 .
$$
这是概率律，Laplace 变换在 $m^2$ 上为 $g_c(m)$，由 Gaussian 积分，故 $\mu_s*\mu_t=\mu_r$。独立取 $U\sim\mu_s$、$V\sim\mu_t$，记 $T=U+V$。则精确有
$$
    \boxed{\quad
       \mathcal H_p(B,w)=
             E\big[D(wT,(1-w)T)-D(U,V)\big].
           \quad}                                                   \tag{2}
$$
确实在 $P_X(R,w)$ 的 $l$ 积分中，水平变换给 $(4\pi l)^{-1}e^{-p^2/(4l)}$，令 $T=1/(4l)$ 即得第一项。此步的 Fourier 变换先在分布意义进行。长度图上盖给 $|D(w/(4l),(1-w)/(4l))|\le C(l^{-1+\delta_-}+l^{-1+\delta_+})$。变换前用 $h$ 上可积的测试控制小 $l$，变换后在 $p$ 离零的紧段用 $e^{-p^2/(4l)}$ 控制小 $l$。大 $l$ 有 $e^{-r^2l}$。第二项由两槽独立取 Laplace 变换得出，$\mu_c$ 在两端的指数尾足以在偶 Schwartz 空间变换。长度图上盖还给
$$
      |D(Tx,T(1-x))|\le C (1+T)[x(1-x)]^\gamma                    \tag{3}
$$
对 $T>0,\ 0<x<1$，在 $x$ 端点按零延拓。

由 $\log E e^{-qU}=s(p-\sqrt{p^2+q})$，$E U=wB$，$\operatorname{Var}(U)=wB/(2p^2)$，$V$ 的公式将 $w$ 换成 $1-w$。固定 $w$ 在内紧段时四次中心矩均为 $O(p^{-4})$，也可直接再微分。对 (2) 中两次 $D$ 在 $(wB,(1-w)B)$ 展开，均值项相消，共同热时的协方差减两独立热时的协方差为
$$
          -\frac{B w(1-w)}{2p^2}
               \begin{pmatrix}1&-1\\-1&1\end{pmatrix}.
$$
紧区内三阶导数由热波的长度图全纯性控制，三阶余项平均 $O(p^{-3})$。离开紧区用四阶中心矩及 (3)，所付费用 $O(p^{-4})$。即得第一式。

## 保留两端的积分

把 $x=U/T$ 的条件密度写全。由两份 $\mu$ 的密度相乘再除以 $\mu_r$，得
$$
     \Pr(x\in dx\mid T)
        =\frac{w(1-w)}{x(1-x)}
         \frac{\exp(-(x-w)^2/(4a_x))}{\sqrt{4\pi a_x}}\,dx,
                       \qquad a_x=T x(1-x)/r^2 .                    \tag{4}
$$
这里保留 $w$ 表示 $s/r$，且 $T$ 的边际与 $w$ 无关。给定 $T$，将 (2) 右边的条件期望乘 $\eta_y(w)$ 后在 $0<w<1$ 积分。以 $G_y(w)=G(w,y)$ 在区间外补零，$\mathsf S_a=e^{a\partial^2}$ 为整线热半群，则所求为
$$
     \int_0^1 D(Tx,T(1-x))
          \frac{G_y(x)-\mathsf S_{a_x}G_y(x)}{x(1-x)}\,dx .
$$
各项换序先由 (3) 和有界密度 $\eta_y$ 保证。注意热时依赖 $x$，在对热时积分后才代入。因 $G_y''=(1-y)\delta_0-\delta_y+y\delta_1$，上式精确为
$$
 \frac{T}{r^2}\int_0^1 d\lambda\int_0^1 D(Tx,T(1-x))
   [K_q(x,y)-(1-y)K_q(x,0)-yK_q(x,1)]dx ,
       \qquad q=\lambda T/r^2,                                      \tag{5}
$$
其中 $K_q(x,z)=(4\pi q x(1-x))^{-1/2}
 \exp[-(x-z)^2/(4q x(1-x))]$。端点半权已经由整线延拓处理，不能直接将边界两项删掉。

对任何 $0\le z\le1$，$\int_0^1 K_q(x,z)dx\le2$。确实令 $v=\sqrt{x/(1-x)}$，$b=(1-z)v-z/v$，则指数是 $-b^2/(4q)$，而
$$
       \frac{dx}{\sqrt{x(1-x)}}=\frac{2\,dv}{1+v^2}
              =\frac{2\,db}{(1+v^2)(1-z+z/v^2)}\le2\,db.
$$
若 $z$ 在内紧段，$b=0$ 对应 $x=z$，上式对 $db$ 的系数为一。在 $T$ 的正紧段，用 $b=0$ 附近一致的一阶导数上盖及远处 Gaussian 尾，(5) 中 $K_q(x,y)$ 一项的内积分与 $D(Ty,T(1-y))$ 相差 $O(\sqrt q)$。若 $z=0$，有 $x\le b^2$。若 $z=1$，有 $1-x\le b^2$。两项各按 (3) 付 $O(q^\gamma)$，这也证实 (5) 中换序可用绝对上盖。

在正紧段外使用 $2$ 的总质量上盖和 (3)，再用 $T$ 的四阶中心矩。因 $p^2 T/r^2=T/(4B^2)$，乘 $p^2$ 后送回 $T\sim\mu_r$ 的平均，该段误差 $O(p^{-4})$。正紧段上可将主项的 $T$ 换为 $B$，费用 $O(p^{-1})$。对 $\lambda$ 积分即得 (1) 第二式。

## 与真空扣项的精确差

沿用[斜切口 (2)](../orbit/section.md)的 $V(s,t,h)$、$L(s)$、$u_s^x$ 与 $C$，此处 $L(s)$ 仍依赖 $(r,h)$。以下将物理梯度记作 $\nabla$，$Y_i$ 是标记位置的第 $i$ 坐标乘子，$\Pi$ 为梯度像闭空间的正交投影。用 t16x [二次位置的正余项 (1)–(3)](../../20261211-ising-kac-fold/generator/loss.md)定义
$$
  \mathcal W(s,t,h)
     =\sum_{i=1}^2\big\langle (1-\Pi)Y_i\nabla u_s^0,
                           \tau_h(1-\Pi)Y_i\nabla u_t^0\big\rangle .
$$
平移时 $Y_i$ 的常数增量被 $1-\Pi$ 消去。正高度点可先涂抹后取极限，由[单点位置上盖](../../20261211-ising-kac-fold/generator/strong.md)及正高度的二次位置型连续性。后者也可用固定正高度的单点向量，平移在型域强连续后卷积。则精确有
$$
 \boxed{\quad
 \mathcal H_p(B,w)= e^{rp}\widehat{[V(s,t,\cdot)-2L(s)-\mathcal W(s,t,\cdot)]}
                    (\mathbf p)
                     +\langle\Lambda J g_s,\Lambda J g_t\rangle .
        \quad}                                                     \tag{6}
$$
方括号作为**一个差**在 $p>0$ 有连续的 Fourier 密度。先固定 $s,t$ 作变换，再在该代表代入 $r=2pB$。这避免对只知几乎处处定义的标架在变化半径上取值。

证明。将 $\langle u_s^{-sh/r},C u_t^{th/r}\rangle$ 分成 $\mathcal W$ 和投影部分。后者按 t16x (1)–(2)，在单磁波振幅 $e^{-sE},e^{-tE}$ 的两槽分别带乘子 $-s h_i/r+i s p_i/E$、$t h_i/r+i t p_i/E$，第一槽取共轭。在水平变换前合起来是
$$
  st\int e^{i\mathbf p\cdot h-rE}
     \left(\frac{p^2}{E^2}
          -\frac{2i\mathbf p\cdot h}{rE}-\frac{|h|^2}{r^2}\right)
                     d^2\mathbf p\,d\rho_X(m).
$$
变换后用 $\Delta_{\mathbf p}e^{-rE}
  =-r\,\operatorname{div}_{\mathbf p}(\mathbf p e^{-rE}/E)$，得到
$$
 st\int\left(\frac{p^2}{E^2}e^{-rE}
             +\frac1r\,\operatorname{div}_{\mathbf p}
                                    (\mathbf p e^{-rE}/E)\right)d\rho_X(m).
$$
与 $st(R/r)K'(R)$ 的变换相加，因 $R K'(R)=(r\partial_r+h\cdot\nabla_h)K(R)$，散度项正好抵消，只余
$$
            -st\int\frac{m^2}{E^2}e^{-rE}\,d\rho_X(m).
$$
此式乘 $e^{rp}$ 是 $-\langle g_s',g_t'\rangle_{\rho_X}$。代入斜切口 (2) 得 (6)。

(1)、(6) 将物理位置的正余项与真实长度项都保留了下来。一般大推进的无截断角矩极限只给主阶。同高度若要直接读压力，需要在 $p^{-2}$ 阶控制这两项的差或同时估计整份 (6)。未证明两项之差为该阶的小量。
