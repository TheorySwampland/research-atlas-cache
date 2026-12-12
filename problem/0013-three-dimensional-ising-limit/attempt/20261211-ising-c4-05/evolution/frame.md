# 真实平面单点能量内的应力质量谱和联络

**ising-c4-05，条件证明。** 用[单点 Hilbert 空间](../energy/potential.md)、[法向能量](../energy/normal.md)、[远端响应 (2)](../energy/profile.md)、[平方标定 (8)](../energy/square.md)、t13t 的[质量谱 (4)–(7)](../../20261211-conformal-locality/choice/comparison/mass.md)、[刚体通量 (8)](../../20261211-conformal-locality/choice/comparison/flux.md)及其输入。固定任一真实磁切线。无需伸缩平均。

在复化的 $\mathcal H_0$ 内，$v_0(F)$ 的 Gram 型是 $e_0(F,G)$，内积对第二槽线性。把正高度 $t$ 的应力点 $O(x,t)$ 送入此空间，记
$$
 V_O(p,t)=\int e^{-ip\cdot x}v_0(O(x,t))\,d^2x .
$$
$O$ 可取 $T_{ij}$（以下简写 $ij$）和 $\Theta$。令 $k=|p|>0$，$n=p/k=(\cos\theta,\sin\theta)$，$\ell=(-\sin\theta,\cos\theta)$，$\lambda=\sqrt{k^2+m^2}$，$e_t=e^{-t\lambda}$。$m$ 是质量，$d\rho_j$ 是质量谱稿的两份正测度。定义
$$
    \mathcal K=L^2(d\rho_0/2)\oplus
               L^2(d\rho_2/2)\oplus L^2(d\rho_2/2).
$$
三个槽依次为迹、纵向剪切和交叉剪切。下标 $0$ 于 $U_{0,\mathrm{tr}}$ 中表示水平动量零。

## 结论

有从 $\mathcal K$ 到 **同一** $\mathcal H_0$ 的等距映射 $U_p$，满足
$$
 \boxed{\begin{aligned}
     V_\Theta(p,t)&=U_p(m^2 e_t,0,0),\\
     Z(p,t):=V_{33}(p,t)/k^2&=U_p(-e_t/2,e_t,0),\\
     Y(p,t):=iV_{\ell3}(p,t)/k&=U_p(0,0,m e_t),\\
     Q_t&=U_{0,\mathrm{tr}}(e^{-tm}).
 \end{aligned}}                                                     \tag{1}
$$
$Q_t$ 是[单点能量稿 (1)](../energy/potential.md)中二次权的向量。后一个等距映射的定义域仅为迹槽。$U_p$ 在 $p\ne0$ 强连续，迹槽连续到 $p=0$。

取前三行的右端输入及其有限个光滑系数线性组合 $a(p)$，$\Phi(p)=U_pa(p)$ 连续可微。令 $J(a_0,a_1,a_2)=(0,-a_2,a_1)$。有
$$
 \boxed{\qquad
      U_p^*\,d\Phi
          =d a+\frac{2m}{\lambda}J a\,d\theta .
       \qquad}                                                       \tag{2}
$$
这给沿半径的零联络和沿角度的矩阵。尤其迹槽在本标架内没有一阶转动项。还不能由此认定迹槽在 $\mathcal H_0$ 中为常值。未作出 $dU_p$ 为有界算子的声明。

## 正则性和 Gram 核

由平方标定的点壳上盖，$\|v_0(O(x,t))\|\lesssim t^{-9/2}(1+|x|/t)^{-3}$，故 $V_O$ 绝对收敛。在半径 $R\gg t$ 的光滑环上，对任一上盖一的权，积分向量的范数至多
$$
                      C t^{\kappa-1}R^{-3/2-\kappa}
