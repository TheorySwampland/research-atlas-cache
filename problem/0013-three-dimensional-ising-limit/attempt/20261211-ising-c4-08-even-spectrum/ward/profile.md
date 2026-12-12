# 二次增长的剖面与截锥对偶

本页以[二阶矩识别](equality.md)为候选前提。区域 $W_g$ 仍由 [cut (1)](../cut.md) 定义，取不等式集合的内部。允许任意实连续剖面
$$
                         |g(y)|\le C(1+y^2).
$$
这些区域均非空，因 $g$ 被正曲率抛物线从上盖住。记 $j_W(u,v,y)=(-u,-v,y)$。

**结论。** 在[增广网](algebra.md)中有
$$
 \begin{gathered}
   H_g=b\int g(Y+z)\mu(dz),\qquad U_g=e^{iH_g},\\
   \mathcal M(W_g)=U_g\mathcal M(W)U_g^*,\qquad
   \Delta_g^{-is/(2\pi)}=U_{(1-e^s)g}e^{isB},                         \tag{1}\\
   \mathcal M(W_g)'=\mathcal M(j_W W_{-g}),\qquad
   U_f\mathcal M(W_g)U_f^*=\mathcal M(W_{g+f}).                        \tag{2}
 \end{gathered}
$$
其中 $H_g$ 是强交换表示中的实乘子，$b=0$ 处取零。其绝对值至多为 $C(b+Q)$。可将 $\mu$ 实现为交换表示中的标量概率核，用可数稠密的 $C_0$ 测试表和逐点 Riesz 表示即可。总质量和二阶矩用 [measure](measure.md) 的可数单调截断。由[二阶矩识别](equality.md)，$\mu$ 的二阶矩为 $h$，故二次上盖下逐点收敛的剖面给 $U_g$ 的强收敛。各 $U_g$ 交换，且 $U_g U_f=U_{g+f}$。一旦代数公式成立，模群公式由 $U_g\Omega=\Omega$、推进齐次性得出，第一条 (2) 用 $J_W U_g J_W=U_{-g}$ 和楔对偶，第二条用乘法公式。

这里 $j_W W_{-g}$ 正是 $W_g$ 类空补的内部。确实对 $u>0$，内补条件为在所有 $z$ 上保持 $v-(y-z)^2/(2u)\le g(z)$ 的内部。充分性由任何从 $W_g$ 来的未来曲线跨越 $u=0$ 时的 $v$ 必须在 $g$ 之上。必要性可令 $W_g$ 的点趋近任一 $(0,g(z),z)$，因 $\mathcal L_\delta g(z)\to g(z)$，后者由连续性及二次增长界控制远端。若 $u<0$，在此点与 $u=0$ 之间选一张充分接近零的面，固定横坐标而取足够大 $v$ 即有 $W_g$ 中的严格未来点。故内补仅在 $u>0$。

## 代数公式

对光滑有界剖面已由 [measure (1)](measure.md) 成立。对有界连续 $g$ 可用上下两列有界光滑剖面夹住，在 $[-j,j]$ 上误差小于 $1/j$，区间外逐步切换到上下常数，保留全轴统一界。区域包含的方向与剖面序相反。以下反复使用同一夹逼。若 $g^-_j\le g\le g^+_j$，且两侧剖面均已有 (1)，$U_{g^\pm_j}\to U_g$ 及其伴随强收敛，则对 $A\in\mathcal M(W)$，
$$
    U_{g^+_j} A U_{g^+_j}^*\in\mathcal M(W_g).
$$
反过来对 $A\in\mathcal M(W_g)$，
$$
     U_{g^-_j}^* A U_{g^-_j}\in\mathcal M(W).
$$
两式取强极限即证 (1)。光滑化可先在 $[-j-1,j+1]$ 上统一逼近再加减误差，过渡区作凸组合。

