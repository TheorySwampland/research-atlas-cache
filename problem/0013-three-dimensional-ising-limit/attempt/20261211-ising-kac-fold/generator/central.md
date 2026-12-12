# 全部首项为一时的短长度与质心窗

Lacia，逐枚题定三维最近邻 Ising 的实际磁切线。本文给 [t16w 红外测试 (2)–(4)][residue] 一个加强。只需位置谱没有零点原子，能取统一的发散和额外的对数位置分辨率。以下为条件结论，保留所引上游的候选状态。

## 前提

用 [02 所有倍率 (1)–(3)][coeff]、[t16w 磁谱与余弦支撑 (1)–(2)][scalar]和 [02 变动切线的弱位置读数 (1)][weak]。$K$ 是任一非空紧伸缩不变集，$Y\in K$，$Y^{[q]}$ 按 02 的单位约定。写
$$
   n_Y(L)=K_Y(1/L)/L,\qquad h_Y(L)=\sqrt{n_Y(L)},\qquad
   \Phi=J1,\quad V=J[(1+m^2)^{-1}].
$$
$m$ 是输入磁质量，$M$ 是全输出质量，$J$ 交织二者，$\Phi$ 只在质量带或负图使用。$A_q=\mu(\cos qx)$，$\mu$ 是增广网内部位置的交换算子值概率测度，质心为零，$\Lambda^2=\mu(x^2)$。采用 $b>0$ 上的 $\mu(\{0\})=0$，可由 [06 位置零集 (2)][atom] 和 t16w [零长度排除][exclude]取得。

假设 $K$ 上全部等虚度首项为一，
$$
                     c_j(Y)=1\qquad(j=1,2,\ldots).
                                                                    \tag{A}
$$
另假设以下低质量余项，对某个**共同** $\eta>0$、任意实紧段 $I\Subset(0,\infty)$、$0<u\le1$ 成立，
$$
 \sup_{Y\in K,\ d\in I}
 \frac{\|\mathbf1_{M\le u}
   ( A_1 J[(1+m^2/d)^{-1}]-\Phi )\|}{h_Y(u)}
       \le C_I u^\eta .                                             \tag{B}
$$
这取 [07 全正虚度 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/pole/sector.md)的候选结论，含 [07 固定虚度 (1)][ratio]、[本端截断 (1)–(6)](cut.md)、[08 半圈 (1)–(5)][cross]、[07 四分之一圈][diamond]等前提。若先给最优投影余项，则按[复参数带 (1)](lens.md)的逐倍求和及局部全纯性得到首项函数。由 (A) 在一处 Taylor 展开，解析唯一性沿正轴给出 (B) 中的单位首项。仅采用已有 $d>1$ 的版本也能得到下文不带硬位置截断的一项结论。

## 结论

固定 $0<\gamma<1,\ B>0,\ a>0$。取 $0<r<e^{-1}$，$N=\log(1/r)$，定义概率乘子
$$
 D_r=\mu\left(\mathbf1_{\{|x|\le ar\}}
                  \exp[-B(N|x|/r)^\gamma]\right),\qquad
                     Q_r=\mathbf1_{\Lambda\le r}.
$$
对任一 $s>\delta_+=\beta-1/2$，可取常数 $c>0$ 和趋于零的 $\varepsilon(r)$，使对每枚 $Y$ 和任意 $W\in\operatorname{Dom}(1+M)^s$ 有
$$
 \boxed{\quad
   |\langle W,\Phi\rangle|
        \le \varepsilon(r) h_Y(1/r)
                   \| Q_r D_r^{p/2} W\|+
                 C r^c \|(1+M)^s W\|,\qquad 0\le p<2 .
 \quad}                                                             \tag{1}
$$
常数与 $\varepsilon$ 可依赖所定参数和 $p$。若 $p=2$，第一项系数 $\varepsilon$ 可换成常数。这里 $D_r^{p/2}$ 取在交换谱上，$p=0$ 直接取一。特别是对上述图一致有界且磁源配对的模有正下界的任意一族，有
$$
 \boxed{\quad
    \inf_{Y,W} n_Y(1/r)\,
           \langle W,Q_r D_r^p W\rangle\ \longrightarrow+\infty
                         \qquad(0\le p<2) .
 \quad}                                                             \tag{2}
