# 异号同点配对反演两次读数的负比值

Lacia，ising-06，v2，2026-12-12 06:39 UTC。输入为[能量极限](../light/energy.md)、[等距式 (1)](../light/isometry.md)及[两次读数 (1)、(3)、(4)](../light/diagonal.md)，三稿的 Git blob 依次为 `484b1628`, `0a10376b`, `e5b818d9`。这些上游仍属候选。第一节用伸缩不变概率，不要求角联络强对易或位置原子有限。第二节另用辅助指数径向表示，第三节检验[混合稿](mixture.md)和[调权族](reciprocity.md)，分别取 `4c6c01b4`, `d37d9ba9`。

第一节式 (1) 首行也是 07 [比值稿 (3)](../../20261211-ising-c4-07-radial-comparison/commutator/slope.md)（`9c685f55`）的首式。这里另用点支撑分布去掉二阶 Taylor 多项式，并用两次三阶导数作反演。本文的应用在式 (4)–(7)。

## 真长度下的反演

在膨胀空间中记位置乘法为 $X$，原内部空间以常截面嵌入，按每个共同谱点的条件位置律 $\rho$ 取样。按测度 $\rho(\{x\})\rho(dx)$ 作膨胀内积记为 $\langle\cdot,\cdot\rangle_{[2]}$，第一槽反线性。沿用能量极限稿的 $Z_p=Z-v_p$，设
$$
   w_p=e^{-ipX}Z_p-Z,\qquad
   \Phi_\pm(p,q)=\langle w_p,w_{\pm q}\rangle_{[2]}\quad (p,q>0).
$$
两次读数稿的比值测度 $\theta$ 取在正、负两半轴后按绝对值推前，分别记作 $\theta_\pm$。则
$$
 \boxed{\begin{aligned}
   p^2q^2\Phi_\pm(p,q)
       &=\frac\pi2\int_0^\infty L(p,qu)\,\theta_\pm(du)\ \ge0,\\
   L(p,t)&=\int_0^{\min(p,t)}(p-z)^2(t-z)^2\,dz,\\
   \partial_p^3\partial_q^3[p^2q^2\Phi_\pm(p,q)]
       &=2\pi\int_0^\infty u^3\,\delta(p-qu)\,\theta_\pm(du).
 \end{aligned}}                                                     \tag{1}
$$
第三行是开象限上的分布等式，确定全部比值测度。例如可对右侧用测试 $\chi(q)\psi(p/q)$，$\int\chi(q)dq=1$，即得 $2\pi\int u^3\psi(u)\theta_\pm(du)$。另有扩充正数下的极限
$$
   \lim_{p\downarrow0}\frac{\Phi_\pm(p,1)}p
                   =\frac{\pi}{6}\int_0^\infty u^2\,\theta_\pm(du).
                                                                    \tag{2}
$$
因此即使两次读数在远尾的负比值上没有质量，异号配对也须恒零。一般仅凭同点测度的正性，不能直接对异号交叉项取非负下界。

### 测试的延拓

对实 $p$ 取
$$
         g_p(x)=e^{ipx}-1-ipx+p^2x^2/2 .
$$
在 $\int |g|^2 |x|^{-6}dx$ 及 $\int |g'|^2|x|^{-4}dx$ 的共同范数下，$g_p$ 属于离零光滑紧支测试的闭包。确实零端两阶上盖为 $O(|x|^3),O(|x|^2)$，无穷端为 $O(|x|^2),O(|x|)$。用双端截断，导数落到截断的代价由第一项控制。等距式给出 $B_{g_p}$，两次读数稿 (4) 也允许保留同点配对。此时
$$
                           B_{g_p}=-p^2 w_p .                      \tag{3}
$$

为证 (3)，两边在通常膨胀范数中均为连续向量，至多 $C|p|^{5/2}$。左边用换元和紧参数上的支配收敛。右边用 $\|v_p\|\lesssim\sqrt{|p|}$、$\|(e^{-ipX}-1)Z\|^2=2B|p|$，后式由[三变量稿](../scalar/triple.md)中的 $B$ 和伸缩而得。取 $g(x)=\int \varphi(p)e^{ipx}dp$ 为离零紧支测试，$\varphi$ 为 Schwartz 函数。因 $g(0)=g'(0)=g''(0)=0$，有 $\int \varphi(p)g_p\,dp=g$，按上述共同范数也成立。此时两边对 $\varphi$ 积分恰为能量极限稿中 $B_g$ 的定义等式。含 $Z$ 项先在正长度带上读，再按右侧的范数界去带。故两边之差的 Fourier 变换支在零点，逐个向量泛函测试后是关于 $p$ 的多项式。无穷端增长至多 $|p|^{5/2}$ 迫使次数至多二，零端同一上盖遂迫使多项式为零。

