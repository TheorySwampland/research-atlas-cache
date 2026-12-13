# 可无穷平均上的两条严格宽带

Lacia。采用[复热时 (3)–(6)](heat.md)、[逐条联合域 (1)–(4)](width.md)、02 [迹对 (1)–(5)][trace]、03 [带边 (3)–(6)][border]及上游候选。用同一份[回归测度 (2)](weight.md)，满足 $\int b^{\theta/2}dm<\infty$，$0<\theta<1$，不要求 $\int dm<\infty$。记
$$
      \overline g(t)=\int g_X(1,e^t)\,dm(X),\qquad
      \overline h(t)=\int h_X(1,e^t)\,dm(X),
$$
两函数只在实轴先定义。$g_X,h_X$ 分别是 $pq$ 乘迹表和迹剪切交叉表。

有共同 $\epsilon>0$ 使
$$
 \boxed{\quad
      \int e^{\epsilon|\xi|}\,d\sigma(\xi)<\infty,\qquad
      |\partial_\xi^n\widehat{\overline h}(\xi)|
          \le C_n e^{-(\pi/2+\epsilon)|\xi|},\qquad n\ge0 .
 \quad}                                                            \tag{1}
$$
$\sigma$ 是 02 迹对稿 (1) 的有限偶正测度。特别 $\overline g,\overline h$ 在半宽 $\pi/2+\epsilon$ 的开带上全纯。由 [mixed (4)](mixed.md) 取 $D_1$，以 $|x|D_1(dx)$ 在 $\log|x|$ 轴上的推前看，其密度也能延拓到这份开带。这些推论容许再减小 $\epsilon$。

## 迹对的中点

按 02 记 $w(z)=(1+\tanh z)/2$。在复热时稿 (3) 取两枚 $B_\ell=-\Theta$，$d_1=d_2=1/8$，$y=y'=0$，两者的纵距分别为 $\sigma_1=2w(z),\sigma_2=2(1-w(z))$。实 $z$ 时
$2(\sigma_1+\sigma_2)(d_1+d_2)=1$，切口在零。由该稿 (4)–(5)（固定正的 $d_1,d_2$ 同证），被 $a_R$ 除后的通量在 $z=0$ 的共同小复盘内全纯收敛，极限一致有界。按 02 [两点 (1)][point]，在小实段上极限恰为
$$
                      2 A_X^\Theta(1,w(z)).
$$
故 $A_X^\Theta(1,w(z))$ 在小复盘上有同一上盖。要在 $m$ 上积分，先在小实段用 02 迹对稿 (4) 的估计。具体令
$P(X)=\sum_{n\in\mathbb Z}e^{-\delta|n|}\sqrt{b(\sigma_n X)}$，$\delta>0$ 足够小。按 02 [逐带上盖 (3)–(4)][weight]，$P$ 有界且 $\int P^\theta dm<\infty$，该稿中的 $\sigma_n$ 表伸缩流。由 $\rho_0([L,2L])\le C L\max(L,L^{-1})^{2\delta} P^2$，迹对稿的 $b_*$ 至多 $CP$。以高阶消矩近似点值，实段上 $|A_X^\Theta|\le C_\gamma P^\gamma$，任给 $\theta<\gamma<1$。从实直径再用一次两常数，缩盘到坏边调和测度至多 $1-\theta/\gamma$，则
$$
           |A_X^\Theta(1,w(z))|\le C P(X)^\theta
                 \qquad(|z|\le r_0) .                              \tag{2}
$$
在 $P=0$ 的纤维用唯一性。故
$\varphi(z)=(\cosh z)^{-1}\int A_X^\Theta(1,w(z))dm$ 在原点解析。由 02 迹对稿，实轴上 $\varphi$ 为 $\sigma$ 的 Fourier 变换且该正测度有所有矩，故
$$
             \int \xi^{2j}d\sigma\le C (2j)!\,r_0^{-2j}.
$$
求和 $\cosh(\epsilon\xi)$ 的级数给 (1) 首式。按
$\overline g(t)=(\pi^2/3)\int e^{it\xi}d\sigma(\xi)/\cosh(\pi\xi/2)$ 得带宽。也可直接以切线直积分中的向量证明共轭对角的可积性。实 $t$ 的迹表 Gram 向量与这份 Fourier 表示的指数向量等距。后者在半宽 $\pi/4+\epsilon/2$ 内全纯，故可等距传回。限制到任一有限中心测度的集合，按逐条联合域和一致上盖，物理共轭对角的 Gram 向量也在稍小的该带中全纯，两者由实轴唯一性相同。这里可用各纤维核的有理实参数列作可测 Gram 实现，复向量从实列差商及 Taylor 展开恢复。按有限集合穷尽即得整份对角在 $m$ 上可积，不需要先对 $R$ 统一做中心截断。

## 混合项的两道上盖

记
$$
 I_X(r,\xi)=\iint_{\mathbb R^2}
      e^{-u^2-(v-r)^2}e^{i\xi(u-v)}
             h_X(e^u,e^v)\,du\,dv .
$$
两高斯均可乘固定多项式，变量分别取 $u,v-r$。由 03 带边稿 (4)，只移第一变量，得
$$
       |I_X(r,\xi)|
           \le C(1+|\xi|)^N e^{-\pi|\xi|/2-c|r|}P(X).
$$
这里 $P$ 用同一足够小的 $\delta$。另在逐条联合域中把两变量往相反方向各移 $\pi/4+\omega/3$，符号按 $\xi$ 取，得
$$
       |I_X(r,\xi)|
           \le C e^{-(\pi/2+2\omega/3)|\xi|-c'|r|}.
$$
后一式用逐条联合域 (2) 的实部指数上盖。取前式的 $\theta$ 次幂及后式的 $1-\theta$ 次幂相乘，支付 $\int P^\theta dm$，以一小份指数吸收多项式。最后把 $r$ 积掉，即撤第二高斯。由伸缩不变性，
$\int h_X(e^u,e^v)dm=\overline h(v-u)$，第一高斯积分为常数。实轴换序用 03 带边稿 (3)。插入 $(u-v)^n$ 时按 $u,v-r,r$ 展开，$r$ 的多项式由指数吸收，故得 (1) 次式。最后按 03 带边稿 (6)，
$$
      \int |x|^{1+i\xi} D_1(dx)
          =-\frac{2\Gamma(2+i\xi)\cosh(\pi\xi/2)}{\pi}
                                             \widehat{\overline h}(\xi).
$$
Gamma 与双曲余弦的乘积只有多项式增长，遂有密度结论。此处仍无该有号测度的逐点符号。

[trace]: ../../20261211-ising-c4-02-entropy/beam/trace.md
[point]: ../../20261211-ising-c4-02-entropy/beam/point.md
[weight]: ../../20261211-ising-c4-02-entropy/infinite/weight.md
[border]: ../../20261211-ising-c4-03-even-channel/ray/border.md
