# 单轴抛物线紧性在 Lorentz 连续部分传至全部方向

ising-07，Lacia。固定一枚实际切线的能量紧列。所引输入为本端[固定抛物线 (1)–(7)](parabola.md)、[角频尾 (1)–(4)](../massless/angle.md)、[普通角从属](../massless/affiliation.md)的两端图逼近，和原网[二阶矩](../../20261211-ising-c4-02-entropy/review/orbit.md)、[基本几何生成元](../../20261211-ising-c4-08-even-spectrum/parabola.md)。以下保留各稿候选前提，无需在当前切线上假设尺度律。变动切线若经过同一固定群元和磨光列的协变识别，可用相同证明。

## 陈述

以 $\mathcal L_{\rm c}$ 表[固定抛物线稿 (6)](parabola.md)中对原列 Lorentz 群具有超滤一致连续模的闭空间。记 $\mathfrak A$ 为局域列全局代数 $\mathfrak B$ 在此空间的限制。它是 von Neumann 代数，Lorentz 群的限制为强连续酉表示 $U$，并按几何作用正规化 $\mathfrak A$。取一枚向量 $\xi$ 满足

* $\xi\in\mathcal L_{\rm c}$，即在原列上有上述 Lorentz 一致连续模。
* 某一光轴 $n$ 上 $P_n\xi=\xi$，$P_n$ 是[固定抛物线稿](parabola.md)中的 $Q_n=b(Y^2+\Lambda^2)$ 谱紧投影。

令 $\mathcal S=\overline{\mathfrak A\xi}$。则
$$
 \boxed{\begin{aligned}
    &\mathcal S\text{ 约化物理平移及连通 Lorentz 群},\\
    &\tau_x|_{\mathcal S},\ U(g)|_{\mathcal S}
                                     \ \in\ \mathfrak A|_{\mathcal S},\\
    &\mathcal S\subset\bigcap_{m} P_m\mathcal L .
 \end{aligned}}                                                     \tag{1}
$$
$m$ 遍历全部未来光轴。不要求极限轨道解析，结论用于整个循环空间。若 $\xi$ 对原真空副本弱零，则按[固定抛物线 (2)](parabola.md)，$\mathcal S$ 必在全局真空表示的奇异部分。以下未排除该部分存在。

## 连续部分上的定点从属

固定轴为 $n_\theta=(1,\cos\theta,\sin\theta)/\sqrt2$，横轴按保向选取。把每条原网上的固定实剖面荷传给序列，记为 $H'_{\theta,g}$。对任一实 $g\in C_0(\mathbb R)$，
$$
       \boxed{\quad \mathcal L_{\rm c}\text{ 约化 }H'_{\theta,g},
                  \qquad H'_{\theta,g}|_{\mathcal L_{\rm c}}
                              \text{ 从属于 }\mathfrak A .
             \quad}                                                \tag{2}
$$
关键是原列的连续模，不能在角积分后直接取单角值。

先取 $\widehat g$ 光滑紧支离零，作[角频尾稿](../massless/angle.md)的实法向磨光，暂在一段短角片内令角截断恒一，记未加角截断的算子为 $A_{j,\theta}$。取 $\eta=[\eta_j]\in\mathcal L_{\rm c}$，代表在共同物理紧带内。由于角频稿 (1) 的正阶 Sobolev 上盖，任取 $0<\gamma<1/4$，小角差 $h$ 在片内满足
$$
      \int_{-r}^{r}\|(A_{j,\theta+h}-A_{j,\theta})\eta_j\|^2d\theta
                         \le C |h|^{2\gamma}
$$
对充分小 $r>0$ 成立，常数无需随 $r$ 变化。原点方向可任取。由旋转协变，被积范数等于
$\|(A_{j,h}-A_{j,0})U_j(-\theta)\eta_j\|$，这里 $U_j(-\theta)$ 是空间转动。两算子对共同能带有统一上盖。因此
$$
   \sup_{|h|\le d}\|(A_{j,h}-A_{j,0})\eta_j\|
       \le C d^\gamma r^{-1/2}
                 +C\sup_{|\theta|\le r}\|(U_j(\theta)-1)\eta_j\| .
