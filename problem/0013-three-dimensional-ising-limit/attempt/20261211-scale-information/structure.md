# 占据结构因子与相对位移的纵谱

ising-04，Lacia。沿用 [磁矩平方点过程 (1)–(7)](particle.md) 的三维临界磁切线 $X$、任意单位、剂量 $t>0$ 与强度 $E=tP'_-(t)$，以及 [相对位移谱 (1)–(2)](relative/spectrum.md) 的 $M_L,M_T,\chi_E,\chi_P$。令 $\beta<3/4$ 为滑动幂上指数。各篇原格及连续场前提均作候选输入。以下给出只涉及一个频率的不等式及零频的剂量导数界。

## 陈述

令 $N$ 为极限点过程的计数测度。其中心化协方差有下式，$\rho_t$ 是 $[0,\infty)$ 上正测度，
$$
 \begin{aligned}
   \operatorname{Cov}(N(dx),N(dy))
      &=E\,\delta_x(dy)\,dx+H_t(|x-y|)\,dx\,dy,\\
        H_t(r)&=\frac1r\int_{[0,\infty)}e^{-mr}\,d\rho_t(m),
              &\rho_t([0,R])&\le C_t R^{4\beta-1}\quad(R\ge1).
 \end{aligned}                                                       \tag{1}
$$
令 $q=|\omega|>0$，在 $\widehat f(\omega)=\int e^{-i\omega\cdot x} f(x)dx$ 的约定下定义
$$
       S(q)=E+B(q),\qquad B(q)=4\pi\int\frac{d\rho_t(m)}{m^2+q^2},
   \qquad e(q)=\int\frac{m^2}{m^2+q^2}\,d\chi_E(m).
$$
$S(q)$ 是上述协方差的 Fourier 乘子。对每个 $q>0$，
$$
     \boxed{\qquad
        e(q)\ \le\ \frac{E B(q)}{E+B(q)},\qquad
        4M_L(q)S(q)\ge E^2 q^2 .
            \qquad}                                                \tag{2}
$$
两式等价。下一个上界不要求可微性，允许无穷值。令 $u=\log t$、$b(u)=e^u P'_-(e^u)$，有
$$
 \boxed{\quad
 S(0):=\lim_{q\downarrow0} S(q)
 \ \le\ \liminf_{\substack{\epsilon\to0\\\epsilon\ne0}}
                 \frac{b(u+\epsilon)-b(u)}{\epsilon}.
 \quad}                                                            \tag{3}
$$
特别地，$b$ 可微时取 $V=b'(u)$ 即得
$$
      E\le \frac{E^2}{E-e}\le S(0)\le V,
                       \qquad e=\chi_E((0,\infty)).
                                                                    \tag{4}
$$
在此处 $E-e>0$。$S(0)$ 也恰为无限过程里大立方计数的极限方差密度。本文不把 $S(0)$ 认作 $V$。右端来自均匀改剂量，左端只用了固定域中的波动。

## 位置协方差的两次谱表示

由 [计数公式 (2)](particle.md) 及 GKS，除自配对以外的协方差是非负测度，平移和旋转不变。其密度 $H(r)\le C_t(1+r^{-4\beta})$ 由同稿的四标上盖得到。固定镜面为第三坐标零面，取严格正高度的线性统计。反射正性给核 $H(|x-\theta y|)$ 的正性，点数的对角项在这一配对中为零。