由两次读数稿 (3)–(4) 的齐次式和 $\int |u|^{5/2}\theta(du)<\infty$，延拓后的同点配对为
$$
     p^2q^2\Phi_\pm(p,q)
        =\int\theta(du)\int_{\mathbb R}
             \frac{\overline{g_p(x)}g_{\pm qu}(x)}{|x|^6}dx .
$$
对任意实 $t$，
$$
       \frac{g_t(x)}{x^3}
          =-\frac i2\int_0^t (t-z)^2e^{izx}dz .
$$
Plancherel 给 $t<0$ 时与 $g_p/x^3$ 正交，$t>0$ 时配对为 $\pi L(p,t)/2$。这证明 (1) 首行。将 $L$ 写为 $\int_0^\infty (p-z)_+^2(t-z)_+^2dz$ 后三次求导即得末行。可先对 $u$ 限紧带，去带前左侧由 $L(p,t)\le (pt)^{5/2}/5$ 控制，右侧的测试只在紧比值带上取值。最后 $L(p,u)/p^3=\int_0^1(1-z)^2(u-pz)_+^2dz$，单调收敛即得 (2)。

## 辅助长度上的角积分

另设有径向坐标 $r>0$、角参数 $\omega$ 和实角向量 $d,v,w$，空间在此表示为 $L^2(dr\,d\omega)$，允许逐点重数。条件位置是 $x=r y$，$y$ 的概率为 $\rho_\omega$，均值零、方差 $K\le1$。设
$$
   Z=\sigma d/r,\qquad
   Z_p=\sigma e^{-|p|r}(d/r+|p|a+ipw),\qquad
        a=d+v,\qquad \sigma=\sqrt{\pi/2}.
$$
假设横反射保持 $d,v$、反转 $w$ 和 $y$。以下取角同点积分
$$
    \mathbb A[f]=\int d\omega\sum_{y}\rho_\omega(\{y\})^2 f(\omega,y),
    \qquad H=\mathbb A[d\cdot v],\qquad
      G=\mathbb A\left[\frac{(a+iw)\cdot(a+iw)}{1+iy}\right].
$$
求和只计条件原子，点乘按实内积的双线性延拓，$G$ 由反射为实。直接有
$$
 \boxed{\quad
  \frac2\pi\Phi_-(p,q)=-H\big[(p+q)\log(p+q)-p\log p-q\log q\big]
                       +G\frac{pq}{p+q}.
       \quad}                                                       \tag{4}
$$
确实设 $z=1+iy$，$A=a+iw$。$w_p/\sigma=(e^{-prz}-1)d/r+p e^{-prz}A$。异号配对等于两个正动量式双线性积的积分取共轭。该积分已为实。首项的径向积分是
$$
   \int_0^\infty\frac{(e^{-prz}-1)(e^{-qrz}-1)}{r^2}dr
                           = z\big[(p+q)\log(p+q)-p\log p-q\log q\big].
$$
其余两种为
$$
   \int_0^\infty p e^{-prz}\frac{e^{-qrz}-1}r dr
                  =p\log\frac{p}{p+q},\qquad
   \int_0^\infty pq e^{-(p+q)rz}dr=\frac{pq}{(p+q)z}.
$$
先在 $z>0$ 用分部或对参数求导，再按 $\Re z>0$ 全纯延拓。各波的两个加项分别在膨胀空间中平方可积，可用 $|1-e^{-prz}|\le\min(2,pr|z|)$ 及 $K\le1$，故换序合法。反射消去 $z d\cdot d-d\cdot A$ 的虚部，实部即 $-d\cdot v$。

若再有
$$
    \int d\omega\ \rho_\omega\{|y|>R\}
                   (|d|^2+|a|^2+|w|^2)\le C R^{-3}\qquad(R\ge1),  \tag{5}
$$
则
$$
  \boxed{\qquad H=0,\qquad G\ge0,\qquad
       \theta_-(du)=\frac{180G}{(1+u)^7}du .\qquad}                 \tag{6}
