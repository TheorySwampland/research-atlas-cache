# 有限纵窗以角平均逼近整条光线

ising-max-03，Lacia。2026-12-12 UTC。题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的任一实际磁切线。数学候选。采用 t16w [角窗与慢纵窗 (1)][radon]（Git blob `1a9e97b77345`，只用第一节）、[慢纵窗 (1)、(3)][slow]（`64a785d5de4f`）、[带间次数 (2)][split]（`f1e0d1873724`）和 07 [角频尾 (1)–(4)][angle]（`027ba1cd415c`）及各自所列候选前提。常数的多项式依赖见[两根轴 (5)](turn.md)（`fc930ba0`）。本页的角变量指空间转动，采用 $2ab=M^2+k^2$ 系数。物理时间能量为 $D$。

目标是允许把**有限参数**的光线酉用在能量有限的外部态检验。单纯对生成元作近似会在截断的抛物线矩上失去一阶。下述估计让角积分只碰初始向量，另一个测试槽可随角度和光线参数任意变化。

## 负图的角平均

设 $P_{\theta,A,B}=\mathbf1_{a_\theta\le A,\ b_\theta\le B}$，$a_\theta,b_\theta$ 是标架转过 $\theta$ 后的两个光向动量。取固定实紧支光滑 $\chi$，在零附近为一，$g$ 是实 Schwartz 函数，$\widehat g$ 光滑且支在 $1\le |q|\le2$。给 $r\ge2$，令 $g_r(y)=r g(y/r)$。记
$$
 \begin{split}
       H_\theta&=H_{n_\theta,g_r},\qquad
       R_{\theta,N}(F)=\int T^{(\theta)}_{vv}(0,v,y)F(v/N,y)\,dv\,dy,\\
       J_{\theta,N}&=R_{\theta,N}(\chi\otimes g_r) .
 \end{split}
$$
$N\ge2$ 是纵长，$n_\theta$ 的时间分量为 $1/\sqrt2$。有绝对 $c>0$ 和有限 $K$，对每个固定 $D_0$、$D\le D_0$ 的单位向量 $z$ 和 $B\ge1$，
$$
 \boxed{\quad
   \left(\int_{S^1}\!
      \left\|(1+a_\theta)^{-1/2}\mathbf1_{b_\theta\le B}
                (J_{\theta,N}-H_\theta)z\right\|^2d\theta\right)^{1/2}
            \le C_{D_0}(1+B+r)^K N^{-c}.
       \quad}                                                       \tag{1}
$$
左边是带上型作用在一枚输入后的反对偶范数。$C_{D_0}$ 亦可取为固定多项式。$\chi,g$ 保持给定。不用静止自旋控制。$z$ 可随 $N,r$ 及切线变化，不可先随 $\theta$ 变化。

由慢纵窗两稿，
$$
 \|P_{\theta,A,B} R_{\theta,N}(F)P_{\theta,A,B}\|
              \le C (1+B)^m A^{3/7}\,\mathcal P(F),\qquad A,B\ge1, \tag{2}
$$
$\mathcal P$ 为固定的 Schwartz 半范数。确实单位盒的证明只用固定次导数，平移后压缩范数不变，分割再加总即可。大于 $A$ 的 $a_\theta$ 输出，对固定低带输入，按二幂求和在 (1) 付 $C(1+B+r+D_0)^m A^{-1/14}$，指数 $m$ 可加大。对 $H_\theta$ 本身直接用 $b_\theta$ 上盖即可。

## 反做一次剪切

在共同能带 $D\le E$，$E\ge1$，采用 Fourier 反演
$h(y)=(2\pi)^{-1}\int e^{iqy}\widehat h(q)dq$。置
$$
   \widehat f_t(q)=\frac{|q|}{2\pi}\widehat\chi(-qt)\widehat g_r(q).
$$
于是
$$
   \int f_t(y-t\xi)\,dt=\chi(\xi)g_r(y),\qquad
                   \int f_t(y)\,dt=g_r(y) .                        \tag{3}
$$
令 $L_\theta(h)$ 为 t16w 角窗稿的零旋转，固定对向轴并将 $n_\theta$ 换为 $n_\theta+h e_\theta+h^2\bar n_\theta/2$。在该能带之间有
$$
    J_{\theta,N}
       =\int \operatorname{Ad}U(L_\theta(t/N)) H_{n_\theta,f_t}\,dt
                         +O((1+r+E)^{K_0} N^{-1}) .                \tag{4}
$$
此处和下文的 $K_j$ 是固定有限数。说明该稿 (1) 的统一用法。$f_t$ 的横频在 $r^{-1}\le |q|\le 2r^{-1}$。每一固定次半范数、每一固定次 $t$ 导数以及乘任意固定次的 $t$ 权，都有 $r$ 的多项式上盖，并可再乘 $(1+|t|)^{-j}$，用 $\widehat\chi$ 的快降。取 $|t|\le N^{1/4}$ 的光滑截断，原式两侧的删尾由 (2) 和荷的 $b$ 上盖为任意预定 $N$ 负幂乘多项式成本。在 $|t|\le N^{1/4}$，先取法向 Fourier 窗在 $[-C E,C E]$ 为一、支于两倍区间；然后按角窗稿作换元
$$
 (\lambda,q,t)\longmapsto
   (\lambda,q-\lambda t/N,-qt+\lambda t^2/(2N)).
