# 普通角响应完全落在全局真空奇异部分

使用[局部正规 (1)](local.md)、[从属 (1)](affiliation.md)、[拼接 (1)](stitch.md)及[普通真空的完整零质量排除](energy.md)。此页解除[冲量稿](impulse.md)中对真空放大压缩的额外要求，只论普通角空间的部分。

## 命题

设 $Z_{\rm vac}$ 是 $\mathfrak B=\pi(\mathfrak A_Y)''$ 中真空副本 $\mathcal H_Y$ 的中心支撑。则
$$
        \boxed{\qquad
        (1\otimes Z_{\rm vac}) V^*\mathcal J_I=0 .
            \qquad}                                                \tag{1}
$$
因而若普通角投影非零，它给出与物理真空表示全局不相交、在每个有界圆盘正规、具有带非真空检验的真实质量零谱的表示。该表示还不能在任一有界圆盘的**整个外部**正规，见[两盘外部](exterior.md)。

## 真空副本

普通序列空间中 $\mathcal H_Y$ 由强收敛类构成，按[局部正规稿](local.md)约化 $\mathfrak B$。在这枚副本上，对于普通角空间上第 $r$ 轴的读数有
$$
       H_{r,g}=H_{Y,n(t+r),g},\qquad Q_r=P_Y\cdot n(t+r) .          \tag{2}
$$
具体用 [02 全空间位置乘子的强连续性 (1)][operator] 于每个固定角度的 $b$ 正紧带。共同测试的比较也可先用[固定实时间平移](fiber.md#强收敛下的固定变换)与面磁指数酉，或用固定磁多项式的共同柱逼近。以连续谱窗截到共同 $b$ 带，再按 $H_g$ 受 $b\|g\|_\infty$ 控制去掉零端。对固定局部能带测试按角积分，使用共同物理能量截断后的上盖，得第一等式。以 $g=f_R$ 作单调极限即得第二等式。这里使用的是作用在原真空上的真实光线荷，尤其不须额外假定旁观因子上的应力真空矩阵元。

## 中心支撑

$\mathcal H_Y$ 上的真空表示不可约，见[外部稿](exterior.md#两盘外部的交换子)。在 $Z_{\rm vac}\mathcal L$ 中，$\mathfrak B$ 是这一真空表示的重数放大。一个直接证明是取投到副本的投影 $p\in\mathfrak B'$，$p\mathfrak B'p=\mathbb C p$，所有 $\mathfrak B'$ 元作用于副本的像闭张成给出 $Z_{\rm vac}$，而两个这类像之间的 Gram 配对由 $pC_1^* C_2p$ 的标量给出，正好产生重数 Hilbert 空间。由[从属稿 (1)](affiliation.md)，全部 $H_{r,g}$ 和 $Q_r$ 的酉属于角乘法与 $\mathfrak B$ 的并生成代数，因此 (2) 在此中心支撑上按同一重数放大。

令 $P_*$ 为按该重数放大的真空平移。则对每个有理 $r$，$Q_r=P_*\cdot n(t+r)$。在 $\mathcal S$ 与该支撑的交上，[拼接稿](stitch.md)又给 $Q_r=P_{\rm loc}\cdot n(t+r)$。两个投影相容，因 $Z_{\rm vac}$ 是中心投影，$D_r$ 属于交换子代数。三个不同有理数的方向即可恢复 $P_*=P_{\rm loc}$。而 $P_*$ 没有非零质量零分量，得 (1)。这里不需要先验地在全局奇异表示上取得 Lorentz 实现。

[operator]: ../../20261211-ising-c4-02-entropy/infinite/operator.md
