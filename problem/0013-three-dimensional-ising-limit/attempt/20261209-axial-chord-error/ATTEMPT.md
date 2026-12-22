# 原格轴向三距离的带号弦差

* **目标**　固定三维最近邻、精确临界、零场无限自由态的 $p_*=3/2$，用原轴振幅 $A(r)=r^{3/2}q(r)$ 和同一尺度的磁路，直接取得方差归一磁化场的非高斯子列。
* **路线**　在振幅峰读取原三距离。用从 $1$ 到 $s$ 的整个振幅历史选择格盒，测量两组磁源电流在其中共享的站和键。
* **状态**　得到边际分支上的磁路估计和全高斯的必要尺度约束。原模型是否违反这些约束、从而已有非高斯子列，仍待证明。
* **结论**　在共同站出发，两组增广磁根沿两组都占据的键一起走到距离 $k$ 的概率有一致指数上界。若全体场子列均高斯，则发生概率趋零的相遇报告仍须承担固定比例的公共键分量均值。若这些分量数按 $\chi_R^2/R^3$ 归一后在一列普通样本律下一致可积，即在端点取得非高斯子列。

取 $\theta=\log 2/\log 3$，所有对数均为自然对数。记

$$
c_n=(1-\theta)\log q(n)+\theta\log q(3n)-\log q(2n),\qquad
E(N)=-\sum_{n=2}^{N}\frac{\log n}{n}c_n,\quad
P(N)=\sum_{n=2}^{N}\frac{\log n}{n}(-c_n)_+ .
$$

记 $p_*=\liminf[-\log q(n)]/\log n$、$Q_R=[-R,R]^3\cap\mathbb Z^3$、$\chi_R=\sum_{Q_R}G$、$B_R=\sum_{Q_R}G^2$。两次前序计算保留在后面。以下手稿形式的模型输入仍待独立复核。

## 固定端点上的磁路

选一枚固定非负光滑体窗 $f$，记 $d_R=-\kappa_4(M_R(f))/\operatorname{Var}(M_R(f))^2$。每组独立抽一条两源电流和一份真空电流，两端按该体窗的实际两点取样。以 $K_i$ 记加真空的完整源分量，$S_i$ 记只看有源色时的源分量。把 $K_1\cap K_2$ 中同时属于两组的实际格键连起来，$M$ 数触及 $Q_R$ 的不同公共键分量，孤立共站各算一个。设 $J_R=\chi_R^2/R^3$、$Y_R=M/J_R$、$D=\{S_1\cap K_2\ne\varnothing\}$。在**未按相遇或共站作偏置**的原电流报告下有

$$
 c\le E Y_R\le C,\qquad d_R/2\le \Pr(D)\le d_R,\qquad E[Y_R\mathbf1_D]\ge c .
$$

