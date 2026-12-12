# 分离法向交换差严格低于一次能量

**第三批，候选条件证明。** 固定任一实际切线，采用 t16x [分离应力 (2)、(6)](../../20261211-ising-kac-fold/path/separated.md)、[小时条件矩 (1)](../../20261211-ising-kac-fold/path/clock.md)、[紧片加权 (1)](../../20261211-ising-kac-fold/path/localized.md)，以及本端[真空势 (8)](../boost/potential.md)所用的应力守恒。均保留其所列前提。此处加强分离应力稿的上盖。设 $1<p<\min(3/2,p_{\rm wall})$，$\rho=3-2p$，$P_s=e^{-sA}$，$L_f=D^* fD$。参考 $H$ 取一枚固定正高度磁窗，面律 $\pi$，标记 $M=M^H$。内积右线性。

## 远梯度

若 $g$ 实光滑紧支，$E$ 为与其支撑有正距的紧集，置
$$
 U_{ij}(g,t)=E[T_{ij}^E(g,t)\mid\xi],\qquad
 Z_{g,t}(Y)=D_Y U_{33}(g,t).
$$
在 $E$ 上，有极限 $Z_g$ 满足
$$
 \boxed{\quad
    \|Z_g\|_\infty\le C\|g\|_{C^2},\qquad
    \|Z_{g,t}-Z_g\|_\infty\le C\, t^{p-1}\|g\|_{C^2},
                             \qquad 0<t\le1 .
 \quad}                                                            \tag{1}
$$
范数在 $\mathbf1_E\pi M$ 下，常数可依赖共同支撑和正间距。

确实，固定充分小的 $t_0>0$。在正高度的任一紧段，两次分离守恒给
$$
 \partial_t^2 Z_{g,t}
     =\sum_{i,j=1}^2 D U_{ij}(\partial_i\partial_jg,t).
$$
这是标记二次空间中的等式。可先在较低正高度留下共同平移余量，把守恒用于任意有界底面测试，再用该段传递给出各阶生成元图中的微分。$Z_{g,t_0}$ 及一阶导数有确定上盖 $C\|g\|_\infty$，由正高度点壳及其导数的有界代表和[单梯度比较](../energy/rank.md)。对右边用分离应力稿 (6)，得确定上盖 $C\|g\|_{C^2}t^{p-3}$。这里 $t^{-2}$ 是小应力片数，每片的强度为 $O(t^{-1})$，投到其附近侧顶壁另有 $O(t^p)$。

从 $t_0$ 向下积分两次，
$$
    Z_{g,t}=Z_{g,t_0}+(t-t_0)\partial_t Z_{g,t_0}
                  +\int_t^{t_0}(r-t)\partial_r^2 Z_{g,r}\,dr .
$$
在 $t=0$ 可取极限，差的上盖为
$C\|g\|_{C^2}(t+\int_0^t r^{p-2}dr+t\int_t^{t_0} r^{p-3}dr)$。先在二次空间积分，确定上盖按共同可测版本及 Fubini 传递即可。故得 (1)，极限与分离应力稿的二次极限相同。全程只对离开 $E$ 的片求位置导数。

## 能带

取 $f,g$ 光滑紧支，支撑互隔，$C_{f,g}=[L_g,L_f]$ 按弱配对解释。对任意 $\delta>0$，
$$
 \boxed{\qquad
   \|C_{f,g}P_s\|_{2\to2}\le C_{f,g,\delta}s^{-(1+\rho)/2-\delta},
     \qquad
   \|C_{f,g}\mathbf1_{[0,N]}(A)\|_{2\to2}
                 \le C_{f,g,\delta}N^{(1+\rho)/2+\delta}.
 \qquad}                                                           \tag{2}
$$
$0<s\le1$，$N\ge1$。特别 $(1+\rho)/2=2-p<1$。

确实由分离应力稿 (2) 有真向量
$$
       C_{f,g}u=2\int(f Z_g-g Z_f)D u\,dM,\qquad u=P_s w .
$$
对包含两片的紧集 $E_*$，用 (1) 和记录内 Cauchy，得
$$
       \|C_{f,g}u\|^2\le C E_\pi\left[M(E_*)\int_{E_*}|D u|^2\,dM\right].
$$
由小时条件矩和紧片加权，右边至多 $C_m s^{-1-\rho-2/m}\|w\|_2^2$。取 $m$ 充分大，再对谱带取 $s=1/N$，得 (2)。这里只借用分离应力稿的作用式和单层上盖，确定界 (1) 不用其单次高度积分估计。

对任意 $u,w\in\operatorname{Dom}\sqrt A$，真向量公式右边与 $w$ 的配对仍有延拓
$$
    |2E_\pi\int \bar w(f Z_g-g Z_f) D u\,dM|
    \le C\|A^{1/2}u\|
        \left[s^{1-\rho}
          \big(\|A^{1/2}w\|^2+s^{-1}\|w\|^2\big)\right]^{1/2}.
                                                                    \tag{3}
$$
确实先在联合空间用 Cauchy，再以小时条件矩稿 (2) 处理 $M(E_*)|w|^2$。因而在两槽同为 $O(N)$ 能量的弱配对里无需 (2) 的额外小幂。延拓指配对连续，不在这里断言逐项乘积 $L_g L_f$ 有同一算子域。
