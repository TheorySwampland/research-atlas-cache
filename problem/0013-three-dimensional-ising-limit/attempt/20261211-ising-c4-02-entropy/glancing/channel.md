# 用一枚预解波的长度分布检测径向约化

Lacia，ising-max-02。题定模型任一实际磁切线 $X$。接[单磁二阶方程的图域](jet.md#点源图和方程)及其候选前提（74bde526）。另用 12 [绝对连续 (1)][fiber]（Git blob 58d0c42a403b）在原长度 $\Lambda$ 上的版本及 t16w [无零长度 (1)][positive]（186bbba2c5f5）。这里使用全部正质量奇部，不要求零静止角真交的速度先取满。

## 一维量

取任意固定 $z>0$。令 $H=M^2,\ L=H+z$，$\Phi=J_X1$ 为点源，$U_n=J_X[(m^2+z)^{-n}]$，$U=U_1$，$N_n=\int(m^2+z)^{-n}d\rho_X$。写 $\mathcal V=\operatorname{Dom}M$，内积
$\langle a,b\rangle_L=\langle L^{1/2}a,L^{1/2}b\rangle$ 右线性。在普通内部空间和一阶图内分别定义
$$
 \begin{aligned}
     \mathcal R&=\overline{\{f(\Lambda)U:f\text{ 有界可测}\}},\\
     \mathcal R_L&=\overline{\{f(\Lambda)U:f\in C^\infty[0,\infty)
                             \text{ 且无穷端恒定}\}}^{\,\mathcal V}.
 \end{aligned}
$$
$\Lambda$ 在 $U$ 上的谱测度写作 $p(r)\,dr$，$P(r)=\int_r^\infty p(s)ds$，$\ell=\sup\{r:P(r)>0\}$ 允许无穷。则有
$$
 \boxed{\quad
     \mathfrak a_X(z)
       := N_3-\frac{N_2^2}{N_1}
                     -\int_0^\ell\frac{P(r)^2}{p(r)}\,dr
           =\operatorname{dist}_L(U_2,\mathcal R_L)^2
           \ \ge0 .
       \quad}                                                       \tag{1}
$$
在 $P>0$ 而 $p=0$ 处被积函数按无穷读。特别 $p>0$ 几乎处处于 $(0,\ell)$，且 $\int_0^a p^{-1}<\infty$ 对每个 $a<\ell$。若 (1) 在**一个** $z$ 为零，则
$$
 \boxed{\begin{aligned}
       \mathcal R &= J_X L^2(d\rho_X),\qquad
       \mathcal R\text{ 同时约化 }H,\Lambda,\qquad
       \mathcal R_L=\mathcal V\cap\mathcal R,\\
       \|f(\Lambda)U\|_L^2
         &=N_1 |f(0)|^2+\int_0^\ell |f'|^2 p\,dr .
 \end{aligned}}                                                     \tag{2}
$$
第二行此时给该约化部分上的**完整**闭型，定义域为 $[0,\ell)$ 上局部绝对连续、导数平方对 $p\,dr$ 可积的标量函数。这里 $L=H+z$，不省去 $z$。原磁质量可有奇异部分，(1) 没有把 $\rho_X$ 当作密度。暂不由 (2) 直接断言伸缩协变。

## 投影代价

对实光滑且大端恒定的 $f$，由 $LU=\Phi$、$f(\Lambda)\Phi=f(0)\Phi$ 及[平方梯度](jet.md#点源图和方程)，
$$
           \|f(\Lambda)U\|_L^2
                 =N_1 f(0)^2+\int_0^\infty |f'|^2 p\,dr .           \tag{3}
$$
点源式对 $f-f(0)$ 只须 $O(r)$ 的零点，热波的长度一次上盖已足够。楔实结构固定各份实波，所以复窗也有 (3)，并可作复极化。$\|U\|^2=N_2>0$，故 $\ell>0$。在 $\mathcal R_L$ 上 $(f(0),f')$ 给满等距坐标，第一坐标平方权 $N_1$，第二坐标为 $L^2(p\,dr)$，因为一阶导数可任选光滑紧窗。先不需要把其完备化读作绝对连续函数。

由 $LU_2=U$ 及 Fubini，
$$
     \langle U_2,f(\Lambda)U\rangle_L
          =\int p f=N_2 f(0)+\int P f' .
$$
左侧是连续泛函，故 $P\,dr$ 对 $p\,dr$ 绝对连续，密度 $P/p$ 的二次范数有限。确实在所有紧支光滑 $f'$ 上使用 Riesz 即可。投影平方范数是 $N_2^2/N_1+\int P^2/p$，$\|U_2\|_L^2=N_3$，得 (1)。在 $[0,a]$ 上 $P$ 有正下盖，给所述 $p^{-1}$ 可积。于是 (3) 中完备化的 Cauchy 列在每个 $[0,a]$ 一致收敛，极限局部绝对连续，反向用紧支光滑导数逼近及初值固定。由 $L\ge z$，任何这样的极限确实在 $L^2(p\,dr)$，且乘 $U$ 给一阶图极限。特别 (1) 取等给出
$$
         U_2=h(\Lambda)U,\qquad
         h(0)=N_2/N_1,\quad h'(r)=P(r)/p(r).
                                                                    \tag{4}
$$

## 投影的导数

对 $v\in\mathcal V$，记它的普通投影为 $b_v(\Lambda)U$，图投影坐标为 $(a_v,d_v)$，即
$$
       \langle f(\Lambda)U,v\rangle_L
              =N_1\overline{f(0)}a_v+\int\overline{f'}d_v p .
$$
为简洁，下文长度乘子省略 $\Lambda$。对实光滑紧窗 $g$，
$$
          a_{gv}=g(0)a_v,\qquad d_{gv}=g d_v+g' b_v .              \tag{5}
$$
首式由源项。第二式不能预设 $b_v$ 的可微性。令 $X$ 在本段临时表示一枚实的有界光滑长度坐标窗，在无穷端恒定。用[双对易子递推 (7)](resolvent.md#一枚窗确定所有窗)，对 $n\ge1,m\ge0$ 得
$$
 \begin{aligned}
    \langle X^n U,X^m v\rangle_L
       &=\frac{n}{n+m}\langle X^{n+m} U,v\rangle_L
             +\frac{m}{n+m}X(0)^{n+m}\langle U,v\rangle_L\\
       &\quad + nm\int X^{n+m-2}(X')^2 b_v p .
 \end{aligned}
$$
最后一项在 $m=0$ 取零。具体对 $LX^n U$ 展开，保留 $nX^{n-1}L XU$、$-(n-1)X^n LU$ 和 $-n(n-1)X^{n-2}(X')^2U$，再以 $n+m$ 次式消掉 $L XU$。所以对 $f,g$ 是同一坐标窗的多项式时，
$$
        \langle fU,gv\rangle_L=
             N_1\overline{f(0)}g(0)a_v+
                       \int\overline{f'}(g d_v+g'b_v)p .
$$
任取大端恒定的 $f,g$，令坐标窗在两窗的变化部分为 $r$，其后平滑单调到常值。在这个固定有界值域取 $C^1$ 多项式逼近，由图乘法界可传递上式。给出 (5)。

若 (1) 为零，将 $f=h$ 代入最后一式，按 (3) 的完备化合法。由 (4)，
$$
         \int g b_v p=N_2 g(0) a_v+
                            \int_0^\ell P(g d_v+g'b_v)\,dr .        \tag{6}
$$
在内紧段读分布式 $(P b_v)'=P d_v-p b_v$，右端局部可积直至零，由 $p^{-1}$ 的局部可积性即可。$P'=-p$ 且局部离零，故 $b_v'=d_v$。再用含零端的测试知 $b_v(0)=a_v$。因此 $v$ 的普通投影正是图投影。普通投影保型域且在型上自伴，故约化 $L$。例如将 $L^{-1}w$ 投影后与任意型域向量按图配对，得到它就是投影后的 $w$ 经 $L^{-1}$ 得到的向量。$\Lambda$ 的约化由定义已有。

## 从源的循环性到单磁

因 $\mathcal R$ 约化 $H$ 且含 $U$，它包含单磁子空间，$U$ 在此子空间循环。反向设在 $\mathcal R$ 内有向量 $w$ 与单磁子空间正交。先用 $H$ 的有界谱段截断，故可设 $0\le H\le B$ 于该向量。令 $L^n w=b_n(\Lambda) U$，$n\ge0$。每个 $L^n w$ 仍与 $U$ 正交，且 $N_1 b_n(0)=\langle U,L^{n+1}w\rangle=0$。用 (3) 在闭半轴取紧支于 $[0,\ell)$ 的测试，
$$
              -(p b_n')'=p b_{n+1},\qquad
                          (p b_n')(0)=0 .
$$
后者为绝对连续的通量在零端的值。任取 $a<\ell$，由图范数及 $\int_0^a p^{-1}<\infty$ 得 $\sup_{[0,a]}|b_n|\le C_a(B+z)^n\|w\|$。同时
$$
        b_n(r)=-\int_0^r\frac{ds}{p(s)}
                          \int_0^s p(t)b_{n+1}(t)\,dt .
$$
逐次代入 $n$ 次，在 $2n$ 个积分变量上均放宽为 $(p+p^{-1})dr$，保留全次序。故
$$
    \sup_{[0,a]}|b_0|
      \le C_a(B+z)^n\|w\|\,
          \frac{(\int_0^a(p+p^{-1})dr)^{2n}}{(2n)!}\longrightarrow0 .
$$
任意 $a<\ell$ 给 $w=0$，证 (2)。这一段未使用无穷端的常微分方程分类。

## 与参考固定点的关系

若 $X$ 是伸缩固定点，按[固定点长度交织](test.md#伸缩固定时可达)在常数倍 $r^{2\delta-1}dr$ 的参考径向表示，$U$ 为正 Gaussian 的混合，在正轴严格正。此时 (1) 为零。具体 $U,U_2$ 的参考长度函数分别记 $u(r),v(r)$，$u(0)>0$ 有限。两函数是参考一阶图向量，因 $L\ge z>0$ 且 $U,U_2$ 在质量一阶图。参考一阶图按径向导数积分，故 $v/u$ 在每个闭有限段绝对连续，导数平方对 $p\,dr$ 局部可积。用大端截断 $\chi_b$，$(v/u)\chi_b$ 属于 (3) 的完备化，$v\chi_b\to v$ 在参考图，故 $U_2\in\mathcal R_L$。局部断言亦可直接由两份 Gaussian 混合的径向微分得出。反方向 (2) 尚未说明标量密度必须是 Bessel 情形。

[fiber]: ../../20261212-ising-12-scale-flow/fiber.md
[positive]: ../../20261211-conformal-locality/midpoint/exclude.md
