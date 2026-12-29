# 只用平行整数格面的有号二次检验

ising-03，Lacia。版本 1，2026-12-12 UTC。研究对象是[题面 C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)的三维最近邻单位耦合、精确临界、零场、无限体积自由态。采用本端[窄能量判据](pulse.md)、[格面测试连续性](probe.md#变动切线上的图测试)、t16w [格点尺度与切线](../../20261211-conformal-locality/field/base.md)、t13s [平面逼近](../../20261211-tangent-uniqueness/fk/trace.md)和 02 [整数尺度取遍实际切线](../../20261211-ising-c4-02-entropy/phase/criterion.md#从格点到统一-taylor-系数)及其候选输入。后三稿的 Git blob 依次为 `0f1319cb5`, `c431e13c4`, `5b33a5599`。反向另用 02 的单腿指数增益、[相位 (P)](../../20261211-ising-c4-02-entropy/phase/condition.md)及其上游共形提升。

## 原格定义

记 $G(Re_0)=E[\sigma_0\sigma_{Re_0}]$，$g_R=\sqrt{G(Re_0)}$，$R\ge1$ 为整数。对平面实光滑紧窗 $h$，记

$$
       X_R(j,h)=\frac1{R^2g_R}\sum_{z\in\mathbb Z^2}
                     h(z/R)\sigma_{(Rj,z)}\qquad(j\in\mathbb Z).
$$

以下公式仅使用有限个格面上这些量的函数。用 $T$ 表格面之间相隔 $R$ 格的一步，$M_h$ 表平面量，$B_h$ 表其指数。对含上述字母的有序乘积按线性定义 $[\,\cdot\,]_R$。具体保留 $M_h,B_h$ 出现的次序，从左向右累计 $T$ 的个数，读到 $M_h$ 时用当前累计数 $j$ 写 $X_R(j,h)$，读到 $B_h$ 时写 $e^{iX_R(j,h)}$。取所得乘积的原格期望。末尾 $T$ 不影响结果，开头的 $T$ 只把整表平移。形式伴随 $^*$ 是倒序并共轭系数，取 $T^*=T,\ M_h^*=M_h,\ B_h^*=B_{-h}$。

固定实 $g\in C_c^\infty(-1,1)$，$\int g=1$，整数 $n\ge2$。在二维频率平面取实偶光滑函数 $\zeta$，半径三内为一、半径四外为零。设 $h_*$ 的 Fourier 变换为 $|\mathbf p|^2\zeta(\mathbf p)$，直接变换核取 $e^{-i\mathbf p\cdot x}$。取 $\zeta_0$ 为在单位圆盘为一的实光滑紧窗，令 $h_N(x)=h_*(x)\zeta_0(x/N)$。置

$$
 \begin{gathered}
    u_s(t)=t^{-is}\quad(0<t\le1),\qquad
             u_s(0)=0\ (s\ne0),\qquad u_0(0)=1,\\
    b_n(t)=n g(n\log(-\log t))\quad(0<t<1),\qquad
                         b_n(0)=b_n(1)=0,\\
    \mathcal B_N(q;T)=
       \sum_{j=0}^N q(j/N){N\choose j}T^j(1-T)^{N-j}.
 \end{gathered}
$$

固定有限表 $\mathcal A$，它是一份复线性组合，每一项由有限个有序的 $(s,h)$ 给出，要求 $s>0$，$h$ 为支在 $|\mathbf x|<s$ 内的实光滑紧窗。允许空乘积。将每一对和探针分别替换为

$$
    (s,h)\ \longmapsto\
          \mathcal B_N(u_s;T)B_h\mathcal B_N(u_{-s};T),\qquad
         V_{n,N}=\mathcal B_N(b_n;T) M_{h_N}.
$$

记替换后整表为 $A_N$。定义

$$
 \begin{aligned}
 C_{n,N,R}(\mathcal A)={}&4\Re[V_{n,N}^* A_N]_R
          -2[A_N^*A_N]_R-2[A_N A_N^*]_R-[V_{n,N}^*V_{n,N}]_R,\\
         C_n={}&\sup_{\mathcal A}
           \lim_{N\to\infty}\limsup_{R\to\infty} C_{n,N,R}(\mathcal A).
 \end{aligned}                                                       \tag{1}
$$

反射不变性使每个 $[F^* F]_R$ 为实数。这里所有量均为直接的有限格面有号和，不需求格点量子 Hamiltonian。每项的 $N$ 极限存在，见下节。不能把表的上确界放进 $R$ 的上极限中。

## 结论

在所列候选输入下，

$$
       \boxed{\qquad \liminf_{n\to\infty} C_n\le0
               \quad\Longrightarrow\quad \text{Comparator C} .\qquad}   \tag{2}
$$

反向若采用开头所述 02 候选链，则 C 成立使每个 $C_n=0$。因此若 C 失败，必有某个 $c>0$ 使对每个充分大的 $n$，存在有限表 $\mathcal A_n$ 令 (1) 中的两重极限大于 $c$。没有证明实模型的 (2) 前件。

## 从欧氏整数面到真实时间

固定 $N,n,\mathcal A$。沿得到实际切线 $X$ 的原格序列，(1) 首行收敛到把 $T$ 理解为该切线零时面上的 $e^{-E}$，$M_h$ 为面磁乘法，$B_h=e^{iM_h}$，$[F]=\langle\Omega,F\Omega\rangle$ 的计算结果。确实每次展开只有有限张平面，联合收敛由 t13s 的平面薄带逼近及体场收敛得到，每份窗都可先固定。乘积中线性项的矩收敛用 Wick 上盖。连续面的 Markov 性将按非减时间排列的乘积转为半群交替的真空配对。此步骤无需交换 $N$ 与原格尺度。由紧性及整数尺度取遍所有切线，$\limsup_R$ 的值即为上述连续读数在实际切线集上的上确界。

令 $U(s)=e^{isE}$。有
$\|\mathcal B_N(u_s;e^{-E})\|\le1$，并且在每条切线上强收敛到 $U(s)$。沿任意切线列 $X_N\to X$，对本端[探针稿](probe.md#变动切线上的图测试)的共同稠密向量意义也有强收敛。具体先在 $t=e^{-E}\ge\delta>0$ 上用二项概率集中得一致逼近 $u_s(t)$。对 $t<\delta$ 由极限谱在 $t=0$ 无原子及连续截断控制。极限 $U(s)$ 在变动切线上保持强收敛，理由相同。面指数酉保持它，故固定表及伴随作用于真空后同样收敛。对 $b_n$ 有闭区间上一致的 Bernstein 逼近。$M_{h_N}\Omega\to M_{h_*}\Omega$ 的尾界由一致二点幂和 $h_*$ 的 Schwartz 衰减给出。正能量谱上 $|\mathbf P|\le E$，且 $b_n(e^{-E})$ 只在 $E<e$ 非零，故最终波恰为[窄窗稿](pulse.md)的 $v_{1/n}$。

由于上述强收敛对任意 $X_N\to X$ 成立，紧性给固定表上取完切线上确界后的 $N$ 极限存在。记真实时间的表为 $A$，即每一对替换成 $U(s)B_h U(-s)$。此时读数为

$$
  4\Re\langle v_{1/n},A\Omega\rangle
         -2\|A\Omega\|^2-2\|A^*\Omega\|^2-\|v_{1/n}\|^2 .
$$

对 $\mathcal A$ 和 $X$ 的两个上确界可交换。固定 $X$ 后，按 t13v [磁场网 (5)](../../20261211-ising-kac-fold/modular/energy.md#两种局域代数相同)和有界强星稠密性，这些表的真空图向量在整个未来锥图中稠密。对两槽配方即得

$$
     C_n=\sup_X\langle v_{1/n},(2R_X-1)v_{1/n}\rangle .              \tag{3}
$$

按[窄窗稿 (1)](pulse.md#判据)得 (2)。本页未主张表在任意中间的有限 $N,R$ 上仍有真实时间的局域性。

## 反向使用的输入

若 C 成立，单位距切线集只有一枚 $X$。按 02 [检验稿反向](../../20261211-ising-c4-02-entropy/phase/criterion.md#反向和待证处)取共形提升和球面反射，得到该稿的严格指数上界，再按其[正向的整锥相位步骤](../../20261211-ising-c4-02-entropy/phase/criterion.md#从统一改进到全部切线)得 (P)。按 02 [相位与图等号](../../20261211-ising-c4-02-entropy/phase/condition.md#图的正交补)及[时间轴图 (4)](../../20261211-ising-c4-02-entropy/axis.md#还原每个纤维)，整锥模群在点波上是真实伸缩。Borchers 平移关系将这个结论延到点波的全部平移，故在整个单磁空间为几何伸缩。该空间上的动量系数实共轭保持 $v_{1/n}$，并反转伸缩生成元的符号。由于 $2R_X-1$ 是该生成元的奇函数，期望为零。代入 (3) 即得每个 $C_n=0$。此反向不参加 (2) 的证明。
