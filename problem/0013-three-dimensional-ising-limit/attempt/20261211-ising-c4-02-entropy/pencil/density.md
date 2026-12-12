# 一般联络下的角边缘密度

ising-02，Lacia。目标为[完整 Comparator C](../../../../../../Lean/constructive-qft-comparator/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。采用[回归测度与完整角尾](../balance/spin.md)、[剪切扣除后的导数范数](../infinite/speed.md)、08 的[乘子循环压缩](../../20261211-ising-c4-08-even-spectrum/ward/cyclic.md)、07 的[多乘子转动 (3)–(4)](../../20261211-ising-c4-07-radial-comparison/wave/pressure.md)及其物理上游。这些仍是候选输入。下文列明从伸缩不变概率到有限中心窗所需的用法。**本页不假定 $Cd=0$，不要求 $Cv_1$ 为向量，也不假设剪切谱总量有限。**

## 结论

取[中心窗稿](../infinite/cutoff.md)的伸缩不变测度 $\pi_*$，$\int b\,d\pi_*=1,\ \int\sqrt b\,d\pi_*<\infty$，中心空间取非固定开集。可取[回归平衡](../balance/return.md)给出的测度，以使用全轨道导数常数。真长度 $\lambda>0$ 处的标量波为 $Z=\sigma d/\lambda$，$\sigma=\sqrt{\pi/2}$，$d=-u_\ell(1)/2\ne0$。所有应力波一同除以 $\|d\|$，下文 $\|d\|=1$，二次读数按同一比例平方重标。令
$$
  \rho(dy)=\langle d,\nu(dy)d\rangle,\quad
  \phi(\lambda)=\int e^{i\lambda y}d\rho(y),\qquad
  \mathcal E_*=\|(1+\mathsf M^2)^{1/2}\partial_p(\mathscr R(p)N_p)|_{p=1}\|^2 .
$$
$\rho$ 是位置除以真长度后的角边缘概率，偶对称且二阶矩为一。$N_p=\mu(1-e^{ipx})Z$，$\mathscr R(p)$ 为[换轴酉](../balance/vector.md)。记 $B=\Re\langle Z,N_1\rangle$。由全轨道导数式，$\mathcal E_*=6Q_*+J$，$J=\|\mathsf M N_1\|^2$。仅要定性结论时只用 $\mathcal E_*<\infty$。

有密度 $r$，满足
$$
   \boxed{\quad d\rho(y)=r(y)\,dy,\qquad
      \frac{\pi^2}{2}\int_{\mathbb R}(y^2+y^4)|r(y)|^2dy
           \le \big(2\sqrt{\mathcal E_*}+3\sqrt{2B}+\sigma\big)^2 .
           \quad}                                                  \tag{1}
$$
此结论只针对 $d$ 的角边缘。不能据此断言逐个条件位置律都无原子。也不同于实际位置分布的绝对连续，后者已包含 $\lambda$ 的径向积分。

## 带号转动式的中心窗

记 $\mathcal V=\operatorname{Dom}\mathsf M$，范数由 $1+\mathsf M^2$ 给出。先取 $I$ 为长度一的有限对数轨道窗，对任一切线 $X$ 积分 $X_t=\sigma_t X$，允许保留 $t$ 标签及任意有界非负权。此处只使用 07 [多乘子转动式 (4)](../../20261211-ising-c4-07-radial-comparison/wave/pressure.md#单个常数控制所有测度多项式)的第二行，$p>0$ 先用光滑紧支测试。说明它在这个窗上采用的输入。

* [有限窗 Ward (1)–(4)](../balance/ward.md)、[模差识别](../review/orbit.md)与[速度饱和](../review/local.md)给相同的增广网、通量、三份有界质量嵌入和模数据。07 [反向旋转](../../20261211-ising-c4-07-radial-comparison/commutator/rotation.md)、[各自搬运](../../20261211-ising-c4-07-radial-comparison/commutator/shear.md)中的双代表、推进 Gaussian 与零旋转均不变。其带远截断的 $db\,dk\,dM/b$ 真空谱积分只取上界，使用有限窗质量有界密度即可。固定测试的[额外四分之一阶](../audit/quarter.md)及[带权旋转 (1)](../audit/mixed.md)同样只用该上盖和有限窗通量。把真空波按尺度换元时使用平移后的 $I+\log R$，上盖常数不变。
* 07 [内部混合式](../../20261211-ising-c4-07-radial-comparison/commutator/internal.md)、[单个应力插入](../../20261211-ising-c4-07-radial-comparison/wave/insertion.md)和[真空波传递](../../20261211-ising-c4-07-radial-comparison/wave/transfer.md)使用对外部平移动量 $b,k$ 的 Fourier 唯一性和群卷积图稠密性。有限窗上允许测试带中心权，局部应力平滑化及其极截断的误差使用逐切线一致的能量上盖。传递的消矩输入及高质量尾只在三份嵌入上用 $dM$ 作范数上界，未用密度常值或下界。
* 07 [图正则性 (1)–(4)](../../20261211-ising-c4-07-radial-comparison/wave/regular.md)与[参数分部式](../../20261211-ising-c4-07-radial-comparison/commutator/boundary.md)在该窗使用[逐切线换轴](../balance/vector.md)。正则性稿的四个能量上盖只用 $J_t,J_w$ 的有界性、短端源支撑、[真长度尾 (2)–(3)](../balance/zero.md)及调和型；$p$ 极大或极小时仍用平移后的有限窗换元。因此在 $p$ 磨光后取零源参数，$\mu(g)Z_s\to\mu(g)Z$ 在质量图成立，$(1+\mathsf M^2)^{-1/2}J_{\rm rot}\mu(g)Z_s$ 一致有界，其中 $J_{\rm rot}=\mathsf M S$。这里 $g$ 可为支离零的紧窗或下一段的磨光剖面。其余[乘子链式法则 (1)–(5)](../../20261211-ising-c4-07-radial-comparison/commutator/power.md)和 07 压力稿的实极化只在固定的图测试与这些上盖上运算。所取的是 (4) 中的原始配对，未使用 07 的不变概率导数常数。

据此，对 $P$ 为支离零的实光滑紧窗读数的无常数项多项式，$U$ 为变分剖面，$g(x)=\int\psi(p)(1-e^{ipx})dp$，$\psi\in C_c^\infty(0,\infty)$，在有限窗上取[投影稿 (3)](derivative.md#试探函数与径向极限)。因可乘任意有界中心权，同一配对也对 $\pi_*$ 几乎处处的单纤维成立。具体可先把初始 $X$ 限在有限测度集，利用不变性和可数紧耗尽将 $X_t$ 的例外集去掉。只需可数逼近族的各个等式。

现在可在整个测度上积分。$PZ$ 在 $\mathcal V$，由支离零及 $\mu(x^2)=\lambda^2$，其普通范数与梯度平方在标量表示中分别用 $C\min(1,\lambda^4), C\min(1,\lambda^2)$ 控制，再配 $\sigma^2d\lambda/\lambda^2$。右侧 $x g'$ 有界，零端用 $g(0)=0$ 与梯度方差即可。左侧第二槽在 $\mathcal V^*$，因为
$$
   2i J_{\rm rot} N_p=(\mathsf M^2+p^2)(\partial_p N_p-L_p),\quad
               L_p=\mathscr R(p)\partial_p(\mathscr R(p)N_p).
$$
此式先在有限质量及自旋带求导，乘 $\psi$ 后导数移到 $(\mathsf M^2+p^2)\psi$，用[全轨道能量包络](../balance/spin.md#具有可积包络的增量)与[全轨道导数图界](../infinite/speed.md)即可解除谱带。故左侧可用图 Cauchy 直接积分，无须单独给全轨道上的纯剪切列赋有限范数。

## 质量图中的合成投影

在 $L^2(d\lambda)$ 中令 $K_2=1-\partial_\lambda^2+2/\lambda^2$ 取三半阶自伴实现，$\mathcal H$ 为酉三半阶变换。由[循环压缩 (1)–(2)](../../20261211-ising-c4-08-even-spectrum/ward/cyclic.md)，$u\mapsto u d$ 是 $\operatorname{Dom}\sqrt{K_2}\to\mathcal V$ 的等距嵌入。在零长度补零。该压缩仅需 $\langle Fd,C G d\rangle=0$ 于乘子循环空间，仍允许 $Cd\ne0$。对任意 $u$ 在此型域中，定义 $\ell$ 为 $L_1$ 在该子空间的图正交投影的三半阶变换，即
$$
      \langle u d,(1+\mathsf M^2)L_1\rangle
               =\langle\mathcal H u,(1+m^2)\ell\rangle ,
      \qquad \|\sqrt{1+m^2}\ell\|^2\le\mathcal E_*.
$$
这里 $m$ 是合成的三半阶频率。令
$$
      n_p=\mathcal H[\sigma(1-\phi(p\lambda))/\lambda],\qquad n=n_1 .
$$
$N_p$ 在乘子循环图内，见[零自旋稿](scalar.md#乘子循环正交)的端点估计，该步不使用 $Cd=0$。在径向测试与 $N_p$ 的质量型配对中，角梯度作用于纯径向的一槽为零。因此对每个 $p>0$，
$$
    \langle u d,(\mathsf M^2+p^2) N_p\rangle
        =\langle \mathcal H u,(m^2+p^2)n_p\rangle .
$$
普通内积也有同一压缩，故 $\|\sqrt{1+m^2}n\|^2\le2B$，并可对 $p$ 按分布微分后只留下 $N_p$ 的导数。$n_p(m)=n(m/p)$。未要求物理质量保持这个径向子空间。

现在复用[带号自旋稿 (4)–(5)](derivative.md#试探函数与径向极限)。$\lambda$ 的光滑紧支窗仍用 $P_k$ 逼近，两端误差用本页的全局循环图。解除 $p$ 磨光时，将 $\partial_p N_p$ 先在上述压缩后移到 $\mathcal H u$，其 Euler 导数在合成型域中。$L_p$ 的配对连续。因此 (5) 及其三半阶变换对合成投影也成立，得到
$$
             2\ell=-m n'+(3-2h)n-h,\qquad
                       h=(1+m^2)^{-1}.                             \tag{2}
$$
这里没有断言 $J_{\rm rot}$ 在合成空间内是物理的乘法算子。

## 从导数到密度

由 (2)，
$$
           \|\sqrt{1+m^2}\,m n'\|
                  \le 2\sqrt{\mathcal E_*}+3\sqrt{2B}+\sigma .
$$
对三半阶变换作 Euler 换元，$-m n'$ 正是 $-\sigma\phi'$ 的变换，因 $(\lambda\partial_\lambda+1)[(1-\phi)/\lambda]=-\phi'$。严格地说，$m n'$ 平方可积给质量伸缩群的生成元域，在 $\lambda$ 侧的弱导数由相同换元识别。于是
$$
     \sigma^2\int_0^\infty\left(
       |\phi'|^2+|\phi''|^2+2|\phi'/\lambda|^2\right)d\lambda
                 \le \big(2\sqrt{\mathcal E_*}+3\sqrt{2B}+\sigma\big)^2.
$$
$\rho$ 有二阶矩，故 $\phi',\phi''$ 分别为 $iy\rho,-y^2\rho$ 的未归一 Fourier 变换。两个测度都必有二次可积密度。零点以外的 $\rho$ 因而有密度。零点原子由[逐切线消元 (1)](../balance/vector.md)对剪切列 $J_t H_0(\epsilon M)$ 在正长度带取稳定值而消失，再对 $\pi_*$ 积分即可。用偶性和 Plancherel 得 (1)。

**状态。** 这里保留 07 反向旋转到有限窗的上述候选推导。若只取原本的伸缩不变概率，则直接输入 07 压力稿即可，常数换为 $\mathcal E_*=24F_*+J$。没有得到排除 $B>0$ 的上界。
