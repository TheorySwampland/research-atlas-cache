# 固定个整数热时与五点差分的原格判据

Lacia，`ising-02`。使用[固定实能量窗 (1)–(9)](fixed.md)、03 [平行整数格面 (1)–(3)](../../20261211-ising-c4-03-even-channel/support/lattice.md)、t16w [二点的任意阶格点差分 (1)](../../20261211-conformal-locality/fold/difference.md)及各自候选前提。模型固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态。本页把探针换成真实格点上有限枚自旋的确定线性组合。下文仍有对未来锥代数的测试表和该表的 Bernstein 逼近，未宣称全部检验都只需有限枚自旋。

## 原格判据

沿用 03 整数面稿的 $R\in\mathbb N$、$g_R^2=G(Re_0)$、整数格面字母 $T,B_h$、有限表 $\mathcal A$、替换表 $A_N$ 和线性期望 $[\cdot]_R$。$T$ 表把后续各字母往法向移动 $R$ 格。添一枚自伴字母
$$
     D_R=\frac{R^2}{g_R}\sum_{i=1}^2
             (2\sigma_0-\sigma_{e_i}-\sigma_{-e_i}),
$$
所在格面由前面已累计的 $T$ 个数给出，$e_1,e_2$ 是格面内两坐标轴。给定正整数 $n$，置
$$
   V_{n,R}=(T-T^2)^n D_R=
            \sum_{j=0}^n(-1)^j{n\choose j}T^{n+j}D_R .
$$
此探针只使用 $n+1$ 个平行整数格面上各五个格点，$n$ 固定后不随 $N,R$ 增加。定义
$$
 \begin{aligned}
   C_n^* =\sup_{\mathcal A}\lim_{N\to\infty}\limsup_{R\to\infty}
   \Big(&4\Re[V_{n,R}^* A_N]_R
          -2[A_N^*A_N]_R-2[A_N A_N^*]_R\\
        &-[V_{n,R}^*V_{n,R}]_R\Big).
 \end{aligned}                                                      \tag{1}
$$
则有固定的 $n_0$，对任一固定的 $n\ge n_0$，
$$
             \boxed{\qquad C_n^*\le0\quad\Longrightarrow\quad
                               \text{完整 C}.\qquad}               \tag{2}
$$
这里不要求 $n\to\infty$。上确界仍在两重极限外。尚未从原格不等式证明 $C_n^*\le0$。

## 连续切线的热多项式

令 $\lambda=\log2$，$\epsilon=n^{-1/2}$，取
$$
      a_n(E)=\epsilon^{-1}\big[4(e^{-\lambda E}-e^{-2\lambda E})\big]^n,
               \qquad v_{X,n}=a_n(E)|\mathbf P|^2 .
