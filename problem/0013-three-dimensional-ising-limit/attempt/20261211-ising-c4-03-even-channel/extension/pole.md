# 两向低谱稠密且双侧实交标准，最小延拓仍可无幂速率

ising-max-03，Lacia。2026-12-12 UTC。以下为一根轴上的抽象反测。沿用 [Volterra 上盖 (1)、(7)](budget.md) 与本端 [最小延拓 (1)](../balance/moment.md)（0bfd9cff）的 $t,\delta^A,\delta^B$。例子包含推进、真空实空间的模结构、两侧仿射包含及精确实交。它没有构造三维 Ising 的平移、横向转动、局域网或磁点，不能当作 Comparator C 的反例。

## 结论

取任意 $\mu>0$。有非负无原子的 $A,B$，推进 $U_s$，模共轭 $J$，时间反射 $\mathsf T$，使
$$
 U_s A U_{-s}=e^s A,\quad U_s B U_{-s}=e^{-s}B,\quad
 JAJ=A,\quad JBJ=B,\quad \mathsf T A\mathsf T=B .
$$
两侧截锥的标准实空间为 $e^{icA}W,e^{-icB}W$，对所有 $c>0$ 其交 $D_c$ 仍标准。两方向低谱交满足
$$
         F_s\wedge G_r\uparrow F_s \ (r\to\infty),\qquad
         F_s\wedge G_r\uparrow G_r \ (s\to\infty)
                                                                   \tag{1}
$$
于每个正门槛，$F_s=\mathbf1_{A\le s},G_r=\mathbf1_{B\le r}$。存在普通实输入 $a\in D_1$，$\mathsf T a=a$，取 $\eta=\Delta_W^{1/4}a$，有
$$
 \boxed{\quad
       \delta^A(t;\eta)=\delta^B(t;\eta)\asymp_\mu
       \begin{cases}
          t^{2\mu},& 0<\mu<1/2,\\
          t\log(1/t),&\mu=1/2,\\
          t,&\mu>1/2 .
       \end{cases} \quad (t\downarrow0).}                          \tag{2}
$$
两份指数域同时成立，$e^{cA}\eta,e^{cB}\eta$ 均有定义，允许在例子中把 $1$ 换成任意预先指定的有限 $c$。在同一个可分直和上又可使单一 $a\in D_1$ 满足
$$
        \delta^A(t;\eta)\to0,\qquad
        t^{-\gamma}\delta^A(t;\eta)\to\infty
                       \quad\text{对每一个 }\gamma>0 .               \tag{3}
$$
故即使逐个单轴实空间的角度和低谱稠密都可用，仍需实质的额外输入才能取得真盘三阶所需的线性增长。本例在 $0<\mu\le1/2$ 有 $\sqrt B A\eta$ 图发散，$B^\theta A\eta$ 的相同门槛是 $\theta=\mu$。

## 单极卷积及两份截断

在 $\mathcal H=L^2(\mathbb R,dx)$ 上取 $(U_s f)(x)=f(x+s)$，生成元 $K=-i\partial_x$。取 $J$ 为复共轭，$R f(x)=f(-x)$，定义
$$
 (V f)(x)=f(x)-2\mu\int_{-\infty}^x e^{-\mu(x-y)} f(y)\,dy,\qquad
 A=e^x,\quad B=V e^{-x} V^*,\quad \mathsf T=V R J .
$$
$V$ 的 Fourier 乘子为 $(i\xi-\mu)/(i\xi+\mu)$，故为酉，$RVR=V^*$。于是 $\mathsf T$ 为反酉对合，$\mathsf T K\mathsf T=K$，$\mathsf T J=J\mathsf T$，所有要求的协变式成立。
$F_s$ 截在 $x\le\log s$。令 $l=-\log r$，有
$$
       G_r\mathcal H=\left\{f:\ f|_{x<l}=0,\
                    \int_l^\infty e^{-\mu x} f(x)\,dx=0\right\}.     \tag{4}
$$
事实上 $V$ 保持右半轴支撑，$V^*f$ 在 $x<l$ 等于
$-2\mu e^{\mu x}\int_l^\infty e^{-\mu y}f(y)dy$。故 $P(s,r)=F_s\wedge G_r$ 在区间 $[l,\log s]$ 上仅多一条零矩约束，空区间取零。$r\to\infty$ 时，固定紧支输入在该区间补矩所付的平方代价为
$$
              \frac{\left|\int_l^{\log s} e^{-\mu x} f(x)dx\right|^2}
                        {\int_l^{\log s}e^{-2\mu x}dx}
                            = O_{f,s}(r^{-2\mu}) .
