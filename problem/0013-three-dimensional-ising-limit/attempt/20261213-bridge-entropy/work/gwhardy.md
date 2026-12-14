# 任意实际磁切线的真空逆协方差与正半轴 Hardy 平方

## 1　两个正调和函数

采用[真面第 3 节](vertex.md)的实际切线、磁滑动幂、欧氏不变性、反射正性以及[膜谱第 2 节](esignal.md)的正谱论证及各自候选上游。以下为纸面候选。$G(r)=g(r)^2$ 表题定模型任一实际切线 $X$ 的真空二点。压下下标 $X$，仍在该切线磁单位。$r>0$，
$$
     c (t/u)^\beta \le g(u)/g(t)\le C(t/u)^\alpha
             \qquad(0<t\le u),\qquad 1/2<\alpha\le\beta<1 .
$$
三维 Fourier 用 $e^{-ipx}$，$\Phi(|p|)$ 表 $G$ 的 Fourier 密度。在正半轴用酉正弦变换
$$
       \mathcal S f(p)=\sqrt{2/\pi}\int_0^\infty \sin(pt)f(t)\,dt.
$$
以 $L$ 记由乘子 $1/\Phi(p)$ 给出的正半轴算子。这是把三维径向问题的径向函数乘以半径后得到的算子，也是水平零动量时**真空减镜像**核的逆。

在开正轴上，$t$ 和 $tG(t)$ 都是 $L$ 的正调和函数。取它们的几何平均
$$
                          w(t)=t g(t).
$$
有统一的精确平方分解
$$
 \boxed{\begin{aligned}
   \int_0^\infty\frac{|\mathcal S v(p)|^2}{\Phi(p)}\,dp
    &=\int_0^\infty V(t)|v(t)|^2dt\\
    &\quad+\frac12\iint J(t,u)w(t)w(u)
                  \left|\frac{v(t)}{w(t)}-\frac{v(u)}{w(u)}\right|^2dt\,du ,\\
    V(t)&=\frac12\int_0^\infty J(t,u)\frac ut
                         \left(1-\frac{g(u)}{g(t)}\right)^2du
                                \asymp\frac1{t^3G(t)}.
 \end{aligned}}                                                    \tag{1}
$$
这里 $J$ 是由真空密度显式确定的正核，见 (4)，与双壁核无关。等式可先取 $v$ 为光滑紧支于开半轴的函数或奇 Schwartz 函数在半轴的限制。第 4 节给只需对偶控制时的版本。[下一篇](gwsum.md)将用于真实正壁的磁响应，不限于固定端或纯幂相关。

## 2　真空的两个正测度

先记
$$
   G(r)=\int_0^\infty \frac{e^{-mr}}{4\pi r}\,d\nu(m),\qquad
   \Phi(p)=\int_0^\infty\frac{d\nu(m)}{p^2+m^2},\qquad
   \Phi(p)\asymp p^{-3}G(1/p).                                     \tag{2}
$$
说明这一步。用真空正时间谱和欧氏转动，可按[膜谱第 2 节 (4)](esignal.md)的论证；两枚空间动量时用两个双曲转动场，谱支撑在 $E\ge|k|$，沿轨道为 $d^2k/E$ 乘非负质量测度。这里若不先作空间绝对可积的假设，可直接从光滑紧支的动量窗开始。正时间相关的空间 Fourier 是正测度，反射正性与有界性给每窗正能谱，再极化为联合正测度。具体地可用平方模的动量窗作空间测试，取固定距离的时间平移后总质量由同面正距离二点上盖控制；窗有界时同一上盖乘平方模的上确界，故正测度按窗的平方模线性扩充。分布转动恒等式和加正时间阻尼后的 Laplace 唯一性仍给各转动场不变。原点原子由 $G(\infty)=0$ 消去。壳上对 $k$ 积分给常数乘 $e^{-mr}/r$，含零质量壳。常数收入 $\nu$。也可直接采用真空标量二点的 Källén–Lehmann 表示。由 (2) 第一式，$\nu([0,M])\le C M^{-1}G(1/M)$，故没有零质量原子。二幂求和给次式上盖，反向用 $(1+s^2)^{-1}\ge c e^{-s}$。因为 $G$ 局部可积且对角按磁窗逼近无接触项，Yukawa 核的 Fourier 变换给 (2) 中所称的真空密度。

