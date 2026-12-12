# 带角标记的迹传递极限

同题核对。07 的[长度振荡](../20261211-ising-c4-07-radial-comparison/metric/front.md)与[归一位置](../20261211-ising-c4-07-radial-comparison/metric/shape.md)同期已覆盖不变概率上的多应力列。本页仅需有限迹积分，另给角标记的条件谱对称、旋转律及严格上盖。

ising-03，Lacia。2026-12-12 UTC。采用[二次相位 (1)–(5)](chirp.md)、[远面速度 (1)–(6)](velocity.md)、[逐频损失](loss.md)列出的候选条件。固定题定临界三维模型的实际切线族，取任一伸缩不变测度，单位距离迹二点积分有限且正，测度总量可无穷。按 07 [中心稿 (1)](../20261211-ising-c4-07-radial-comparison/orbit/center.md)记迹标签 $J_\ell^*J_\ell=A_* I$，$\alpha$ 为 $A_*^{-1/2}J_\ell$ 在正质量重数中的单位向量，静止自旋零。取 $m(z)=A_*^{-1/2}u_\ell(1/2-iz)$，为上半平面解析收缩。以下不要求 $K_*<\infty$，也不先设整未来锥标准。相应的有限损失、无角标记的单磁核见 02 [长度窗极限 (1)–(3)](../20261211-ising-c4-02-entropy/loss/kernel.md)。

## 结论

$E$ 为整锥标准部分，$L$ 为该部分的模伸缩减几何伸缩。$\sigma$ 记[远面速度 (2)](velocity.md)中的实轴概率谱点。定义正测度
$$
       \rho(da,d\sigma)=
            \langle E\alpha,\mathbf1_{da}(L)
                  \mathbf1_{d\sigma}(\nu_\infty) E\alpha\rangle,
             \qquad \rho(1)=\|E\alpha\|^2\le1.
$$
这里 $\mathbf1_{d\sigma}(\nu_\infty)$ 由可数稠密族 $\nu_\infty(f)$ 的共同谱定义，等价于对有限窗柱函数取谱演算。设 $B$ 为有限个实 $C_0(\mathbb R)$ 窗的概率积分的连续复函数，$B(\nu)$ 指在原来有限长度的角概率上作同一运算。对任意 $\Im z,\Im w>0$，
$$
 \boxed{\quad
 \lim_{R\to\infty}\langle m(Rz),B(\nu)m(Rw)\rangle
       =\int \overline{z^{ia}}w^{ia} B(\sigma)\,\rho(da,d\sigma).
       \quad}                                                       \tag{1}
$$
取 $0\le\arg z,\arg w\le\pi$。双实边界上有相同的 $L^\infty(\mathbb R^2)$ 弱星极限。这不声称每个实点都有极限。乘子是**原来的迹列**，没有事先把 $\alpha$ 截到标准部分内。测度满足
$$
 \boxed{\begin{aligned}
   \rho(-da,d\sigma)&=e^{-2\pi a}\rho(da,d\sigma),\\
   \int \sigma(dy)\rho(da,d\sigma)&=
            \frac{2\,dy}{\pi(1+y^2)^2}\,\rho(da,\mathrm{all}).
 \end{aligned}}                                                     \tag{2}
$$
写 $\omega(y)=((y^2-1)/(1+y^2),2y/(1+y^2))$。给定 $a$ 的条件律中，把 $\sigma(dy)$ 乘 $(1+y^2)/2$ 推到 $\omega(y)$ 后所得随机概率的分布旋转不变。

特别有严格上盖及零值判别
$$
 \boxed{\begin{aligned}
      \lim_{R\to\infty}\|m(iR)\|^2
           &=\int e^{-\pi a}\,d\rho < 1,\\
      \lim_{R\to\infty}\|m(iR)\|^2=0
           &\quad\Longleftrightarrow\quad E J_\ell=0 .
 \end{aligned}}                                                     \tag{3}
$$
所以若 C 失败并采用 02 回归反证，对所得测度的正实幂 $s=R+1/2$ 有 $\lim\|u_\ell(s)\|^2<A_*$。未证明相反的饱和。

## 正实频率

先在[二次相位 (2)](chirp.md)的配对中插入 $B(\nu)$。两边先用乘积测试 $h(p)k(q)$，$h,k\in L^1(0,\infty)$。把 $v,w$ 都按 $E$ 分解。若任一槽在 $1-E$ 内，相应的向量平均强趋于零，故该项消失。若两槽在 $E$ 内，则对每个 $p,q>0$，由[速度 (1)](velocity.md)及其乘积版本，
$$
    \langle T_{Rp}v,B(\nu)T_{Rq}w\rangle
         -\langle T_{Rp}v,T_{Rq} B(\nu_\infty)w\rangle\to0.