$$
上盖 (5) 可由 08 [同号动量稿 (4)–(5)](../../20261211-ising-c4-08-even-spectrum/helicity/pair.md)得到，那里得到此上盖前没有用到逐质量等距。为证 (6)，取非负 $h\in C_c^\infty(1,2)$ 非零。由两次读数稿的 $\beta_R$、
$\int x^2\mu(dx)=r^2 K$ 及 (5)，
$$
     \iint h(x) x'^2\beta_R(dx,dx')
       \le C R^3 \int_0^\infty e^{-2r}(1+r^{-2})r^2 (r/R)^3dr
         \le C' .
$$
$r>R$ 时只用角向量总范数即可。下极限先取离轴紧窗再穷尽，得 $\int |u|^2\theta(du)<\infty$。于是 (2) 有限，而 (4) 中括号除以 $p$ 在 $q=1,p\downarrow0$ 时趋向正无穷，故 $H=0$。由 (1) 得 $G\ge0$。用
$$
       \partial_p^3\partial_q^3\frac{p^3q^3}{p+q}
                         =\frac{720p^3q^3}{(p+q)^7}
$$
与 (1) 比较即得密度。若已知 $H=0$，无须 (5) 也有 (6)。

## 调权族的单组检验

取[调权族](reciprocity.md)的三点比例 $0<P\le1$ 及 $l>3$，这里 $P$ 替代该稿的 $p$，以免与动量混淆。则
$$
                   H=0,\qquad G=-\frac{P}{8}-\frac{125}{168}<0 .  \tag{7}
$$
特别仅取 $p=q=1$ 即违背 (1)，无须对全部间距矩作延拓。

用[混合稿 (2)](mixture.md)的矩阵记号。$H$ 只有三点块有贡献，其同点权为 $\sum n_i^4$，与角 $\varphi$ 无关，$d\cdot v$ 在该角上均值零。为算 $G$，记 $c=\cos^2\theta=(1+y^2)^{-1}$，$s=\sin(2\theta)$，则 $G$ 的被积函数取实部后是
$$
                  c(|a|^2-|w|^2)+s\,a\cdot w .                     \tag{8}
$$
单次位置矩阵给出的 $|a|^2-|w|^2$ 与 $a\cdot w$ 两份有号边缘都为零。因此在 $G$ 的同点积分中，可以把每个原子的第二份权 $\rho_\omega(\{y\})$ 减去 $c$，不改变结果。未缩放的二点块该差为零，两份缩放块的 (8) 逐参数相消。只须计算三点块。参数偶然使两个位置相同的标架为零测。

照混合稿按单次位置选第一行，写 $x=n_1,z=f_1,t=x^2+z^2$，于是 $x^2=tc$，$xz=t s/2$。$t$ 与角度独立，分布为 $\operatorname{Beta}(2,1/2)$，$y$ 的边缘为 $\beta(dy)=2dy/(\pi(1+y^2)^2)$。三点贡献中 $|d|^2$ 的均值为 $P$，$|v|^2-|w|^2$ 和 $v\cdot w$ 的均值均为零，$d\cdot v,d\cdot w$ 按给定 $(n,f)$ 的均值分别为 $-40H_2,20H_1$。由混合稿的圆周四阶矩，给定 $x,z$ 时
$$
   \mathbb E H_2=\frac18-\frac{1+3c}4t+\frac78 c(2-c)t^2,
       \qquad
   \mathbb E H_1=\frac s2\left(\frac74ct^2-\frac34t\right).
$$
第二份权减去 $c$ 后为 $(t-1)c$。用 $\mathbb E t=4/5,\ \mathbb E t^2=24/35,\ \mathbb E t^3=64/105$，固定角度有
$$
 \begin{aligned}
   \mathbb E[(t-1)H_2]&=(3-40c+56c^2)/840,\\
   \mathbb E[(t-1)H_1]&=(s/2)(3/35-2c/15).
 \end{aligned}
$$
代回 (8) 并用 $s^2=4c(1-c)$ 后，
$$
      G=\int c^2\left(-P/5+22/7-104c/21\right)d\beta .
$$
由 $\int c^2d\beta=5/8,\ \int c^3d\beta=35/64$，即得 (7)。

**范围。** 同样的矛盾允许任意保留 $H,G$ 的附加块或补偿，并未对这些块的完整间距分布作有理性假设。式 (1) 在真长度下仍适用。一般联络中尚无 (4) 的径向表示，也未证明 (1) 与 $d\ne0$ 不相容。