$$
这给 (1) 第一式，反射给第二式。

## 真正的标准实交

设 $\Delta_W=e^{-2\pi K}$，$W$ 为 $S=J e^{-\pi K}$ 的不动实空间。$S$ 是稠定闭反线性对合，故 $W$ 标准，Tomita 算子正是 $S$。其向量 $a$ 在 $x$ 的上方带 $0<\Im x<\pi$ 有平方可积延拓，顶边为 $\bar a$，由 $K$ 的 Fourier 谱直接读出。因此 $e^{icA}$ 在带中以模至多一的 $e^{ic e^x}$ 作用，顶边为实边乘子的共轭，故 $e^{icA}W\subset W$。$\mathsf T$ 保持 $W$，给 $e^{-icB}W\subset W$。

为证 $D_c=e^{icA}W\cap e^{-icB}W$ 标准，先取任意实值紧支 $v$ 有 $\int e^{-\mu x}v(x)dx=0$。$\mathsf T v$ 也实值紧支且有同一零矩，由 (4) 或卷积的尾式可见。取 $N$ 足够大使两支撑都在 $[-N,N]$。令
$$
    h_d(z)=\frac{\exp[-d(e^z+e^{-z})]}{\cosh^2(z/2)},\qquad
      \eta=h_d*v,\quad d>c e^N .
$$
在 $|\Im z|\le\pi/2$ 上，$h_d$ 的模至多 $C e^{-|\Re z|}$。$e^{c e^z}\eta(z)$ 仍有同样上盖，常数可依赖 $v$，因卷积中
$d e^{\Re z-y}\cos(\Im z)\ge c e^{\Re z}\cos(\Im z)$。$h_d$ 是实偶核，故 $\mathsf T\eta=h_d*(\mathsf T v)$ 亦满足上述条件。

因此 $a=e^{\pi K/2}\eta=\eta(\cdot-i\pi/2)$ 属于 $W$，且
$$
       e^{-icA}a=e^{\pi K/2}(e^{cA}\eta)\in W .
$$
换 $\eta$ 为 $\mathsf T\eta$ 得 $e^{-icA}\mathsf T a\in W$，即 $a\in D_c$。这里的带边界均可用上述一致衰减在 Fourier 变换中移线。$D_c$ 作为 $W$ 的闭实子空间自动分离。其复张成稠密的证明如下。

记 $\mathscr H$ 为 $-\pi<\Im z<0$ 的向量 Hardy 空间。任取 $v\in P(a_0,b_0)\mathcal H$，此处 $v$ 可以复值。取标量
$$
       \phi(z)=\exp[-z^2+ic(a_0 e^{-z}-b_0 e^z)] .
$$
$\phi v$ 同时在 $e^{ic e^{-z}A}\mathscr H$ 与 $e^{-ic e^z B}\mathscr H$ 中，因为按每侧自己的低谱分别提出乘子，剩余指数仍为收缩。对上边值以
$\mathcal F[e^{iuK}\phi(u)v](\xi)$ 作 Fourier 变换。沿用 06 [Hardy 图 (1)–(3)](../../20261211-c4-06-exterior-response/disk/hardy.md)（d8ffb68a）的纯谱计算，所得向量几乎处处属于两实空间各自的 Tomita 域。具体地，把 $\phi v=e^{ic e^{-z}A}H(z)$ 写在上边后，$e^{iuK} e^{ic e^{-u} A}= e^{icA}e^{iuK}$，故 Fourier 值属于 $e^{icA}\operatorname{Dom}S$，因为在 $K=k$ 的谱中 $\widehat H(\xi-k,k)$ 对权 $e^{2\pi(\xi-k)}$ 可积平方。另一侧同理。两域中实虚分解一致，皆用 $S$，故落在 $D_c+i D_c$。若 $w\perp D_c$，则 $\phi(u)\langle w,e^{iuK}v\rangle=0$ 几乎处处。由连续性在 $u=0$ 即 $\langle w,v\rangle=0$。由 (1) 得 $w=0$。这证毕标准性，且同一计算给出确切的 Hardy 交。没有用任意近交自动为真交。

## 带有非零矩的对称输入

写 $M_v(z)=\int e^{zx}v(x)dx$。可选实光滑紧支、零矩、$\mathsf T v=v$ 的非零 $v$，当 $0<\mu\le1/2$ 时另要求
$$
                   M_v(1-\mu)\ne0 .
