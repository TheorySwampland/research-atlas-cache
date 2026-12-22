# 边际振幅记录处的原格磁谱与接线面片

固定三维最近邻 Ising 的精确临界零场无限自由态，并在全文保留 $p_*=3/2$。记 $q(n)=\langle\sigma_0\sigma_{ne_1}\rangle$，$A(n)=n^{3/2}q(n)$，$B_R=\sum_{\lVert x\rVert_\infty\le R}G(x)^2$。在下文指定的一列真实整数半径 $R$，原磁质量谱在 $1/R$ 以下的前 $J$ 个二倍能带中，至少 $cJ-C$ 个各有定量质量。若同一列的磁化场极限高斯，则自由圆柱在固定重标能窗的奇态数及其对数热迹分别有 $cM^2\sqrt{\log M}$ 的下界，$M$ 为横向半宽与 $R$ 的比。给一枚固定接线盒中央面片的逃避事件以正上极限，就在这个边际指数上得到非高斯子列。这些结论使用所引仓内原磁谱、全尺度壳比较及有限柱 Wick 转移的研究手稿输入。

## 同一个整数记录

固定 $0<a<\limsup_{n\to\infty}\log(2+A(n))/\log\log n$。右端严格为正沿用原模型的自适应泡环估计。对 $\epsilon\downarrow0$，在 $n\ge3$ 的整数上任选一个最大点

$$
 R=R_\epsilon\in\arg\max_n\frac{A(n)}{(\log n)^a n^\epsilon}.
                                                                    \tag{R1}
$$

$p_*=3/2$ 给 $A(n)\le n^\delta$ 的任意正幂全尾上盖，故最大点存在。先固定一枚 $A(n)/(\log n)^a$ 任意大的整数，再送 $\epsilon\downarrow0$，可知所有这些最大值都趋于无穷。因此 $R\to\infty$、$A(R)/(\log R)^a\to\infty$。写 $T=\log R$，则每个 $n\ge3$ 都满足

$$
 \frac{A(n)}{A(R)}\le
       (\log n/T)^a(n/R)^\epsilon .                                \tag{R2}
$$

也可在有限前缀 $3\le n\le X_i$ 中按 (R1) 取记录。若 $R_i\to\infty$、$X_i/R_i\to\infty$、$\epsilon_i\downarrow0$，下文有关切线与四点的推论均适用。有限前缀的原谱计数覆盖 $2^J R_i\le X_i$ 的每个整数 $J$。若还要求记录振幅超过给定的对数幂，只需在这列另验 $A(R_i)/(\log R_i)^a\to\infty$。[自适应泡环，式 (1)、(5)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/adaptive-bubble-doubling.md)

## 记录所在轴点的负曲率

乘起 (R2) 在 $R-1,R+1$ 的两个不等式，原轴相邻格点的对数曲率就有显式上界。写 $s_\pm=\log(1\pm1/R)$、$D_R=-\log(1-R^{-2})$，则

$$
 \frac{\log[q(R-1)q(R+1)/q(R)^2]}{D_R}
 \le \tfrac32-\epsilon+\frac a{D_R}\log[(1+s_-/T)(1+s_+/T)]
 =\tfrac32-\epsilon-\frac aT-\frac a{T^2}+O_a(R^{-2}).            \tag{R2a}
$$

对同一原格的真实轴转移 $Q(r)=\int e^{-rE}\nu_{\rm ax}(dE)$，在 $R$ 处以 $e^{-RE}/Q(R)$ 倾斜，置 $Y=RE$。还有

$$
 EY=\tfrac32-\epsilon-\frac aT+O_a(R^{-1}),\qquad
 \operatorname{Var}Y-EY\le-\frac a{T^2}+O_a(R^{-2})<0 .            \tag{R2b}
$$