再令 $\Psi(\lambda)=1/\Phi(\sqrt\lambda)$。有
$$
             \Psi(\lambda)=\int_{(0,\infty)}
                       \frac{\lambda}{\lambda+\mu^2}\,d\sigma(\mu),
               \qquad d\sigma\ge0.                                 \tag{3}
$$
给出有限近似证明。将 (2) 的 Stieltjes 积分用有限正点和逼近，在正半轴逐点收敛。每份有限和的负实极点之间各有一个单零点，导数严格负，且已用尽分子次数。取倒数，按这些简单极点作部分分式，负留数给 (3) 中正系数，另有非负常数和非负一次项，分别由零处值和无穷斜率给出。以 $\lambda=1$ 的值作测度总量上盖，将常数与一次项放在 $\mu=0,\infty$，内部测度除以 $1+\mu^2$，在紧化半轴取弱极限。由 (2) 及两个严格滑动幂，
$$
    c (P/p)^{3-2\beta}\le\Psi(P^2)/\Psi(p^2)
                \le C(P/p)^{3-2\alpha}\qquad (P\ge p>0).
$$
故 $\Psi(0+)=0$ 且 $\Psi(\lambda)/\lambda\to0$ 于无穷，两端质量均为零。并有
$$
       \sigma([0,p])\le2\Psi(p^2),\qquad
       \sigma([c_0p,C_0p])\ge c_1\Psi(p^2)
$$
对固定充分小 $c_0$、充分大 $C_0$ 一致成立。确实 (3) 的低端尾由首界控制，高端尾按二幂求和，因 $3-2\alpha<2$，可以同时压到总值的一半以内。

## 3　平方与权

由半轴 Dirichlet Green 核，对每个 $\mu>0$ 置
$$
 \begin{split}
  J_\mu(t,u)&=\tfrac{\mu}{2}
                      (e^{-\mu|t-u|}-e^{-\mu(t+u)}),\\
  J(t,u)&=\int J_\mu(t,u)\,d\sigma(\mu),\qquad
  L_\mu v(t)=v(t)-\int_0^\infty J_\mu(t,u)v(u)\,du .
 \end{split}                                                       \tag{4}
$$
$L_\mu$ 的正弦乘子为 $p^2/(p^2+\mu^2)$，且 $L_\mu(t)=0$，这里括号内指线性函数。还有
$$
                   \int L_\mu(tG(t))\,d\sigma(\mu)=0
                                  \quad (t>0).                     \tag{5}
$$
确实三维径向变换后去掉乘半径，左侧对应的三维 Fourier 乘子作用正是
$\int [p^2/(p^2+\mu^2)]\Phi(p)\,d\sigma(\mu)=1$，其逆仅支在原点。可先作 $\mu$ 紧段截断，乘子乘 $\Phi$ 在零和无穷皆被一支配，再作分布极限。点态方面在每个正紧段，$L_\mu(tG(t))$ 于 $\mu\ge1$ 为 $O(\mu^{-2})$，由局部 Taylor 二阶界和核的指数尾，$uG(u)$ 在零处可积。在 $\mu\le1$ 一致有界，因为 $uG(u)$ 于无穷有界。故有普通积分意义的 (5)。同理 $L_\mu w$ 在正紧段也可绝对求积，低端用 $w(u)\le w(t)u/t$ 于 $u\ge t$ 以及 $\int J_\mu(t,u)u\,du=t$，$u<t$ 用滑动幂。以上导数界直接由 (2) 第一式在略小尺度估计。

