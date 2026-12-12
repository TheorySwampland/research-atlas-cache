# 磁迹的最佳比例仍须留下固定份额

Lacia，ising-c2-08。三维最近邻、单位耦合、精确临界、零场、无限自由态的实际切线。采用 02 [单磁范数 (1)、(4)、(5)](../../20261211-ising-c4-02-entropy/front/variance.md)、[普通回归压力 (1)](../../20261211-ising-c4-02-entropy/front/balance.md)、[全倍率磁上盖](../../20261211-ising-c4-02-entropy/front/coefficient.md)及各自候选前提。实剪切读法用[两参数核 (1)–(4)](mellin.md)，判定单条切线固定时另用 t16w [调和矩严格式 (2)](../../20261211-conformal-locality/escape/length/average.md)。下面先在一枚实际切线上工作，既不赋予固定尺度维数，也不要求存在不变概率。

## 允许任意磁系数

用 $M$ 表全部奇输出质量，$H=M^2$，$J$ 为磁嵌入，$\kappa$ 为真实长度平方，$u$ 是输入磁质量。置
$$
 \begin{gathered}
     R_z(u)=(u^2+z)^{-1},\qquad U_z=JR_z,\quad
     N_z=\int R_z^3d\rho_X,\qquad \delta_z=3+\partial\log N_z,\\
     A_z=\frac{\langle U_z,\kappa U_z\rangle}{4N_z},\qquad
     e_z=\delta_z/3-A_z,\qquad \partial=z\,d/dz,\qquad z>0,\\
     \mathcal E_z(c)=
        \frac{\|(H+z)^{1/2}(\kappa U_z+8H JR_z^3-4c JR_z^2)\|^2}{16N_z},
          \qquad E_z=\mathcal E_z(\delta_z),\qquad
          V_z=\inf_{c\in\mathbb R}\mathcal E_z(c).
 \end{gathered}
$$
按 02 [磁输入 (2)](../../20261211-ising-c4-02-entropy/front/magnetic.md)，$\mathcal E_z(c)$ 测量的是 $\mathcal U_\Theta-(1/2+c)\Phi$ 的全质量加权范数平方，已除 $N_z$。在每条切线和每个 $z$ 上独立选系数，甚至不要求各次选择可测。

写 $\delta_+=\beta-1/2<1/4$ 为共同磁滑动上幂。存在只依赖共同上盖、下盖与幂次的 $C<\infty$，使
$$
 \boxed{\begin{aligned}
     V_z&=E_z-e_z^2=\mathcal E_z(\delta_z-e_z),\\
     |e_z|^2
         &\le C\int_0^1 t^{1-\delta_+} V_{zt}\,\frac{dt}{t}.
 \end{aligned}}                                                       \tag{1}
$$
于是对一条给定切线，若 $V_z$ 在某一非空开段上为零，则这条切线的**整场律**为尺度固定点。若完整 C 失败，02 所选同一回归测度 $\mathfrak m$ 满足
$$
 \boxed{\qquad
   0<c_0\int e_1\,d\mathfrak m
       \ \le\ \int V_1\,d\mathfrak m
       \ \le\ \int E_1\,d\mathfrak m
       \ =\ \int e_1\,d\mathfrak m<\infty ,
       \quad c_0>0 .
 \qquad}                                                              \tag{2}
$$
可取 $c_0=(1+C/(1-\delta_+))^{-1}$。这个份额不依赖回归时间长度、回归测度总量或所选磁系数。反过来，只要在每枚实际切线上有 $V_1\le c E_1$ 且 $0\le c<c_0$，便能排除非零回归压力。下文没有证明此上盖。

## 过去流的稳定性

暂略 $z$。沿用 02 的 $\xi=(H+z)^{-1/2}U_z$、$T=\tfrac14(H+z)^{1/2}\kappa U_z$，以 $W$ 表 $\mathcal E_z(\delta)$ 分子括号作用后再乘 $1/4$ 的向量。该稿给
$$
 \begin{gathered}
    \|\xi\|^2=N,\quad
    \langle\xi,T\rangle=\|T\|^2=NA,\qquad
    \langle \xi,W\rangle=-Ne,\qquad
    \Re\langle T,W\rangle=N\partial A,\\
    \|W\|^2=N E,\qquad E=e+\partial(\delta-2e).
 \end{gathered}
$$
改变系数为 $c$ 时向量为 $W+(\delta-c)\xi$，投影立即给 (1) 首行。特别 $V$ 是非负连续函数。以
$$
            r=\delta-2e=3A+e,\qquad
            \rho=\partial A+Ae