为证，令 $v(s)=\log Q(R e^s)+(3/2-\epsilon)s-a\log(1+s/T)$。(R2) 给 $v(s_\pm)\le v(0)$。全尺度原壳比较给固定倍径 $Q(r/2)/Q(r)\le C$，故倾斜下 $rE$ 的半指数矩及 $v$ 在 $|s|\le1/2$ 的前四阶导数均一致有界。在两个紧邻格点的一阶差商之间夹出 $|v'(0)|\le C/R$。二阶差商 $2[(v(s_+)-v(0))/s_+-(v(s_-)-v(0))/s_-]/(s_+-s_-)$ 非正，由 Taylor 式它等于 $v''(0)+(s_++s_-)v^{(3)}(0)/3+O(R^{-2})$。因 $s_++s_-=-D_R$，得 $v''(0)\le C R^{-2}$，代入 $v$ 的前两阶导数即证。若只用已发表的 $q(r)\gtrsim r^{-2}$，半指数矩为 $O(R^2)$，分割尾部得到四个普通矩各为 $O((1+T)^j)$。于是两项余量可分别取 $O((1+T)^2/R)$ 和 $O((1+T)^4/R^2)$，仍保留严格负号。(R2b) 测的是原格转移能量 $E$。下节测的是含径向因子 $1/r$ 的磁质量 $m$。[原转移谱表示](https://arxiv.org/html/1912.07973v4#A1.SS3) · [相邻轴点曲率](scale-comparison.md)

在每枚记录处也可直接读出题设三点的符号。取整数 $n$ 最近于 $R/2$，$K=(\log2)\log(3/2)/2$。将 (R2) 用在两个外端 $n,3n$，中端 $2n$ 与 $R$ 至多相差一。正轴转移和原格多项式下界给 $|\log q(2n)-\log q(R)|=O((1+T)/R)$。外端的线性对数项相消到 $O(1/R)$，因而

$$
 \begin{aligned}
 c_n&\le a\{(1-\theta)\log[1-\log(2)/T]
                 +\theta\log[1+\log(3/2)/T]\}+O_a((1+T)/R)\\
    &=-aK/T^2+O_a(T^{-3}) .                                         \tag{R2c}
 \end{aligned}
$$

此处 $\theta=\log2/\log3$。在 (R1) 中任取容许的 $a$ 给 $\limsup_n(\log n)^2(-c_n)\ge K\limsup_r\log(2+A(r))/\log\log r$，右边允许为无穷。有限前缀记录只需 $X_i\ge2R_i$ 即可使用这三点。

## 原磁质量的倍径能带

用原轴 Stieltjes 质量平方谱在 $m=\sqrt{\text{质量平方}}$ 下的推前 $\rho$，写 $H(s)=\int e^{-sm}\rho(dm)$。原模型点态展开和临界全尺度壳比较给 $H(n)\asymp n q(n)$、$H(2s)\ge d H(s)$ 于全部充分大实数 $s$，$d>0$ 为模型常数。具体地，研究稿给 $q(n)\ge c n^{-3/2}$、$q(2n)\ge c q(n)$ 和 $q(n)=H(n)/(4\pi n)+O(n^{-2})$。实半径的倍径下界由 $H$ 单调并迭代整数界得到。[原格磁质量及展开，式 (1)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-uniqueness-scale-path/work/pointwise-difference.md) · [原壳比较与全尺度幂下界](three-radius.md#原模型输入)

令 $\Sigma_R(v)=\rho([0,v/R])/H(R)$。存在 $D>1$ 及 $c_0,c_1,C>0$，使每个充分晚的 (R1) 和每个 $J\ge1$ 都有

$$
 \#\left\{0\le j<J:\quad
 \rho\big((2^{-j-1}/R,2^{-j}/R]\big)\ge c_0 D^{-j}H(R)\right\}
             \ge c_1J-C .                                           \tag{R3}
$$

为证，首先 $\Sigma_R(v)\asymp H(R/v)/H(R)$ 于 $0<v\le1$，常数与 $R,v$ 无关。上界直接由 Laplace 积分。下界取固定大 $L$ 使 $e^{-L/2}d^{-1}<1/2$，则 $m>L/s$ 对 $H(s)$ 的贡献至多 $e^{-L/2}H(s/2)\le H(s)/2$。取 $s=LR/v$，再用定倍径下界即可。于是 $\Sigma_R(1)\ge c$，且 $1\le\Sigma_R(2^{-j})/\Sigma_R(2^{-j-1})\le D$。另一方面，(R2) 给

