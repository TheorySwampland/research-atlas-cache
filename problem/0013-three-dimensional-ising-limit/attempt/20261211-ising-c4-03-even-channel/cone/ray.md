# 反向二次荷在一条射线上的广义零空间

ising-max-03，Lacia。固定题定任一实际切线，磁翻号奇的物理空间。采用 02 [反向零旋转 (1)–(4)][tilt]（Git blob `9b308277c1b0`）、[内部质量型 (1)–(4)][form]（`117ab71c6d9a`）、[真长度速度 (1)][speed]（`2bf442fdd225`）、[无自旋限制首项 (1)][short]（`2442d899`）、[零长度唯一方向 (5)][unique]（`c69ca9bab692`）及所列候选条件。用真实长度，单位 $K_X(1)=1$。以下将同一个点源 $\Phi$ 分别读作内部质量常波与物理点波，外测度 $db\,dk/b=da\,dk/a$。

## 范数与结论

令 $2ab=M^2+k^2$。在**保持 $a$** 的适配标架中
$$
      Q_-=a(Y^2+\Lambda^2),\quad Y=i\partial_k,\quad
      N=\pm aY,\quad b=(M^2+k^2)/(2a).
$$
$\Phi$ 在这份标架的单磁标签仍为质量常数。写 $\mathcal V=\operatorname{Dom}\sqrt b$，用 $1+b$ 的平方根作图。以普通空间作中间空间，$\mathcal V^*$ 即 $(1+b)^{-1/2}$ 范数的完备化。令 $g(l)=\sqrt{K_X(l)}, h(L)=g(1/L)/\sqrt L$，$0<\delta_-\le\delta_+<1/4$，$\beta=1/2+\delta_+$。

假设 $F$ 是每个 $b$ 有界带上的相容普通向量，满足
$$
      \|\mathbf1_{\{b\le L^2\}}F\|\le C g(1/L)
                                               \qquad(L\ge1).        \tag{1}
$$
因 $\beta<1$，按二幂段有 $F\in\mathcal V^*$。$e^{-sQ_-}$ 保 $\mathcal V$，并以对偶作用在 $\mathcal V^*$ 上。则任给一个 $s>0$，
$$
 \boxed{\qquad
      e^{-sQ_-} F=F\qquad\Longleftrightarrow\qquad
      F(a,k)=c(a)\Phi_X
               \quad\text{在保持 } a\text{ 的标架中}.
       \qquad}                                                      \tag{2}
$$
右侧 $c$ 为局部二次可积的可测标量，内外乘积受 (1) 约束。不需要单磁投影先保留 $Q_-$ 的图。此结论的对象包括靠近射线的广义波，普通空间里 $Q_-$ 没有相应零本征值。

## 沿横轴为常数

记 $T_s=e^{-sQ_-}$。有
$$
    \|T_s\|\le1,\quad
    \|\sqrt b\, T_s w\|\le C(\|\sqrt b\,w\|+\sqrt s\|w\|).           \tag{3}
$$
确实在各 $a$ 纤维，$\sqrt{2ab}$ 的平方型为 $\|M w\|^2+\|k w\|^2$。长度或 $Y$ 上任一实光滑乘子 $l$ 有
$\|M l(\Lambda)u\|\le 2\|l\|_\infty\|Mu\|+2\|l'\|_\infty\|u\|$
及 $Y,k$ 版。可直接由真长度双交换对 $e^{it\Lambda}$ 的质量图界作 Fourier 积分，足以给高斯及高斯乘一次坐标的所需版本。具体
$\|Me^{it\Lambda}u\|\le\|Mu\|+|t|\|u\|$ 由余弦传播和径向速度。分别用于两因子，伸缩尺度 $(sa)^{-1/2}$，即有 (3)。不需 $b$ 在 $Q_-$ 的波动群下有有限传播。

再限在 $a\in I\Subset(0,\infty)$，$NT_s$ 有
$$
     \|N T_s w\|\le C_I s^{-1/2}\|w\|,\qquad
     \|\sqrt b\, N T_s w\|
                 \le C_I(s^{-1/2}\|\sqrt b\,w\|+\|w\|).
                                                                    \tag{4}
