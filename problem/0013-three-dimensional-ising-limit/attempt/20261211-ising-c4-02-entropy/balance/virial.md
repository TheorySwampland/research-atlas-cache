# 不假设角算子与联络对易的伸缩积分式

ising-c4-02，Lacia。候选稿。复用 ising-c4-08 的[真长度联络型 (1)–(8)](../../20261211-ising-c4-08-even-spectrum/ward/connection.md)、[联合谱排除 (2)–(3)](../../20261211-ising-c4-08-even-spectrum/helicity/exclude.md)中的单列归一和 ising-c4-06 的[两次差 (2)](../../20261211-c4-06-exterior-response/scalar/variance.md)。这里只在一次剪切谱系数有限的伸缩不变内部表示上工作。用[全部输出等式](vector.md)及其上游，特别在两份剪切列上无零长度分量。以下只需 $(H+3T)e=2e$ 的型意义，不用 $Te=0$、$T$ 是算子或 $T,H$ 强对易。

## 结论

在 $L^2(d\lambda;\mathcal N)$ 记
$$
  D=\lambda\partial_\lambda,\qquad
  H=A-\tfrac14,\qquad T=iC,\qquad
  e=\sqrt{\pi/2}\,d,\qquad z=Z_1,\qquad v=e/\lambda-z=v_1 .
$$
这里 $v_1$ 是[真实质量波](vector.md)，$T$ 为斜 Hermitian 型。对所有配对默认取实部，包括 $T$ 型配对。用
$$
   A_0=\|\lambda z\|^2=\pi D_*/4,\quad
   P=\|\lambda(D+1)z\|^2=\|\Lambda v'_1\|^2,\quad Y_2=\|\lambda^2 z\|^2,
$$
其中 $D_*$ 表单份剪切密度。沿用 $N=\nu(1)Z$、$B=\langle Z,N\rangle$、$J_0=2B-\|N\|^2$，则
$$
            0\le B\le J_0=\tfrac54 A_0-\tfrac12P-\tfrac14Y_2 .       \tag{1}
$$
这是 06 的两次差及三变量式，按 08 联合谱排除稿 (3) 的证明，不用其 (2)。注意 $B=\|e\|^2$ 则需另用 $d$ 的谱条件，此处不作这个替换。

对 $a\in\{v,z\}$ 写
$$
      H_k(a)=\int_0^\infty\lambda^k H(a,a)d\lambda,\qquad
      W_k(a)=\int_0^\infty\lambda^k\Re T(a,Da)d\lambda .
$$
则
$$
  \boxed{\begin{aligned}
     H_0(v)&=3B,\qquad                 W_0(v)=B/2,\\
     H_2(z)&=\tfrac{15}4 A_0+W_2(z)-\tfrac54Y_2,\qquad
     P=\tfrac14 A_0+W_2(z)+\tfrac14Y_2,\\
     J_0&=\tfrac3{10}H_2(z)-\tfrac45 W_2(z).
  \end{aligned}}                                                     \tag{2}
$$
而且只含联络及角算子的组合
$$
     \mathcal R v=(H-2T(D-1/2))v
$$
在 $L^2(d\lambda;\mathcal N)$ 中有真正的向量代表，满足
$$
    \boxed{\quad \langle v,\mathcal R v\rangle=2B,\qquad
                \|\mathcal R v\|^2=4\|N\|^2\le4B .\quad}             \tag{3}
$$
因 $T$ 可能只是一阶型，不可直接把左侧拆成若干平方。强对易时 $W_2$ 在每枚角谱上为 $c^2$ 乘 $\lambda^2\|z\|^2$ 的积分，$H_2$ 相应为 $(\eta^2+c^2-1/4)$ 乘同一积分，故 (2) 的最后一行退回 08 联合谱排除稿的系数。

## 局部方程和可积性

由 [08 联络型 (1)](../../20261211-ising-c4-08-even-spectrum/ward/connection.md)，在任意紧正长度带上
$$
 \begin{gathered}
        \mathcal L=-D^2+D+H-2T(D-1/2),\\
                 \mathcal L z=-\lambda^2 z,\qquad
                 \mathcal L v=\lambda^2 z.                         \tag{4}
 \end{gathered}
$$
事实上 $p=-i\partial_x$ 作用在 $\lambda^{-1/2}z$，$x=\log\lambda$，恢复物理质量平方时再除 $\lambda^2$ 即为 (4)。第一式的调和输入可同 [08 联络二阶域稿 (5) 后](../../20261211-ising-c4-08-even-spectrum/ward/trace.md)一样使用平滑质量截断，但直接取 $Z_1$，不投影到余向量。截断后的 $\mathsf M^2+1$ 像只支在趋向零点的长度段上。内带的图收敛由相同正文的紧支窗估计。第二式用 $(H+3T)e=2e$，由 08 联络型 (8) 得出。

