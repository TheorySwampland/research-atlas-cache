# 严格负转移与磁质量预解式

沿用[磁质量反演 (1)–(7)](wave.md)的实际切线输入，物理解释使用[负转移方程 (1)–(3)](../marginal/transport.md)。本页只在磁质量 $N$ 的正紧带上取预解式。令 $\rho=\rho_X$，$A=J_X^*\Lambda^2J_X$ 在指定波上定义，$h_a=A e^{-aN^2}$。$L^2(\rho)$ 中的输入变量和输出变量有时分别写成 $m,N$，以免把 $A$ 当成质量乘法。

## 横动量差

固定 $0<w<1$，$s=(1-w)/w$。把[磁谱系数 (4)](wave.md)换回 $x$，记
$$
     \mathcal F_w(x,N)=\sqrt w\,W_{s,w x^2/4}(N),\qquad x\ne0 .
$$
先作关于 $x$ 的偶延拓。对每个 $\lambda>0$ 定义
$$
 \begin{aligned}
   R(\lambda)&=A\big[(m^2+\lambda)^{-1}\big]
                   =\int_0^\infty e^{-a\lambda} h_a\,da,\\
   B(\lambda,N)&=-\frac{8N^2}{\lambda+N^2}
                              -(\lambda+N^2)^2 R(\lambda)(N),\\
   \lambda_k(N)&= k^2/w+sN^2 .
 \end{aligned}                                                        \tag{1}
$$
第一行成立于二次空间。事实上热波的 $\Lambda^2$ 图范数在 $a=0$ 的上盖 $C(a^{-\delta_+/2}+a^{1-\delta_+/2})$ 可积，大端付多项式，用闭性即可。对 $\lambda_k(N)$ 作变参数取值时直接在积分内乘 $e^{-a\lambda_k(N)}$。在任意 $0<d<N<D$ 上，$\lambda_k(N)$ 于 $k$ 的实紧段有共同正下界，故也可用图上的解析族取可测版本代入。

则对任意实 $k,p$，
$$
 \boxed{\quad
       \int_{\mathbb R}(\cos(kx)-\cos(px))\,\mathcal F_w(x,N)\,dx
           =\frac\pi2\big[B(\lambda_k(N),N)-B(\lambda_p(N),N)\big]
 \quad}                                                             \tag{2}
$$
在上述质量带的 $L^2$ 成立。两项右边作为 $k$ 或 $p$ 的函数在 $|\Im k|<\sqrt{1-w}\,d$ 或相应 $p$ 的开带解析。相对于光向动量一的输入，$\lambda_k$ 恰是把输入质量平方置零后，磁转移的负 Lorentz 平方。没有指定相应振幅在 $x=0$ 的常数接触。

## 证明

式 (4) 的热时 $a$ 系数用 $B_a$ 表示，注意与 (1) 的 $B(\lambda,N)$ 区分。$\|\mathbf1_{d<N<D}e^{-asN^2}B_a\|_2$ 在 $a\le1$ 至多为 $C a^{-1-\delta_+/2}$，$a\ge1$ 时有指数衰减。因
$$
     \int_{\mathbb R}|\cos(kx)-\cos(px)|e^{-w x^2/(4a)}dx
                 \le C_{k,p,w} \sqrt a\,\min(a,1),
$$
(2) 左边可以绝对换序。Gaussian 的变换给 $2\sqrt{\pi a/w}\,e^{-ak^2/w}$，消去 (4) 中 $a^{-1/2}$ 后得到
$$
        \frac\pi2\int_0^\infty
                \big(e^{-a\lambda_k}-e^{-a\lambda_p}\big)B_a\,da .
$$
$-8N^2e^{-aN^2}$ 项直接积分。余下 $-(\partial_a+N^2)^2 h_a$ 作两次分部，系数 $N^2$ 始终作用在输出。第一轮在 $a=0$ 的端项因指数差为 $O(a)$、$\|h'_a\|\le C a^{-\delta_+/2}$ 而消失；第二轮因 $\|h_a\|\le C a^{1-\delta_+/2}$ 消失。大端均有指数衰减。这就得到 (1)–(2)，没有为 $h'_0$ 赋值。

作为变参数取值的另一种解释，$\lambda\mapsto R(\lambda)$ 在任一正紧段有任意阶连续的 $L^2$ 导数。由一维 Sobolev 上盖，可在几乎处处的 $N$ 上取得对 $\lambda$ 连续的版本。该版本与上述积分定义相同，先取有理 $\lambda$ 再用连续性即可。复带结论由 $\Re\lambda_k>0$ 局部一致得到。

## 接触项与尺度律

取任意不空实开段 $I$。若某条切线对所有 $0<d<D$、所有 $k,p\in I$ 有 (2) 左边为零，则 $\mathcal F_w$ 在 $x\ne0$ 恒为零。这一步只须一份固定 $w\in(0,1)$。确实由解析性，(2) 对全部实 $k,p$ 取零。在 $k$ 上求两次导数得 $x^2\mathcal F_w$ 的 Fourier 变换恒为零。由上面的小端上盖及大端指数可积，故 $W_{s,l}=0$ 对这个 $s$、所有 $l>0$ 成立。按[反演稿末节](wave.md#一个等价的零式)以 $1/a$ 为变量取 Laplace 唯一性，即得整个线段缺陷恒零。

还有一个不经过 Lorentz 参数的等价条件。对每个正质量紧段要求 $B(\lambda,N)$ 与 $\lambda>0$ 无关。必要性由 (2) 在所有 $k$ 取同值而来。按上述连续版本，几乎处处 $N$ 先对有理 $k$ 同时成立，再用 $\lambda$ 的解析性从 $(sN^2,\infty)$ 延至整个正半轴。充分性直接由 (2)。此时写 $B=-c(N)$，有
$$
       A e^{-a m^2}(N)
                   =\big(c(N)a-4N^2 a^2\big)e^{-aN^2}.              \tag{3}
$$
由 (1) 和 Laplace 唯一性，先在正紧带检验。若再已知磁二点是 $x^{-2d_*}$，则由完整线段消失与[单条型等价](single.md)知 $c(N)=4(d_*-1/2)$。这与参考长度 Hankel 算子的径向二阶导数一致。

对全模型，每条切线得到 (2) 的上述开段零式即足以用[选择稿](selection.md)完成 C。该条件在一般实际切线上尚未证明。此处的横动量差在原点去除了常数接触，不能拿未相减的单项积分替换。
