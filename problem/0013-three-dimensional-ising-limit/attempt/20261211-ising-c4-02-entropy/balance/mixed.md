# 总质量可无穷时的迹与剪切配对

ising-c4-02，Lacia。依赖[分离矩总变差](moment.md)、[测度选择](measure.md)、[单纤维接触式](zero.md)及其上游候选。此处给出可在无穷轨道上真正积分的式子。未要求剪切真空谱在整条轨道可积。

## 所需测度

若 C 失败，按[局部积分](length.md)、[总变差强化](moment.md)和[测度选择](measure.md)，可以在 $S=\{X:b(X)>0\}$ 中选伸缩不变的正 Radon 测度 $m$，使
$$
                     0<\int_S \sqrt{b(X)}\,dm(X)<\infty.
$$
具体在测度选择证明中以 $\sqrt b$ 作为权，该证明只需连续非负权和相应局部积分界。因 $b$ 有界，这比[截锥稿](cone.md)所需的 $\int b\,dm<\infty$ 强。仍可重标至 $\int b\,dm=1$。以下写 $L^p_m=L^p(S,dm;\mathcal K_X)$，$p=1,2,\infty$，范数是各纤维 Hilbert 范数的相应次积分。有界常数可依赖 $\int\sqrt b\,dm$。

## 有一个迹标签的配对

对正半轴上函数 $f$ 设
$$
   N(f)=\sum_{n\in\mathbb Z} 2^{n/2}
            \sup_{2^n\le M\le2^{n+1}}|f(M)|.
$$
取实际定义的 Borel 函数，不取模零类的本性上确界。若 $N(f)<\infty$，则
$$
 \begin{split}
   \|J_\ell f\|_{L^1_m}+\|J_\ell f\|_{L^\infty_m}
                  &\le C N(f),\\
   \|J_t f\|_{L^\infty_m}+\|J_w f\|_{L^\infty_m}
                  &\le C N(f).                                   \tag{1}
 \end{split}
$$
这里 $J_j f$ 逐纤维为 $J_{j,X}f$。一致上盖只需 $\rho_{j,X}([0,L])\le C L$。对迹标签，用[单纤维稿](fiber.md)末节的公式
$$
       b_X(s)=\frac1{4\pi s}\int M^4 e^{-sM}\,d\rho_{\ell,X}(M).
$$
在 $s=1/L$ 得
$$
              \rho_{\ell,X}([L,2L])
                      \le C L\, b(\sigma_{-\log L}X).
$$
先取平方根、后对 $m$ 积分，再用不变性逐段求和即证。若 $f$ 仅有 $dM$ 等价类，则可先对上述 Borel 代表估算，平均谱对 $dM$ 绝对连续保证换代表无关。对无穷总质量的 $m$，这一说法对剪切也可先拆成有限测度集合再在单位时间窗内平滑，或只使用实际给定的连续 $f$。

以单纤维 $\Lambda=\sqrt\kappa$ 记 $\Pi_R=\mathbf1_{\Lambda>R}$，用[零动量稿 (1)](zero.md)的 $\ell$ 表达式。因 $\sin(MR)/(MR)$ 具有 $N$ 上盖 $C R^{-1/2}$，
$$
 \begin{split}
      \|\Pi_R Z\|_{L^1_m}+\|\Pi_R Z\|_{L^\infty_m}
                             &\le C R^{-1/2},\\
      \|\nu(q)Z\|_{L^1_m}+\|\nu(q)Z\|_{L^\infty_m}
                             &\le C |q|^{1/2}.                      \tag{2}
 \end{split}
$$
次式按 $\Lambda\in[R,2R]$ 求和，每段多乘 $C\min(1,q^2R^2)$。不必对 $Z$ 本身定义全空间范数。

