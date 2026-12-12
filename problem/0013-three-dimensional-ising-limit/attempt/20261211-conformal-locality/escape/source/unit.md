# 真实局域实单位球的统一配对

沿用[局部弱零 (1)–(5)](local.md)的候选输入。写 $K_0\Subset (0,\infty)_b\times\mathbb R_k$ 为固定外矩形，$db\,dk/b$ 为底测度。对固定半径 $R$，$V_R$ 为[磁压缩稿](jet.md)的真实菱形实空间。取 $0<\sigma<1/2$，令 $w=J f$ 为任意单磁波。置
$$
 \begin{aligned}
   L(w)&=\|(1+\Lambda)^{-\sigma}w\|,\qquad
     H_s(w)=\|M^s w\|,\\
   A(w)&=\sum_{j\ge0}m_X(2^{-j})
               \|\mathbf1_{2^{-j-1}<M\le2^{-j}} w\|,\\
   \mathcal T(w)&=\sup_{\Psi\in V_R,\ \|\Psi\|\le1}
                 \sup_{\operatorname{supp}z\subset K_0,\ \|z\|\le1}
                               |\langle z\otimes w,\Psi\rangle| .
 \end{aligned}
$$
则对任意 $\eta>0$，$0<s<1/2$ 有
$$
       \boxed{\quad
       \mathcal T(w)\le \eta L(w)+C_{R,K_0,\eta,s,\sigma}
                                                 [A(w)+H_s(w)] .
         \quad}                                                     \tag{1}
$$
常数对**全部实际切线**一致。对[局部稿](local.md)的 $W_t$，$A(W_t)\le C n_X(t)/l_t$，可取 $\delta_+<s<1/2$ 使 $H_s(W_t)\to0$，故 (3) 的配对在两个单位球上同时趋零。这里使用的是实局域单位球，不用局域元的算子范数。后续[首项扣除](rank.md)将 $A$ 换成单个配对及稍高阶的质量余量。

## 一侧图界足以支付全部局域球