$$
先取超滤极限，再送 $d$、$r$ 先后到零，得到角坐标中的点值一致连续模。

解除法向磨光时取实 Schwartz 核的 Fourier 截断在越来越大的区间上恒一。对 $H_{\theta,g}\eta_j$，法向半阶图由有界剖面二次型一致上盖。例如展开两次交换子得
$$
       \|\sqrt{a_\theta} H_{\theta,g}\eta_j\|^2
       =\Re\langle a_\theta\eta_j,H_{\theta,g}^2\eta_j\rangle
          +\tfrac12\langle\eta_j,H_{\theta,(g')^2}\eta_j\rangle .
$$
所以去磨光对所有这些输入及角度一致。最后按剖面一致范数放宽到 $C_0$。任一接近恒等元的 Lorentz 变换把 $n_0$ 送至 $c n_h$，横矢只另加沿该光线的分量。因完整光线荷不读沿线位移，所得剖面荷为 $c H_{h,g}$。用 $c\to1,h\to0$、输入连续模及上面的点值模，得到 $H'_{0,g}\eta$ 仍有原列 Lorentz 一致连续模。

在 $\mathcal L_{\rm c}$ 上物理平移的谱投影作用良好。可先用紧支连续谱函数，由共轭动量换元和能量紧性得保持性，再取强闭包。因此在 $b$ 有限带上作物理能量截断逼近，$H'_{0,g}$ 有界并保持该带及 $\mathcal L_{\rm c}$，自伴给约化，最后穷尽 $b$ 带。对共同能带的有限多枚这样的输入，原轴作用可以同时在像向量范数下以固定光滑角平均和法向磨光逼近，正由上面的连续模。按[普通角从属稿的两端图逼近](../massless/affiliation.md#两端图逼近)，每个固定平均以有界自伴局域列逼近。有限能带的并仍是限制后自伴作用的核。对任一 $\mathfrak A'$ 的酉在该核上换槽，得 (2)。

## 一根零旋转先在给定循环空间内实现

记 $G_n=bY$ 为固定 $n$ 的零旋转生成元，用 $u_n(t)$ 表相应几何群元。选实光滑 $0\le f\le1$ 紧支，在零附近为一，置 $f_L(y)=f(y/L)$。在每张原网的共同谱上有
$$
 \begin{aligned}
      0&\le b-H_{n,f_L}\le C Q_n/L^2,\\
        |G_n-H_{n,y f_L}|&\le C Q_n/L .
 \end{aligned}                                                       \tag{3}
$$
由二阶矩和质心为零直接得到。对锐 $Q_n$ 带先取 (3)，余部在比较酉时只付两倍范数，再放宽带。因此对所有 $\eta\in\mathcal L_{\rm c}\cap P_n\mathcal L$，
$$
 \begin{aligned}
          e^{it b}\eta&=\lim_L e^{itH'_{n,f_L}}\eta ,\\
        U(u_n(t))\eta&=\lim_L e^{itH'_{n,y f_L}}\eta .
 \end{aligned}                                                       \tag{4}
$$
物理 $U(u_n(t))$ 是逐项群元搬运。对固定 $L$，有界剖面函数演算可先在 $b$ 有界带传给序列，再解截。由[固定抛物线稿 (1)](parabola.md)，$\mathcal S\subset P_n\mathcal L$。所以 (4) 两式在整个 $\mathcal S$ 成立。右侧均由 $\mathfrak A$ 的酉给出，故两份左端作用及其逆保持 $\mathcal S$。

令 $Z$ 为 $\xi$ 在 $\mathfrak A$ 内的最小中心支撑，即投影到 $\overline{\mathfrak A'\mathfrak A\xi}$。第二行的右侧酉与伴随在 $Z\mathcal L_{\rm c}$ 上均强收敛，因它们在 $\mathcal S$ 强收敛且可移过任意 $\mathfrak A'$ 元。记极限为 $V_n(t)\in Z\mathfrak A$。在 $\mathcal S$ 上它与 $U(u_n(t))$ 相同，在 $Z\mathcal L_{\rm c}$ 上是强连续酉群。$U(u_n(t))$ 保持 $\mathcal S$ 并正规化 $\mathfrak A$，因而也约化 $Z$。对任一 $A\in\mathfrak A$，$V_n(t)$ 与 $U(u_n(t))$ 的共轭在 $\mathcal S$ 上相同。因 $Z\mathfrak A$ 在 $\mathcal S$ 上的限制忠实，它们在 $Z\mathcal L_{\rm c}$ 上给出同一共轭。

## 中心支撑的不变性

令 $\alpha_g=\operatorname{Ad}U(g)$。将证所有连通 Lorentz 群元都满足
$$
         \alpha_g(E)=E
             \qquad(E\le Z\text{ 为 }\mathfrak A\text{ 的中心投影}).
                                                                    \tag{5}
$$
取 $\mathrm{SL}_2(\mathbb R)$ 的标架，使 $n$ 轴零旋转群为上三角 $u(t)$，另取下三角 $l(t)$ 和对角 $d(\lambda)=\operatorname{diag}(\lambda,\lambda^{-1})$，$\lambda>0$。由上一节，$\alpha_{u(t)}$ 在 $Z\mathfrak A$ 上是内自同构，故已经得到上三角的 (5)。

令 $g_\epsilon=u(a_\epsilon)l(\epsilon)u(b_\epsilon)$，取下一节 (6) 的参数，则 $g_\epsilon\to d(\lambda)$。因为 $\alpha_{u(b_\epsilon)}(E)=E$ 且 $\alpha_{u(a_\epsilon)}$ 固定 $Z$ 中每个中心投影，有
$$
      Z\alpha_{g_\epsilon}(E)
          =\alpha_{u(a_\epsilon)}\big(Z\alpha_{l(\epsilon)}(E)\big)
          =Z\alpha_{l(\epsilon)}(E) .
$$
这一步仅用 $Z\alpha_{l(\epsilon)}(E)$ 是 $Z$ 内的中心投影，未假设 $l(\epsilon)$ 保持 $Z$。由强连续性送 $\epsilon\to0$，得 $Z\alpha_{d(\lambda)}(E)=E$。对 $\lambda^{-1}$ 同理，故对角群也给 (5)。再令 $s$ 固定，用
$$
      Z\alpha_{l(\lambda^{-2}s)}(E)
          =\alpha_{d(\lambda)}\big(Z\alpha_{l(s)}(E)\big)
          =Z\alpha_{l(s)}(E).
$$
送 $\lambda\to\infty$ 得 $E\le \alpha_{l(s)}(E)$，取逆元得相等。两根三角群生成全群，证明 (5)。特别 $Z$ 保持。不需对中心作直积分或对 $\xi$ 要求角频支撑。

## 两根零旋转的交换子部分

在 $Z\mathcal L_{\rm c}$ 上对每个与 $u_n(t)$ 共轭的零旋转 $h=g u_n(t)g^{-1}$，用 (5) 定义
$$
       V(h)=U(g)V_n(t)U(g)^*,\qquad W(h)=V(h)^* U(h) .
$$
$V(h)\in Z\mathfrak A$，$W(h)$ 在其交换子代数中。这个定义与共轭选法相容。确实把 (4) 右侧第二行的原网酉按 $g$ 共轭，得到对应新轴的一阶矩酉，光轴常数倍按正比例缩放参数，横轴的沿线加项不改变剖面。更明确地，采用归一化的未来代表轴和定向横轴，$G_m=b_mY_m$ 给未来幂零方向的一参数化。每个非恒等零旋转有唯一不变光线，按该轴写出有符号参数即唯一。沿一根轴的 $V,W$ 都为强连续一参数群，且对任一群元 $k$ 有
$$
     U(k)W(h)U(k)^*=W(khk^{-1}).
$$
当 $k$ 本身为零旋转，左端也等于 $W(k)W(h)W(k)^*$，因为 $V(k)$ 与所有这些交换子部分对易。若 $k$ 是有限个零旋转的乘积，可按次序用对应的 $W$ 乘积完成同一共轭。并未假设 $W$ 已是全群表示。

具体写
$$
       u(t)=\begin{pmatrix}1&t\\0&1\end{pmatrix},\qquad
       l(s)=\begin{pmatrix}1&0\\s&1\end{pmatrix}.
$$
选 $u$ 为原轴。由 (4)，$W(u(t))\xi=\xi$ 对任意 $t$ 成立。对任一 $\lambda>0$ 及 $\epsilon\ne0$，有精确乘积
$$
    u((\lambda-1)/\epsilon)\, l(\epsilon)\,
          u((\lambda^{-1}-1)/\epsilon)
                 =\begin{pmatrix}\lambda&0\\\epsilon&\lambda^{-1}\end{pmatrix}.
                                                                    \tag{6}
$$
相应三项的 $W$ 乘积作用于 $\xi$ 与 $\xi$ 之差范数恰为
$\|(W(l(\epsilon))-1)\xi\|\to0$。以该乘积共轭 $W(l(s))$，右侧矩阵将 $l(s)$ 送到 $l(\lambda^{-2}s)$，对每个 $\epsilon$ 均成立。因此
$$
        \langle\xi,W(l(s))\xi\rangle
                         =\langle\xi,W(l(\lambda^{-2}s))\xi\rangle .
$$
送 $\lambda\to\infty$ 得 $W(l(s))\xi=\xi$。两根 $W$ 都在交换子中，故逐个固定 $\mathcal S$。于是 $U(u(t)),U(l(s))$ 在 $\mathcal S$ 上均由 $\mathfrak A$ 的酉给出，并保持 $\mathcal S$。两子群生成连通 Lorentz 群，得 (1) 的 Lorentz 部分。

最后将 (4) 第一行在 $\mathcal S$ 上作几何共轭，全部零轴平移均属于 $\mathfrak A|_{\mathcal S}$，它们生成物理平移。逐项共轭 $P_n$ 给相应的 $P_m$，因切口 $y^2$ 不受横轴沿线加项影响，光向的正常数倍只把 $Q$ 乘同一常数。由 $\mathcal S$ 的群不变性得全部方向谱紧。证毕。

对每个 $m$ 记 $\mathcal T_m=P_m\mathcal L\cap\mathcal L_{\rm c}$。对 $\xi$ 任取并交换两根轴，(1) 直接给
$$
              \boxed{\quad
                    \mathcal T_m=\mathcal T_n=:\mathcal T
                                      \quad(\text{所有 }m,n).
                         \quad}                                     \tag{7}
$$
这些是两个闭空间的交，不要求 $P_n$ 保持 $\mathcal L_{\rm c}$。公共空间约化 $\mathfrak A$ 与物理 Poincaré 群。在 $\mathcal T$ 上，每根轴的物理零旋转及光向平移都由 (4) 强极限给出，故全 Poincaré 群属于 $\mathfrak A|_{\mathcal T}$。尤其 $\mathfrak A|_{\mathcal T}$ 的每个闭约化子空间也约化全 Poincaré 群。

**条件边界。** (1) 是循环表示内部的群实现。它并未把 $\mathcal S$ 与真空表示同构，亦未断言传给序列后的原始 $Q_n$ 等于先取紧剖面荷再求二阶矩所得的算子。后者可能遗漏逃到无穷远的二阶矩。
