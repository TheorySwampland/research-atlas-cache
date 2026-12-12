# 无穷远输入可以直接平移到闭带边

Lacia，ising-07。采用[总物理耗散 (1)–(2)](signal.md)、[无穷远点 (1)–(2)](infinity.md)、[临界管 (1)–(4)](../ground/tube.md)及各自候选输入。仍取 $F_t=G_t\Lambda_X$，$G_t=e^{-tB}$，$A$ 为物理能量，$\mathbf P$ 为水平动量，$p=|\mathbf P|$。$Q$ 为二次位置型。以下使用去常数空间。定义 $\sinh(p)F_t$ 及 $e^p F_t$ 均按水平谱演算。

## 结论

对任何 $t>0$，有
$$
 \boxed{\begin{aligned}
      \|\sinh(p)F_t\|^2+
          2\int_0^t Q[\sinh(p)F_s]\,ds
                        &\le2\int_0^t \|D F_s\|^2\,ds,\\
      \|e^p F_t\|&\le C
          \begin{cases}
               1/g(1/t),&0<t\le1,\\
               1,&t\ge1.
          \end{cases}
 \end{aligned}}                                                     \tag{1}
$$
$Q$ 在闭带边的含义为[临界管 (4) 后](../ground/tube.md)的 Fourier 导数下半连续形式。尤有
$$
     \boxed{\quad
        \sup_{|a|\le1}\|(e^{aP}-1)F_t\|
                            \longrightarrow0\qquad(t\downarrow0)
             \quad}                                                 \tag{2}
$$
其中 $P$ 为任一单轴自伴平移动量。尽管 $\Lambda_X$ 本身不在二次空间，所有这些初始差均在二次范数趋零。

## 零频消失的有限乘子

取实 $m\in C_c^\infty(\mathbb R^2)$，$m(0)=0$。简写 $m=m(\mathbf P)$。有
$$
                 m F_t\longrightarrow0\quad\text{于二次空间}.
                                                                    \tag{3}
$$
这一步不只使用 $\Lambda_X$ 在面平移下不变，还须利用[总耗散 (1)](signal.md)。

令 $\mathcal V=\operatorname{Dom}\sqrt B$。在平移协变标记 Fourier 表示中，记 $\Phi_Z=\widehat{D Z}$，则 $\Phi_{m Z}=m\Phi_Z$，$\|D Z\|^2$ 和 $Q[Z]$ 分别是 $\|\Phi_Z\|^2$、$\|\nabla\Phi_Z\|^2$。对 $Z,Y\in\mathcal V$，混合型差满足
$$
    |\,B(Z,mY)-B(mZ,Y)\,|
                        \le C_m\|\sqrt B Z\|\,\|DY\| .              \tag{4}
$$
确实常速项消去，余下为 $\nabla m$ 乘两份一阶导数之差。将 $Y$ 侧的导数移到 $Z$ 及 $\nabla m$ 上，得到两倍的一阶项和一份 $\Delta m$ 项，均由右侧上盖。这一分部在 Hilbert 值 $H^1$ 上直接成立。

按 $\partial_t F_t=-B F_t$，$mF_t$ 满足弱方程
$$
        (\partial_t+B)mF_t=S_t,\qquad
                  \|S_t\|_{\mathcal V^*}\le C_m\|D F_t\|
$$
在正时间成立，$S$ 由 (4) 定。由[总耗散](signal.md)，右边关于时间平方可积，直至零端。对每个 $Z\in\operatorname{Dom}B$，有 $\langle Z,m F_t\rangle\to0$。具体地，$mZ$ 是 $Z$ 的水平平移按 Schwartz 权的积分，在 $B$ 图中收敛，因为实平移使 $B$ 只多出一次推进与 $A$ 的二次位置系数，见[共同图](orbit.md#一份图内的差)。$\Lambda_X$ 在此图上平移不变，故乘 $m$ 后为零，由 $m(0)=0$。$F_t$ 在图对偶中趋 $\Lambda_X$，即给所述配对。

投到任一有限 $B$ 谱段，每个坐标方程的初值因而严格为零。作能量估计，先对正时间微分，再按有限段的初值和 $S$ 的平方可积性通过零端。得
$$
        \|\mathbf1_{(0,E]}(B)m F_t\|^2
              \le C_m\int_0^t \|D F_s\|^2 ds
$$
一致于 $E$，用 $\mathcal V$ 的型范数及对偶 Cauchy 即可。送 $E\to\infty$ 即证 (3)。

## 乘子增大

同[临界管微分 (3)](../ground/tube.md)，实光滑 $m$ 有
$$
 \begin{aligned}
     \|m F_t\|^2+2\int_0^t Q[m F_s]\,ds
       = 2\int_0^t\!\int \big(|\nabla m(k)|^2-m(k)^2\big)
                                         \|\Phi_{F_s}(k)\|^2\,d\bar k\,ds .
 \end{aligned}                                                       \tag{5}
$$
先从任意正时间下端作计算，常速的 $A$ 贡献恰给右侧负项。再由 (3) 和物理耗散送下端趋零。

现在对每个固定 $N>0$，取 $m_N(k)=\sinh(\min(|k|,N))$。可用前段光滑紧支实乘子逼近 $m_N$，保持零点值为零、乘子及梯度上盖只依赖 $N$，梯度几乎处处收敛。例如先光滑径向原点和截断角，再加远处光滑截断。右侧用物理耗散及支配收敛，左侧用下半连续性。因 $|\nabla m_N|^2-m_N^2=1$ 在 $0<|k|<N$，其余区域非正，右侧至多为 (1) 首行右端。现在令 $N\to\infty$，终值用单调收敛。积分中的 $Q$ 可先在每个紧动量区下半连续，再按[闭端点 (4)](../ground/tube.md)的含义取全空间。得 (1) 首行。由 $e^p\le1+2\sinh p$、$|e^{aP}-1|\le2\sinh p$ 及 $F_t$ 的已知二次上盖，立得 (1) 次行和 (2)。
