# 两点内部波沿半径与圆周的两个导数

Lacia。题定三维临界最近邻、零场无限自由态，固定任意实际切线 $X$。本页改用 06 [独立热时 (1)][mix]、[实时间格 (3)–(6)][strip] 及[反向零旋转 (3)–(4)][tilt]。尽管 06 [独立热时 (3)][mix] 仅在扣掉端点曲率后使用，**该稿 (1) 的混合差已允许任意有界光滑剖面**。本端[单腿曲率 (1)](../marginal/curvature.md)和[半圆谱支撑 (1)](../midpoint/arc.md)给余下两项。保留所引全部候选前提。这里改用横质心严格内段，允许一般内空间的测试。与[无权变分 (1)](variation.md)的测试和正规化不同。

## 内部坐标

在 $b$ 标架，取 $H=M^2$，$Q=\Lambda^2$，$\mathcal J=MS$ 为有号质量乘静止角，符号取 06 [反向稿 (3)][tilt]。在双磁截面 $\zeta_{y,z}(Y)$ 上有
$$
      Q\zeta_{y,z}(Y)=(Y-y)(z-Y)\zeta_{y,z}(Y).
$$
令 $y<Y<z$。共同平移协变使 $\zeta_{y,z}(Y)$ 只依赖两个距离。用下列两种坐标写同一向量值分布 $Z$，本页 $Z$ 不表示应力波，
$$
 \begin{aligned}
       r&=z-y,\qquad w=(Y-y)/r,\quad \theta=w(1-w),\\
       \lambda&=r\sqrt\theta,\qquad
       u=\tfrac12\log(w/(1-w)),\qquad r=2\lambda\cosh u,\\
       y&=Y-\lambda e^u,\qquad z=Y+\lambda e^{-u}.
 \end{aligned}
$$
分布按函数拉回，因而换坐标时测量密度含 Jacobian。对紧支在开区内的光滑测试，$Z$ 在 $(1+H)^{-s/2}$ 图有界，$2\beta-1<s<1/2$，由[两磁截面 (2)](../shellflux/pair.md)按三个变量作光滑张量展开可见。定义
$$
       d_*(t)=\tfrac12+(1+t\partial_t)A_X(t),\qquad
       d_y(t)=d_*(t/(1-w)),\qquad d_z(t)=d_*(t/w).
$$
$A_X$ 见[端点斜率](slope.md)。则某个 $\gamma>0$ 下有
$$
 \boxed{\begin{split}
    \tfrac14(Q-\lambda^2) H e^{-tH} Z
       &=-\big(r\partial_r+\tfrac12+d_y(t)+d_z(t)\big)Z+O(t^\gamma),\\
    (Q-\lambda^2)\mathcal J e^{-tH} Z
       &=r\big(\partial_u+1-2w+
                2w d_y(t)-2(1-w)d_z(t)\big)Z+O(t^\gamma).
 \end{split}}                                                        \tag{1}
$$
$r\partial_r$ 固定 $w$，$\partial_u$ 固定 $\lambda$。$Q-\lambda^2$ 为外乘，$\lambda^2$ 的端点系数放入测试。两式在每个紧子区按测试读，误差至多 $C t^\gamma$ 乘其固定阶光滑半范数。内空间测试可取 $\Lambda\le L_0$ 的任意质量一阶图向量，误差再乘其图范数。$L_0$ 任意固定。$\mathcal J e^{-tH} Z$ 用下文换轴式，不另要求高自旋图。

由 $d_*$ 的对数平均，记 $\langle F\rangle_T=T^{-1}\int_0^T F(e^{-\tau})\,d\tau$，有
$$
 \boxed{\begin{aligned}
  \tfrac14\left\langle(Q-\lambda^2) H e^{-tH} Z\right\rangle_T
        &=-\left(\lambda\partial_\lambda+\tfrac12+2\bar d_X(T)\right)
                                                 Z+O(1/T),\\
  \left\langle(Q-\lambda^2)\mathcal J e^{-tH} Z\right\rangle_T
        &=r\big(\partial_u+(2\bar d_X(T)-1)\tanh u\big)Z+O(1/T).
 \end{aligned}}                                                      \tag{2}
$$
$\bar d_X(T)$ 与无权变分 (2) 相同。等价地，若 $\vartheta=2\arctan e^u\in(0,\pi)$ 且 $\nu=2\bar d_X(T)-1$，第二行的主项是
$2\lambda(\cosh u)^{-\nu}\partial_\vartheta((\cosh u)^\nu Z)$。这一式未给端点 $\vartheta=0,\pi$ 的延拓。

## 有界剖面和独立热时

沿用 06 的 $L=H+k^2,\ k=-i\partial_Y,\ E_t=e^{-tL}$，
$$
    \Delta_g=G_g-g(y)-(Y-y)\frac{g(z)-g(y)}{z-y},\qquad
    c_i=g'(i)-\frac{g(z)-g(y)}{z-y},\quad i=y,z .
