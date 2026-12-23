# 一个母盒的全部新站对

本节从提交 `5e834cd` 的原图继续。$R=2^j\ge8$，$W=[0,R)^3\cap\mathbb Z^3$，$N=R^3$，$U,V$ 为第一轴的左、右外四分之一，$P$ 为同心宽 $3R/2$ 的报告并图，$H\supset 2W$ 是自由宿主。各图均取三维最近邻、零场、临界簇权 $2$ 的 FK 模型。用 $g_{P,H}(x,y)$ 表示在 $H$ 的原构形中沿 $P$ 内原开边相连的概率，$G_H$ 表示可走整个宿主的二点。两份图独立，同一份图中的子盒报告共用每一根原键。[物理几何与旧站扣除](source.md)

四个左孩的外盒停在 $V$ 之前。$x\in U$ 在自己的孩子里属于唯一的双图共同类，故冻结全部左源并接回父盒后，同一有向站对恰好计一次。设 $T_R$ 为该样本数，$S_R=\sum_{x,y\in W}G_H(x,y)^2$。本层所求的确定数是

$$
w_R=\frac{E T_R}{S_R}
=\frac{\sum_{x\in U,y\in V}g_{P,H}(x,y)^2}{S_R}. \tag{1}
$$

式 (1) 也可用真实末束查询计算。固定物理站 $x$，在一份图中读其左报告簇，再读除该簇出面键以外的原边。对右站 $y$，设 $p_{xy}$ 为此报告下通向 $y$ 的末束开率，它含宿主侧壁接线的精确校正。则 $g_{P,H}(x,y)=E p_{xy}$，式 (1) 的分子等于 $\sum E[p_{xy}^{(1)}p_{xy}^{(2)}]$。不同 $x$ 可用不同的揭边次序，因为这里对物理端点求和。各层小盒的站对和、根的继承项均不进入 (1)。[真实末束公式 (1a)](return.md)

## 多次穿过中缝实际新增多少

在 $P$ 的第一坐标 $R/2-1$ 与 $R/2$ 之间切开中缝。给定两半各自的全部原内部边，$A,B$ 是含 $x,y$ 的左、右分量。$k$ 是直接从 $A$ 到 $B$ 的物理缝键数，含闭键。$g_l(x,y)$ 记用至多 $l$ 根开缝键的单图连通率，$g_\infty=g_{P,H}$。另记 $I_l$ 为在**搁下这整束 $k$ 条键**后，沿其余原开边用至多 $l$ 根缝键仍能接通的事件。对于奇数 $l\ge3$ 及 $l=\infty$，有精确等式

$$
s_l(x,y)=g_l(x,y)-g_1(x,y)=E[e^{-2\beta_c k}\mathbf1_{I_l}],\qquad
\frac{ET_l-ET_1}{S_R}=\frac{\sum_{U\times V}(2g_1s_l+s_l^2)}{S_R}. \tag{1a}
$$

$T_l$ 计两份图各自用至多 $l$ 根中缝键的远窗站对，$T_\infty=T_R$。给定整束以外的宿主边，$I_l$ 上两个束端在 $P$ 内已连通。此时这束的全部键都是收缩图的自环，真实 FK 条件律给全闭概率 $e^{-2\beta_c k}$。$I_l$ 未发生时，允许该段绕行带来的净增为零。两份独立再平方得到第二式。因此每多一条并联键如何减少绕行可新计的份额，也已在原分母下入账。

还有一个开中缝前可算的下界。在两半分量构成的二分图上，任选一批从 $A$ 到 $B$ 的三步路 $\mathcal P$，路径之间不共用任何一束，均避开直达束。束 $e$ 有 $k_e$ 条物理键，写 $a_e=\tanh(\beta_c k_e)$。则

$$
s_3(x,y)\ge E\!\left[e^{-2\beta_c k}
\left\{1-\prod_{\pi\in\mathcal P}
\left(1-\prod_{e\in\pi}a_e\right)\right\}\right]. \tag{1b}
$$

给定其它束的状态，束 $e$ 至少打开一条的条件率不小于 $a_e$。用逐束的同一随机数耦合，真实束状态支配取这些下界的独立束。各三步路在下方乘积律中用不交束，故右端下估 $E[e^{-2\beta_c k}\mathbf1_{I_3}]$。式 (1a)–(1b) 对在更大自由宿主里读取的两半同样成立。它们保留被动分量作中继，并将可用路线数折成实际站对。在 $2\times2\times2$ 自由立方的 $p=1/2,q=2$ 枚举中，取中缝同一条键的两端为端点，$g_3-g_1=2/18225$。在盒侧接一枚方格、仍只许在原立方走边时，差为 $28/249885$。两种情形逐份半盒报告核对了 (1a)。[有理数枚举](check-finite.py)

## 同一宽度的壳比较

令 $G(z)$ 为无限自由二点，$q(r)=G(re_1)$，$u_R=\sum_{\|z\|_\infty\le R}G(z)$，$B_R=\sum_{\|z\|_\infty\le R}G(z)^2$，$h_R=u_R/N$。记

$$
\delta_R=\frac{B_R-B_{R/2}}{B_R},\qquad
\lambda_R=\frac{N h_R^2}{B_R}.
$$

在原来的好宽度，$w_R\asymp\delta_R\asymp\lambda_R$。接用仓内的全尺度磁化率比较后，对**每个充分大二幂 $R$** 和全部上述自由宿主有

