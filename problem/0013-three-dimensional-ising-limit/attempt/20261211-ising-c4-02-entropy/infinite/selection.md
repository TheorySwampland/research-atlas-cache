# 单枚磁点的正动量转移

ising-02，Lacia。固定[本端模型](README.md#使用范围)的一枚实际切线。条件候选稿，复用 t16w [磁点 (1)–(5)](../../20261211-conformal-locality/shellflux/point.md)、本端[二重对易子 (1)](../review/local.md)和 07 [逐格幂 (3)–(5)](../../20261211-ising-c4-07-radial-comparison/chart/boundary.md)及所引上游。这里允许两端都有非零动量。只用一个位置窗，读出任意指定的光向动量转移。

## 一侧的函数演算

在同一张零面取 $P=(0,v,y)$，写 $\Phi=\phi(P)$，型用第一槽反线性。$H_g=b p(g)$ 为加回质心后的光线位置读数，$K_*^2=k^2+M^2=2ab$。取 $0\le\chi\le1$ 光滑紧支，$\chi(0)=1$，置
$$
            g(t)=\chi((t-y)/h),\quad L=H_g,\qquad 0<h\le1 .
$$
取 $\xi,\eta$ 为真空与 $b$ 正紧带中 $\operatorname{Dom}K_*$ 向量之和。设 $F$ 为实光滑函数，在负半轴和零点为零。则
$$
\boxed{\quad
  \langle F(L)\xi,\Phi\eta\rangle
     =\langle\xi,(F(\operatorname{ad}_b)\Phi)\eta\rangle
                           +O(h^{1-\beta}).
       \quad}                                                       \tag{1}
$$
同样，$\langle\xi,\Phi F(L)\eta\rangle$ 的主项将 $\operatorname{ad}_b$ 换成 $-\operatorname{ad}_b$。常数依赖于带、$\chi,F$ 及两槽的图范数，与 $v,y$ 无关。特别地，若 $b$ 的出带减入带整个落在某紧区间 $D\subset(0,\infty)$，取 $F=1$ 于 $D$ 邻域，则主项就是完整磁点配对。同时可让 $F$ 支在 $D$ 的任意指定开邻域内。

这里的函数演算可先将 $F$ 乘一枚在 $[-B,B]$ 邻域为一的紧支光滑截断，$B$ 同时上盖两槽的 $b$。对 $\operatorname{ad}_b$ 用相位 $e^{itb}\Phi e^{-itb}$ 的 Fourier 积分。紧带上 $b$ 在点型的图域中是通常谱乘子，两个谱变量的差只在区间 $[-B,B]$ 中。比如可按两槽的谱窗作有限网格近似，每个固定相位在图上强收敛，常数一致。故取值只用该区间。这也解释了上段的主项。

## 双槽中遗留的窄窗因子

由磁点共轭与 $g(y)=1$ 精确有
$$
                F(\operatorname{ad}_L)\Phi
                          = F(\operatorname{ad}_b)\Phi.              \tag{2}
$$
对固定 $h$，$L$ 及 $e^{itL}$ 保点型图域，后者图上界至多随 $|t|$ 一次增长。将左乘 $L$、右乘 $L$ 分别记为 $s,t$，则在 $[0,B]^2$ 上
$$
             F(s)-F(s-t)=st\,G(s,t),\qquad
             G(s,t)=\int_0^1\!\!\int_0^1 F''(rs-ut)\,dr\,du .
                                                                    \tag{3}
$$
确实混合导数为 $F''(s-t)$，两轴上的差均为零。对 $G$ 作光滑紧支延拓，用二维 Fourier 分解。此处无需假设 $L$ 的指标谱投影保持点型域。为核对 (3) 的演算，先在 $[ -B,B]$ 用多项式逼近 $F$ 至任意固定高阶 $C^m$，并在左侧加上轴修正 $-F(0)+F(-t)$。多项式有精确恒等式，右边保留积分公式。在 $F$ 逼近时用稍大的区间和固定截断，Fourier 一次矩也随之收敛，故等式传到图上。这里对 $F(-t)$ 和 $F(s)$ 的单槽演算等于普通谱乘子，由图收敛及 Hilbert 空间中的相等可知。$F(-L)=0$。

对任一实 $q$ 与所取向量 $u$，
$$
 \|Le^{iqL}u\|+h\|K_*Le^{iqL}u\|
                            \le C_u(1+|q|)\sqrt h .                 \tag{4}
$$
说明怎样从 07 窄格上盖降到一次图域。由二重对易子给的非负二次式，
$$
           \|K_*e^{iqL}w\|
                 \le\|K_*w\|+|q|\,B\,\|g'\|_\infty\|w\|.
$$
故固定光滑乘子 $J$ 满足
$$
       \|K_*J(L)w\|\le C_J(\|K_*w\|+h^{-1}\|w\|).
$$
这里在有界带取紧支延拓作 Fourier 积分。对实 $J$ 取 $x=\|K_*J(L)u\|$，二重对易子及上式用在 $w=J(L)u$ 给
$$
 \begin{aligned}
   x^2&=\langle u,b^2 J'(L)^2 p(g'^2)u\rangle+
                          \Re\langle K_*u,K_*J(L)^2u\rangle\\
      &\le\langle u,b^2 J'(L)^2 p(g'^2)u\rangle+
                 C_J\|K_*u\|\,(x+h^{-1}\|J(L)u\|).
 \end{aligned}
