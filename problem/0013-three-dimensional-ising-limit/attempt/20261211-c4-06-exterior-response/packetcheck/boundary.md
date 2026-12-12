# 扣除后剪切波的边界乘子与实际输出

Lacia，ising-06。采用[剪切差核 (1)–(10)](hardy.md)的候选前件。允许总质量无穷。保留 $V_t=J_t\mathcal C$、$V_w=J_w\mathcal S$，输入都是正长度函数。下文用 $\zeta=1/2+i\xi$ 表边界变量，Mellin 变换取
$$
      (\mathcal M f)(\zeta)=\int_0^\infty r^{\zeta-1}f(r)dr ,
        \qquad L^2(dr)\longrightarrow L^2(d\xi/(2\pi)).
$$
向量值也用相同规范。$P f(\lambda)=\lambda^{-1}\int_0^\lambda f(r)dr$ 为 Hardy 平均，$P-I$ 是酉，乘子为 $\zeta/(1-\zeta)$。

## 结论

在每一行有
$$
 \boxed{\quad
      \int_\mathbb R\frac{\|H_j(\zeta)\|^2}{1+\xi^2}\,d\xi<\infty,
      \qquad
      \Re F_j(s)=\frac{\Re s-1/2}{\pi}\int_\mathbb R
                           \frac{\|H_j(\zeta)\|^2}{|s-\zeta|^2}\,d\xi
                \qquad(\Re s>1/2).
       \quad}                                                       \tag{1}
$$
特别第二式没有无穷远处的线性项。对任意 $f\in L^2(dr)$ 且 $H_j\mathcal M f\in L^2(d\xi;\mathcal N)$，在物理中心局部意义下
$$
 \boxed{\quad
    V_j f(\lambda)
      = f(\lambda)b_j+\epsilon_j((P-I)f)(\lambda)d
                          +\mathcal M^{-1}(H_j\mathcal M f)(\lambda).
       \quad}                                                       \tag{2}
$$
右端最后一个向量在整个 $\mathscr X_2$。特别 $f_s(r)=\mathbf1_{r>1}r^{-s}$ 的短端输出在原角坐标中精确为
$$
 \boxed{\qquad
     (\mathcal M\mathcal E_j(s))(\zeta)
              =\frac{H_j(\zeta)-H_j(s)}{s-\zeta}.
        \qquad}                                                     \tag{3}
$$
此处 $\mathcal E_j(s)=\mathbf1_{0<\Lambda<1}V_j f_s$。不必在两边另找一次等距识别。式 (3) 还给边界 $s=1/2+i\eta$ 的强极限。任取一枚边界点，只用该点处的全部导数，就能得到这些实际短端输出在整半平面上的闭线性张成。最后一节给出准确表述。

## 先取得可积性

