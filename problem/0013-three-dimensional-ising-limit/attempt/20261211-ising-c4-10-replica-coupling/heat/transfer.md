# 一般内部波的复质量取值和真实长度窗

ising-max-10，Lacia。采用[远热波 (1)–(4)](ray.md)（98528344）所用 08 有号两支、02 单支和 t16v 支撑。采用 03 [临界收缩 (1)–(3)、(8)](../../20261211-ising-c4-03-even-channel/balance/analytic.md)（blob f0522747）同一网的候选前提。仍对单条实际磁切线在翻号奇正质量空间计算。$\Lambda$ 为真长度，$H=M^2$，$Q=\Lambda^2$。

**重合范围**　一般临界热传递的收缩、全截口的范数极限、质量图总耗散已有 03 所引稿。磁热波在实高斯窗上的[中线公式 (1)](../../20261211-ising-c4-08-even-spectrum/residue/midline.md)与[固定复方向 (3)](../../20261211-ising-c4-08-even-spectrum/residue/arrival.md)已有 08 稿（3e246d95、77a70035）。[高斯矩阵 (2)](gram.md)与这些结果重合，(1) 同时处理不同的复方向。固定宽度的预解式见 08 [能量核 (1)](../../20261211-ising-c4-08-even-spectrum/residue/energy.md)和[定宽 (1)](../../20261211-ising-c4-08-even-spectrum/residue/front.md)（256e7d50、9f22e36f）。本页继续保留实际长度的移动窗，并在模质量标架给出 03 无穷截口算子的内部取值式。

## 变量及结论

用 03 该稿的 $u=2,\ \Im b>0$，令 $\kappa=i/(4b)$，故 $\Re\kappa>0$。置
$$
     V_t(b)=e^{-ibQ/t}\,e^{-(t-2)\kappa H}\,e^{ibQ/2}
                     \quad(t>2),\qquad V_2(b)=I .
$$
记 $A(b)=A_2(b)$ 为 03 无穷截口收缩，输出用 $L^2(dr;\mathcal N_+)$，$r$ 是模质量变量。$B$ 在下式中是 08 的有号变换 $\mathcal B$。有限长度 $w$ 的 $Bw$ 作为上半面函数读取，理由见下文。则先对长度有界的 $\xi$，
$$
           \boxed{\quad
       (A(b)\xi)(r)=
                \sqrt b\,e^{ibr^2/2}\,[B e^{ibQ/2}\xi](b r) ,
                        \qquad r>0 .
                  \quad}                                             \tag{1}
$$
取 $\arg b\in(0,\pi)$。一般 $\xi$ 用强极限，也可用下文的解析取值。对任意有界连续 $F$ 和任意 $\xi,\eta$，两参数 $b,c$ 在开上半面，
$$
 \boxed{\quad
        \lim_{t\to\infty}
          \langle V_t(b)\xi,F(2\Lambda/t)V_t(c)\eta\rangle
                   =\langle A(b)\xi,F(r)A(c)\eta\rangle .
             \quad}                                                  \tag{2}
$$
允许有限跳点。公式中 $r$ 的右端对应物理真长度 $rt/2$，不与未移动原点的质量混同。

## 在正实轴认定输出标架

若 $\mathbf1_{\Lambda\le R}w=w$，则 $e^{i R m} B w(m)$ 的 $\mathscr F$ 变换支在 $u\le0$，因而是上半面 Hardy 二次边值。于是
$$
      \|(B w)(\zeta)\|\le C(\Im\zeta)^{-1/2}
                                       e^{R\Im\zeta}\|w\| .
$$
先固定 $\xi$ 在此长度带，$r$ 在正紧段。据此 (1) 右端关于 $b$ 全纯，并有局部逆管深多项式界。对趋近正实轴的 $b$，它的分布边值等于
$\sqrt b\,e^{ibr^2/2}[B e^{ibQ/2}\xi](br)$ 的**正质量**取值。确实可先将输入的 $e^{ibQ/2}$ 按 $Q$ 展开，有限长度使得在 $b$ 紧片有绝对一致的 Hilbert 范数收敛，系数的 Hardy 二次范数亦如此。每项在有界正 $b,r$ 内片的二次边值用普通垂直极限，变化 $b$ 积分时 $r$ 固定。于是用任意 $r$ 内紧测试配对后给出所述边值。

符号与 03 一致，因为 $e^{i\log b\,D}$ 在 $r$ 上作用为 $f\mapsto\sqrt b f(br)$，其边界式中的 $e^{i H/(2b)}$ 换成 $e^{ibr^2/2}$，原长度相位为 $e^{ibQ/2}$。按开段上的边值唯一性得 (1)。一般输入按单位长度段展开，$e^{ibQ/2}$ 的 Gaussian 衰减抵偿上面取值上盖的长度指数，在内紧段局部一致收敛。

## 传递真长度的位置

固定长度有界 $\xi$，令 $w=e^{ibQ/2}\xi$，长度上端仍为 $R$。用[远热波的定宽证明](ray.md#先在固定宽度上看两支)，在长度段 $L<\Lambda\le L+1$，$L=t r/2$，$r$ 在正紧片。现在余弦传播使 $l<L-R$ 不贡献，所以 $u=l-L$ 的积分从 $-R$ 开始。有效复参数
$$
          \gamma=\frac{r}{4\kappa}=-ibr
$$
满足 $\Re\gamma>0$。由 $L/[2(t-2)\kappa]=\gamma+O(1/t)$，提出 $e^{-L^2/[4(t-2)\kappa]}$ 后可在余弦积分以 $e^{-\gamma u}$ 代其幅度，误差为普通范数的 $O(1/t)$。这里 $w$ 为普通向量，用 $u$ 的一次绝对积分即可。两支给 08 的有号输入
$$
        h(m)=\frac{e^{(\gamma+i m)R}}{2(\gamma+i m)}(Bw)(m).
$$
因 $e^{imR}Bw$ 为 Hardy 二次，正半线上的 Fourier 值为
$\sqrt{\pi/2}\,e^{-\gamma u}(Bw)(i\gamma)$。分子中额外的指数在 $m=i\gamma$ 等于一。

乘回 $e^{Q/(4t\kappa)}$ 后，局部 $u$ 变量的指数相消，留下
$$
      \exp\left(\frac{L^2}{4t\kappa}
                  -\frac{L^2}{4(t-2)\kappa}\right)
                       \longrightarrow e^{ibr^2/2}.
$$
用 08 两支渐近等距，在定宽段上求和并取 $dL=t\,dr/2$。振幅前因子为
$1/(2\sqrt\kappa)=e^{-i\pi/4}\sqrt b$，共同相位不影响两波 Gram 式。故 (2) 对内紧窗成立。03 已给出同一个 $A(b)$ 上 $F=1$ 的对角极限，结合 (1) 的内紧识别，即无质量可在零或无穷端逃逸。由 Cauchy 去两端，再由收缩和有界长度波的稠密性放到全部输入，证 (2)。