$$
二次速度的链法则先用于多项式，再以带上光滑逼近和刚证的 Fourier 图估计取极限。取 $J(t)=t$，由 07 的 $Y$ 一次 Sobolev 估计有 $\|Lu\|\le C_u\sqrt h$ 及 $\langle u,p(g'^2)u\rangle\le C_u/h$。代入得 $x\le C_u/\sqrt h$。最后取 $w=Lu$ 用相位上盖即得 (4)。

因而 (3) 右侧里两槽各有 (4) 的上盖。照 07 逐格幂 (4) 的共同频带相加法，$K_*\le h^{-1}$ 合为一带，随后两槽按二幂带分。磁点在两带间的代价只付较大频率的 $\beta$ 次幂。得到 $C h^{1-\beta}$ 再乘两个 Fourier 变量各自的 $1+|q|$，积分可和。用 (2) 得 (1)。

## 任意正转移的占据下界

设 $F$ 紧支于有正下端 $c_0$ 的开区间 $U\subset(0,\infty)$。若在某一固定 $v$ 和有正长度的有界开窗 $I$ 上
$$
     \big|\langle\xi,(F(\operatorname{ad}_b)\Phi)\eta\rangle\big|
                                     \ge c>0 ,
$$
则对充分小的 $h$ 有
$$
\begin{aligned}
  \|\mathbf1_{\{b p(\chi((\,\cdot-y)/h))\in U\}}\xi\|^2
                      &\ge c' h^{2\beta} \qquad(y\in I),\\
  \|\mathbf1_{\{\exists y\in I:\ b p(\chi((\,\cdot-y)/h))\in U\}}\xi\|^2
                      &\ge c'' h^{2\beta-1}.                        \tag{5}
\end{aligned}
$$
若只在一个点有非零配对，由弱连续性也可另取这样的 $I,c$。证明中写 $m=\|\mathbf1_{\{L\in U\}}\xi\|$。在上节的 $x^2$ 上盖中取 $J=F$，用 $F,F'$ 的支撑和 $2rs\le r^2+s^2$，得到
$$
          \|F(L)\xi\|\le C m,\quad
          \|K_*F(L)\xi\|\le C(h^{-1}m+1).
$$
按 (4) 的同一分带法，另一槽 $\eta$ 的图范数固定，可得
$$
       |\langle F(L)\xi,\Phi\eta\rangle|
                           \le C h^{-\beta}(m+h).
$$
结合 (1) 且 $m$ 有界、$\beta<1$，即有第一式。又 $\int L\,dy=h b\int\chi$ 和 $U\subset[c_0,\infty)$ 给第二式。事件可由可数稠密中心判定。

可在两槽预先作有限个固定光滑外窗筛选。由上节的图估计仍属于一次图域。如果外窗的剖面在 $I$ 上取零值，磁点共轭还允许将该光滑乘子从一槽移至另一槽。式 (5) 读出的是指定转移在任意小的正宽度窗内有足够的权重。其幂指数为正，不能直接推出真实原子在 Hilbert 空间上有正权重。
