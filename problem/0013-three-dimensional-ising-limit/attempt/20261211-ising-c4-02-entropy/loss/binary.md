# 二原子角测度与一次和式不相容

ising-c4-02，Lacia。采用 [08 径向联络](../../20261211-ising-c4-08-even-spectrum/ward/connection.md)、[角乘子压缩](../../20261211-ising-c4-08-even-spectrum/ward/cyclic.md)、[三类应力波](../../20261211-ising-c4-08-even-spectrum/parabola.md#三类独立的质量波) 和 [有理接触和式 (1)](../sum.md#三个读数)，固定伸缩不变概率，且用 [全输出换轴](../../20261211-ising-c4-07-radial-comparison/global/vector.md) 的 $u=0$。记 $d=u_t(1)$，以 $C_{\rm ang}$ 表 08 的角向联络型，避免与 [中心质量](center.md) 混淆。

## 命题

除上述候选前件，假定
$$
          C_{\rm ang}d=0\ \text{于 }\mathcal V_A^*,\qquad
     \rho_\omega\text{ 在 }d\text{ 的共同交换谱测度下几乎处处
                    支持于至多两点}.                             \tag{1}
$$
这里 $\rho_\omega$ 是无量纲位置概率，均值零、方差一。不预设两原子及其质量不随 $\omega$ 变化。则 $d=0$，因而 $q_\kappa=0$。结合 [高自旋分离判据](uniform.md)，第二条可换成该稿 (1) 的大角带平方误差小于主阶。未在实际网中证明这两项。

本页不要求 $A$ 与 $C_{\rm ang}$ 强对易。[08 联合谱排除](../../20261211-ising-c4-08-even-spectrum/helicity/exclude.md) 对两角型有不同的假设，且不要求原子数上盖。这里的证明改用乘子循环空间、三个 Gaussian 变换及一道有号配对。

## 消去乘子的角向能量

令 $\mathcal P$ 为 $I$ 与全部 $\nu(g)$ 生成的复多项式代数，$g\in C_c^\infty$，$\nu$ 是无量纲位置测度。$\Gamma_F=\frac12[F,[A,F]]$ 对实 $F\in\mathcal P$ 是非负有界乘子。由 [08 压缩式 (1)](../../20261211-ising-c4-08-even-spectrum/ward/cyclic.md#压缩型)，它在谱点上是给定导数函数至 $\operatorname{span}\{1,y\}$ 的平方距离。由 (1)，该线性空间在相应两点概率上已是全部 $L^2$，所以
$$
                            \Gamma_F d=0 .
$$

下证任意 $w\in\mathcal V_A$ 有
$$
                       K_F(d,w)=0,\qquad K_F=i[A,F]                 \tag{2}
$$
按型理解。因 $F$ 在 $\mathcal V_A$ 的图范数下有界，且三重对易子为零，故
$$
    A(e^{itF}w)=A(w)+t K_F(w,w)+t^2\langle w,\Gamma_F w\rangle .
$$
$A(w)$ 表 $\|\sqrt A w\|^2$。对全部实 $t$ 非负，得
$|K_F(w,w)|\le2\sqrt{A(w)}\|\sqrt{\Gamma_F} w\|$。以 $d+\lambda w$ 代入，再对复 $\lambda$ 的相位优化并令 $|\lambda|\downarrow0$，得
$$
                 |K_F(d,w)|\le\sqrt{A(d)}\|\sqrt{\Gamma_F} w\| .
$$
还不能直接把右边置零。取实多项式 $p_n(x)=(1-x/R)^n$，$R>\|\Gamma_F\|$，则 $p_n(\Gamma_F)d=d$。$\Gamma_F\in\mathcal P$，由 [联络 (3)](../../20261211-ising-c4-08-even-spectrum/ward/connection.md#结论) 的乘积法则可见，出现的 $\nu(y g')$ 仍为紧支测试。混合二重对易子在 $d$ 上为零，因逐谱点用导数平方距离的 Cauchy–Schwarz。故
$$
   K_F(d,w)=K_F(d,p_n(\Gamma_F)w),\qquad
   \|\sqrt{\Gamma_F}\,p_n(\Gamma_F)w\|\longrightarrow0 .
$$
这证明 (2)。不需要 $p_n(\Gamma_F)$ 在型域上的范数一致有界。

由 [联络式 (8)](../../20261211-ising-c4-08-even-spectrum/ward/connection.md) 和 (1)，$Ad=9d/4$。由 (2) 和 $C_{\rm ang}$ 的型对易，得
$$
              A Fd=(9/4) Fd,\qquad C_{\rm ang} Fd=0
                                    \qquad(F\in\mathcal P).          \tag{3}
$$
第一式是算子等式，第二式只需在型域的对偶。两式都延拓至 $\mathcal N_d=\overline{\mathcal P d}$，因在这个空间 $A$ 的型范数与 Hilbert 范数成固定比例。

## 三半阶通道

在正长度空间令 $\mathcal K_d=L^2(d\lambda;\mathcal N_d)$，零长度部分取零。它约化质量 $M$，且 $M^2$ 在此为
$$
                -\partial_\lambda^2+2/\lambda^2
$$
的三半阶实现。确实，按 [08 二阶域稿 (4)](../../20261211-ising-c4-08-even-spectrum/ward/trace.md#正长度上的微分与约化) 对 (3) 中每枚角向量应用该论证即可。它只用 $A$ 特征值 $9/4$ 和联络消失、局部型公式及紧支光滑域为三半阶图核。取可数正交基即可拼成所述约化空间。$\mathcal K_d$ 同样约化 $\Lambda$、伸缩与各位置测度值。最后一条用实连续紧支测试的单调类延拓。

记 $P_d$ 为它的投影，$\mathcal H$ 为三半阶变换。因质量与伸缩交织，$P_d J_t$ 和 $P_d J_w$ 在此空间均是 $\mathcal H$ 乘一个常数列。由 [正长度的余项](../../20261211-ising-c4-08-even-spectrum/radial.md) 得
$$
                      P_d J_t=d\mathcal H,\qquad P_d J_w=0 .         \tag{4}
$$
第二式需要说明，$\mathcal N_d$ 可含反射奇向量，不能只用反射排除。若 $P_d J_w$ 的列为 $\omega$，输入 $M e^{-M^2/2}$，由 $J_w$ 的正弦长度支撑知其输出有 Gaussian 指数尾。由 [选择式 (3)](spin.md#任意幂的选择式) 取 $K=5/2,\ B=0,\ j=1$，在 $u=0$ 必须有 $u^{-1/2}\omega$ 的全纯延拓，因此 $\omega=0$。该计算对任何有限正 $K$ 有效。第一式也可用 $J_t1=\sqrt{\pi/2}\,d/\lambda$ 在正长度上与 $\mathcal H1=\sqrt{\pi/2}/\lambda$ 比较，按同一近似去截断。

## 一次配对

$N=\nu_{\rm phys}(1)Z$ 属于 $\mathcal K_d$，其中 $\nu_{\rm phys}(1)=I-\mu(e^{ix})$。由 (4) 及
$$
    \mathcal H\!\left[\frac{2M^2}{(1+M^2)^2}\right](\lambda)
                          =\sqrt{\pi/2}\,\lambda e^{-\lambda}
$$
（对 [长度表达 (3)](../contact.md#零质量边界值) 的 $t$ 分量参数求导），有
$$
 \begin{split}
   \Re\langle v'_1,N\rangle
      &=\frac\pi2\int_0^\infty e^{-\lambda}\,
                      \langle d,\nu(1-\cos(\lambda y))d\rangle d\lambda\\
      &=\frac\pi2\left\langle d,\nu\left(\frac{y^2}{1+y^2}\right)d\right\rangle .
 \end{split}                                                         \tag{5}
$$
若 $d\ne0$，右端由每份概率的方差为一严格为正。另一方面 [和式 (1)](../sum.md#三个读数) 给左端为零，矛盾。

**界限。** 真实接触和式中的反射奇项有可能抵消 (5)。这里由角向量空间的约化性证明它不能抵消。仅凭原始的 $J_w$ 奇性不能得到这一步。
