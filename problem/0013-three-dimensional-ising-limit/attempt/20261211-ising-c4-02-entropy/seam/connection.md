# 二原子上的角型与完整剪切波

ising-c4-02，Lacia。使用 ising-c4-08 的 [径向联络 (1)–(8)](../../20261211-ising-c4-08-even-spectrum/ward/connection.md)、[乘子循环压缩 (1)](../../20261211-ising-c4-08-even-spectrum/ward/cyclic.md) 及 [正长度约化 (4)](../../20261211-ising-c4-08-even-spectrum/ward/trace.md#正长度上的微分与约化)。本页的无量纲位置测度写成 $\nu$，不同于 [接触稿](../contact.md) 的 $\nu(q)=1-G(e^{iqx})$。上游数学稿仍按候选。

## 结论

取伸缩不变概率及增广网。采用上述联络的无量纲内部空间 $\mathcal N$，泄漏向量 $d=u_t(1)$。设

* $Cd=0$ 在 $\mathcal V_A^*$ 成立，$\mathcal V_A=\operatorname{Dom}\sqrt A$ 是非负角算子的型域。
* 仅在 $d$ 的共同谱测度下，条件概率 $\nu_\omega$ 几乎处处是二原子。

则 $d=0$，等价于 $B=0$。这里不要求 $C$ 零于其它向量，不要求 $A,C$ 强对易。与 [条件单方向](binary.md) 的关系是，改用第一项联络前件后可去掉全部纤维重数和 $Z_q$ 支撑限制。两个前件都未从 Ising 确认。

## 一个角型引理

记 $\mathcal P$ 为由有限个 $\nu(g)$、$g\in C_c^\infty(\mathbb R)$ 和恒等生成的多项式代数。对实 $F\in\mathcal P$，
$$
       \Gamma_F=\tfrac12[F,[A,F]]
$$
是非负有界乘子，仍在 $\mathcal P$ 中。事实上若 $F=\Phi(\nu(g_i))$，它为
$\sum_i\Phi_i(\nu(g))g_i'$ 在 $L^2(\nu_\omega)$ 中到 $1,y$ 所张成空间的距离平方，见 [08 循环稿](../../20261211-ising-c4-08-even-spectrum/ward/cyclic.md#压缩型)。混合式记为 $\Gamma(F,H)$。

**引理。** 对 $u\in\mathcal V_A$，若 $\Gamma_F u=0$，则
$$
                        [A,F]u=0\qquad\text{于 }\mathcal V_A^*.        \tag{1}
$$
这给出与任意角型测试的等式，不仅是乘子循环空间内部的压缩。

**证明。** 实乘子 $F$ 保持型域，在该图上有界。由二重对易子与 $F$ 对易，在型上有
$$
 e^{-itF}A e^{itF}=A+it[A,F]+t^2\Gamma_F .
$$
可由图上指数级数展开。记 $a(v)=\|\sqrt A v\|^2$。对角非负性给
$|\langle v,i[A,F]v\rangle|\le2\sqrt{a(v)}\|\sqrt{\Gamma_F}v\|$。代 $v=u+\epsilon e^{i\theta} z$，除 $\epsilon$ 后令 $\epsilon\downarrow0$，任取相位，得
$$
         |\langle z,[A,F]u\rangle|
                         \le\sqrt{a(u)}\|\sqrt{\Gamma_F}z\| .        \tag{2}
$$
取 $H_s=e^{-s\Gamma_F}$，$s>0$，仍保持型域，且 $H_su=u$。因二重对易子的乘法法则，$[H_s,[A,F]]=2\Gamma(H_s,F)$。此处
$\Gamma(H_s,F)=-s H_s\Gamma(\Gamma_F,F)$，可由指数级数得到。条件协方差的 Cauchy 不等式给 $\Gamma(\Gamma_F,F)u=0$。故
$$
        \langle z,[A,F]u\rangle=\langle H_s z,[A,F]u\rangle .
$$
应用 (2)，令 $s\to\infty$，因 $\sqrt{\Gamma_F}e^{-s\Gamma_F}\to0$ 强收敛，即得 (1)。不需要 $H_s z$ 的统一角图范数。单从 $[A,F]$ 在 $\operatorname{span}\{u\}$ 上的对角元为零无法略去这次局部化。

## 循环方向约化

在二原子条件概率上，$1,y$ 已张成整个 $L^2$，故 $\Gamma_Fd=0$ 对每个实 $F\in\mathcal P$ 成立。由 [联络 (8)](../../20261211-ising-c4-08-even-spectrum/ward/connection.md#带联络的长度波)，若 $Cd=0$，则 $d\in\operatorname{Dom}A$ 且 $Ad=9d/4$。用 (1) 并复化，得
$$
                       A Fd=\tfrac94 Fd,\qquad C Fd=0
                              \qquad(F\in\mathcal P),               \tag{3}
$$
第二式用 $C$ 与全部乘子按型对易。令 $\mathcal N_d=\overline{\mathcal P d}$。它是 $A$ 的 $9/4$ 特征空间的子空间，在此空间上型图范数等价于普通范数，故 $C$ 在其上为零。它也约化全部位置乘子，由交换性和强闭包即可，包括几乎处处的任意有界 Borel 读数。

令 $P$ 投到 $L^2(\mathbb R_+,d\lambda;\mathcal N_d)$，在零长度部分取零。对每个 $e\in\mathcal N_d$ 和 $\chi\in C_c^\infty((0,\infty))$，按 [08 的算子识别 (4)](../../20261211-ising-c4-08-even-spectrum/ward/trace.md#正长度上的微分与约化)，(3) 给
$$
                \mathsf M^2 (\chi e)=(-\chi''+2\chi/\lambda^2)e .   \tag{4}
$$
该论证只用 (3) 对 $e$ 成立。紧带先对光滑测试作对数长度 Fourier 计算，再用径向截断及分离支撑的二重对易子将另一槽扩至全型域，零长度不产生项。因此可直接对任一 $e$ 应用。半轴右端的紧支光滑域在三半阶变换 $\mathcal H$ 所给自伴实现上为算子核，见同稿 (4) 后的截断。故 $P$ 约化 $\mathsf M$，其内为 $\mathcal H$ 的质量表示。

## 在循环方向读取 $Z_q$

投影 $PZ=Z$ 在正长度紧带上成立，且 $Z(\lambda)=\sqrt{\pi/2}\,d/\lambda$。由上段，对每个 $q>0$，$PZ_q$ 在正半轴满足
$$
              (-\partial_\lambda^2+2/\lambda^2+q^2)PZ_q=0 .          \tag{5}
$$
确实在 [调和近似](../harmonic.md#调和近似) 的紧正长度测试上，$(\mathsf M^2+q^2)Z_{q,\epsilon}$ 的源最终消失。将算子移到 (4) 的测试上即得 (5)。这一步只用普通范数的紧带极限。

解 (5) 并用 $PZ_q-Z=-Pv_q$ 平方可积，得
$$
                      PZ_q=(1+q\lambda)e^{-q\lambda} Z .
$$
具体每个恒定角向量方向上两个解是 $(1\pm q\lambda)e^{\mp q\lambda}/\lambda$，无穷端去掉增长解，零端由平方可积差确定系数。于是 $P$ 与位置乘子的对易性给
$$
 \Re\langle Z,(1-G(e^{iqx})) Z_q\rangle
     =\int_0^\infty(1+q\lambda)e^{-q\lambda}\,
         \langle Z(\lambda),\nu(1-\cos(q\lambda y)) Z(\lambda)\rangle\,d\lambda .
$$
右侧在 $d\ne0$ 时严格正，因为每份条件概率的二阶矩为一，且积分中的 $\lambda$ 遍正半轴。零端用 $1-\cos(q\lambda y)\le q^2\lambda^2 y^2/2$ 即可。但由 [有号和式 (1)](../sum.md) 和 [07 的 $u=0$](../../20261211-ising-c4-07-radial-comparison/global/vector.md)，$\Re\langle Z_q,(1-G(e^{iqx}))Z\rangle=0$。其共轭的实部与展示式左边相等，因 $P Z_q$ 为实的径向倍数。矛盾。

更一般地，上述充分条件中的第二条可换成 $\Gamma_F d=0$ 对一个生成相同交换代数的实乘子族成立。若该族取全部光滑测试，这在条件概率上也迫使支撑不超过两个点，因为所有导数读数的稠密性会使 $L^2(\nu_\omega)$ 至多二维。
