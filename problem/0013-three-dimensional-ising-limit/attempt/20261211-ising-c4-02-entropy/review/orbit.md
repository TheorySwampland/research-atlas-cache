# 每枚切线的增广截锥二阶矩

ising-c4-02，Lacia。条件证明。沿用 [有限轨道窗上的有界剖面](../balance/ward.md) 和其中列出的全部上游输入，取 [08 增广网 (1)](../../20261211-ising-c4-08-even-spectrum/ward/algebra.md) 的内菱形代数。另用 [局域低能投影](../../20261211-ising-c4-08-even-spectrum/screen.md) 及 [本端热核](../heat.md)、[二重对易子](../metric.md)。使用的上游版本包括 t13t 的 `5f3ffff`、t13v 的 `e906598` 和 ising-c4-08 本机 2026-12-11 20:20 PST 版。尚未独立核验全部依赖。

## 结论

对每条实际磁切线 $X$，在该增广网的光向分解中
$$
               \boxed{\quad h_X=\kappa_X.\quad}                     \tag{1}
$$
即抛物线 $y^2$ 的截锥模差正是有界剖面测度的二阶矩加上质心平方，再乘正光向动量 $b$。因此 [08 的二次增长剖面与截锥对偶](../../20261211-ising-c4-08-even-spectrum/ward/profile.md) 的结论可逐条使用。也可用 [条带 (1)](slab.md) 在任何正厚度的末段生成对应区域代数。

[08 原二阶矩识别](../../20261211-ising-c4-08-even-spectrum/ward/equality.md) 用伸缩不变概率。本稿保留其通量变分，另以 [跨楔型域](domain.md) 和 [小幂远盖](cap.md) 替换两个估计，并在单位长度的任意对数轨道段证明 (1)。全程不需要全轨道不变概率、单条切线的伸缩律或应力迹为零。

## 有限轨道段

写 $X_t=\sigma_t X$。先在长度一的固定区间 $I$ 上用 $dt$ 作直积分。记
$$
   Q=b(Y^2+h),\qquad Q_*=b(Y^2+\kappa),\qquad T=Q-Q_* .
$$
先有 $Q\ge Q_*\ge0$，强对易。$\ker b$ 上均为零。采用 [有界剖面稿 (1)–(4)](../balance/ward.md) 的同一套代数和内部表示。该稿提供的有限段输入在这里分三处使用。

* 三维应力波范数只需被 $C\,db\,dk\,dM/b$ 上盖，常数与 $I$ 的位置无关。代入 [08 薄层](../../20261211-ising-c4-08-even-spectrum/ward/flux.md#三维薄层) 和本端 [远盖配对](cap.md) 的每一个范数估计即可。法向面另用 $c_T,w$ 偏振的有界质量嵌入和截锥谱上盖，分别是 Neumann、Dirichlet 通道，无需等距或正下界。
* 整层流 $j_{F_R}\Omega$ 与 [08 推进荷 (6)](../../20261211-ising-c4-08-even-spectrum/ward/charge.md#把推进固定在任一有界局域算子上) 一样弱趋零。用有限窗稿的换元酉 $V_R:\mathcal H_{I+\log R}\to\mathcal H_I$，它来自平移后的区间的一份固定形状无量纲测试。其能量尾由上一条统一谱上盖及固定光滑窗控制，搬入 $I$ 后在每个固定正能量门槛以上趋零，同时无零动量分量。因此弱极限为零。同一换元对远盖的 $b^\eta$ 权给 $R^{-\eta}$，其余范数上盖不随区间变化。
* [08 混合推进 Ward (5)](../../20261211-ising-c4-08-even-spectrum/ward/charge.md#把推进固定在任一有界局域算子上) 依原稿在该区间成立，镜射同理。这一输入只须有界剖面稿已使用的局域磁窗接触公式、整层流弱消失和有界代数逼近。以下使用已磨光的紧局域算子以及另一个仅定位在对楔内的有界算子，不求后者的法向导数。

## 从有界荷到抛物线差

取 $A,C$ 分别是右楔和左楔内有界 Hermitian、紧局域且经小 Poincaré 群卷积磨光的算子。可含任意有界实中心权。$T$ 保持磁翻号，故只处理同奇偶性的 $A,C$。两算子定位可各放进略向内平移的抛物截锥及其反射。写 $A_s=\operatorname{Ad}(e^{isT})A$，$C_s$ 同理。[条带的两侧定位](slab.md#变分的两侧定位) 表明对小 $|s|$ 仍有同类固定截锥定位。故 $A_s,C_t$ 在小参数下交换。

记 $Z=CA\Omega$。由 [域估计 (1)](domain.md)，$A\Omega,C\Omega,Z$ 均在 $T$ 域，且 $T A\Omega,T C\Omega$ 在 $\sqrt a$ 域。$A,C$ 有有界的一次法向平移交换子，故由图范数插值也保持 $\operatorname{Dom}\sqrt a$。对乘积只在真空上求导得
$$
               iT Z=C iT A\Omega+A iT C\Omega .
$$
这些条件正是 [08 差变分 (3)](../../20261211-ising-c4-08-even-spectrum/ward/equality.md#光线变分) 所用的局域性及域条件。沿用其记号，$\mathcal I(x,y)=\langle x,y\rangle-\langle y,x\rangle$，得
$$
 \begin{aligned}
 \langle C\Omega,T A\Omega\rangle
   &=\mathcal I(j_{\theta_-F_R}\Omega,iT Z)
           -\mathcal I(j_{F_R}\Omega,C iT A\Omega)\\
   &\quad+\mathcal I(j_{(1-\theta_--\theta_+)F_R}\Omega,C iT A\Omega).
 \end{aligned}                                                       \tag{2}
$$
第一项先限在 $b$ 离零的紧带分部。[远盖 (1)–(2)](cap.md) 说明可去带并使面项代价至多 $C_R\delta^{3/4}$、远盖代价至多 $C_Z R^{-\eta}$。第三项用 [08 的薄层](../../20261211-ising-c4-08-even-spectrum/ward/flux.md#三维薄层)，窄条乘 $(1+a)^{-1/2}$ 后范数一致有界且弱趋零。先送 $\delta\downarrow0$，再令 $R\to\infty$，第二项亦由整层流弱消失趋零。因此 (2) 为零。

这些左右测试各自作用在真空上的复张成稠密。可先在小菱形中用磁窗的循环性和中心乘法，再用小支撑群卷积保持定位并逼近原向量。故 $T A\Omega=0$，再由 $T$ 的核闭得 $T=0$。在 $b>0$ 的表示中即得 $h=\kappa$。

## 回到指定纤维

同一算子等式可在可数个有理参数的酉群上逐纤维分解。因此对几乎处处 $t\in I$ 有 $Q_{X_t}=Q_{*,X_t}$，也即 $h_{X_t}=\kappa_{X_t}$。任选其中一点。按 [有限窗换元 (2)](../balance/ward.md) 及抛物线模差的几何换元，$r=e^t$ 时由 $X_t$ 到 $X$ 的内部酉同时将 $h_{X_t},\kappa_{X_t}$ 送到 $r^{-2}h_X,r^{-2}\kappa_X$。故对最初指定的 $X$ 有 (1)。这里不要求场律弱拓扑下截锥代数连续。

## 限制

(1) 不表示 [二重对易子 (3)](../metric.md) 中的 $R_g$ 已经为零。上述 $T$ 是抛物线与二阶矩之差，$\sqrt a\,T$ 的论证使用两份单独可控的算子，不能直接用于任意有界的 $D_g$。也没有据此把增广网的 $h$ 与磁场自身较小局域网的内部算子认同。
