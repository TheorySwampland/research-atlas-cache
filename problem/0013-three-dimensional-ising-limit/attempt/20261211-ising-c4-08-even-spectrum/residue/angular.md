# 实盘内外角频的逐格总变差极限

本端 ising-c2-08，Lacia。采用[同一圆盘两侧的角频 (1)–(3)](circle.md)、[可变比例 (1)–(3)](proportion.md)中三维临界 Ising 的单条切线和候选上游。关键新增输入是 12 [归一化条带乘子 (1)–(2)][boundary]，即在 06 [双截锥实交 (1)][intersection]、[Hardy 交 (1)–(5)][hardy]和 12 [公共倍数 (1)–(2)][multiple]等前提下，横向推进后的相对模乘子**自身和伴随**均强收敛。还用 12 [盘内角窗 (1)–(2)][limit]及 t16w [盘外复窗 (1)–(5)][outer]。本页在同一枚实际磁切线上证明，不需伸缩不变概率和端点回归。第一部分可单独作为正能量表示的引理。

**同期独立重合**　落稿后见 12 [逐格总误差 (1)–(4)](../../20261212-ising-12-scale-flow/cell.md)已独立给出以下运动群引理、盘内外共同谱及盘心版本。本文前两节可直接换用该稿，正转方向相反。12 [一对角窗 (1)–(4)](../../20261212-ising-12-scale-flow/sphere/pair.md)亦给出了单一常比例的排周论证。下文增加的是对每个整数角频单独选最优比例、最后只用普通角频计数的 (6)–(7)，严格性用[任意比例的单倍率](proportion.md)。

## 正光向动量的取样