$$
 \Sigma_R(2^{-j})\le C\frac{H(2^jR)}{H(R)}
 \le C\,2^{-(1/2-\epsilon)j}(1+j\log 2/T)^a
 \le C\,2^{-(1/2-\epsilon-a/T)j} .                                \tag{R4}
$$

最后的衰减幂对于所有充分晚的记录至少为 $1/4$。相继 $\Sigma_R$ 比的对数落在 $[0,\log D]$，其前 $J$ 项的和却至少为 $J(\log2)/4-C$。至少 $c_1J-C$ 项达到 $(\log2)/8$。每个这样的半开能带中有 $\rho$ 质量至少 $(1-2^{-1/8})\Sigma_R(2^{-j})H(R)\ge c D^{-j}H(R)$，证得 (R3)。这条估计读的是原格磁质量谱，对任意精细的能带截止都保留同一模型常数。

## 同记录上的协方差与自由圆柱

在 (R1) 的任意场律及协方差收敛子列，记其径向空间核为 $C(s)$。原轴与磁谱的识别给 $L(s)=sC(s)/C(1)=\lim H(sR)/H(R)$，它是正质量测度的 Laplace 变换。这里 $C(1)>0$，而且没有原点接触项。事实上对固定 $0<\lambda<1$，(R2) 在全部过去半径上给 $q(n)\le A(R)n^{-3/2}$。故 $\sum_{Q_{\lambda R}}G/(R^3q(R))\le C\lambda^{3/2}+o(1)$，首几个格点的归一贡献趋零。$\sum_{Q_R}G\asymp R^3q(R)$ 的反向来自内接 $\ell^1$ 球。将 (R2) 用在 $\lfloor sR\rfloor$ 后令 $R\to\infty$，有

$$
       L(1)=1,\qquad L(s)\le s^{-1/2},\qquad L(2s)\ge d L(s)
                            \quad(0<s<\infty).                       \tag{R5}
$$

因此这个切核在单位距离从下方接触边际纯幂。其单位倾斜磁质量的均值为 $1/2$、方差至多为 $1/2$，由 (R5) 在接触点取前两阶导数可见。上述质量带计数也可直接对 $L$ 重作，得到同一常数，并避免切线谱在带端有原子的取极限问题。这里接触和正密度质量带同时出现在高振幅的真实记录上。[完整轴切核及两侧支撑谱](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-uniqueness-scale-path/work/axial-supporting-spectrum.md)

取自由横截面 $\Gamma=[-\lfloor MR\rfloor,\lfloor MR\rfloor]^2\cap\mathbb Z^2$。以其自身最大转移本征值归一，记能量为 $H_\Gamma$、热迹为 $P_\Gamma(n)=\operatorname{Tr}e^{-nH_\Gamma}$。对固定 $t>0$、$n=\lfloor tR\rfloor$，存在严格正的固定紧区间 $I_t$ 使下列估计对所有充分大固定 $M$ 成立。先沿上述记录子列取 $R$ 的下极限，所得不等式为

$$
 \liminf_R \operatorname{rank}\mathbf1_{I_t}(R H_\Gamma)_{\rm odd}
       \ge c_t M^2\sqrt{\log M},\qquad
 \liminf_R\log P_\Gamma(n)\ge c_t M^2\sqrt{\log M}
       \quad\text{若该列磁化场切线高斯}.                             \tag{R6}
$$

