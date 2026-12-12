# 真面恒等式在内段去掉调和波截断

Lacia，ising-06，2026-12-12，第一版。在单条实际切线上作条件推导。采用 t13t 的[双楔测试 (1)–(7)](../../20261211-conformal-locality/shellflux/packet.md)及[反向零旋转 (1)–(9)](../../20261211-conformal-locality/shellflux/turn.md)、07 的[质量和转动传播 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/wave/propagation.md)和[逐切线支撑 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/orbit/fiber.md)及其上游候选输入。这里实际用到 07 的转动支撑，须包含其零质量和链式法则前提。

## 结论

沿用[位置稿](position.md)的 $I<J,\mathcal H_*^a,\zeta_\eta,\mu,G_g,Y=i\partial_k$。记 $D=M^2+k^2$，$J=MS$，$S$ 是静止自旋。磁测试 $\eta$ 先用两窗中实光滑紧支测试的乘积。两槽的内积对第二槽线性。设 $f,g$ 为光滑紧支，二者的支撑都与闭两窗分离，彼此可重叠。$g$ 取实值。令 $h\ge1$ 为整数，$\sigma>0$，$n\ge0$ 为整数，$\psi$ 为
$$
  Y^n\!\left\{\widehat f(k)
     \left( J_t\!\left[\frac{m^2}{(m^2+k^2+\sigma)^h}\right]
            +J_w\!\left[\frac{c(k)m}{(m^2+k^2+\sigma)^h}\right]\right)
     \right\} ,
  \qquad \widehat f(k)=\int e^{-ikY}f(Y)\,dY .
$$
$c$ 是固定多项式，两列可单取。外部 $k$ 的多项式可自由乘入。特别在 $c(k)=k,h=1,n=0$ 时是 $\widehat f(k)\,D Z_k/(D+\sigma)$，其中 $Z_k$ 是 t13t 双楔测试 (1) 的调和波。

固定 $d>0,x_0\in\mathbb R$，$q(x)=q_d(x-x_0)$ 为中心在 $x_0$、方差 $2d$ 的 Gaussian 密度。记
$$
  R_{q,\epsilon}=\int_0^\infty q(\log b)
                e^{-\epsilon D/(2b)}\frac{db}b .
$$
下式左槽的 $G_g\psi$ 可取在 $\mathcal H_*^{-a}$，$1/2<a<1$，右槽取在相应正阶图。存在 $\gamma>0$ 使
$$
 \boxed{\begin{aligned}
   \langle G_g\psi,R_{q,\epsilon}\zeta_\eta\rangle
                            &=O(\epsilon^{1+\gamma}),\\
   \langle G_g\psi,D R_{q,\epsilon}\zeta_\eta\rangle
                            &=O(\epsilon^\gamma),\\
   \langle G_g\psi,J R_{q,\epsilon}\zeta_\eta\rangle
                            &=O(\epsilon^\gamma).
 \end{aligned}}                                                       \tag{1}
$$
末行另要求 $g$ 在两窗补集的每个分支上积分各为零。也允许 $q$ 乘固定多项式。取 $\sigma=0$ 时，要求 $f=\partial_Y^N f_0$，$f_0$ 光滑紧支且仍避开两窗，$N$ 充分大。所需下界仅依赖固定算式和上游估计阶数。于是对 $Y^n(\widehat f Z_k)$ 可以直接使用 (1)，代价是低频处有限消矩。

## 割面上的有理乘子

沿用双楔测试中的 $H(w)=\exp(-w^\nu e^{-w^{-\nu}})$，$0<\nu<1/2$。将该稿的 $h_{e,\tau}$ 换为
$$
       W_{e,\tau}(w)=
        H(e^2 w)\frac{H\big(\tau/(w+\sigma)\big)}{(w+\sigma)^h},
                         \qquad 0<e,\tau\le1 .                       \tag{2}
$$
在 $\Im a<0,\Im b>0$ 时 $w=2ab$ 在割面内，$w+\sigma$ 同样在割面内。分母零点由 $H$ 的大端快降处理。$H(\tau/(w+\sigma))-1$ 在 $|w+\sigma|/\tau\to\infty$ 时连同各阶对数导数均为任意幂小。特别 $\sigma>0$ 时，$w=0$ 附近的第二因子全纯，第一因子在零处减一后全阶平坦。故固定实非零 $b$ 取得的 $a$ 边界值光滑，$w=-\sigma$ 处按零延拓，此处只用割面固定一岸的导数。在 $b=0$ 处用 $\log b$ Gaussian 的两端快降。

