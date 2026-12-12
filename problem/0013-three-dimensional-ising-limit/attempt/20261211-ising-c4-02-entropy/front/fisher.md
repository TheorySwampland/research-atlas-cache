# 导数估计与平方根密度

Lacia，`ising-02`。独立实分析引理，用于[秩变量](quantile.md)与[迹转动图](../pencil/trace.md)。以下不使用任何场论输入。

## 正测度的局部形式

设 $\nu$ 是 $\mathbb R^n$ 上局部有限正测度，$O$ 为开集。固定 $0\le r<1$。对每个预定的相对紧开片 $O_1\Subset O$，假设存在 $C,c>0$ 与有限 $k$，使每个实 $F\in C_c^\infty(O_1)$、$R\ge1$、$1\le i\le n$ 满足
$$
 \left|\int\partial_i F\,d\nu\right|
  \le C R^k \|F\|_{L^2(\nu)}^{1-r}
                 \big(\|F\|_{L^2(\nu)}+\|\nabla F\|_{L^2(\nu)}\big)^r
                   + C e^{-cR}\|F\|_{C^k}.                          \tag{A}
$$
最后一项可以没有，此时只需 $R=1$。则有
$$
       \boxed{\quad \nu|_O=f^2\,dx,\qquad
                 f\ge0,\qquad f\in H^s_{\rm loc}(O)
                              \quad(0\le s<1-r).\quad}             \tag{1}
$$
局部范数只需相应的上盖常数、稍大紧片质量、维数、截断与 $r,s$。若上盖只给一个开片，可取其内任意紧集。紧支撑测度全局满足 (A) 时，(1) 也全局成立，允许把坐标改为有固定周期。

先取实光滑紧支截断 $\chi$，将 $\nu$ 换成 $\chi^2\nu$。对 $\chi^2 F$ 用 (A)，因
$$
     \|\nabla(\chi^2 F)\|_{L^2(\nu)}
         \le C_\chi\big(\|\nabla F\|_{L^2(\chi^2\nu)}
                             +\|F\|_{L^2(\chi^2\nu)}\big)
$$
且 $\int 2\chi F\partial_i\chi\,d\nu$ 用 Cauchy 即可，故换后有同样形式。于是以下可在固定大环面上证全局版，仍记为 $\nu$。

## 热核和 Fisher 信息

取质量一的周期热核 $p_t$，$\partial_t p_t=\Delta p_t$，令
$$
       h_t=p_t*\nu+t,\qquad I(t)=\int |\nabla h_t|^2/h_t\,dx,
                       \qquad 0<t\le1/2 .
$$
对每个坐标置 $Z_i=\partial_i\log h_t,\ F_i=p_t*Z_i$。热核为偶，故
$$
         -\sum_i\int\partial_i F_i\,d\nu=I(t).
$$
确实加上的常数不影响分部。由 Jensen 和 Cauchy，
$$
    \sum_i \|F_i\|^2_{L^2(\nu)}\le I(t),\qquad
    \sum_i\|\nabla F_i\|^2_{L^2(\nu)}\le (C/t) I(t).
$$
第二式用 $\int|\nabla p_t|^2/p_t\le C/t$，将欧氏 Gaussian 的同一上盖按周期平移求和，逐点 Cauchy 即得。因为 $h_t\ge t$、$\|\nabla h_t\|_\infty\le C t^{-(n+1)/2}$，$F_i$ 的 $C^k$ 范数至多为 $C t^{-C'}$。取 $R=C''(1+|\log t|)$ 使 (A) 的末项有界。相加后除以 $1+\sqrt{I(t)}$，得
$$
                  \sqrt{I(t)}\le C (1+|\log t|)^k t^{-r/2}.          \tag{2}
$$
这一步也允许 (A) 右边为有限项同型上盖之和，$r$ 取其中最大值。

还需各尺度平方根本身的比较。写 $s=t/2$，则 $h_t\ge p_s*h_s$ 且 $\Delta h_t=\sum_i(\partial_i p_s)*(\partial_i h_s)$。由 Cauchy
$$
          \int |\Delta h_t|^2/h_t\,dx\le C t^{-1} I(s).
$$
具体在卷积积分中提出 $(p_s h_s)^{1/2}$，另一份平方用 $|\nabla p_s|^2/p_s$ 与 $|\nabla h_s|^2/h_s$ 积分。由 $\partial_t h_t=1+\Delta h_t$，得
$$
   \left\|\partial_t\sqrt{h_t}\right\|_2
                     \le C (1+|\log t|)^k t^{-(1+r)/2}.
$$
因此 $\sqrt{h_t}$ 在普通二次范数趋于 $f$，且误差至多 $C(1+|\log t|)^k t^{(1-r)/2}$。平方在一次范数收敛，而 $h_t\,dx$ 弱趋 $\nu$，故 $\nu=f^2 dx$。对频率 $N\le|\xi|<2N$ 取 $t=N^{-2}$，该带中 $f$ 的二次范数由误差加 $C N^{-1}\sqrt{I(t)}$ 控制。按二幂求和即证 (1)。

## 任意可测细截面

在固定坐标 $x=(y,z)$，$z$ 是一维。若对几乎处处 $y$ 有可测集 $E$ 的截面长 $|E_y|\le\tau$，则对任一预定紧片 $K\subset O$
$$
         \boxed{\qquad \nu(E\cap K)\le C_\lambda\tau^\lambda,
                \qquad 0<\lambda<\min(1,2-2r).\qquad}              \tag{3}
$$
当 $r<1/2$ 时还可取 $\lambda=1$。取略大紧片的平方截断，由 (1) 及 Plancherel 有 $f\in L^2_y H^s_z$。若 $s>1/2$，用一维一致上盖。否则对 $s>\lambda/2$ 用一维 Sobolev 嵌入 $H^s\subset L^{2/(1-\lambda)}$，在每个截面用 Hölder 再积 $y$ 即得。截面中心无需连续或有界变差。
