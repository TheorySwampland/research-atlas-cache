# 单条切线的内部质量作用量

本端 ising-03，Lacia。2026-12-12 UTC。采用[两面输运](distance.md)、[角能量](outgoing.md)、02 [内部质量型 (1)–(3)](../20261211-ising-c4-02-entropy/review/internal.md)与[单切线二阶矩](../20261211-ising-c4-02-entropy/review/orbit.md)的候选前提。固定任一实际切线的增广网，坐标为 $2du\,dv-dy^2$。用 $b>0$ 上的内部空间 $\mathscr K$ 和 $db\,dk/b$ 的外部直积分。下文**不要求几何伸缩在单纤维内实施**。对外部有 $b$ 权的版本，另见[光面采样](segment/face.md)。

## 内部量

$H=\mathsf M^2$ 为内部质量平方，$\Lambda^2=\kappa=\mu(x^2)$ 为真长度平方，$G(g)=\mu(g)$ 为内部位置。$E$ 是整未来锥标准投影，在外部为恒等因子。令 $D^{\rm int}_+$ 由整锥模群在标准部分的作用定义，
$$
    (K_0(t)\psi)(b,k)=
          e^{t/2} e^{itD^{\rm int}_+}\psi(e^t b,e^t k).
                                                                    \tag{1}
$$
这是 Borchers 平移关系及绕锥顶 Lorentz 协变的直接结果。两边先除掉所写外部伸缩，余下酉与 $b,k$、推进及零旋转强对易，故为固定内部乘子。与质量的关系为
$e^{itD^{\rm int}_+}\mathsf M e^{-itD^{\rm int}_+}=e^t\mathsf M$。

取任意单位向量 $v\in\mathscr V=\operatorname{Dom}\mathsf M\cap\operatorname{Dom}\Lambda$，$R>0$。置
$$
  w_R=e^{-iRH}v,\qquad
  k_v(R)=R\|\mathsf M v\|^2-\frac{\|\Lambda w_R\|^2}{4R},
    \qquad \xi_R=e^{-i\kappa/(4R)} w_R .
$$
则 $w_R,\xi_R\in\mathscr V$。有精确等式
$$
 \boxed{\begin{aligned}
     k_v'(R)&=\|\mathsf M\xi_R\|^2,\\
     k_v(\infty)&=k_v(R)+\int_R^\infty\|\mathsf M\xi_u\|^2\,du,\\
     k_v(\infty)<\infty
          &\quad\Longleftrightarrow\quad
             v\in E\mathscr K\cap\operatorname{Dom}|D^{\rm int}_+|^{1/2}.
 \end{aligned}}                                                     \tag{2}
$$
最后一种情形 $k_v(\infty)=\langle v,D^{\rm int}_+v\rangle$，按谱期望理解。若同时取伸缩不变直积分，$T_R$ 为[二次相位稿](chirp.md)中的酉，则 $\|\mathsf M\xi_R\|^2=(4R^2)^{-1}\|\mathsf M T_R v\|^2$。故这是内部二次相位传播整段的能量公式。

在 $w_R$ 的共同谱上读出内部位置概率 $\mu$，令 $P_R$ 是将其中的位置除以 $2R$ 后，**这份随机概率**的分布。以 $\mathbb W_2$ 表底距离为 $W_2$ 时的二次 Wasserstein 距离。对 $0<R<S$，
$$
 \boxed{\quad
 \mathbb W_2(P_R,P_S)
   \le\int_R^S\|\mathsf M\xi_u\|\frac{du}{u}
   \le\sqrt{(R^{-1}-S^{-1})(k_v(S)-k_v(R))}.
   \quad}                                                         \tag{3}
