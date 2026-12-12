# 从曲率中分离同一横窗内部的方差

沿用[端点分离 (1)–(2)](split.md)和[二次矩代表 (1)–(3)](variance.md)的候选前提，另用 02 的[横向应力上盖 (1)、(4)、(8)](../../20261211-ising-c4-02-entropy/audit/quarter.md)的紧横窗部分、[双对易子 (1)](../../20261211-ising-c4-02-entropy/review/internal.md)。固定一枚实际切线。第一槽先取 $\xi=b\xi_0$，其中 $\xi_0$ 是[双楔代表稿 (1)](../../20261211-conformal-locality/shellflux/twin.md)的有界紧局域平滑算子的推进 Gaussian 测试，允许有限复张成。$b\xi_0$ 仍属允许族，因平移微分可落在紧算子，再用指数因子平移 Gaussian 的中心。末节说明应力测试的范围。

## 结果

取前稿在两端附近的两枚 $\chi_i$，支撑互不相交。定义共同谱上的有界非负乘子
$$
  m_i=p(\chi_i),\qquad
  V_i=\tfrac12\left[p(\chi_i)p(x^2\chi_i)-p(x\chi_i)^2\right]
       =\tfrac14\iint(x-x')^2\chi_i(x)\chi_i(x')p(dx)p(dx') .
$$
这里 $p$ 是实际横坐标的位置概率，$p(x)=Y$。尤其 $V_i$ 不含端点坐标参数。端点权取 $w_y=(z-Y)/r,w_z=(Y-y)/r$。记 $C_{i,\epsilon}(\xi;\eta)$ 为[分离稿 (1)](split.md)的同一系数，$w_i$ 放在槽中均按 $Y$ 作用于 $\xi$，其余实标量放在 $\eta$ 上。例如
$$
       C_{z,\epsilon}[w_z]
          = C_{z,\epsilon}(Y\xi;\eta/r)
                -C_{z,\epsilon}(\xi;y\eta/r).
$$
$Y\xi=bY\xi_0$ 属于允许测试，因 $bY$ 是零旋转生成元。

在共同热截断下有某个 $\gamma>0$ 使
$$
 \boxed{\quad
     \langle \xi,V_i\,b a e^{-\epsilon a} Z_\eta\rangle
         = C_{i,\epsilon}[w_i]
              +\tfrac12\langle\xi,w_i Z_\eta\rangle
                                       +O(\epsilon^\gamma).
            \quad}                                                  \tag{1}
$$
与[分离稿](split.md)同样，$w_i Z_\eta$ 中只将端点参数乘进 $\eta$，亦即 $m_i Z_\eta$。式 (1) 中 $1/2$ 不依赖磁维数，不取伸缩平均。

若另有 $\operatorname{supp}_Y\xi$ 紧含于开间隙，则令
$$
   E_i=\{p:\ \#\operatorname{supp}(\chi_i p)\ge2,                         p(\chi_{j})>0,\quad j\ne i\}.
$$
第一槽还可换为 $\mathbf1_{E_i}\xi$ 而只改变 (1) 左侧一个严格幂小量。特别在上述测试范围，若该谱事件在 $\xi$ 上为零，便有
$$
            C_{i,\epsilon}[w_i]
                       =-\tfrac12\langle\xi,w_i Z_\eta\rangle
                                      +O(\epsilon^\gamma) .         \tag{2}
$$
这里只在热磨光后用共同谱，未要求负阶双磁波属于至多两个点的 Hilbert 谱子空间。$E_i$ 至少需要三个不同位置。

## 质心项

按[二次矩稿](variance.md)的左右标量规则写 $B_i=p((x-i)\chi_i)$。令 $T\eta=b a e^{-\epsilon a}Z_\eta$。先证
$$
        \langle\xi,B_i^2 T\eta\rangle
            =-\langle\xi,w_i Z_\eta\rangle+O(\epsilon^\gamma).
                                                                     \tag{3}
$$
取 $f=(x-i)\chi_i(x)$。$B_i^2$ 含有端点标量，等式内按各项分别移动至 $\eta$。因 $\xi=b\xi_0$，左边等于 $\langle H_f^2\xi_0,a E_\epsilon Z_\eta\rangle$，其中 $E_\epsilon=e^{-\epsilon a}$。以 $[H_f,[a,H_f]]=H_{(f')^2}$ 代入，
$$
 \begin{aligned}
   \langle H_f^2\xi_0,a E_\epsilon Z_\eta\rangle
    ={}&2\langle a H_f\xi_0,H_f E_\epsilon Z_\eta\rangle
            -\langle a\xi_0,H_f^2 E_\epsilon Z_\eta\rangle\\
      &-\langle\xi_0,H_{(f')^2} E_\epsilon Z_\eta\rangle .
 \end{aligned}                                                       \tag{4}
$$
先截 $b$ 在正紧带使用型公式。$H_f$ 保持带内的半阶图。最后一项中将 $E_\epsilon$ 换成一的误差为 $O(\epsilon^{1/2-s})$，其中 $2\beta-1<s<1/2$，用半阶测试及全能量负 $s$ 阶双磁波即可。两端 $f'$ 分别为一和零，故主项正是 (3) 所需。

为控制前两项，令
$$
    1/4<\alpha<(1-s)/2,\qquad
    \gamma_0=(1-s-2\alpha)/2>0 .
$$
对固定紧剖面 $g$ 和整数 $n\ge0$，有
$$
       (1+b)^n(1+a)^{1-\alpha} H_g\xi_0\in\mathcal H.             \tag{5}
$$
这只用 02 [横向应力稿 (8)](../../20261211-ising-c4-02-entropy/audit/quarter.md#合并)的单个紧窗版本。逐纤维采用这一估计时，取该稿 (4)–(6) 中 $R=1$，第一项 $|H_g|\le C b$ 直接支付，不用无界抛物线尾。在其 (6) 后的真空范数积分中，对 $M$ 用单切线的 $\rho_j([0,u])\le C u$ 代替 $dM$，因为积分只需 $\int(1+M^2/A^2)^{-n_0}d\rho_j\le C_{n_0} A$、$n_0>1$。其余双代表步骤是[双楔代表稿 (5)–(6)](../../20261211-conformal-locality/shellflux/twin.md#移动的两楔代表)所用的同一公式，也可按 t16w [有限窗核验](../../20261211-conformal-locality/marginal/fiber.md#有限时间段的物理估计)在有限轨道窗取值。具体在法向宽度 $\delta$，取 $\gamma_1>0$ 小使 $1/4+\gamma_1/2<\alpha$，对单个紧横窗所得 $\|a\widehat\lambda(\delta a)H_g\xi_0\|\le C\delta^{-1/4-\gamma_1/2}$。在 $a\asymp Q$ 上取 $\delta=c/Q$ 即可求和。$b$ 的整数幂移给 $\xi_0$，仍为同一类测试。

另一方面，
$$
   \|(1+b)^{-3}(1+a)^\alpha H_f E_\epsilon Z_\eta\|
                                  \le C_\eta\epsilon^{\gamma_0}.
                                                                    \tag{6}
$$
这里 $f$ 的端点系数同样乘入 $\eta$。按[端点配对 (5)](../wave/endpoint.md#换轴与热截断)的 Duhamel 估计，因 $G_f\zeta_\eta=0$，取目标质量阶 $2\alpha$，当 $t=\epsilon/(2b)\le1$ 时
$$
   \|(1+K^2)^\alpha G_f e^{-tK^2}\zeta_\eta\|
                        \le C_\eta t^{\gamma_0} .
$$
确实该式只需 $[K^2,G_g]$ 的速度型和 $\zeta\in\mathcal H_*^{-s}$。每个固定剖面各用一次 Duhamel，再加总后消去 $G_f\zeta$。当 $t\ge1$ 直接用 $G_g$ 保图，右端改为常数。回到 $b$ 纤维乘上 $b(1+b^{-\alpha})$，随后除以 $(1+b)^3$，在 $db/b$ 上取二次范数，(6) 成立。这也允许在第一个 $H_f$ 之后再乘一枚 $H_g$，只求普通范数且另多给一次 $(1+b)^{-1}$。由此 (4) 前两项为严格幂小。以上逐项均允许撤去正紧 $b$ 带，故得 (3)。

## 组内项

有精确多项式等式
$$
      V_i T=m_i A_i T-\tfrac12 B_i^2 T .
$$
在第一项可将 $m_i$ 换为 $w_i$。差为 $\Delta_{\chi_i} A_i T$，按[二次矩稿 (2)](variance.md)，$0<t\le1$ 时截面范数至多
$$
             C t^{1/4-\theta/2}\sqrt{1+|\log t|}\,\|\eta\|_2 ,
          \qquad \theta=2\beta-1<1/2.
$$
当 $t\ge1$，按该稿 (4)–(5) 的传播拆分，上盖为 $C t^{-1/2}\|\eta\|_2$，其中 $Y$ 至多花 $C(1+\sqrt t)$。因 $\xi=b\xi_0$，在 $db/b$ 积分时低 $b$ 有严格幂，高 $b$ 有固定阶能量图，故总差严格幂小。对 $A_i T=R_{iy,\epsilon}+R_{iz,\epsilon}$ 应用同稿 (1)，给 $C_{i,\epsilon}[w_i]$。结合 (3) 即为 (1)。

若第一槽有内段支撑，按前稿 (5)，任何足够小的传播半径都使两团各自有固定的正质量。因此在这个支撑内，除 $E_i$ 外有 $V_i=0$。余下大传播半径的 Gaussian 尾在 $t\downarrow0$ 任意次快降。为在全光向频率上也得任意幂误差，此处额外要求 $\xi_0$ 的 $b\downarrow0$ 尾任意幂小，例如 $\xi_0$ 是同频对数 Gaussian 测试。仅有 $\xi=b\xi_0$ 时由 (4) 与低频积分得到严格幂误差，仍足以给 (2)。

## 测试范围

(1) 也可取 $\xi_0$ 为[应力波 (3)](../../20261211-conformal-locality/shellflux/packet.md#从有界代表到应力柱)的推进 Gaussian 及闭楔 Schwartz 测试。为说明 (5) 的延拓，固定紧窗后，02 横向应力稿中 $R=1$ 的真空估计不依赖原算子的状态数。若原算子定位半径、轴面余量倒数至多为 $D\ge2$，使 $\delta$ 小于 $cD^{-m}$，其中 $m$ 固定足够大，就有同一几何余量。因截断的推进参数 $|u|\le\gamma_1\log(1/\delta)$，轴面余量为 $\gtrsim\delta^{\gamma_1}/D$，其所选阶跃宽度是 $O(\delta^{2\gamma_1})$。Tomita 图恢复及实平移的常数至多按 $D$ 及固定阶共轭导数的多项式，核验同应力波稿 (4)。较大的 $\delta$ 直接用 $\delta^{-1}\|b\xi_0\|$。故 (5) 的图界对有界代表仅付多项式费用。在 (4) 的整份误差上对 $\xi_0$ 作应力波稿 (5)–(6) 的有界逼近，取逼近参数为 $\epsilon$ 的充分小固定逆幂，再取消矩阶数充分大，即得同一严格幂结论。这里对真空波需要有限个 $b$ 和 $bY$ 的导数，直接在群磨光的逼近上多取相应阶数即可。无需将未截断的 $J_t1$ 代入第一槽。