$$
固定 $Y$ 在严格内段，$\eta$ 涂抹两端。先取 $g$ 有界光滑且各阶导数有界。由 06 混合差 (1) 与本端单腿曲率 (1)，先对 $a_i$ 的独立热时求导，再取相同热时 $\epsilon$，得
$$
 \begin{split}
       b\Delta_g a_i e^{-\epsilon a}\Psi_\eta
           =\Psi_{\partial_i(c_i\eta)}
                 -d_*(\epsilon/(2bw_i))\Psi_{g''(i)\eta}
                        +O(\epsilon^\gamma),\qquad
          w_y=1-w,\quad w_z=w .                                    \tag{3}
 \end{split}
$$
这是 $b$ 正紧带，$Y$ 内紧、具有 06 所需有限个横向导数的质量一阶图测试上的式子。单腿式要对一个比例参数求导。可用[单腿 (2)](../marginal/curvature.md)的对数导数上盖，横热核的各次对数导数仍按同一宽度的 Gaussian 上盖。亦可用 06 实轴小量与小复盘粗界的 Cauchy 论证，参数远离零。$\epsilon t_i A_X(\epsilon t_i/(2bw_i))$ 对 $t_i$ 求导正是出现 $1+t\partial_t$ 的原因。这一步允许进一步对共同时作任意固定次对数导数。

取 $t=\epsilon/(2b)$，逐 $b$ 取截面如 06 [内部取值][sharp]，因右边仅依赖 $t$，可以先对 $b\in[1,2]$ 测量，结合一次关于 $\log t$ 的导数用一维 Sobolev 取定值。求和以及先把 $\eta$ 换成 $i\eta$ 再求和，使用
$$
   \sum_{i=y,z} b a_i e^{-\epsilon a}\Psi_{i\eta}
          =\tfrac L2 E_t Y\zeta_\eta +\mathcal J E_t\zeta_\eta ,
          \qquad
   \tfrac L2 E_t Y =\tfrac12 Y L E_t-ik(1-tL)E_t .
$$
第一式中 $i$ 标记实端点。按 06 [反向稿 (3) 后][tilt]，$ik\Delta_g$ 的换序修正给 $-\sum_i w_i c_i$，于是
$$
 \begin{aligned}
    \tfrac12\Delta_g L E_t\zeta_\eta
       &=\sum_i\left(\zeta_{\partial_i(c_i\eta)}
                               -d_i(t)\zeta_{g''(i)\eta}\right)+O(t^\gamma),\\
     \Delta_g\mathcal J E_t\zeta_\eta
       &=\sum_i\left(\zeta_{\partial_i((i-Y)c_i\eta)}
                    -\zeta_{w_i c_i\eta}
                    -(i-Y)d_i(t)\zeta_{g''(i)\eta}\right)+O(t^\gamma).
 \end{aligned}                                                       \tag{4}
$$
这里位置及频带测试只涉及负阶截面的配对。所有 $Y$ 放在热因子之后。

## 整条二次剖面

用 $g_B(x)=x^2\chi(x/B)$，$\chi$ 在零附近为一、光滑紧支。说明在本页的测试上 (4) 常数可与 $B\ge B_0$ 无关。$B_0$ 足够大，故两窗上的端点系数已经恒定。逐点有
$$
      |g_B(x)|\le C x^2,\quad |g'_B(x)|\le C|x|,\quad
      \|g_B^{(l)}\|_\infty\le C_l\quad(l\ge2).
$$
只需处理 06 [混合差 (1)][mix] 及本端单腿证明中真正用到剖面大小的地方。对每个固定 $B$ 可先用原来的双楔乘法等式，无需常数一致。

