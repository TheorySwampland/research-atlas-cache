# 一枚磁波在小圆盘上相对真空的熵

采用[双磁波 (2)](quarter.md)的全部候选输入，包含实时间网、圆盘代数和局域实空间的条件。仍不要求伸缩律。下面只在**圆盘代数**及其子代数使用结论。相对熵按 [t13v 积分公式 (11)](../../20261211-ising-kac-fold/modular/split.md) 读。

用 $V_h(\mathbf y)$ 和 $K$ 记[双磁波稿](quarter.md)的真空磁波与二点核。令 $\mathcal N$ 是零时半径 $r$ 的圆盘代数，$\omega$ 是真空在此代数的态。令 $\psi=V_h(\mathbf y)/\sqrt{K(2h)}$，$\eta$ 是 $\psi$ 相应的态。对 $h\ge C_* r$ 和任意空间位置 $\mathbf y$，有
$$
   \boxed{\qquad D(\eta\Vert\omega)
                 \le C_{q'}(r/h)^{2q'} \qquad (1<q'<p) .\qquad}     \tag{1}
$$
这里 $p>1$ 取[双磁波稿](quarter.md)的严格指数。允许 $\psi$ 为归一化的有限线性组合 $\sum_j a_j V_{h_j}(\mathbf y_j)$，只要 $h_j\ge h$ 且 $\sqrt{K(h)}\sum_j |a_j|\le C_0$，常数可依赖 $C_0$。

确实取 $q'<q<p$。对任意有界自伴 $B\in\mathcal N$，将 $B-\omega(B)$ 取翻号偶部得到 $A$。两态均翻号不变，$\|A\Omega\|^2\le\omega(B^2)-\omega(B)^2$。用[双磁波 (2)](quarter.md)和 $K(h)\asymp K(2h)$ 得
$$
        |(\eta-\omega)(B)|\le
           \epsilon\sqrt{\omega(B^2)-\omega(B)^2},\qquad
           \epsilon=C_q(r/h)^q.                                     \tag{2}
$$
组合版本沿两槽展开即得。对 $0\le B\le1$ 记 $x=\omega(B)$，则右边至多 $\epsilon\sqrt x$。对 $t>1$ 记 $E_t(\rho,\sigma)=\sup_{0\le B\le1}(\rho-t\sigma)(B)$。分别在 $[0,1]$ 和 $[0,\infty)$ 最大化 $\epsilon\sqrt x-(t-1)x$ 或 $t\epsilon\sqrt x-(t-1)x$，得
$$
 \begin{aligned}
 E_t(\eta,\omega)&\le \min\{1,\epsilon,\epsilon^2/(4(t-1))\},\\
 E_t(\omega,\eta)&\le \min\{1,t\epsilon,t^2\epsilon^2/(4(t-1))\}.
 \end{aligned}
$$
取 $0<\epsilon<1/2$，在 $1+\epsilon,2,\epsilon^{-2}$ 分开积分，得
$$
   \int_1^\infty\left(
     \frac{E_t(\eta,\omega)}t+\frac{E_t(\omega,\eta)}{t^2}
                          \right)dt
            \le C\epsilon^2(1+\log(1/\epsilon)).
$$
对剩余有限倍径，首项在 $t\ge2$ 直接用二次项，次项直接用一。由该积分为相对熵，得到 (1)。

特别地，对于落在半径 $O(h)$ 圆盘内的 $O((h/r)^2)$ 个半径 $r$ 圆盘，逐盘相对熵的和为 $O((r/h)^{2q'-2})$。这一结论只控制和。合并代数上的相对熵还受圆盘之间关联影响，不能据此求得。也未对调两态的次序。
