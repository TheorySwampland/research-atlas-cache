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
