# 无原子确定同号紫外核

在[截断稿 (1)–(5)](front.md)的实际切线上，采用该页全部候选前提和 02 [原子排除](../../../20261211-ising-c4-02-entropy/infinite/atom.md)及其[适用范围](../../../20261211-ising-c4-02-entropy/infinite/scope.md)。其实只需条件位置概率在 $Z$ 的平方测度下几乎处处无原子。无须速率，无须剪切谱有平坦的紫外近似。

仍记 $B=\|Z\|^2<\infty$。在 $p,r>0$ 的开象限局部 $C^\infty$ 有
$$
 \boxed{\begin{aligned}
    \Delta_{++}(p,r;R)&\longrightarrow\frac{8Bpr}{(p+r)^4},\\
    \langle Z_{Rp},\nu(-Rr)Z\rangle&\longrightarrow
                                              \frac{B r^2}{(p+r)^2}.
 \end{aligned}}                                                      \tag{1}
$$
任意 $R\to\infty$ 的列可取子列，使某个实可测函数 $\gamma$ 满足
$$
 \boxed{\qquad |\gamma|\le1,\qquad
    \Delta_{+-}(p,r;R)\longrightarrow
             \frac{4B}3 pr\int_0^\infty l^3 e^{-(p+r)l}\gamma(l)\,dl .
       \qquad}                                                       \tag{2}
$$
收敛仍为局部 $C^\infty$。还未固定异号的 $\gamma$。

## 参数变化

先固定同一符号而省略它，所在内部空间不随 $R$ 改变。采用 $A_p(l),P_l$ 的定义。$A_p$ 在 $L^2(2l\,dl)$ 的范数为 $\sqrt{B/2}/p$。对 $a>0$ 有
$$
      \frac p{p+a} A_{p+a}(l)
           = e^{-al} A_p(l)-a P_l\int_l^\infty e^{-as} A_p(s)\,ds.
                                                                    \tag{3}
$$
确实把截去 $l$ 以下的输入乘上 $e^{-as}$，再从 $l$ 起分部。$s\ge l$ 时 $P_l P_s=P_l$，即得所写向量。交换积分可先在有界质量段做，再由截断稿的 $C_p(s)$ 指数上盖传递。式 (3) 在 $a$ 的正紧段可任意次强微分，保持 $L^2(2l\,dl)$ 中关于 $R$ 一致的上盖。积分项直接用
$$
   \left\|\int_l^\infty s^j e^{-as} A_p(s)ds\right\|
     \le \frac{\sqrt{B/2}}p\left(\int_l^\infty s^{2j}e^{-2as}
                                         \frac{ds}{2s}\right)^{1/2}.
                                                                    \tag{4}
$$
在 $l=0$ 至多有平方根对数损失，无穷端有指数衰减。由此 $\Delta$ 各阶导数在正紧段一致有界。按 $2l\,dl$ 作一次积分也有同一性质。