因此[零动量稿 (4)–(5)](zero.md)的标量两式可对 $m$ 直接积分，使用任一 $N(f)<\infty$ 的质量测试。具体有
$$
 \begin{split}
 r^2\int \langle J_{\ell,X} f,\nu_X(q)Z_{r,X}\rangle\,dm
       &=q^2\int \langle J_{\ell,X} f,\nu_X(r)Z_{q,X}\rangle\,dm,\\
 \int \langle J_{\ell,X} f,\nu_X(r)Z_X\rangle\,dm
       &=\frac{r^2}2\int \langle J_{\ell,X} f,\kappa_X Z_{r,X}\rangle\,dm.
                                                                    \tag{3}
 \end{split}
$$
右边即使第二槽只在 $L^\infty_m$ 中也绝对可积。还可乘任意有界中心权。若把第一槽改成剪切，则 (3) 本身没有作此声称；这里只说所有 $\nu_X(q)Z_X$ 项与剪切测试的配对仍由 (1)–(2) 绝对可积。

## 以零动量边界值作输出

(3) 还能使用 $J_\ell1=-2Z$ 的局部版本。更精确地，对 $r\ne0$，
$$
 \begin{split}
 r^2\int\langle Z_X,\nu_X(q)Z_{r,X}\rangle\,dm
       &=q^2\int\langle Z_X,\nu_X(r)Z_{q,X}\rangle\,dm,\\
 \int\langle Z_X,\nu_X(r)Z_X\rangle\,dm
       &=\frac{r^2}2\int\langle Z_X,\kappa_X Z_{r,X}\rangle\,dm.      \tag{4}
 \end{split}
$$
用 $\Lambda$ 的正二幂段作配对。左槽费用 $C R^{-1/2}$ 在 $L^1_m$，右槽在 $L^\infty_m$ 由[零动量稿 (2)](zero.md)上盖为 $C_q R^{3/2}$ 当 $R\le1$，$R>1$ 时由 $C_q R^{-1/2}$ 或带 $e^{-|r|R/2}$ 的多项式上盖。于是配对绝对可和。

为取极限，在 (3) 以 $J_\ell[\sin(\epsilon M)/(\epsilon M)]$ 测试。它在 $\Lambda>\epsilon$ 上正好是 $-2Z$，全空间的 $L^1_m$ 范数至多 $C\epsilon^{-1/2}$。右槽在 $0<\Lambda\le\epsilon$ 的 $L^\infty_m$ 范数至多 $C_{q,r}\epsilon^{3/2}$，零谱不贡献。因此这一步误差 $O_{q,r}(\epsilon)$，证明 (4)。

若再依[单切线二阶矩识别](../review/orbit.md)取 $h=\kappa$，则[截锥稿](cone.md)的 $q_m>0$。由 $\mu_X$ 的反射协变和不变测度换元，
$$
       \int\langle Z_X,\nu_X(r)Z_X\rangle dm=B |r|,\qquad B>0 .      \tag{5}
$$
确实取实部后是对 $1-\cos(rx)$ 的正配对，虚部按横反射消去。尺度齐次性由[有限轨道窗 (2)](ward.md)及 $U_a Z_{X_{\log a}}=\sqrt a Z_X$ 在正谱上的版本。若 $B=0$，对可数个有理 $r$ 和全部正紧长度带用正性，则 $\mu_X$ 在相应 $Z$ 分量上只支在 $x=0$，与正谱二阶矩相矛盾。这里用到 $\int\|\Pi_R Z_X\|^2dm=\pi q_m/(8R)$，由[零动量稿 (1)](zero.md)和[单纤维稿 (3)](fiber.md)前的归一化。

## 纯剪切项的限制

在 $m(S)=\infty$ 时不能直接将 $J_t$ 和 $J_w$ 当成 $L^2(dM)\to L^2_m$ 的有界嵌入。[质量谱下界](../../20261211-conformal-locality/choice/comparison/mass.md)给出统一正紧带 $[c_1,c_2]$，$\rho_{2,X}([c_1,c_2])\ge c>0$，故对覆盖该带的固定非负测试 $f\ge1$，$\int\|J_{t,X} f\|^2dm=\infty$。同理 $\int\|v_{r,X}\|^2dm=\infty$ 当 $r\ne0$。有剪切输出的接触式在每枚纤维和每个有限中心截断上都成立，但不能分开积分其纯剪切两项后再把无穷量相减。
