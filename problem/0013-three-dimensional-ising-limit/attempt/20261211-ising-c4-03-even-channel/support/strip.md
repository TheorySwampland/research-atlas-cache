# 磁波角能量的和式与联络的方向

ising-03，Lacia。版本 1，2026-12-12 UTC。沿用[磁乘子稿 (1)–(4)](parabola.md)的全部候选输入、增广网和磁二点加权概率。下文仍用 $p=\pi/2$，$C$ 为角联络型。保留一个可能非零的零长度分量。支撑落在紧极小不变集时，另可用 06 [反向回归点的零长度排除 (1)](../../20261211-c4-06-exterior-response/recovery/return.md)，所读 Git blob 为 `5efddd920`。

## 结论

对几乎处处实 $t$，上半平面边值 $m(t)$ 在 $\mathcal V_A$ 内。令

$$
 \begin{gathered}
   h(t)=\|m(t)\|^2,\qquad W(t)=t(1-h(t))-C[m(t)],\\
   F(x)=(x^2+\nu^2)\|m(x+i)\|^2,\qquad
   c=\lim_{x\to+\infty}xD(x)=2^{2d+1} K_* .
 \end{gathered}
$$

对每个实 $a$ 有

$$
 \boxed{\displaystyle
   \int_{\mathbb R}\left(
       1-h(t)+\frac{P(a)[m(t)]}{1+(t-a)^2}\right)dt
                        =\pi F(a)+2c .}                             \tag{1}
$$

等号允许两边同为正无穷。特别 $K_*<\infty$ 当且仅当

$$
        \int_{\mathbb R}(1-h(t))dt+
        \int_{\mathbb R}\frac{A[m(t)]}{1+t^2}dt<\infty .
$$

$\sqrt{F(x)}$ 在实轴是 $1$-Lipschitz。另有精确的带号配对

$$
 \boxed{\displaystyle
 \nu^2\big(1-\|m(i)\|^2\big)
       =\int_{\mathbb R}
      \frac{(1-\cos\pi\nu)\sinh(\pi t)\,W(t)}
      {(\cosh(\pi t)+\cos\pi\nu)(\cosh(\pi t)+1)}\,dt .}             \tag{2}
$$

因此若磁权支撑内有一枚切线不服从 $d$ 维尺度律，(2) 的右侧必严格正。若已知磁波无零长度分量，便有 $h=1$ 几乎处处，$W(t)=-C[m(t)]$。此时仅在上述权重下排除负的联络平均，就可得该支撑的尺度律。无需排除联络在任意角向量上的作用。高频处还必须有

$$
 \boxed{\displaystyle
   c=\lim_{R\to\infty}\frac2R\int_0^\infty W(t)
            \left(\tanh(pt)-
             \frac{\sinh(\pi t)}{\cosh(\pi R)+\cosh(\pi t)}
            \right)dt .}                                          \tag{3}
$$

括号内在 $t>0$ 为正，至多一。非定常支撑且 $h=1$ 时，$(-C[m(t)])_+$ 因而不能在正半轴上具有次线性累计积分。没有在实际模型证明消除此负部的符号。

## 取边值

