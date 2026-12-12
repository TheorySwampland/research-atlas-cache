# 光滑横频下的低质量磁输入与全阶角尾

ising-max-10，Lacia。使用[射线分隔 (1)–(4)](ray.md)、[平滑质量 (1)–(3)](smooth.md)和 03 [角相位 (1)](../../20261211-ising-c4-03-even-channel/shell/law.md)的候选前提。只需 03 计算中的转动相位。取三维最近邻单位耦合、精确临界、零场、无限体积自由态的任一实际切线，单磁质量窗用 $I$ 送入，$\mathcal J=MS$。所有上盖对这些切线共同成立。

## 结论

固定 $L<\infty$，$\widehat g\in C_c^\infty(\mathbb R^\times)$，$\ell\ge1$ 整数。令
$$
      V_s=I[(1+m^2/s^2)^{-\ell}],\qquad
      h_X(s)=\sqrt{K_X(1/s)/s},\qquad 0<s\le1 .
$$
于是 $\|V_s\|\asymp h_X(s)$。有与 $N$ 无关的有限 $C_*$，使
$$
 \boxed{\qquad
       \|\mathbf1_{M\le L,\,|\mathcal J|\ge R}\mu(g)V_s\|
                   \le C_{N,L,g,\ell} R^{-N}s^{-C_*}
                         \qquad(R\ge2,\ N\ge1).
             \qquad}                                               \tag{1}
$$
特别对任意 $\epsilon>0$ 和 $p>0$，
$$
 \boxed{\quad
       \|(1+|\mathcal J|)^p\mathbf1_{M\le L}\mu(g)V_s\|
                   \le C_{p,\epsilon,L,g,\ell} s^{-\epsilon}h_X(s).
               \quad}                                              \tag{2}
$$
对每个 $b>0$，$|\mathcal J|\ge s^{-b}$ 的尾在固定输出带中快于 $s$ 的所有正幂。由 02 [角零点 (1)](../../20261211-ising-c4-02-entropy/front/angular.md) 直接在 $s$ 实正使用单频 Blaschke 因子，一般只在远大于 $s^{-1}$ 的角阶取得任意幂。这一推进使用离零横频的**平滑平均**，控制的是 $\mathcal J$，不单独控制 $M\to0$ 处的 $S$。没有给 $L\to\infty$ 的共同图，也未把 $s^{-\epsilon}$ 去掉。

## 从全光线读一份内部波

固定 $\varphi,\zeta\in C_c^\infty((0,\infty)\times\mathbb R)$ 两枚外窗，前者为单位波。取 $\zeta(b,k-q)$ 在 $(b,k)\in\operatorname{supp}\varphi$、$q\in\operatorname{supp}\widehat g$ 时为 $1/b$。每轴取 $2ab=M^2+k^2$。用
$$
        A=\int h(u)e^{iua}H_g e^{-iua}\,du
$$
和 $\psi_s=d(a,b,k)V_s$。上段的平台 $1/b$ 按 $c=\int\overline{\varphi(b,k)}\,db\,dk/b$ 归一为 $1/(bc)$，选使 $c\ne0$ 的外窗。取 $\gamma$ 光滑紧支，在 $0\le m^2\le1$ 为一，在 $m^2\ge4$ 为零。令 $d=\zeta(b,k)\gamma(2ab-k^2)$，取 $\widehat h$ 的平台覆盖读出外窗和 $M\le L$、$m\le2$ 中的全部能量差。在此带内有
$$
        \mathbf1_{M\le L}(\langle\varphi|\otimes1) A\psi_s
                     =\mathbf1_{M\le L}\mu(g)\gamma(M^2)V_s .       \tag{3}
$$
这里 $\gamma(M^2)$ 在 $\mu(g)$ 右侧。对其余输入，作下面的分带。

## 大输入质量

