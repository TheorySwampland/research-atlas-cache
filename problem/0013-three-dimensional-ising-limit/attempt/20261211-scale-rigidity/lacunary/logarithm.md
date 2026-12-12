# 记录平均与首态梯度的对数矩

用[倒数位置权 (1)–(3)](log.md)及其全部候选输入。另用 [07 首谱重叠 (1)][ground]、[固定片平均 (4)][mean]。记 $G=Dv>0$，$F_y=q_y G_y$，$\nu(dy)=M(dy)/q_y$，$m=\nu(\mathbb R^2)$，$W$ 为倒数位置权稿的两项非负和。积分在同一张真面记录下进行。

## 结论

任意固定的 $0<p<\infty$ 都有一致上盖
$$
 \boxed{\qquad
        \sup_X E\int q_y\,|\log G_y|^p M(dy)<\infty .
       \qquad}                                                     \tag{1}
$$
另取记录平均
$$
                   l=\frac1m\int\log F_y\,\nu(dy).
$$
则任意 $p<\infty$、$p>0$，
$$
 \boxed{\qquad
             E[(1+|l|)^p(1+W)]\le C_p .
       \qquad}                                                     \tag{2}
$$
(1) 是关于记录和位置的结论。它不等同于 $E\int q G^{-a}dM<\infty$ 对某个 $a>0$，也没有识别物理时间导数 $k_r$ 的谱。

## 同一记录内的振荡

写 $L_y=\log F_y$。按[倒数位置权 (2)](log.md)的核下盖和 $e^{|x|}\le e^x+e^{-x}$，
$$
          \iint e^{|L_y-L_z|}M(dy)M(dz)
                     \le C(W+M(\mathbb R^2)^2).
                                                                    \tag{3}
$$
故几乎每份记录上 $L$ 在 $L^1(\nu)$ 中，只须先用 $M$ 几乎处处的一个有限值作基准。对任意固定 $j\ge1$，令
$$
              R_j=\frac1m\int |L_y-l|^j\nu(dy).
$$
$R_j$ 有每个固定阶的共同高矩。用归一 $\nu$ 上的 Jensen 把中心化差换成两位置差，再用任何 $0<\sigma<1$，由 (3) 得
$$
                  R_j\le C_{j,\sigma}
                     [(W+M(\mathbb R^2)^2)/m^2]^\sigma .
$$
依所需矩次取 $\sigma$ 充分小，$E W$、$m^{-1}$ 和总质量的矩界即可支付。以下 $Y$ 表任意可加大到包含这类量的非负记录函数，仍有全部固定高矩的一致界。

## 记录微分

记 $T_L(t)=(-L)\vee(t\wedge L)$，$L\ge2$，并令
$$
        b_y=T_L(L_y),\qquad l_L=m^{-1}\int b_y\,\nu(dy),
             \qquad l_{L,d}=(m\vee d)^{-1}\int b_y\,\nu(dy)
                         \qquad(0<d\le1).
$$
于是
$$
             |l_L-T_L(l)|\le R_1,\qquad
           m^{-1}\int|b_y-l_L|^2\nu(dy)\le R_2 .
$$
第二式用一 Lipschitz 压缩不增方差。由[07 固定片平均 (4)][mean]的乘积法则，有
$$
     D_z l_{L,d}=\frac1{m\vee d}
       \int [D_z b_y+2 c_h(y,z)(b_y-\mathbf1_{\{m>d\}}l_L)]\,\nu(dy).
                                                                    \tag{4}
$$
在 $\{m=d\}$ 处按等值集梯度为零使用。第一项可写成 $D_z b_y=\mathbf1_{\{|L_y|<L\}}D_z G_y/G_y$。

