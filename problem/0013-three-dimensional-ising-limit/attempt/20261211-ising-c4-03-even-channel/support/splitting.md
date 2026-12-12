# 实预解的尺度平均与二点谱代价

ising-03，Lacia。版本 1，2026-12-12 UTC。使用[精确单向积分 (1)–(4)](primitive.md)、02 [单磁范数 (1)](../../20261211-ising-c4-02-entropy/front/variance.md)与[回归平衡 (1)–(3)](../../20261211-ising-c4-02-entropy/front/balance.md)、05 [允许缺口 (1)](../../20261211-ising-c4-05/energy/allowance.md)的候选输入。全篇 $e$ 取 **02 的单位**，是 05 长度余项稿的 $e$ 除以四。$\delta$ 是比较参数，$d$ 是随预解参数变动的读数。

## 正项分解

令 $A(q)=\int(m^2+q)^{-3}d\rho(m)$，$\partial=q\partial_q$。写

$$
 \begin{aligned}
    d(q)&=3+\partial\log A(q),
                       &e(q)&=d(q)/3-Q_q/(4A(q)),\\
    \mathcal E(q)&=e(q)+\partial d(q)-2\partial e(q),
                       &B_\delta(q)&=\frac{C_{\delta,q}^{\rm r}-Q_q}{4A(q)} .
 \end{aligned}
$$