$$
由远端响应稿 (2) 先将 $R$ 作单位，再作平方标定。该处单层上盖只用权的上确界。由此对 $p$ 一阶导数在二幂环上的向量费用至多 $C_t R^{-1/2-\kappa}$。对步长 $h$ 的导数差再乘 $\min(2,R|h|)$ 的固定倍，故 $V_O$ 对水平动量为 $C^{1,1/2+\kappa}$，这里取 $0<\kappa<1/2$。各界在正高度紧段上一致。

令
$$
 C_{FG}(x;s,t)=\langle u_{F(0,s)},u_{G(x,t)}\rangle_{L^2(\pi)},
 \qquad
 K_{FG}(p;s,t)=\langle V_F(p,s),V_G(p,t)\rangle .
$$
$u$ 是给定平面后的预测，$F,G$ 先取实应力分量。由平面反射、平移及总能量公式，若 $A$ 为正时间生成元，
$$
 \begin{aligned}
 \int e_0(F(-y,s),G(x-y,t))\,d^2y
   &=\langle u_{F(0,s)},A u_{G(x,t)}\rangle,\\
 K_{FG}&=-\partial_t\widehat C_{FG}.
 \end{aligned}                                                       \tag{3}
$$
确实对 $x$ 变换后左边即两个 $\mathcal H_0$ 向量的内积。点壳在两正高度间分隔，故可以对高度导数用真实应力分离核。质量谱稿 (7) 给三个范数，其中 $C_{\ell3,\ell3}$ 已含反射负号。$V_{\ell3}$ 与另两者由关于 $n$ 轴的反射正交。另由质量谱稿 (4) 取迹，在正时间分离处 $|p|^2+p_3^2=-m^2$，得
$$
    \widehat C_{\Theta,33}
        =-\frac{k^2}{2}\int\frac{m^2}{2\lambda}e_{s+t}\,d\rho_0(m).
$$
这正是 (1) 前三行的全部 Gram 型，$\widehat C$ 对应的是同一 $\mathcal K$ 内积在第二槽再乘 $1/\lambda$。$d\rho_j([0,M])\le C M$，故无零质量原子。固定 $p$ 下这些输入在 $\mathcal K$ 中全体，依次对三个槽应用 Laplace 唯一性即可。因此存在唯一等距 $U_p$。当 $p\to p_0\ne0$，这些输入及其像两侧各自连续，由稠密性和等距得强连续。仅用首槽同理给 $U_{0,\mathrm{tr}}$。

还可在任一 $p$ 直接抽出迹槽，
$$
   U_{p,\mathrm{tr}}e_t
        =\int_0^\infty \frac{\sinh(ak)}{k}\,V_\Theta(p,t+a)\,da.
                                                                    \tag{4}
$$
$k=0$ 时系数用 $a$。对 $a\ge1$，由谱上盖及 $\lambda-k\gtrsim\min(m,m^2/k)$，有
$$
     e^{ak}\|V_\Theta(p,t+a)\|
                 \le C(a^{-5/2}+k^{5/4}a^{-5/4}).
$$
乘 $\min(a,1/k)$ 得局部关于 $p$ 一致的可积上盖。故可用 $\int_0^\infty e^{-a\lambda}\sinh(ak)\,da/k=m^{-2}$。在 $p=0$ 由单点能量稿的二次守恒，(4) 恰是 $Q_t$。

## 仿射位移给出一阶导数

令 $B_j=L_{x_j}$，$j=1,2$ 为水平指标。刚体速度为 $(v_3,v_j)=(x_j,-t)$，令 $S_j$ 是张量指标转动的负导数，故 $S_j\Theta=0$，$S_j T_{33}=2T_{j3}$。有
$$
 B_j u_{G(x,t)}
       =x_j A u_{G(x,t)}+t\partial_{x_j}u_{G(x,t)}
                             +u_{(S_jG)(x,t)} .
