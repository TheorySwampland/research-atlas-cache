# 横质心在内段时的单腿谱转移

采用[共同纵坐标 (1)–(4)](axis.md)、[一次端点消去 (1)–(6)](one.md)及其候选输入。$I<J$ 为两端横窗，$K$ 为紧含于其开间隙的闭区间。以下的 $Y=i\partial_k$ 均在 $b$ 标架。用 $P=H^{(b)}_{1-\chi}$ 限制单磁波的高纵频，仍取实 $\rho$ 在 $[0,R]$ 的邻域为一。$\Psi_\eta$ 均已去真空。

## 结论

固定 $0<b_0<R$，取
$$
     \mathbf1_{\{b_0\le b\le R,\ Y\in K\}}\xi=\xi,\qquad
          \xi\in\mathcal E_r,\qquad \delta<r\le1/2.
$$
$\delta=\beta-1/2$。则[一次消去 (1)–(2)](one.md)及其交换端点版本仍成立，**不必再加任何一侧的光面剖面正下限**。特别对 $f$ 在 $J$ 邻域为仿射的情形，
$$
 \boxed{\quad
    \left|\left\langle\xi,\frac{b\Delta_f}{\epsilon}
                       e^{-\epsilon a_z}\Psi_\eta
                         +\Psi_{\partial_z((D_z f)\eta)}
                    \right\rangle\right|
                \le C\epsilon^\theta\|E^r\xi\|,
       \qquad 0<\theta<\min\{r-\delta,(3-4\beta)/10\}.
         \quad}                                                      \tag{1}
$$
于是 $\xi=w(b)i_1(Y)J_\ell[H(M)]$ 可直接用作测试，其中 $w,i_1$ 在两段内紧支光滑，$H$ 是 Schwartz，$J_\ell$ 为[线段配对 (1)](../shellflux/bridge.md)的标量真空波嵌入。不需要对 $J_\ell H$ 的内部长度先作截断。

还有一个不含 $\Delta_f$ 的精确分解。令 $\eta(y,z)=i_0(y)j(z)$，$\Xi_j=\int j(z)\phi(0,0,z)\Omega\,dz$。存在支在负紧段的光滑纵频窗 $\vartheta$ 及支在正紧段的光滑纵动量窗 $\omega$，只依赖三个横段及 $b_0,R$，使得取
$$
    C_- = T_l,\qquad \widehat l_+(p,y)=\vartheta(p)\overline{i_0(y)}
$$
时有
$$
 \boxed{\quad
         \langle\xi,e^{-\epsilon a_z}\Psi_\eta\rangle
            = \langle C_-\xi,\omega(b)e^{-\epsilon a}\Xi_j\rangle
                    +O_N(\epsilon^N\|E^r\xi\|),\qquad N=0,1,\ldots .
     \quad}                                                         \tag{2}
$$
在 $\epsilon=0$ 两端配对仍有意义，等式精确成立。右端可以取 $\delta/2<p<\min\{(1-\beta)/2,\ r-\delta/2\}$，两槽在 $\mathcal E_p,\mathcal E_{-p}$。

## 横质心的选择

考虑固定外点 $y\in I$。$D_y=b(Y-y)$ 是保持该点的零旋转与平移的生成元。故 $\phi(0,0,y)$ 作为型与 $e^{it D_y}$ 对易。左槽的 $D_y$ 谱在
$$
                [d_0,d_1]\Subset(0,\infty)