从 [08 径向表示](../../20261211-ising-c4-08-even-spectrum/radial.md) 或[长度尾 (2)–(3)](zero.md)可知 $D^j v\in L^2(d\lambda)$、$\lambda^kD^j z\in L^2(d\lambda)$ 对每个固定整数 $j\ge0,\ k\ge1$ 成立。第一项用几何伸缩和真实质量波的 Euler 导数，第二项在零端用 $z=e/\lambda-v$，无穷端用 $Z_r(\lambda)=r z(r\lambda)$，在 $r=1$ 固定次数微分后长度尾仍指数衰减。也即 $D^j(\lambda^2z)$ 均在二次空间。

说明对角型的相同性质。取 $u=v$ 或 $u=\lambda z$，则 $u,D^j u$ 及 $D^j\mathcal L v$ 在底空间二次可积。对光滑长度窗 $\chi$，支在紧正长度带，取 $\chi^2 u$ 用于 $\mathcal L u$ 的型配对。由 (4)，当 $u=\lambda z$ 时
$$
        \mathcal L u=-\lambda^2 u-2(D-1)u-2Tu.
$$
$Tu$ 的实对角为零。用 $u$ 方程作局部截断型能量估计时，可以直接先用 $v$ 或 $z$ 的方程。具体对 $w=v$ 用 $f=\lambda\chi$，对 $w=z$ 用 $f=\lambda^2\chi$，由 08 的径向双对易子有
$$
       \|\mathsf M(fw)\|^2
            = \Re\langle f^2w,\lambda^{-2}\mathcal L w\rangle
                                 +\|f' w\|^2 .
$$
前者写成 $\langle\chi v,\chi\lambda^2 z\rangle$，后者前项为非正。取 $\chi$ 的对数导数一致有界、逐点趋一，则两种 $f w=\lambda\chi u$ 的质量范数一致有界。由联络符号的 $\sqrt{A(a)}\le\sqrt{P(\xi)(a)}+|\xi|\|a\|$，以及 $\partial_x(\lambda^{1/2}\chi u)$ 的 $L^2(dx)$ 有界，得 $\chi u$ 的 $L^2(d\lambda;\mathcal V_A)$ 一致有界，$\mathcal V_A=\operatorname{Dom}\sqrt A$。故 $u$ 在该图空间中。

同样论证作用在 $D^j v,D^j z$。在局部长度带上，$D^j$ 的图存在性可先取对数伸缩的差商。方程 (4) 的系数不依赖 $x$，缩放后右端为同一底空间光滑波的平移，故局域质量型的截断估计给各阶差商的图收敛。在两端的统一上盖中，$D^j z$ 的方程右端为 $-\lambda^2(D+2)^j z$，配对由 $\lambda^2D^i z$ 的二次范数控制。$D^j v$ 的方程用同一右端取相反号。因此以下所有分部积分均可先乘 $\chi$，再由这些图可积性和 $D\chi$ 单独趋零恢复全轴。

## 两个权次

写 $w=v,k=0$ 或 $w=z,k=2$，并记
$$
      G=\int\lambda^k\|w\|^2d\lambda,\qquad
      U=\int\lambda^k\|Dw\|^2d\lambda,\qquad \alpha=k+1 .
$$
将 $\mathcal Lw$ 分别配 $w,2Dw$ 后乘 $\lambda^k$ 积分，所得左侧为
$$
       U-\tfrac12\alpha(\alpha+1)G+H_k(w)-2W_k(w),\qquad
       (\alpha+2)U-\alpha H_k(w)-2W_k(w).
$$
这里 $\Re T(Dw,Dw)=0$，只把 $H$ 看成与 $\lambda$ 无关的闭型。

对 $v$，$G=2A_0$，且 $U=\|(D+1)v\|^2=\|v'_1\|^2=A_0$，由真实波按质量积分。由标量接触式 $\langle Z,\lambda^2 z\rangle=2B$，两个右侧是 $2B-A_0$ 和 $-4B+3A_0$。故有 (2) 首行。对 $z$ 两个右侧是 $-Y_2,5Y_2$，且 $G=A_0,\ U=P+2A_0$。解得 (2) 次行。再代回 (1) 即得末行。

最后由 (4)，$\mathcal Rv=\lambda^2 z+D(D-1)v$。首项是真正的向量，次项由真实波的伸缩导数给出。特别 $D(D-1)v=v''_1-2v'_1+2v_1$，在正行上直接对 $p/(p+iM)$ 求导即等于
$$
          \frac{2}{1+M^2}(v_1-2v'_1).
$$
负行同理。因此 $\mathcal Rv=2\mathscr R(1)N$，由[完整向量式 (3)](vector.md)得出。实内积由 (2) 首行和 $\Re T(v,v)=0$ 得到。故有 (3)。

**待证。** 缺口是从含联络的 (2) 首两行及其余物理约束得到 $3 H_2(z)-8 W_2(z)<10 B$（在 $B>0$ 时），或等价的严格矛盾。当前未赋予 $W_2$ 固定符号。