说明域与无穷位置的处理。先截 $y$ 在固定紧片，用一份确定光滑截止。此时 $G\in\mathscr V$，$b$ 是其位置有界、关于 $G$ 为 Lipschitz 的截断，零附近恒为 $-L$，在所取紧片上的 Lipschitz 常数有限。用联合型核逼近、光滑压缩和等值集局部性即可。位置变化对跳差新增的一次差由 $q$ 在紧片上的光滑性和 $E[k M M]$ 近对角的三次逆幂上盖控制。对有界联合型域向量 $b$，将其积分乘 $(m\vee d)^{-1}$ 时，记录微分的误差平方按 Cauchy 至多付 $d^{-1}$ 倍无权联合梯度误差，因此可同[固定片平均][mean]从有界型核换到 $b$。分母的微分用[倒数位置权稿](log.md#参照向量的型)的 $D m$ 公式。最后去紧截断，首项在 $L^2(q\mu)$ 收敛，由 $E W<\infty$ 和固定 $d>0$；其余由 $|b|\le L$、[行和上盖 (2)](log.md)和 $\int q\,dM$ 的高矩支配。因此 $l_{L,d}$ 属 $B$ 型域。

用 $|c_h|\le C\sqrt k$ 和[倒数位置权 (2)](log.md)的双向行和，核 $c_h$ 从 $L^2(\nu)$ 到 $L^2(qM)$ 的算子范数至多 $Y$。这里用的两个行和分别是 $\int |c_h(y,z)|\nu(dy)$、$\int |c_h(y,z)|q_z M(dz)$。故由 (4) 有
$$
 \boxed{\quad
       m\Gamma_q(l_{L,d})\le C W+Y(1+L^2\mathbf1_{\{m\le d\}}),
       \quad
       \Gamma_q(l_{L,d})\le (C/d) W+
                                 Y(1+L^2\mathbf1_{\{m\le d\}}).
       \quad}                                                       \tag{5}
$$
确实第一项按 $y$ 积分 Cauchy 后只付 $m/(m\vee d)^2$ 倍 $W$。第二项先用 $b_y-l_L$ 的平方平均上盖 $R_2$，再用 $m^{-1}$ 的矩。$\{m\le d\}$ 所多的常数最多 $L$，另用一次核行和。两式可共用扩大后的 $Y$，不依赖 $L,d$。

## 两步升矩

对固定 $s\ge0$，简记 $\langle t\rangle=(1+t^2)^{1/2}$。先有
$$
              E[\langle l_L\rangle^{2s}W]
                    \le C_s E[Y\langle l_L\rangle^{2s}] .
                                                                    \tag{6}
$$
$s=0$ 已知。$s>0$ 时在[倒数位置权 (1)](log.md)中以 $\psi=\langle l_{L,d}\rangle^s$ 测试。固定 $L,d$ 时有界且 (5) 保证测试合法。链式法则使右侧的梯度项至多
$$
       C_s E[\langle l_{L,d}\rangle^{2s-2}
                   (W+Y+Y L^2\mathbf1_{\{m\le d\}})] .
$$
先固定 $L$ 令 $d\downarrow0$，用 $W$ 一次可积及高矩支配。$\langle l_L\rangle^{2s-2}W$ 在 $|l_L|$ 大于一个只依 $s$ 的数时可用左端一半吸收，其余部分用 $E W$ 即得 (6)。

接着若 (6) 的右边关于 $L$ 有统一上盖，就有
$$
             \sup_X E|l|^p<\infty\qquad(0<p<2s+2).
                                                                    \tag{7}
$$
对 $z=\langle l_{L,d}\rangle^{s+1}$，用 (5) 第二式及 $|l_{L,d}|\le|l_L|$，得
$$
 E\Gamma_q(z)\le C_s d^{-1}
                  +C_s E[Y\langle l_L\rangle^{2s}]
                  +C_{s,N}L^{2s+2}d^N ,
$$
其中 $N>0$ 任意，末项用 $m^{-1}$ 的高矩。此处 (6) 右侧的 $Y$ 取足够大，兼含 (5) 中的量。由标量谱隙，同一上盖乘常数控制 $\operatorname{Var}(z)$。

为同时控制均值，存在 $c,C>0$ 使 $\Pr(|l|\le C)\ge c$ 一致成立。事实上
$$
             \int F_y\,d\mu=\lambda\langle v,h\rangle\ge c_0>0 ,
                       \qquad
             \int q_y G_y^2\,d\mu=\lambda\le C_0 .
$$
取固定大 $R$，由 $E\int_{|y|>R}q_y\,dM_y$ 一致小及 Cauchy，可把第一下盖保留一半在紧片内。紧片上 $q$ 有界，故在某个固定区间 $[\epsilon,\epsilon^{-1}]$ 内有统一正的 $E\nu$ 质量使 $F_y$ 落在其中。又 $E[m R_1]$ 有界，可同时要求 $|L_y-l|$ 至多固定大数。这给 $E[m\mathbf1_{\{|l|\le C\}}]\ge c'>0$，由 $m$ 的二次矩即得所称概率。增加 $C$ 可同时要求 $R_1\le C$ 并保持正概率。在该事件上 $|l_{L,d}|\le 2C$，于是 $E z^2$ 至多为 $C_s(1+\operatorname{Var}z)$。

任取很小的 $\epsilon>0$，用 $d=L^{-\epsilon}$ 及足够大的 $N$，得到 $E z^2\le C_{s,\epsilon} L^\epsilon$。在 $|l|\ge L,\ m>d,\ R_1\le L/2$ 上，$|l_{L,d}|\ge L/2$。其余两项用高矩，因而
$$
                   \Pr(|l|\ge L)\le C_{s,\epsilon}
                                                L^{-2s-2+\epsilon}.
$$
这就给 (7)。从 $s=0$ 起步，若 $l$ 的 $p$ 次矩已有一致上盖，因 $|l_L|\le |l|+R_1$，任意 $2s<p$ 时 (6) 右侧都由 Hölder 有统一上盖。每步可至少再升一阶，故 $l$ 的全部固定阶矩成立。最后对任意 $s$ 用 (6) 及 Fatou，得 (2)。

## 回到二次位置测度

(3) 先给 $\nu$ 平均的全部振荡矩 $R_j$。要换成 $q M$，取 $\theta>0$ 足够小使
$$
         E\int q_y^{1+2\theta}\,M(dy)\le C_\theta ,
$$
由[全平面尾][tail]单位片的 $O((1+|y|)^{-4p_*})$，取 $\theta<p_*-1$。因此 $q^2=d(qM)/d\nu$ 在联合 $\pi\nu$ 下有 $1+\theta$ 阶矩。由 Hölder 和 (2) 得 $E\int q|L_y|^p M(dy)$ 一致有界。$\log q_y$ 亦满足此式，于是 $\log G_y=L_y-\log q_y$ 给 (1)。

[ground]: ../../20261211-ising-c4-07-radial-comparison/review-heat/ground.md
[mean]: ../../20261211-ising-c4-07-radial-comparison/ground/average.md
[tail]: ../../20261211-ising-c4-07-radial-comparison/shell/tail.md
