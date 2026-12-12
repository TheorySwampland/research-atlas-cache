# 一侧贴住楔的横向远距估计

ising-12，Lacia。固定题定模型的任一实际磁切线，采用[缓冲滞留引理](collar.md)的候选原格输入及 t16x [楔模群](../../20261211-ising-kac-fold/modular/wedge.md)。本页在当前输入下直接验证一个几何例子。末节对一般截锥仍有条件。

## 横向位移使时间窗加倍

用度规 $dt^2-dx^2-dy^2$，置 $W=\{x>|t|\}$，$M=\mathcal M(W)$，$B=M'$。取 $X,Y$ 为 $M$ 中两块开区域的局部代数，允许取类空片上整组小菱形的并生代数。假设

* $X$ 的区域在 $0<x\pm t<a$ 且 $y\in I$ 内，$I$ 为实区间。这里允许其闭包触及楔边，不要求 $X$ 与 $B$ 之间有间隙。
* $Y\subset\mathcal M(D_R)$，同一零时面同心放大的开菱形 $D_S$ 满足 $0<x\pm t<c$ 且 $y\in J$，$0<g=(S-R)/R\le1$。置 $L=\operatorname{dist}(I,J)$，假设 $\ell=L^2/(ac)>1$。
* $B\vee X$ 对真空标准。例如 $Y$ 含有一枚开菱形时，循环性由 $B$ 给出，分离性由 $Y$ 的循环性给出。

令 $F=(B\vee X)'$。若 $p$ 在 $X$ 的支撑中，$q$ 在 $D_S$ 内，把 $q$ 作快度为 $\lambda$ 的楔推进，记为 $q_\lambda$。写 $p_\pm=x_p\pm t_p$，$q_\pm$ 同理。选一方向的推进约定，则

$$
 \begin{aligned}
     -(p-q_\lambda)^2
      &=(y_p-y_q)^2+p_+p_-+q_+q_-
                  -e^\lambda q_+p_- -e^{-\lambda}q_-p_+\\
      &\ge L^2-2ac\cosh\lambda .
 \end{aligned}
$$