因此对 $0<d_0<d$，将
$$
       q_{d-d_0}(\log b-x_0)\,\widehat f(k)\,W_{e,\tau}(2ab)
$$
乘任意固定的 $a,b,b^{-1},k$ 多项式，或先对 $W_{e,\tau}$ 取固定阶 $w$ 导数，都得到支在闭楔内的 Schwartz 逆窗，每个固定半范数至多 $C(e\tau)^{-m}$。确实，$\widehat f$ 支付 $k$ 的各幂，Gaussian 支付 $b^{\pm1}$ 的各幂，$a$ 的大端用 $w/b$。零端的 $w$ 导数用上述平坦性。对 $a$ 向下半平面、对 $b$ 向上半平面闭合的估计同双楔测试的闭楔证明。用该稿 (7) 的两列 $m^2 t,m w_0$，经 $d_0$ 的推进卷积得到原 $q$ 与在 $D$ 上的 (2)。$q$ 乘多项式可对 $x_0$ 求导作有限线性组合。$q(\log b)$ 乘 $b^j$ 只改变中心和常数，并允许多项式，这是在下文去除 $H_g=bG_g$ 中的 $b$ 时所用的变化。

把 $\psi$ 中的分母倒幂换为 (2) 再作 $Y$ 微分，记为 $\psi_{e,\tau}$。它所需的普通测试以及
$$
      Y\psi_{e,\tau},\quad k\psi_{e,\tau},\quad
      D\psi_{e,\tau},\quad YD\psi_{e,\tau},\quad J\psi_{e,\tau}
$$
的测试全部属上述形式。这是因为 $Y$ 在真壳上只使 $W$ 多一次导数乘 $2ik$，或微分 $\widehat f,c$，而 $J$ 在两偏振间交换并乘常数倍的 $m$。多出的 $m^2$ 用 $2ab-k^2$。所以双楔测试 (3) 给
$$
    |\langle G_g v,R_{q,\epsilon}\zeta_\eta\rangle|
              \le C(e\tau)^{-m}\epsilon^{1+\gamma_0}                \tag{3}
$$
对 $v=\psi_{e,\tau}$ 和以上任一项成立，某个 $\gamma_0>0$。把 $g$ 换成仍避开闭两窗的其他固定剖面亦然。对同一 $v$ 有
$$
      D R_{q,\epsilon}=\frac2\epsilon R_{\widetilde q,\epsilon},
          \qquad \widetilde q(x)=-\frac{d}{dx}(e^x q(x)).
$$
此式由 $\partial_x\exp(-\epsilon e^{-x}D/2)$ 分部得到。因此第二行也有 (3) 除以 $\epsilon$ 的界。

## 旋转项的单独控制

若 $g$ 在每个分支上的积分都为零，则
$$
                 l(Y)=Yg(Y)-2\int_{-\infty}^Y g(x)\,dx
$$
紧支并仍避开闭两窗。用反向零旋转 (1) 的一般应力测试，并按该稿 (9) 计算，有
$$
   |\langle D_g^0\psi_{e,\tau},R_{q,\epsilon}\zeta_\eta\rangle|
              \le C(e\tau)^{-m}\epsilon^{\gamma_0},\qquad
   D_g^0=[J,G_g]+\tfrac12[D,YG_g-G_l]+i\{k,G_g\}.                    \tag{4}
$$
必要时减小 $\gamma_0$ 并增大 $m$。确实该稿由 (1) 到 (9) 的计算只用推进卷积后的 $b$ 依赖为 $q(\log b)$、应力测试的图界和 $G_{g'}\zeta_\eta=0$，以上各项均具备。配对中 $J G_g$ 由将 $J$ 移到右槽定义。$[D,YG_g-G_l]$ 的第一项把 $D$ 移到右槽，用 (3) 除以 $\epsilon$，后一项直接用 (3)，因为 $Y$ 与 $G_g$ 对易。$[k,G_g]=-iG_{g'}$ 给反对易子的估计。$G_gJ$ 项用 (3) 的末项。于是 (4) 只留下 (1) 第三行的截断式，费用同 (4)。这里在去截断前消去 $G_g J\psi_{e,\tau}$ 和 $G_g YD\psi_{e,\tau}$，因而不需给这些项各自在任意负阶图内延拓 $G_g$。

