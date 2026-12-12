# 有符号质量的外因子与实频率误差

Lacia，ising-c4-07。取伸缩不变测度，$0<\int B\,d\pi<\infty$，$K_*<\infty$，允许无穷总量。采用[有符号质量 (3)–(8)](../nulljump/reverse.md)、[逐频率下盖与无穷平均](../nulljump/pointwise.md)、[形状支撑 (2)](shape.md)、[带权耦合 (1)–(6)](coupling.md)及各自候选前提。本页 $\pi$ 出现在标量系数中时为圆周率。$v$ 是单位单迹标签，$Ev=v$。$L$ 为标准部分的模余量，$\rho$ 为它在 $v$ 上的谱律。按[整锥谱律](../orbit/entropy.md#一条有界向量条带)，
$$
       c=\int\lambda\,d\rho=64K_*,\qquad
       \rho(-d\lambda)=e^{-2\pi\lambda}\rho(d\lambda).
$$
以 $m$ 表单位单迹从参考长度到正真长度的上半平面乘子，边值取几乎处处的非切向极限。以 $D(\xi)=1-\|m(\xi+i)\|^2$ 表损失，$A$ 暂表迹谱系数，故 $\mathcal D(\xi)/A=(\xi^2+9/4)D(\xi)$。写
$$
                   k_\xi=1+(2c\xi-\mathcal D(\xi)/A)_+
                                    \qquad(\xi\ge8).
$$

## 结论

记 $T(R)=\int_{|\lambda|\le R}\lambda^2d\rho$。有
$$
 \boxed{\begin{aligned}
  T(3\xi/4)+\int_{\lambda>3\xi/4}(2\xi\lambda-\xi^2)d\rho
        &\le 2c\xi-\mathcal D(\xi)/A+
                   C\big(1+\sqrt{T(3\xi/4)}\big),\\
  T(3\xi/4)+\xi\int_{\lambda>3\xi/4}\lambda\,d\rho
        &\le C k_\xi .
 \end{aligned}}                                                     \tag{1}
$$
常数可依赖 $c$。若 $\int |\lambda|\log(2+|\lambda|)\,d\rho<\infty$，第一行最后一项可直接换成 $O(1)$。与[有符号质量稿 (1)](../nulljump/reverse.md#结论)相比，这里先以谱值依赖的外因子压住干涉项，余量中不需 $\sqrt{\log\xi}$。三迹反交换分支仍给该稿的对数系数。

有实轴局部的二次估计
$$
 \boxed{\qquad
      \int_{\xi-1}^{\xi+1}
                     \|m(r)-m(\xi+i)\|^2\,dr
                       \le C k_\xi/\xi^2 .
       \qquad}                                                      \tag{2}
$$
并且对任一有界 $W_2$ Lipschitz 形状测试 $G$ 有
$$
 \boxed{\begin{aligned}
   &\left|\langle m(\xi+i),G(\nu)m(\xi+i)\rangle
                   -\left\langle v,G(\tau)(1-2L/\xi)v\right\rangle\right|\\
   &\qquad\le C\left(\|G\|_\infty k_\xi/\xi^2
                           +\operatorname{Lip}(G)\sqrt{k_\xi}/\xi\right).
 \end{aligned}}                                                     \tag{3}
$$
$\nu,\tau$ 是[单位位置和天球形状](shape.md#结论)，第二项用联合谱型。若 [实频率式 (1)](../nulljump/rate.md#结论)成立，$k_\xi=O(\log\xi)$。尤其 (2) 的误差是 $O(\log\xi/\xi^2)$，在实轴单位长度内比只用 $D(\xi)=O(1/\xi)$ 改进了一幂至对数。这里没有用单迹列在零真长度上的消失。

## 压掉干涉项

用[有号 Mellin (5)](../nulljump/reverse.md#两种-mellin-公式)的 $a,b,W$ 和 $S=C_+EC_W$。在真实频率 $t$ 上，$W(t)W(t)^*$ 等于
$(a(t-L)E-b(t-L)S)$ 乘其伴随。因 $EE^*=SS^*=I$ 在标准部分，
$$
       |a(u)|^2=\frac1{2(1+e^{-2\pi u})},\qquad
       |b(u)|^2=\frac1{2(1+e^{2\pi u})}.
$$
置 $\epsilon_t=(1+t^2)^{-1}$，并写
$$
   B(t,\lambda)=
        \begin{cases}
          2\epsilon_t |a(t-\lambda)|^2+
                       2\epsilon_t^{-1}|b(t-\lambda)|^2,& t\ge0,\\
          2\epsilon_t |b(t-\lambda)|^2+
                       2\epsilon_t^{-1}|a(t-\lambda)|^2,& t<0 .
        \end{cases}
$$
两项平方提供恒等，交叉项用带权 Cauchy，所以
$$
                    2 W(t)W(t)^*\le I+B(t,L).
$$
不需要 $ES^*$ 与 $L$ 对易。令
$$
 \begin{aligned}
        l(t,\lambda)&=\log(1+B(t,\lambda)),\\
        R(\zeta,\lambda)&=
              \exp\left(\frac i{2\pi}\int_{\mathbb R}
                                      \frac{l(t,\lambda)}{t-\zeta}\,dt\right),\\
        Z(\zeta)&=\sqrt2 R(\zeta,L) W(\zeta),\qquad
                          n(\zeta)=Z(\zeta)m(\zeta).
 \end{aligned}
$$
外因子 $R$ 的模平方是 $\exp(-P_{\Im\zeta}*l)$ 在 $\Re\zeta$ 的值，$P_y(x)=y/(\pi(x^2+y^2))$。积分绝对收敛，因为
$$
   \int l(t,\lambda)\,dt\le C\big(1+|\lambda|\log(2+|\lambda|)\big)
                              =:C b_\lambda .                       \tag{4}
$$
具体在 $|t|\le2|\lambda|+2$ 取 $C\log(2+|t|)$，外段仅需 $C/(1+t^2)$。逐 $\lambda$ 的实轴边值模平方为 $(1+B(t,\lambda))^{-1}$。有界谱演算和局部 Cauchy 上盖给出强全纯收缩 $R(\zeta,L)$。对实轴可先用一份最大谱型及 Fubini 取同时几乎处处边值，随后支配收敛。故 $Z$ 内部有界，实轴几乎处处范数至多一，再由最大值原理得全上半平面收缩。

设两份归一形状窗相距 $d$。因 $R$ 与目标形状强交换，$Z$ 保留[分离谱上盖 (2)](shape.md#结论)，即
$$
          \|\Pi^\tau Z(\zeta)\Pi^\nu\|
                     \le(1-d^2/2)^{\Im\zeta}
                     \le e^{-d^2\Im\zeta/2}.
$$
确实先有多一倍 $\sqrt2$ 的上盖。若 $d<\sqrt2$，将该交叉块乘以 $(1-d^2/2)^{i\zeta}$ 后整体有界，实边界上盖为一，故内部上盖也为一。$d=\sqrt2$ 时原块已经为零。

## 两条水平线

固定 $\xi$ 充分大，$I=\{|\lambda|\le3\xi/4\}$。在 $|\Re\zeta-\xi|\le 2,\ 0\le\Im\zeta\le 3$，$\lambda\in I$ 时有
$$
 \boxed{\quad
       1-|R(\zeta,\lambda)|^2\le C b_\lambda/\xi^2,\qquad
           |\partial_\zeta R(\zeta,\lambda)|\le C b_\lambda/\xi^2 .
       \quad}                                                       \tag{5}
$$
第一项在 $|t-\xi|\ge\xi/8$ 使用 (4) 和 Poisson 核，在内段用 $l(t,\lambda)\le C/\xi^2$。对第二项取光滑内截断，支在 $|t-\xi|\le\xi/8$ 且于 $|t-\xi|\le\xi/16$ 为一。外段的导数由 (4) 给出。内段 $l$ 乘截断的第 $j$ 阶导数至多 $C\xi^{-2-j}$，$0\le j\le2$，因为 $t-\lambda\ge\xi/8$。对导数积分先在 $t$ 分部一次，再在以 $\Re\zeta$ 为心、半径 $\xi/4$ 的区间内扣掉分子的中心值。常数项的 Cauchy 积分有绝对常数界，差项由第二阶导数支付，得 $O(\xi^{-3})$。这也给在所述正实段的连续延拓。估计中若需增大 $\xi$ 的起始值，最后 (1)–(3) 在余下有限段只需放大常数。

令 $p=1/2-i\zeta,\ s=1-p$。用[两种 Mellin 式 (7)](../nulljump/reverse.md#两种-mellin-公式)及[Gamma 消去](../nulljump/pointwise.md#固定谱带)，得
$$
       n(\zeta)=R(\zeta,L)
            \frac{s}{p} e^{-\pi L/2}
                         \frac{\Gamma(p+iL)}{\Gamma(p)}\,v .         \tag{6}
$$
先对 $L$ 紧谱窗使用即可。确实 $a$ 与 $b e^{-\pi L}$ 合并的两指数之和为
$2 e^{-\pi L/2}\sin(\pi s/2)$，与三半阶系数的分母消去。Gamma 商在开上半平面无极点，故用解析唯一性可越过第一条带。实轴按谱截断后取边界，再穷尽各带。

在 $r>0$ 或 $\zeta=\xi+i$，写 $n(\zeta)=d(\zeta,L)v$。有
$$
  \begin{aligned}
    |d(r,\lambda)|^2
       &= |R(r,\lambda)|^2
                   \frac{1+e^{-2\pi r}}{1+e^{-2\pi(r-\lambda)}},\\
    |d(\xi+i,\lambda)|^2
       &=\frac{|R(\xi+i,\lambda)|^2}{\xi^2+9/4}
             \big((\xi-\lambda)^2+1/4\big)
                   \frac{1+e^{-2\pi\xi}}{1+e^{-2\pi(\xi-\lambda)}} .
  \end{aligned}                                                       \tag{7}
$$
特别取
$$
                      \Delta_\xi=\|m(\xi+i)\|^2-\|n(\xi+i)\|^2
                                          \ge0 .
$$
以 $\xi^2+9/4$ 乘回，在 $I$ 内指数比只差 $O(e^{-\pi\xi/2})$。由 (5)，
$$
 \begin{aligned}
    (\xi^2+9/4)\Delta_\xi
      &\le \xi^2+9/4-\mathcal D(\xi)/A
               -\int_I(\xi-\lambda)^2d\rho+C\int_I b_\lambda d\rho\\
      &\le 2c\xi-\mathcal D(\xi)/A-T(3\xi/4)
           -\int_{\lambda>3\xi/4}(2\xi\lambda-\xi^2)d\rho
                                    +C\int_I b_\lambda d\rho+C .
 \end{aligned}                                                       \tag{8}
$$
最后负半轴大尾用谱律反射，指数小。$\int_I b_\lambda d\rho$ 至多
$1+C\sqrt{T(3\xi/4)}$，只需在第二个平方因子用 $\log^2(2+|\lambda|)\le C(1+|\lambda|)$ 及有限一阶绝对矩。若另有对数加权的一阶矩，则直接有共同常数上盖。在 $\lambda>3\xi/4$ 时 $2\xi\lambda-\xi^2\ge 2\xi\lambda/3$。吸收一次平方根即得 (1) 和
$$
                     0\le\Delta_\xi\le C k_\xi/\xi^2 .             \tag{9}
$$

对于三迹反交换的对数式，先从 (1) 得 $T(R)=O(\log R)$，因而对数加权的一阶矩有限。回到 (8)，在 $\lambda>\xi$ 保留 $\xi\lambda$ 便得
$$
 T(3\xi/4)+\xi\int_{\lambda>\xi}\lambda\,d\rho+
            (\xi^2+9/4)\Delta_\xi
                          \le(384K_*/\pi)\log\xi+O(1).
$$
这只是一份上盖，三项不能重复使用为三份独立的下界。

## 实轴单位窗

仍在 $I$ 上。当 $|\Re\zeta-\xi|\le2,\ 0\le\Im\zeta\le3$，有
$$
         |\partial_\zeta d(\zeta,\lambda)|\le C(1+|\lambda|)/\xi .
$$
确实 $\psi_0=\Gamma'/\Gamma$ 的导数按 Euler 乘积为
$\sum_{n\ge0}(n+p)^{-2}$。在 $p$ 与 $p+i\lambda$ 间的竖段，模和至多 $C/\xi$，因虚部绝对值至少 $\xi/8$。故 Gamma 商的对数导数至多 $C|\lambda|/\xi$。$(s/p)'$ 为 $O(\xi^{-2})$，(5) 的外因子在该段离零，导数亦受所需上盖。先由 (7) 在实轴取得绝对值上盖，再积分对数导数得到竖段内一致上盖，证所写导数估计。

由 (1)，$\rho(\lambda>3\xi/4)\le C k_\xi/\xi^2$。正高尾上 (7) 两行的乘子均一致有界，在 $\lambda>\xi$ 时还用指数项。负尾仍有反射律。于是对 $|r-\xi|\le1$，由 (5) 和 (7)，
$$
   1-\|n(r)\|^2+\|n(r)-n(\xi+i)\|^2\le C k_\xi/\xi^2 .
                                                                    \tag{10}
$$
其中低带上的导数平方只须 (1) 的 $T(3\xi/4)$。对几乎处处的实 $r$，
$$
        \|m(r)-Z(r)^*n(r)\|^2\le\|m(r)\|^2-\|n(r)\|^2
                                             \le1-\|n(r)\|^2 .
$$
另外以 $z=\xi+i$，将 $Z(r)^*n(z)$ 按 Poisson 权平均，恰得 $Z(z)^*n(z)$，故
$$
      \int_{\mathbb R}P_1(r-\xi)
               \|Z(r)^*n(z)-m(z)\|^2\,dr\le\Delta_\xi .
$$
这是展开平方，第一项至多 $\|n(z)\|^2$，交叉项恰好减去两倍同一数。Poisson 权在所取单位窗有共同正常数下盖。三项合用即证 (2)。同一计算可在任一固定宽度的窗上使用，常数依赖窗宽。

还有一个实轴读法。以同一个 $z$ 取
$$
       \int_{\xi-1}^{\xi+1} \big(1-\|m(r)\|^2\big)\,dr
                                      \le C k_\xi/\xi^2 .
$$
这是 (10) 给出的上盖。实轴端点未先要求等距，(2) 也没有声称边值的导数在每一点存在。

## 形状

对 $Z(z)$ 的源目标形状测量，因形状分离支撑和收缩性，可以使用[带权耦合 (1)–(4)](coupling.md#结论)。该证明只用有界解析、实轴几乎处处收缩和分离上盖。取 $z=\xi+i$，有
$$
   |\langle m(z),G(\nu)m(z)\rangle
       -\langle n(z),G(\tau)n(z)\rangle|
                \le\|G\|_\infty\Delta_\xi+
                                   \operatorname{Lip}(G)\sqrt{\Delta_\xi}.
$$
另一方面 (1)、(5) 和 (7) 给
$$
         \int\left||d(z,\lambda)|^2-1+2\lambda/\xi\right|\,d\rho
                                      \le C k_\xi/\xi^2 .
$$
内带的余项用 $C(1+\lambda^2+b_\lambda)/\xi^2$，外带使用 (1) 的尾一次矩及反射律。$G(\tau)$ 与 $L$ 强交换，所以两估计合并即得 (3)。

本页真实边界上的结论只作局部平方平均。$k_\xi$ 的无条件上盖是 $O(1+\xi)$，在固定真高度已有 $D$ 的一阶相消时才能继续提高速度。未由此得到 $\int\lambda^2d\rho<\infty$。