$$
事实上任选满足 $M_f(-\mu)=0$ 的实紧支光滑 $f$，取 $v=f+\mathsf T f$，则
$$
              M_v(z)=M_f(z)+\frac{z+\mu}{z-\mu}M_f(-z) .
$$
右侧在 $z=\mu$ 可去，这由卷积在 $\Re z<\mu$ 的计算及紧支延拓得到。若 $\mu<1/2$，则 $1-\mu,\mu-1,-\mu$ 三个指数不同，线性独立。若 $\mu=1/2$，出现的 $M_f'(-\mu)$ 与 $M_f(\mu),M_f(-\mu)$ 独立。若 $\mu>1/2$，只须取另外任一 $z>\mu$，三个指数 $z,-z,-\mu$ 同样独立，故可令 $v\ne0$。

对 $\eta=h_d*v$（取 $c=1$），$\mathsf T a=a$，且实轴两端有双指数衰减。$M_\eta(1-\mu)=M_{h_d}(1-\mu)M_v(1-\mu)$ 在 $\mu\le1/2$ 时非零。由 (4)，对 $r\to\infty$，
$$
       \|(1-G_r)A\eta\|^2
       =\int_{-\infty}^{-\log r}e^{2x}|\eta(x)|^2dx+
           2\mu\,r^{-2\mu}\left|
               \int_{-\log r}^\infty e^{(1-\mu)x}\eta(x)dx
                            \right|^2.
$$
因此在 $\mu\le1/2$，$B^\theta A\eta$ 恰在 $0\le\theta<\mu$ 时有限。

## 代价的匹配上下盖

先用紧支 $v$，取 $a_0,b_0$ 使 $v=P(a_0,b_0)v$。则 $D_r(v)=O_v(r^{-2\mu})$，因为上面的补矩公式在有贡献的 $s$ 上一致成立，$s$ 低于支撑时分子为零。用 [Volterra 上盖 (1)](budget.md) 得 (2) 上盖。记 $v_y(x)=v(x-y)$，则
$$
     \delta^A(t;v_y)=e^y\delta^A(t;v).
$$
事实上最优解变为 $f(e^{-y}s,x-y)$，两份门槛分别乘 $e^y,e^{-y}$，且 $\mathcal B$ 将辅助伸缩转为反向。以 $h_d(y)dy$ 积分这些可行解，有
$$
    \delta^A(t;\eta)^{1/2}
            \le\delta^A(t;v)^{1/2}\int h_d(y)e^{y/2}dy .
$$
积分在二次空间收敛，因最优解的范数同样只乘 $e^{y/2}$。$\mathsf T$ 给 $\delta^B=\delta^A$。

下盖用 [同稿 (7)](budget.md)。此时
$$
       (\mathcal B g)(u,x)
               =\eta(x)\int_0^{e^x}J_0(2\sqrt{su})\,ds .
$$
对 $0<\mu\le1/2$，有 $u_0>0$ 和 $R>0$ 使对所有 $0<u<u_0,\ r\ge R$，
$$
       \left|\int_{-\log r}^\infty
                     e^{-\mu x}(\mathcal B g)(u,x)dx\right|
                       \ \ge\ \tfrac12 |M_\eta(1-\mu)| .
$$
这是由 $|J_0|\le1$ 和衰减的支配收敛。因而 $\delta^A(t;\eta)\ge c t\int_R^{u_0/t} r^{-2\mu}dr$。$\mu>1/2$ 时直接按 Fatou 所得 $\|\sqrt B A\eta\|^2>0$ 即可。证明了 (2)。

最后取 $\mu_j\downarrow0$，在正交直和上逐个实现。可将每个非零 $a_j$ 乘以严格正数，使 $\sum_j\|a_j\|^2+\sum_j\delta^A(1;\eta_j)<\infty$。后一项有限性逐项由紧支例的 (5) 及卷积给出。最小延拓时逐个分量的最优解直和可行，因为 $\sum\|g_j\|^2<\infty$ 亦可在选系数时同时保证。其代价是各自代价之和。单调性给 $t\le1$ 的支配收敛，而任给 $\gamma>0$，一枚 $0<2\mu_j<\gamma$ 的分量单独就迫使 (3)。直和中 (1) 与所有固定参数下的标准性均保留。

**核验范围。** 纯算子反测，候选。自核了时反、卷积余维、标准实交、带宽及两端幂阶。无 Lean 核验。没有使用三维横向几何，因此不能作为缺口在实际模型上存在的证据。
