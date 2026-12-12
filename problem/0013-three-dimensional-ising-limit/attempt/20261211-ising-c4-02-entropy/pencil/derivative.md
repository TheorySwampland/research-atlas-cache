# 三半阶通道中的带号自旋读数

ising-02，Lacia。仍取[零自旋权重](scalar.md)的候选前提，特别是有限剪切谱的不变概率，$Cd=0$，按 $\|d\|=1$ 归一。不额外要求 $Cv_1\in L^2$。另采用 07 [测度多项式与带号转动 (3)–(4)](../../20261211-ising-c4-07-radial-comparison/wave/pressure.md)、[转动相位的导数 (1)](../../20261211-ising-c4-07-radial-comparison/wave/speed.md)及各自上游。

同期 08 的[径向一槽 (1)–(2)](../../20261211-ising-c4-08-even-spectrum/rotation/radius.md)独立得到下文 (4) 及 (1) 首式，并给出按自旋截断的解释。此处由去相位导数范数读出 (1) 次式和 (2)，再用于[一般联络的角边缘](density.md)。

令物理质量 $m>0$，$J=mS$ 采用 07 的方向，$\mathscr R(p)=((p-im)/(p+im))^S\mathfrak r$。令
$$
 \begin{gathered}
    \sigma=\sqrt{\pi/2},\quad Z=\sigma d/\lambda,\quad
    N_p=\mu(1-e^{ipx})Z,\quad N=N_1,\quad h=(1+m^2)^{-1},\\
    L_p=\mathscr R(p)\partial_p(\mathscr R(p)N_p)
           =N'_p-2iJ N_p/(m^2+p^2),\\
    n(m)=\langle e,N(m)\rangle,\qquad
                \ell(m)=\langle e,L_1(m)\rangle .
 \end{gathered}
$$
$e$ 是三半阶嵌入 $J_d=d\mathcal H$ 在质量表示中的固定单位向量。$L_p$ 在 $p>0$ 处是质量型域连续的向量，分开写出的两项先在 $p$ 上按分布解释。$n(m)$ 由[换轴主项 (3)](../../20261211-ising-c4-08-even-spectrum/crest/phase.md)给出。记 $\rho(dy)=\langle d,\nu(dy)d\rangle$ 为真长度单位下的偶位置边缘律，则
$$
           n(m)=\int\frac{|y|}{2m}\log\frac{m+|y|}{|m-|y||}
                                                       \,d\rho(y).
$$

## 结论

开质量半轴上，在分布意义下
$$
 \boxed{\quad
     4i\langle e,J N\rangle=1-\partial_m\big(m(1+m^2)n(m)\big),
     \qquad 2\ell=-m n'+(3-2h)n-h .
             \quad}                                                \tag{1}
$$
特别 $n$ 在每个正质量紧带上属于 $H^1$，而且
$$
        \int_0^\infty(1+m^2)
             \big|-m n'+(3-2h)n-h\big|^2\,dm
                \le 4(24 F_*+J_0),                                \tag{2}
$$
其中 $F_*=F(1,0,-1)$ 是 [06 三变量 (1)](../../20261211-c4-06-exterior-response/scalar/triple.md)的余项，$J_0=\|\mathsf M N\|^2$。式 (1) 不断言 $N\in\operatorname{Dom}J$，左式用下文的倍率分布读取。

## 试探函数与径向极限

用 $\mathbb E$ 表按交换谱积分，其在 $Z$ 向量上的权为 $\sigma^2d\lambda/\lambda^2$ 乘 $d$ 的角概率。每个谱点的物理位置概率读为 $m_x(g)$，以 $C_x$ 表协方差，位置均值零、二阶矩 $\lambda^2$。令 $g$ 是 $1-e^{ipx}$ 关于 $p>0$ 的光滑紧支系数叠加。它在原点取零，且为常数加 Schwartz 函数。由 07 测度多项式稿，$J\mu(g)Z$ 在质量型域的反对偶中，实测度多项式 $P$ 常数项为零且读数剖面光滑紧支离零时，
$$
     2\langle P Z,J\mu(g)Z\rangle
        =\mathbb E\big[m_x(x U'g')-C_x(U',g)-C_x(g',U)\big],
                                                                    \tag{3}
$$
$U$ 是 $P$ 的变分剖面。欲取 $P=P_0(\lambda)$，$P_0$ 为任意实紧支光滑函数，支撑在正半轴内部。

取 $0\le\chi\le1$ 偶光滑紧支，零点附近恒一，
$$
     g_k(x)=x^2\chi(x/k)^2(1-\chi(kx))^2,\quad
     A_k=m_x(g_k),\quad P_k=R(A_k),\quad R(t)=P_0(\sqrt t).