$Q_q=\|\Lambda Jp_q\|^2$。按 02 的范数稿，$\mathcal E\ge0$ 为全部重数的平方范数除以 $A$，且 $0<d<3$、$0\le d/3-e\le1$，$\mathcal E$ 有共同上盖。此处 $B_\delta$ 只表归一化的实预解缺口，与复高斯修正压力区别使用。$\delta\in[\delta_-,\delta_+]$ 时用[实预解尾 (1)](bessel.md)的 $C_{\delta,q}^{\rm r}$。在任意 $\delta>0$ 也可按[单向积分稿末式](primitive.md#两个后果)的二点公式定义 $C_{\delta,q}^{\rm r}$，此扩张只用实正积分，不需要将复高斯尾的估计延到这些 $\delta$。

固定 $q,\delta>0$。令

$$
    Z_\delta(t)=\frac{A(qe^t)}{A(q)}e^{(3-\delta)t},\qquad
    H(x)=x-1-\log x,\qquad t\ge0 .
$$

有精确的非负分解

$$
 \boxed{\quad
     B_\delta(q)=
        \frac12\int_0^\infty e^{-t/2}\mathcal E(qe^t)\,dt
       +\frac18\int_0^\infty e^{-t/2}H(Z_\delta(t))\,dt .
 \quad}                                                             \tag{1}
$$

第一项与 $\delta$ 无关，第二项只用二点。尤其在任意纯幂磁二点、$\delta$ 选匹配值时，只有第一项留下。不能据磁二点纯幂丢去它。

## 推导与端点

单向积分稿 (1) 对上段扩张的 $\delta>0$ 仍成立。由该稿末式及 05 的全范数展开即可，$q\to\infty$ 时 $q^{5/2-\delta}Q_q\to0$ 用任一原区间中的比较值和 $Q_q\le C_{\delta',q}^{\rm r}=O(q^{-3+\delta_+})$。由 02 范数稿 (1) 和 05 的换元，

$$
 \frac{L_\delta(h)}{A(h)}
    =\mathcal E(h)+2(\delta-d(h))e(h)+(\delta-d(h))^2 .
$$

故单向积分中置 $h=qe^t$，右侧化为上述表达按 $e^{-t/2}Z_\delta(t)dt/2$ 的积分。全部 $t$ 导数在以下推导里保持 **$\delta$ 固定**。记 $r(t)=d(qe^t)-\delta$，$w(t)=e^{-t/2}Z_\delta(t)$，则 $w'=(r-1/2)w$。在积分中使用 $\mathcal E=e+\partial d-2\partial e$，有

$$
 \begin{aligned}
  B_\delta(q)
      &=\frac12\int_0^\infty
             \left[-2(we)' + (wr)' +wr/2\right]dt\\
      &=e(q)-\tfrac12(d(q)-\delta)-\tfrac14
                                +\tfrac18\int_0^\infty w(t)dt .
 \end{aligned}                                                       \tag{2}
$$

这里 $e$ 在积分中指 $e(qe^t)$。两次在无穷端的边值都为零。确实 $d,e$ 一致有界，且 $w(t)\le C_q e^{-(1/2+\delta-\delta_+)t}$，由 $A(h)$ 的二点增长上盖。零端 $w(0)=1$。在 $q=1$ 时 $A(1)$ 有共同正下盖，故 $C_1$ 与切线无关。另在 $t=0$ 用 $e(q)$ 的实际值，没有引入零参数极限。

由 02 回归稿 (3)，再对 $\partial d$ 项分部，有

$$
 \frac12\int_0^\infty e^{-t/2}\mathcal E(qe^t)dt
          =e(q)-\frac12d(q)+\frac14
                       \int_0^\infty e^{-t/2}d(qe^t)dt .
$$

对 $\log Z_\delta(t)=\int_0^t r(u)du$ 积分，零端为零、大端最多线性。结合 (2) 即得 (1)。以上没有在 $L_\delta$ 中把最小化参数换成 $d(qe^t)-e(qe^t)$。

## 允许总质量无穷的回归

若 Comparator C 失败，取 02 回归平衡稿给出的非零不变 Radon 测度 $\mu$，载于非固定切线。下文 $q=1$，省略参数时取一。则 $\mathcal E,e,\partial d\in L^1(\mu)$，$0<\int \mathcal E\,d\mu=\int e\,d\mu<\infty$。由正预解伸缩换元，$d_X(e^t)=d_{\sigma_{-t/2}X}(1)$，对 $e,\mathcal E,\partial d$ 也一样。这是比值和对数导数的换元，**没有**用 $A_X(e^t)=e^{(\delta-3)t}A_X(1)$。于是 (1) 的首项可积，积分恰为 $\int e\,d\mu$。

取每枚切线自己的 $\delta_* = d(1)-e(1)$，即最小化 $L_\delta(1)$ 的参数。由 $\delta_*=2d/3+Q_1/(4A)>0$，可用上述扩张，且 $\delta_*<3$。此时第二项也绝对可积。确实

$$
 \begin{aligned}
    \int |\log Z_{\delta_*}(t)|\,d\mu
       &\le t\|e\|_1+\tfrac12t^2\|\partial d\|_1,\\
    H(Z_{\delta_*}(t))
       &\le (1+C e^{\delta_+ t})|\log Z_{\delta_*}(t)| .
 \end{aligned}
$$

首行用 $\int_0^t |d(e^u)-d(1)|du$ 及不变性，次行用 $Z_{\delta_*}(t)\le C e^{\delta_+ t}$ 和中值定理。指数权 $e^{-t/2}$ 使乘积可积。由于 $\int e>0$，在一块正测集上 $e\ne0$。其上的 $\log Z_{\delta_*}$ 在 $t=0$ 的导数正是 $e$，故 $H$ 项严格为正。得到

$$
     \boxed{\qquad
          0<\int e\,d\mu
                    <\int B_{\delta_*}(1)\,d\mu<\infty .
            \qquad}                                                 \tag{3}
$$

没有将常数或 $d$ 本身在 $\mu$ 上拆开作积分。若始终取同一个指定的 $\delta$，第二项可能没有上述绝对可积保证。

## 一枚实窗的上界与缺口

由 (2)–(3)，对所有实际切线仅须有下式即可得完整 C，

$$
  \boxed{\quad
      \int_0^\infty
           \frac{A(e^t)}{A(1)}e^{(5/2-\delta_*)t}dt
                    \ \le\ 2+4e(1),\qquad
           \delta_*=d(1)-e(1) .
  \quad}                                                            \tag{4}
$$

确实 (4) 恰为 $B_{\delta_*}\le e$。左侧的积分除 $\delta_*$ 外只读二点，$e(1)$ 只另用 05 的一枚实预解真面二阶矩。和 05 [允许缺口 (1)](../../20261211-ising-c4-05/energy/allowance.md) 相比，(4) 未用 $q$ 导数的真面交叉读数，代之以全部较大预解参数上的二点积分。两种界均未证明。若 $d$ 为常数且 $\delta_*>0$，则左侧化为 $(1/2-e)^{-1}$，这里 $e\le d/3<1/2$ 由纯幂的严格滑动指数上盖。故这个特例 (4) 只允许 $e=0$。单向积分和回归平衡单独给了相反的平均方向 (3)，尚不能由它们之间的换元排除实际非固定轨道。