对 $g=c y^2+f$，$c>0$，$f$ 有界连续，[algebra 的抛物线生成](algebra.md#与抛物线强对易) 只用几何包含和内菱形，故 $\mathcal M(W_g)=e^{ic Q}\mathcal M(W_f)e^{-ic Q}$。按 $h=\kappa$，$e^{ic Q}=U_{c y^2}$，因而也有 (1)。

若 $0\le g\le C(1+y^2)$，取非负光滑紧支截断 $\chi_j\uparrow1$，在 $[-j,j]$ 上等于一。以
$$
        g^-_j=g\chi_j,\qquad g^+_j=g\chi_j+C(1+y^2)(1-\chi_j)
$$
夹逼即可。加减常数用几何平移，故所有有下界剖面均有 (1)。

现证 $-g$，仍取 $g\ge0$。$W_{-g\chi_j}$ 递增耗尽 $W_{-g}$。事实上在任意紧含的菱形及其小邻域中，$u<0$ 有正余量，$v+(y-z)^2/(-2u)$ 在 $|z|$ 足够大时一致为正，而紧 $z$ 集上最终 $g\chi_j=g$。因此
$$
 \begin{aligned}
  \mathcal M(W_{-g})
      &=\bigvee_j U_{-g\chi_j}\mathcal M(W)U_{-g\chi_j}^*\\
      &=J_W\left(\bigcap_j\mathcal M(W_{g\chi_j})\right)'J_W
          \ \subset\ J_W\mathcal M(W_g)'J_W
               =U_{-g}\mathcal M(W)U_{-g}^* .
 \end{aligned}
$$
反向包含由第一行取强极限。故有上界的所有剖面也有 (1)。最后对于一般 $g$，取 $g\chi_j\pm C(1+y^2)(1-\chi_j)$，分别有下界和上界，夹逼得证。

## 凸剖面是楔交

若 $g$ 凸，则
$$
   \boxed{\quad
       \mathcal M(W_g)=
           \bigcap_{\ell\ {\rm affine},\ \ell\le g}\mathcal M(W_\ell).
       \quad}                                                       \tag{3}
$$
$\ell(y)=c+\beta y$ 时 $W_\ell$ 是把 $W$ 作零旋转再沿 $v$ 平移所得的楔，$H_\ell=cb+\beta bY$。为证 (3)，在 $W_{-g}$ 的内点 $(u,v,y)$ 取 $d=-u$。函数 $g(z)+(y-z)^2/(2d)$ 有唯一极小点 $z_0$，因为 $g$ 有仿射下盖。取过 $z_0$、斜率 $(y-z_0)/d$ 的仿射支撑线 $\ell\le g$。它给同一极小点和极小值，所以内点在 $W_{-\ell}$ 内。对任一紧含菱形，把其下顶向过去微移一点再作这一选择，整个菱形都在 $W_{-\ell}$ 内，因在 $u<0$ 以内向未来移动保持该楔的不等式。按 (1) 的内菱形定义，$\mathcal M(W_{-g})$ 即是各 $\mathcal M(W_{-\ell})$ 的并生成的代数。取交换子再用 (2) 即得 (3)。

特别地，对 $g=cy^2$，(3) 给增广截锥的内核代数恰为所有上述外楔交。若只知道 $\kappa\le h$，有界逼近的交可能比增广截锥本身大，不能借用 (3) 回头论证 [equality](equality.md)。

## 菱形

开菱形 $Q_0=I^+(x_-)\cap I^-(x_+)$ 的两顶严格类时分离。对每个未来零方向 $n$ 取
$$
           C_n=I^+(x_-)\cap\{x:n\cdot x<n\cdot x_+\}.
$$
这是平移换轴后的正抛物线截锥。于是
$$
                  \mathcal C(Q_0)=\bigcap_n\mathcal M(C_n).           \tag{4}
$$
左侧为 [algebra (1)](algebra.md) 的楔交。事实上 $Q_0\subset C_n$，故 (3) 中每个外楔都含 $Q_0$。若只在边界触及 $\bar Q_0$，将楔向外平移任意小量使其严格包含 $\bar Q_0$，再用平移强连续性即可。于是左侧含于右侧。反过来，任何严格包含 $\bar Q_0$ 的楔都由两条不等式 $n\cdot x<c$、$m\cdot x>d$ 给出，$n,m$ 是两个不同的未来零方向。由 $c>n\cdot x_+$、$d<m\cdot x_-$，此楔包含 $C_n$，故右侧也含于左侧。

式 (4) 是代数的交。它未将代数交的实空间与实空间的交等同。