由无原子，[截断稿 (2)](front.md#两个公式)右侧在 $R\to\infty$ 时对 $p$ 的任一正紧段作模平方积分趋零。确实模平方中转动消去，余下的 $\|\mu(e^{i\sigma Rp x})Z\|^2$ 是从每份位置律抽样两次所得位置差的 Fourier 变换，以 $Z$ 的平方测度混合。两次精确重合的权为零，故对 $p$ 积分后由支配收敛即得。因 (3) 给该向量一次积分的一致导数界，实际有
$$
                  \int_0^\infty 2l A_p(l)\,dl\longrightarrow0
                        \qquad\text{对每个 }p>0 .                  \tag{5}
$$
这同时给 $\|\mu(e^{i\sigma Rp x})Z\|\to0$。亦可用 06 [相位零集 (1)](../../../20261211-c4-06-exterior-response/scalar/atom.md)。

## 去掉积分项

声称 (3) 右边末项在 $L^2(2l\,dl)$ 趋零。关键在 $P_l$ 随 $R$ 变化。把 (3) 按 $2l\,dl$ 积分，用 $A_p(s)$ 支在 $L\le s$、$L=R\Lambda$，结合 (5)，得
$$
          \int_0^\infty e^{-as}(2s-a(s^2-L^2))A_p(s)\,ds\to0
                                \qquad (a>0).                       \tag{6}
$$
在这个积分里 $L^2$ 的使用限在相应的有界谱段。

给定任意单位球向量列 $u_R$，令 $E_R(dt)$ 表 $L$ 的谱测度。在 $s>0,\ 0\le t\le s$ 上取复测度
$$
                  d\omega_R(s,t)=ds\,\langle u_R,E_R(dt)A_p(s)\rangle .
$$
它们在紧集上有共同的总变差上盖。对 Borel 带 $D_s\subset[0,s]$ 有
$$
      \int_{\{t\in D_s\}} |h(s)|\,d|\omega_R|(s,t)
      \le \frac{\sqrt{B/2}}p
             \left(\int_0^\infty |h(s)|^2
                      \|E_R(D_s)u_R\|^2\frac{ds}{2s}\right)^{1/2}.
                                                                    \tag{7}
$$
这是先在谱上用 Cauchy 再在 $s$ 上使用。取任一局部弱极限 $\omega$。在 $s$ 的正紧段内取 $s-\delta\le t\le s$，右边对 $h=1$ 是 $O(\sqrt\delta)$，因为先固定 $t$ 后 $s$ 的区间至多长 $\delta$。因此极限在 $s=t$ 没有质量。

在 (6) 测试 $g(L)u_R$，$g$ 为任意连续有界函数。由 (7)，核在 $s=0$ 有一次零点，在无穷端指数衰减，两端一致可去。于是
$$
                 \int g(t)\,\partial_s\big[(s^2-t^2)e^{-as}\big]
                                                    d\omega(s,t)=0 .
$$
此处吸收了 $g$ 的共轭。可将 $e^{-as}$ 换成任意 $\phi\in C_c^\infty(0,\infty)$。例如令 $z=e^{-s}$，在 $[0,1]$ 上把 $\phi(-\log z)/z$ 连同一次导数用多项式一致逼近，再乘回 $z$，误差及一阶导数由任意小常数乘 $e^{-s}$ 上盖。由张量测试的稠密性，在 $s>t\ge0$ 内以 $s^2-t^2$ 除测试函数即知 $\partial_s\omega=0$。允许测试碰 $t=0$。具体对任一连续紧支 $g(t)$，在 $s>\sup\operatorname{supp}g$ 上，对 $g$ 积出的测度为常数乘 $ds$。用 (7) 于 $s\in[A,2A]$ 有与 $A$ 无关的总变差上盖，迫使常数为零。这样的矩形覆盖开域，故 $\omega=0$。

因此对每个 $l>0$，$\int_l^\infty e^{-as}A_p(s)ds\to0$ 于普通范数。若相反，取 $u_R$ 为相应归一向量后再取局部弱极限，会与 $\omega=0$ 冲突。指示截断可按 (7) 以连续函数逼近，无穷尾同理。用 (4) 作支配即得所称积分项的二次小量。

## 从对角反演

固定 $p_0>0$。对任意 $p>p_0$ 由 (3) 有
$$
     A_p^\sigma(l)=\frac p{p_0}e^{-(p-p_0)l}A_{p_0}^\sigma(l)+o(1)
                                \qquad\text{于 }L^2(2l\,dl) .
$$
于是正测度 $2l\|A_{p_0}^+(l)\|^2dl$ 在参数 $2(p-p_0)$ 的 Laplace 变换趋于 $B p_0^2/(2p^4)$。总质量恰为 $B/(2p_0^2)$。故其弱极限是
$$
                     \frac{4B}3 p_0^2 l^3 e^{-2p_0 l}\,dl ,
$$
可在 $[0,\infty]$ 上取极限后用 Laplace 唯一性及总量验证。另一符号有同样结果。交叉测度的总变差被这两份正测度的平均控制，故可取子列使交叉测度的极限等于上式乘某个绝对值至多一的实函数 $\gamma$。

再用同一近似于 $p,r>p_0$，得 (1) 首行及 (2)。令 $p_0$ 沿可数正列趋零，交叉极限按 Laplace 唯一性在各步相容，$B=0$ 时直接取 $\gamma=0$。参数的局部光滑收敛用 (3) 后的各阶界。由[截断稿 (1)](front.md#两个公式)第二式可得 (1) 次行，越过 $p=r$ 时用二阶带积分余项的 Taylor 公式。特别是 $\langle Z_q,\nu(-q)Z\rangle\to B/4$。这与[投影稿 (4)](projection.md#推出投影)中的 $\langle Z_q,\nu(q)Z\rangle$ 符号相反，未据此确定剪切谱的次项。