$$
取 $W=V$ 即可，这时可用 $s=1$。也可取 Gaussian，或 02 [磁权概率][weight] 上的相同波。后一情形若 $K$ 包含该概率的支撑、磁权维数为 $1/2+\delta$，用 $1/n_Y(1/r)$ 的积分下界 $r^{2\delta}$（由 Jensen）可得直积分上的
$$
   r^{-2\delta}\int \langle V,Q_r D_r^p V\rangle\,d\pi(Y)
                                      \longrightarrow+\infty .
                                                                    \tag{3}
$$
(1) 对带角重数的**任意**试腿同样成立。在应用中只要在某一条列、某一族上给出 (2) 左边有界，即可否定 (A)。未给出这一上盖。

## 固定分母的等比级数

先证存在仅依赖 $s,\eta$ 和共同滑动幂的 $\epsilon>0,\ C_0>1$，使每个固定 $Q>0$ 在 $q\in[Q,2Q]$、$j\ge1$、$0<u\le1$ 时均有
$$
      \|\mathbf1_{M\le u}
        (A_q J[(1+m^2)^{-j}]-\Phi)\|
                \le C_Q C_0^j h_Y(u)u^\epsilon .                    \tag{4}
$$
常数 $C_Q$ 可随 $Q$ 任意增长，关键是 $C_0$ 独立于 $Q$。由单位换元，在 $z\in[-1/2,1/2]$ 对
$$
     A_q J[(1-z+m^2)^{-1}]-(1-z)^{-1}\Phi
$$
使用 (B) 的 $d=(1-z)/q^2$，得投影界 $C_Q h_Y(u)u^\eta$。$u>q$ 时可用有界性和 $u\ge Q$。在 $|z|\le3/4$ 普通带范数有共同常数上盖，因 $\rho_Y([0,L])\le C n_Y(L)$ 及共同滑动幂。除以 $h_Y(u)$ 后后者至多 $C u^{-\delta_+}$。在开圆盘去掉 $[-1/2,1/2]$ 后对范数取对数用两常数定理，取足够小的定半径 $r_0>0$，$|z|\le r_0$ 上所得余幂可取 $\epsilon=\eta/2$。确实圆心在缝的内点，外圆的调和测度在那里为零且连续，可直接用上下半圆盘的比较。Cauchy 公式给 (4)，$C_0$ 可取 $r_0^{-1}$。

## 宽度为阶数倒数的质量窗

$n$ 为正整数，令
$$
    y=(1+m^2)^{-1},\qquad
    f_n(m)=\frac{\sin^2(n\arctan m)}{n^2m^2}
       =\frac{y}{n^2}\, U_{n-1}(\sqrt y)^2,\qquad f_n(0)=1 ,
$$
$U_k$ 为第二类 Chebyshev 多项式。右式为无常数项的 $y$ 多项式，次数为 $n$，系数绝对值和至多 $9^n$，由 $U_{k+1}(x)=2xU_k(x)-U_{k-1}(x)$ 递推。$0\le f_n(m)\le \min(1,(nm)^{-2})$。因此 $w_n=J f_n$ 满足
$$
 \begin{aligned}
       \|w_n\|&\le C h_Y(1/n),\\
       \|\mathbf1_{M\le u}(A_q w_n-\Phi)\|
           &\le C_Q(9 C_0)^n h_Y(u)u^\epsilon,\qquad 0<u\le1 .
 \end{aligned}                                                      \tag{5}
$$
后一式也适用于 $A_q$ 按 $[Q,2Q]$ 上任意概率平均。第一式用质量累计界在 $m\le1/n$ 及其上二幂段求和。

此外存在共同常数 $C_1,C_2,c_1>0$ 使
$$
            \|\mathbf1_{\Lambda>R}w_n\|
                   \le C_1 e^{C_2 n-c_1 R}\qquad(R\ge2).             \tag{6}
