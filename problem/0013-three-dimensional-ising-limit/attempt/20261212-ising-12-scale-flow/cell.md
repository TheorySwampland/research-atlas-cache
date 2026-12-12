# 大推进后角谱的逐格总误差

Lacia，ising-12。三维单位键最近邻、临界、零场、无限体积自由态任一实际磁切线 $X$，增广网。用[双角窗 (1)–(2)](limit.md)、[闭带酉 (1)–(3)](exchange/boundary.md)、[一对角窗 (1)](sphere/pair.md)及各自候选输入。这里仅动连续半径。对每一固定 $X$ 和固定 $0<c<d$，不须沿半径积分，
$$
 \boxed{\quad
    \lim_{R\to\infty}
    \frac1{R^2}\sum_{cR^2\le m\le dR^2}
       \left|R^2K_X(R)\gamma_m(X_R)
               -\frac{2\sqrt\pi}{\sqrt{u_m}}
                    \|e^{u_m\kappa/2}u_{u_m}\|^2\right|=0,
     \qquad u_m=m/R^2 .
     \quad}                                                        \tag{1}
$$
这控制带内任意选取的角阶集合，包括随 $R$ 变化的集合。仍然允许稀疏例外角阶。没有主张离散测度和连续测度之间的全变差趋零，比较的两份权均已落在同一格上。

## 运动群引理

令 $L_R$ 为沿 $y$ 的推进，把 $v=t_{\rm phys}+y$ 乘 $R$，把 $u=t_{\rm phys}-y$ 除以 $R$。以 $b$ 表 $v$ 的正动量，$a$ 表 $u$ 的正动量，$k$ 为 $x$ 的动量。$\mathcal R_R(\theta)$ 为绕零时 $(R,0)$ 顺时针转 $\theta$，使双圆盘中 $(p,q)\mapsto(e^{i\theta}p,e^{-i\theta}q)$。记
$$
   L_R\mathcal R_R(\theta)L_R^*=\sum_{m\in\mathbb Z}e^{im\theta}P_{m,R},
   \qquad I_{m,R}=[m/R^2,(m+1)/R^2).
$$
在无平移不变分量的正能子空间内，对任意强收敛 $\xi_R\to\xi,\zeta_R\to\zeta$，
$$
 \boxed{\quad
   \sum_{m\in\mathbb Z}
       \left|\langle\xi_R,P_{m,R}\zeta_R\rangle
           -\langle\xi,1_{I_{m,R}}(b)\zeta\rangle\right|
            \longrightarrow0 .
       \quad}                                                      \tag{2}
$$
只须极限向量没有平移不变分量。即使有限 $R$ 有这种分量也不影响结论。收敛对取值于紧集的固定向量一致。

两份投影分解各自用 Cauchy 即可把待证式化到固定稠密族，最后用极化。可取 $\xi$ 为实 Lorentz 群的光滑向量，其能动量支撑在 $a,b,|k|\le C$ 且 $b\ge c_0>0$。事实上 $b=0$ 只可能是零点和一根光线，后者通过旋转对应两两正交的投影，旋转强连续便排除。先作谱截再在单位元旁用 Lorentz 群光滑核磨光，仍有略宽的同类截断。

令 $G_R(\theta)$ 为左侧群元的 Lorentz 部分。它由以原点转 $\theta$ 的空间旋转经 $L_R$ 共轭给出。其余的平移在 $(u,v,x)$ 标架为
$$
            (-\sin\theta,\ R^2\sin\theta,\ R(1-\cos\theta)).
$$
$|\theta|\le\pi$。在 $|\theta|>C_1/R$ 时，$\xi$ 与 $G_R(\theta)\xi$ 的动量支撑不交。确实依次在动量上作用 $L_R^*$、原点旋转和 $L_R$，旋转前的纵向空间分量绝对值至少 $c_0 R-C/R$。旋转后再推进，某一光动量有下盖
$$
       bR^2(1-\cos\theta)/2-C R|\sin\theta|/2 .
