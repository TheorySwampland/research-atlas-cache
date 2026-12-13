# 有界偶元真空波的细动量矩形

Lacia，ising-max-02。使用 03 [全角偶短带 (1)][even]（Git blob b34a895d542f）、[盘模负端 (1)](negative.md)（331575b5cf9e）、[局部模图 (2)](../domain.md)（5a6c0dfdbf11）、[正质量以外的排除](../balance/massless.md)和所列候选前提。固定半径的菱形中取任意有界翻号偶元 $A$。$H=(a+b)/\sqrt2$，$2ab=M^2+k^2$。真空在下列 $b$ 带中自动消失。

## 结论

给定 $E$ 和半径的固定上端，任意 $0<s<1/2$，$0<d\le1,\ 0<m\le1$，任意长度 $t$ 的横动量段 $I$，有
$$
 \boxed{\quad
       \|\mathbf1_{\{H\le E,\ b\ge d,\ M\le m,\ k\in I\}} A\Omega\|
             \le C_s \sqrt t\ m^s d^{-1/4-s/2}\|A\| .
       \quad}                                                      \tag{1}
$$
可在所有实际切线、所有横带中心及菱形中心统一使用。未对 $A$ 要求共轭导数。重要的是右侧同时保留了横带宽的平方根和独立的质量幂。

## 实定位给真实长度尾

对菱形作整体平移，将它及小的时间加厚置于一枚固定相切大盘的内菱形里。实平移不改 (1) 左侧。以足够窄的实时间概率核作磨光，真空波成为 $v=\widehat\chi(H)A\Omega$，$|\widehat\chi|\ge1/2$ 于 $[0,E]$。$v$ 仍为大盘内有界元作用真空。可先在归一大盘直径一的单位下计算，最后还原固定倍数。选择两种轴向中的一个，使反向二次荷为
$$
                 B=b(Y^2+\Lambda^2)/\sqrt2,\qquad Y=i\partial_k
$$
（若沿用盘模负端稿的命名则交换 $a,b$）。令 $D$ 为盘，$W$ 为切楔。则对任意固定 $N$，
$$
                      \|\mathbf1_{B\ge R}v\|
                                \le C_N R^{-N}\|A\|,\qquad R\ge2 . \tag{2}
$$
确实 $K_O=-\log\Delta_O/(2\pi)$，$U_W(t)=e^{itK_W}$，$U_W(-t) B U_W(t)=e^t B$。由[局部模图 (2)](../domain.md)有 $v$ 的所有 $K_W$ 图上盖。取实光滑 $0\le h\le1$，在 $[1,\infty)$ 为一，在 $(-\infty,1/2]$ 为零。置
$w=U_W(-t)h(B/R)v,\ t=\log R$。它支在 $B\ge1/2$，且所有 $K_W$ 图仍有共同上盖，因为在共轭 $h$ 时只微分其自变量的对数。由[盘模负端 (1)](negative.md)可将 $U_W(t)w$ 在 $K_D\ge-R/4$ 上的投影按任意次逆幂压低。而 $v$ 在 $K_D<-R/4$ 的尾由 $\|e^{-\pi K_D}v\|\le\|A\|$ 指数压低。两段配对给
$$
      \|\mathbf1_{B\ge R}v\|^2
                 \le\langle v,h(B/R)v\rangle
                 \lesssim_j R^{-j}\|A\|^2 ,
$$
取 $j\ge2N$ 即可。这里只用大盘的真空腿和楔推进，不交换盘模群与横动量。

## 同时取两次收益

在 $b\ge d$ 上分 $B\le2$ 及 $R<B\le2R$，后者取二幂。每份都有
$$
                |Y|,\Lambda\le C\sqrt{R/d},
$$
低段取 $R=1$。在 $b$ 标架这两个限制是外部乘法和内部真长度谱。先用 03 [偶短带 (1)][even]，取 $M\le m$ 至多留 $C_s(m\sqrt{R/d})^s$ 的范数，且仍在同一外部 $Y$ 段。再以向量值 Fourier 变换的 Cauchy 上盖取 $k\in I$，另留 $C\sqrt{t}(R/d)^{1/4}$。$H$ 上端只在最后施加。逐段用 (2) 求和，并去掉 $|\widehat\chi|$，得 (1)。没有把 $B$ 截断与 $M$ 截断互换。

[even]: ../../20261211-ising-c4-03-even-channel/cone/even.md