$$
事实上 $y^j$ 是双侧 Laplace 概率密度 $\ell(v)=e^{-|v|}/2$ 的 $j$ 次卷积的 Fourier 变换。$\ell,\ell'$ 及分布 $\ell''=\ell-\delta_0$ 均有 $e^{|v|/2}$ 加权有限全变差。把 $\ell^{*j}$ 乘支于 $[-R,R]$、在 $[-R/2,R/2]$ 为一的偶光滑窗，所删部分及其二阶导数的一次范数至多 $C^j e^{-R/4}$。故变换误差至多 $C^j e^{-R/4}/(1+m^2)$。保留部分的变换经小偶光滑卷积逼近后用[余弦支撑 (2)][scalar]，在磁范数极限仍支于 $\Lambda\le R$，近似窗取内缩余量即可。与系数上盖合并得 (6)。

## 把磁源换成窄窗

以下 $t\in(0,1)$，$X=Y^{[1/t]}$。在 $X$ 上先作 (5) 和 (6)，再换到 $Y=X^{[t]}$。换元把磁波 $J_X f(m)$ 送至 $h_X(t)J_Y f(tm)$，$\Lambda_X$ 与 $x_X$ 分别送至 $\Lambda_Y/t,x_Y/t$，而 $M_X$ 送至 $t M_Y$。记
$$
       n=\lfloor c_2\log(1/r)\rfloor,\quad
       R=C_3\log(1/r),\quad t=r/R,\quad
       Z_r=J_Y[f_n(tm)] .
$$
先定 $c_2>0$ 充分小，再定 $C_3$ 充分大，均与 $Q$ 无关。由 (5) 首式
$$
          \|Z_r\|\le C h_Y(1/(nt))\le C' h_Y(1/r).
$$
(6) 给 $\|(1-Q_r) Z_r\|\le C r^2$，因 $h_X(t)^{-1}\le C t^{-\delta_+}$。对 $q\in[Q,2Q]$ 有
$$
 \boxed{\quad
        \|(1+M)^{-s}(A_{q/t} Z_r-\Phi)\|\le C_Q r^{c}.
 \quad}                                                             \tag{7}
$$
确实在 $1\le L\le t^{-1}$ 的输出带用 (5) 给
$C_Q(9 C_0)^n h_Y(L)(tL)^\epsilon$。先减小 $\epsilon$ 使 $\delta_++\epsilon<s$，再选 $c_2$ 使 $(9 C_0)^n\le r^{-\epsilon/2}$。对 $1\le L\le t^{-1}$ 的二幂段及首段 $M\le1$ 求和即得该部分的严格幂。其上的 $Z_r$ 项用 $t^s\|Z_r\|$，$\Phi$ 项用 $O(t^{s-\delta_+})$，得 (7)。

## 横向频率平均

写 $\operatorname{sinc}(z)=\sin z/z$，在零处取一。取支于 $[-1/8,1/8]$ 的对称概率，其特征函数 $\phi$ 满足
$$
             |\phi(z)|\le C_\gamma e^{-c_\gamma |z|^\gamma}
                                   \qquad (z\in\mathbb R).
$$
例如取独立的均匀变量，半宽依次为 $c j^{-1/\gamma}$，和不超过 $1/8$。特征函数为各个 sinc 的乘积。若 $|z|$ 充分大，至少 $c'|z|^\gamma$ 个因子的自变量模大于二，得上盖。

固定大整数 $J_r=\lceil C_4 N\rceil$，考虑
$$
       G_r(x)=\cos(3Qx/(2t))\,\phi(Qx/t)
                   \operatorname{sinc}\big(Qx/(8J_rt)\big)^{J_r}.
$$
这是 $\cos(qx/t)$ 按 $q\in[Q,2Q]$ 的一份概率平均，因两侧展宽各至多 $Q/8$。先选 $C_4$ 使 $2^{-J_r}\le r^4$，再选固定 $Q$ 使
$$
      Qa C_3\ge 16(C_4+1),\qquad c_\gamma(Q C_3)^\gamma\ge B .