先设 $f$ 实且只支在 $m\le1$。通用记号 $\Psi$ 可随 $X,w$ 变化。取任意固定有界菱形 $\mathcal O$，要求其闭包在[局部稿 (4)](local.md#单截锥的图界)用到的实截锥内。这里允许把抛物线曲率换成任意固定正数，图界只改常数。令
$$
       N_\sigma(z)=\|(1+b^{-\sigma/2})z\|_{L^2(db\,dk/b)}.
$$
则对任一 $\Psi\in K(\mathcal O)$ 的实单位球，即使不在推进图上，仍有
$$
    |\langle z\otimes w,\Psi\rangle|
       \le C_\mathcal O L(w)
             \big[N_\sigma((1+b)z)
                      +N_\sigma((1+b)b\partial_b z)\big] .
                                                                    \tag{2}
$$
这里先对光滑波使用，或用所示右端范数的闭包。证明只在 $b$ 上作一维卷积，不需要 $\Psi$ 的角导数。

取 $h(u)=e^{-u}\mathbf1_{[0,c]}(u)$，$c>0$ 足够小。取 $h_1=e^{-A u}\chi(u)\mathbf1_{u\ge0}$，$\chi$ 光滑，在零附近为一，在 $c$ 外为零，$A$ 为充分大的正常数。设
$$
              B_h=\int h(u)e^{iu B}du,\qquad
              C_{h_1}=\int h_1(u)e^{iu b}du .
$$
它们把 $\Psi$ 送到略大的真实有界菱形内，仍在所选截锥内。并有
$\|B B_h C_{h_1}\Psi\|+\|b B_h C_{h_1}\Psi\|\le C_c$，因为 $B B_h,b C_{h_1}$ 有界，推进只按固定倍率改变 $b$。故对 $B_h C_{h_1}\Psi$ 可用[局部稿 (5)](local.md#单截锥的图界)，其右端为 $C_{\mathcal O} L(w)N_\sigma$。

取 $\widetilde z$ 使 $C_{h_1}^* B_h^*\widetilde z=z$。一次分部给
$$
     \int h_1(u)e^{-ibu}du
         =\frac{1+\int_0^\infty e^{-(A+ib)u}\chi'(u)du}{A+ib}.
$$
分子余项模小于 $1/2$，连同任意固定次数导数在无穷端快降。于是 $C_{h_1}$ 的伴随逆乘子和一次 Euler 导数均由 $C_c(1+b)$ 控制。最后
$$
       (B_h^*)^{-1}
            =\sum_{j\ge0}e^{-jc}e^{-ijc B}(1+i B)
$$
在外波的对应一阶图上成立。因为 $e^{-ijc B}$ 把外波换成 $z(e^{-jc}b,k)$，在 $N_\sigma$ 范数上是收缩，故 $N_\sigma(\widetilde z)$ 不超过 (2) 的括号乘常数。$b,B$ 的这两类演算在磁嵌入后只动外变量，故有 (2)。

## 一致的空间 Fourier 局部化

用[局部稿](local.md#从空间动量回到外测试)的 $A_t^*,B_t^*$，改成对一般实 $f(m)d\rho_X(m)$ 积分，记 $A_f,B_f$。若 $\mathcal O$ 如上，所得两函数的空间逆 Fourier 变换支在同一个固定紧盘，温和分布范数由
$$
                           C_\mathcal O[L(w)+H_s(w)]                \tag{3}
$$
控制。这里指某一固定 Schwartz 半范数下的对偶上盖。确实对该稿的 $z_0=E_0^h\varphi(\mathbf p_0)$，(2) 中每项都有限，且由固定 Schwartz 半范数控制。因为 $b\partial_b$ 作用到 $a_0=k^2/(2b)$ 上只乘 $-1$，$b+a_0$ 的多项式可用更高阶快降吸收，零端条件仍为 $\sigma<1/2$。误差对每个 $m$ 的外波范数至多 $C_\varphi m^{1/2}$。以 $H_s$ 和 $\int_{m\le1}m^{1-2s}d\rho_X(m)\le C_s$ 用 Cauchy，即得 (3)。

若 $K(\mathcal O)$ 换成任意固定 $V_R$，可将整个菱形平移到一份固定抛物截锥内。具体先取曲率充分小，使该截锥在 $u$ 方向的宽度超过菱形宽度，再在 $v$ 方向选足够大的固定平移量。对平移后向量 $\Psi'$，单磁分量多相位
$e^{i(\tau E_m+\mathbf p\cdot x)}$。因此从 $A'_m,B'_m$ 换回 $A_m,B_m$ 的矩阵项由空间平移相位及
$$
         \cos(\tau E_m),\quad E_m^{-1}\sin(\tau E_m),\quad
                                E_m\sin(\tau E_m)
$$
线性组成。在每项可把 $E_m$ 换成 $E_0$，误差在任意固定次空间导数下有 $C m^2(1+|\mathbf p|)^{C'}$ 上盖。这些函数在 $E_m^2$ 的零点解析，无奇异的空间零动量项。用[普通界](jet.md#支撑和各阶普通界)的同一紧支测试估计，$A'_m,B'_m$ 的实轴固定阶导数至多为 $C (1+|\mathbf p|)^C N_m$，故换回时误差仍由 $C H_s(w)$ 支付。乘上 $m$ 无关的光滑缓增系数保持温和分布上盖，于是 (3) 在 $V_R$ 上也成立。

## 去掉测试和输入截断

若 (1) 对固定 $\eta$ 失败，按齐次性可令 $\mathcal T(w)=\eta$，从而可取 $L(w)\le1$，$A(w)+H_s(w)\to0$ 且 $\mathcal T(w)$ 不趋零的列。截去 $m>1$ 只付 $H_s(w)$，在 $L$ 上同样如此。若 $f$ 为复，可按楔实结构拆实部和虚部，两个部分各自保持上盖。于是只须讨论前述实低质量波。

在导致配对不消失的实局域单位向量列上，(3) 给 $A_f,B_f$ 的局部全纯紧性，底空间 Cauchy 数据的支撑半径由 $R$ 固定。[局域压缩 (2)](jet.md#结论)对每个固定阶 Taylor 系数在二幂带给出 $C_{R,j} A(w)$ 上盖，故这些全纯函数在任意紧集上全部趋零。最后在外矩形 $K_0$，
$$
    \int f(m)\xi_m(\mathbf p_m(b,k))\,d\rho_X(m)
       = A_f(\mathbf p_0)+i E_0 B_f(\mathbf p_0)
                                       +O_{K_0,R}(H_s(w)).
$$
这是因为固定 $b,k$ 时 $\mathbf p_m-\mathbf p_0$ 与 $E_m(\mathbf p_m)-E_0(\mathbf p_0)$ 均为 $O_{K_0}(m^2)$，故误差至多 $C_{K_0,R}\int|f(m)|m^2N_m d\rho_X(m)$。对整个矩形一致趋零，足够在第二个单位球上取上确界。这给出矛盾，证明 (1)。
