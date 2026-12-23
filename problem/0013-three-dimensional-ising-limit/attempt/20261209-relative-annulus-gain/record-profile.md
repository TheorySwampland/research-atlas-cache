# 原磁质量谱在峰后的两个倍率块

令 $g(r)=G(re_1)$，$A(r)=r^{3/2}g(r)$，$d_r=A(2r)/A(r)$。全整数记录指 $A(R)=\max_{1\le n\le R}A(n)$。在这种入口上，首个倍尺至少保留 $\sqrt{2/e}-o(1)$ 倍振幅。若某个首块在原格上以幂速度逼近 $\sqrt2$，同一质量谱还能给出长度为 $c\log R$ 的累计增益。下面给出两个结论各自要求的入口条件。

## 将同一个原磁谱交给第二块

用 $\rho(dm)$ 表零横向动量磁转移的有限正 Stieltjes 测度在 $m=\sqrt{\text{质量平方}}$ 下的像。记 $H(r)=\int e^{-rm}\rho(dm)$、$K(r)=H(r)/(4\pi r)$。接用缓存对原模型的研究估计，零阶和一阶分别给 $|g(r)-K(r)|\le C r^{-2}$ 以及 $|\Delta(g-K)(r)|\le C r^{-3}$，其中 $\Delta f(r)=f(r+1)-f(r)$。以下加性误差均保留这两项的原格归一。[点态 Yukawa 展开，式 (1)](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-uniqueness-scale-path/work/pointwise-difference.md)

以 $e^{-Rm}\rho(dm)/H(R)$ 为概率律，记 $\mu_R$ 为其在 $u=Rm$ 下的像，$E_R$ 表该律的期望。设 $a_R=(R^2g(R))^{-1}=R^{-1/2}/A(R)$。对 $b\ge1$ 且 $bR$ 为整数，零阶估计给出

$$
\frac{A(bR)}{A(R)}
=\sqrt b\,\frac{K(R)}{g(R)}\,E_R e^{-(b-1)u}
   +O(a_R b^{-1/2}),\qquad \frac{K(R)}{g(R)}=1+O(a_R).
\tag{Y1}
$$

第一项来自 $H(bR)/H(R)$，余项是 $(bR)^{-2}/g(R)$ 乘 $b^{3/2}$，常数与 $b,R$ 无关。令 $X=e^{-u}$。第二块真实使用的参照概率 $\mu_{2R}$ 是 $X\mu_R/E_RX$ 在 $u\mapsto2u$ 下的像。于是首块的谱因子是 $E_RX$，次块的谱因子是 $E_RX^3/E_RX$。这里的质量测度取自原二点，比较误差由 (Y1) 单列。

## 真峰给出的边界损失

令 $R$ 为全整数记录。此时 $A(R)\ge A(1)>0$，$a_R\to0$，并且

$$
g(R-1)-g(R)
\le\left[\left(1-\frac1R\right)^{-3/2}-1\right]g(R).
$$

$K$ 在正半轴递减且凸，因为每个 $e^{-rm}/r=\int_m^\infty e^{-rt}\,dt$ 都有此性质。故 $-K'(R)\le K(R-1)-K(R)$。在 $R-1$ 处用原格一阶误差，乘 $R/K(R)$，得到