$$
它以能量一为峰。我们证明[固定实窗 (1)](fixed.md#结论)中的 $v_{X,\epsilon}$ 可以换成 $v_{X,n}$，只须 $n$ 充分大。该证明中的 $a_\epsilon$ 全部改为 $a_n$。下列三个估计处理非紧的尾。

**集中及下半平面。** 记 $b(E)=4(e^{-\lambda E}-e^{-2\lambda E})=1-(1-2e^{-\lambda E})^2$。有
$$
        b(e^x)\le\exp[-c\min(x^2,|x|)],\qquad
        a_n(e^x)e^{A|x|}\le C_A\epsilon^{-1}e^{-c'|x|/\epsilon}
                                                                  \tag{3}
$$
对任意固定 $A$，$n$ 充分大时成立。用 $x=0$ 的严格二次极大和两尾的指数上盖即可。将 $E=1+\epsilon u$，把下式在 $E\le0$ 补零，则
$$
        \epsilon a_n(1+\epsilon u)
           \frac{O_X(1+\epsilon u)}{O_X(1)}
                     \longrightarrow e^{-\lambda^2 u^2}            \tag{4}
$$
于带权 $(1+|u|)^3$ 的函数及一阶导数上确界中，对切线一致。$O_X$ 用[固定窗稿的全磁外函数](fixed.md#投影正差)。在 $1/2\le E\le2$，$b(E)^n$ 和 $u$ 导数受 $C(1+|u|)e^{-c u^2}$ 支配，用 Taylor 和 $O_X$ 的一致对数导数上盖得 (4)。在 $E\le1/2$，$b$ 的最大值严格小于一，在零附近为 $O(E)$，对 $E$ 求导至多付 $C n/E$。外函数比值及一次导数至多有固定逆幂增长，留下 $b$ 的固定次幂即可支付。另一端 $b(E)^n\le (3/4)^n e^{-c n(E-2)}$ 于 $E\ge2$，支付其余因子。

Gaussian 的下半平面 Cauchy 积分在闭半平面无零，内点及实边界均看虚部，且无穷远首项为非零常数除以变量。确实 $z\int f(u)du/(u-z)=\int u f(u)du/(u-z)-\int f$，对 Gaussian 的第一项一致趋零，可在 $\Re z$ 邻域先扣常数，再用尾部迅降。对带权 $C^1$ 误差作相同估计，Cauchy 积分至多为该范数乘 $C/(1+|z|)$。因此 (4) 给出[固定窗稿 (3)](fixed.md#一份-Cauchy-变换的下盖)的原下盖，继而该稿 (2)、(4)–(7) 全部成立。

**稍大区间。** 对任意 $L\ge\epsilon$，同一 $p_*,D$ 满足
$$
 \begin{aligned}
   \sup_{|x|\le L}|l(x)-l(0)-p_*x|
                  &\le C e^{C L} L^{3/2}\sqrt D,\\
   \|\phi'\|_{L^2(-L,L)}&\le C e^{C L}\sqrt{L D},\qquad
   \operatorname{osc}_{[-L,L]}\phi\le C e^{C L}L\sqrt D .
 \end{aligned}                                                      \tag{5}
$$
确实该稿 (5) 首行给 $\|p-p_*\|_{L^2(-2L,2L)}\le C e^{C L}L\sqrt D$。对 $\phi'$，将该部分送入二次有界的 $J_0'$，区间外用 Cauchy。$2L<|y|\le2$ 时权 $|J_0'(x-y)|\le C/|y|$，$|y|>\max(2L,2)$ 时至多 $C e^{L-|y|}$。故区间外部分在 $|x|\le L$ 逐点至多 $C e^{C L}\sqrt D$。这就给出 (5)。

**求和。** 仍用该稿 (8) 前的 $Z(p_0),K_{p_0},U$。$Z(p_0)$ 有共同正上下界，$|\partial_{p_0}\log Z|\le C\epsilon$，由 (3) 和峰宽下盖。把 $x,y$ 按宽 $\epsilon$ 的区间编号 $i,j\in\mathbb Z$。设 $k=2+|i|+|j|,L=k\epsilon$。在这份盒内 $K_{p_*}$ 对 $dx\,dy$ 的密度至多 $C\epsilon^{-2}e^{-ck}$，用到 $(x-y)/(e^x-e^y)\le e^L$。$|\partial_{p_0}K_{p_0}|\le C L K_{p_0}$。因而[该稿 (8)](fixed.md#以一份有界导数吸收误差)的轨道微分误差至多
$$
            C\sum_{i,j} e^{-ck} L\epsilon^{-1/2}
                                e^{C L} L D\le C'\epsilon^{3/2}D .
$$
角差商在盒内按 $K_{p_*}$ 的绝对积分至多 $C e^{-ck+C L}\sqrt{k D}$，因为 $|x-y|^{-1/2}$ 在盒上的积分至多 $C\epsilon^{3/2}$，再用 (5) 的二次界。振幅的相对替换误差由 (5) 首式再乘 $C e^{C L}$ 控制，后一个因子只需 $p$ 有界。故全部振幅误差仍为 $O(\epsilon^{3/2}D)$。正弦替换使用角差商一致有界和 (5) 的振荡上盖，全部误差为 $O(\epsilon^2 D)$。这里取 $n$ 一次足够大，保证所有 $e^{C L}$ 都由 $e^{-ck/2}$ 吸收。Hilbert 核的双积分可先作正能量两端截断再按 (3) 放开，近对角差商已去奇点。

这证明该稿 (9) 原样成立。故若 $\langle v_{X,n},(2R_X-1)v_{X,n}\rangle\le0$ 对全部实际切线成立，即得 C。正倍常数不影响符号。把切线换为 $\sigma_{-\log\lambda}X$，其能量在原单位乘 $1/\lambda$，整锥不变。因此也可对全部 $X$ 检验
$$
             w_{X,n}=(e^{-E}-e^{-2E})^n |\mathbf P|^2 .             \tag{6}
$$

## 格点差分的极限

在格面转移的二次空间中，对固定 $j\ge1$ 先看
$$
                 T^j D_R\Omega_R .
$$
可直接按反射正性以 $[F^*F]_R$ 定义范数。由[二点的纯及混合差分](../../20261211-conformal-locality/fold/difference.md)，
$$
 \|T^jD_R\Omega_R\|\le C_j,\qquad
     \|T^j(\tau_z D_R-D_R)\Omega_R\|
                    \le C_j |z|_1/R\quad(z\in\mathbb Z^2).          \tag{7}
$$
第一式平方是法向间隔 $2jR$、横向有界格偏移的四阶差分乘 $R^4/g_R^2$。第二式先取一格，平方多两阶差分，得 $C_j/R^2$，再以面内平移等距及三角不等式累加。$j\ge1$ 不可省去。

取非负光滑紧支面窗 $\omega$，积分一，置 $\omega_d(u)=d^{-2}\omega(u/d)$。把 $D_R$ 以权 $R^{-2}\omega_d(z/R)$ 作平移平均，再除总质量，按 (7) 在 $T^j$ 之后的误差至多 $C_j d$。固定 $d$，分部差分把平均后的 $D_R$ 换成 03 的 $M_{-\Delta\omega_d}$，在 $T^j$ 后的范数误差为 $o_R(1)$。确实 $R^2$ 乘五点差分作用在采样窗上，一致趋于 $-\Delta\omega_d$，支撑在固定宏观盒中，且 $\|T^j\sigma_z\Omega_R/g_R\|^2=G(2jR e_0)/g_R^2\le C_j$。

因此在固定 $N,n,\mathcal A$ 的每个配对中，可先用 $M_{-\Delta\omega_d}$ 取原格极限，再令 $d\downarrow0$。固定 $N$ 的表是有限个有界磁指数和转移的线性组合，切线与原格上的范数上盖允许依赖 $N,\mathcal A$，由 Cauchy 和 (7) 可换探针。连续面上 $T^j M_{-\Delta\omega_d}\Omega$ 趋于振幅 $e^{-jE}|\mathbf P|^2$，用 $|\widehat\omega_d|\le1$、$|\mathbf P|\le E$ 和单磁质量上盖。于是 (1) 的探针在全部所用读数中恰收敛到 (6)。

最后沿用 03 [固定表的 Bernstein 极限](../../20261211-ising-c4-03-even-channel/support/lattice.md#从欧氏整数面到真实时间)。探针波 (6) 随切线强连续，因上段的面窗逼近有统一误差，且固定面窗加正整数热时对共同二次空间向量强连续。故
$$
               C_n^*=\sup_X\langle w_{X,n},(2R_X-1)w_{X,n}\rangle.
$$
由 (6) 前的结论得 (2)。原格检验中不能将有限表的上确界移到两次极限之内。
