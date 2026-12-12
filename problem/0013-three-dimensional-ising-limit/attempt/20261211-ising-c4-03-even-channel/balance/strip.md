# 滞留时间给两份四分之一模波的向量 Laurent 级数

本端 ising-03，Lacia。2026-12-12 UTC。以下先在标准实空间证明。几何应用取原题三维最近邻单位耦合、精确临界、零场、无限体积自由态的一枚实际磁切线，增广网，保留 02 [盘缘 (1)–(3)](../../20261211-ising-c4-02-entropy/front/rim.md)、[相对酉 (1)–(8)](../../20261211-ising-c4-02-entropy/front/laurent.md)、12 [条带 (4)–(5)](../../20261212-ising-12-scale-flow/cone/recovery.md)的候选输入。本稿的复参位于两份四分之一次幂之间，无需固定的推进 Gaussian。

## 向量界

在同一 Hilbert 空间取标准实子空间 $F\subset M$。令
$$
   K_L=-\log\Delta_L/(2\pi),\quad U_L(t)=e^{itK_L},\quad
   \|v\|_{L,\lambda}=\|e^{\lambda|K_L|}v\|,\qquad 0\le\lambda<\pi/2 .
$$
取 $a\in M$ 满足 $U_M(t)a\in F$ 于 $|t|<T$。置
$$
    \eta=\Delta_M^{1/4}a,\qquad
    x=\Delta_F^{1/4}a,\qquad z=\Delta_F^{-1/4}J_M a .
$$
$J_M a\in M'\subset F'$，撇号指辛正交。设 $T>C_\lambda$。对实 $s$ 有下式，并按右端全纯延拓至 $|\Re s|<T-C_\lambda$，
$$
 \boxed{\begin{gathered}
   V(s)=U_F(-s)U_M(s)\eta=\sum_{j\in\mathbb Z}v_j e^{js},
    \qquad J_F v_j=(-1)^j v_j ,\\
   \|v_j\|_{F,\lambda}\le C_\lambda e^{-(T-C_\lambda)|j|}\|a\|,
    \qquad V(-i\pi/2)=x,\quad V(i\pi/2)=z .
 \end{gathered}}                                                     \tag{1}
$$
实轴等号只在所写竖带内读。特别对 $T$ 充分大，
$$
 \boxed{\quad
    \|x-\eta\|_{F,\lambda}+\|z-\eta\|_{F,\lambda}
                      \le C_\lambda e^{-T}\|a\|,\qquad
    \|x\|^2+\|z\|^2-2\|\eta\|^2=\|x-z\|^2 .
       \quad}                                                       \tag{2}
$$
最后的等式因 $\langle x,z\rangle=\langle a,J_M a\rangle=\|\eta\|^2$。

令 $P_n=\mathbf1_{[n,n+1)}(|K_F|)$，先对 $P_n V$ 工作。在 $|\Im s|\le\pi/2$，$U_M(s)\eta$ 用谱演算定义，范数至多 $\|a\|$，因为两端分别为 $U_M(t)a$ 和 $U_M(t)J_M a$。因此 $P_n V$ 在闭带连续、内点全纯，范数至多 $e^{\pi(n+1)/2}\|a\|$。在 $t\in(-T,T)$ 上，
$$
 \begin{aligned}
   P_n V(t-i\pi/2)&=P_n U_F(-t)\Delta_F^{1/4}U_M(t)a,\\
   P_n V(t+i\pi/2)&=P_n U_F(-t)\Delta_F^{-1/4}U_M(t)J_M a .
 \end{aligned}                                                       \tag{3}
$$
两边均被 $J_F$ 固定。第一行在 $K_F\ge0$ 的半段范数至多 $e^{-\pi n/2}\|a\|$，第二行在另一半段也有此界。由 $J_F K_F J_F=-K_F$，全段代价至多再乘 $\sqrt2$。

在矩形 $|\Re s|<T,\ |\Im s|<\pi/2$ 对范数的对数用最大原理。竖边调和测度在 $T-|\Re s|\ge d\ge1$ 处至多 $C e^{-d}$，例如将竖边常数一作正弦展开，横向因子为 $\cosh(j\Re s)/\cosh(jT)$。给定 $\lambda<\lambda'<\pi/2$，只须 $d$ 大于一个固定常数，即得
$$
        \|P_n V(s)\|\le C_{\lambda'} e^{-\lambda'n}\|a\| .
$$
也可先与单位向量配对。按 (3) 向两边作 $J_F$ 反射，获得虚周期 $2\pi i$。在稍小竖带内按 $n$ 求和对 $\|\cdot\|_{F,\lambda}$ 正规收敛，变量 $e^s$ 的 Laurent 界即为 (1)。反射关系给系数的奇偶性。该证明亦允许两个不等的滞留时间，正次系数用右端时间，负次用左端时间。

## 磁点去窗

取 $M$ 为右楔 $W=\{u<0<v\}$ 的实空间，$u=t-x,v=t+x$，横坐标 $y$。$p=(-h,h,0)$，$h>0$。取 $F$ 为楔内菱形实空间，使以 $p$ 为心、半径 $\delta h$ 的小菱形在 $|t|<T$ 的楔推进下都属于该菱形，$\delta>0$ 固定。用其中光滑实概率小窗逼近点，令 $a$ 为相应磁波。取 $g_X(h)=\sqrt{K_X(h)}$，$K_X(1)=1$。则 **(1)–(2) 右端的 $\|a\|$ 可换为 $C_\delta g_X(h)$**，并可在所写图范数去窗。这里
$$
                 \eta=\Psi(ih,ih,0)
