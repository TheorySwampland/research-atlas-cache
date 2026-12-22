# 原轴平方泡对带号弦差的加权上界

设 $q(j)=\langle\sigma_0\sigma_{je_1}\rangle_{\beta_c}^{\rm f}$，$B_R=\sum_{\lVert z\rVert_\infty\le R}\langle\sigma_0\sigma_z\rangle^2$。本文估计题设的带号部分和 $E(n)=-\sum_{j=2}^n(\log j)c_j/j$。记 $t=\log R$，$K=\tfrac12\log 2\log(3/2)$，$p_*=\liminf[-\log q(n)]/\log n$。用下文仅含原轴整数两点的几何平均构造递增的 $S(t)$，使 $e^{S(t)}\asymp B_{e^t}$。对 $t_0=\log 3$、$T>t_0$ 置

$$
 \mathcal M(T)=\frac1{S(T)}\int_{t_0}^T E(\lfloor e^t\rfloor)\,dS(t).
$$

仅用已发表的原格单调性、正转移与临界幂界，就有

$$
 \mathcal M(T)\le \frac K4 S(T)+C,\qquad
 \limsup_{T\to\infty}\frac{\mathcal M(T)}T
      \le \frac K6(3-2p_*).                                      \tag{1}
$$

在 $p_*=3/2$ 分支，这给每个充分大截止的 $o(\log R)$ 单侧平均上界。反过来，若左侧上极限为 $h>0$，则 $p_*\le 3/2-3h/K$，接用仓内严格幂分支的四点定理就得到非高斯子列。下文另用仓内电流的矩估计，在 $B_R=(\log R)^{1+o(1)}$ 时给出比 $\log\log R$ 更小的单侧平均界，以及相对 $\log(B_R/\log R)$ 的负向偏差。这些是按指定原格权重的结论，逐个截止 $E(n)$ 的全尺度上界仍待证明。[原两点界与平方泡发散，定理 1.3、1.8 及式 (1.42)](https://arxiv.org/html/2404.05700v2#S1.SS2.SSS3) · [严格幂分支的分离四窗](../20261205-four-source-bubble/four-point.md)

## 原轴整数读数给出的权重

令 $d=\log3$、$b=\log2$、$\theta=b/d$，取三角核 $k(u)=(1-\theta)u$ 于 $[0,b]$，$k(u)=\theta(d-u)$ 于 $[b,d]$，其余为零。它的积分为 $K$。用 $f(t)=\log q(\lfloor e^t\rfloor)$ 定义

$$
 \begin{aligned}
 W(t)&=K^{-1}\int_0^d k(u)\,[f(t+u)+\tfrac32(t+u)]\,du,\\
 a(t)&=e^{2W(t)},\qquad J(t)=1+\int_{t_0}^t a(v)\,dv,\\
 S(t)&=\log J(t),\qquad z(t)=S'(t)=a(t)/J(t).
 \end{aligned}                                                       \tag{2}
$$

在半径 $r=e^t$，$a(t)$ 恰为 $6r^3$ 乘各 $q(j)^2$ 的加权几何平均，因为三角核的均值是 $(b+d)/3$。$q(j)^2$ 的权恰为 $K^{-1}\int_{[0,d]\cap[\log j-t,\log(j+1)-t)} k(u)du$，只需 $\lfloor r\rfloor\le j\le\lfloor3r\rfloor$。取 $T=\log(N+1)$ 时，$S(T)\mathcal M(T)$ 恰为 $\sum_{n=3}^N E(n)[S(\log(n+1))-S(\log n)]$，各系数正且可由有限个整数轴值决定。

写 $J_a(r)=\int_0^r v^2q(\lfloor v\rfloor)^2dv$、$z_a(t)=e^{3t}q(\lfloor e^t\rfloor)^2/J_a(e^t)$。由 $q$ 非增，$a(t)$ 介于 $c r^3q(\lfloor3r\rfloor)^2$ 与 $C r^3q(\lfloor r\rfloor)^2$ 之间。在下界中换元 $v=3r$，在有限起段调整常数，得到

$$
 J(t)\asymp J_a(e^t)\asymp B_{e^t},\qquad
          c z_a(t+d)\le z(t)\le C z_a(t)\le C.                       \tag{3}
$$

中间的泡比较来自 MMS 的 $q(\lVert y\rVert_1)\le G(y)\le q(\lVert y\rVert_\infty)$ 与立方壳计数。两端的 $z$ 比较分别用 $J_a(3r)\ge J_a(r)$ 和 $J_a(r)\ge r^3q(\lfloor r\rfloor)^2/3$。因此后文传递非负二阶矩时，只须将半径向外平移一个固定倍率。所有带号积分始终使用 (2) 中的 $dS$。[MMS 比较，§5.1](https://arxiv.org/html/1912.07973v4#S5.SS1)

## 保留符号的恒等式

令 $D(t)=(1-\theta)f(t)+\theta f(t+d)-f(t+b)$。三角核给 $W'$ 局部绝对连续且 $KW''=D$ 几乎处处。原轴正转移使 $q(j)$ 对数凸。于是 $\log[q(j)/q(j+1)]$ 非负、非增，且至多为 $C(1+\log j)/j$，后者由从 $\lfloor j/2\rfloor$ 到 $j$ 的斜率和及 $q(j)\ge c j^{-2}$ 得到。在 $t\in[\log n,\log(n+1))$，$2e^t,3e^t$ 取整与 $2n,3n$ 各相差至多二，故 $D(t)=c_n+O((1+\log n)/n)$。用 $(\log n)/n$ 代替该单元上 $t\,dt$ 的积分，连同这项读数误差，每格至多花 $C(1+\log n)^2/n^2$。对 $(W-tW')'=-tD/K$ 积分，并把分格误差求到无穷以固定常数，得某个 $C_0$ 使

$$
 E(\lfloor e^t\rfloor)=C_0+K[W(t)-tW'(t)]+O((1+t)^2e^{-t}).          \tag{4}
$$

最后一个不完整单元亦在该余项内。这个版本在三角平均中直接读取轴向格点，无需非整数格距的转移插值。[正轴转移表示，附录 A.3](https://arxiv.org/html/1912.07973v4#A1.SS3) · [同一三角核及部分和的分格](endpoint-cost.md)

令 $\Psi(x)=x-1-\log x\ge0$。存在一个随 $T\to\infty$ 有有限极限的余项 $O(1)$，使

$$
 \frac2K\int_{t_0}^T [E(\lfloor e^t\rfloor)-C_0]dS(t)
     +Tz(T)+\int_{t_0}^T\Psi(tz(t))\,dS(t)
      =\int_{t_0}^T\log\!\frac{J(t)}{t}\,dS(t)+O(1).                \tag{5}
$$

由 (2)，$z'=2W'z-z^2$，$2W=\log z+S$。在 (4) 乘 $2z/K$，对 $-tz'$ 分部积分即可得 (5)。余项由固定初端和 $\int_{t_0}^T O((1+t)^2e^{-t})z(t)dt$ 组成，(3) 给绝对收敛。也可先保留 $\int tz^2dt$，这时右侧出现 $\int (S+\log z+1)dS$。因 $\log z\le C$、$S(t_0)=0$、$S(T)\to\infty$，舍去非负的 $Tz(T)$ 与 $\int tz^2dt$ 即得 (1) 首式于充分大 $T$。靠近固定初端时可直接用 $\mathcal M(T)$ 的有界性调整常数。$S(T)\to\infty$ 已由原格 $B_R\gtrsim\sqrt{\log R}$ 和 (3) 保证。[Duminil-Copin–Panis，式 (1.42)](https://arxiv.org/html/2404.05700v2#S1.SS2.SSS3)

最后 $\limsup S(T)/T=3-2p_*$。上界用 $q(n)\le n^{-p_*+\varepsilon}$ 的全尾界在 $J_a$ 中逐幂积分，再送 $\varepsilon\downarrow0$。下界沿实现 $p_*$ 的整数半径用 $J_a(R)\ge R^3q(R)^2/3$。这里 $p_*\le3/2$ 也由已发表的泡发散和 MMS 得到，否则 $J_a(\infty)<\infty$。要得到 (1) 第二式的系数，固定 $h_T=S(T)/T$，在上面的 $\int tz^2dt$ 中配方。由 $\int tz\,dt=TS(T)-\int S(t)dt$，得每个充分大截止的额外上界

$$
 \mathcal M(T)+\frac K{2S(T)}\int_{t_0}^T t[z(t)-h_T]^2dt
 \le C+\frac K2\left[\frac2T\int_{t_0}^T\log B_{e^t}\,dt-\log B_{e^T}\right].  \tag{5a}
$$

先用 $S(t)$ 替代右端的 $\log B_{e^t}$ 时，展开平方还在右侧留下 $-Kh_T^2t_0^2/[4S(T)]$，可舍去。(3) 使右端换回实际立方平方泡只花 $O(1)$。令 $\kappa=3-2p_*$，则 $(2/T^2)\int_{t_0}^T S(t)dt\le\kappa+o(1)$。沿任一 $h_T\to h_0$ 的列，(1) 首式和 (5a) 共同给 $\limsup \mathcal M(T)/T\le K\min(h_0/4,(\kappa-h_0)/2)\le K\kappa/6$。这证明 (1)。若实际平方泡具有任一确定的多项式指数，即 $\log B_R/\log R$ 有极限，(5a) 直接给 $\limsup\mathcal M(T)/T\le0$。反过来，若该带号平均的上极限 $h>0$，则 $\log B_R/\log R$ 的上、下极限之差还至少为 $2h/K$。

## 原电流对集中增长的额外约束

取 $U=\log T$、$F(T)=\log^+(J(T)/T)$。仓内多环电流稿给所有充分大 $X$ 上的轴平方泡矩界。按该稿式 (1) 取二阶，$X=e^T$，其变量为 $u=\log t$、$x_a(u)=t z_a(t)$。其 $4\pi$ 系数在 $z_a$ 的分子、分母中抵消，在 $F$ 中至多带来固定加数。由 (3) 的下界，$\int_{t_0}^T tz(t)^2dt\ge c\int_{t_0+d}^T v z_a(v)^2dv$ 于充分大 $T$，右边等于对应的 $x_a^2du$ 积分乘 $c$。略去的初段有限。再用 $\Psi(x)\ge x/2-C$，得到

$$
 \int_{t_0}^T\Psi(tz(t))\,dS(t)
    \ge \frac{cU^2}{1+\log U+F(T)}-C(1+S(T)).                       \tag{6}
$$

此步使用的是原模型 $B_R\gtrsim\log R$ 及其固定阈值增长环的计数上盖，两者沿用仓内随机电流证明的状态。(5) 本身只用了前两节的输入。[原轴二阶矩界，式 (1)–(2)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-two-point-renormalization/work/axial-bubble-budget.md) · [原格多环计数，式 (1)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-lorentzian/work/bubble-amplitude-budget.md)

若 $B_R=(\log R)^{1+o(1)}$，则 $S(T)\sim U$、$F(T)=o(U)$。先单用 (5) 和 $\log(J(t)/t)=o(\log t)$，已有 $\limsup\mathcal M(T)/\log T\le0$。再用 (6) 与 (3) 中 $\log J(t)-\log B_{e^t}=O(1)$，得到更强的每截止估计

$$
 \frac{1}{S(T)}\int_{t_0}^T
 \left[E(\lfloor e^t\rfloor)-\frac K2\log\!\frac{B_{e^t}}{t}\right]dS(t)
    \le C-\frac{cU}{1+\log U+F(T)}\longrightarrow-\infty.             \tag{7}
$$

特别有一列原整数半径 $n\to\infty$ 使 $E(n)-(K/2)\log(B_n/\log n)\to-\infty$。这里 $B_{e^t}=B_{\lfloor e^t\rfloor}$，而单元内 $\log t-\log\log\lfloor e^t\rfloor=o(1)$。(7) 给出实际带号和在某些半径上可以省下的量，其权仍是三距离平均确定的 $dS$。要以原立方平方泡自身的增量 $d\log B_{e^t}$ 直接平均 $E$，还需控制两种权重与 $E$ 同时变化的误差。