## 下截断

固定全部算式后令 $e=\tau=\epsilon^\delta$，取 $\delta>0$ 充分小使 $2m\delta<\gamma_0/2$。$m$ 由固定阶的测试半范数决定，改用 $f=\partial_Y^N f_0$ 只改变常数。记 $\psi_e$ 为仅保留 $H(e^2D)$ 的测试，仍在作 $Y$ 微分之前插入。对 $\sigma>0$，
$$
          \|\psi_{e,\tau}-\psi_e\|
                              \le C_{L,\sigma}\tau^L
$$
对任意 $L$ 成立，因 $D+\sigma\ge \sigma$，在乘上 $\widehat f$ 及其导数后取 $|H(\tau/(D+\sigma))-1|\le C_A(\tau/(D+\sigma))^A$ 及对应的导数界，选 $A$ 充分大。对 $\sigma=0$，每固定 $L$ 只需 $N$ 充分大仍有该式。在 $D\le1$ 上，$n$ 阶 $k$ 微分后的差由
$$
            C D^{N/2-C_0}\min\{1,(\tau/D)^A\}
$$
控制，$C_0$ 仅依赖固定微分和分母阶数。取 $A\ge L,\ N/2-C_0\ge L$，用 $dk\,d\rho_2(m)$ 在该带有限即可。$D\ge1$ 同上处理。由传播稿 (2) 或自旋负阶上盖，(1) 中各右槽在一阶图的范数至多 $C\epsilon^{-C_1}$。所以 $L$ 先取充分大，$\sigma=0$ 时再选 $N$，即得 (1) 对 $\psi_e$ 的结论。


## 高端的两种传播

取 $\operatorname{supp} f$ 与两闭窗距离大于 $6d_1>0$，记 $\Lambda=\sqrt{\mu(x^2)}$，
$$
       U=\big\{\operatorname{dist}(Y,\operatorname{supp} f)<d_1,\
                        \Lambda< d_1\big\}.
$$
用普通 Hilbert 空间上的联合 Borel 投影。对 $\mathcal A=1,D,J$ 有
$$
       \|\mathbf1_U\mathcal A R_{q,\epsilon}\zeta_\eta\|
                              \le C_L\epsilon^L
                        \qquad(L>0).                                 \tag{5}
$$
确实在 $U$ 中，随机横坐标 $Y+x$ 离两窗并集的距离的二次均方根至少 $4d_1$，由距离函数斜率不超过一及 $\mu(x^2)=\Lambda^2$ 即得。因此 07 传播稿 (1) 允许把 $R_{q,\epsilon}$ 的余弦原像在传播时间 $|t|<2d_1$ 一带的部分直接消去，取在 $|t|\le d_1$ 等于一的固定光滑窗。这里 $R_{q,\epsilon}=V(\sqrt{\epsilon D})$，$V$ 为固定偶 Schwartz 函数，因为 Gaussian 允许任意正负的 $b$ 矩。被截余部分的余弦变换在每个固定 Schwartz 半范数任意幂小。对 $D$ 用二阶导数不扩大时间支撑，对 $J$ 直接用 07 转动后的支撑和常数界，故有 (5)。

另一方向，写 $v_h=\psi_{h/2}-\psi_h$，此段下标 $h$ 为高截断长度，分母的固定指数暂记为 $h_0$。对 $0<h\le1$ 有
$$
 \begin{aligned}
       \|v_h\|&\le C h^{-1/2},&
       \|v_h\|_{-a}&\le C_a h^{a-1/2},\\
       \|\mathbf1_{U^c}v_h\|&\le C_L h^L\qquad(L>0). &&
 \end{aligned}                                                      \tag{6}