$$
内，参数可对 $y$ 一致。取 $\tau_0\in C_c^\infty((0,\infty))$ 在该闭区间的邻域恒一。于是[共同纵坐标 (2)](axis.md)或[一次消去 (3)](one.md#仿射部分的取法)的右槽还可乘 $\tau_0(D_y)$。在 $b'$ 纤维用 $Y'$ 表该槽的横质心，则留下
$$
                 d'_0\le b'(Y'-y)\le d'_1,\qquad d'_0>0 .
$$
由此可在右槽把 $Y'$ 光滑限制到 $J$ 的小邻域，费用在 $\epsilon\downarrow0$ 为任意次快降。具体先在 $Y'$ 上乘邻域内为一的光滑窗 $\omega_0$，其支与 $K$ 相隔正距且在 $K$ 右侧。所丢部分在 $b'$ 有下限时由 $\tau=\epsilon/(2b')$ 的横向热核快降。在 $b'$ 趋零时，所取 $Y'-y\ge d'_0/b'$，故 Gaussian 的上盖至少有因子
$$
                         \exp[-c/(\epsilon b')].
$$
这两个估计均允许乘 $b'$, $Y'$ 的固定多项式及 $\epsilon$ 的固定逆幂。其余乘子有共同上盖或至多多带一个 $Y'$，因为 $G_f$ 有界。对 $b'$ 作二幂分段，上述普通范数费用对 $\epsilon$ 及 $b'\to0,\infty$ 都任意次快降。加 $E^{1/2}$ 后只需逐带的多项式上盖。$\omega_0$ 为横向光滑乘子，$\tau_0(D_y)$ 用零旋转的群图界，$\rho(P)$ 及 $G_f$ 按[剩余波 (5)](one.md#剩余单磁波)的图估计。在每带插值到 $s<1/2$ 充分大后，按[任意转移 (7)–(8)](negative.md#任意转移的不同法向带)可与 $r$ 阶外槽配对。这里 $\tau_0(D_y)$ 还含参数 $y$，可在固定稍大盒中对 $y$ 作 Fourier 展开。其 $y$ 导数只增加 $b'$ 的固定多项式，所列光滑及快降估计仍可用，故求和合法。

缩至 $\omega_0$ 的支撑时 $b'$ 已有正下限与固定上限。左槽用 $b,Y$。由于点型保持 $D_y$，
$$
         b'(Y'-y)=b(Y-y),\qquad
         0<b'_*\le b',\qquad -R\le b'-b\le-c_*<0                  \tag{3}
$$
于所配的共同谱关系上。最后两个常数可对支撑一致，因 $(Y-y)/(Y'-y)$ 在 $(0,1)$ 的紧段内。又由 $P\le b'< b\le R$，所插的 $\rho(P)$ 可以删除。

给出只用光滑窗的 (3) 论证。先在左端 $b,Y$ 及右端 $b',Y'$ 有界处作一次配对。两侧各自的 $b$ 和 $D_y$ 强对易，可将有界谱集分成光滑小盒。若两盒 $D_y$ 段相离，则一份在一侧为一而在另一侧为零的光滑 $D_y$ 窗可在点型中移动，配对为零。保持对易的盒只需在共同 $D_y$ 段的任意小邻域检验各连续不等式，所需支撑和平台均可留正余量。$\vartheta$ 取在上述负段邻域恒一，$\omega$ 在 $b'$ 所需正段邻域恒一，支撑仍在正段内。以 $b$ 平移的 Fourier 核在磁点插入 $\vartheta$ 不改配对，理由同[负转移插入 (6)](exterior.md#插入负转移)。若先用右端的 $D_y$ 窗得到 $b'$ 的有界带，可在上段插入 $\omega(b')$ 后把 $D_y$ 窗移回左端。这个顺序只在两带内去掉 $\rho(P)$，没有先让 $b'$ 无界。最后删除 $\omega_0(Y')$ 的余量由 $b'$ 正紧带上的 Gaussian 支付，此时不再需要 $D_y$ 窗。

## 应用

(2) 直接由[共同纵坐标 (2)](axis.md)及上述步骤得到。$\omega(b)\Xi_j$ 属于 $\mathcal E_{-p}$，$p>\delta/2$，由磁质量幂上盖在固定 $b$ 带积分即可。$C_-\xi$ 属于 $\mathcal E_p$，由[负转移 (5)](negative.md#共同频带的加强)。因此 $\epsilon\downarrow0$ 可在两端分别按图取极限。

对 (1)，[一次消去 (4)](one.md#右端点的横向导数)在此仍精确成立，因 $b_0>0$ 已去真空。剩余项用本页 (3) 的负转移及固定 $b'$ 带，[一次消去 (6)](one.md#剩余单磁波)的第一段已给普通范数 $O(\epsilon^\theta)$。此步只需 $r>\delta/2$。$\delta<r$ 用于 (4) 的热极限及 (2) 的零时配对。初始证明先在 $\mathcal E_{1/2}$，再在 $b$ 紧带内按能量截断、乘一份支在稍大横区间的光滑 $Y$ 窗逼近，得到所用低阶图版本。交换端点时换用 $b(z-Y)$，同一证明适用。

**限制**　此处严格负频率来自横质心在两个磁窗之间。它没有给紧靠任一端点时的一致幂，也没有给共同法向热截断的一次消去。