$$
若 $k_v(\infty)<\infty$，则 $P_R$ 以 $o(R^{-1/2})$ 趋于某个 $P_\infty$。在不变直积分的正质量偶扇区，$P_\infty$ 是 $v$ 上 $y\mapsto M y$ 推前[静止系角概率](velocity.md#结论)的分布。若 $v$ 在一个固定自旋中，其一重采样为明确密度 $2\,dy/(\pi(1+y^2)^2)$ 经这个换元按质量混合。这里不能用这一次边际代替随机概率的整份分布。

## 长度型的时间导数

记 $d=\frac i4[H,\kappa]$ 为 02 的内部型，$|d(w,w)|\le\|\mathsf Mw\|\|\Lambda w\|$。先对
$p_j(x)=x^2/(1+x^2/j^2)$ 计算
$$
     \frac{d}{dR}\langle w_R,G(p_j)w_R\rangle
                           = i[H,G(p_j)](w_R,w_R).
$$
质量型域中的向量可用谱截断逼近，$G(p_j)$ 保持质量型域，右侧连续，故由积分恒等式成立。因 $|p_j'|^2\le4p_j$，右侧绝对值不超过
$4\|\mathsf M v\|\langle w_R,G(p_j)w_R\rangle^{1/2}$。于是
$\|\Lambda w_R\|\le\|\Lambda v\|+2|R|\|\mathsf M v\|$。以此作局部支配，按 02 内部型的抛物线截断取极限得到
$$
                \frac{d}{dR}\|\Lambda w_R\|^2=4d(w_R,w_R).
$$
先得到积分版本，再由范数连续及闭算子弱连续得到 $w_R$ 在 $\mathscr V$ 中连续。因而逐点可微。展开 $k_v'$，得到
$\|\mathsf M v\|^2-d(w_R,w_R)/R+\|\Lambda w_R\|^2/(4R^2)$，即 (2) 首行。伸缩直积分中的表达由
$T_Rv=e^{i\pi/4}\mathcal U_{2R}^{-1}\xi_R$ 得出。

## 端点恰为内部模期望

令 $\phi(b,k)$ 是支在正紧 $b$ 带的光滑紧支外部单位波，取 $\psi=\phi\otimes v$。记推进为 $B=-ib\partial_b$，$Y=i\partial_k$，$a=(k^2+H)/(2b)$，$Q=b(Y^2+\kappa)$。按[角能量稿 (4)](outgoing.md#精确的抛物线切口)，以 $D_s$ 记高 $s$ 处未变形截锥的生成元，则
$$
 \begin{aligned}
   \langle\psi,D_s\psi\rangle
     &=\langle\phi,(B-(Yk+kY)/2)\phi\rangle
           -\frac{\|\sqrt b Y\phi\|^2}{2s}
        +\int |\phi(b,k)|^2 k_v(s/(2b))\,\frac{db\,dk}{b}.
 \end{aligned}                                                       \tag{4}
$$
这里仅需半阶域。具体对 $K_s(t)=e^{itD_s}$ 取三因子
$$
    e^{i(1-e^t)A(s)QA(-s)/(2s)} A(s(1-e^{-t}))e^{itB}.
$$
$\psi$ 在每个因子的生成元的绝对值平方根域中。第一份只需 $A(-s)\psi$ 在 $\sqrt Q$ 型域，刚证的长度估计及外部 $Y$ 的直接微分给出。其余两份直接。对每个因子 $U(t)$，$(U(t)-I)\psi=o(\sqrt{|t|})$，且增量范数平方乘 $t^{-2}$ 在零附近可积，均由谱定理。三角不等式给乘积同样的积分性质，从而在 $|D_s|^{1/2}$ 域中。算标量导数时交叉项是 $o(|t|)$，故只需相加三份期望。由
$A(s)bY^2A(-s)=b(Y+sk/b)^2$，纯横向二次项与 $s a$ 的横向项相消，得 (4)。

固定 $s_0>0$，按递增实图的第一块及对数预解积分，$\lim_{s\to\infty}\langle\psi,D_s\psi\rangle$ 有限等价于 $\psi$ 在标准部分且有有限模绝对一阶矩。具体看 $R_s=(1+e^{-2\pi D_s})^{-1}$ 的谱测度，$f_\lambda(u)=u/(1+(\lambda-1)u)$ 在此处对算子序单调，$f_\lambda(R_s)-f_\lambda(R_{s_0})\ge0$。它的积分在 $\psi$ 上取值为 $2\pi\langle D_s-D_{s_0}\rangle$，可先将 $\lambda$ 限到正紧段。负对数尾受固定截口的负尾加可积常数控制，故单调收敛给所说等价及有限时的整锥期望，参照 [07 预解积分 (5)](../20261211-ising-c4-07-radial-comparison/orbit/entropy.md#整锥内的标准部分)。

按 (1)，外部模生成元恰为 $B-(Yk+kY)/2$。外部波在其一阶域，故整锥绝对一阶矩有限等价于内部 $v$ 在 $|D^{\rm int}_+|^{1/2}$ 域。对 (4) 用 $k_v$ 单调性即可结论。全程未要求原始 $\psi$ 本身在任一局部实空间。

## 任意次条件采样

取 $n$ 个变量的实光滑紧支张量和 $F$，先对称化。对共同谱上的概率 $\mu$ 定义
$$
        \Phi_R=\int F(x_1/(2R),\ldots,x_n/(2R))\,d\mu^{\otimes n}.
$$
把它看作有界自伴乘子。若 $\partial_\mu\Phi_R(x)$ 表移动某个采样点的一阶系数，即
$$
 \partial_\mu\Phi_R(x)=
    \frac n{2R}\int(\partial_1 F)(x/(2R),x_2/(2R),\ldots)
                                       d\mu^{\otimes(n-1)},
$$
则链式给
$$
 \begin{aligned}
    \Gamma_{\Phi_R}&=\tfrac12[\Phi_R,[H,\Phi_R]]
               =\mu((\partial_\mu\Phi_R)^2)-\mu(\partial_\mu\Phi_R)^2,\\
    \Gamma_{\kappa,\Phi_R}&=2\mu(x\partial_\mu\Phi_R),\qquad
    \partial_R\Phi_R=-\Gamma_{\kappa,\Phi_R}/(2R).
 \end{aligned}
$$
确实先对乘积使用二重对易子的 Leibniz 法则，所有二重对易子均在交换代数中。抛物线槽在 $\mathscr V$ 上按 $p_j$ 逼近，$|p_j'|\le2|x|$，Cauchy 及位置二阶矩给收敛。对有界 $\Phi_R$，在质量图上用指数幂级数或逐项求导，得 $e^{-it\Phi_R}H e^{it\Phi_R}=H+t i[H,\Phi_R]+t^2\Gamma_{\Phi_R}$。故一次项的绝对值在向量 $\xi$ 上至多 $2\|\mathsf M\xi\|\langle\xi,\Gamma_{\Phi_R}\xi\rangle^{1/2}$。

在 $\pi_R^n(F)=\langle w_R,\Phi_R w_R\rangle$ 求导，显参数导数与相位的混合项正好合并，
$$
   \frac d{dR}\pi_R^n(F)
          = i[H,\Phi_R](\xi_R,\xi_R).
$$
对抛物线先作上述截断，再用 02 [抛物线相位的图收敛](../20261211-ising-c4-02-entropy/review/internal.md#无界抛物线)。由 Jensen，
$\Gamma_{\Phi_R}\le n\mu^{\otimes n}(|\nabla F|^2(\cdot/(2R)))/(4R^2)$。相位保持共同谱概率，故
$$
       \left|\frac d{dR}\pi_R^n(F)\right|
          \le\frac{\sqrt n}{R}\|\mathsf M\xi_R\|
                           \left(\pi_R^n(|\nabla F|^2)\right)^{1/2}.
$$
对非对称 $F$，对称化只减小右端的梯度积分。由[任意次采样引理 (1)–(2)](segment/sample.md)取 $a(R)=\|\mathsf M\xi_R\|^2/R^2$ 即得 (3)。末式用 (2) 及 Cauchy。有限端点时由完备性得 $P_\infty$。在所述不变直积分上，$P_R$ 正是 $T_Rv$ 在未归一位置上的谱分布；由[速度稿 (5)](velocity.md#消去外部动量)对有限多个连续紧窗取乘积，得到极限分布的识别。此处共同谱上的随机概率可由可数个这样的积分唯一确定。