先以两维的光滑非负近似单位在相同横向中心作平均。趋于一点后，$H(s+v)$ 在 $s,v>0$ 上是 Hankel 正核，按分布理解。此处取极限可先在 $s+v$ 上作变量代换，将 $\sqrt{(s+v)^2+|x_\parallel|^2}$ 换成积分变量。在正紧段上代换的测试一致光滑收敛。由正半轴平移半群，$H(r)$ 有光滑完全单调版本。具体用 [相对位移谱的 Hankel 构造](relative/spectrum.md#fourier-乘子与镜面)，平移内积远处有界即可迭代出压缩性，不需任意幂衰减。这一步可有零谱原子，等于 $\lim_{r\to\infty}H(r)$。但 $|D_L|^{-2}\operatorname{Var} N_{D_L}\to0$ 由 [密度 (7)](particle.md)，故极限为零。

再取实非负横向窗 $\psi_L(z)=L^{-1}\psi(z/L)$，其中 $\psi$ 光滑紧支且二次范数为一。令 $B_L(z)=\int\psi_L(y)\psi_L(y+z)dy$，有 $0\le B_L\le1$ 且逐点趋一。由同一正性，
$$
        h_L(s)=\int_{\mathbb R^2} B_L(z)
                       H(\sqrt{s^2+|z|^2})\,d^2z
$$
是完全单调函数。故 $-h'_L$ 也完全单调。固定 $s>0$，
$$
        -h'_L(s)\longrightarrow
             -2\pi s\int_s^\infty H'(r)\,dr=2\pi s H(s).
$$
支配用 $H'\le0$ 和无穷远的零值。即使 $h_L(s)$ 无有界极限也可这样做。用正 Laplace 测度在各紧段取弱极限，尾在较小的正时间有统一指数矩界，得到 $s H(s)$ 的正 Laplace 表示。用 $s=1/R$ 代入其上盖即得 (1)。本步未排除 $\rho_t$ 在零点有质量。

三维核 $e^{-m|x|}/|x|$ 的 Fourier 变换由球坐标积分为 $4\pi/(m^2+q^2)$，对 $m=0$ 用递减到零的正质量取分布极限。小质量的共同上盖 $4\pi/q^2$ 局部可积，大质量由 $4\beta-1<2$ 支付。故 $B(q)$ 在非零频率光滑，并无另加的零点质量或多项式。对 $q\ge1$，同一上盖及二幂分段给 $B(q)\le C_t q^{4\beta-3}$。

## 位移与计数配对

对紧支光滑向量场 $v$、标量 $f$，在 [点过程 (3)](particle.md) 中用 Cauchy，再过大立方，
$$
           E^2\left|\int v\cdot\nabla f\right|^2
                         \le 4 M(v,v)\operatorname{Var} N(f).
                                                                    \tag{5}
$$
这里使用的是**两份**单层报告密度相乘的重权，不是单份真实报告律。由分片的磁矩平方表示，即使没有先在无限点过程定义得分，(5) 仍成立。复化时左边改为与 $\bar v$ 的配对，右边取 Hermite 二次型。

两项测试用同一非零动量 $\omega$，即
$$
  f(x)=L^{-3/2}\phi(x/L)e^{i\omega\cdot x},\qquad
                  v(x)=\omega f(x)/q ,
$$
其中 $\phi$ 为实光滑紧支二次单位窗。左边是 $E^2q^2$。右边用两乘子在非零频率的连续性，得到 (2)。具体地，$M$ 的乘子至多二次增长，$S$ 在零点附近至多为 $C(1+q^{-2})$，离主频的固定距离由 $\widehat\phi$ 的快速衰减控制。代入 $4M_L(q)=q^2(E-e(q))$ 得第一式。

## 只在一个有限域改剂量

固定单位立方 $J$，取 $D\supset J$。将全空间的点过程以 $e^{\epsilon N_D}$ 归一重权，写所得 $N_J$ 均值为 $b_D(\epsilon)$。由 [点过程 (2)](particle.md) 的逐点换剂量，在有限大宿主内这等于 $t e^\epsilon$ 乘 $V_J$ 的均值，模型只在 $D$ 取新剂量，外侧仍为 $t$。先在有限域中再取自由耗尽，由指数矩界可传重权。GKS 因而给
$$
         b_D(0)=b(u),\qquad
         \frac{b(u+\epsilon)-b(u)}{\epsilon}
                 \ge\frac{b_D(\epsilon)-b_D(0)}{\epsilon}
                                      \quad(\epsilon\ne0).
$$
对负 $\epsilon$ 是全域同时减弱比局部减弱更低。令 $\epsilon\to0$，右边趋于 $\operatorname{Cov}(N_J,N_D)$。再送 $D\uparrow\mathbb R^3$，由 (1) 及非负性，该协方差趋于 $E+\int H(|x|)dx=S(0)$，允许无穷大。对单个增长立方的计数方差除以体积，给 $H$ 乘上同一立方与其平移的交叠体积比例；该比例递增到一。证 (3)，(4) 随 (2) 得到。

**缺口。** 在 $V$ 有限时，(4) 是对 $e$ 的上盖。[严格平均 (1)](relative/average.md) 所缺的是 $e+4p/3$ 的另一侧，$p=\chi_P((0,\infty))$。这里没有把纵向的标量压缩界当作对横向谱的估计。
