# 固定宽环能从旧平方和领到多少

写 $p=3/2$，$g(s)=G(se_1)$，$A(s)=s^p g(s)$，$Q_s=\{x\in\mathbb Z^3:\|x\|_\infty\le s\}$，$B_s=\sum_{x\in Q_s}G(x)^2$。半径取整数，非整数下标向下取整。这里区分两种入口。整数记录满足所有 $1\le s\le R$ 的 $A(s)\le A(R)$。二幂记录 $R=2^n$ 只要求对 $s=1,2,\ldots,2^n$ 中的二的幂成立。由 $g$ 单调，二幂记录仍给 $\max_{s\le R} A(s)\le 2^p A(R)$。

## 固定倍率里可用的标记权

原证明给共同访问点 $v$ 的权是 $1/B_{\|v\|_\infty}$。若 $K=2^L$，定义

$$
\Theta(R,K)=\sum_{R<s\le KR}\frac{B_s-B_{s-1}}{B_s},\qquad
M(R,K)=\max_{0\le i\le L}A(2^iR).
$$

轴比较 $g(\|x\|_1)\le G(x)\le g(\|x\|_\infty)$ 给每个二幂壳 $\sum_{s<\|x\|_\infty\le 2s}G(x)^2\le C A(s)^2$。因此

$$
0\le \Theta(R,K)\le\log\frac{B_{KR}}{B_R}
\le\log\!\left(1+\frac{CL\,M(R,K)^2}{B_R}\right). \tag{B1}
$$