$$
可在固定正高度的壳上对刚体变换作差商，或先用紧支光滑磁柱逼近壳代表。后一种办法中用刚体式测试另一侧的平滑磁柱，把角导数移到另一侧，再以对称性传递。点壳随刚体搬运后仍代表搬运的应力分量，因为检测支撑与该点分离。对位置的导数按分离内积核微分，范数差商有极限。左侧由刚体通量的固定层估计及一致正幂误差传递。

在 (3) 第一行的左端乘 $y_j$，恢复 $B_j$ 的矩阵元。左边对 $x$ 变换后是 $i\langle\partial_{p_j}V_F,V_G\rangle$，右边是 $i\partial_{p_j}K_{FG}+it p_j\widehat C_{FG}+\widehat C_{F,S_jG}$。加权变换可在分布中取，因 $|y|v_0(F(-y,s))$ 为平方可积，另一份范数可积，随后由连续性逐点恢复。于是
$$
     \langle V_F,\partial_{p_j} V_G\rangle
              =-t p_j\widehat C_{FG}+i\widehat C_{F,S_jG}.          \tag{5}
$$
用在变动指标 $\ell$ 时，(5) 本身先把 $\ell$ 固定，另加其导数项。

对 $F=T_{33},\Theta$，由水平反射及正高度的守恒有
$$
          \widehat C_{F,j3}=-i\,p_j K_{F,33}/k^2 .
$$
这恰好在 (5) 取 $G=T_{33}$ 时消去 $k^{-2}$ 的导数。于是 $V_\Theta,Z$ 两行之间的导数配对全来自 $d e_t=-t e_t p\cdot dp/\lambda$，径向与 $Y$ 的配对由反射为零。对 $Y$ 自身的径向导数，$Y/i$ 在反射 $n\mapsto -n$ 的水平坐标下由实读数变换而来，故同方向的径向内积实。为核对两个不同高度，取 $n=e_1,\ell=e_2$。有 $S_1 T_{23}=T_{21}$，由守恒得 $\widehat C_{23,21}=-i K_{23,23}/k$。代入 (5) 正好消去 $1/k$ 的导数。角导数与自身的配对由关于 $n$ 轴反射为零。

最后由 (5) 对 $Y$ 与 $Z$ 取角导数，得
$$
  \langle Y(p,s),\partial_\theta Z(p,t)\rangle
       =\frac{2}{k^2}\widehat C_{\ell3,\ell3}
       =\int\frac{2m^2}{\lambda}e_{s+t}\,\frac{d\rho_2}{2}.
$$
$Y$ 与 $V_\Theta$ 的对应项为零，反向配对用零内积的导数即可。由三个槽的稠密性得到 (2)。

## 曲率给出的下盖

在 $p\ne0$ 令 $P_p=U_pU_p^*$，$N_i=(1-P_p)\partial_{p_i}\Phi$。则
$$
 \boxed{\quad
    2i\,\operatorname{Im}\langle N_1,N_2\rangle
          =\left\langle a,-\frac{2m}{\lambda^3}J a\right\rangle,
    \qquad
    \sum_i\|N_i\|^2\ge
          \left|\left\langle a,\frac{2m}{\lambda^3}J a\right\rangle\right|.
   \quad}                                                           \tag{6}
$$
确实对 $\langle\Phi,d\Phi\rangle=\langle a,da+(2m/\lambda)J a\,d\theta\rangle$ 作外导数。两边扣去切向导数相配的项，剩下 $d[(2m/\lambda)J\,d\theta]=-(2m/\lambda^3)J\,dp_1\wedge dp_2$。左侧可先按分布求导再用 $C^1$ 正则性，亦可在紧片磨光后传递。

举例取 $\Phi=Z+iY$，(6) 右端为 $\int 4m^2e_{2t}\lambda^{-3} d\rho_2/2$。当 $k=1$ 且 $t$ 趋零，按质量谱稿 (6) 后的固定倍率剪切下盖及质量上盖，此量与 $\log(1/t)$ 同阶。此下盖即使迹槽为零也存在。单靠 (2) 仍缺不同水平动量的完整 Gram 核。