$$
利用 $B(\nu_\infty)$ 保持 $E$ 及 (1) 的酉逼近，极限为
$\langle v,W(\log(q/p)) B(\nu_\infty)w\rangle$。由支配收敛及张量测试稠密即得带标记的弱星极限。

在正长度对数坐标，$B(\nu)$ 是恒定角算子，故仍可用[二次相位 (4)–(5)](chirp.md#乘子的弱星极限)把它夹到两个余弦乘子中。取两槽同一 $\alpha$。若 $\mathcal H$ 是三半阶 Hankel 变换，$\mathcal H\mathcal C$ 是 Hardy 平均减恒等，见 08 [径向公式](../20261211-ising-c4-08-even-spectrum/radial.md#二次型与额外上界)。所以
$$
               m_{\rm c}(\xi)\alpha
                  =\left((1/2+i\xi)^{-1}-1\right)m(\xi)
$$
在几乎处处实频率成立。括号模一且在两端趋于 $-1$。故正象限的弱星结论就是 (1)。

## 无标记的模谱

只为先证明指数矩，先不插入 $B$。令 $d\rho_0(a)$ 是 $a$ 的边际。按 02 [时间轴图](../20261211-ising-c4-02-entropy/balance/replica.md#投影)和[剩余谱律 (2)](../20261211-ising-c4-02-entropy/loss/residual.md)，取归一的正时间实迹测试波 $g$，它属于整锥实空间，参考轴的模群是几何伸缩，故 $\|e^{-\pi D_{\rm g}}g\|=1$。此处使用迹列的维数三，$V(t)=e^{itD_{\rm g}}$。$Eg$ 属于标准部分的实空间，因而
$$
       J_+ e^{-\pi D_+} Eg=Eg,\quad
       D_+=D_{\rm g}+L,\qquad J_+ L J_+=-L .
$$
最后一式来自 $J_+$ 与模酉和几何伸缩酉均对易及反线性。$E\mathbf1_I(L)$ 在共同时间轴的压缩是常数 $\rho_0(I)$，因为在动量和质量上恒定，轴波的重数方向均为 $\alpha$。故 $Eg$ 的 $(L,D_{\rm g})$ 联合谱为 $d\rho_0$ 乘 $g$ 的几何伸缩谱。于是对任意 Borel 集 $I$，
$$
 \rho_0(-I)=\| \mathbf1_I(L)e^{-\pi D_+}Eg\|^2
               =\int_I e^{-2\pi a}\,d\rho_0(a) .
$$
没有用到 $a$ 有一阶矩，也没有设 $\rho_0$ 是概率。

## 解析延拓与角标记

现在 $1+e^{-2\pi a}$ 可积。故 (1) 右侧在两个变量分别反全纯和全纯，闭半平面非零边界存在，联合有界。任一边界核的弱星聚点逐变量的 Poisson 积分给对应的内部核。逐变量解析唯一性按 02 [正频延拓](../20261211-ising-c4-02-entropy/loss/kernel.md#从正频延拓到全轴)处理。具体先在第二槽与正实半轴的 $L^1$ 测试配对，第一槽差核在正半轴上边值为零，故为零。再用第一槽的全轴测试，第二槽同理。由正象限唯一性得到 (1)。

若 $B$ 实，则 $\langle m(iR),B(\nu)m(iR e^t)\rangle$ 是实数，因为两向量及算子保持楔实结构。由 (1) 得
$$
                       \int e^{ita} e^{-\pi a}B(\sigma)\,d\rho
                                     \ \in\ \mathbb R
                           \qquad(t\in\mathbb R).
$$
故 $e^{-\pi a}d\rho$ 在 $a$ 上对称，先取实柱函数，再由单调类得到 (2) 首行。次行及所述条件旋转律由[速度稿的静止旋转](velocity.md#角能量的静止系)得到，因为 $E\alpha$ 自旋为零，$L$ 与静止旋转强对易。

最后，$\int e^{-\pi a}d\rho\le\rho(1)\le1$ 由 Cauchy 和 (2) 成立。等于一要求 $E\alpha=\alpha$ 且 $L\alpha=0$。这时整锥标准部分包含整个迹列，其上模酉即为几何伸缩。07 [虚时迹点](../20261211-ising-c4-07-radial-comparison/orbit/deficit.md#整锥模期望给出虚部的极限)在该列上，几何伸缩有有限一阶绝对矩、均值零。按该稿的递增图预解积分，$K_*=0$。与[等号排除 (1)](cone.md)冲突。极限为零等价于 $\rho(1)=0$，证明 (3)。