沿用 $P(t)=A+2t C+t^2 I$ 和条带全纯函数 $F(z)$。由[磁乘子稿 (3)](parabola.md#平面波与型域)，对 $w=t+i\epsilon$ 有

$$
   P(t)[m(w)]=(1+\epsilon)^2\|m(w)\|^2
      +\Re\left[\big((w+i)^2+\nu^2\big)
                 \langle m(w),m(w+2i)\rangle\right].
$$

在 $0<\epsilon<1$ 时右端至多 $C_0(1+t^2)$。因 $\sqrt{A[v]}\le\sqrt{P(t)[v]}+|t|\|v\|$，几乎处处有 $\mathcal N$ 强边值之点还必有 $\mathcal V_A$ 弱边值。由同一递推先对固定测试取弱极限，在 $\mathcal V_A^*$ 得 $P(t+i)m(t)=((t+i)^2+\nu^2)m(t+2i)$。此时才与 $m(t)$ 配对，得到

$$
      F(t+i)=P(t)[m(t)]-h(t)+2i\big(t h(t)+C[m(t)]\big).           \tag{4}
$$

这里左边指从条带内的边值。由弱下半连续性还有 $A[m(t)]\le C_1(1+t^2)$，故 $W(t)=O(1+|t|)$。$h$ 偶而 $W$ 奇，因 $m(-t)=\overline{m(t)}$，$C$ 对实结构变号。是否 $h=1$ 由等距 $L$ 的正长度部分本身是否等距决定。特别 06 的回归条件逐纤维成立时，整份加权嵌入无零长度分量。

## 一族半条带正性

任取实 $a$。在 $0<\Im z<1$ 中令

$$
       U_a(z)=(z-a)-\frac{F(z)}{z-a},\qquad
       g_a(t)=1-h(t)+\frac{P(a)[m(t)]}{1+(t-a)^2}\ge0 .
$$

由 (4) 展开，恰有 $\Im U_a(t+i)=g_a(t)$，且 $g_a$ 有界。实边界上 $U_a$ 除 $a$ 以外实值，在 $a$ 有留数 $-F(a)$ 的至多一阶极点。于是存在实常数 $b_a$，使

$$
 U_a(z)= b_a-p F(a)\coth(p(z-a))
       +\frac12\int_{\mathbb R}g_a(t)
                 \big(\tanh(p(z-t))+\tanh(pt)\big)\,dt .             \tag{5}
$$

验证时先扣极点。上边界的虚部由 Poisson 核

$$
    \tfrac12\Im\tanh(p(x+iy-t))
       =\frac{\sin(\pi y)}{2(\cosh(\pi(x-t))+\cos(\pi y))}
$$

给出。下边界在扣极点后处处连续为零。剩余调和差为零由两边零值和至多多项式增长得到，证明同[条带抛物线](parabola.md#解析条带的抛物线)。上边界只需几乎处处边值及局部一致有界，后者由 $F$ 在条带的统一多项式界给出。补回实常数即得 (5)，其中积分在闭内带局部一致绝对收敛。

在实 $x\ne a$ 求导得

$$
 1-\frac{F'(x)}{x-a}+\frac{F(x)}{(x-a)^2}
  =p^2 F(a)\operatorname{csch}^2(p(x-a))
       +\frac p2\int_{\mathbb R} g_a(t)
                              \operatorname{sech}^2(p(x-t))dt\ge0 .
$$

固定 $x$ 令 $a$ 遍历，得 $|F'(x)|^2\le4 F(x)$。对 $\sqrt{F+\epsilon}$ 用导数界再去掉 $\epsilon$，得到 Lipschitz 结论。

在 (5) 取 $z=R,-R$ 的差，$R>|a|$。积分中的核非负并随 $R$ 单调增到一，已计入 $1/2$。极点一项趋于 $-2p F(a)$。左边由实轴偶性为

$$
 2R-\frac{2R F(R)}{R^2-a^2}
       =2R D(R)-\frac{2R(a^2+\nu^2)(1-D(R))}{R^2-a^2}
         \longrightarrow 2c .
$$

单调收敛即给 (1)。

## 低频与远端

置 $H(z)=z^2+\nu^2-F(z)$。由 (4)，上边界 $\Im H(t+i)=2W(t)$。照 (5) 的论证，无实轴极点，得

$$
      H(z)=H(0)+\int_{\mathbb R} W(t)
                          \big(\tanh(p(z-t))+\tanh(pt)\big)\,dt .
$$

在 $z=i\nu$ 处 $H(i\nu)=0$，取实部即得 (2)。非负的左侧若为零，则解析收缩 $m$ 在内点达到单位范数，与 $m(i)$ 配对用最大模原理得到 $m$ 是常单位向量。故 $D=0$，按[磁乘子稿 (2)](parabola.md#极限与磁权支撑)得尺度律。

再在上式取 $z=R>0$，合并 $t,-t$ 两项，除以 $R$ 后用 $H(R)=(R^2+\nu^2)D(R)$ 即得 (3)。括号等于

$$
 \frac{\sinh(\pi t)(\cosh(\pi R)-1)}
      {(\cosh(\pi t)+1)(\cosh(\pi R)+\cosh(\pi t))}.
$$

在 $t>2R$ 且 $R\ge1$ 时由 $C e^{-\pi(t-R)}$ 控制，故若 $W_+$ 在 $[0,2R]$ 上的积分沿任意一列 $R\to\infty$ 是 $o(R)$，则 (3) 给 $c=0$。这也说明最后的次线性排除无需全参数统一估计。