$$
证明正是同一计算。若 $T_s F=F$，则 $T_t F=F$ 在 $t=ns$ 成立。对同一 $a$ 带、$w\in\mathcal V$ 且 $Nw\in\mathcal V$，有
$$
   |\langle F,N w\rangle|=|\langle F,N T_t w\rangle|
                      \le C_I' t^{(\beta-1)/2}\|w\|_{\mathcal V},
                                          \qquad t=ns\ge1 .
$$
确实在 $b\le t$ 用 (4) 首式，在 $b\asymp L^2$、$L\ge\sqrt t$ 的二幂段用次式除以 $L$，因 $g(1/L)\lesssim L^\beta$ 可和。故 $F$ 关于 $k$ 的分布导数为零。取 $I$、$k$ 有界及 $M$ 有界的普通矩形测试，在这些盒内 $F$ 本来是二次向量，得
$$
          F(a,k)=B(a),\qquad
          \|\mathbf1_{M\le L} B\|_{L^2(I,da/a;\mathcal K_X)}
                                \le C_I h(L)\qquad(L\ge1).          \tag{5}
$$
上盖由 (1) 用 $|k|\le L$、$b\le C_I L^2$ 后除去横频区间长度的平方根。各 $I$ 可相容拼接。

## 内部只留一行

$B$ 属于 $I$ 上质量一阶图的反对偶。$k$ 常数波在 $Y$ 表示集中于零。取 $k$ 上积分一的 Schwartz 测试，$e^{-taY^2}$ 作用后仍有积分一，于是
$$
                          e^{-ta\Lambda^2} B=B\qquad(t=ns)
$$
在该图反对偶中成立。可先对 $a$、质量一阶图变量取单张量，再按 (3)、(5) 扩展。任何有质量一阶图、支在 $\Lambda\ge l>0$ 的测试 $v$ 都被 $B$ 消去。在其上可将长度高斯改成在 $\Lambda\le l/2$ 为零的截断高斯，图界在 $I$ 上随 $t\to\infty$ 指数下降，由 (3) 的证明。

取实偶 Schwartz 窗 $\chi$，余弦时间支在 $[-1,1]$ 且 $\chi(0)=1$。则 $B_\epsilon=\chi(\epsilon M)B$ 是普通向量，在 $\Lambda\le\epsilon$，且范数至多 $C_I h(1/\epsilon)$。上盖由 (5) 分带，支撑由真实余弦传播作用在 $\Lambda>\epsilon+l$ 的测试，输出有质量一阶图，送 $l\downarrow0$。由 02 两端稿 (5) 得 $B=c(a)\Phi_X$。这里可以对任意 $L^2(I,da/a)$ 标量取偏内积后使用该稿，或直接以 02 短带 (1) 的放大式，将 $M\le L$ 的 $B_\epsilon$ 到磁方向的距离界为 $C_I(L\epsilon)^\eta h(L)$。送 $\epsilon\to0$，再对 $L$ 穷尽即可。该论证只用积分上盖，不需要对 $a$ 逐点有统一增长。

反之 $\Phi_X$ 为长度零的点源，$e^{-sa\Lambda^2}\Phi_X=\Phi_X$ 于固定正紧 $a$ 带上的质量图反对偶。可用 $\chi(\epsilon M)\Phi_X$ 逼近，其支在 $\Lambda\le\epsilon$，范数至多 $C h(1/\epsilon)$，高斯与一的差在此为 $O_I(\epsilon^2)$。再用 $Y$ 因子及 (3) 穷尽 $a$ 带即证 (2)。

[tilt]: ../../20261211-ising-c4-02-entropy/vertex/tilt.md
[form]: ../../20261211-ising-c4-02-entropy/review/internal.md
[speed]: ../../20261211-ising-c4-02-entropy/critical/radial.md
[short]: ../../20261211-ising-c4-02-entropy/glancing/uniform.md
[unique]: ../../20261211-ising-c4-02-entropy/glancing/liouville.md