省去偏振下标。由[差核 (2)](hardy.md#结论)，$\Re F(s)\ge\|H(s)\|^2$ 于 $\mathbb H=\{\Re s>1/2\}$。将 $s-1/2=(1+z)/(1-z)$ 代入，在单位圆盘中对半径小于一的圆取平均，$H$ 的范数平方平均至多 $\Re F(3/2)$。取半径趋一，用逐点连续性和 Fatou 即得 (1) 首式。并且圆盘中的 $H$ 属于向量值 Hardy 二次空间。具体对 Taylor 级数使用 Parseval，系数平方可和，故径向边值在二次范数收敛，除 $z=1$ 外由连续性即是上述边界值。圆盘 Poisson 公式给
$$
           H(s)=\frac{\Re s-1/2}{\pi}
                   \int_{\mathbb R}\frac{H(\zeta)}{|s-\zeta|^2}d\xi .
                                                                    \tag{4}
$$
这是用平方可积边值，尚未对 $\Re F$ 直接去掉任何正奇异量。

## 从指数输入到整个乘子域

在 $f=e_p=e^{-p r}$、$p>0$ 上，(2) 就是[谱密度稿 (1)](center.md#两种偏振)。确实 $(P-I)e_p=c(p\lambda)$，且
$$
         \mathcal M e_p(\zeta)=p^{-\zeta}\Gamma(\zeta),\qquad
         \mathcal M\big(h_j(p\,\cdot\,)\big)(\zeta)
                              =p^{-\zeta}\Gamma(\zeta)H_j(\zeta).
$$
这些指数在乘子图范数
$$
            \int |\mathcal M f|^2(1+\|H_j\|^2)\frac{d\xi}{2\pi}
$$
中张成稠密子空间。事实上各变换均为同一无零点函数 $\Gamma(\zeta)$ 乘实频调制及正常数。由 (1) 首式和 Gamma 函数的指数衰减，$|\Gamma(\zeta)|^2(1+\|H_j(\zeta)\|^2)d\xi$ 为有限测度。在此测度上对全部实频调制正交的二次函数给出 Fourier 变换恒零的有限测度，故为零。

现在用[公共中心窗 (3)](center.md#公共的中心窗)中的 $w_n$。对每个固定 $n$，两行密度都在各自的整条开半轴上有界，允许常数依赖 $n$。这一步用该稿的证明，两个密度在对数变量上均为 Gaussian 与平移有界测度的卷积，在单位段上按 Gaussian 上盖求和即可。因此
$$
     \int_S w_n\|(V_j f)_X\|_X^2dm
        +\int_S w_n\|(f(\lambda)b_j)_X\|_X^2dm
                         \le C_n\|f\|_{L^2(dr)}^2 .
$$
第一项用 $\mathcal C,\mathcal S$ 的酉性，第二项用正窗的极限。对一般 $f$，其质量变换的任一 Lebesgue 代表均给同一几乎处处物理中心向量，因为每个 $w_n$ 下的质量测度绝对连续，且 $w_n\uparrow1$。$((P-I)f)d$ 在整份 $\mathscr X_2$，最后一项由图范数控制。故对每个 $n$ 用指数张成逼近得到 (2)，再同时取这些中心窗即可。此处没有要求 $V_j$ 或 $b_j$ 给出到全中心二次空间的有界算子。

## 实际短端

取 $s\in\mathbb H$。有 $\mathcal M f_s(\zeta)=(s-\zeta)^{-1}$，由 (1) 首式知 $f_s$ 在 (2) 所需域中。因 $f_s,(P-I)f_s$ 在 $\lambda<1$ 都消失，(2) 的最后一项在短端恰为 $\mathcal E_j(s)$。在 $\lambda>1$，
$$
       ((P-I)f_s)(\lambda)=
           \frac{s}{1-s}\left(\lambda^{-s}-\frac{\lambda^{-1}}s\right).
$$
因此由[差核稿 (8)](hardy.md#余弦输入的修正)，(2) 的最后一项在长端为 $\lambda^{-s}H_j(s)$。$s=1$ 仍取可去值。两端相加得
$$
     \mathcal M^{-1}(H_j\mathcal M f_s)
                =\mathcal E_j(s)+f_s H_j(s).
$$
即 (3)。由两项长度支撑正交可知
$$
      \int\frac{\|H_j(\zeta)\|^2}{|s-\zeta|^2}\frac{d\xi}{2\pi}
       =\|\mathcal E_j(s)\|_2^2+\frac{\|H_j(s)\|^2}{2\Re s-1}
       =\frac{\Re F_j(s)}{2\Re s-1},
$$
末步用[真实差核 (2)](hardy.md#结论)。这直接给出 (1) 末式。

## 边界上的全部导数

式 (3) 的右端在闭半平面每个紧集上以 $L^2(d\xi;\mathcal N)$ 范数取值，有连续的各阶导数，并且
$$
  \boxed{\qquad
         \|\mathcal E_j^{(n)}(s)\|_2
                         \le C^{n+1}(n!)^2 .
         \qquad}                                                    \tag{5}
$$
在与紧集相邻的有界 $\xi$ 段上，用
$$
       \frac{H_j(\zeta)-H_j(s)}{s-\zeta}
                  =-\int_0^1 H_j'\big(\zeta+t(s-\zeta)\big)dt
$$
和[差核稿 (5)–(6)](hardy.md#与局部角向量的配对)所给导数界，分母在 $s=\zeta$ 处已消去。远处用 $|s-\zeta|\gtrsim1+|\xi|$、(1) 首式及有理因子的各阶导数界。两部分合并即得 (5) 和闭半平面的强连续性。这是长端幂输入经真实短端投影后的边界值，未将 $f_{1/2+i\eta}$ 视为普通 $L^2(dr)$ 向量。

对任意一枚 $s_0=1/2+i\eta$ 及 $U=H_j$ 或 $U=\mathcal E_j$，在相应的 Hilbert 空间内，
$$
 \boxed{\quad
   \overline{\operatorname{span}}\{U^{(n)}(s_0):n\ge0\}
        =\overline{\operatorname{span}}\{U(s):s\in\mathbb H\}.
       \quad}                                                       \tag{6}
$$
向左的包含用正交补证明。令 $f$ 为任一连续线性泛函作用于 $U$ 的结果，并设 $f^{(n)}(s_0)=0$ 对每个 $n$ 成立。由 (5) 或差核稿的同一界，用线段上的 $n$ 阶 Taylor 余项得
$$
      |f(s)|\le C(C|s-s_0|)^n n!
                         \le C' e^{-c/|s-s_0|}.
$$
末式取 $n$ 为 $(2C|s-s_0|)^{-1}$ 的整数部分，限于 $s_0$ 的一个小邻域。若 $f$ 非零，取一枚完全在此邻域内、于 $s_0$ 内切半平面边界的小圆盘，使其中心不是零点。$f$ 在闭圆盘连续、有界。对盘内同心圆的 $\log|f|$ 用次调和平均下界，再以统一常数减去 $\log|f|$ 作 Fatou，知它在边界圆周的负部可积。与所写指数上盖在切点给出的不可积下界矛盾。故 $f$ 恒零。另一包含由内点差商及各阶导数强连续直接得到。

特别每行若在某枚边界点的全部实际短端导数为零，则该行 $H_j$ 恒零。事实上 (6) 先给 $\mathcal E_j=0$，再由 (3) 得 $H_j$ 是常向量。按 Mellin 反演，$h_j(\lambda)$ 只能为此向量乘 $e^{-\lambda}$。它与同一指数波正交，故必须为零。

**范围。** 差核的全局二次结论来自长端输入和实际真长度的分割。未把一般剪切波本身置于无穷回归测度的二次空间，亦未由边界正则性推出 $H_j$ 必为常数。