$$
Jacobian 绝对值为 $|q|$，两种 $q$ 符号各自单值。以 $1/N$ 作一次 Taylor 时任意固定阶 Schwartz 代价只用有限个 $r,E,t$ 的幂，$t$ 的幂由上述衰减支付。因此二阶余项在配对点型前为 $O((1+r+E)^{K_0}/N^2)$，再乘体积 $N$。一次项含 $T_{vv}$ 的部分由 (2) 控制，法向微分付能带多项式。含 $T_{vy}$ 的部分用守恒和离零横频除法，将 $\partial_y$ 换成 $\partial_u T_{vv}$ 与 $\partial_v T_{uv}$，后项移到窗上得 $N^{-1}$，支付点型的纵长。该计算只用整份联合角窗的导数，亦可分可数单位段作乘积 Fourier 展开。主项由 (3) 得到。这样 (4) 不要求 t16w 后段的角速率条件。

## 角差

对横频支在 $r^{-1}\le |q|\le2r^{-1}$ 的 $f$，记 $\mathcal P_*(f)$ 为有限个 Fourier 半范数之和。按[两根轴稿 (5)](turn.md#单轴局域近似的尺度)，$D\le E$ 两带之间有
$$
 \left(\int
    \|\mathbf1_{D\le E}(H_{n_{\theta+h},f}-H_{n_\theta,f})z\|^2
                                                     d\theta\right)^{1/2}
    \le C (1+r+E)^{K_1}\mathcal P_*(f)|h|^{1/8}.                    \tag{5}
$$
只须在纵向的对偶频率上取等于一的共同平台，支撑大小 $O(E)$，故 (5) 不必从法向磨光强收敛推角速度。为说明 $E$ 的次数，前稿多项式论证中可将 $r$ 的大参数处换成 $2+r+E$，最小横频仍至少为其倒数，最大频率与输入能带均为多项式，角间分部、选降频轴和递推次数仍为多项式。有限片覆盖全圆。对 $f_t$ 的复窗分实虚两部即可。

零旋转后时向常数倍为 $1+O((t/N)^2)$，角偏移只依赖 $t/N$，大小为 $O(|t|/N)$，新横轴与旋转标架的差只是一份沿光线的向量。故 (4) 减 $H_\theta$ 用 (3)、(5) 及 Minkowski，在 $D\le E$ 的输出上给 $C(1+r+E)^{K_2} N^{-1/8}$。先取 $A=(1+D_0)N^\epsilon$，$E=2(A+B+D_0)$，$\epsilon$ 充分小，再接 (2) 的高端即得 (1)。

## 同一个误差适用全部有限参数

令 $V_{\theta,s}=e^{isH_\theta}$，$|s|\le s_0$。对每个固定的 $\theta,s$，在相应图槽有
$$
 V_{\theta,s}^*(J_{\theta,N}-H_\theta)V_{\theta,s}
     = J_{\theta,N}-H_\theta+
       R_{\theta,N}\big((\chi(\xi+s g_r(y)/N)-\chi(\xi))g_r(y)\big).
                                                                    \tag{6}
$$
由慢纵窗 (3) 直接得到，Schwartz 横窗先截后以 (2) 和该稿的型界恢复。对约定相反的相位可改 $s$ 的符号。余窗的 $\mathcal P$ 至多 $C_{s_0}(1+r)^{K_3}/N$，由中值公式得到。因此对每个 $\theta$ 有同一个非负数 $e_\theta$ 使
$$
 \boxed{\begin{gathered}
      \|e_\theta\|_{L^2(d\theta)}
                         \le C(1+r+B+D_0)^K N^{-c},\\
     |(J_{\theta,N}-H_\theta)(V_{\theta,s}z,\eta)|
        \le e_\theta \,\|(1+a_\theta)^{1/2}\eta\|,
           \qquad b_\theta\le B\text{ 于 }\eta,\quad |s|\le s_0 .
 \end{gathered}}                                                      \tag{7}
$$
确实在 $b_\theta$ 带上 $V_{\theta,s}^{\pm1}$ 的半阶图上盖至多 $C_{s_0}(1+\sqrt B)$，由 $\Gamma_a(H_\theta)\le C b_\theta$ 及 $g_r'$ 的一致上盖。用 (6) 把酉移到另槽，对初始向量用 (1)，余窗用 (2) 在 $a_\theta$ 上加总即得。此处从未将 (5) 用于随角转动的 $V_{\theta,s}z$。选择 $e_\theta$ 时只需取 (1) 被积范数乘固定图常数，再加余窗的统一上界。

[radon]: ../../20261211-conformal-locality/disk/radon.md
[slow]: ../../20261211-conformal-locality/horizon/slow.md
[split]: ../../20261211-conformal-locality/horizon/split.md
[angle]: ../../20261211-ising-c4-07-radial-comparison/massless/angle.md