$$
给出统一验证。先把 $Y^n$ 产生的微分按 Leibniz 公式分开。微分 $\widehat f$ 和外部多项式的部分仍是原支撑的一枚光滑测试的变换。其余系数用 $K=hk,\mu_0=hm$ 写成 $h$ 的非负次幂乘两变量 Schwartz 函数，在 $t$ 偏振含 $\mu_0^2$，在 $w$ 偏振含 $\mu_0$，除去这两个因子后仍为一致的偶质量 Schwartz 函数。确实需要处理的径向商是
$$
   \frac{H((K^2+\mu_0^2)/4)-H(K^2+\mu_0^2)}
                 {(K^2+\mu_0^2+h^2\sigma)^{h_0}} .
$$
在原点一致全阶平坦。分子中的 $m^2$ 至多付 $h^{-2}$，已由分母的 $h^{2h_0}$ 支付，$c(k)$ 的各幂留在外部测试上。$k$ 微分打在缩放变量上只多非负次幂。故对质量用 $\rho_2([0,T])\le CT$、对横频用固定测试的二次范数，得第一界。图权 $(1+D)^{-a/2}$ 付 $h^a(K^2+\mu_0^2)^{-a/2}$，原点由平坦性处理，得第二界。

对两变量 Schwartz 函数分别作横频 Fourier 逆变换及质量的三半阶变换或正弦变换。新函数仍有一致的 Schwartz 上盖，包括一次长度伸缩导数。对三半阶变换可用 $\sin(mt)/(mt)-\cos(mt)$，分母 $m$ 由 $m^2$ 支付，$t=0$ 处两项常数相消。设两种参考坐标为 $u,t$，物理横坐标增量和参考长度分别为 $hu,ht$。乘一枚光滑截断将 $|hu|,ht$ 均限在 $d_1/2$ 内，在二者均小于 $d_1/4$ 时不改变。余项经逆变换后由 07 逐切线支撑稿 (2) 的一次伸缩导数界，及横向卷积的一次范数上盖，至多 $C_Lh^L$。截留项的横坐标距原支撑不超过 $d_1/2$，真实长度由该稿 (1) 不超过 $d_1/2$。使用该式时可先截去参考长度零点的一小段再按 (2) 取极限，因为零端的原像和一次伸缩导数均平方可积。故截留项支在 $U$。这证明 (6)。

## 合并

由 (5)–(6)，若 $h$ 在 $\epsilon^A$ 与 $e=\epsilon^\delta$ 之间，
$$
  |\langle G_g v_h,\mathcal A R_{q,\epsilon}\zeta_\eta\rangle|
     \le C_L\big(h^{-1/2}\epsilon^L+h^L\epsilon^{-C_1}\big) .
$$
这里只用 $G_g$ 与联合支撑对易及其有界性。取 $h=e2^{-j}$，这段有 $O_A(1+|\log\epsilon|)$ 项。其后所有 $h<\epsilon^A$ 用 (6) 第二界、$G_g$ 的 $a$ 阶图有界性及右槽的一阶图界，和至多 $C\epsilon^{A(a-1/2)-C_1}$。先定足够大的 $A$，再定 $L$，使总误差为 $O(\epsilon^2)$。由 (6) 的负阶和，$\psi_h\to\psi$ 在 $\mathcal H_*^{-a}$ 成立，极限用固定有限谱带或支配收敛识别。这就证明了 (1)。

**范围。** 两端点邻域尚未去掉。特别是同频 $\widehat f(k)Z_k$ 的横坐标支撑一般超过 $\operatorname{supp} f$，本页只对其高端差用 (6) 的局域化。$\sigma=0$ 时不能由以上证明略去消矩条件。也未由 (1) 得到线段势 $P_X$ 消失。

## 版本

07 质量和转动传播最后提交为 `ae0653a4`，逐切线支撑为 `55a268a6`。t13t 双楔测试及反向零旋转在核对时的 Git blob 分别为 `b58132cf560d`、`0fa62778d1d3`。


核对时 t13t 的[去截断稿](../../20261211-conformal-locality/light/remove.md)（Git blob `04a56980e980`）也已给出 (1) 首行在 $\sigma=0,n=0,h=1,c(k)=k$ 时的证明，同样要求有限消矩。两篇独立使用相同的高端长度与横向分离。该稿此步只用质量传播，本页另用转动传播以处理 $J$，并以 (2) 使 $\sigma>0$ 时无需消矩。对横坐标本身支在两窗之间的任意正阶测试，主端[撤平均稿](../jet/sharp.md)给出更强的未平均质量估计。