$$
$R$ 在零点附近为零。先固定 $k$，在 $[0,\|g_k\|_\infty]$ 用无常数项的多项式一致逼近 $R$ 至一阶导数，即可在 (3) 中取 $P_k$，$U=R'(A_k)g_k$。确实 $|g'_k|\le C\sqrt{g_k}$，$0\le A_k\le\lambda^2$。逼近误差在 $A_k=0$ 消失，故小长度处的普通范数与梯度平方分别可用 $O_k(\lambda^4),O_k(\lambda^2)$ 控制。大长度处用固定 $k$ 的有界性。按 07 质量型公式或[循环压缩 (2)](../../20261211-ising-c4-08-even-spectrum/ward/cyclic.md)得到质量图收敛，(3) 右侧小端各项可用 $O_k(\lambda^2)$ 控制，因为 $g,xg'$ 都在零点消失且一阶导数有界。

再令 $k\to\infty$。此时 $P_k$ 与 $R'(A_k)$ 的支撑均在 $\lambda\ge c>0$，在该导数支撑上 $A_k$ 一致有界。于是 $m_x(|U|),m_x(|U'|^2)$ 一致有界，按 $g,g',xg'$ 有界，(3) 的右边可用 $\mathbf1_{\lambda\ge c}$ 乘常数作 $\mathbb E$ 下的可积支配。逐点 $A_k\to\lambda^2$，$U$ 在位置概率的一次范数中趋于 $P_0'(\lambda)x^2/(2\lambda)$，$U'$ 在二次范数中趋于 $P_0'(\lambda)x/\lambda$。同样由普通范数及梯度得 $P_k Z\to P_0(\lambda)Z$ 的质量图收敛。故
$$
      4\langle P_0(\lambda)Z,J\mu(g)Z\rangle
        =\sigma^2\int_0^\infty\frac{P_0'(\lambda)}{\lambda^3}
           \int \left[((\lambda y)^2+\lambda^2)g'(\lambda y)
                           -2\lambda y g(\lambda y)\right]d\rho(y)d\lambda .
                                                                    \tag{4}
$$
这一步只用多项式在第一槽的质量图逼近。未假定无界二次剖面保持自旋图域。

## 解除倍率磨光

伸缩下 $N_p(m)=N(m/p)$，$p>0$，所以 $\partial_p N_p$ 在质量型域取值的分布中为其伸缩导数。用 $J N_p=(m^2+p^2)(N'_p-L_p)/(2i)$，对质量型域内固定的测试 $w=J_d\mathcal H[\sigma P_0(\lambda)/\lambda]$，其质量表示及任意次 Euler 微分都在质量型域。因而 $\langle w,J N_p\rangle$ 可将伸缩导数移到测试上，在 $p>0$ 取连续值。这定义 (1) 左侧的倍率分布在 $p=1$ 的读数。右端 (4) 的长度带紧，$g=1-e^{ipx}$ 时由位置二阶矩在 $p>0$ 有局部一致上盖和连续值。故可在 (4) 中直接代 $p=1$。

记 $\phi(\lambda)=\int e^{i\lambda y}d\rho(y)$。右端内积分成为 $i\lambda^2(\phi''-\phi)-2i\lambda\phi'$。令
$$
    u=\sigma P_0/\lambda,\qquad
    H_2=1-\partial_\lambda^2+2/\lambda^2,\qquad
    D=\lambda\partial_\lambda,\qquad f=\sigma\phi/\lambda .
$$
有 $\sigma P_0'=(D+1)u$，$H_2 f=\sigma((\phi-\phi'')/\lambda+2\phi'/\lambda^2)$。于是 (4) 即
$$
              4i\langle u d,J N\rangle
                       =\langle(D+1)u,H_2 f\rangle .               \tag{5}
$$
配对以第二槽线性，先对实 $u$ 再复化。

## 三半阶变换

在开长度半轴，$H_2 f=\sigma/\lambda-H_2\mathcal H n$，因为 $P N=d\,\mathcal H n$，这里 $P$ 是逐真长度投到 $d$ 的投影。两项均可按质量型域的反对偶延拓，$\sigma/\lambda$ 对应质量上的常函数一。取 $\psi$ 光滑紧支于正质量轴，$u=\mathcal H\psi$。在长度零端它和任意固定次数的 Euler 导数均为 $O(\lambda^2)$，无穷处迅降。先乘双端对数截断，再去截断时 $u,Du$ 均在 $H_2$ 的型域中收敛。这保证了 (5) 右侧的收敛。左侧因上节将伸缩导数移到测试的解释也有同一图收敛。故在质量表示中对所有这类 $\psi$ 成立，且无未指定的零端项。

由 $\mathcal H D\mathcal H=-m\partial_m-1$，(5) 给
$$
     4i\langle e\psi,J N\rangle
       =\langle -m\partial_m\psi,1-(1+m^2)n\rangle .
$$
这就是 (1) 第一式。代入 $L_1$ 的定义，$\partial_p n(m/p)|_{p=1}=-m n'(m)$ 即得第二式。用 [07 的导数质量范数 (1)](../../20261211-ising-c4-07-radial-comparison/wave/speed.md) 和正交投影得 (2)。

**未决处。** (1) 保留了 $e$ 上的带号自旋和，尚未取得可与泄漏首项矛盾的正号界。$Cd=0$ 也未在实际网证明。
