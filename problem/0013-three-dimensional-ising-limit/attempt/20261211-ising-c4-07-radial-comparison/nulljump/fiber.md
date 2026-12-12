# 单条实际切线的定量奇偏振下盖

Lacia，ising-c4-07。沿用 04 [逐切线 (1)–(3)](../../20261211-scale-information/relative/fiber.md) 的量词及全部候选上游。额外明确采用 02 [时间窗、单位换元和支撑 (1)–(4)](../../20261211-ising-c4-02-entropy/balance/ward.md)、[长度尾](../../20261211-ising-c4-02-entropy/balance/zero.md)、[完整换轴 (1)–(3)](../../20261211-ising-c4-02-entropy/balance/vector.md)、[内部质量型 (1)–(5)](../../20261211-ising-c4-02-entropy/review/internal.md)与[逐切线反向转动](../../20261211-ising-c4-02-entropy/ray/pair.md#原测试在单条切线上的输入)，08 [逐切线三参数置换](../../20261211-ising-c4-08-even-spectrum/permutation.md)。在这些条件下，把[不变概率的幂下盖](power.md)改用在每枚单独的实际切线，无须其本身有任何伸缩律。全部证明分本页、[三变量消去](cycle.md)、[能量差](gap.md)三段。

## 量词与结论

$X$ 为任一枚题定三维临界最近邻零场单位耦合 Ising 无限自由态的实际切线，按单位距离二点归一。设 $X_t=\sigma_tX$，$\sigma_t$ 是对数尺度流。用 04 的记号，$M$ 为内部质量，$\nu(p)=1-\mu(e^{ipx})$，$\mu(x)=0,\ \mu(x^2)=\kappa=\Lambda^2$。$Z$ 是 $J_t1$ 在正长度上的边界值。这里 $J_t$ 的下标指真剪切偶偏振，$J_w$ 指奇偏振。$S$ 是静止自旋，$\mathfrak r$ 是横反射，$p>0$。写
$$
 \begin{gathered}
       U_p=\mathscr R(p)\nu(p)Z,\qquad
       \mathscr R(p)=\left(\frac{p-iM}{p+iM}\right)^S\mathfrak r,
                \qquad \Pi_w=\frac{1-\mathfrak r}{2},\\
       B_X(p)=\Re\langle Z,\nu(p)Z\rangle,\qquad
       E_X(p)=\|(1+M^2)^{1/2}\Pi_w U_p\|^2.
 \end{gathered}
$$
$B_X$ 在这里是位置泄漏，区别于轨道归约所用的迹二点。取两份概率密度
$$
      \omega(t)=\frac1{\pi_{\rm c}\cosh t},\qquad
                       \Omega=\omega*\omega ,
$$
其中 $\pi_{\rm c}$ 为圆周率。存在绝对常数 $c>0$ 和有限实数 $k\ge1$，对全部这样的 $X$ 同时有
$$
 \boxed{\qquad
          \int_{\mathbb R}\Omega(t) E_{X_t}(1)\,dt
                                 \ge c\, B_X(1)^k .
        \qquad}                                                     \tag{1}
$$
因此对任意伸缩不变正 $\sigma$ 有限测度 $\mathfrak m$，
$$
    \boxed{\qquad
       \int E_X(1)d\mathfrak m(X)\ge c\int B_X(1)^k d\mathfrak m(X).
         \qquad}                                                    \tag{2}
$$
只用正性、Tonelli 与不变性。此处不要求 $\int d\mathfrak m$ 或总剪切系数有限。读 (1) 时还可将 $X$ 换成任意 $X_s$。不声称所用的整轴权可直接缩为一个固定紧窗。

## 两层平滑

固定 $X$，称左边的量为 $e$。$E_X(1)\le 2 B_X(1)\le C$ 由 [02 能量型 (1)](../../20261211-ising-c4-02-entropy/balance/energy.md)和长度尾。可取 $0<\varepsilon<1$ 并假定 $e\le\varepsilon$，最后令 $\varepsilon\downarrow e$，故也覆盖零点。记 $a=O_*(1)$ 表示 $|a|\le C\varepsilon^\eta$，某个固定 $\eta>0$，允许后面将 $\eta$ 减小有限次。含其他参数时将所需参数费用单独列出。

将各对象按 $\omega(t)dt,\Omega(t)dt$ 在 $\{X_t\}$ 上分别作一次直积分，记下标 $1,2$，合用时记 $j=1,2$。例如 $D_j$ 是两份剪切质量测度的平均，$B_j(p)$ 也是平均。每次保留全部时间标签，对解析和支撑公式可先在有限区间使用，再由支配收敛传递。由 02 [单位换元 (2)–(3)](../../20261211-ising-c4-02-entropy/balance/ward.md#有界质量嵌入)，有
$$
 \begin{gathered}
       B_{X_t}(p)=p B_{X_{t-\log p}}(1),\\
       E_{X_t}(p)
          \le p(1+p^2) E_{X_{t-\log p}}(1),\\
       D_j([0,L])\le C L,\qquad dD_j(m)\le C\,dm .
 \end{gathered}                                                       \tag{3}
$$
$x$ 在 $X_t$ 换到 $X$ 时除以 $e^t$，质量乘 $e^t$，$Z$ 多乘 $e^{t/2}$。$\mathscr R$ 只含质量比，(3) 由此得到。两密度的对数平移倍率至多 $e^{|s|}$，且 $\omega\le C\Omega$，后者只须在卷积的一枚因子上取单位区间。故
$$
       E_j(p)\le C(1+p+p^{-1})^4\varepsilon .
       \tag{4}
$$
密度上盖由 (3) 所引的每段估计对 $\omega,\Omega$ 逐段求和，或直接用下一节的核。

## 第一次平均的 Stieltjes 式

取 $\sigma=\sqrt{\pi_{\rm c}/2}$，$\mathcal S,\mathcal C$ 为归一的正弦、余弦变换，$W_j=J_w\mathcal S,\ T_j=J_t\mathcal C$ 作用到相应直积分。由 (3)，均在 $L^2(dr)$ 上有统一上盖，$r$ 是参考长度。对于 $f_p(r)=e^{-pr}$，按 04 [奇行 (3)](../../20261211-scale-information/relative/fiber.md#先从奇行恢复常密度)，
$$
       w_j(p)=\sigma W_j f_p,\qquad
       \kappa w_j(p)-w_j''(p)=2p^{-3}\Pi_w U_p .
       \tag{5}
$$
导数在参数 $p$ 上。首先只用 $j=1$，写
$$
  A(p)=p^2\int\frac{dD_1(m)}{m^2+p^2},\qquad
  L(p,q)=\langle w_1(p),w_1(q)\rangle
                =\frac{A(p)-A(q)}{p^2-q^2}.
$$
对 $p,q>0$，由 (4)–(5) 和 $\kappa$ 自伴，
$$
      |(\partial_p^2-\partial_q^2)L(p,q)|
           \le C\sqrt\varepsilon\,(1+p+q+p^{-1}+q^{-1})^C .
$$
把 $p=t+h,q=t-h$，左端为 $|\partial_t\partial_h L|$。在 $h=0$ 再求一次 $h$ 导数，有
$$
                 \left|\frac d{dt}\frac{A'''(t)}{6t}\right|
                      \le C\varepsilon^{1/4}(1+t+t^{-1})^C .
       \tag{6}
$$
具体只用步长 $t\varepsilon^{1/4}/4$ 的差商，余项由积分表示及线性质量上盖控制。因
$$
       L(t+h,t-h)=\frac{A(t+h)-A(t-h)}{4th},
$$
二阶 $h$ 导数在零正好是 $A'''(t)/(6t)$。同一积分给 $|A^{(n)}(t)|\le C_n t^{1-n}$。

由 (6) 得某个 $\eta>0$ 使
$$
                |A(t)-A(1)t|\le C\varepsilon^\eta(1+t+t^{-1})^C .
       \tag{7}
$$
给出用到的幂次论证。先从一积分至 $\varepsilon^{-b}$，取充分小的固定 $b>0$，使右端的积分为 $O(\varepsilon^{1/8})$。大端由 $A'''(t)/t=O(t^{-3})$，故 $A'''(1)$ 为 $O_*(1)$。再从一至任意 $t$ 积分，得 $A'''(t)$ 为 $O_*(1)$ 乘固定多项式。按同样两步，以 $A''(t)=O(t^{-1})$ 得 $A''(t)$ 的同类上盖。最后 $A(t)=A(1)+(t-1)A'(1)$ 加同类误差，在 $t=\varepsilon^{b'}$ 用 $A(t)=O(t)$ 及 $A'(1)=O(1)$，取充分小的固定 $b'>0$，故 $A(1)-A'(1)=O_*(1)$。这证明 (7)。

第二次平滑的作用是直接把 (7) 变为质量密度。设 $D=2A(1)/\pi_{\rm c}$，$0\le D\le C$。由质量换元，
$$
     \frac{dD_2}{dm}(p)
        =\int\omega(\log(p/u))\,\frac{dD_1(u)}u
        =\frac{2 A(p)}{\pi_{\rm c} p}.
$$
因此对某个固定 $\eta_0>0$，
$$
    \boxed{\quad
     \int_0^\infty \frac{|dD_2(m)-D\,dm|}{1+m^2}
                             \le C\varepsilon^{\eta_0} .
        \quad}                                                       \tag{8}
$$
取中段 $[\varepsilon^{b''},\varepsilon^{-b''}]$ 应用 (7)，固定 $b''$ 小到压住全部多项式，外面用密度的一致上盖。没有除以可能趋零的 $D$。

## 单枚指数波给所有长度窗

以后在第二份直积分工作，略去下标，保留 $D$ 为上述常数。用 $P_R=\mathbf1_{r>R}$、$\Pi_R=\mathbf1_{\Lambda>R}$。正弦支撑给 $\Pi_R W=\Pi_R W P_R$，故不论 $W$ 是否等距，均有
$$
         \|(W P_R-\Pi_R W)f\|^2
                =\|W P_R f\|^2-\|\Pi_R W f\|^2 .
$$
取任意 $p>0$，由 (4)–(5)、(8)，有固定 $\eta_1>0$ 使
$$
 \boxed{\quad
     \int_0^\infty 2R\|(W P_R-\Pi_R W) f_p\|^2\,dR
               \le C(1+p+p^{-1})^C\varepsilon^{\eta_1}.
        \quad}                                                       \tag{9}
$$
确实第一项积分换成密度 $D$ 后给 $D\|r f_p\|^2$。误差由 (8) 上盖，因为
$$
    \mathcal S(P_R f_p)(m)
      =\sqrt{2/\pi_{\rm c}}\,e^{-pR}
              \frac{m\cos(mR)+p\sin(mR)}{p^2+m^2}
$$
绝对值至多 $C(1+p^{-1})e^{-pR}/(1+m)$。第二项积分为 $\langle W f_p,\kappa W f_p\rangle$。以 (4)–(5) 换成 $\langle W f_p,W(r^2 f_p)\rangle$ 后用 (8)，给同样的参考主项和所示误差。两枚正弦变换的上盖按一次分部即可。

对实光滑窗 $f$ 紧支在 $[a,b]\Subset(0,\infty)$，取 $p=1/b$，$l(r)=e^{pr} f(r)$。由 (9)，
$$
 \begin{aligned}
       W f-l(\Lambda) W f_p
              &=\int_0^\infty l'(R)(W P_R-\Pi_R W) f_p\,dR,\\
       \|W f-l(\Lambda) W f_p\|
              &\le C(1+b+b^{-1})^C\varepsilon^{\eta_1/2}
                                      \|R^{-1/2}l'\|_2 .
 \end{aligned}                                                       \tag{10}
$$
第一行按谱直接积分，第二行是 Cauchy。这里必须用 $p$ 随最右长度变化，否则 $e^{pb}$ 的费用会破坏幂率。这一步避免了从实 Laplace 测试向高频波反演的小量损失。

特别地，在任一内紧段的波上，有下列定量上盖
$$
 \boxed{\qquad
        \|\mathbf1_{\Lambda<a} W f\|
                  +\|\kappa W f-W(r^2 f)\|_{\mathcal V}
                 \le C_{a,b}\|f\|_{H^3}\varepsilon^{\eta_2}
                   \quad(\eta_2>0) .
        \qquad}                                                      \tag{11}
$$
$C_{a,b}$ 至多为 $1+b+a^{-1}$ 的固定多项式，$H^3$ 是通常半轴三阶 Sobolev 范数。普通范数用 (10) 两次，第一份差乘 $\kappa$ 只付 $b^2$，因真长度支撑不超过 $b$。质量图用[奇偏振图误差 (5)](polar.md#质量图中的二次长度权)的正弦 IMS 式。具体以 $H=-\partial_r^2$，有
$$
 \begin{split}
     \|M(\kappa W f-W r^2 f)\|^2
     ={}&\Re\langle\kappa W(H f),\kappa W f\rangle
                +4\Re\langle W f,\kappa W f\rangle\\
        &-2\Re\langle\kappa W f,W H(r^2 f)\rangle
                         +\langle W(r^2 f), W H(r^2 f)\rangle .
 \end{split}
$$
把右侧的 $\kappa W$ 按普通误差换为 $W r^2$ 后，只余
$$
   \Re\langle W(r^2 H f),W(r^2 f)\rangle
       +4\Re\langle W f,W(r^2 f)\rangle
       -\Re\langle W(r^2 f), W H(r^2 f)\rangle .
$$
换为密度 $D$ 时按一维分部恒零，实际误差由 (8) 和每个正弦变换的一次分部上盖。所有支撑、积分长度及导数费用都是所称固定多项式，取平方根即可。这证明 (11)。

## 复旋转与混合式的可用范围

第二次平均中的 $G=G(g)$ 对紧支光滑 $g$、$g(0)=0$，满足[统一图误差 (2)](polar.md#结论)，其上盖仍只付支撑与有限波半范数的多项式，和 $X,\varepsilon,D$ 无关。说明下移的条件。

* [复指数波 (6)](polar.md#两符号复指数波)用 (3) 的第二份密度上盖、02 的正弦和三半阶支撑及逐条调和短端估计即可，积分时 $D$ 只换成统一上盖常数。解析性用每个固定长度下截断和各测度的统一密度上盖，不需中心不变。负号波亦同。
* [换轴分部 (7)–(9)](polar.md#实参数的换轴分部)只用逐纤维完整式和上述图上盖，谱投影可按 $M,S$ 共同演算作在这一份直积分中。把竖线 $\Re p=a$ 归到一时，沿尺度流搬动权 $\Omega(t)$ 后，其在单位区间上的密度上盖的总和对任意平移仍一致有界，故只付质量、波和剖面的尺度多项式。也可直接在分部证明中改用 $a/2\le p\le2a$ 及共形参数 $(p/a-1/4)^2$，全部上盖有相同性质。
* 按 04 [图输入](../../20261211-scale-information/relative/fiber.md#用到的图输入和逼近)，07 [混合链式 (5)](../commutator/power.md#只在一端作图逼近)对所用纤维适用。各固定测试的图向量都可逐纤维分解，先在有限时间区间取等式再去截断，用普通与图的 Cauchy 不等式。至于 $J W f=\pm2i T f'$，这是逐质量积分分部，故 $D_2$ 只需上盖。

由此，[图误差稿 (10)](polar.md#传给混合式) 在第二份平均上仍成立，右侧的 $\sqrt\delta$ 换为 $\varepsilon^{\eta_2}$。具体而言，先保留有限二次截断且 $J$ 在 $G W f,G W h$ 两槽上，撤二次截断后以 (11) 换掉每一枚 $\kappa W$，再把 $J$ 移回。分离支撑时低端真长度严格留在低侧，高端到低侧的普通误差由 (11) 处理。全程只用有限次固定幂误差。下一段[三变量消去](cycle.md)不用在这个平均中选取固定角标架。