$$
c\,\delta_R\le w_R\le C\,\delta_R,\qquad
\delta_R\asymp\lambda_R,\qquad
c h_R\le g_{P,H}(x,y)\le C h_R\quad (x\in U,\ y\in V). \tag{2}
$$

仓内平面分隔稿式 (1) 给 $u_t/u_R\le C(t/R)^{1+\epsilon}$ 和 $q(R)\asymp h_R$，$\epsilon>0$ 是模型常数。由轴向单调性及固定倍径比较，$G(z)\asymp h_R$ 于 $c_0R\le\|z\|_\infty\le C_0R$。从而 $B_R-B_{R/2}\asymp Nh_R^2$。有限自由盒远腿引理的正幂条件现在每宽均成立。在 $P$ 的孤立自由律下，$U,V$ 离各壁至少 $R/4-O(1)$，引理的短腿比较只需把固定壁距改为这一值，就有 $G_{P,\mathrm f}(x,y)\ge c h_R$。具体地，六个反射像的误差仍至多 $C h_R$，在稍小固定比例的球上舍去内核后仍有固定比例的磁化率，连接两远端的球链步数有界。增域给 $G_{P,\mathrm f}(x,y)\le g_{P,H}(x,y)\le G(x-y)$。最后 $|U||V|=N^2/16$，$S_R\asymp NB_R$，得 (2)。全宽结论继承该仓内分隔估计的证明状态。[平面分隔稿式 (1)](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-uniqueness-source-flow/work/separator-scale-rigidity.md) · [自由盒远腿引理 (5) 与平方和比较](../../20261206-retained-cluster-growth/work/overlap-window.md) · [六面反射式 (58)](https://arxiv.org/html/2011.02814#S3)

只用旧好宽度也能检验**无界列上严格改善阶数**。上界 $E T_R\le |U|(B_R-B_{R/2})$ 在每个宽度成立。反向若有 $j\,\delta_{2^j}\to\infty$ 的子列，记 $b_i=2^{3i}q(2^i)^2/B_{2^i}$。旧壳上界给 $\delta_{2^j}\le C b_{j-1}$，$b_i$ 一致有界。对每个这样的 $j$，在 $0\le i\le j-1$ 中最大化 $2^{-(j-1-i)/2}b_i$。所选 $i$ 满足 $b_{i-l}\le 2^{l/2}b_i$，$b_i\ge b_{j-1}$，且 $j-i\le C\log j$。前两项使自由远腿引理在 $i$ 有固定系数，给 $w_{2^i}\ge c b_i$。于是 $i\,w_{2^i}\to\infty$。因此下式的等价关系本身只需上一轮已有的尺度输入，具体见证宽度可以略向内移

$$
\limsup_{j\to\infty}j w_{2^j}=\infty
\quad\Longleftrightarrow\quad
\limsup_{j\to\infty}j\delta_{2^j}=\infty . \tag{3}
$$

## 哪种增长会交到一个末层

使用 (2) 时可以指定寻找见证的宽度带。$B_{2^j}/B_{2^{j-1}}$ 有统一上界，故 $-\log(1-\delta_{2^j})\asymp\delta_{2^j}$。对任意充分大的 $m<n$，

$$
\max_{m<j\le n} j w_{2^j}\ \ge\
c\,\frac{\log(B_{2^n}/B_{2^m})}{\sum_{m<j\le n}1/j}. \tag{4}
$$

若在 $n-m=o(m)$ 个倍尺内泡图增加固定比例，(4) 就交出一个严格强于逆对数的**单层**。若沿某列 $B_R$ 长得比 $\log R$ 的每个固定幂都快，(3) 同样给出所求改善。否则若 $j w_{2^j}\le K$ 于所有晚宽，(2) 给每个晚宽区间 $B_{2^n}/B_{2^m}\le\exp(CK\sum_{m<j\le n}1/j)$。这里并未证明原模型出现上述任一种快增长。

对于 $q(r)\asymp r^{-3/2}(\log r)^\gamma$、固定 $\gamma>-1/2$，壳和给 $Nh_R^2\asymp(\log R)^{2\gamma}$ 及 $B_R\asymp(\log R)^{2\gamma+1}$，因此 $w_R\asymp\delta_R\asymp1/\log R$。只需此轮廓的两侧界即可在所有大宽度使用自由远腿引理。两侧同阶并未指定 $\delta_R\log R$ 的极限常数。原格另有振幅的独立约束。若接用同题平滑删簇时钟稿的输入，该轮廓满足其在 $[\sqrt R,R^2]$ 上的有界振幅比条件，因而须有 $\gamma\ge17/78$。本轮的壳阶数仍容许这些固定 $\gamma$，没有把振幅的对数幂换成份额的对数幂。[旧稿的端点壳计算](../../20261206-retained-cluster-growth/work/overlap-moment.md) · [平滑时钟稿式 (1) 的独立限制](../../20261207-gap-audit/work/smooth-clock.md)

例如再乘 $(\log\log r)^\nu$，在 $\gamma>17/78$、固定实 $\nu$ 时，本轮下界与上面的独立限制仍都相容，最外壳份额还是 $\asymp 1/\log R$。同为衰减幂 $3/2$，若振幅形如 $\exp[(\log r)^\zeta]$、$0<\zeta<1$，则壳和由 $\int_1^{\log R}e^{2t^\zeta}dt\asymp(\log R)^{1-\zeta}e^{2(\log R)^\zeta}$ 控制，得到 $w_R\asymp(\log R)^{\zeta-1}$。后者已严格改善逆对数，仍可趋零。两例均是条件计算。
