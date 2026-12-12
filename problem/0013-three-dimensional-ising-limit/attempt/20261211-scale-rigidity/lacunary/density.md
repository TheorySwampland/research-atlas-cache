# 零频长度谱的正密度

采用[零频截断 (1)–(5)](ims.md)的候选输入，特别 $\kappa>0$。$\mathcal K$ 为光向内部空间，$M$ 为质量，$\Lambda$ 为长度，$C$ 为全重数的调和初值，$Wg=g(\Lambda)C$，$d\nu=d\|C_{\le S}\|^2$，$I$ 是单磁等距嵌入。使用 07 [无非真空零质量][zero]于该空间，不假设 $C$ 是通常二次向量。

## 密度与倒数

有
$$
 \boxed{\qquad
       d\nu(S)=w(S)\,dS,\qquad
        w>0\ \text{几乎处处},\qquad
        \int_0^L(w+w^{-1})\,dS<\infty\quad(L<\infty).
      \qquad}                                                      \tag{1}
$$
先说明绝对连续。零点无原子可用 t16w [零长度排除][length]。若正开轴中有紧的 Lebesgue 零集 $K$，取 $0\le h_n\le1$ 光滑紧支，在 $K$ 上为一，支撑在它的 $1/n$ 邻域中。置 $g_n(S)=\int_S^\infty h_n(x)dx$。大 $n$ 时该窗在零附近为常数。$Wg_n$ 在二次空间趋零，因 $g_n$ 一致趋零且支撑共同有界。$g_n'\to-\mathbf1_K$ 于 $L^2(\nu)$，故由[径向质量型](ims.md#径向质量型)，$M Wg_n$ 二次 Cauchy。$M$ 闭迫使 $\nu(K)=0$，得绝对连续。

对任意 $L,t>0$ 还有
$$
 \boxed{\qquad
       t^2\left(\frac{\kappa^2}{n_X(t)}-\nu([0,L])\right)
                       \le \left(\int_0^L w(S)^{-1}dS\right)^{-1}.
      \qquad}                                                      \tag{2}
$$
如右侧积分无穷取其倒数为零。取任意非负光滑紧支于 $(0,L)$、积分为一的 $h$，以 $g(S)=\int_S^\infty h$ 代入[磁端变分 (5)](ims.md)。有 $0\le g\le1$，故 (2) 的左侧至多为 $\int h^2w$。这类 $h$ 的下确界恰为 (2) 右侧。确实若左端点避开零也可逼近 $h$ 正比于 $(w+\epsilon)^{-1}$ 的归一版本，先在 $(0,L)$ 内截到紧段，再按有限测度 $(1+w)dS$ 作二次光滑逼近，保持非负并重新归一。因 $w/(w+\epsilon)^2\le1/(w+\epsilon)$，单调送 $\epsilon\downarrow0$ 给所需上盖，反向用 Cauchy。$n_X(t)\to0$ 当 $t\downarrow0$，故 (2) 对每个固定 $L$ 强迫倒数积分有限，得到 (1)。

若在 $L\ge1$ 上知道 $h_X(1/L)^2\nu([0,L])\le C_0$，$h_X(1/L)^2=L K_X(L)$，则
$$
           c\le \nu([0,L]) h_X(1/L)^2\le C_0,\qquad
           L^2\le \nu([0,L])\int_0^L w^{-1}\,dS\le C L^2 .
                                                                    \tag{3}
$$
事实上 $n_X(t)\asymp h_X(t)^2$，见[无历史平均](average.md#有界性及历史)。取 $t=c_1/L$，由严格滑动下幂使 $n_X(t)\nu([0,L])\le\kappa^2/2$，只需固定很小的 $c_1>0$。于是 $\int_0^L w^{-1}\le C L^2 h_X(1/L)^2$。反向乘积下盖来自 Cauchy。式 (3) 只在从零出发的区间使用，不推出任意长度子段的同型一致常数。$C$ 也不在通常二次空间，否则全重数零频式及[无零质量][zero]给 $C=0$，和磁配对矛盾。

## 完备的径向变分

记 $\mathcal D_w$ 为 $[0,\infty)$ 上逐紧段绝对连续，且
$$
             \int_0^\infty(|g'|^2+|g|^2)w\,dS<\infty
$$
的函数。按 (1) 及 Cauchy 有
$$
          |g(S)-g(T)|\le
             \left(\int_S^T |g'|^2 w\right)^{1/2}
             \left(\int_S^T w^{-1}\right)^{1/2}\qquad(0\le S<T).
$$
结合任一正长度区间的二次均值，点值在内紧段一致连续依赖于该图，零端也成立。由此得图的完备性。光滑紧支、近零常数的函数在此图中稠密。先作无穷端截断，再对有紧支的 $g$ 在略大有限区间上将 $g'$ 以紧支于内部的光滑函数按 $L^2(w)$ 逼近。各自从右端作原函数，因倒数局部可积，函数本身一致逼近。

因此 $W\mathcal D_w$ 是 $\operatorname{Dom}M$ 的闭线性子空间，
$$
    \mathfrak m(Wg,Wh)=\int\overline{g'}h' w\,dS,\qquad
                         \langle I1,Wg\rangle=\kappa g(0).
$$
这里只在这个闭空间中断言径向质量型，不将其直接等同于 $\operatorname{Ran}W\cap\operatorname{Dom}M$。

对 $t>0$，取
$$
     D_w(t)=\min_{g\in\mathcal D_w,\ g(0)=1}
                    \int(|g'|^2+t^2 |g|^2)w\,dS .
$$
极小元 $g_t$ 存在唯一，由实部和绝对值可取实且非负。令 $z_t=-w g_t'$，则
$$
 \boxed{\begin{aligned}
         z_t'&=-t^2 w g_t,\qquad z_t(0)=D_w(t),\\
         z_t(S)&>0,\qquad g_t(S)>0\quad(0\le S<\infty),\\
         D_w(t)-\kappa^2 t^2/n_X(t)
             &=\left\|Wg_t-\frac{\kappa}{n_X(t)}V_t\right\|_t^2 .
 \end{aligned}}                                                     \tag{4}
$$
首式先在内部以变分得出，$z_t$ 有直到零端的局部绝对连续版本。再把任一测试 $g$ 拆成 $g(0)g_t$ 加零端为零的余项，得到 $z_t(0)$ 的值。$z_t$ 非增，若有负值，则 $g_t$ 此后增加并最终离开零，违背 $\nu$ 总质量无穷。若 $g_t,z_t$ 之一有零值，则由非负和第一阶系统，两者在某点同时为零。由于 $w,w^{-1}$ 局部可积，系统在任一紧段上解唯一，可用分段积分收缩，因此不可能。末行用[磁端变分 (5)](ims.md)。单个 $t$ 时若取等，见[约化](reduce.md)。

[zero]: ../../20261211-ising-c4-07-radial-comparison/massless/energy.md
[length]: ../../20261211-conformal-locality/midpoint/exclude.md
