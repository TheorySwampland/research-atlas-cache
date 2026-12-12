# 双磁热波离开两枚横窗的代价

使用[双磁端点波 (1)–(6)](endpoint.md) 中的 $\zeta=\zeta_\eta,L,Y,G_f$ 及相同候选前提。前两节只需 $\eta$ 支在相离有界横窗 $I_1\times I_2$、$G_h\zeta=0$ 于两窗之外、$\zeta\in\mathcal H^{-s}$、以及 $L$ 的速度上盖，故同样适用于有这些条件的单纤维。取 $0<s<1/2$，$\mathcal H^a$ 用 $D=(1+L)^{1/2}$ 的幂定义。这里给出二阶距离和任意幂读数的上盖，没有取得 [t16w 单磁热稿 (1)](../../20261211-conformal-locality/shellflux/gain.md) 相对于二次距离的严格额外幂。

## 结论

取非负光滑函数 $h$ 在两窗的邻域为零，$\|h'\|_\infty<\infty$，允许至多线性增长。只需 $h^2$ 能由满足统一斜率界的此类光滑有界函数的平方递增逼近。写
$$
    Q=\sqrt{G_{h^2}},\qquad E_\epsilon=e^{-\epsilon^2L},
       \qquad z_{\epsilon,j}=(\epsilon^2 L)^j E_\epsilon\zeta
                       \quad(j=0,1,\ldots).
$$
$Q$ 按共同乘法谱理解，$G_{h^2}=\int h(Y+x)^2\mu(dx)$。则对某个 $c>0$，
$$
       \boxed{\quad
            \|\exp(cQ^2/\epsilon^2)z_{\epsilon,j}\|
                        \le C_{s,j}\epsilon^{-s}\|\zeta\|_{\mathcal H^{-s}}
                               \quad(0<\epsilon\le1).
        \quad}                                                      \tag{1}
$$
因而对于任意正数 $n$，$\|G_{h^2}^n z_{\epsilon,j}\|\le C_{s,j,n}\epsilon^{2n-s}\|\zeta\|_{\mathcal H^{-s}}$。例如取 $h$ 在远端等于 $|x|$，可用 $Q$ 控制任意远端位置的二次矩读数。并且有 $Y^2+\kappa=G_{x^2}\le C(1+Q^2)$。因此在 $Y^2+\kappa$ 大于充分大的固定常数处有任意次幂小的尾。

## 复热参数估计

先取 $h$ 光滑有界，各导数有界。令 $H=G_{h^2}$，
$$
       Q_\delta=\sqrt{H+\delta}-\sqrt\delta,\qquad\delta>0 .
