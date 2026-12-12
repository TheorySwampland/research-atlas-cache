# 无穷远源与带边向量的单位配对

本端 ising-c4-07，Lacia。采用[全实轴延拓 (1)–(3)](continuation.md)、[球面坐标 (1)](coordinate.md)、[无穷远源物理图 (1)](../exterior/pole.md)、10 [高频源 (1)–(3)](../../20261211-ising-c4-10-replica-coupling/orbit/source.md)及各自候选前提。固定任意实际切线，$K(1)=1$，$U=B^{-1}\Lambda_\infty$。取 10 所用的实径向光滑频率开关 $\chi$，在 $p\le1$ 为零、$p\ge2$ 为一。令
$$
       U^+=\chi(p)U,\qquad U^-=(1-\chi(p))U,\qquad
                          D^+=B U^+ .
$$
$U^+\in\operatorname{Dom} B$，$D^+$ 支在 $1\le p\le2$ 的水平频带，$U$ 本身不作 $B$ 型域操作。$G_s=e^{-sB}$，$M$ 是[带边向量 (1)](horizon.md)，$\theta_t=\tanh t$，$h_t=\sqrt{1+\operatorname{sech}^2 t}-1$。

## 结论

采用延拓稿的 $\mathscr L_t$，有
$$
 \boxed{\begin{aligned}
     \langle\xi(0),e^P D^+\rangle&=1,\\
     \frac d{dt}\mathscr L_t(U^+)
                 &=\mathscr L_t(D^+)
                  =1+O(h_t g(h_t))\qquad(t\to+\infty).
 \end{aligned}}                                                      \tag{1}
$$
第一行是不依赖开关形状的紧动量带配对。特别有绝对收敛的常数
$$
 \begin{aligned}
   C_X&=\langle\xi(0),e^P U^-\rangle
        +\int_{-\infty}^0\langle M,G_{-t}D^+\rangle\,dt
        +\int_0^\infty\big[\mathscr L_t(D^+)-1\big]\,dt ,
 \end{aligned}
$$
满足
$$
 \boxed{\qquad
    \langle u_{h_t},e^{\theta_t P} U\rangle
               = t+C_X +O\big(h_t g(h_t)\big)
                                      \qquad(t\to+\infty).
       \qquad}                                                      \tag{2}
$$
$C_X$ 一致有界，余项常数对实际切线一致。由[实对数稿 (2)](../exterior/logarithm.md)可识别 $C_X=c_X-\log 2$。本推导不使用该稿的对数主项，且在这一条路径上误差为 $O(e^{-2(1-\beta)t})$。不对该稿的任意两参数范围作同一改进。

## 紧频带的代数计算

对水平向量 $y$ 记 $\xi(y)$ 为原始磁点分布。由[球面坐标 (1)](coordinate.md)的第三坐标，任意 $Z\in\operatorname{Dom}B$ 满足
$$
      \langle \xi(y),B Z\rangle
                   =(1+|y|^2)\langle\xi(y),A Z\rangle
$$
于分布。用于 $Z=U^+$，按[物理图 (1)](../exterior/pole.md)及 $A$ 与 $p$ 对易，
$$
      \langle \xi(y),D^+\rangle
             =1-(1+|y|^2)\langle\xi(y),A U^-\rangle .
$$
此处两边除了常数和多项式外，配对都是紧水平动量项。沿第一轴取 $y=(-x,0)$，平移符号使左侧为 $\langle\xi(0),e^{ixP}D^+\rangle$，等式对实 $x$ 成立。两边皆整函数，取 $x=-i$，即得 (1) 首行。无需在虚位置本身定义磁点随机变量。

## 沿二次时间积分

由 10 高频源 (3)，$\|e^P U^+\|\le C$。$U^+$ 径向，故对任意 $\gamma<1$ 的非负指数都有 $\|e^{\gamma p}U^+\|\le C_\gamma$。确实在水平谱上取角平均，$e^{2p\cos\varphi}$ 的均值至少为 $c e^{2p}/\sqrt{1+p}$，在宽度 $1/\sqrt{1+p}$ 的角窗内即可得出。$D^+$ 是紧频带，故[延拓 (1)–(2)](continuation.md)可用它作导数，结合 (1) 首行得第二行。

在负半轴上这份导数是 $\langle M,G_{-t}D^+\rangle$，由去常数谱隙一致可积，且 $\mathscr L_t(U^+)$ 在负无穷为零。正半轴的导数减一由 (1) 一致可积，$t$ 以后的尾至多 $C h_t g(h_t)$，按滑动上幂和 $h_t\asymp e^{-2t}$ 即可。因此
$$
          \mathscr L_t(U^+)=t+C_X-\langle\xi(0),e^P U^-\rangle
                                             +O(h_t g(h_t)).
$$
对 $U^-$ 直接用延拓稿 (2)，加回低频得 $\mathscr L_t(U)=t+C_X+O(h_tg(h_t))$。最后由 $\|e^{\theta_tP}U\|\le C$，可把[延拓 (1)](continuation.md)中的 $m_t$ 换成 $u_{h_t}$，误差仍是同一上盖。证 (2)。

(1) 还给出无穷多个不同的正谱点 $\lambda$，使
$\langle M,\mathbf1_{\{\lambda\}}(B)D^+\rangle\ne0$，否则按负半轴的有限指数和延拓，正无穷不可能趋于一。这里得到的是有号谱配对；未证明第一非真空谱点的同一项非零。