对 $m\ge1$ 用支于 $m\asymp T$ 的光滑二幂分割。若 $T$ 很大，在 $z=m^2$ 的尺度 $T^2$ 上对[平滑质量证明](smooth.md#单频)作同一面积积分，按缩放变量 $z/T^2$ 微分，得到每个高自旋行的上盖
$$
                C_{N} s^{2\ell} T^{-2\ell+c_1}
                             (1+|j|/T)^{-N} .
                                                                    \tag{4a}
$$
这里 $|j|/T$ 的损耗会限制可求和阶数，不能以 (4a) 推出 (1)。为此改用解析的有理窗分割，直接在被保留的低输入上构造高质量误差的强消矩。

取固定 $a>2$，$z=m^2$。对 $s\le1$ 令
$$
  F_s(z)=\frac{s^{2\ell}}{(z+s^2)^\ell},\qquad
  G_s(z)=F_s(z)-s^{2\ell}
      \sum_{j=0}^{K-1}\binom{\ell+j-1}{j}
                   \frac{(a-s^2)^j}{(z+a)^{\ell+j}} .
$$
每个减项由[平滑质量 (2)](smooth.md#单频)在正实紧段的解析估计及 Cauchy 导数给任意角阶快降，常数可依赖 $K$。在 $m\asymp T\gg1$，$G_s$ 的缩放变量各固定次导数有 $C s^{2\ell}T^{-2\ell-2K}$ 上盖。因此对 $(1-\gamma)G_s$，(4a) 右边再乘 $T^{-2K}$。以 $K$ 大于所用的角阶即可绝对求和。有限过渡段直接用[平滑质量 (1)](smooth.md)。将 $\gamma$ 乘上各个减项时也用固定紧片上的 (1)。这证明
$$
      \|\mathbf1_{M\le L,|\mathcal J|\ge R}
                                \mu(g)(1-\gamma(M^2))V_s\|
                                \le C_N s^{2\ell}R^{-N}.            \tag{4}
$$
说明 (4a) 中固定幂 $c_1$ 的来源。$z=T^2(x+iy)$，$x$ 在固定正紧段，$|y|\le1$，$w=\sqrt{-z}$ 取正实部。用反射线 $\Re w'=\frac12\min(1,\Re w,\min|q|)$，也可将其中的 $1$ 改成更小的正数。Blaschke 模方离一至少 $c |y|/T$。除法外层的预解底范数经 $(1+w')^{-c_0}$ 处理，至多多付 $C T^{c_0}(1+|y|^{-1})^{c_0}$ 的固定幂。Cauchy 面积公式给 $C_N s^{2\ell}T^{c_1-2\ell}(1+|j|/T)^{-N}$，$c_1$ 固定，仍够上面取 $K$。

## 角号换回

取内部单位测试 $w$，支在 $M\le L,\ R\le|\mathcal J|\le2R$。则
$$
         \|(1-\chi_1(J_{\rm lab}/R))(\varphi\otimes w)\|
                                           \le C_N R^{-N}           \tag{5}
$$
对一枚固定 $\chi_1\in C_c^\infty(\mathbb R^\times)$ 成立。证明可在静止质量和有号自旋的联合谱上做。按 03 角相位式，在实验室极角下实际外窗等于光滑振幅乘一个相位，其角导数为 $\pm\mathcal J/(\sqrt2 b)$。也可直接用实验室角生成元的标架公式。$\varphi$ 支撑处 $b$ 正紧，外部能量有共同上盖，$p^0$ 固定的角轨道上 $b,k$ 的各阶导数有界，故相位导数模在 $[cR,CR]$，高阶导数为 $O_l(R)$。两侧放宽一倍选平台，角阶在外时按角变量反复非驻相分部得到 $C_N(R+|l|)^{-N}$。角变量在空间动量原点可任取，原点零测。每个能量壳用分片或周期相位，$p^0$ 的积分只在固定紧段，外测度为 $dp^0\,d\phi$。由此得到 (5)，无需质量下端。将 (5) 带入 (3)，以射线分隔 (1) 估计平台内，外侧用普通范数，即得 (1) 的二幂带版。再二幂求和并用 (4)，得 (1)。

最后以任意给定 $p,\epsilon>0$，在 $R=s^{-\epsilon/(2p)}$ 处分开。其下用普通收缩，其上将 (1) 中的 $N$ 取得足够大，利用滑动幂的 $h_X(s)\gtrsim s^{\delta_+}$，得 (2)。