在尚无出口的块内 $M(R,K)\le(1+\eta)A(R)$。若入口以前已经积有远多于 $A(R)^2$ 的平方和，固定个壳的可用权便很小。原文用两条远腿的比值都接近一，把 $\Theta$ 认作加权交点数的近似均值。对相距 $R$ 或 $2R$ 的两枚原源，这个远端假设还须另外验证。(B1) 本身只估计权的总预算。[原标记环](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-lorentzian/work/marked-bubble-annulus.md) · [加权一访、两访及近对的行和](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-lorentzian/work/bubble-weighted-intersection.md) · [MMS 比较，命题 5.1](https://arxiv.org/html/1912.07973v4#S5.SS1)

重置为入口振幅也会改变二阶估计。例如在 $R<\|v\|_\infty\le2R$ 内取 $v=(\lfloor 3R/2\rfloor,0,0)$。环内二访上界中的平方核有

$$
\frac{1}{A(R)^2}\sum_{w\,:\,\|w-v\|_\infty\le R/8}G(v-w)^2
=\frac{B_{\lfloor R/8\rfloor}}{A(R)^2}
\ge c\,\frac{B_R}{A(R)^2}. \tag{B2}
$$

最后一步把外部各点用 $g(\lfloor R/8\rfloor)$ 上盖，内部 $\ell^1$ 球有至少 $cR^3$ 枚点达到同一下盖。将权改成 $1/(B_{\|w\|_\infty}-B_R)$ 时，在无出口块内分母至多 $C(1+\eta)^2A(R)^2$，这个行和依旧出现。(B2) 指明旧二访证明在哪一项失去统一常数，没有声称真实交点方差本身具有该下界。原方法从中环外缘 $b$ 跳到 $b^D$，$D>1$ 固定。若 $R\le b$ 且保护后还在 $[R,2^L R]$，必须有 $L\ge (D-1)\log_2 R$。固定 $L$ 的晚入口连下一环的起点都容不下。

## 所有固定宽块的累计预算

记 $\mathcal B_n=B_{2^n}$，$p_*=\liminf_{s\to\infty}[-\log g(s)]/\log s$。对 $\|x\|_1\le R$ 作下盖，或对 $\|x\|_\infty=s$ 作上盖，分别得到 $B_R\ge c R^3 g(R)^2$ 和 $B_R\le 1+C\sum_{s\le R}s^2g(s)^2$。对后一式使用任意 $\epsilon>0$ 下充分大 $s$ 的 $g(s)\le s^{-p_*+\epsilon}$，便有

$$
\limsup_{R\to\infty}\frac{\log B_R}{\log R}=\max(0,3-2p_*). \tag{B3}
$$

单调性允许在左侧只取二幂。特别地，在端点 $p_*=p$ 上，$\log\mathcal B_N=o(N)$。对 $\log(\mathcal B_{n+L}/\mathcal B_n)$ 在 $0\le n<N$ 求和，每个单步增量最多被收取 $L$ 次。还有 $A(2^n)^2\le C(\mathcal B_n-\mathcal B_{n-3})$，只须数 $2^n/8<\|x\|_\infty\le 2^n/4$ 的点。再用 $1-u\le-\log u$，得

$$
\sum_{n<N}\Theta(2^n,2^L)\le L\log\mathcal B_{N+L},\qquad
\sum_{n<N}\frac{A(2^n)^2}{\mathcal B_n}\le C+C\log\mathcal B_N . \tag{B4}
$$

在端点，对于每个固定 $L$ 和 $a>0$，两和中单项 $\ge a$ 的指标数都是 $o(N)$。这个密度结论没有指定记录所在的位置。反过来，一个足够的累计判据是 $\Theta(2^n,2^L)\ge a$ 的指标有正上密度 $\delta$。那样 (B3)–(B4) 直接给 $p_*\le p-\delta a/(2L\log 2)$。尚缺该正密度的下盖。

## 从一个二幂记录等到下一个

接用指定标记环研究稿的前缀峰下界。写 $M_n=\max_{i\le n}A(2^i)$，最大值从 $i=0$ 起取。把原稿的整数峰向下取至二幂至多损失 $2^p$，故对于充分大 $N$，

$$
\log(2+M_N)\ge c\sqrt{\log N\,\log\log N}-C . \tag{B5}
$$

给定二幂记录 $R=2^n$ 和固定 $\eta>0$，令 $n'$ 为首个 $i>n$ 满足 $A(2^i)\ge(1+\eta)A(R)$。取 $h=1+\log[2+(1+\eta)A(R)]$。存在只依赖 (B5) 的常数 $C_0$ 使

$$
1\le n'-n\le
\left\lceil\exp\!\left(\frac{C_0 h^2}{\log(2+h)}\right)\right\rceil-n,\qquad
1+\eta\le\frac{A(2^{n'})}{A(R)}\le2^p(1+\eta). \tag{B6}
$$

事实上把第一式中的绝对上界 $N=\lceil\exp(C_0h^2/\log(2+h))\rceil$ 代入 (B5)，下界严格超过 $\log[2+(1+\eta)A(R)]$。这也迫使 $N>n$。第二式的上界来自第一次越线前的值及 $g$ 单调。出口是同一种二幂记录，因而 (B6) 可以无界续用。从 $n=0$ 起反复取首次出口，若到指标 $N$ 已完成 $k$ 次，则 $M_N\le(1+\eta)A(1)[2^p(1+\eta)]^k$。由 (B5) 得 $k\ge c_\eta\sqrt{\log N\,\log\log N}-C_\eta$。这是已知峰高换算出的真实相对收益次数，其等待上界仍随入口峰高增长。[前缀峰原稿](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-lorentzian/work/marked-bubble-annulus.md) · [同题的二幂取整及前缀版本 (CB9)](../20261208-fast-decaying-interaction/clean-bulk-bound.md)

如果把窗口压到一次倍尺，仍能给无界的指定类型入口证明一个趋零的正下界。令 $\phi(n)=\sqrt{\log n\,\log\log n}$。由 (B5)，存在 $c_1>0$ 使无穷多个 $n$ 满足 $\log M_{n+1}-\log M_n\ge c_1[\phi(n+1)-\phi(n)]$，否则逐项相加会违反 (B5)。在每个这样的 $n$，$2^{n+1}$ 是新的严格记录，且

$$
A(2^n)\ge 2^{-p}M_n,\qquad
\log\frac{A(2^{n+1})}{A(2^n)}
\ge c_2\,\frac{\sqrt{\log\log n}}{n\sqrt{\log n}}. \tag{B7}
$$

入口条件的第一式来自 $A(2^n)\ge2^{-p}A(2^{n+1})$。已选出口符合这个入口振幅条件。证明没有限制从这个出口到下一个满足 (B7) 的指标要等多久。

若能把等待统一到 $n'-n\le L$ 并保持可再用的入口，从任一固定起点迭代即得 $p_*\le p-\log(1+\eta)/(L\log 2)$。允许各块涨落时，所需的弱版本是在同一条无界轨道上，对数净收益与总二幂步数之比有严格正的上极限。恒等式 $\sum_{i=n}^{m-1}\log[2^p g(2^{i+1})/g(2^i)]=\log[A(2^m)/A(2^n)]$ 说明一次跨很多步的成功应按所用的全部步数结算。
