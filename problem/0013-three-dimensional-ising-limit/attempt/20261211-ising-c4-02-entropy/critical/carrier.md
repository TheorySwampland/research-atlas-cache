# 旋量圆盘上单个调制的真实向量极限

Lacia，ising-max-02。沿用[平面极限 (1)–(3)](plane.md)、t16w [提升 (1)–(5)][lift]、[频格 (1)–(6)][packet]（0bd55484，Git blob ce1798d24418、8009d1e1180a）及全部候选前提。仍是同一逆权。用频格稿的旋量 $(u,v)$，即 $b=u^2,\ a=v^2,\ k=2uv$ 在零质量锥上。普通三动量第一坐标在旋量稿中取反，此处全用 $a,b,k$。

## 极限

取任意复值 $G\in C_c^\infty(\mathcal D_1)$，$\mathcal D_1$ 为单位开圆盘。定义偶函数
$$
         G_N(x_1,x_2)=e^{2iN x_1}G(x_1,x_2)
                               +e^{-2iN x_1}G(-x_1,-x_2) .
$$
记 $T=p V$ 为 t16w 的磁提升后取全部零质量系数代表投影。$\mathcal T_N$ 是平面稿的光向酉换元，与 $T$ 不同。令
$$
             \rho=\sqrt{1-Y^2/(1-H^2)}
                         \quad ((H,Y)\in\mathcal D_1).
$$
则在 $L^2(dH\,dY;\mathcal K)$ 中，
$$
 \boxed{\quad
     N^{-\delta}\mathcal F\mathcal T_N\mathscr U_{\log N}\,T G_N
       \ \longrightarrow\
       \begin{cases}
          \displaystyle \frac{2G(H,Y)}{B\rho^{2\delta}}z_\rho,
                       & B<\infty,\quad (H,Y)\in\mathcal D_1,\\
          0,           &\text{其余情形}.
       \end{cases}
       \quad}                                                       \tag{1}
$$
因此
$$
 \boxed{\quad
       \lim_{N\to\infty}N^{-2\delta}\|T G_N\|^2
        =\frac4B\int_{\mathcal D_1}
             \left(\frac{1-H^2}{1-H^2-Y^2}\right)^\delta
                          |G(H,Y)|^2 dH\,dY .
        \quad}                                                       \tag{2}
$$
这是两枚同时翻号频率的和。若以 $\|G_N\|_2^2$ 作比较，其极限是 $2\|G\|_2^2$，故相对权为 $(2/B)\rho^{-2\delta}$。转动到任意固定方向时，$H$ 为平行该方向的坐标。没有在此把沿每条固定射线的极限换成一般多中心的算子范数极限。

## 单个矩形

先取 $G=\alpha\otimes\beta_0$，支在 $(-r_1,r_1)\times(-r_2,r_2)$ 且 $r_1^2+r_2^2<1$。一维旋量变换用核 $\pi^{-1/2}e^{-2iut}$，记变换为 $\chi,\psi$。按频格稿 (2)–(4)，取 $r_2<c<\sqrt{1-r_1^2}$，一枚支在 $\mathcal D_{c^2}$ 内的偶窗 $G_*$ 使 $\widehat G_*(1,v)=\psi(v)$。置 $\Gamma=V(G_*)$。则在 $t=\log N$ 时有
$$
     N^{-\delta}\mathscr U_t T G_N
        = p_N\,\sqrt N
           [\chi(\sqrt{N b}-N)+\chi(-\sqrt{N b}-N)]\,U_t^*\Gamma+o(1).
                                                                    \tag{3}
$$
确实 $N^{d-\delta}=\sqrt N$，$\mathscr U_t$ 把 $p$ 送到 $p_N$，并把 $b$ 换成 $N b$。误差由频格稿 (4) 和提升稿 (2)，即 $O(N^{2\delta_+-1-\delta})$。楔适配标架不改静止角零的磁提升。由提升稿 (2) 之后的纵推进图，$\Gamma^\sharp(b,k)$ 在 $b=1$ 可按 $dk$ 二次范数取迹。用平面稿 (2)，在 (3) 右边撤去 $p_N$ 后换 $\mathcal F\mathcal T_N$，强极限为
$$
               \sqrt2\,\alpha(H)\,\widehat\Gamma(1,Y).
$$
系数 $\sqrt2$ 来自 $\chi(x/2)$ 的酉逆变换，纵横两种 Fourier 规范不能混用。

若 $B=\infty$，平面稿 (1) 立刻给 (1)。若 $B<\infty$，$\widehat\Gamma(1,Y)$ 支在 $\Lambda^2+Y^2\le c^2$，在 $|H|\le r_1$ 时它满足 $\Lambda^2\le\rho^2$。确实 $c^2-Y^2\le 1-Y^2/(1-H^2)$ 对 $Y^2\le c^2$ 成立，由 $c^2+H^2<1$。由提升稿 (3) 的横 Fourier 计算，
$$
            \langle z_\rho,\widehat\Gamma(1,Y)\rangle
                         =\sqrt2\,\beta_0(Y)
                   \qquad (|H|\le r_1,\ H^2+Y^2<1).
$$
可先在 $b=1$ 邻域以 $z_{c/\sqrt b}$ 配对，用 $b$ 的二次迹连续及 $z$ 的范数连续取到 $b=1$，随后按实际支撑缩短长度。于是平面稿 (1) 的投影恰给 (1) 右端。

## 截窗

一般内紧支撑用有限个以上矩形分割，再在各矩形内用有限个乘积窗作光滑逼近，固定一份共同的严格内圆盘。按频格稿 (1)，
$$
     N^{-\delta}\|T G_N\|\le C N^{-\delta}\|G_N\|_{H^\delta}
                                   \le C'\|G\|_{H^\delta} .
$$
第二式直接作 Fourier 平移，常数不依赖 $N\ge1$。右侧目标在固定内圆盘上连续，因 $\rho$ 有正下盖。撤去逼近，得 (1)–(2)，也允许 $G$ 在同一内圆盘的光滑窗的 $H^\delta$ 闭包中。

[lift]: ../../20261211-conformal-locality/disk/spinor.md
[packet]: ../../20261211-conformal-locality/disk/packet.md
