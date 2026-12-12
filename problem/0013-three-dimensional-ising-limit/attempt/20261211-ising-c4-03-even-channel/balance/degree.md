# 单一高阶长度矩的强极限与选择判据

本端 ising-03，Lacia。2026-12-12 UTC。采用[实热窗 (1)–(6)](window.md)、[实热波 (1)–(10)](thermal.md)、[临界热核 (8)](analytic.md#增广网的全复参数积分)、02 [内部型 (3)–(5)](../../20261211-ising-c4-02-entropy/review/internal.md)及各自的候选条件。仍取题定模型的实际磁切线与内菱形增广网。本文只需单切线和普通单位换元，允许磁质量谱有奇异部分。

## 只比较一个阶数

写 $G_{r,X}=J_X[e^{-r m^2}]$。将同一向量在两种算子下的谱矩记为
$$
       b_n(X)=\frac{\|\Lambda_X^n G_{1,X}\|^2}{2^n n!},
                \qquad
       h_n(X)=\frac{\|(2M_X)^n G_{1,X}\|^2}{2^n n!} .
$$
两者有限，后者严格正。下式足以得到**完整 Comparator C**，
$$
         \boxed{\qquad
          \limsup_{n\to\infty}\ \inf_X
                \frac{\|\Lambda_X^n G_{1,X}\|^2}
                     {\|(2M_X)^n G_{1,X}\|^2}\ \ge\ 1 .
                  \qquad}                                          \tag{1}
$$
等价的逆否结论为，若 C 失败，存在 $\epsilon>0$ 使每个充分大的整数 $n$ 都有一枚实际切线 $Y$ 在该阶满足 $b_n(Y)\le(1-\epsilon)h_n(Y)$。对任意预先指定的 $0<c<d<\infty$，可固定一枚源切线 $X$，在
$$
      Y=\sigma_{\log\sqrt{n/(2y)}}X,\qquad c^2<y<d^2
$$
中取该阶所需的 $Y$。$\epsilon$ 和 $X$ 可以依赖 $c,d$。没有证明 (1) 的下界。

## 强极限

设 $q_R=R K_X(R)$，$K_X$ 为单位轴距二点取一的磁二点，$Y_R=\sigma_{\log R}X$。取 $r=n/(2y)$，定义
$$
       B_n(y)=n q_{\sqrt r} b_n(Y_{\sqrt r}),\qquad
       H_n(y)=n q_{\sqrt r} h_n(Y_{\sqrt r}) .
$$
[实热窗稿](window.md#固定切线的局部极限)给 $\nu_X\ll dm$，由
$\int e^{-2a m^2}d\nu_X(m)=U_X(a)$ 确定。令
$$
        b_X(y)=\frac{\sqrt y}{2}\frac{d\nu_X}{dm}(\sqrt y),
       \qquad \pi(m)=m^2 .
$$
故 $\pi_*\nu_X=b_X(y)dy/y$。在 $(0,\infty)$ 上有
$$
  \boxed{\begin{aligned}
     B_n &\longrightarrow b_X
                       &&\text{强于 }L^1_{\rm loc}(dy/y),\\
     H_n(y)\,dy/y &\longrightarrow \pi_*\rho_X
                       &&\text{局部弱收敛}.
  \end{aligned}}                                                     \tag{2}
$$
因而若 C 失败，按实热窗稿 (2) 选 $X$ 使 $\nu_X((c,d))<\rho_X((c,d))$。可在 $(c^2,d^2)$ 内取非负连续紧窗 $\chi$，使 $\int\chi\,d\pi_*\nu_X<\int\chi\,d\pi_*\rho_X$。由 (2) 得所有充分大的 $n$ 都有
$\int\chi B_n\,dy/y\le (1-2\epsilon)\int\chi H_n\,dy/y$，取某个固定 $\epsilon>0$。故在该窗内有 $B_n\le(1-\epsilon)H_n$ 的点。这证明 (1) 所述推论。下面证明 (2)。

## 临界热波的移动长度测试

在固定 $X$ 上去掉下标，$H=M^2,\ \kappa=\Lambda^2$。固定 $a>0$，设
$$
       v_r=e^{\kappa/(4(r+a))}G_r,\qquad
       m_r=\frac{\Lambda}{2(r+a)},\qquad
       P_r(I)=\|\mathbf1_I(m_r)v_r\|^2 .
$$
则
$$
 \begin{aligned}
       P_r &\longrightarrow P_\infty=e^{-2a m^2}\nu_X(dm)
                              &&\text{作为有限测度弱收敛},\\
       \int_R^\infty\|M v_r\|^2 dr
             &=\tfrac12(\|v_R\|^2-U_X(a))\longrightarrow0 .
 \end{aligned}                                                       \tag{3}
$$
第一式对 $\exp(-2t m^2)$ 测试，所得权为
$\exp(\kappa/(2(r+a)) -t\kappa/(2(r+a)^2))$，相应参数
$(r+a)^2/(r+a-t)-r\to a+t$。由固定参数夹逼及 $t=0$ 的总质量收敛即得。第二式取临界热核稿 (8) 的 $z=i$，初始波 $v_R$，截口 $4(R+a)$ 到 $4(r+a)$。沿程波恰为 $v_r$，换元 $dS=4dr$ 即得。

以下对实测试 $\Phi(r,m)$ 使用
$$
 \begin{split}
     \left|\frac d{dr} P_r(\Phi(r,\cdot))
                  -P_r(\partial_r\Phi(r,\cdot))\right|
        \le {}&2\|\Phi\|_\infty\|M v_r\|^2\\
               &+\frac{\|\partial_m\Phi\|_\infty}{r+a}
                         \|v_r\|\,\|M v_r\| .
 \end{split}                                                        \tag{4}
$$
右侧上确界可取当前 $r$。只需 $\Phi(r,m_r)$ 在 $\kappa$ 上是光滑迅降函数，依赖 $r$ 在正紧段连续可微于算子范数，并可按链式微分。本页下用的测试均为 $\kappa$ 的多项式乘高斯再作有限参数积分，负半轴可光滑截断延拓。

核实 (4) 的域。记 $\mathscr V=\operatorname{Dom}M\cap\operatorname{Dom}\Lambda$，
$d=i[H,\kappa]/4$ 按 02 的抛物线型定义。$v_r$ 在底空间强可微，在每个正紧 $r$ 段有严格长度指数余量，见[实热波稿 (4)](thermal.md#长度指数域)。由 (3)，几乎处处 $v_r\in\mathscr V$。此时按 $\mathscr V^*$ 读取，
$$
         v_r'=-H v_r-\frac i{r+a}d v_r .
                                                                    \tag{5}
$$
确实设 $\lambda=1/(4(r+a))$，先以紧 $\kappa$ 谱的 $\eta\in\mathscr V$ 测试。由
$e^{-it\kappa} H e^{it\kappa}=H+4t d+4t^2\kappa$，
$$
       \langle M e^{\lambda\kappa}\eta,M e^{-\lambda\kappa}v_r\rangle
          =(H+4i\lambda d-4\lambda^2\kappa)(\eta,v_r).
$$
两槽均紧谱时在第一槽用 $e^{i\bar t\kappa}$、第二槽用 $e^{it\kappa}$，延拓到 $t=i\lambda$。在紧谱上乘固定光滑截断后，可用 Fourier 反演及 $\|M e^{it\kappa}w\|\le\|Mw\|+2|t|\|\Lambda w\|$ 验证整图全纯。一般第二槽先乘 $\chi_0(\kappa/N)$，$\chi_0$ 光滑紧支且零附近为一。按同一 Fourier 公式和图强连续，截断在 $\mathscr V$ 强趋一。$e^{-\lambda\kappa}$ 在图上有界，只须在负半轴延为 Schwartz 函数。故等式可取极限。配对 $G_r'=-H G_r$ 并加指数权导数 $-4\lambda^2\kappa v_r$，二次项抵消，得 (5)。再由紧谱测试的图稠密性解除第一槽截断。

对 $F=f(\kappa)$，$f$ 实 Schwartz，按 02 抛物线共轭及其一次系数，
$$
   i[d,F]=2\kappa f'(\kappa),\qquad
   \tfrac12[F,[H,F]]=4\kappa f'(\kappa)^2 .
$$
可先对两份指数波计算，混合二次项为
$-4tu\,\kappa e^{i(t+u)\kappa}$，再作 Fourier 积分。还得到
$$
            \|M Fw\|\le \|F\|\|Mw\|+
                             \|2\Lambda f'(\kappa)\|\,\|w\| .
                                                                    \tag{6}
$$
取 $K>\sup_{x\ge0}|f(x)|$，将 $F$ 与 $(K^2-F^2)^{1/2}$ 的二次式相加，后者在非负轴可写成常数加迅降函数。第二个左侧的质量范数平方非负，故
$$
       \|M Fw\|^2\le K^2\|Mw\|^2+
         \frac{K^2}{K^2-\sup_{x\ge0}|f(x)|^2}
                                    \|2\Lambda f'(\kappa)\|^2\|w\|^2 .
$$
优化 $K$ 得 (6)，这里的 $\|F\|$ 可取非负轴上的上确界。

令 $F=\Phi(r,m_r)$。由 (5)，在 $\langle v_r,Fv_r\rangle$ 的导数中，$i[d,F]/(r+a)$ 正好抵消 $m_r$ 的显参数导数。扣除 $P_r(\partial_r\Phi)$ 后为
$-2\Re\langle M v_r,M Fv_r\rangle$。以 (6) 控制即得 (4)。左侧原函数局部连续可微，几乎处处的右侧控制可以直接积分。

## 在热时上先取原函数

置 $D_n(u)=e^{-u}u^n/n!$。由[实热窗稿 (4)](window.md#把任意一个窗磨宽)的换元，
$$
 \begin{aligned}
     B_n(y)&=n\int (1+a/r)^n D_n(2(r+a)m^2)\,dP_r(m),\\
     H_n(y)&=n\int D_n(2r m^2)\,d\rho_X(m),
                       \qquad r=n/(2y) .
 \end{aligned}                                                       \tag{7}
$$
固定 $0<\alpha<\beta$，让 $\chi$ 遍历 $(\alpha,\beta)$ 中实光滑紧窗，$\|\chi\|_\infty\le1$。记
$$
       \Phi_n(r,m)=
          \int_0^r \chi(n/(2t)) (1+a/t)^n
                         n D_n(2(t+a)m^2)\,\frac{dt}{t}.
$$
对 $n\ge2$ 有一致界
$$
     \|\Phi_n\|_\infty\le C,\qquad
                         \|\partial_m\Phi_n\|_\infty\le C\sqrt n .
                                                                    \tag{8}
$$
这里 $C$ 可依赖 $\alpha,\beta,a$，不依赖 $\chi$ 的任何导数。确实非零段 $t\asymp n$，故 $(1+a/t)^n$ 一致有界。对 $m>0$ 换元 $u=2(t+a)m^2$，$dt/t\le C\,du/u$，而 $nD_n(u)du/u$ 是 Gamma 概率，形状参数 $n$、率一。对 $m$ 微分多出的模为 $2|n-u|/m\le C\sqrt n\,|n-u|/\sqrt u$。该概率下 $\mathbb E((n-u)^2/u)=n/(n-1)$，得 (8)。$m=0$ 用连续性。

在 (4) 用 $\Phi_n$，从 $r_0=n/(2\beta)$ 积到无穷。在上端，$\Phi_n$ 对 $r\ge n/(2\alpha)$ 不再改变，故可用 (3)。以 $\epsilon_n=\int_{r_0}^\infty\|M v_r\|^2dr$ 记剩余积分，得到
$$
 \left|
    \int\chi(y)B_n(y)\,\frac{dy}{y}
             -\int\Phi_n(\infty,m)e^{-2a m^2}\,d\nu_X(m)
 \right|
       \le C_X(\epsilon_n+\sqrt{\epsilon_n})\longrightarrow0.
                                                                    \tag{9}
$$
确实 (7) 与 $dy/y=-dr/r$ 给左侧第一项，误差只须
$\sqrt n\,(\int_{r_0}^\infty (r+a)^{-2}dr)^{1/2}=O(1)$。这一步将单个窄峰的高度留在热时积分内部，因而不用任何先验的收敛速率。

## 普通近似单位

将 (9) 第二项再写回 $y$，得到
$$
       \int\chi(y)
       (1+2ay/n)^{2n}
            \int nD_n(n m^2/y)e^{-4a m^2}d\nu_X(m)\,\frac{dy}y .
                                                                    \tag{10}
$$
这是因为
$D_n(2(r+a)m^2)=(1+a/r)^n e^{-2a m^2}D_n(2rm^2)$。内积分在对数变量上为
$e^{-4ay} b_X(y)$ 与概率核 $nD_n(ne^x)$ 的卷积，核的方向可按变量反射。Gamma 概率下 $u/n\to1$ 依概率成立，故这是一次范数下的近似单位。输入可积，因为 $U_X(2a)<\infty$。外面的因子在 $[\alpha,\beta]$ 上一致趋于 $e^{4ay}$。由 (9) 对所有 $\chi$ 一致，即得 (2) 第一行。这里用光滑紧窗刻画局部一次范数，可先在略大的开区间取测试。

对 (7) 第二行在 $dy/y$ 上配 $\chi$，同一 Gamma 变量给
$$
      \int \chi(y) H_n(y)\frac{dy}{y}
            =\int \mathbb E[\chi(nm^2/u)]\,d\rho_X(m) .
$$
被积函数逐点趋于 $\chi(m^2)$。对大 $m$，非零时 $u/n\ge m^2/\beta$，以任意固定次数的 $u/n$ 一致矩给大端可积上盖。小端用磁质量局部有限性。这给 (2) 第二行。

**版本和边界。** 2026-12-12 08:46 UTC 实热窗稿 SHA256 前缀 04cbb3839b0e，实热波、临界热核、内部型的 Git blob 依次为 52391cfc96b9、f0522747e216、117ab71c6d9a。强极限只在缩放参数的局部一次范数成立，未获每一点的高阶渐近。单阶比较本身仍待真实模型的反向输入。
