# 窄角波受一枚光线荷作用的精确范数

本页使用 c4-02 [有限轨道上的光线荷 (1)–(2)][ward]、[单纤维饱和式 (1)][sat]，以及[完整非真空无零壳](energy.md)和[角窗坐标](fock.md)。逐条切线的输入按候选使用。固定源 $X$、目标 $Y_\delta=\sigma_{\log\delta}X$，用 $W_\delta$ 把动量沿第一空间轴改成 $(s,\delta^2 b,\delta k)$。取
$$
    d=(1,1,0)/\sqrt2,\qquad n_0=(1,-1,0)/\sqrt2,\qquad d\cdot n_0=1 .
$$
源波 $\psi$ 以 $s=p\cdot n_0,k$ 及内部空间 $\mathcal K_X$ 的变量写成，支撑在 $s$ 的正紧带、$k,M$ 的有界带。为用不同方向的荷，先取在该类支撑内对空间旋转可微的波。它们稠密，按有界谱片略微放大再用旋转卷积即可。写 $\psi_\delta=W_\delta\psi$。

$n=(1,\omega)/\sqrt2$ 在固定闭角弧 $I$ 中变化，$\lambda=n\cdot d\ge c>0$。按轴 $n$ 写 $b_n=p\cdot n$、$a_n=p\cdot\bar n$、$k_n$ 为横动量，轴标架均沿空间旋转保向选取，使 $n_0$ 时横动量即 $k$。记 $c_n=k_n(d)/\lambda$，于是入射中心线为 $k_n=c_n b_n$。令
$$
   D_n=k_n-c_n b_n,\qquad
   A_n=a_n-c_n k_n+c_n^2 b_n/2
         =(M^2+D_n^2)/(2b_n).
$$
在 $\psi_\delta$ 的支撑上，$b_n$ 在共同正紧带、$|D_n|\le C\delta$、$0\le A_n\le C\delta^2$。$A_n$ 为沿入射方向的零动量生成元乘正因子。

## 一次密度与法向能量

对 $f\in\mathcal S(\mathbb R)$ 记
$$
        L_{\delta,n}(f)=\delta^{-1/2}H_{n,f}\psi_\delta .
$$
$H_{n,f}$ 为过原点的完整光线荷，写成 $b_n\int f(Y+x)\rho(dx)$，$Y=i\partial_{k_n}$，$\rho=\rho_\omega$ 为内部交换谱上的概率。对任意有界可积 $h$ 以及实 Schwartz 窗 $f$，
$$
 \begin{split}
   |\langle\psi_\delta,H_{n,h}\psi_\delta\rangle|
                    &\le C\delta\|h\|_1\|\psi\|^2,\\
       \|L_{\delta,n}(f)\|^2 &\le C\|f\|_2^2\|\psi\|^2,\\
   \|\sqrt{A_n} L_{\delta,n}(f)\|^2
        &\le C\big(\|f'\|_2^2+
                      \delta^2\|f\|_2^2\big)\|\psi\|^2 .            \tag{1}
 \end{split}