$$
于是 $|x|\ge ar$ 时最后因子的自变量模至少二，而所有 $x$ 上都有所需的首个指数上盖。若 $d_r(x)$ 是 $D_r$ 中的测试，得到
$$
       G_r=G_r^{\rm in}+G_r^{\rm out},\qquad
   |G_r^{\rm in}|\le C_\gamma d_r,\qquad |G_r^{\rm out}|\le r^4 ,
$$
分割点为 $ar$。由 (7)、$Q_r$ 与位置强交换以及 (6) 之后的范数估计，得到
$$
   \left\|(1+M)^{-s}
        \big(Q_r\mu(G_r^{\rm in}) Z_r-\Phi\big)\right\|\le C r^{c}.  \tag{8}
$$
对长度及位置两处删尾只用普通范数，无须 $Q_r$ 或尖位置窗保持质量图。

## 在共同位置谱上取权

有 $|\mu(G_r^{\rm in})|\le C_\gamma D_r$。因此 (8) 中的主波与 $W$ 配对后至多
$$
           C_\gamma \|Q_r D_r^{p/2} W\|\,
                              \| D_r^{1-p/2} Z_r\| .                \tag{9}
$$
$p=2$ 用 $Z_r$ 的普通范数。对 $p<2$，最后一项为 $o(h_Y(1/r))$，对 $Y$ 一致。确实换至 $Y^{[1/r]}$ 的单位后，除以 $h_Y(1/r)$ 的磁波变为
$$
       J\big[f_n(m/R)\big]\ \longrightarrow\
                    J\left[\operatorname{sinc}(c_2 m/C_3)^2\right]
$$
于任一切线收敛列的强意义。质量函数在紧片一致收敛，尾有共同 $C/(1+m^2)$ 上盖，用磁质量上盖及 [02 公共测试][weak] 即可，再张量一份固定离零外波。换元后的 $D_r$ 至多
$\mu(\exp[-B(N|x|)^\gamma])$，这里 $x$ 已在新单位。对任一固定 $N_0$ 先以 $N_0\le N$ 代替，保留一个固定有界连续测试。由 [02 (1)][weak]，该乘子的期望随列收敛。再令 $N_0\to\infty$，极限切线的 $\mu(\{0\})=0$，故期望趋零。该正收缩的任意固定正次幂也如此，用谱分层或 Hölder 即可。切线紧性给出一致小量，(9) 证毕。

## 只假设大于一的虚度

若只在每枚 $I\Subset(1,\infty)$ 上给 (B)，可取 $Q=1/4$ 并把 (4) 中的 $z$ 段照旧保留。横频平均只取 $\cos(3Qx/(2t))\,\phi(Qx/t)$，得到 $D_r=\mu(\exp[-B_0(N|x|/r)^\gamma])$ 的 (1)–(3)，某个 $B_0>0$ 固定。将 $C_3$ 事先取得足够大还容许任一固定 $B_0$。此处没有附加 $|x|\le ar$ 的锐限制。完整正虚度版允许先固定长度参数与质量窗，再增加 $Q$。

[residue]: ../../20261211-conformal-locality/light/residue.md
[coeff]: ../../20261211-ising-c4-02-entropy/front/coefficient.md
[scalar]: ../../20261211-conformal-locality/light/scalar.md
[weak]: ../../20261211-ising-c4-02-entropy/infinite/weak.md
[atom]: ../../20261211-c4-06-exterior-response/scalar/atom.md
[exclude]: ../../20261211-conformal-locality/midpoint/exclude.md
[ratio]: ../../20261211-ising-c4-07-radial-comparison/pole/ratio.md
[cross]: ../../20261211-ising-c4-08-even-spectrum/screen/cross.md
[diamond]: ../../20261211-ising-c4-07-radial-comparison/pole/diamond.md
[weight]: ../../20261211-ising-c4-02-entropy/weight.md
