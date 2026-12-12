# 真实长度与复质量取值之间的高斯距离上盖

ising-max-10，Lacia。固定题定任一实际切线，同一增广网，用[传递 (1)–(2)](transfer.md)、[反对称项 (3)](gram.md)及所列候选前提。沿用 02 [内部型 (1)–(5)](../../20261211-ising-c4-02-entropy/review/internal.md)及[径向速度](../../20261211-ising-c4-02-entropy/critical/radial.md)（blob 117ab71c、2bf442fd）。这些输入在奇正质量空间使用。$\mathcal B$ 为有号质量变换，$A(b)$、$V_t(b)$ 及模质量 $r>0$ 如传递稿，$\beta=\Im b>0$。

## 结论

对半轴上的任意实有界 Lipschitz 函数 $g$，置
$$
          g_*(l)=\sup_{r\ge0}\left(g(r)-\frac\beta2(r-l)^2\right).
$$
则
$$
    \boxed{\qquad
             \|e^{g(r)}A(b)\xi\|\le\|e^{g_*(\Lambda)}\xi\|
                       \qquad(\xi\in\mathcal K).
           \qquad}                                                  \tag{1}
$$
特别对任意非空 Borel 集 $D,E\subset[0,\infty)$，
$$
       \boxed{\qquad
        \big\|\mathbf1_D(r) A(b) \mathbf1_E(\Lambda)\big\|
                          \le e^{-\beta\,\operatorname{dist}(D,E)^2/2}.
                    \qquad}                                         \tag{2}
$$
还有一份不带 Gaussian 的表述。取有界下界的连续函数 $U(r)$，令
$U^*(p)=\sup_{r\ge0}(pr-U(r))$。对任一有限真长度输入 $v$，
$$
     \boxed{\qquad
      |b|\int_0^\infty e^{-2U(r)}
                   \|(\mathcal B v)(br)\|^2 dr
                      \le\|e^{U^*(\beta\Lambda)}v\|^2 .
             \qquad}                                                 \tag{3}
$$
右边允许为无穷。特别 $U$ 取区间 $[0,R]$ 的凸分析指标（区间内零、以外正无穷），则
$$
        |b|\int_0^R\|(\mathcal B v)(br)\|^2 dr
                                 \le\|e^{\beta R\Lambda}v\|^2 .      \tag{4}
$$
这保留了取值射线的长度而不是只给整份复取值变换的收缩。

## 带移动权的微分

令 $\kappa=i/(4b)$，写 $y(t)=V_t(b)\xi$。先取长度有界的 $\xi$，$t$ 在严格的有限内段 $2<t_0\le t\le t_1$。按[反对称项 (3)](gram.md)，
$$
         y'=-\kappa H y+\frac1{4t}[H,Q]y
$$
在一阶质量型上成立。具体这里的初始热波改为
$e^{-(t-2)\kappa H}e^{ibQ/2}\xi$。按初始长度上界 $R$，余弦分片的实衰减为
$\exp[-\beta(\Lambda-R)^2/(t-2)]$ 的量级，保留任意小的相对损失即可。该指数比正权的 $\beta\Lambda^2/t$ 有严格二次余量，故同样能撤去紧长度正则化，并对热时间求导。

取 $\varphi(t,r)$ 实光滑有界，空间一、二阶导数及时间导数有界。记 $h=\varphi(t,2\Lambda/t)$，$w=e^h y$。在双重对易子中 $[e^{2h},[H,Q]]=4\Lambda\,\partial_\Lambda e^{2h}$，故微分 $\|w\|^2$ 时，$[H,Q]/(4t)$ 的贡献与 $2\Lambda/t$ 的时间导数相消。只余下
$$
   \frac12\partial_t\|w\|^2
       =\left\langle w,(\partial_t\varphi)(t,2\Lambda/t)w\right\rangle
                      -\Re\big[\kappa\,\mathfrak m(e^h w,e^{-h}w)\big] ,
$$
$\mathfrak m(u,v)=\langle Mu,Mv\rangle$。在内积右线性规范下，指数型为 $\|Mw\|^2-\|h' w\|^2$ 加一纯虚项，$h'=\partial_\Lambda h$，虚项模至多 $2\|Mw\|\|h'w\|$。这是对 $h$ 的实相位取全体参数，使用质量正性，再延到实指数。不需 $h$ 在原点为偶，因可将 $\Lambda$ 换成 $\sqrt{Q+\epsilon^2}$，用径向链式及正长度性去极限。无穷端先用恒定截断再去掉。于是配方给
$$
      \boxed{\qquad
         \frac12\partial_t\|w\|^2
         \le \left\langle w,\left(\partial_t\varphi+
                       \frac{|\partial_r\varphi|^2}{\beta t^2}
                            \right)(t,2\Lambda/t)\,w\right\rangle.
                 \qquad}                                            \tag{5}
$$
这里 $4|\kappa|^2/\Re\kappa=1/\beta$。

## 终值与长度窗

写 $s=(1/2-1/t)/\beta$，$S=1/(2\beta)$。把 $g$ 偶延到实轴，置
$$
        f(s,x)=\sup_{u\in\mathbb R}
             \left[g(u)-\frac{(u-x)^2}{4(S-s)}\right],
                           \qquad 0\le s<S .
$$
它有一致时空 Lipschitz 界，因改用 $u=x+(S-s)v$ 时可以把 $|v|$ 限于 $4\operatorname{Lip}g$。在其可微点，对任一达到上确界的固定 $u$ 求偏导即得 $f_s+f_x^2=0$。按时空光滑卷积和凸性，在严格内段得到 $f_{\epsilon,s}+f_{\epsilon,x}^2\le0$。将 $\varphi(t,r)=f_\epsilon(s(t),r)$ 用于 (5)，积分后令卷积宽度趋零。于是 $\|e^{f(s,2\Lambda/t)}V_t(b)\xi\|$ 随 $t$ 非增。

$t\downarrow2$ 时 $V_t(b)$ 强趋恒等。由 03 收缩，只需先在紧长度测试上作弱极限，两个正负长度指数抵消，右端热波用强连续性，弱极限为恒等就有强极限。$f(0,l)=g_*(l)$，因 $l\ge0$ 且偶延。$t\to\infty$ 时 $f(s,\cdot)\to g$ 一致，用传递稿 (2) 得 (1)，再由普通稠密性放到一般 $\xi$。

取 $g(r)=-n\min(1,\operatorname{dist}(r,D))$，令 $n\to\infty$，则 $g_*(l)$ 递减到 $-\beta\operatorname{dist}(l,D)^2/2$，证 (2)。在传递稿 (1) 令 $\xi=e^{-ibQ/2}v$，再在本稿 (1) 令 $g(r)=\beta r^2/2-U(r)$。此时
$g_*(l)=U^*(\beta l)-\beta l^2/2$，高斯项全部相消。无界或非 Lipschitz 的 $g$ 可先仅取任意紧段上的有界连续值，段外负无穷。具体将这一上半连续函数从上用有界 Lipschitz 函数递减逼近，可取 $\max(-n,\sup_u[g(u)-n|x-u|])$。对每个固定 $l$，求 $g_*$ 的位置可限于共同紧段，故该处也递减收敛。然后穷尽紧段即得 (3)，同理允许 (4) 的指标。

在 $b=i$，取 $v=J_X\chi$、$\chi$ 为偶的紧时宽 Schwartz 质量窗时，$\mathcal B v$ 在虚轴即 $\chi(i r)\Psi(i r)$。因此 (3) 给只用真实长度谱上盖中线谱的一族不等式。这里还没有从上盖取得[中线判据 (2)](middle.md)所需的反向。