$$
则 $Q_\delta$ 保持 $\mathcal H^1$，且
$$
      0\le\Gamma_\delta
        =\tfrac12[Q_\delta,[L,Q_\delta]]
        \le\frac{G_{4h^2(h')^2}}{4(H+\delta)}
        \le\|h'\|_\infty^2 .
$$
这是质量平方和外横向动能相加后的二次项及光滑链式法则。$Q_\delta\zeta=0$，因为 $H\zeta=0$ 且 $Q_\delta$ 为 $H$ 乘其光滑有界函数，均在负 $s$ 阶有定义。故 $e^{-\tau Q_\delta}\zeta=\zeta$ 对每个实 $\tau$ 成立。

记 $L_\tau=e^{\tau Q_\delta}L e^{-\tau Q_\delta}$，$T(z)=e^{\tau Q_\delta}e^{-zL}e^{-\tau Q_\delta}$，$\Re z>0$。其型按两次对易子后精确截断，得
$$
 \begin{aligned}
   \Re\langle u,L_\tau u\rangle
          &=\|\sqrt L u\|^2-\tau^2\langle u,\Gamma_\delta u\rangle,\\
   |\Im\langle u,L_\tau u\rangle|
          &\le 2|\tau|\|\sqrt L u\|\,
                                    \|\sqrt{\Gamma_\delta}u\|.
 \end{aligned}
$$
第二式由 $e^{itQ_\delta}$ 共轭后的实二次多项式对所有实参数非负。因 $Q_\delta$ 是有界型域乘子，本段指数在固定参数时都保持型域。对 $|\arg z|\le\pi/3$，沿射线微分 $\|T(z)u\|^2$，吸收一次交叉项得到
$$
                 \|T(z)\|\le \exp(C \tau^2 |z|).
$$
这里及下文常数对 $\delta$ 一致，只取决于斜率界。用较小扇形 $|\arg z|\le\pi/4$ 内的 Cauchy 估计，$\|L_\tau T(z)\|\le C|z|^{-1}\exp(C\tau^2 |z|)$。由实部公式得
$$
         \|T(z)\|_{0\to1}\le C |z|^{-1/2} e^{C\tau^2 |z|}
                      \qquad (0<|z|\le2) .
$$
规范中的数字指 $\mathcal H$ 的阶。伴随只改变 $\tau$ 的符号并对 $z$ 取共轭。故对偶与插值给
$\|T(z)\|_{-s\to0}\le C|z|^{-s/2} e^{C\tau^2 |z|}$。在 $\epsilon^2$ 的小相对圆盘上再取 $j$ 阶导数，应用于 $\zeta$，得
$$
                 \|e^{\tau Q_\delta}z_{\epsilon,j}\|
                           \le C_j\epsilon^{-s} e^{C_j\tau^2\epsilon^2}
                                               \|\zeta\|_{\mathcal H^{-s}} .
$$
可将指数中的常数取为同一个固定值，因为导数的阶数只影响 Cauchy 估计的前置常数。按共同谱单调收敛先去 $\delta$，再对 $\tau>0$ 用光滑有界逼近去掉 $h$ 的上截断。在 $Q>B\epsilon$ 上选 $\tau$ 为 $B/\epsilon$ 的小固定倍数，得 $Ce^{-c_0 B^2}$ 乘同一幂的尾上盖。求和即证 (1)。

## 端点测试中使用真正的长度

记 $q(Y)=(Y-y)(z-Y)$，$P=\kappa-q(Y)$，并仍按[端点稿](endpoint.md)的规则将所有 $y,z$ 标量移到 $\eta$ 上。把上一节的 $h$ 取为在两窗及中间的邻域为零、在充分远处等于 $|x|$，有光滑截断满足要求。对端点稿的测试 $\psi$，
$$
 \boxed{\quad
     \lim_{\epsilon\downarrow0}\langle \psi,P^2 L E_\epsilon\zeta\rangle
                =-2\langle \psi,(z-y)^2\zeta\rangle .
        \quad}                                                      \tag{2}
$$
取实光滑紧支 $f$，在 $h(x)\ne|x|$ 的整个有界区间附近恒等于 $x^2$，且 $0\le f(x)\le x^2$。则
$$
               P=\Delta_f+W,\qquad W=G_{x^2-f},\qquad
                    0\le W\le Q^2 .
$$
由 (1)，$P^2 L E_\epsilon\zeta$ 有普通二次意义。这里 $|Y|+\Lambda\le C(1+Q)$ 在共同谱逐点成立。端点稿 (5) 的 Duhamel 估计可把正实时间换成小相对复盘，再由 Cauchy 取导数，给
$$
         \|\Delta_f z_{\epsilon,1}\|\le C\epsilon^{1-s}.
$$
确实只需将该稿的目标图阶取零，$\Delta_f$ 的外横向线性项用 $[Y,e^{-zL}]=-2iz k e^{-zL}$。在 $Q\le\epsilon|\log\epsilon|$ 上，$W$ 有 $\epsilon^2|\log\epsilon|^2$ 上盖；其余部分由 (1) 即使多付固定次幂的 $1+Q$ 也为任意次幂小。因此
$$
    \epsilon^{-2}\|(2W\Delta_f+W^2) z_{\epsilon,1}\|
                    \le C\epsilon^{1-s}|\log\epsilon|^2+o(1).
$$
剩下的 $\Delta_f^2$ 项由[截平稿末式](flat.md#两磁点的二阶测试)给 (2)。此处只撤去了 $L$ 配对的截断。对 $J$ 侧不能直接把 $\zeta$ 换成 $\mathscr R Y\zeta$ 使用 (1)，因为换轴后的位置支撑条件仍需证明。
