# 横向推进后相对模酉在固定磁波上的全部实导数

Lacia，ising-12。按[两截锥因子](strip.md)、[强插值](lift.md)、[公共倍数](cone/multiple.md)及[闭带相对模酉](exchange/boundary.md)的三维单位键最近邻、临界零场无限自由态实际磁切线、增广网及所列上游工作。后两稿给闭带上的酉极限，另有[一般型极限](exchange/difference.md)。本页在固定磁点的前管波上给出**普通向量**极限，读数可以对实模时间求任意固定阶导数。无需把固定波换成依赖 $R$ 的图逼近。

## 结论

$W$ 为右楔，$D_R$ 为以 $(R,0)$ 为心、半径 $R$ 的开盘所张的菱形，或 06 外正则版。取 $L_R$ 为沿 $y$ 方向把 $t+y$ 乘 $R$ 的推进。记
$$
        B_R=L_R K_W L_R^*,\qquad T_R=L_R K_{D_R} L_R^*,\qquad
        V_R(s)=e^{-isT_R}e^{isB_R},\quad
        V(s)=\exp(i\sinh(s)Q_y/2).
$$
这里 $V_R$ 在实轴上是条带稿 $U_R$ 的伴随。取前管内任一点 $Z$，令 $\eta=\Psi(Z)$ 为普通单磁波。对任意紧实段 $I$ 和任意紧含前管的参数集 $Z\in C$，有共同的 $s$ 复邻域，$V_R(s)\eta$ 在其中全纯，且
$$
 \boxed{\qquad
    \partial_s^j V_R(s)\Psi(Z)\longrightarrow
                  \partial_s^j V(s)\Psi(Z)\qquad(j=0,1,2,\ldots)
       \quad}                                                       \tag{1}
$$
在 $I\times C$ 上一致，允许再对 $Z$ 取任意固定阶导数。只须 $R$ 充分大。特别，
$$
 \boxed{\quad
    e^{-isB_R}(B_R-T_R)e^{isB_R}\eta
                         \longrightarrow \tfrac12\cosh(s)Q_y\eta
                            \quad\text{强}.                        \quad} \tag{2}
$$
此处 $e^{isB_R}\eta$ 在两份生成元的共同域中。在右端所写 $\eta$ 固定，未对随 $R$ 的无界能带检验宣称一致收敛。

## 在条带外侧也保留参数

沿用[强插值 (3)](lift.md#同时属于两份值域的插值)的两份实正矩阵 $D_\pm$。它们范数共同有界。取固定 $\lambda>1$，令 $w$ 在下条带内，$\zeta$ 在 $I$ 的一个充分小复邻域，写
$$
 \begin{aligned}
      W_R(w,\zeta)&=-Z^{-1}
            +\lambda(e^{-w}-e^{-\zeta})D_+
            -\lambda(e^w-e^\zeta)D_- ,\\
      F_R(w,\zeta)&=e^{-(w-\zeta)^2}
                                      \Psi(-W_R(w,\zeta)^{-1}) .
 \end{aligned}                                                     \tag{3}
$$
矩阵用 $u_y,v_y$ 标架。$\Im(-Z^{-1})$ 有共同正余量，故
$\Im(-Z^{-1}-\lambda e^{-\zeta}D_++\lambda e^\zeta D_-)$ 仍有共同正余量。于是[强插值 (2)](lift.md#复杂时间点的一个指数域)同时给两份必要的单方向指数。用闭带相对模酉稿 (3)，
$$
      F_R(\cdot,\zeta)\in V_{\lambda,R}^{\rm ran}
                  \subset U_R\mathscr H,\qquad F_R(\zeta,\zeta)=\eta .
$$
这里 $V_{\lambda,R}^{\rm ran}$ 指该稿中系数加倍为原来 $\lambda$ 倍的两个 Hardy 值域交，$\mathscr H$ 是下条带向量 Hardy 空间。第二个等式在 $\zeta$ 超出闭带时由 (3) 的局部公式理解。$F_R$ 的 Hardy 范数有共同上盖，对 $\zeta,Z$ 全纯，在参数内紧集强收敛到代入 $D_\pm=E_{11}/4$ 的 $F$。这些断言如强插值稿，Gaussian 消去实部无穷端的全部固定指数增长。

令 $M_R$ 为 $U_R$ 的等距乘法。由闭带强伴随收敛及两边的支配收敛，$M_R,M_R^*$ 均强收敛至乘子 $U(w)=\exp(i(e^{-w}-e^w)Q_y/4)$ 及其乘法伴随。后者可由先取双边值乘法的伴随再正交压回 Hardy 空间得到。故
$$
                 G_R(\cdot,\zeta)=M_R^* F_R(\cdot,\zeta)
$$
有同样的强收敛与参数全纯性，且 $U_R(w)G_R(w,\zeta)=F_R(w,\zeta)$。

## 过实边并微分

下半邻域取 $G_R(\zeta,\zeta)$，上半邻域取 $U_R(\bar\zeta)^*\eta$。对每个固定 $R$ 两者的实边都是 $V_R(s)\eta$。具体地，$G_R(w,\zeta)$ 在 $w$ 的上边界为 $U_R(s)^*F_R(s,\zeta)$，因边界酉性成立。右边为连续函数，参数内紧时在紧实段上一致连续。上下两边都有共同 Gaussian 尾乘固定指数的上盖。对 Hardy 函数作双边 Poisson 延拓，在每个固定 $R$ 下即得局部连续至实轴，允许 $\zeta$ 同时移动。这里不必预设 $R$ 一致的边界导数。

于是上下拼成一个全纯函数，仍全纯依赖 $Z$。带内 Hardy 评价给下侧 $C|\Im\zeta|^{-1/2}$ 的共同上盖，上侧有常数上盖。奇性沿横穿实轴的圆周可积。以实段内每个点为心作小圆上的 Cauchy 积分，沿圆周除两个点外均强收敛。故在半小圆盘上一致强收敛，允许所有固定阶导数。取有限覆盖，再对 $Z$ 用 Cauchy 估计。上侧的极限为 $U(\bar\zeta)^*\eta$。在实轴附近它确为 $V(\zeta)\eta$ 的解析延拓，因指数域 (2) 给 $Q_y$ 的小正指数。此即 (1)。

前管波在 $B_R$ 的域中，由固定实 Poincaré 变换对前管的解析作用即可。对每个实 $s$ 考察
$$
    V_R(s+h)\eta
         =e^{-i(s+h)T_R}e^{isB_R}\eta
              +e^{-i(s+h)T_R}e^{isB_R}(e^{ihB_R}-1)\eta .
$$
左边及第二项都可在零处强微分。故 $e^{isB_R}\eta\in\operatorname{Dom}T_R$ 且
$$
        e^{-isB_R}(B_R-T_R)e^{isB_R}\eta
                              =-i V_R(s)^*V_R'(s)\eta .
$$
由 (1) 和实轴酉强收敛即证 (2)。这也给出 $s=0$ 时的结论，右侧为 $Q_y/2$，没有把强预解收敛直接用于未截断的无界函数。

**核验范围。** 已核 (3) 的复参数余量、开盘值域夹逼和强导数所需的普通域。未将 (1) 的高阶导数拆成未经证明存在的混合无界乘积。
