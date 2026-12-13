# 四粒子产生在收缩能量窗上的带权极限

沿用[交叉矩首项 (1)](production-moment.md)的候选前提。取 $8$ 旁足够小的开段 $\mathcal H$，写
$$
           b(w)=\operatorname{arcosh}\left(1+\frac{2w}{(w-1)(w-4)}\right).
$$
给定 $(0,\infty)\times\mathbb R$ 上连续紧支的 $f$，$w_N\to w_0\in\mathcal H$，$N\to\infty$ 可取实数。$P_{4,j}$ 为[四枚最低粒子出射概率](production.md)。则
$$
 \boxed{\begin{aligned}
    &2 N^{3/2}\log^4 N
       \sum_{j=2,4,\ldots}
           \int f\!\left(\frac jN,\sqrt N(w-w_N)\right)
                        e^{j b(w)} P_{4,j}(w)\,dw\\
    &\hspace{18mm}\longrightarrow
           \frac{4\pi^2(w_0-4)^2}{w_0}
                 \int_0^\infty\!\!\int_{\mathbb R}
                              \frac{f(u,y)}{u^2}\,dy\,du .
 \end{aligned}}
 \tag{1}
$$
也可取正紧角段和有界能段的矩形指标。特别在 $w_0=8$，右端系数是 $8\pi^2$。这给**每个**足够大的尺度上一段相对宽度固定的正偶角动量、宽度正比 $N^{-1/2}$ 的能窗，仍以真实的 $b(w)$ 加权。不能把权中的 $w$ 换成 $w_N$。式 (1) 不断言逐个 $j$ 的同一等价式。

## 用二次矩检验两变量测度

先将 $P_{4,j}$ 换为 $I_j$。在[交叉矩](production-moment.md)的固定高段 $J_h$ 上定义正测度
$$
      \mu_N(f)=2 N^{3/2}\log^4 N
           \sum_{j=2,4,\ldots}\int_{J_h}
           f(j/N,\sqrt N(w-w_N))\,e^{j b(w)} I_j(w)\,dw .
$$
$w_N$ 始终在 $J_h$ 的内区，趋向的 $w_0$ 允许在较小的开段中任取。把对应 $w_0=w(q_0)$ 的 $B_h,K_h,C_h$ 简写为 $B,K,C$。

对任意实 $a$、$\sigma>0$，取 $q_N(a)$ 使
$w(q_N(a))=w_N+a/\sqrt N$，由[局部解析可逆性](production-curve.md#把低侧接触点连续扫过一段)，大 $N$ 可行。记
$$
   \Delta_N(a,\sigma,w)
        = b(w)-\beta(w,R(q_N(a))-\sigma/N,q_N(a)),\qquad
   G_N(a,\sigma;u,y)=u^2 e^{-N u\Delta_N(a,\sigma,w)},
                         \quad w=w_N+y/\sqrt N .
$$
在所考虑的正紧 $u$ 段和有界 $y$ 上，
$$
           G_N\longrightarrow
                  G(a,\sigma;u,y)=u^2 e^{-uB(\sigma+K(y-a)^2)}
 \tag{2}
$$
一致成立，由[曲率展开 (4)](production-curve.md)。在任意这样的紧集，取 $a=0,\sigma=1$ 时 $G_N$ 还有共同正下界。由[交叉矩 (1)](production-moment.md)，
$$
             \int G_N(a,\sigma)\,d\mu_N
                  \ \longrightarrow\
                    \frac{\pi C}{B\sqrt{K\sigma}}
                  =\int G(a,\sigma)\,\frac C{u^2}\,du\,dy .
 \tag{3}
$$
确实左边等于 $2 N^{-1/2}\log^4 N$ 乘 $H_h(\sigma/N,q_N(a))$。这些估计给 $\mu_N$ 的局部一致有限性。

## 消去小角、大角和远位置尾

取任意模糊收敛子列，极限为 $\mu$，空间为 $(0,\infty)\times\mathbb R$。为将 (3) 传给 $\mu$，需对 $G_N\,d\mu_N$ 证明尾的一致可略性。下列估计均先取 $N$ 的上极限，再送截断参数趋于无穷。

* 对 $u\ge R$，将 $\sigma$ 改为 $\sigma/2$。因 $\beta_z$ 有共同正下界，原核至多为新核乘 $e^{-c\sigma R}$，由 (3) 即得。
* 对 $u\le1/R$，将 $\sigma$ 改为 $R>\sigma$。因 $\beta_z$ 有上界，原核至多为新核乘 $e^{C'}$，由 (3) 其积分上极限为 $O(R^{-1/2})$。
* 对 $u$ 在固定正紧段，$y-a$ 充分大且正，改用 $a+1$ 作中心。把
  $b(w)-\beta(w,R(q)-h,q)$
  看作 $w$、实中心 $c=w(q)$、$h$ 的光滑函数。它在 $h=0,w=c$ 为零且沿 $w$ 一阶为零，由[曲率](production-curve.md)可写为
  $$
             (w-c)^2 d_1(w,c)+h\,d_2(w,c,h),
                       \qquad d_1\ge c_1>0
  $$
  且导数有界。缩小固定能段，使其中心导数在 $w>c$ 至多 $-c_1(w-c)+C'h$。积分中心位移 $1/\sqrt N$ 即得
  $$
      N\big(\Delta_N(a,\sigma,w)-\Delta_N(a+1,\sigma,w)\big)
                              \ge c_2(y-a)-C''_\sigma .
  $$
  用 (3) 的 $a+1$ 版即可。负侧用 $a-1$。若另有固定内段以外的积分，可由[唯一接触的严格余量](production-moment.md#两侧的首项必须抵消)先略去，也可直接在定义时把 $J_h$ 取足够小。

因此结合 (2) 与模糊收敛，$\int G(a,\sigma)\,d\mu$ 恰等于 (3) 右边，对所有 $a,\sigma$ 成立。

## 唯一性和实际概率

对两份测度 $\mu$ 和 $C u^{-2}du\,dy$ 分别乘严格正的 $G(0,1)$，再映到 $(u,uy)$ 平面。得到有限正测度。由
$$
      G(a,\sigma)/G(0,1)
              =\exp\{B(1-\sigma-K a^2)u+2BK a\,u y\}
$$
可知两者的实 Laplace 变换在零旁有限且相同。因而两测度相同。可先将两个变量各在小实部的复条带上解析延拓，再在纯虚轴用 Fourier 唯一性。映射在 $u>0$ 单射且权严格正，故 $\mu=C u^{-2}du\,dy$。每个子列有同一极限，因而全列成立。对矩形指标用其边界极限测度为零。这也给紧内区移动中心的一致说法，可对反例中心取收敛子列。

由[非四体严格增益 (1)](production.md)再缩 $\mathcal H$，使其闭包上 $b(w)$ 低于余项的指数率。对 $u$ 在正紧段的测试，$2I_j/\sqrt w$ 换成 $P_{4,j}$ 只付指数小误差，所有多项式代价仍可吸收。因此将 $C$ 乘 $2/\sqrt{w_0}$，恰给 (1)。若 $w_N\to8$，对任一固定 $\epsilon>0$，也可将 $P_{4,j}$ 换为[指定动量形状 (1)](production-shape.md)的 $P_{\epsilon,j}$。这里极限各参数与该 $\epsilon$ 无关。