因此 $d_R\to0$ 要求分量数的均值有固定份额逃到任意高的尾部。证明中给定一个共同站，两组磁根共享的连通键段半径有一致指数尾。若在一列记录上能把其中正常数的均值保留在一个固定 $Y_R$ 截断以下，原宽窗即有正常数四点缺口。公共键半径的指数上界用到了 Qiu 预印本的 $\beta_c<0.23$。从标站律返回实际四点还用到仓内的四源重拆。[公共键半径、普通报告及截尾读数 (C3)–(C9)](endpoint-current.md) · [Qiu 的临界点上界](https://arxiv.org/abs/2611.31872)

* **振幅的全部历史。** 取 $H(s)=1+\sum_{j\le s} A(j)^2/j\asymp B_s$。在 $A(R)\to\infty$ 的任意序列，以 $H(s_R)\le A(R)^2$ 取最大 $s_R\le R$。若全高斯，则 $s_R\to\infty$ 且 $s_R/R\to0$。按共站数加权并保留 $D$ 后，观察完两组电流再挑 $m$ 个直径至多 $s_R$ 的格盒，它们可盖住的最大共站份额的期望至多 $C\sqrt{m d_R}$。在一列振幅峰上由固定数目的盒收回固定份额便足以给出非高斯子列。[原格历史及同一相遇记录 (P1)–(P4)](endpoint-contact.md)
* **在指定截止附近取四个确定端。** 用截止周围的振幅和平方泡定出对数宽度 $H=o(\log R)$。当它超过历史误差尺度时，每个指定的 $[Re^{aH},Re^{bH}]$ 中已有 $A(r)\ge H^c$ 的峰。相应的有限窗还给带号端点尾积分的下界。在内窗选四面体四端，令 $N$ 为相对两条边所对应的两组增广根的中央共站数，$m_R=EN\asymp A(r)^2$。若全高斯，则每个固定 $L$ 都有 $\liminf E[N\mathbf1_{\{N>Lm_R\}}]/m_R\ge2/3$。这时共站虽多，普通报告仍可极少触发真正的本色相遇。[移动窗、确定端及两种概率之差 (W1)–(W9)](endpoint-window.md)
* **冻结已经存在的磁根。** 在承担固定平方泡份额的一组二幂壳上，四个远端的两组电流均从同一标站起步。全高斯迫使除任意小份额以外的第一组根，在冻结其足迹后仍有正的条件概率由独立第二组共同访问常倍该段平方泡的站数。这一量与未标报告中的首次相遇可分别测量。[冻结磁根的回访率、壳方差与四点 (1)–(7)](endpoint-geometry.md)
* **原三距离与另一项原格检验。** 令 $R$ 最大化 $A(n)n^{-\epsilon}(\log n)^{-a}$，其中 $a$ 低于仓内 12 月 3 日稿的振幅记录指数。取 $n$ 最近于 $R/2$，则原 $c_n\le-aK/(\log R)^2+O((\log R)^{-3})$，$K=\tfrac12\log2\,\log(3/2)$。在这些高振幅记录处，原磁质量谱于 $1/R$ 以下的前 $J$ 个二倍能带中有至少 $cJ-C$ 个定量带量。若同列极限高斯，有限柱估计进一步强制每个固定中心面片在接线立方中连边界的概率趋一。一列记录上的避接概率有严格正的下界也足以直接取非高斯子列。[三距离、质量带及接线试验 (R2c)、(R3)、(R8)](endpoint-record.md)

按核心内一枚共同站取样，令 $N_{\rm 外}(s,t)$ 数距标站为 $s$ 至 $t$、属于标站公共键分量以外的回访站。原图上有 $c(B_t-B_s)-Ce^{-c's}\le E N_{\rm 外}(s,t)\le C(B_t-B_s)$，同一个外部分量可贡献多个回访站。因此原平方泡的增长确实控制了带标记的跨分量回访，而普通报告中首次相遇的概率仍只有 $d_R$ 的量级。[跨分量回访式 (C7)](endpoint-current.md)

最近邻原模型已在仓内给出 $B_R/\log R\to\infty$。Panis 的三维边际长程例 $J_{xy}\propto|x-y|_1^{-9/2}$ 满足 $B_R=O(\log R)$ 并有高斯极限。12 月 5 日稿则在**最近邻自身**的全尾 $A(r)\asymp\ell(r)$、$\ell$ 正慢变的条件下证明所有方差归一极限高斯，即使 $\ell$ 增长得快于任意对数幂。上述原磁路结果与此分支相容。沿振幅峰证明普通报告中的 $Y_R$ 尾部可控，或在固定四端证明未被稀有大重数吸收的共站份额，是这里仍缺的联系。[最近邻的超对数平方泡](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-lorentzian/work/marginal-shell-scale.md) · [Panis，边际长程定理](https://arxiv.org/html/2309.05797v2#S1.SS2.SSS1) · [12 月 5 日慢变包络式 (1)–(3)](https://github.com/TheorySwampland/ising-model-cache/blob/a7b4938842094601c8eeaad788f5cbfa78248a3c/research/critical-3d-ising-yang-mills-transfer/work/ordered-shell-magnetic-charge.md)

## 先求和再取正部

旧稿式 (5) 是 $\sup_N P(N)<\infty$。它先由不带 $\log n$ 的带号和选择协方差，再用负部的一阶矩控制纯幂振幅的上端。结合仓内的 $\limsup n^{3/2}q(n)=\infty$，得 $p_*<3/2$，再使用分离四窗的四点下界。[旧稿式 (1)–(5)](https://github.com/TheorySwampland/ising-model-cache/blob/d372d2292e33532965ff7c5309aaf8621546666d/research/critical-3d-ising-uniqueness-scale-path/work/axial-chord-curvature.md) · [严格幂分支及其非高斯子列](../20261205-four-source-bubble/four-point.md)

令 $K=\frac12\log2\,\log(3/2)$、$W(r)=r^{3/2}q(r)$。端点 $p_*=3/2$ 会迫使

$$
 \limsup_{N\to\infty}\frac{E(N)}{\log\log N}
 \ \ge\ K\limsup_{r\to\infty}\frac{\log(2+W(r))}{\log\log r}>0 .
$$

最后一个严格号使用 12 月 3 日稿式 (5)。对于旧稿在同一组 $n,2n,3n$ 上的 $S_N=\sum_{n=2}^N c_n/n$，整数 Abel 等式给 $E(N)=\sum_{j<N}\log(1+1/j)S_j-(\log N)S_N$。新的排端点判据保留跨尺度抵消。另一份旧稿的 $n,n^2,n^3$ 读数对应 $[\log n,2\log n]$ 和 $[\log n,3\log n]$ 两个截止区间上的带号平均。[端点、两份旧稿及量词 (2)–(7)](signed-endpoint.md)

| 原格输入 | 在带号量上得到的估计 |
| --- | --- |
| 已发表的正转移、MMS 和滑动红外界 | 设 $x=q(2N)/q(N)$、$y=q(3N)/q(N)$、$h=N^3q(N)/\chi_N$。在每个整数截止，$E(N)\le C+K\log q(N)+(\log N)[\mathcal U(x,y)-c h(y-x^2)^2]$，其中 $\mathcal U$ 是固定两矩的精确最大末端斜率。在每个大 $[J,3J]$ 有至少 $\gamma J$ 个指标 $j$，其 $[3\cdot2^j/4,2^j]$ 上扣除额一致至少为 $\epsilon\log N$。[原三点的极值及原格扣除 (1)–(5)](moment-comparison.md) |
| 仓内全尺度壳比较、原磁谱及格差 | 两矩的严格扣除扩展到全部晚尺度。在边际分支，$2q(2N)/q(N)\ge0.7646642\ldots-\epsilon$ 已给 $E(N)\le-\delta\log N$。在实际 $E(N)>0$ 的截止，两端轴、横键的条件协方差在整段 $N\le j\le3N$ 都有超过库仑系数一的余量。[直接用轴点对数比的上界及原键 (1)、(7)–(10)](signed-ratio.md) |
| 仓内原电流投影、同格磁谱与热键比较 | 若在端点只有 $E(N)\le C\log\log N$，则每个充分大指定半径都有 $W(R)\ge c(\log R)^{89/390}(\log\log R)^{-5}$。故上极限系数严格小于 $89/390$ 足以排端点。有限幂窗内的带号平均也有必要下界。[原四点窗口 (B1)–(B9)](signed-block.md) |
| 由原整数两点确定权重，以立方平方泡 $B_R$ 比较 | 设 $T=\log R$，带号平均 $\mathcal M(T)$ 满足 $\limsup\mathcal M(T)/T\le K(3-2p_*)/6$。它与每一个截止的 $E(N)$ 区别在最后一次正权平均。若端点另有 $E_+(N)=O(\log\log N)$，前一行还给 $B_R\gtrsim(\log R)^{284/195}(\log\log R)^{-10}$。[泡权恒等式 (5)–(7)](signed-bubble.md) · [立方泡的必要下界 (B10)](signed-block.md) |

缺口可由一项实际观测指出。给定 $0\leftrightarrow je_1$，记从 $je_1$ 向外的单位轴键开率为 $\pi_j$。以三角权对 $-\log(2\pi_j/p_{\rm FK}-1)/\log(1+1/j)$ 在 $N\le j\le3N$ 上取平均，得当前斜率 $\bar a(\log N)$。它比自己的历史对数平均高多少，乘 $K\log N$ 后就等于 $E(N)+O(1)$。现有输入给出了两端条件协方差各自的余量，还缺一个在全尾控制此差到 $\log\log N/\log N$ 量级并限制上极限系数的原格估计。[单键公式及横键的等价读数 (9)–(10)](signed-ratio.md)

## 第一轮逐项取负部的端点判据

$$
\boxed{\quad P(N)=o\!\left(\sqrt{\log\log N\,\log\log\log N}\right)
  \quad\Longrightarrow\quad p_*<3/2 .\quad} \tag{A}
$$

证明给出 $P$ 的一个尾部积分对 $\log(n^{p_*}q(n))$ 的上盖。若 $p_*=3/2$，实际轴振幅的标记宽环下界就迫使 $P(N)/\sqrt{\log\log N\,\log\log\log N}$ 有严格正的上极限。本步使用仓内尚待独立复核的标记电流估计。式 (A) 的前件还使不带 $\log n$ 的负部可和，因此保留旧稿的协方差唯一性和严格幂分支的非高斯子列。三维原模型是否满足前件仍待判定。[部分和与振幅的比较 (2)–(6)](endpoint-cost.md)

## 原格的三距离估计

写 $x_n=2q(2n)/q(n)$、$J_n=q(n)q(3n)/q(2n)^2$、$\alpha=2-\log3/\log2$。精确有

$$
(-c_n)_+=\theta\left[\log\frac{(4/3)x_n^{-\alpha}}{J_n}\right]_+ .
$$

| 输入 | 同一组 $n,2n,3n$ 的结论 |
| --- | --- |
| 正转移、临界多项式下界及已发表的正则环定理 | 每个充分大的 $J$，在 $J\le j\le3J$ 至少 $\gamma J$ 个指标上，所有 $3\cdot2^j/4\le n\le2^j$ 同时有 $J_n\ge1+\eta$ 和 $x_n/2\le1-\delta$，常数一致。[证明 (1)–(5)](regular-scale.md) |
| 再用 Qiu 的旋转预印本 | 在 $n^3q(n)\ge\zeta\chi_n$ 的尺度上，$\liminf J_n\ge4/3$、$\limsup x_n\le1$。这覆盖上述正则环，尚无可和的趋近速度。这里 $\chi_n=\sum_{\lVert y\rVert_\infty\le n}G(y)$。[原轴点的极限比较 (6)](regular-scale.md#公开的旋转预印本给出的库仑系数) |
| 仓内逐点 Yukawa 展开与全尺度壳比较 | 所有充分大的 $n$ 有 $J_n\ge(4/3)[1+a(1-x_n)_+^2]-Cn^{-1/2}$。剩余格点误差的绝对值乘 $(\log n)/n$ 可和。[平方余量 (1)](three-radius.md) |
| 再用仓内反泡四点下界、库仑场刚性及精细的格差估计 | 置 $b_n=n^3q(n)^2/\sum_{\lVert y\rVert_\infty\le n}G(y)^2$。每个充分大 $n$ 有 $1-x_n\ge c b_n$ 且 $J_n\ge(4/3)[1+c'(1-x_n)^2]$，已可吸收格点误差。[逐宽估计 (5)–(6)](three-radius.md#由原四点约束入口的质量损失) |

当 $x_n=1-\delta_n$ 且 $\delta_n\downarrow0$，使 $c_n\ge0$ 所需的因子为 $1+\alpha\delta_n+O(\delta_n^2)$。要证题设级数，可以允许上述阈值被违反，但这些违反的**正部**必须按原权重计费。先前的 $n,2n,4n$ 下界以及不按符号求和的尺度平均都不能直接支付这笔费用。[三距离阈值 (4) 及与旧 (Y4a) 的比较](three-radius.md)

## 可直接估计的原模型观测

* **相邻轴点。** 令 $A_j=\log[q(j-1)q(j+1)/q(j)^2]/\log[j^2/(j^2-1)]$。$-c_n$ 恰是 $A_j$ 的外段均值减内段均值，再乘同一正权。两段在 $(1+1/\theta)n$ 分开，$3n$ 之后的整条尾部可由格距 $3n-1,3n$ 的斜率精确收回。原格上 $\sum_{j\ge2}(\log j)(A_{j+1}-A_j)_+<\infty$ 已足够。[离散恒等式 (1)–(5)](scale-comparison.md)
* **条件键协方差。** 给定 $0\leftrightarrow je_1$，在两端各放一条同向的轴键或横键。轴键协方差非正，横键协方差非负。接用仓内格差与壳比较后，二者各为 $j^{-2}$ 量级。$-c_n$ 与两方向之和在 $n<j<3n$ 上的三角加权和之差为 $O(1/n)$，故只需控制这项带号和的正部。两种大小在一列真实半径上的主系数已经匹配。[精确 Edwards–Sokal 恒等式、等价判据及子列](bond-response.md)
* **原谱。** 对原轴转移能量谱取 $B(m)=\int(m-E)_+^3\,d\nu(E)$、$s(m)=mB'(m)/B(m)$。$P(\infty)$ 受 $(-s')_+$ 的正核积分上盖，低能处的精确权为 $\tfrac12\log2\,\log(3/2)\log(1/m)(1+o(1))$。该步只用原格正谱与已发表的多项式界，尚缺低能斜率的向下变差估计。[正核界 (S1) 与定号时的双向判定 (S6)](spectrum.md)
* **有限截面。** 用 $[n,2n]$ 内至多 $m+2$ 个真实两点得到 $0\le q(3n)-L_{n,m}\le4e^{-m/2}q(n)$。只用公开的输入取 $m=\lceil8\log(2+n)\rceil$ 即可。即使采用横向自由、半宽 $n^2(1+\log n)^4$ 向上取整的有限转移矩阵，也能将从 $N$ 起的加权总误差控制为 $O((\log N)^{-2})$。该归约保留精确 $\beta_c$。[短区间与自由横截面](short-interval.md)

## 证明边界与核验

单靠固定领先幂和正有限振幅也不能推出可和性。对一个立方格正谱高斯场取符号，可以让次领先振荡在归一化后趋于零，而相同的 $P(N)$ 按 $\log\log N$ 或 $\log\log\log N$ 发散。这检验了估计所需的精度。该自旋场和原题的最近邻 Ising Gibbs 律是不同模型。[对照核及明确系数 (2)](comparison-kernel.md)

外部文献中，Duminil-Copin–Panis 的反射电流式 (1.13) 把 $q(n)$ 与内盒历史相连，给出了端点比较所需的幂界。Qiu 定理 A 使用盒磁化率单位，原文 §7 将径向齐次性列为开放问题。Panis 的 FK 初生无穷簇定理控制给定长连接后的固定局部观测。Pei 于 2026 年 12 月 8 日公布的一臂上界及边密度混合估计控制临界边界影响。所查结果中，尚未找到能直接控制上述两端条件键协方差的带号和或 $P(\infty)$ 的定理。[反射电流定理 1.3](https://arxiv.org/html/2404.05700v2#S1.SS1) · [旋转定理及开放问题](https://arxiv.org/html/2611.35889v1#S7) · [FK 初生无穷簇](https://arxiv.org/abs/2406.15243) · [一臂及边混合定理](https://arxiv.org/html/2612.12311v1#S1.SS2)

在本目录运行 `uv run python check.py`。一块 $6\times2$ 自由条带、$\tanh\beta=1/5$ 的自旋枚举、带源奇边枚举与条件 FK 枚举给出完全相同的移源矩。两组平行键的归一协方差分别约为 $-0.02877817$ 与 $+0.69279952$。另以精确有理数核验短距多项式，并用两种符号核验离散曲率恒等式。条带数据只用于检验公式。[核验脚本](check.py)

运行 `uv run python check_signed.py` 可核验带正负弦差的整数 Abel 式、完整边界项的 Hermite 矩界、$89/390$ 的有理幂次及带号平方泡恒等式。在已知的 $3/2$ 幂转移参照上，双矩极值相对真实末端斜率尚多 $0.01246917\ldots$。该值只校准界的精度。[带号核验脚本](check_signed.py)

运行 `uv run python check_contact.py` 在附一枚端站的自由方环上精确枚举 225 类根报告，分别核对完整电流和的四端连通、逐站共点偏置、换源后的公共键分量律、两访及 (P1) 的去偏。该有限图中，两有源色的源分量直接相遇概率约为 $0.476771$，两份有源电流并图四端同通概率约为 $0.476966$。后者等于归一缺口的一半。[有限图核验](check_contact.py)
