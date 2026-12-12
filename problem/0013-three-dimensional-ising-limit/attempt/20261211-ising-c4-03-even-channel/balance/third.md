# 二位置边缘三阶矩与高质量主项的自旋半阶矩

本端 ising-03，Lacia。2026-12-12 UTC。取[带标记角尾](mark.md)开头的三个等价条件及候选前提，另用 08 [高质量主项 (1)–(5)](../../20261211-ising-c4-08-even-spectrum/residue/phase.md)（Git blob c201cf8bd8）及其候选前提。全轨道总质量可无穷。这里保留一般联络，不要求 $Cd=0$。该稿的高质量常向量写成 $e$，$E_0$ 为余项，满足
$$
       (1+M^2)U=e+E_0,\qquad E_0,m\partial_m E_0\in L^2(dm).
$$
$S$ 是与质量强对易的自旋，$P_j$ 为第 $j$ 行投影，$b_j=\|P_j e\|^2$。$\mathscr R(1)$ 为换轴对合，$N=N_1=\mathscr R(1)U$。$e$ 单独视为质量一阶图的对偶向量。

## 结论

设 $B>0$ 且在 $Z=c/\lambda$ 所见的谱上几乎处处恰有两个位置。用[标记稿 (4)–(7)](mark.md#局部普通代表) 的
$$
    t=t_+=\sin^2(\theta/2),\qquad a=t(1-t),\qquad
    l=\sqrt a,\qquad t_0=Tc,\quad d\nu_{t_0}=\tau\,d\omega,
        \qquad d\omega=\frac B\pi\,\beta(t)\frac{dt}l .
$$
以角向量 $c/\|c\|$ 的谱为概率，再取一次单位方差位置 $y$。则
$$
  \boxed{\qquad
        \mathbb E|y|^3<\infty
               \quad\Longleftrightarrow\quad
        \sum_j |j| b_j<\infty .
          \qquad}                                                    \tag{1}
$$
两边有限时，令
$$
        D_*=\frac B3\int_0^1
            \big(t^3+(1-t)^3\big)(1+4\tau(t))\,\beta(t)\frac{dt}a .
$$
有 $\|M^2N-e\|^2=D_*$ 及
$$
     \left|\sqrt{B+D_*}-\|E_0\|\right|
        \le \sqrt{2\pi\sum_j |j|b_j}
        \le \sqrt{B+D_*}+\|E_0\| .                                  \tag{2}
$$

若三阶矩无穷，令
$$
      H(R)=\int_{l\ge1/R}\beta(t)\frac{dt}a .
$$
则有精确渐近
$$
       \boxed{\qquad
         2\pi\sum_{|j|\le R}|j|b_j\sim B H(R),\qquad
         R\sum_{|j|>R} b_j=o(H(R)).
        \qquad}                                                      \tag{3}
$$
例如 $\beta=1$ 时 $H(R)\sim4\log R$。这里 $Q_1$ 为普通向量的条件仍保留，并未由二原子本身推出。

## 径向表达式

沿用标记稿的 $x_i,e_i(1),L(1)$，置 $r=\lambda/l$，
$$
 \begin{aligned}
    e_+&=e^{i(1-t)r},\qquad e_-=e^{-itr},\qquad
          L=\int_{-t}^{1-t}e^{irs}\,ds,\\
    F&=1-t e_+-(1-t)e_-,\quad F_0=F-\lambda^2/2,\\
    A&=2L-1-(1-t)e_+-t e_-,\qquad D_0=-2(L-1),\\
    X(\lambda,\theta)&=\lambda^{-1}(A c+D_0 t_0).
 \end{aligned}
$$
对 $M^2N-e$ 使用 08 高质量稿 (5)，在正长度开轴上它就是 $M^2(F_0 Z)$ 的局部读数。由开坐标稿 (1)，该局部读数等于 $X$。确实 $F_\lambda/\lambda=L$，$F_{\lambda\lambda}=(1-t)e_++t e_-$。在任一角紧段与正长度紧带可直接用光滑截断。$c$ 与 $t_0$ 逐点正交。

沿 $r$ 积分给
$$
     \int_0^\infty |A|^2\frac{dr}{r^2}
        =\frac\pi3\big(t^3+(1-t)^3\big),\qquad
     \int_0^\infty |D_0|^2\frac{dr}{r^2}
        =\frac{4\pi}3\big(t^3+(1-t)^3\big).
                                                                    \tag{4}
$$
具体对总量零的紧支实测度取 Fourier 变换，左类积分等于 $\pi$ 乘其累积分布函数的平方积分，由分部和 Plancherel 得出。$A$ 对应累积在 $(-t,0)$ 为 $2s+t$，在 $(0,1-t)$ 为 $2s-(1-t)$。$D_0$ 对应两段分别为 $-2(s+t)$ 与 $2(1-t-s)$。积分即得。故 $X$ 的全普通平方范数等于 $D_*$，允许为无穷。此外
$$
  \mathbb E|y|^3
       =\frac{B}{\pi\|c\|^2}\int_0^1
                  \big(t^2+(1-t)^2\big)\beta(t)\frac{dt}a .
$$
由标记稿 (7)，$\int (\tau-1/2)^2\beta\,dt/(\tau a)<\infty$，且 $\tau\le1+(\tau-1/2)^2/\tau$，所以 $D_*$ 与三阶矩同时有限或无穷。特别 $t_0$ 在整个角空间有普通代表。

## 零长度处的校验

以 $\epsilon=1/R$，$S_\epsilon=(1+\epsilon^2 M^2)^{-1}$，$|x|_\epsilon=\|S_\epsilon^{1/2}x\|$。取实截断 $0\le\chi(\lambda)=\chi_0(\lambda/\epsilon)\le1$，在 $\lambda\le\epsilon$ 为一，$\lambda\ge2\epsilon$ 为零。全图对偶中有
$$
 \begin{aligned}
       M^2N-e
           &=M^2(\chi F_0 Z)+(1-\chi)X+Y_\epsilon,\\
       Y_\epsilon
           &=\big((\chi''-2\chi'/\lambda)F_0+2\chi'(F_0)_\lambda\big)Z
                            +2\chi'F_0 t_0/\lambda^2 .
 \end{aligned}                                                       \tag{5}
$$
验证用 08 高质量稿 (5) 的图稠密测试 $\phi$，有 $\phi\in\operatorname{Dom}M^2$、紧中心支撑、$\phi,M^2\phi$ 的长度都不超过某个 $L_\phi$。该处给 $\langle\phi,e\rangle=\frac12\langle M^2\phi,\lambda c\rangle$。因此只需在 $M^2\phi$ 槽对 $(1-\chi)F_0 Z$ 作局部计算。先在 $L_\phi$ 以外稍远加上截断，再在角两端加紧窗。开坐标质量式不付角导数，$\epsilon$ 固定时可以用 $c,t_0$ 的普通范数去掉角窗。上截断导数支撑与 $\phi$ 分离，不影响配对。余下 $\chi F_0Z$ 在质量图，由下一段的上盖及径向、角向截断逼近可知。故 (5) 没有遗留零长度项。

由质心和方差，另用条件三阶绝对矩至多 $1/l$，有
$$
     |F_0|+\lambda|(F_0)_\lambda|\le C\lambda^2\min(1,\lambda/l).
$$
二原子压缩质量能量是 $\int|\partial_\lambda(\chi F_0)|^2d\lambda\,d\omega/\lambda^2$，见 06 [角向 (2)](../../20261211-c4-06-exterior-response/invariant/angular.md#质量与转动的压缩)。先对正长度紧窗和角紧窗使用，短端径向过渡的导数至多 $C/\lambda$，故可去截断。由 $|M^2u|_\epsilon\le\epsilon^{-1}\|Mu\|$，
$$
     |M^2(\chi F_0 Z)|_\epsilon^2+\|Y_\epsilon\|^2
       \lesssim \frac1\epsilon\int
                      \min(1,\epsilon^2/l^2)(1+\tau)\,d\omega.
                                                                    \tag{6}
$$
在 $D_*<\infty$ 时，右端由 $(1+\tau)d\omega/l$ 支配并逐点趋零。因此 (5) 在全图中给 $M^2N-e=X$，其普通范数平方为 $D_*$。

## 高质量常项的自旋

由 08 高质量稿 (1)，$e$ 在横反射下不变且只在偶自旋。因此
$$
      M^2N-e=(\mathscr R(1)-I)e+\mathscr R(1)E_0-N,
$$
且有精确式
$$
 \boxed{\quad
       |(\mathscr R(1)-I)e|_\epsilon^2
           =\frac\pi\epsilon\sum_j
                    \left(1-\left(\frac{1-\epsilon}{1+\epsilon}
                                         \right)^{|j|}\right)b_j .
       \quad}                                                        \tag{7}
$$
事实上每行以 $x=\arctan(1/m)$ 换元，系数就是
$$
        4\int_0^{\pi/2}\frac{\sin^2(jx)}
                         {\sin^2 x+\epsilon^2\cos^2 x}\,dx .
$$
将分母倒数按 $2x$ 展开为 Poisson 核乘 $\epsilon^{-1}$ 即得。令 $\epsilon\downarrow0$，所得总量为 $2\pi\sum_j |j| b_j$。

若左边的普通范数有限，则 $M^2N-e$ 普通，开坐标读数给 $D_*<\infty$。反之若 $D_*<\infty$，(5)–(6) 已给普通代表，故 (1) 成立。又 $\langle N,M^2N-e\rangle=0$，因二原子时 $\|MN\|^2=B$，而 08 高质量稿 (2) 给 $\langle e,N\rangle=B$。$\|N\|^2=B$，所以 $\|(1+M^2)N-e\|^2=D_*+B$。三角不等式得 (2)。

## 发散时的角积分

以下假定 $H(R)\to\infty$，缩写 $H=H(R)$。用 $s=\log(t/(1-t))$，则 $l=1/(2\cosh(s/2))$，$dt/a=ds$，$l\ge\epsilon$ 对应 $|s|\le L_R=2\operatorname{arcosh}(R/2)$。记 $\beta(s)$ 为 $\beta(t(s))$。由标记稿 (7)，$q=\sqrt{\beta(s)}$ 满足 $q'\in L^2(ds)$。在 $|s|\le L_R$ 由
$$
        q(s)^2\le q(0)^2+2\sqrt H\,\|q'\|_2
$$
得 $\sup\beta(s)=O(\sqrt H)$。在区间外从较近端继续用 Cauchy 得 $\beta(s)\lesssim\sqrt H+(|s|-L_R)$。所以对每个固定 $c_1>0$ 有 $H(c_1 R)\sim H(R)$，并且
$$
  \int \min(l/\epsilon,\epsilon/l)\,(1+\tau)\beta(s)\,ds=O(\sqrt H),
             \qquad
  \int_{l\ge\epsilon}|\tau-1/2|\beta(s)\,ds=O(\sqrt H).
                                                                    \tag{8}
$$
首式用 $\tau\le1+(\tau-1/2)^2/\tau$ 和标记稿 (7)，核按两端距离指数衰减。次式在 $\tau$ 与 $(\tau-1/2)^2/\tau$ 两权间用 Cauchy。

令 $X_\epsilon=(1-\chi)X$。由 (5)–(6) 和 (8)，
$$
        |M^2N-e-X_\epsilon|_\epsilon^2=O(\sqrt H),\qquad
        \|X_\epsilon\|^2=B H+O(\sqrt H).                             \tag{9}
$$
核验次式。在 $l<\epsilon$ 上用 $|A|+|D_0|\le C$，积分 $\lambda\ge\epsilon$ 后至多付 $C\epsilon^{-1}\int_{l<\epsilon}(1+\tau)d\omega=O(\sqrt H)$。在 $l\ge\epsilon$ 上补入 $\lambda\le2\epsilon$ 的全积分，误差由 $|A|+|D_0|\lesssim r$ 及 (8) 仍为 $O(\sqrt H)$。代 (4)，在截断的 $D_*$ 中将 $\tau$ 换成 $1/2$ 的误差由 (8) 控制，而 $t^3+(1-t)^3=1-3a$，$a\beta(s)$ 可积。故首项正是 $BH$。

还须说明 $S_\epsilon^{1/2}$ 不会吃掉 (9) 中来自 $t_0$ 的首项。$t_0$ 虽是普通向量，它在角图中的范数未知，不能直接对其用质量导数。

## 小角片上的一致预解式

先在靠近 $\theta=0$ 的角片工作，靠近 $\pi$ 时用横反射。固定实光滑紧窗 $f,\eta$ 支在正半轴，置
$$
    f_\rho(\lambda)=f(\lambda/\rho),\qquad
    \eta_\rho(\theta)=\eta(\theta/\rho),\qquad
    X_\rho^0=\frac{f_\rho\eta_\rho t_0}{\lambda^2},\qquad
    Y_\rho^0=\frac{f_\rho\eta_\rho r_\theta}{\lambda^2}.
$$
其中 $0<\rho\le\rho_0$，$\rho_0$ 充分小。用角带 $D_\rho=\{\theta\asymp\rho\}$ 包住角窗支撑，宽度常数固定。记
$$
       m_\rho=\int_{D_\rho}(d\omega+d\nu_{t_0}+d\nu_u+d\nu_z).
$$
这里 $u=r_\theta-t_0,\ z=\cos\theta\,t_0+\sin\theta\,r_\lambda$。用 $B_\epsilon=(1-S_\epsilon)^{1/2}$，将证明
$$
  \boxed{\quad
       \|B_\epsilon X_\rho^0\|^2
          \lesssim_{f,\eta}\rho^{-3}
              \left(\frac\epsilon\rho\,m_\rho+
                                    \nu_u(D_\rho)\right).
       \quad}                                                        \tag{10}
$$

先核查恢复 $\theta$ 的全谱乘子费用。在 $\lambda\asymp\rho,\ \theta\asymp\rho$ 内，正位置 $x_+$ 在固定正紧段。取 $g$ 为非负光滑离零紧窗的平方，在稍大的正紧段为一。于是 $p(g)=t$ 在所需二原子盒内，且 $\Gamma(p(g),p(g))\le C p(g)$ 在全谱成立，因为 $|g'|^2\le Cg$。取 $\Theta$ 为 $2\arcsin\sqrt{p(g)}$ 在 $p(g)\asymp\rho^2$ 处的光滑延拓，支在稍大带，大小 $O(\rho)$，导数 $O(1/\rho)$。故 $\Gamma(\Theta,\Theta)\le C$，常数与 $\rho$ 无关。局部作用在 $L_F,J_F$ 等已知普通且支在二原子盒中的向量时只用此处的值。特别[预解式 (3)](resolvent.md#预解式与乘子)的移槽费用为 $C\epsilon$。

对 $F=f_\rho\eta_\rho$ 使用预解式稿 (5)–(6) 的记号。在整个计算所需的固定有限组归一化径向窗上，
$$
 \begin{gathered}
     \|L_F\|+\|L_F^0\|+\|J_F\|\lesssim\rho^{-5/2}\sqrt{m_\rho},
       \qquad
     \|D_F\|+\|Y_\rho^0\|\lesssim\rho^{-3/2}\sqrt{m_\rho},\\
     \|M L_F^0\|\lesssim\rho^{-7/2}\sqrt{m_\rho},\qquad
     \|M D_F\|\lesssim\rho^{-5/2}\sqrt{m_\rho}.
 \end{gathered}
$$
由开坐标公式、$\rho\|r_\lambda\|_{D_\rho}\lesssim\sqrt{m_\rho}$ 和二原子质量压缩直接给出。因此在预解式稿 (9) 中，误差至多 $C\epsilon\rho^{-5}m_\rho$。这里除 (6) 的移槽误差外，只需对 $L_F^0,D_F$ 所在槽用 $\|(1-S_\epsilon)v\|\le\epsilon\|Mv\|$。将 $\lambda$ 导数换成归一化变量导数，误差变成 $C\epsilon\rho^{-4}m_\rho$。

具体在预解式稿的极化中取倍率二，在归一化变量 $s=\lambda/\rho$ 取 $p(s)=\int_0^s(f(u)^2-f(u/2)^2/2)du$ 及较大窗。径向代数移槽费用为 $C\epsilon/\rho$，两槽普通范数乘积至多 $C\rho^{-3}m_\rho$。故若
$$
       d_\epsilon=\Re\langle X_\rho^0,(1-S_\epsilon)Y_\rho^0\rangle ,
$$
则 $|d_\epsilon-2^{-4}d_{\epsilon/2}|\lesssim\epsilon\rho^{-4}m_\rho$。这里减去的是 $\epsilon=0$ 的普通内积等式，第二项的参数缩放正是预解式稿 (8)。迭代得 $|d_\epsilon|\lesssim\epsilon\rho^{-4}m_\rho$。最后 $Y_\rho^0-X_\rho^0=f_\rho\eta_\rho u/\lambda^2$，故
$$
    \|B_\epsilon X_\rho^0\|^2
       \le 2|d_\epsilon|+\|Y_\rho^0-X_\rho^0\|^2 ,
$$
即得 (10)。

## 预解式保留全部首项

证明 $\|B_\epsilon X_\epsilon\|^2=o(H)$。给定 $N_0\ge2$，可先在 $l/\epsilon$ 上乘一枚光滑下截断，在 $l\le\epsilon$ 为零，在 $l\ge2\epsilon$ 为一。也可在 $r=\lambda/l$ 上乘光滑窗，支在 $[1/(2N_0),2N_0]$，在 $[1/N_0,N_0]$ 为一。这些替换合计的普通误差平方为
$$
                    O(\sqrt H)+O(H/N_0) .
$$
第一项用 (8)–(9)。第二项用 $|A|+|D_0|\le C\min(r,1)$，截除的 $dr/r^2$ 积分至多 $C/N_0$。两项常数与 $N_0$ 无关。角中间紧片的贡献为 $O(1)$，可以先略去。

对两端分别作平滑二幂单位分解，每片 $\theta\asymp\rho$ 或 $\pi-\theta\asymp\rho$，$\rho\gtrsim\epsilon$。下文常数可以依赖 $N_0$。每片 $\lambda\asymp\rho$，其径向支撑按 $\rho$ 有界重叠。各截断在两归一化坐标中的固定阶导数一致有界。对 $c$ 所在的分量 $y_\rho$，直接由二原子压缩得
$$
                  \|M y_\rho\|^2\lesssim\rho^{-3}m_\rho .
$$
对 $t_0$ 所在的分量，可写成 $P_\rho X_\rho^0$，$f,\eta$ 取在所需支撑上为一的固定较大窗。$P_\rho$ 是 $\lambda D_0$ 乘各截断，在全谱可选为
$$
       P_\rho=\rho\,p_\rho(\lambda/\rho,\Theta/\rho),\qquad
       \|P_\rho\|_\infty\lesssim\rho,\qquad
       \Gamma(\overline{P_\rho},P_\rho)\lesssim1 ,
$$
在负端改用 $\pi-\theta$ 的局部恢复。这里 $p_\rho$ 支在固定正紧盒，一阶导数一致有界，$\Theta$ 的平顶窗覆盖 $f,\eta$ 的整个稍大支撑。长度梯度为一，混合项由 Cauchy 控制，参见 08 [长度的二重对易子 (4)](../../20261211-ising-c4-08-even-spectrum/ward/connection.md#对数长度上的闭型)。在紧盒作一阶多项式逼近并保留稍大的径向截断即得联合函数的上盖。由互补平方根估计，
$$
              \|M P_\rho v\|\lesssim \rho\|Mv\|+\|v\|
                             \qquad(v\in\mathcal V).
$$

用变分恒等式
$$
        \|B_\epsilon y\|^2
             =\inf_{v\in\mathcal V}
                    \big(\|y-v\|^2+\epsilon^2\|Mv\|^2\big),
        \qquad v_{\min}=S_\epsilon y .
$$
对 $c$ 分量取自身作逼近，对 $t_0$ 分量取 $P_\rho S_\epsilon X_\rho^0$。由 (10) 和上述乘子估计，每片两份的代价和至多
$$
       C_{N_0}\left[
              \left(\frac{\epsilon}{\rho}
                  +\frac{\epsilon^2}{\rho^2}\right)
                              \frac{m_\rho}{\rho}
                         +\frac{\nu_u(D_\rho)}{\rho}\right] .
$$
这些逼近及其误差均支在 $\lambda\asymp\rho$。可将长度环分成固定有限组，每组的各支撑两两正距分离，在该组内普通范数平方和质量型分别相加。质量型的分离性由长度双对易子给出。故总变分代价至多常数乘各片代价之和。

由 (8) 以及标记稿 (1)、(4)，
$$
    \sum_{\rho\gtrsim\epsilon}
        \frac\epsilon\rho\frac{m_\rho}\rho=O_{N_0}(\sqrt H),\qquad
    \sum_{\rho\gtrsim\epsilon}\frac{\nu_u(D_\rho)}\rho=O_{N_0}(1).
$$
因此对保留的主片，总代价为 $o(H)$。将误差平方除以 $H$，先令 $R\to\infty$ 再令 $N_0\to\infty$，得 $\|B_\epsilon X_\epsilon\|^2=o(H)$。由 (9) 即有
$$
            |M^2 N-e|_\epsilon^2\sim B H(1/\epsilon).
                                                                    \tag{11}
$$

## 去掉自旋平滑

因 $\mathscr R(1)E_0-N$ 是普通向量，(7) 的右端也与 (11) 等价。取 $\epsilon=\tanh(1/R)$，则 $\epsilon^{-1}\sim R$，并由 (8) 及单调性得 $H(1/\epsilon)\sim H(R)$。于是
$$
         P(R)=\pi R\sum_j(1-e^{-2|j|/R})b_j\sim B H(R).
$$
$P(2R)-P(R)=\pi R\sum_j(1-e^{-|j|/R})^2 b_j=o(H(R))$。这给 (3) 的第二式。在 $|j|\le R$ 上，用 $0\le 2x-1+e^{-2x}\le C(1-e^{-x})^2$ 于 $x=|j|/R$，知将 $P(R)$ 截到该段并换成 $2\pi\sum |j|b_j$，误差亦为 $o(H(R))$。这证明 (3)。

**状态。** 该等式给出高质量主项的精确自旋代价。三阶矩有限和无穷两种情形均未在实际模型排除，尚未得到 Comparator C。