* 在 $\xi$ 一槽，$Y$ 支撑紧，内部测试支撑于 $\Lambda\le L_0$。$G_{g_B}$ 及其 $Y$ 导数作乘子时，可以先乘固定光滑长度截断，故大小和一阶型的代价一致。具体由 [半圆谱稿 (2)](../midpoint/arc.md)的乘子法，梯度平方至多 $C(1+Y^2+Q)$，长度截断的梯度也有界。插值给 06 所用的分数阶图上盖。由此支付[双权图尾][hyper]、大频分部、复时间粗界和 (4) 中 $k$ 项换序。测试可先取 $\chi_1(Y)v$，$v$ 属质量一阶图，有界长度支撑。
* 在有效的单磁正紧 $b'$ 带，扣去端点切线的实时间格只用二阶 Taylor 和长度平方，06 [独立热时 (6)][mix] 的 $S^{1-\delta_+/2}$ 仍成立。热时单槽可直接对 $g=x^2$ 算，因 $G_g=Y^2+Q$。先取极限时，在 $Y'$ 有界、离开横窗固定余量处，$g_B$ 与 $x^2$ 的差只有位置尾。该尾的严格增益由[热增益 (1)](../shellflux/gain.md)给出，$B$ 一致。
* 说明 [06 实时间格 (3)–(6)][strip] 在非有效频带的费用。设本腿时间量级 $S$，中间 $b'\asymp B'$，$d=S/(2b')$。单磁槽横核 Fourier 乘子为 $q(d(M^2+k^2))$，$q$ 有共同 Schwartz 半范数。$d\le1$ 时原来的 $dk^2$ Taylor 余项可再带 $Y'^2$，作用 $Q$ 的费用至多再乘 $C d$，因为仍可作余弦分片，每片的长度上限为 $C2^n\sqrt d$。这也适用于任意次 $k$ 导数和固定次数的 $Y'$ 微分。含一阶质量时，若 $v$ 是该单位长度片的波，乘 $G_{g_B}$ 用
$$
   \|M G_{g_B}v\|^2=
       \Re\langle G_{g_B}v,G_{g_B}H v\rangle
                        +\langle v,\Gamma(G_{g_B})v\rangle ,
$$
其中 $\Gamma(G_{g_B})\le C(Y'^2+Q)$。等式先在有界剖面上使用。$H v$ 的质量函数多付 $C 2^{C n}/d$，其余有任意二幂快降。这给所需的全阶位置矩与一阶质量界，不随 $B$ 增长。
* $d\ge1$ 时 [06 实时间格 (5)][strip] 的裸波有 $d^{-1/4-\delta_-/2}$ 的上盖，每个横坐标权付 $\sqrt d$，每个 $k$ 或一次 $M$ 付 $d^{-1/2}$。在这里容许多带 $Y'^2,Q$ 时普通范数多付 $d$，一次质量或一次横微分多付 $\sqrt d$（相对裸波的普通范数）。这是同一长度分片及上一式，$G_{g'_B}$ 的界只需一次位置权。乘 $b'$ 后，普通项至多 $C B' d^{3/4}$，一次质量、横微分除以 $\sqrt{b'}$ 后至多 $C\sqrt{B'}d^{1/4}$，二者都在 $B'\le1$ 给 $C S^{-C_*}(B')^{1/4}$。再乘 $(b'Y')^n$ 只付 $C_n(SB')^{n/2}$。若在自由群移位后取矩，需带同阶 $k$ 权，仍由该估计控制，其余按 [06 截断 (4)–(7)][transfer]。从而极小纵动量的可和幂仍在，且可用原来的任意阶矩去掉非有效段。大端 $B'\ge1$ 的固定多项式增长不影响任意次横向分部。

以上也给按端点光滑张量展开时所需的有限个半范数。故可令 $B\to\infty$，得到 (4) 对 $\Delta_g=Q-(Y-y)(z-Y)$ 成立。在固定 $t>0$ 取极限只需在测试侧使用乘子强收敛。

## 去横热核和换变量

因 $\Delta_g=Q-\lambda^2$，可以把 (4) 中的 $E_t$ 换成 $e^{-tH}$。详细地，共同横移允许在 $\zeta$ 上用任意次 $k$，等价于对端点窗作相同次数的共同方向微分。取 $2\beta-1<s<1/2$，$\zeta$ 在负 $s$ 阶图中。对 $\mathcal J\zeta$ 使用 $2\mathcal J\zeta=L(\mathscr R-1)Y\zeta$，其中 $\mathscr R$ 为[换轴](../shellflux/shift.md)的谱酉，与 $L,H,k$ 对易。横热核之差用 $t k^2$，另有 $H$ 或 $L$ 至多损失 $t^{-1+(1-s)/2}$ 乘某个固定横微分常数，因测试在正一阶图。故余项仍有严格幂。$k^2 e^{-tH}\zeta$ 可换为 $k^2\zeta$。

设 $q=(Y-y)(z-Y)$。从 $(Q-q)\zeta=0$ 得
$$
     (Q-q)k^2\zeta=-2(\partial_Y q)\partial_Y\zeta
                                        -(\partial_Y^2 q)\zeta .
$$
在 $g=x^2$ 时 $c_y=-r,c_z=r$。对 (4) 第一行作分布分部，
$r(\partial_z-\partial_y)=2r\partial_r+(1-2w)\partial_w$，这里左侧固定 $Y$，右侧用 $r,w$。所多的 $\partial_w$ 恰由横微分抵消，$\partial_Y^2q=-2$ 给出 (1) 的 $1/2$。第二行的导数向量场为
$$
      -r^2\big(w\partial_y+(1-w)\partial_z\big)
                                = r\partial_u\big|_\lambda .
$$
$-\sum w_i c_i=r(1-2w)$，其余两项照抄即得 (1)。对数平均用 $\log w,\log(1-w)$ 在内紧段有界，$A_X$ 有全部对数导数上盖，得到 (2)。

**边界**　未把热极限当作在整个内空间的无界交换子。尤其没有把第二行沿半圆积分到两端，也没有从角向微分推出圆周群的存在。

[mix]: ../../20261211-c4-06-exterior-response/jet/affine.md
[strip]: ../../20261211-c4-06-exterior-response/jetcheck/strip.md
[tilt]: ../../20261211-c4-06-exterior-response/jet/boost.md
[sharp]: ../../20261211-c4-06-exterior-response/jet/sharp.md
[hyper]: ../../20261211-c4-06-exterior-response/jet/hyperbola.md
[transfer]: ../../20261211-c4-06-exterior-response/jet/transfer.md
