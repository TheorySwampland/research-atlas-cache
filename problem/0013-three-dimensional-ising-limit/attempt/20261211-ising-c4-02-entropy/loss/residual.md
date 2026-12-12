# 整锥的标准性与一个剩余谱分布

ising-c4-02，Lacia。采用 [磁二点加权](../weight.md)、[整锥投影](../axis.md)、[虚时点波](../charge.md)、[磁标量谱比较](../scalar.md) 和 [Mellin 公式 (4)](../mellin.md#复核后的精确式)。以下结论只给加权支撑的候选结构，不证明 $K_*=0$。

## 有限损失蕴含标准性

设 $K_*=\lim_{s\to\infty}k(s)<\infty$。则对加权概率 $\mu$ 几乎每一枚 $X$，真空 $\Omega_X$ 对磁场网的全未来锥 $M_X$ 循环且分离。记 $D_+$ 为 $-\log\Delta_{M_X}/(2\pi)$ 的直积分，$\psi=(\psi_X(1))_X$。有
$$
       \psi\in\operatorname{Dom}|D_+|^{1/2},\qquad
                         \langle\psi,D_+\psi\rangle=K_*              \tag{1}
$$
（按型理解）。

**证明。** 由 [虚时点波的预解积分](../charge.md#域与极限)，全未来锥的第一图块 $R$ 在 $\psi$ 上满足
$$
       \int_{[0,1]}
         \left|\log\frac{x}{1-x}\right|\,d\langle\psi,E_R(x)\psi\rangle
          <\infty .
$$
确实对 $f_\lambda(x)=x/(1+(\lambda-1)x)$，$\psi$ 上的积分
$\int d\lambda\langle f_\lambda(R)-f_\lambda(R_0)\rangle$
非负有限，而 $R_0$ 是 [时间轴参考图](../axis.md#单一标量及等号)，其 $D_0$ 在 $\psi$ 上有有限一阶绝对矩。为得到带绝对值的结论，还可直接用 $R\ge R_0$，对 $0<\lambda<1$，
$(1+\lambda)^{-1}-f_\lambda(x)$ 的正部至多一，对 $\lambda\ge1$ 则相反方向的正部至多 $1/\lambda-(1+\lambda)^{-1}$。后一段的负向损失由 $R_0$ 支配到这些可积余量。交换非负积分即得。去绝对值时所得恰为 $2\pi K_*$。

因而 $R$ 的特征值一投影消灭 $\psi$。由加权的换元酉对整个锥图的相容性，也消灭每个 $\psi(r)$，故按 [整锥投影的支撑论证](../axis.md#由单场波得到真空分离) 得标准性。特别是从单场波推到全代数所用的正向时间磨光和公共能量域仍须沿用。现在 $R=(1+e^{-2\pi D_+})^{-1}$，即有 (1)。同理，若一开始就知道几乎处处标准且 $\psi\in\operatorname{Dom}|D_+|^{1/2}$，预解积分也给 $K_*<\infty$。

## 剩余生成元

令 $e^{itD_{\mathrm g}}$ 为 [磁标量稿](../scalar.md#表示) 中 $s=e^t$ 的加权换元酉。在整个直积分 Hilbert 空间，它和 $D_+$ 的酉群强对易，因为它把全未来锥的真空实子空间送到自身。这里无需 $e^{itD_{\mathrm g}}$ 固定全局常数真空，正权与实空间的相容性已经足够。记
$$
          A=D_+-D_{\mathrm g}
$$
为联合谱计算中的自伴差。它的酉群与所有平移和 Lorentz 变换对易，也与换元酉对易。前者由两边分别满足同一 Borchers 平移关系及绕锥顶的 Lorentz 协变性。下文 $A$ 与 [Mellin 稿](../mellin.md) 的单向投影记号分开使用。

存在实轴概率 $\rho$，对时间轴单场波的复闭张成 $\mathcal L$ 有
$$
 \begin{split}
       \langle f,E_A(I)g\rangle&=\rho(I)\langle f,g\rangle
                                             \qquad(f,g\in\mathcal L),\\
                    \rho(-da)&=e^{-2\pi a}\rho(da),\\
          2^{2d+1}K_*&=2\int_{\mathbb R} a\,\rho(da)
                    =2\int_0^\infty a(1-e^{-2\pi a})\rho(da).
 \end{split}                                                         \tag{2}
$$
第一个等式是压缩，不能先假设 $\mathcal L$ 约化 $A$。

**证明。** 在 $\mathcal L$ 上时间平移是乘 $e^{itE}$，换元群为
$f(E)\mapsto e^{ds} f(e^s E)$，谱权是 $E^{2d-1}dE/\Gamma(2d)$。与二者对易的有界算子必为常数，先用时间谱简单性，再用全部伸缩不变。因两群均约化 $\mathcal L$，$E_A(I)$ 的压缩是非负常数，从而得到概率。由于它和 $D_{\mathrm g}$ 的谱投影对易，上式还表明在 $\mathcal L$ 任一单位向量上，$(A,D_{\mathrm g})$ 的联合谱律为 $\rho$ 与该向量的 $D_0$ 谱律之乘积。

取全未来锥标准实空间的模共轭 $J_+$，它与两种酉群对易，因反线性而把 $A$ 送至 $-A$。取时间轴实测试波 $g$，即 [时间轴参考图](../axis.md#时间轴的比较图) 中实 $f$ 的 $\xi_f$，归一到单位向量。它属于物理的全锥实空间和参考实空间，故 $J_+e^{-\pi D_+}g=g$、$\|e^{-\pi D_0}g\|=1$。于是
$$
 \rho(-I)=\|E_A(-I)g\|^2
     =\|E_A(I)e^{-\pi D_+}g\|^2
     =\int_I e^{-2\pi a}\rho(da) .
$$
这里最后一步用联合谱律乘积和非负积分。对 $\psi/\|\psi\|$，(1) 和 $D_0$ 谱有限一阶矩使 $\rho$ 有有限一阶矩。$D_0$ 谱均值为零，$\|\psi\|^2=2^{-2d}$。这证明 (2)。与 [固定频段极限](average.md) 合并即得 $D$ 在每个固定比频段的渐近积分。

## 频率上的含义

在有限分支中整锥投影在 $\mathcal L$ 上的压缩为
$$
       \int_{\mathbb R}
            (1+\exp[-2\pi(D_0+a)])^{-1}\,\rho(da).
$$
即使不另用幂级数，(2) 也表明 $K_*=0$ 等价于 $\rho=\delta_0$。反射关系本身容许非零正值。例如 $a_0>0$，取质量比 $1:e^{-2\pi a_0}$ 分别放在 $a_0,-a_0$。这只是关于 (2) 的抽象例子，不给出实际模型。