核对有限柱计数稿的精度假设。给定 $N$，取 $J=\lceil C'(N+1)\rceil$。在 (R3) 对应的切核能带中按指标相隔至少二选 $N$ 个。每个质量带权至少 $e^{-C N}$，改成质量平方后各带皆在 $[0,1]$ 且间隔至少 $c4^{-J}\ge e^{-C N}$。固定横频 $0<k_0\le |k|\le k_1$，取 $w=\exp[-\sqrt{|k|^2+m^2}]$，这些分离度及质量下界仍只花 $e^{-C N}$。Lagrange 插值分母最多含 $N-1$ 个间隔，给每个带任取一点的次数 $N-1$ 多项式评价 Gram 下界 $e^{-C N^2}$。逐带归一取期望并乘最低带质量，保留此阶。先加 $O(N^2)$ 个共同热时间层以压低固定窗以上的谱，所需高能指数矩由 (R5) 保证。例如切线质量满足 $\rho_{\rm lim}([0,m])\le eL(1/m)\le e\sqrt m$。这样制备范数的最小 Gram 本征值 $\gamma_N\ge e^{-C N^2}$。有限柱稿中横向两次平移差的式 (6)–(7) 在三个热距共删去至多 $C_t N^2 M\log(2+M)\gamma_N^{-2}+o_M(1)$ 个方向，使用带正时间宽度的体源即可。取 $N=\lfloor c_*\sqrt{\log M}\rfloor$ 且 $c_*$ 足够小，这个费用是 $o(M^2)$，而制备的奇方向有 $\asymp N M^2$ 个。原稿的相对热下界推出 (R6) 首式。在高斯子列，通过有限柱自身的二点作 Wick 扣除，这些方向给 $\prod_j(1+\lambda_j)$ 的热迹下界，$\lambda_j\ge c_t$，遂得次式。这里使用的是原有限柱的比较和磁化场的各阶矩传递。[有限柱的制备下界及横向差分 (6)–(7)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/separated-magnetic-mass-count.md) · [由奇态到原柱热迹](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-lorentzian/work/finite-magnetic-entropy.md)

## 三个半径的接触与切核

还有一个依赖实际三距离形状的区别。令 $P(s)=\sqrt{s}L(s)$，则 $P\le1$、$P(1)=1$。记 $\mathcal D=\{(1/2)^k(3/2)^l:k,l\in\mathbb Z_{\ge0}\}$。沿产生这枚切核的记录列，如果 $P$ 不是恒等于一，就有一个固定 $v\in\mathcal D$ 满足

$$
 \frac{A(\lfloor vR\rfloor)}{A(R)}\longrightarrow1,\qquad
 \lim_R c_{\lfloor vR/2\rfloor}
    =(1-\theta)\log P(v/2)+\theta\log P(3v/2)<0.                   \tag{R6a}
$$

确实，在任一 $P(v)=1$ 的接触点，右侧非正，取等时 $v/2,3v/2$ 仍接触。若每道从 $1$ 可达的接触点都取等，归纳给整个 $\mathcal D$ 都接触。$\log(3/2)/\log2$ 无理，正负两个对数步长生成的非负整数和在实轴稠密，例如先利用无理旋转使 $l\log(3/2)$ 模 $\log2$ 接近指定余数，再减去非负的 $k\log2$。连续性遂给 $P\equiv1$。反之有非接触点时，取通向某个非接触 $\mathcal D$ 点的有限路径上的首次离开即得 (R6a)。取整造成的 $O(1)$ 个格距由同轴近邻斜率界支付。

若没有 (R6a) 这种在接触半径上保持严格负值的三点读数，该记录切核就等于边际 Riesz 核。此时 $L(s)=s^{-1/2}$ 的质量 $m$ 谱正比于 $m^{-1/2}dm$，质量平方谱在 $[1,2]$ 有正且有界的密度。有限柱稿的对数能量估计 (9) 因而给 $\gamma_N\ge e^{-CN}$。在原 (7) 中取 $N=\lfloor c_*\log M\rfloor$，(R6) 两式中的 $\sqrt{\log M}$ 都可改为 $\log M$，热迹一式仍只用于高斯磁化子列。这一分岔在所选记录的同一场切线上判定。[正对数容量能带的制备下界，式 (9)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/separated-magnetic-mass-count.md)

这给一个只需记录列上可测读数的非高斯判据。若某列 (R1) 对每个固定 $v\in\mathcal D$ 均有 $\liminf_R c_{\lfloor vR/2\rfloor}\ge0$，且固定某个 $t>0$ 后有

$$
 \liminf_{M\to\infty}\liminf_R
       \frac{\log P_{\Gamma_{M,R}}(\lfloor tR\rfloor)}
                    {M^2\log M}=0,                                  \tag{R6b}
