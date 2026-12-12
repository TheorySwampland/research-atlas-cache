# 一串二值观测的二阶得分只剩二次项

采用[试验 (1)–(2)](coin.md)和[矩与导数 (1)、(3)](coin-moment.md)。$m=\lfloor R^\theta\rfloor$，$4\beta<\theta<3$。以
$$
       L_s=dQ_{R,m;s}/d\Pi_m,\qquad
         J_R(v)=\partial_s^2\log L_s(v)|_{s=0}
$$
记相对密度和二阶得分。$L'_0=0$，所有状态概率严格正，因此 $J_R=L''_0/L_0$。写 $W_2(v)=\sum_{i<j}v_iv_j$，$\Gamma=2\kappa^2 l^2 M'(0)^2$。

## 结论

对任一固定实数 $p\ge2$，
$$
 \boxed{\begin{aligned}
    \|L_0-1\|_{L^p(\Pi_m)}&=O_p(m/R^3),\\
    \|J_R-2\Gamma b(R)^2 W_2\|_{L^p(\Pi_m)}
                                  &=o_p(m b(R)^2),\\
    E_{Q_{R,m;0}}J_R^2
                 &=(2\Gamma^2+o(1))m^2 b(R)^4 .
 \end{aligned}}                                                     \tag{1}
$$
下标 $p$ 只表常数可依赖所取幂。特别地，无需所有实位移上一致的局部极限定理便能检测二次放大。$J_R$ 在 $Q_{R,m;0}$ 下的均值恰为零。

## 正交展开

设 $W_k(v)=\sum_{|S|=k}\prod_{i\in S}v_i$。条件独立与整体翻号对称给
$$
       L_s(v)=1+\sum_{2\le k\le m,\ k\ {\rm even}}
                       a_k(s)W_k(v),\qquad a_k(s)=E C_R(s)^k .
$$
$\|W_k\|_{L^2(\Pi_m)}^2=\binom mk$。对任一固定 $p\ge2$ 还有
$$
                 \|W_k\|_{L^p(\Pi_m)}
                      \le C_p^k(m/k)^{k/2}.
$$
为直接验证，取 $r=\tfrac12\sqrt{k/m}$，对 $\prod_i(1+zv_i)$ 在 $|z|=r$ 作 Cauchy 系数提取。每个因子的 $p$ 次矩至多 $1+C_p r^2$，因符号平均消去一次项。取乘积和 $p$ 次根，乘 $r^{-k}$ 即可。

由[局部矩 (1)](coin-moment.md)，$|a_k(0)|\le C^k(k/R^3)^{k/2}$。代入并求和即得 (1) 首行。另有逐状态的
$$
        L_0(v)\ge
        \exp\left(\tfrac m2 E\log(1-C_R(0)^2)\right)
                     \ge e^{-Cm/R^3}.                              \tag{2}
$$
第一步由 Jensen 与对称性，第二步用 $|C_R(0)|\le1/2$ 和二阶矩。

## 两次微分

将[试验 (5)](coin.md)写成 $C_R=\widetilde C_R+D_R$。$D_R$ 的两个确定系数在零点都为零，故二阶微分至多留下两个 $A_R$。对 $k\ge4$，由[局部矩 (3)](coin-moment.md)及 $M$ 的两阶微分界，
$$
            |a_k''(0)|\le C^k(k+\log R)^{C_0}
                    \sum_{j=0}^2 (k/R^3)^{(k-j)/2} b(R)^j .
$$
于是
$$
 \begin{aligned}
  \left\|\sum_{k\ge4,\ k\ {\rm even}} a_k''(0)W_k
                   \right\|_{L^p(\Pi_m)}
       &\le C_p (1+\log R)^{C_0}
                    (m/R^3)^2(1+R^{3/2}b(R))^2\\
       &=o(m b(R)^2).
 \end{aligned}
$$
这里使用 $m/R^3$ 按固定正幂趋零。

在 $k=2$，对所有 $s$ 有 $E[\widetilde C_R(s)D_R(s)]=0$。因为 $\widetilde H_s$ 是独立两层各自中心化量的乘积之和，与每个单层量正交。第一项 $E\widetilde C_R^2$ 的二阶导数至多 $C R^{-3}(1+\log R)^{C_0}$。又
$$
 \begin{aligned}
  \partial_s^2|_0 E D_R(s)^2
    &=2\kappa^2 M'(0)^2\, E(A_R(X)-A_R(Y))^2\\
    &=4\kappa^2 M'(0)^2\,[l^2+o(1)]\,b(R)^2 .
 \end{aligned}
$$
最后一步用独立性和双缓冲平滑。故 $a_2''(0)=(2\Gamma+o(1))b(R)^2$。以上已得 (1) 第二行中 $J_R$ 换成 $L''_0$ 的版本。由 (2) 与首行，$L_0^{-1}-1$ 在每个固定有限幂下趋零，再用 Hölder 便可除 $L_0$。最后用 $\binom m2/m^2\to1/2$ 以及首行在二次范数趋零，得到 (1)。

## 熵的次数

在每个固定的 $R,m$ 上，串空间有限，密度在零点附近光滑，故
$$
       \lim_{s\to0}\frac{D_{\rm KL}(Q_{R,m;s}\Vert Q_{R,m;0})}{s^4}
                        =\tfrac18 E_{Q_{R,m;0}}J_R^2.               \tag{3}
$$
反方向相同。此式先取小参数极限，再取大域。它没有对[试验 (2)](coin.md)同时变化的 $s_R$ 做余项一致断言。后一路极限由该稿的总变差另行给出。这里收费的是隐藏位置和三份真实场后仅留二值串的分布，和 t179 [反向双层压强](../../20261211-scale-information/relative/curvature.md)中的白报告双密度重权不同。
