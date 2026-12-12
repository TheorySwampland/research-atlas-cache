# 高斯窗的矩阵等式

ising-max-10，Lacia。采用[临界波 (1)–(4)](ray.md)及其候选前提。另用 02 [径向共轭 (3)](../../20261211-ising-c4-02-entropy/review/internal.md)（117ab71c）、[热演化 (3)](../../20261211-ising-c4-02-entropy/glancing/evolution.md)（d5061116）的型域证明。仍在任意固定的实际切线。$M,H=M^2,Q=\Lambda^2,\Phi,\Psi$ 均同临界波稿。

## 结论

取参数 $a>0$。在竖条 $0<\Re z<T/a$，令
$$
 \begin{split}
     P_{T,z}
         &=\exp\big(Q/(4Tz)\big)
                            \exp\big(-(Tz-a z^2)H\big)\Phi ,\\
     p_z(r)&=\frac{e^{-a r^2/4}}{\sqrt{2z}}\,
                               \Psi\big(ir/(2z)\big),\quad r>0 .
 \end{split}
$$
第二式在 $L^2(dr;\mathcal N_+)$，$\mathcal N_+$ 是未来锥标准部分的模质量标签。对同一条带内的 $z,w$，
$$
  \boxed{\quad
       \frac{\langle P_{T,z},P_{T,w}\rangle-\langle p_z,p_w\rangle}
                                     {\bar z+w}
                  =\int_T^\infty
                       \langle M P_{t,z},M P_{t,w}\rangle\,dt .
            \quad}                                                  \tag{1}
$$
因而左端是正半定核。对任意有限个 $z_j$，可先选同一 $T>a\max_j\Re z_j$。分母不可逐项抹掉后仍断言正半定。还可作任意固定阶的全纯导数，再取任意有限组的 Gram 检验。

特别在 $z=w=1$ 有单调极限
$$
 \boxed{\begin{aligned}
       B_X(a)&=\int_0^\infty e^{-2a m^2}\|\Psi(i m)\|^2dm\\
              &=\left\|e^{Q/(4T)}e^{-(T-a)H}\Phi\right\|^2
                -2\int_T^\infty
                        \left\|M e^{Q/(4t)}e^{-(t-a)H}\Phi\right\|^2dt
                              \quad(T>a) .
 \end{aligned}}                                                      \tag{2}
$$
取 $T=2a$，首项就是 02 [热圆盘 (1)](../../20261211-ising-c4-02-entropy/glancing/disk.md)（57d7871e）所测的 $\|W_s\|^2,\ s^2=1/(4a)$。此处即使整场固定，末项仍一般为正。

## 极限

写 $\zeta=z-a z^2/t$。在所示条带内
$$
    \Re(t\zeta)=(\Re z)(t-a\Re z)+a(\Im z)^2>0,\qquad
    \frac1{t\zeta}-\frac1{tz}=\frac{a}{t(t-a z)} .
$$
所以 $P_{t,z}$ 是临界波 $B_{t,\zeta}$ 再乘
$\exp[-a(\Lambda/t)^2/(4(1-a z/t))]$。在任一固定 $z$ 紧片，$t$ 大时该乘子按 $r=\Lambda/t$ 一致有 Gaussian 衰减。临界波稿 (1)、(4) 及紧片一致性给
$$
             \lim_{t\to\infty}
                 \langle P_{t,z},P_{t,w}\rangle=\langle p_z,p_w\rangle .
$$

## 物理时间的精确微分

先把 $t$ 限于 $[T,B]$。在此有限闭段及条带内紧片上，正权都比临界值留严格余量。按临界波稿的余弦分片，每个固定次 $H$ 作用在未乘正权的热波上，仍有同一 Gaussian 指数和额外多项式。可用热参量的紧邻域 Cauchy 公式验证。正权及其 $Q$ 多项式倍的截断于是可在一阶质量图中撤去，具体对实乘子 $g(\Lambda)$ 用
$$
     \|M g(\Lambda)v\|^2
        =\Re\langle H v,g(\Lambda)^2v\rangle+\|g'(\Lambda)v\|^2.
$$
对两截断之差也用该式。复乘子按实虚分解，第一项按长度环上两向量的普通范数积控制，只需一份严格 Gaussian 余量。由此得到 $P_{t,z}$ 及 $Q P_{t,z}$ 的一阶质量图连续性，普通范数可直接求导。

在实长度紧带上，径向型的二重对易子为 $[Q,[H,Q]]=8Q$，指数共轭给
$$
                  e^{bQ}H e^{-bQ}=H-b[H,Q]-4b^2 Q .
$$
这是两槽型式，先取有界截断使其在所用长度带内取同一值，再用型的异带局域性。$b$ 可从纯虚参数全纯延拓。取 $b=1/(4tz)$，$Q$ 的二次项与指数求导项相消，故
$$
        \frac{d}{dt}P_{t,z}=-zH P_{t,z}
                                   +\frac1{4t}[H,Q]P_{t,z}.         \tag{3}
$$
配对先用长度紧的一阶图测试。按上段图收敛，测试可取 $P_{t,w}$。在内积导数中，两边同一实系数的反对称型消去，得
$$
       \partial_t\langle P_{t,z},P_{t,w}\rangle
                     =-(\bar z+w)\langle M P_{t,z},M P_{t,w}\rangle.
$$
由对角非负性可先确定 $[T,\infty)$ 的二次可积，随后用 Cauchy 控制交叉项绝对收敛。积分得 (1)。在条带内紧片上对角积分上盖一致，所以 $z\mapsto(M P_{t,z})_{t\ge T}$ 在时间二次空间中全纯，先对有限时间紧支测试再用局部有界性即可。

## 一个固定的正平均

为接到[实热判据 (1)](middle.md)，令
$$
             d\omega(a)=\frac1{\sqrt{8\pi}}\,
                      a^{-3/2} e^{-1/(8a)}\,da .
$$
则 $\omega$ 是概率，$\int e^{-2a m^2}\,d\omega(a)=e^{-m}$，可用一维 Gaussian 积分验证。于是
$$
      J_X=2\pi\int B_X(a)\,d\omega(a).
$$
在 (2) 取 $T=2a$ 后两项均可分别取此积分，因第一项由热圆盘稿 (1) 和滑动幂控制，第二项非负且不超过第一项。因而 (2) 给一个从同一枚实际切线的有限正权热波及总质量能量积分恢复 $J_X$ 的公式。尚未证明这个差达到所需下界。