$$

则在这列上存在非高斯场聚点。确实，每一个场聚点的协方差因 (R6a) 都是同一 Riesz 核。若又全是高斯，前段的 $\log M$ 下盖有同一个 Riesz 制备常数。对每个固定大 $M$，可先抽取实现该热迹下极限的 $R$ 子列，再用场紧性及该下盖，与 (R6b) 矛盾。此条件容许每面积热迹对数随 $M$ 无界增长。

## 同一尺度的泡历史与 FK 试验

记 $L_R=B_R/A(R)^2$。由 (R2) 对过去立方壳作 MMS 求和，得到 $L_R\le C_a[1+\min(T,\epsilon^{-1})]$。确实除有限初段外，各壳在 $A(R)^2$ 单位中至多付 $C n^{-1}(\log n/T)^{2a}(n/R)^{2\epsilon}$，分别丢去两个至多为一的因子之一即可。在高斯的记录子列上，仓内反泡下界 $d_R(\varphi)\ge c A(R)^2/B_R$ 给 $L_R\to\infty$。而同一壳估计对于 $0\le m\le T-\log3$ 还给

$$
 0\le 1-\frac{B_{R e^{-m}}}{B_R}\le C\frac{1+m}{L_R}.
                                                                    \tag{R7}
$$

所以在这种高斯记录上，即使从历史末端删掉任意 $m_R\to\infty$、$m_R=o(L_R)$ 个自然对数尺度的长度，原平方泡的剩余比例也趋一。单点记录的高振幅与这项过去的平方质量留存必须同时出现。[原磁四点的反泡下界 (2)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md)

在全接线的 $Q_{\lfloor n/4\rfloor}$ 中，令 $b_{\eta,n}$ 为中央格面上半宽 $\lfloor\eta n\rfloor$ 的方片没有通过开边连到盒边界的 FK 概率，$0<\eta<1/16$ 固定。周期绕圈与方片覆盖给 $\log P_\Gamma(n)\le C_{t,\eta}M^2\log(1/b_{\eta,n})$。因此在每条高斯记录子列，(R6) 给

$$
               b_{\eta,\lfloor tR\rfloor}\longrightarrow0
               \qquad(t>0).                                         \tag{R8}
$$

极限顺序是先固定 $M$ 送 $R$，再送 $M\to\infty$。若在某组记录上 $\limsup b_{\eta,\lfloor tR\rfloor}>0$，取其有固定正下界的子列再用原场紧性，所得任一场聚点都非高斯，全程保持 $p_*=3/2$。[同温绕圈及接线面片，式 (6)–(8)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-lorentzian/work/finite-magnetic-entropy.md)

12 月 5 日的有序删簇稿给这一试验另一项约束。若 $A(n)$ 在全尾与某个正慢变函数双侧可比，则全部场切线高斯，所有上述记录须满足 (R7)–(R8)。在局部版本中，取该稿式 (10) 由实际两点和平方泡定义的 $I_R=[R e^{-4H_R},R e^{4H_R}]$，其中 $H_R=o(\log R)$。固定 $\delta>0$、$K_0>1$、$t,\eta$。在任何趋远的上述记录序列中，所有充分晚且 $b_{\eta,\lfloor tR\rfloor}\ge\delta$ 的记录，其 $I_R$ 都含有一段至多 $m$ 个连续二幂半径，$A$ 的最大最小比超过 $K_0$，$m$ 为与该记录无关的有限数。否则可抽出 $m_R\to\infty$ 的反例列，原稿的局部有序删簇使其所有场切线高斯，与 (R8) 冲突。这在同一边际记录上把有限 FK 观测、近宏观振幅变化和原磁谱联系起来。实际面片的逃避概率能否在这样的记录上保有正常数仍待证明。[有序删簇的全尾定理 (1)–(2) 与近宏观检验 (10)–(11)](https://github.com/TheorySwampland/ising-model-cache/blob/a7b4938842094601c8eeaad788f5cbfa78248a3c/research/critical-3d-ising-yang-mills-transfer/work/ordered-shell-magnetic-charge.md)