$$
第一式中在实非负 $h$ 仍成立，第二式亦允许复 $f$。在 $b_n$ 固定后，横动量的**整份内部向量**均支在宽 $C\delta$ 的同一区间，故投到内部交换谱表示后，逐个重数纤维在 $Y$ 上的平方上确界至多 $C\delta$ 乘其横向二次范数平方。对 $Y$ 积分时 $\int dY\int |h(Y+x)|\,\rho(dx)=\|h\|_1$，得首式。第二式用 $H_{n,f}^*H_{n,f}\le b_n H_{n,|f|^2}$。最后一式用[饱和式][sat]，
$$
   \|\sqrt{A_n} H_{n,f}\psi_\delta\|^2
      =\Re\langle H_{n,f}\psi_\delta,H_{n,f} A_n\psi_\delta\rangle
                        +\tfrac12\langle\psi_\delta,H_{n,(f')^2}\psi_\delta\rangle .
$$
线性横动量项的双交换子为零，$b_n$ 与剖面交换。$A_n\psi_\delta$ 有相同谱支撑及额外 $\delta^2$ 范数因子，即得。常数仅依赖入射紧带与方向范围，允许用此公式将源扩到同一紧带的任意二次波。

## 单点重复读数

在源的 $n_0$ 表示中取 $Y$ 的酉 Fourier 变换，以 $d\sigma(\omega)$ 表内部共同谱的控制测度，重数保留在 $\psi$ 的值域中。对 $\rho_\omega$ 的每个原子 $x$，写 $w_x=\rho_\omega(\{x\})$。有
$$
 \boxed{\quad
   \lim_{\delta\downarrow0}\|L_{\delta,n}(g)\|^2
      =\lambda^2\|g\|_2^2
          \int\frac{ds}{2s}\,d\sigma(\omega)\,
               s^2\sum_x w_x^2\|\psi(s,-x,\omega)\|^2 .
         \quad}                                                     \tag{2}
$$
取实 $f$ 为光滑紧支、$f(0)=1$，$f_R(y)=f(y/R)$，$R\ge1$。对另一枚同类源 $\psi'$，有
$$
 \begin{split}
  &\lim_{R\to\infty}\lim_{\delta\downarrow0}
    \left\|L_{\delta,n}(g)-
       \lambda^{-1}\delta^{-1/2}H_{n,g}H_{n,f_R}W_\delta\psi'\right\|^2 \\
   &\qquad=\lambda^2\|g\|_2^2
      \int\frac{ds}{2s}\,d\sigma(\omega)\,
        s^2\sum_x w_x^2
           \|\psi(s,-x,\omega)-s w_x\psi'(s,-x,\omega)\|^2.         \tag{3}
 \end{split}
$$
两式均可对角弧积分。这里是先按方向求向量范数，再积平方，不是角平均向量的范数。

证明用[光线换元][ward]。逆推进把 $n$ 送到 $(\lambda_\delta/\delta)n_\delta$，其中 $\lambda_\delta=\lambda+O(\delta^2)$，$n_\delta$ 与 $n_0$ 夹角 $O(\delta)$。从 $\Lambda_\delta^{-1} n$ 的两个纵轴分量直接得到。几何上横轴除了一次空间旋转外仅增加一份光线方向的位移，完整光线积分不变。故
$$
      W_\delta^* H_{n,g} W_\delta
        =\lambda_\delta\, R_{\theta_\delta}
                    H_{n_0,g(\cdot/\delta)}R_{-\theta_\delta},
             \qquad |\theta_\delta|\le C\delta .
$$
右端 $R$ 表源端空间旋转。换元既可由模荷几何定义，也可用有限轨道光面变换。去掉共同外旋转后，对源的内旋转可用其能量图内 $O(\delta)$ 的误差去掉，因每枚剖面算子在 $s$ 带内由 $s\|g\|_\infty$ 支配，乘 $\delta^{-1/2}$ 仍足够。旋转误差的能量界用支撑有界和旋转保能量。这一步没有忽略输出的外旋转对不同角之间内积的影响。

于是 (2) 和 (3) 只用标量位置积分。在 (2) 先展开平方，给两个位置 $x,x'$。固定它们时
$$
   \delta^{-1}\int g((Y+x)/\delta)\overline{g((Y+x')/\delta)}
                           \|\psi(s,Y,\omega)\|^2\,dY
   \longrightarrow \mathbf1_{\{x=x'\}}\|g\|_2^2
                              \|\psi(s,-x,\omega)\|^2.
$$
$Y$ 连续性和平方上确界由源横频有界得到，右侧不需要对整体场取点值。将 $x,x'$ 按同一份 $\rho$ 独立积分即得。对 (3)，额外的每个 $f_R$ 配一个独立位置 $z$。取 $Y=-x+\delta y$，$f_R((Y+z)/\delta)$ 只在 $z=x$ 时留下 $f(y/R)$，故按 $\rho$ 再多乘 $w_x$。最后送 $R\to\infty$。全部支配收敛用 $g$ 的二次范数和 $f$ 的上确界，及源的逐重数 $Y$ 平方上确界可积性。

## 去掉一份缓变荷

给定 $\psi$ 和任意精度，可以选 $\psi'$ 使 (3) 的右端任意小，$s$ 仍限同一离零紧带，横频、质量及平滑常数允许随精度放大。具体在迹测度 $d\sigma(\omega)\rho_\omega(dx)$ 的原子部分上先限 $w_x\ge\epsilon$，其余处零。目标迹取 $\psi(s,-x,\omega)/(s w_x)$。它二次可积。有限个固定光滑 $Y$ 窗乘内部向量、$s$ 窗的有限和在此测度中稠密，先按紧段和有界位置柱函数逼近即可。若把 $Y$ 窗的 Fourier 换成光滑紧支，按一致范数逼近，仍控制迹误差。再把有限个内部向量按质量带和静止旋转权截断，在内部 Hilbert 范数逼近，误差由固定 $Y$ 窗的上确界控制。最后在离开 $s=0$ 的紧带内按光滑动量窗和有限自旋给空间旋转微分，必要时稍扩大 $s$ 带。这些向量均为上面的容许源。先送迹逼近误差到零，再送 $\epsilon\downarrow0$，用 $\sum_xw_x^2\le1$ 得结论。

[ward]: ../../20261211-ising-c4-02-entropy/balance/ward.md
[sat]: ../../20261211-ising-c4-02-entropy/review/local.md