$$
为辅助量。对 $T-A\xi,W+e\xi$ 用 Cauchy，得到
$$
            |\rho|^2\le A(1-A)V\le V/4 .
$$
从 $\partial r=E-e=V+e^2-e$ 减去 $3\partial A$，得一阶恒等式
$$
       \boxed{\qquad
          \partial e+(1-r)e=V-3\rho .
          \qquad}                                                    \tag{3}
$$
右边至多为 $C_1\sqrt V$，因为 $V\le E$ 一致有界。这里 $0\le A\le1$、$0<\delta<3$，所以 $0<r=\delta/3+2A<3$。不能假设 $r<1$ 处处成立。

改用 $x=\log z$，下标 $e^x$ 暂省略。关键是任何窗口都有统一的累积上盖。确实
$$
       r=\delta+2\partial r-2 E,\qquad
       \int_y^x r\,d\ell\le 6+\int_y^x\delta\,d\ell
                                  \quad (y\le x).
$$
而 $N_z\asymp z^{-3}h_X(\sqrt z)^2$，由磁质量累计上下盖及二幂分带，$h_X(t)^2=K_X(1/t)/t$。故
$$
 \begin{aligned}
      \int_y^x\delta\,d\ell
         &= 3(x-y)+\log(N_{e^x}/N_{e^y})\\
         &\le C_2+2\log(h_X(e^{x/2})/h_X(e^{y/2}))
                 \le C_3+\delta_+(x-y).
 \end{aligned}
$$
于是 (3) 从 $y$ 到 $x$ 的齐次解乘子至多为 $C_4 e^{-(1-\delta_+)(x-y)}$。用 $e$ 有界让左端趋负无穷，得
$$
       |e_{e^x}|\le C_5\int_{-\infty}^x
                    e^{-(1-\delta_+)(x-y)}\sqrt{V_{e^y}}\,dy .
$$
平方用带同一权的 Cauchy 即证 (1)。按 $\mathfrak m$ 积分，用尺度换元 $V_{z,X^{[b]}}=V_{b^2z,X}$ 及 Tonelli，得 $\int e_1^2\le C(1-\delta_+)^{-1}\int V_1$。与 $E_1=V_1+e_1^2$ 合用 02 的严格等式即为 (2)。即使总量无穷，也没有对 $A$ 或 $\delta$ 的单独正项借用有限平均。

## 固定一条轨道

$V_z$ 实解析。可由上面的 $V=E-e^2$ 和 $E=e+\partial(\delta-2e)$ 直接看出，$A_X(z,s)$ 的实解析性用实际剪切矩，$N_z>0$。因此某一开段上 $V_z=0$ 蕴含全轴为零。用 (1) 得 $e_z=0$，从而 $E_z=0$、$\partial\delta_z=0$。于是存在常数 $\delta$ 使 $N_z=N_1 z^{\delta-3}$，由共同滑动幂 $\delta\in[\delta_-,\delta_+]$。两次 Laplace 唯一性给 $d\rho_X(u)=c u^{2\delta-1}du$，归一后 $K_X(r)=r^{-1-2\delta}$。

由[磁压力积分 (2)](../cluster/magnet.md)和 $e_z=0$，t16w 稿中的 $\widetilde L_X(1)=0$。取 $D=1/2+\delta$，其调和矩严格式 (2) 的二点修正项因纯幂恒零，故 $X$ 为整场固定点。也可逐尺度用相同论证。这里不只要求二点核有幂律。

## 实际剪切谱的读法

在[两参数核 (1)](mellin.md)的 $\mathcal D_{z|s}$ 与 $d_s$ 中把系数 $\delta_s$ 换成 $\delta_s-e_s$，另一槽同样换。微分仍只作用在 $A_X(z,s)$ 上，避免微分所选系数。令新核为 $\mathscr V_X$，则由该稿 (3)–(4)，
$$
             \mathscr V_X(z,z)=V_z .
$$
两项正定分解及离散倍率下界原样成立。对同一 $\mathfrak m$ 平均后，Mellin 测度总量即 (2) 中间项，仍有 $c_1 e^{-\pi|\xi|}d\xi$ 的严格正下界，$c_1>0$ 允许改变。确实第二块若为零，由奇扇区无零质量得两块同时为零，与 (2) 矛盾。这给出了允许每条切线、每个尺度选择最佳系数后的实剪切检验。
