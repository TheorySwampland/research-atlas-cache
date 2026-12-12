# 逐频率的标准质量下盖

Lacia，ising-c4-07。承接[有符号质量 (3)–(9)](reverse.md)，这次只假设 $0<\int B\,d\pi<\infty$，允许 $K_*=\infty$ 及 $\pi$ 总量无限。$v$ 是归一为一的单迹质量标签。$E$ 是未来锥的标准投影，$L=D_+-D_{\rm g}$ 定义在标准部分。记
$$
      \rho(I)=\|\mathbf1_I(L)Ev\|^2,\qquad
      e=\rho(\mathbb R)=\|Ev\|^2,\qquad
      D(\xi)=1-\|m(\xi+i)\|^2 .
$$
其中 $m$ 是归一迹列的长度乘子。以前的[单窗 (10)](window.md#一个常用的加强)只对弱星平均和概率给出估计。现在有
$$
 \boxed{\quad
   \liminf_{|\xi|\to\infty}\|m(\xi+i)\|^2\ge e,\qquad
           \limsup_{|\xi|\to\infty}D(\xi)\le1-e .
     \quad}                                                        \tag{1}
$$
因此单迹波完全标准已足以得到 $D(\xi)\to0$，无须假设剩余谱的一阶矩有限。更一般地，对每个固定的 $y>0$，第一式可把 $i$ 换成 $iy$，在 $y$ 的任一正紧段上一致。

## 只在标准部分作有号变换

按 [conecenter 输运 (3)–(4)](../conecenter/transport.md#中心与标准部分)，即使中心总量无穷，仍有 $C_+e^{-\pi_{\rm c} L}Ev=-Ev$，并有 $C_Wv=v$。这里 $\pi_{\rm c}$ 是圆周率。所需实锥图先取有限中心支撑，几何伸缩及 Poincaré 作用使用[02 无穷直积分](../../20261211-ising-c4-02-entropy/balance/cone.md#无穷质量的直积分)。[有符号质量 (3)](reverse.md#从长度向质量再回到长度)只在最后取 $E$。此前使用的楔实空间、截锥酉和长度定位均为可分解对象，实向量先以中心有限窗逼近即可。此后在 $E$ 上用真实整锥模伸缩取出 $M^{iL}$。使用的共轭与酉均在实空间的标准部分定义，不用恒一真空截面。这就允许该页 (3)–(6) 不变，而 (7) 的右端改为
$$
       h(\zeta)\big(a(\zeta-L)+b(\zeta-L)e^{-\pi_{\rm c} L}\big)Ev.
       \tag{2}
$$
等式先在有界 $L$ 谱窗内取。$h$ 在上半平面较高处可能有孤立极点，两边按亚纯唯一性相等，真极点由左边的有界性排除。这里大实部时不碰这些点。$K_*<\infty$ 时便有 $e=1$，同一改动也将[该页 (1)–(2)](reverse.md#结论)延至此处的不变正测度。

## 固定谱带

证明 $\xi\to+\infty$ 的结论。固定 $I=[-R,R]$，按 Stirling 公式，$\lambda\in I$ 及 $y$ 在正紧段时一致有
$$
    |h(\xi+iy)|=(1+o(1))\xi^{-y},\qquad
    |a(\xi+iy-\lambda)|=(1+o(1))\xi^y/\sqrt2 ,
$$
而 $b$ 项指数小。因此
$$
     \|\mathbf1_I(L)W(\xi+iy)m(\xi+iy)\|^2
                               =\rho(I)/2+o_R(1).                    \tag{3}
$$
对任意 $I$ 内单位向量 $\eta$，在[边界行 (6)](reverse.md#两种-mellin-公式)作高 $y$ 的 Poisson 平均，两平方项之和为 $1/2$。交叉项在 $|t|>2R+1$ 至多 $C e^{-\pi_{\rm c}(|t|-R)}$，在剩下紧段上一致有界。故
$$
      \|\mathbf1_I(L) W(\xi+iy)\|^2
                          \le 1/2+O_R(\xi^{-2}).
$$
对标量测试先用 Poisson 再取上确界即可。与 (3) 合并送 $R\to\infty$ 即得下盖。负实部可用长度变换的实结构，或用 $\int e^{-2\pi_{\rm c}\lambda}d\rho=e$ 直接交换 $a,b$ 两项。

也允许高度 $y=y_\xi>0$ 且 $y_\xi=o(\xi)$。不用前面的固定高度 Stirling，直接约掉两个 Gamma 因子。令 $s=1/2+i\zeta$，则
$$
    h(\zeta)=\sqrt{\pi_{\rm c}/2}\,
           {s\over(1-s)\sin(\pi_{\rm c}s/2)\,\Gamma(1-s)} .
$$
在 (2) 的 $a$ 项中余下的 Gamma 比为 $\Gamma(1-s+i\lambda)/\Gamma(1-s)$，其模在固定 $I$ 上为 $(1+o_R(1))e^{\pi_{\rm c}\lambda/2}$，因 $\arg(1-s)\to-\pi_{\rm c}/2$。该指数与 $a$ 的显式指数消掉。交叉项平均仍为 $o_R(1)$。因此上式的高度推广可以使用，包含任意趋零的正高度。