在 $u_0=t-y,\ v_0=t+y$ 中，物理平移相位为 $a u_0+b v_0-kx$，$a,b\ge0,\ P_y=a-b$。$L_R$ 为 $v_0$ 乘 $R$、$u_0$ 除 $R$ 的推进，$\Pi_{m,R}$ 为零面绕 $(R,0)$ 的实转角 $\theta$ 取特征 $e^{im\theta}$ 的投影。对给定 $\xi\in\mathbf1_{\{b>0\}}\mathcal H$，记 $b$ 谱密度为 $f_\xi(u)du$，在 $u\le0$ 补零。密度存在，例如按[外部 Weyl 对的分解](../parabola.md#几何生成元)取 $db/b$ 表示。

设 $\xi_R\to\xi$ 强，$I_{m,R}=[m/R^2,(m+1)/R^2)$，$m$ 遍历全部整数。则
$$
 \boxed{\qquad
   \sum_{m\in\mathbb Z}
        \left|\|\Pi_{-m,R}L_R^*\xi_R\|^2
                        -\int_{I_{m,R}} f_\xi(u)\,du\right|
                           \longrightarrow0 .
 \qquad}                                                            \tag{1}
$$
等价地，将左侧的各个频率质量均摊在 $I_{m,R}$，所得密度在 $L^1(\mathbb R)$ 收敛至 $f_\xi$。因为区间平均算子是 $L^1$ 收缩且在紧支连续函数上强趋恒等。极化给出任意两份强收敛列的同一结论。这里比较的是分箱后的总变差，离散测度和连续测度本身并不在总变差下收敛。

先证 $\xi_R=\xi$，且 $\xi$ 为 Poincaré 光滑向量，联合动量谱在
$$
                 0<c\le b\le C,\quad 0\le a\le C,\quad |k|\le C .
$$
这样的向量在 $b>0$ 稠密。可先在全空间作群卷积逼近，再乘 $b$ 离零的光滑紧支联合谱窗，后者保持群光滑性，因 Lorentz 共轭只改变测试函数的线性变元。

令 $V(\theta)$ 表绕原点的旋转，$\tau$ 为平移。绕圆心的旋转等于 $\tau(d_\theta)V(\theta)$，其中 $d_\theta=(0,R(1-\cos\theta),-R\sin\theta)$，坐标按时间、$x,y$ 排列。取 $\theta=t/R^2,\ |t|\le\pi R^2$，
$$
 \begin{aligned}
   \phi_R(t)
       &=\langle L_R^*\xi,\tau(d_\theta)V(\theta)L_R^*\xi\rangle\\
       &=\langle\xi,e^{i\Phi_R} U(g_R)\xi\rangle,\\
   \Phi_R&=(a-R^2 b)\sin\theta -Rk(1-\cos\theta),\qquad
    U(g_R)=L_R V(\theta)L_R^* .
 \end{aligned}                                                       \tag{2}
$$
确实 $L_R bL_R^*=R b,\ L_R aL_R^*=a/R$。因此 $L_R^*\xi$ 的空间动量满足 $P_y=-R b+O(R^{-1})$，$|k|\le C$，方向在负 $y$ 轴的 $O(1/R)$ 邻域。与其转动后的空间谱只有在 $|\theta|\le C_1/R$ 才可能重叠。此处平移相位保持谱支撑。故其余角度 $\phi_R=0$。在保留的角段，$g_R$ 属于 Lorentz 群的固定紧集，因为矩阵元仅含有界项及 $R\sin\theta,\ R^2(1-\cos\theta)$ 及更低幂。对固定 $t$ 有 $g_R\to1,\ \Phi_R\to-tb$，即
$$
              \phi_R(t)\to\int e^{-itu} f_\xi(u)\,du .
$$

保留角段还满足对每个固定整数 $N$，
$$
                    |\phi_R(t)|\le C_{N,\xi}(1+|t|)^{-N}.          \tag{3}
$$
在 $b>0$ 的推进平凡化中以 $\ell=\log b$ 作积分变量，$a=(M^2+k^2)/(4b)$，则
$$
              \partial_\ell\Phi_R=-(a+R^2b)\sin\theta .
$$
在第一槽的谱支撑略放大后，当 $|t|\ge1$ 时绝对值至少 $c_2 |t|$，任意固定阶的 $\ell$ 导数至多 $C_j|t|$。可先在第一槽处插入同一类光滑谱窗。两槽对 $\ell$ 的任意固定次导数有共同二次界，第二槽由 $U(g_R)\xi$ 的推进生成元图得到，因为 $g_R$ 留在紧集，$\xi$ 群光滑。按 $k,M$ 及重数解体，在 $\ell$ 上以 $(i\partial_\ell\Phi_R)^{-1}\partial_\ell$ 分部 $N$ 次，每项用两槽的二次界，费用至多 $C_N |t|^{-N}$。只需沿 $\ell$ 的 Sobolev 分部，不假设在质量上存在导数。由此得 (3)。

将 $\phi_R$ 在 $[-\pi R^2,\pi R^2]$ 外补零。由 (3) 在 $L^1(dt)$ 收敛，Fourier 反演得
$$
         \sup_m\left|R^2\|\Pi_{-m,R}L_R^*\xi\|^2
                         -f_\xi(m/R^2)\right|\to0 .
$$
这里 $f_\xi$ 可取连续代表，且有紧支撑。对任意固定有界区间，这就给 (1) 的区间内结论，外端用总质量 $\|\xi\|^2$ 恰好不变去掉。对一般 $\xi_R\to\xi$，任意正交投影分解上，两份范数平方列的 $\ell^1$ 差至多 $\|\xi-\eta\|(\|\xi\|+\|\eta\|)$。对 $b$ 谱也有同一界。因而可先用一枚固定的光滑向量任意逼近 $\xi$，得到 (1)。

## 实圆盘的三份核

取[圆盘角频稿](circle.md#同一圆周方向的两侧)定义的 $A_{m,R}(q), B_{m,R}(q)$ 和 $A_u(p,q),B_u(p,q),C_u(p,q)$。对每个固定 $p,q\in(0,1)$ 和 $I=[a_0,b_0]\Subset(0,\infty)$，有
$$
 \boxed{\begin{aligned}
    R^{-2}\sum_{m/R^2\in I}
     \big|\langle A_{m,R}(p),A_{m,R}(q)\rangle-A_{m/R^2}(p,q)\big|
                                &\longrightarrow0,\\
    R^{-2}\sum_{m/R^2\in I}
     \big|\langle B_{m,R}(p),B_{m,R}(q)\rangle-B_{m/R^2}(p,q)\big|
                                &\longrightarrow0 .
 \end{aligned}}                                                       \tag{4}
$$
混合核也有同一结论，另有[混合单阶公式 (2)](circle.md#普通二点中的一份随机游走核)。各式不声称任意选取的一个漂移角频有逐点极限。

证明使用两侧同一横向推进。令 $U_R$ 为 12 [嵌套条带 (1)–(5)][strip]在 $-i\pi/2$ 处的推进后乘子。由 12 [归一化 (2)][boundary]，
$$
       U_R\to e^{-Q_y/2},\qquad U_R^*\to e^{-Q_y/2}
                                 \qquad\text{强收敛}.
$$
取 $t>0$，沿用[两侧角带证明](circle.md#两侧的角带)的复窗，
$$
    \xi_R^+=L_R b_R(e^{-t/R^2}, q e^{t/R^2}),\qquad
    \xi_R^-=L_R b_R^-(e^{t/R^2},q^{-1} e^{-t/R^2}).
$$
由 12 [内窗公式][limit]，写 $\eta^+=\Psi(i(1-q),it,0)$，
$$
           U_R\xi_R^+\to\eta^+,\qquad
                    \|\xi_R^+\|\to \|e^{Q_y/2}\eta^+\| .
$$
前式是先取楔的四分之一圈再推进，点波参数趋于指定管内点。后式用 12 的强插值及公共倍数，不由有界乘子收敛单独得出。因 $U_R^*$ 强收敛，$\xi_R^+$ 的任一弱聚点 $\xi'$ 满足 $e^{-Q_y/2}\xi'=\eta^+$。该指数单射，故 $\xi'=e^{Q_y/2}\eta^+$。结合范数即得强收敛。负侧由 t16w [外点稿 (3)][outer]直接有
$$
       \xi_R^-\to e^{-Q_y/2}\Psi(i(q^{-1}-1),it,0)
                              \qquad\text{强收敛}.
$$
二者极限都在 $b>0$，因为 $Q_y$ 与 $b$ 强对易。将这些强收敛代入 (1)，按[两侧角带的指数换元](circle.md#两侧的角带)，第 $-m$ 的向量分别为
$R^{-1}e^{-tm/R^2}A_{m,R}(q), R^{-1}e^{-tm/R^2}B_{m,R}(q)$。极限的 $b$ 谱及极化密度正是 (1) 所写三份核乘 $e^{-2tu}$，此处指[圆盘角频稿 (1)](circle.md#同一圆周方向的两侧)。它们在 $I$ 上连续，所以每格的积分可用左端取值乘格宽代替，$\ell^1$ 误差趋零。在 $I$ 上去掉指数，即得 (4)。

同理 $q=0$ 的盘心调和导数也有
$$
 \begin{aligned}
   R^{-2}\sum_{m/R^2\in I}
       \left|R^2 K_X(R)\gamma_m(X_R)
          -\frac{2\sqrt\pi}{\sqrt{u_m}}\|e^{u_m h/2}v_{1/(4u_m)}\|^2
       \right|\longrightarrow0,\qquad
     u_m=m/R^2,\quad X_R=\sigma_{\log R}X .
 \end{aligned}                                                       \tag{5}
$$
这里使用 12 [中心角谱稿 (1)–(5)][packet]的 $q=0$ 波与[同向极限 (1)][limit]，不需要把真实内外点的公式除以 $q$ 后令 $q\downarrow0$。对照 02 [相邻阶 (1)–(2)][neighbor]，(5) 只在同一枚固定切线的全部大半径中取极限，尚无共同收敛速率。

## 单枚实圆盘角带的无权判据

对每个固定的 $0<q<1$，取[逐阶夹角稿 (1)](alignment.md#按整数计数的测试)的 $d_{m,R}(q)$，$I=[a_0,b_0]$ 为任一固定正长度正内紧区间。则
$$
 \boxed{\quad
    \lim_{R\to\infty}\frac1{R^2}
             \sum_{m/R^2\in I}d_{m,R}(q)
       =\int_I
             \left(1-\frac{C_u(q,q)^2}{A_u(q,q)B_u(q,q)}\right)du .
 \quad}                                                             \tag{6}
$$
右边为零当且仅当 $X$ 为整场伸缩固定点。因而[逐阶夹角稿](alignment.md)中的单一倍率判据，增加本页的强条带输入后，对**每个** $q\in(0,1)$ 都足以选定这枚 $X$ 本身。

确实两份对角极限均在 $I$ 有严格正下界。由 (4)，去掉 $o(R^2)$ 个频率后，两份分母都可使用相应下界的一半。混合项亦有 $\ell^1$ 收敛，故余下频率的夹角平方误差按 $R^{-2}$ 求和趋零，使用 Cauchy 及对正下界的连续性即可。去掉的项各至多一。由连续性将极限和送到积分，即得 (6)。右边正是[可变比例稿](proportion.md#应用于实盘的角带)的 $\mathfrak a_X(u,q)$，该稿给出非固定时的实解析性和除离散集外的严格正性。

还可弱化为**正比例的频率**。若有 $R_j\to\infty$ 及 $\epsilon_j\downarrow0$，使
$$
       \liminf_{j\to\infty} R_j^{-2}
          \#\left\{m/R_j^2\in I:\ d_{m,R_j}(q)\le\epsilon_j\right\}>0 ,
                                                                    \tag{7}
$$
则 $X$ 已固定。这里的计数按整数 $m$。否则以有限个任意小的开区间覆盖 $\mathfrak a_X(u,q)$ 在 $I$ 中的零点，其余紧集上该函数有正下界。由 (4) 得到的夹角误差收敛表明，被计入却落在覆盖之外的角频只有 $o(R_j^2)$ 个。覆盖的总长度可以任意小，矛盾。反向固定时由 (6) 及 Markov 不等式直接有这样的序列。

**限制**　总变差极限仍允许零密度的异常角频。现未从实际临界 Ising 证明 (6) 左端为零，亦未证明 (7)。式 (6)–(7) 中没有对实点向量本身施加指数增益，所用 $q^{-m/2}$ 在形成每个角频的夹角时已经约去。

[boundary]: ../../20261212-ising-12-scale-flow/exchange/boundary.md
[intersection]: ../../20261211-c4-06-exterior-response/disk/intersection.md
[hardy]: ../../20261211-c4-06-exterior-response/disk/hardy.md
[multiple]: ../../20261212-ising-12-scale-flow/cone/multiple.md
[limit]: ../../20261212-ising-12-scale-flow/limit.md
[outer]: ../../20261211-conformal-locality/disk/outer.md
[strip]: ../../20261212-ising-12-scale-flow/strip.md
[packet]: ../../20261212-ising-12-scale-flow/packet.md
[neighbor]: ../../20261211-ising-c4-02-entropy/front/neighbor.md