$$
为光坐标记法的虚时间点波。$x,z$ 分别按 (3) 在 $t=0$ 去窗，外点是真实楔镜像 $J_M a$ 的极限读数。下文也适用于紧含楔内的任一固定点，用平移、推进和常数调整即可。

先给使用的平滑界。对 $\phi\in C_c^\infty((-1,1))$，
$$
        \left\|\int\phi(l)U_M(l)a\,dl\right\|
                 \le C_\delta g_X(h)\|\phi\|_{C^N} .               \tag{4}
$$
取 $\delta$ 足够小。实点 $p'$ 在小窗内时，曲线 $(-e^{-l}|p'_u|,e^l p'_v,p'_y)$ 的正能量相位导数为 $a_u e^{-l}|p'_u|+b e^l p'_v\gtrsim hE$，其中 $E=a_u+b$。任意高阶相位导数也为 $O(hE)$。分部积分得振幅 $C_N(1+hE)^{-N}\|\phi\|_{C^N}$，与窗宽无关。正能量磁谱在 $E\le 2^k/h$ 的质量由 $C K_X(2^{-k}h)$ 控制，按共同滑动幂求和得 (4)，并有去窗强极限。此论证也适用于点附近振幅为通常面窗的情形。

将 $P_n V(s)$ 沿实参卷积一枚固定非负、偶、质量一的光滑 $\phi$，支于 $(-1,1)$。在 $|\Re s|<T-1$ 的水平边，(3) 的衰减仍可用，代价从 $\|a\|$ 换成 $C(1+n)^{N+2}g_X(h)$。具体将
$$
           P_n e^{-ilK_F}\phi(l)
$$
作算子范数 Fourier 级数，周期取四。系数范数至多 $C(1+n)^{N+2}(1+|k|)^{-N-2}$，故可用 (4) 配上频率 $k\pi/2$ 及一个固定截断。系数均保持 $P_n$ 的两半段。只在衰减的那一半提取 $e^{-\pi n/2}$，另一半用实卷积的 $J_F$ 对称。竖边亦可作同样估计，付 $e^{\pi(n+1)/2}$。此时 (4) 后有 $\Delta_M^{1/4+\Im s/(2\pi)}$，指数在 $[0,1/2]$，由两端谱插值，另一个端点只要把测试系数共轭再用 $J_M$。实平移 $U_M(\Re s)$ 无代价。

因而对卷积后各段可重作矩形证明，多项式因子由稍放宽指数吸收。原级数第 $j$ 项被乘上 $\int\phi(l)e^{jl}dl\ge1$，故去掉卷积后仍有同样的 Laurent 界。这个论证先用于每一枚普通小窗。去窗时 $V(s)$ 在实段上逐点强收敛，因为 $\eta$ 在楔内由正虚时间波给出。用一致的系数界和实段收敛即可逐项强收敛。例如先在更小闭环域内对标量配对用正规族和唯一性，若向量不 Cauchy，可取两列差与变动单位向量配对，实段仍趋零，得到矛盾。带图范数时先用更强的指数界去掉 $n$ 尾。由此也识别 (3) 的极限，无需把点磁场当成普通向量。

## 圆周与两侧

令底盘半径一，中心在原点。$n$ 为任一平面单位方向，$p=(1-h)n$，$p^*=(1+h)n$，$0<h\ll1$，用 $F$ 表该盘。按 02 盘缘稿 (2) 的几何可取 $T=\log(1/(4h))$，$M$ 是 $n$ 处切楔。定义 $x_h(n),z_h(n)$ 为内外点波，$\eta_h(n)=\Psi(ih,n)$ 按时间和空间坐标书写。于是
$$
  \|x_h(n)-\eta_h(n)\|_{F,\lambda}
       +\|z_h(n)-\eta_h(n)\|_{F,\lambda}\le C_\lambda h g_X(h).
                                                                    \tag{5}
$$
对 $f\in L^2(S^1)$ 令 $x_h(f)$ 等表用归一圆周测度积分的向量。设 $1/2<\alpha\le\beta<3/4$ 为滑动指数。内外任取 $v,w\in\{x,z\}$ 均有
$$
 \boxed{\begin{aligned}
    \langle v_h(f),w_h(g)\rangle
      &=\iint \overline{f(n)}g(m)
          K_X\!\left(\sqrt{4h^2+|n-m|^2}\right)\,dn\,dm\\
      &\quad+O\!\left(h^{3/2}K_X(h)\|f\|_2\|g\|_2\right).
 \end{aligned}}                                                     \tag{6}
$$
确实 $\|\eta_h(f)\|\le C h^{1/2}g_X(h)\|f\|_2$，由所写卷积及 $2\alpha>1$ 的积分界即得。应用 (5) 即证。误差对任意角频一致，且 $3/2-2\beta>0$，故是绝对趋零。向量差 (5) 则对单个方向已有绝对衰减。两式仍允许盘内固定距离的模配对有缺口。