$$
这是由旋转后大分量向另一光动量转换所得，原来的 $a$ 项非负。因此固定足够大 $C_1$ 即可。在 $|\theta|\le C_1/R$ 时，$G_R(\theta)$ 留在固定紧集，直接由矩阵中 $R\sin\theta,R^2(1-\cos\theta)$ 有界得出。平移除 $v$ 外的两项也在紧集。把这些项吸进第二槽光滑向量 $\eta$，则该族在纵推进生成元的各阶图范数中一致有界。

写 $F_R(\theta)=\langle\xi,L_R\mathcal R_R(\theta)L_R^*\xi\rangle$。由纵推进对 $b$ 的伸缩协变，
$$
     |\langle \xi,e^{i\lambda b}\eta\rangle|
                           \le C_j(1+|\lambda|)^{-j}.
$$
为看这点，在第一槽取光滑谱乘子 $1/b$，只需在其支撑附近相等。将纵推进生成元与 $e^{i\lambda b}$ 对易，即得常数倍 $\lambda b e^{i\lambda b}$。把生成元分别移至两槽后迭代。故
$$
       |F_R(\theta)|\le C_j(1+R^2|\theta|)^{-j},\qquad
       F_R(\lambda/R^2)\longrightarrow
                       \langle\xi,e^{i\lambda b}\xi\rangle .        \tag{3}
$$
后一式中 Lorentz 部分趋单位元。取 Fourier 逆，$\xi$ 的 $b$ 分布有连续密度 $f$，且
$$
       \sup_m | R^2\|P_{m,R}\xi\|^2-f(u_m)|\longrightarrow0.
$$
在有界带上求和，带外用非负及两侧总质量相同。由此得 (2)。这条证明无须自旋分解，也无须一致质量隙。逐格的上确界估计只在上述固定光滑族上得到。

## 内外窗的共同谱

对 $p=1-t/R^2,\ \Re t>0,\ |q|<1$ 的内窗，$h_R=L_R b_R(p,q)$。由[角带计算 (4)](packet.md)同样的楔换元，$U_R(-i\pi/2)h_R=\eta$，$\eta=\Psi(i(1-q),it,0)$。由闭带酉 (2) 和双角窗 (2)，
$$
             h_R\longrightarrow e^{Q_y/2}\eta\qquad\text{强}.     \tag{4}
$$
事实上每个弱聚点由 $e^{-Q_y/2}$ 的单射性唯一决定，范数已有极限。外窗按[互补角窗](sphere/pair.md)取 $L_R$ 后直接是 $U_R(-i\pi/2)^*\eta'$，强趋 $e^{-Q_y/2}\eta'$。真空分量由磁奇性为零。故两边任意两槽都可用 (2)，角谱包括全部径向后代。参数在内紧集上也成立，因全纯向量的共同局部界给等度连续性。导数由 Cauchy 公式取得。

特别对 $q=0,\ t>0$，第 $m$ 项权为 $(1-t/R^2)^{2m}K_X(R)\gamma_m(X_R)$，$m\ge0$。右侧 $b$ 分布由[频带下盖](packet.md#频带下盖)末式取 $P(u)=e^{-tu}$ 给出。在任意正紧带去指数得到 (1)，其中热窗向量在正轴范数连续，亦可用内窗的 $q$ 余量给指数支配。结合[角上盖 (3)](packet.md)可将 (1) 的绝对值换成任意固定正幂。对数则可用 02 [逆权和 (1)](../20261211-ising-c4-02-entropy/front/neighbor.md)的第二行及一致可积性。后一断言同样逐半径成立。

**核验范围。** 核对了顺时针角号、两份光坐标、平移中倍数 $R^2$ 和 (2) 的稠密逼近。局域性与模论前提留在所引稿。逐格总误差消失不强迫上盖和实际值相等。