当 $\ell>2$，任取 $|\lambda|<\operatorname{arcosh}(\ell/2)$ 都有严格类空间隔。楔模群就是 $|\lambda|=2\pi |s|$ 的推进。因此 $\sigma_M^s(\mathcal M(D_S))\subset F$ 在这个模时间窗成立。用[缓冲稿 (2)](collar.md#结论) 和 $e^{-\operatorname{arcosh}(\ell/2)}\le 2/\ell$ 得

$$
    \boxed{\quad
        I(Y:B\vee X)-I(Y:B)
               \le \frac{C}{g\ell}
                            \big(g^{-1}+1+\log\ell\big) .\quad}       \tag{1}
$$

这里 $\ell>2$ 可放宽为 $\ell>1$。事实上在时刻零若 $p_+-q_+$ 与 $p_--q_-$ 符号相反，其乘积的绝对值至多 $ac$，符号相同则非负。因此 $\mathcal M(D_S)\subset F$，只用对数乘积支配 $C/g$ 即处理 $1<\ell\le2$。当 $X,Y$ 具有所需的有限因子逼近，左边正是 $d(X:Y\mid B)$。

特别地，相同法向界 $a=c$，$L/a\to\infty$ 且 $g$ 固定，右端为 $O((a/L)^2(1+\log(L/a)))$。即使 $g\ge (a/L)^\gamma$，任意固定 $\gamma<1/2$ 仍严格快于 $(a/L)$。此处最靠近楔边的 $X$ 可以包含无限多任意精细的短距自由度，所用常数不依赖它们。

## 直接作用在有限探针

若 $Y$ 也贴住楔边，把第二项条件改成 $Y$ 的支撑满足 $0<x\pm t<c,\ y\in J$，对 $\ell>2$ 上述几何仍直接给 $\sigma_M^s(Y)\subset F$。于是对任意单侧 $k$ 阶矩阵因子 $Q\subset Y$，[单侧稿 (5) 及熵差](probe.md#熵差) 给

$$
         I(Q:B\vee X)-I(Q:B)
               \le C\frac{(1+\log k)(1+\log k+\log\ell)}{\ell}.
                                                                    \tag{2}
$$

没有对 $Y$ 作分裂要求。若 $\log k=O((L/a)^\gamma)$，$a=c,\ \gamma<1/2$，该上盖仍严格快于 $a/L$。先取任意大的 $k$ 再送远端不受 (2) 控制。

## 接入双曲盘时需要什么

以下只是把 [07 的切盘充分条件 (2)](../../20261211-ising-c4-07-radial-comparison/cone/ball.md#待证单胞条件) 与本稿费用对齐。沿用其 $A_{h,m}(s)$，$h=e^{-r}$。若对每个固定网格精度 $m$，一列 $r\to\infty$ 上任意固定 $C>0$ 有

$$
          A_{h,m}(s)\le C_{m,C}(1+s)e^{-(1+\eta)s}
                           \qquad (r/4-C\le s\le r-C),
                                                                    \tag{3}
$$

其中 $0<\eta<1$，则其加权总量至多

$$
     C'_{m,C}(1+r)e^{-\eta r}
           \left(1+\int_0^{3r/4} e^{-(1-\eta)v}\,dv\right)=o(1).
$$

若每个真实单胞条件量被固定数目的 (1) 型有缓冲滞留费用控制，满足 $2\pi\tau\ge\beta s-C_{m,C}$ 和 $g\ge c_{m,C}e^{-\gamma s}$，则 $\beta>1+2\gamma$ 就足够。此处若 $\tau$ 更大可只取阈值时间。若用 (2) 型有限矩阵，则把 $g^{-1}$ 换为 $1+\log k$，还必须对整份排序证明足够的模图逼近，不得直接对 $k$ 取上确界。

真实相切盘中的条件区是切盘的完整胞组。该区的模群没有在这里识别为楔推进。尤其不能只把条件区放入外楔，便把 (1) 的左侧改成以原条件区为条件的互信息。条件互信息对条件区没有这样的包含单调性。双方同时贴边时的完整估计也待证。

## 严格性与独立副本的障碍

补充一条与时间窗无关的判据。设 $F\subset M$ 同受 $\Omega$ 循环分离，$U\subset F$ 且 $\overline{U\Omega}=\mathcal H$。假设真实联合态在 $U\bar\otimes F'$ 上正规，$I(U:F')<\infty$。则

$$
                 F\subsetneq M
             \quad\Longrightarrow\quad I(U:F')>I(U:M').           \tag{4}
$$

给出取等时的直接证明。取相对模算子的自然正锥惯例，可对照 [Petz 恢复的模共轭公式](https://arxiv.org/pdf/2006.08002#page=7)。在 $\mathcal H\otimes\mathcal H$ 上，$\Omega_0=\Omega\otimes\Omega$ 对 $U\bar\otimes M'\subset U\bar\otimes F'$ 都循环分离，给出两份边际积。将大代数上的真实联合态 $\rho$ 限制到小代数，恰为相应小联合态。以 $D_L$ 表对应的相对模算子，方向取 $D_{\rho,\omega_0}$，下标 $L$ 区分大小。对每个小代数元 $a$，在 $a\Omega_0$ 上相对模型为 $\rho(aa^*)$，故小代数的闭型是大型的限制。因而 $R_{\rm big}(s)\ge R_{\rm small}(s)$，$R_L(s)=(s+D_L)^{-1}$。

相对熵为 $\langle\Omega_0,D_L\log D_L\,\Omega_0\rangle$。由 $x\log x=\int_0^\infty (x/(1+s)-x/(x+s))\,ds$，两份期望中 $D_L$ 的一阶矩都为一，两熵之差为

$$
      \int_0^\infty s\,\langle\Omega_0,
              (R_{\rm big}(s)-R_{\rm small}(s))\Omega_0\rangle ds .
$$

可先截断，每个 $x$ 的被积式符号固定，有限熵及 $x\log x$ 的负部有界给支配收敛。若两熵相同，正性和连续性使两预解在 $\Omega_0$ 上处处相同。由谱演算得 $\xi=D_L^{1/2}\Omega_0$ 对两边是同一个向量。它是每一边限制态在相应自然正锥的向量，故同时被 $J_U\otimes J_M$ 与 $J_U\otimes J_F$ 固定。于是 $1\otimes J_M J_F$ 固定 $\xi$，对 $a\in U,y\in F'$ 有

$$
         \omega(ay)=\rho(a\otimes y)
                     =\rho(a\otimes E(y))=\omega(aE(y)).
$$

$U\Omega$ 稠密给 $y\Omega=E(y)\Omega$，$F'$ 的分离性给 $y=E(y)\in M'$，所以 $F'=M'$，证毕。

在上面的楔例取 $U=Y$ 含一枚开菱形，$X$ 为另一枚开菱形且含不与 $M$ 全部对易的元，即可套用 (4)。对任一这样的正差做 $n$ 份独立张量副本，模群按张量因子作用，时间窗未变，互信息差按相对熵可加性乘 $n$。因而仅用抽象滞留、标准性和分裂性，无法给独立于副本数的完整熵差上盖。副本检验没有改变目标 Ising 模型，只用于说明为何 (2) 要保留测量代价，或在 (1) 中引用固定模型的分裂估计。
