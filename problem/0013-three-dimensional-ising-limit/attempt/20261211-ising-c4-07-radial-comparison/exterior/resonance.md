# 从无穷远预解到任意次临界谱参数

Lacia，ising-07。采用[无穷远点 (1)–(4)](infinity.md)、[闭水平端点 (1)](endpoint.md)、[有限时间带边 (1)–(2)](injection.md)、[光向延拓 (1)](mellin.md)、本端[首态与统一下一隙](../ground/README.md)及各自候选输入。固定任一实际切线，$B=A+Q$，$G_t=e^{-tB}$，非真空首谱点为 $\lambda=\lambda_X>1$。令
$$
       U_z=(B-z)^{-1}\Lambda,\quad \Re z<\lambda,\qquad
       k(x)=-m_X'(x),\quad
       \mathcal A_X(z)=\int_{-\infty}^\infty e^{z x}k(x)\,dx
                              \qquad(0<\Re z<\lambda).
$$
此处 $U_z$ 的下标为复谱参数，$U_0=B^{-1}\Lambda$ 对应[实半径](orbit.md)的 $U_{1,0}$。$M=M_X$ 是[带边稿](../ground/horizon.md)的向量。实 $z<\lambda$ 时 $U_z$ 有界递增，由 $U_z=\int_0^\infty e^{zt}G_t\Lambda\,dt$ 及[无穷远点 (2)](infinity.md)，大时间在正谱隙后留两份上确界热流。

## 一族确有非零幅度的源

置 $\theta_s=\tanh s$、$h_s=\sqrt{1+\operatorname{sech}^2s}-1$，$P$ 是单轴平移动量，$u_h$ 是正高度 $h$ 的磁点。则
$$
 \boxed{\qquad
      e^{-s z}\langle u_{h_s},e^{\theta_sP} U_z\rangle
                  \longrightarrow \mathcal A_X(z)
                    \qquad(0<\Re z<\lambda).
       \qquad}                                                       \tag{1}
$$
对 $0<c\le\Re z\le\lambda-c$，误差为一致的严格负指数，界与 $\Im z$ 无关。

$\mathcal A_X$ 在 $\Re z>-2(1-\beta)$ 内亚纯，有
$$
 \boxed{\begin{aligned}
     \operatorname{Res}_{z=0}\mathcal A_X&=1,\\
     \operatorname{Res}_{z=\lambda_j}\mathcal A_X
                &=-\langle M,\Pi_{\lambda_j}\Lambda\rangle .
 \end{aligned}}                                                     \tag{2}
$$
除列出的点外全纯，$\Pi_{\lambda_j}$ 取整个特征空间。右端为零时该点可去。对 $0<c\le\Re z\le\lambda-c$，
$$
        |\mathcal A_X(z)|
              \le C_c(1+|\Im z|)^N e^{-\pi|\Im z|/4}.              \tag{3}
$$
特别对任意 $1<a<b<\min(3/2,\inf_X\lambda_X)$ 有
$$
           \boxed{\quad
              \inf_X\ \max_{\eta\in[a,b]}|\mathcal A_X(\eta)|>0 .
                    \quad}                                         \tag{4}
$$
甚至可取依赖该区间的有限共同网格。于是可以选实参数 $\eta$ 严格处在一和 $3/2$ 之间，且该族中的一枚有一致非零幅度。[下一页](arrival.md)给它在离零动量上的本征方程和径向通量。它不在全局 $B$ 型域，$BU_\eta=\Lambda+\eta U_\eta$ 中的 $\Lambda$ 不能删去。(4) 没有推出 (2) 在首谱点的留数非零。

## 检验热积分

先说明 $e^{\theta P}U_z$ 在 $|\theta|<1$ 合法。$F_t=G_t\Lambda$ 的 $e^p$ 范数在 $0<t\le1$ 至多 $Ct^{-\beta}$，由[闭带边 (1)](endpoint.md)。任意固定内带位移在 $t\gg1$ 有 $C_\theta e^{-t\lambda}$ 上盖，只须留出 $\operatorname{arctanh}|\theta|$ 的时间作[临界管收缩 (1)](../ground/tube.md)。故 (1) 左端可写作
$$
        \int_{-s}^\infty e^{zx} f(s,s+x)\,dx,\qquad
          f(s,t)=\langle u_{h_s},e^{\theta_s P}F_t\rangle .
$$
$-s\le x\le0$，由[注入 (1)](injection.md)及同一积分的无限时间尾，
$$
          |f(s,s+x)-k(x)|
                   \le C\int_{s+x}^\infty e^{-2(1-\beta)(v-x)}
                                                (1+v^{-\beta})dv
                   \le C' e^{-2(1-\beta)s}.
$$
对于 $x\ge0$，$f(s,s+x)=\langle M_s,F_x\rangle$，$x=0$ 时按右极限。$\|F_x\|\le C(1+x^{-\beta})e^{-\lambda x}$。故在 $x>0$ 由 $M_s\to M$ 的二次指数误差及 $k(x)=\langle M,F_x\rangle$ 即得一致可积的上盖。缺失的 $x<-s$ 按 $k$ 有界处理。合并三段即证 (1)。

## 解析性质

由[有限时间注入 (2)](injection.md)，负半轴部分可写成 $1/z$ 加上 $k(x)-1$ 在负轴的变换，后者在 $\Re z>-2(1-\beta)$ 全纯，且在其任意闭内竖带上有共同上盖。正半轴部分是
$$
               \langle M,(B-z)^{-1}\Lambda\rangle
                    =\langle M,B(B-z)^{-1}U_0\rangle ,
$$
由热积分与谱演算。这给 (2)。在主极点 $z=\lambda_X$ 的留数为 $-\ell(X)b(X)/(2\sqrt2)^{\lambda_X}$。

为证 (3)，由[右半平面 (1)](mellin.md)，$k(x)=K^\circ(2e^{2x})$ 在 $|\Im x|<\pi/4$ 全纯。对 $\Re x\le1$ 有 $|k(x)|\le C(\cos(2\Im x))^{-N}$。当 $|2 e^{2x}|>1/4$ 需以其末行先固定一个足够晚时间估计，有限时的定义用磁点谱和闭带边上盖即可。$\Re x\ge1$ 由 $k(x)=\langle M,G_x\Lambda\rangle$ 的全纯性及谱隙有 $C e^{-\lambda\Re x}$ 上盖。故可将积分线平移到 $\Im x$ 与 $\Im z$ 同号且离边界 $c_0/(1+|\Im z|)$，即证 (3)。

最后在 $0<\Re z<\inf_X\lambda_X$ 中所有这些函数在每个紧集有共同上盖。若 (4) 不成立，可取一列在 $[a,b]$ 上趋零。由全纯正则族，沿子列紧开一致收敛，极限在整个条带内为零。但由 (2) 的证明，在零邻域 $\mathcal A_X(z)-1/z$ 一致有界。取一个固定充分小实正数即得矛盾。紧段上的共同一阶导数上盖给有限网格版本。
