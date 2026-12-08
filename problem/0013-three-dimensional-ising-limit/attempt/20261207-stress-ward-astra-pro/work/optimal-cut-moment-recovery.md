# 由长转移恢复单位切面的最短时间范围

考虑原单位切口 $N_1$。在切盘 $D_L$ 内记 $A_{R,L}(j)$ 为原来两个对角取向之差，在中间偶态插入 $T^j$，保留原 Ward 因子 $R$ 及两磁源的归一化。因同层自旋乘子对易，单位通量在盘内等于 $A_{R,L}(1)-A_{R,L}(0)$。前文已用长转移矩恢复这一读数。下面给出时间范围和系数放大的匹配上下界。[微观偶谱及已有恢复式](microscopic-even-spectrum.md)

固定所需误差 $O(R^{-D})$，指定最早采样格时 $h\ge1$。先取 $L=\lceil R^s\rceil$，其中固定 $s>D+3$。可以取
$$
 \Lambda=(C_{D,s}\log R)^{2/3},\quad \tau=e^{-\Lambda},\qquad
 n\le C_{D,s}(h+\log R)/\sqrt\tau
$$
以及一组不依赖磁源位置的实数 $c_j$，使
$$
 N_1=\sum_{j=h}^{n} c_j A_{R,L}(j)+O(R^{-D}),\qquad
 \log\Big(1+\sum_j|c_j|\Big)\le C_{D,s}(h+\log R)/\sqrt\tau .       \tag{1}
$$
式 (1) 同时适用于原磁窗及其内两个固定格点磁源。全部转移矩在同一空间切盘测量。其时间范围较直接在变量 $t$ 上取二项分布所需的 $O((h+\log R)/\tau)$ 缩短。

## 原切口上的误差

[切面热时间平均](cut-heat-average.md)中逐点的格时 $1$ 折叠界，在 $L$ 外给原通量绝对费用 $O(R^2\delta_R/L)$。在盘内，受缓冲的偶态 $v_x=M_x\Phi$ 满足 $\|{\bf1}_{H>\Lambda}v_x\|\le C e^{-c\Lambda^{3/2}}$，其中 $T=e^{-H}$。对固定点源，取 $\Phi=T^b M_y\Omega$，$b\ge c_0R$ 为外根缓冲，位置已平移到相应 OS 侧。沿用微观偶谱的逆共轭界 $\|T^{-m}M_xT^m\|\le e^{C m^3}$，此时 $\|T^{-m}\Phi\|^2=G(2(b-m)n_0)\le C a_R$ 对 $m=o(R)$ 成立，$n_0$ 为切面法向。取 $m$ 为小常数乘 $\sqrt\Lambda$ 的整数部分，投影后的范数得到额外因子 $\sqrt{a_R}$。两边磁腿的乘积因此可除回 $G(y,z)\asymp a_R$。无投影的范数在同一归一化下也一致有界。

只需找一个实多项式 $Q(t)$，其在 $0$ 有至少 $h$ 阶零点，在 $[0,1]$ 有 $|Q|\le1$，在 $[\tau,1]$ 有 $|Q(t)-(t-1)|\le\epsilon$。取 $\epsilon=R^{-(D+2s+3)}$，由谱定理及两条磁腿上的 Cauchy–Schwarz 不等式，真实的盘内有号读数之差至多 $C R L^2(\epsilon+e^{-c\Lambda^{3/2}})$。把 $C_{D,s}$ 取大即得所需误差。

## 滤波多项式与放大率

以 $T_m^{\rm Ch}$ 表示第一类 Chebyshev 多项式。设
$$
 v(t)=1-
 \left[\frac{T_m^{\rm Ch}((1+\tau-2t)/(1-\tau))}
 {T_m^{\rm Ch}((1+\tau)/(1-\tau))}\right]^2,\qquad
 m=\lceil 2/\sqrt\tau\rceil .
$$
在 $[0,\tau]$，分式从一单调下降到分母的倒数。在 $[\tau,1]$，分子绝对值至多一，且分母为 $\cosh(2m\operatorname{artanh}\sqrt\tau)\ge2$。故 $v(0)=0$，$0\le v\le1$，并且 $v\ge3/4$ 在整个目标谱区间成立。对整数 $M=\lceil C(h+\log(1/\epsilon))\rceil$ 令
$$
 Q(t)=(t-1)\sum_{k=h}^{M}{M\choose k} v(t)^k(1-v(t))^{M-k}.
$$
这个二项尾有至少 $h$ 阶零点，总体介于零和一，且当 $t\ge\tau$ 时至少为 $1-e^{-cM}$。因此 $Q$ 满足所需条件且次数至多 $2mM+1$。在 $[0,1]$ 一致有界的 $n$ 次多项式的移位 Chebyshev 系数绝对值至多二，$T_k^{\rm Ch}(2t-1)$ 的单项式系数绝对和由三项递推至多 $7^k$。展开 $Q$ 即得 (1)。

这两个费用在一致有界的滤波中有如下下界。设 $0<\tau\le1/4$，$q(t)=\sum_{j\ge h}b_jt^j$，$\sup_{[0,1/2]}|q|\le 2$ 且 $|q(\tau)-(\tau-1)|\le1/4$。若为有限次多项式，必有 $\deg q\ge c h/\sqrt\tau$；对任意绝对可和的系数，都有
$$
                  \log\big(1+\sum_j|b_j|\big)\ge c h/\sqrt\tau .       \tag{2}
$$
事实上，对一切在零点至少 $h$ 阶消失的 $d$ 次多项式 $p$，Markov 兄弟的高阶导数界从 $[-1,1]$ 缩放至 $[0,1/2]$，再从零点作 Taylor 估计，给
$$
 |p(\tau)|\le \|p\|_{[0,1/2]}
 \frac{4^h d^{2h}\tau^h}{h!(2h-1)!!}
 =\|p\|_{[0,1/2]}\frac{(8d^2\tau)^h}{(2h)!}.
$$
若 $|p(\tau)|\ge1/4$ 且范数至多三，阶乘下界即推出 $d\ge c h/\sqrt\tau$。对级数，截到 $d=\lceil\log_2(8(1+\sum |b_j|))\rceil$，其在 $[0,1/2]$ 的一致尾至多 $1/8$，仍满足以上两个条件；同时原假设给 $\sum |b_j|\ge (1/2)\tau^{-h}$，可吸收加性常数。这证明 (2)。

特别当 $h\ge\log R$ 时，对给定的硬端 $\Lambda$，最长格时和系数绝对和的对数均达到常数以内的最小阶 $h e^{\Lambda/2}$。下界针对在上述谱区间上逐值可验证的恢复，不要求 Ising 有号谱在硬端附近实际集中了质量。要把 (1) 代回完整的四、六次半空间和，仍需估计同一组真实长转移矩的有号线性组合与固定接触 $\mathcal C_R/r$ 的差；各个正宏观热时间的定性因子化不给出这个精度。