$$
1+E_Ru=-\frac{RK'(R)}{K(R)}
\le \frac32+C(a_R+R^{-1}).
\tag{Y2}
$$

由 Jensen 不等式 $E_Re^{-(b-1)u}\ge e^{-(b-1)E_Ru}$。对预先固定的整数 $L\ge1$，(Y1) 给出所有 $b=2^j$、$1\le j\le L$ 的原格相对下界

$$
\frac{A(bR)}{A(R)}
\ge \sqrt b\,e^{-(b-1)/2}-C_L(a_R+R^{-1}).
\tag{Y3}
$$

$b=2$ 时主项为 $\sqrt{2/e}\simeq0.858$。若只知 $R$ 是二幂记录，只用 $A(R/2)\le A(R)$ 仍有 $E_Re^{u/2}=K(R/2)/(2K(R))\le\sqrt2+O(a_R)$。对 $y=e^{u/2}$ 用 $E_R y^{-2}\ge (E_R y)^{-2}$，即得 $d_R\ge 1/\sqrt2-O(a_R)$。两种记录入口均给 $E_RX$ 一个与尺度无关的正下界。对 $b=2,4$ 相除，再用 $E_RX^3\ge(E_RX)^3$，遂有

$$
d_R=\sqrt2 E_RX+O(a_R),\qquad
d_{2R}=\sqrt2\,\frac{E_RX^3}{E_RX}+O(a_R)
\ge\frac{d_R^2}{\sqrt2}-C a_R .
\tag{Y4}
$$

因此首块若满足 $d_R\ge 2^{1/4}+\delta$，$\delta>0$ 固定，则在充分大的这类入口上，紧随的一块也有固定正增益。第二块的输入完全由首块输出决定。单用 (Y3) 的下盖尚未达到这个起步值。

还能给**原振幅的第二步**增加一个与尺度无关的正项。再接用全尺度磁化率比较稿，固定 $0<b_0<1/2$。在充分大且 $g(2R)/g(R)\le b_0$ 的任意入口，$\mu_R$ 在两个预定的分离区间 $[0,a/2]$、$[a,B]$ 各有至少 $\lambda>0$ 的质量，$a,B,\lambda$ 只依赖 $b_0$ 和模型。因此 $\operatorname{Var}_R(X)\ge\lambda^2(e^{-a/2}-e^{-a})^2$。这份比较还给 $g(R)\ge cR^{-3/2}$ 和 $g(2R)/g(R)\ge c$，使 (Y4) 的等式对这些入口有效，误差为 $O(R^{-1/2})$。记 $z=E_RX$，则 $E_RX^3-z^3=E_R[(X-z)^2(X+2z)]\ge2z\operatorname{Var}_R(X)$。吸收误差即得某个 $\epsilon_{b_0}>0$ 使

$$
d_{2R}\ \ge\ d_R^2/\sqrt2+\epsilon_{b_0}.
\tag{Y4a}
$$

同一份质量分离把全整数记录的 $\liminf d_R$ 提高到 $\sqrt{2/e}+c_*$，其中 $c_*>0$ 为模型常数。取 $b_0=2^{-3/2}$，若 $g(2R)/g(R)>b_0$ 已有 $d_R>1$。其余入口用 (Y2) 及上述两段质量。在这两段上，$e^{-u}$ 与它在 $E_Ru$ 处的切线至少相差 $\tfrac12e^{-\max(B,1)}(u-E_Ru)^2$（充分大 $R$ 有 $E_Ru\le1$）。两段相隔至少 $a/2$，故 Jensen 余项有一致正下界。在 $d_R=1$ 处，(Y4a) 的平方项为 $1/\sqrt2$，仍需严格超过 $1-1/\sqrt2$ 的总余量才会在下一步取得净增益。证明没有给出这个大小。上述加强继承两份仓内稿的证明状态。[分离的两段质量及全尺度比较](boundary-return.md#在指定动量带回收) · [平面删键及磁化率比较 (1)](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-uniqueness-source-flow/work/separator-scale-rigidity.md)

端点 $p_*=\liminf[-\log g(r)]/\log r=3/2$ 下，原格两点的 Duminil-Copin–Panis 不等式给每个 $\delta>0$ 的 $g(r)\ge c_\delta r^{-3/2-\delta}$。取 $\delta<1/2$，令 $\ell(r)=\log[g(r)/K(r)]$，则 $|\ell(r)|\le C_\delta r^{-1/2+\delta}$。对任意整数入口 $R$、任意深度 $j$，实际对数增益准确等于 $\tfrac j2\log2+\log E_R e^{-(2^j-1)u}+\ell(2^jR)-\ell(R)$。各步误差的绝对值之和也至多 $C_\delta R^{-1/2+\delta}$，常数与 $j$ 无关。由此留下的是入口谱中尺度更低的质量份额。原格点态参考文的式 (6) 另给固定二幂网格上的无条件绝对可和性。[原轴端点下界，式 (CB5)](../20261208-fast-decaying-interaction/clean-bulk-bound.md) · [原格参照的相对误差，式 (6)](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-uniqueness-scale-path/work/pointwise-difference.md)

在同一端点反设下可以专门选取难以续增的真峰。对 $\varepsilon\downarrow0$，取整数 $R$ 最大化 $A(n)n^{-\varepsilon}$。端点给该乘积趋零，标记泡给 $A$ 无界，故这些 $R$ 与 $A(R)$ 均趋无穷，且 $A(s)/A(R)\le(s/R)^\varepsilon$ 对所有正整数 $s$ 成立。对 $s=R-1,R+1$ 各用一次原格一阶误差与 $K$ 的左右弦，分别给 $E_Ru$ 的上下界，两者均为 $1/2-\varepsilon+O(a_R+R^{-1})$。从这种入口证明固定相对增益，必须在某个有限倍率上突破上述包络。[标记泡的前缀记录](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-lorentzian/work/marked-bubble-annulus.md)

## 一个首块足以起幂的条件

设存在常数 $a_0,\alpha>0$、$C<\infty$ 和无界整数列 $R$，其上 $A(R)\ge a_0$ 且 $d_R\ge\sqrt2(1-CR^{-\alpha})$。置 $\gamma=\min(\alpha,1/2)$，可推出

$$
p_*\le\frac32-\frac{\gamma}{2(1+\gamma)}.
\tag{Y5}
$$

事实上 $a_R\le a_0^{-1}R^{-1/2}$，(Y1) 在 $b=2$ 给 $E_RX\ge1-C'R^{-\gamma}$。取最大的不超过 $R^\gamma$ 的二幂 $n$，则 $n\ge R^\gamma/2$，而且 $E_RX^{n-1}\ge(E_RX)^{n-1}\ge c>0$。再用 (Y1) 的原格误差 $O(a_R/\sqrt n)$，得 $A(nR)\ge c'\sqrt n\,A(R)\ge c''R^{\gamma/2}$。距离 $nR$ 满足 $\log(nR)=(1+\gamma)\log R+O(1)$，从而得到 (Y5)。这一推导一次接续 $\log_2 n$ 个块。尚无原格估计保证无界入口满足所需的首块逼近速度。

## 固定倍率在每个峰都只有消失的收益

取一份有限正质量 $w(dm)=\mathbf1_{(0,1)}m^{-1/2}\log(1/m)\,dm$，令 $h(r)=\int e^{-rm}w(dm)$、$q_0(r)=h(r)/[(1+r)h(0)]$。该轴核为有限正测度的 Laplace 变换，因为 $1/(1+r)$ 也是如此。其正质量参照为 $K_0(r)=h(r)/(rh(0))$，与 $q_0$ 的零阶及一阶差分误差分别为 $O(r^{-2})$、$O(r^{-3})$，由 $|h|\le h(0)$、$|h'(r)|\le C/r$ 直接得到。其振幅为

$$
A_0(r)=r^{3/2}q_0(r)
=\frac{r}{(1+r)h(0)}
   \int_0^r e^{-v}v^{-1/2}\log(r/v)\,dv .
$$

积分的上端项为零，导数等于 $r^{-1}\int_0^r e^{-v}v^{-1/2}dv>0$。因而每个整数都是记录，且 $A_0(r)\sim\Gamma(1/2)\log r/h(0)$。每个固定 $L$ 上，$\max_{1\le j\le L}A_0(2^jR)/A_0(R)\to1$。径向取值 $q_0(|x|_2)$ 的盒平方和为 $\asymp(\log R)^3$，也容纳指定标记泡的历史峰下界。这个例子检验轴向正谱、位置误差和历史峰三项二点输入的推论范围。原最近邻 Ising 分隔面上的多自旋边界权仍有额外信息。