逐个 $\mu$ 的几何平均恒等式为
$$
        \frac{L_\mu w(t)}{w(t)}=
           \frac12\frac{L_\mu(tG(t))}{tG(t)}
           +\frac12\int J_\mu(t,u)\frac ut
                             (1-g(u)/g(t))^2\,du .
$$
于是 (5) 给 $V$ 的式子。再用对称性直接展开
$$
       \langle v,L_\mu v\rangle
           =\int\frac{L_\mu w}w|v|^2+
                 \frac12\iint J_\mu(t,u)w(t)w(u)
                            |v(t)/w(t)-v(u)/w(u)|^2dt\,du .
$$
对 $\mu$ 积分得 (1) 于紧支测试。

核估计如下。$|u-t|\asymp t$ 且 $u/t$ 在固定正紧段时，$J(t,u)\asymp t^{-1}\Psi(t^{-2})$，下盖甚至在 $|u-t|\ll t$ 依然成立，保留 (3) 后的中段质量即可。$h=|u-t|>0$ 时
$$
               J(t,u)\le C h^{-1}\Psi(h^{-2})
                                       \min(1,tu/h^2).
$$
由 $1-e^{-2\mu\min(t,u)}\le\min(1,2\mu\min(t,u))$ 及 (3) 后的二幂上盖。$V$ 下盖取 $u/t$ 为足够大的固定倍率段。上盖在 $h<t/2$ 处用 $|g(u)/g(t)-1|\le C h/t$，每二幂档代价至多 $C\Psi(t^{-2})(h/t)^{2\alpha-1}$。$u<t/2$ 时用 $u/t$ 和核中另一个小因子抵消 $(t/u)^{2\beta}$；$u>2t$ 时两因子抵掉，二幂档至多 $C\Psi(u^{-2})$。这证明所称双边界。

对奇 Schwartz 函数，取紧支截断先去无穷端，再去零端。截断在半轴一阶 Sobolev 范数收敛，因零点值为零；$\Psi(p^2)\le C(1+p^2)$。故等式右侧两平方项中的向量在相应二次空间为 Cauchy，逐点极限识别即可。

## 4　对偶输入和对数尺度

实际应用只需 $v$ 局部可积，并且对所有光滑紧支于开半轴的 $f$ 有
$$
          \left|\int\bar f v\right|^2
                      \le B\int\Phi(p)|\mathcal S f(p)|^2dp .      \tag{6}
$$
则 (1) 右侧两项之和至多 $B$。在 $\sqrt\Phi\,\mathcal S f$ 的闭张成上取 Riesz 代表 $u$，$\|u\|_2^2\le B$。用光滑紧支于 $p>0$ 的 $u_j$ 逼近，取 $v_j=\mathcal S(\sqrt\Phi\,u_j)$。由 (1)，两个正项之和为 $\|u_j\|_2^2$。且 $v_j$ 局部一致收敛到 $v$ 的一个版本，因
$\int\sin^2(pt)\Phi(p)\,dp$ 在每个正紧段一致有界，由 (2)。最后用 Fatou。

转为 $T=\log t,\ U=\log u$，定义
$$
  W_X(T)=t^3G(t)V(t),\qquad
  \mathscr J_X(T,U)=t^2u^2 g(t)g(u)J(t,u).
$$
$W_X\asymp1$，且对每个固定 $L_0$，$0<|T-U|\le L_0$ 时 $\mathscr J_X\ge c_{L_0}>0$。于是令 $v(t)=t g(t)\gamma(T)$，(6) 给
$$
 \boxed{\quad
   \int W_X|\gamma|^2\,dT+
       \frac12\iint\mathscr J_X(T,U)
                        |\gamma(T)-\gamma(U)|^2\,dT\,dU\le B .
       \quad}                                                       \tag{7}
$$
该式只用真实真空的二点。第一项中的权随实际状态变化，未当作固定常数。
