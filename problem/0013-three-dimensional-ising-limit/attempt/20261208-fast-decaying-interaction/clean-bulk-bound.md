# 实际消元图中保留下来的临界磁关联

取[逐枚消去方窗的既定规则 (29)](one-sided-flow.md#每层真正逐枚消去一个扩大的方窗)。记 $F_m(r)$ 为做过前 $m$ 步之后，原点与 $r e_1$ 的两枚原自旋在无限自由态的两点函数。所有整数原距和所有前缀均使用这一条轨迹。以下比较通过实际展开图中的铁磁子图进行，已经消去的原自旋一律通过原磁源读取。

## 右半空间的独立证书

记 $H=\{(k,u):k\geq0,\ u\in\mathbb Z^2\}$，仅保留 $H$ 内的原最近邻键。其零场自由两点记为 $G_H$。所有 $F_m$ 的展开图都完整包含 $H$，GKS 给 $F_m(r)\geq G_H(0,r e_1)$。在 $H$ 内，以 $y=r e_1$ 为中心取半宽 $r$ 的自由立方 $Q$。原最近邻临界模型的有限集判据给
$$
\beta_c\sum_{\substack{x\in Q,\ z\notin Q\\x\sim z}}G_Q^{\mathrm f}(y,x)\geq \tfrac12 .
$$
这个判据对任一有限含源集合成立。求和中的 $z$ 只用来计数立方的外向边，其中每个面的贡献相等。取面 $k=0$，对内部两点用自由域单调性，得
$$
\frac{1}{12\beta_c}\leq
\sum_{\|u\|_\infty\leq r} G_H\big((r,0),(0,u)\big).
$$
[临界锐长度及有限集判据，定义 1.1](https://arxiv.org/html/2404.05700#S1.SS1)

这张面的和能落实到给定原轴点。对 $H$ 的横向格点镜面，给定镜面自旋，两侧条件独立且互为镜像。对同侧的 $x,y$，$G_H(x,y)-G_H(x,\theta y)$ 因而是给定镜面后两点协方差的平均，非负性来自任意固定外场下的 FKG。横向格键中面也有相同不等式：将横跨镜面的每条原键分为两条等强铁磁键，中点各有一枚独立辅助自旋，分段键强 $K$ 取 $\tanh^2 K=\tanh\beta_c$。消去中点准确恢复原模型，此时中点构成条件分隔面。两种证明均可先在镜面对称自由盒中进行。沿两个横坐标分别选择平分相应横移的镜面，便有 $G_H((r,0),(0,u))\leq G_H((r,0),(0,0))$。于是
$$
F_m(r)\geq G_H(0,r e_1)\geq\frac{1}{12\beta_c(2r+1)^2}
\qquad(r\geq1,\ m\geq0). \tag{CB1}
$$
这是边界到体内的固定原磁源估计，只用有限集判据。半空间的源在自由面上，全空间体内的反射定理不能直接在这里代入。

## 调后模型自己的磁化率阈值

可以把整条 (29) 轨迹的无量纲相互作用同时乘一个温度参数 $\lambda\geq0$。这只是检验已给作用的温度依赖。所研究的轨迹仍取 $\lambda=1$。写 $F_{m,\lambda}(x,y)$ 为其展开图的自由两点。上面立方面和的下界比单点 (CB1) 还包含一条信息。利用 $H$ 的横向平移和反向，
$$
\sum_{\|u\|_\infty\leq r}F_{m,1}\big(0,(r,u)\big)\geq
\sum_{\|u\|_\infty\leq r}G_H\big((r,0),(0,u)\big)\geq\frac{1}{12\beta_c}.
$$
对 $1\leq r\leq R$ 求和，各面互不重叠，故固定原点的盒磁化率至少随 $R$ 线性增长。

反之，$0\leq\lambda<1$ 时，记 $G_\lambda$ 为完整原格在逆温 $\lambda\beta_c$ 的两点矩阵，$E$ 为全部正尾的对称强度矩阵。先通过 GKS 恢复所有已撤的原键，再用非负矩阵比较。由 (26) 及 $G_\lambda\leq G$，
$$
\sup_{m,x}\sum_y F_{m,\lambda}(x,y)
 \leq \sum_{n\geq0}\|(G_\lambda\lambda E)^nG_\lambda\|_{\mathrm{row}}
 \leq \frac{\chi_{\rm nat}(\lambda\beta_c)}{1-\omega_0}<\infty .
$$
这里 $\|\cdot\|_{\mathrm{row}}$ 是最大绝对行和，$\omega_0<1$ 是原规则预先固定的预算，$\chi_{\rm nat}$ 在原临界以下有限。这些结论也适用于直接放入全部层的展开图：先在有限自由盒逐键比较，或只取有限条正尾，再利用正项上界和自由域单调性取极限。因此对于每个实际前缀及全部层，固定原点磁化率和最大行磁化率的发散阈值均恰为 $\lambda=1$。同一热阈值本身还不给出两点指数。[原最近邻临界以下有限磁化率](https://arxiv.org/abs/1502.03050)

## 删去全部背侧方窗的子图

另取子图 $B$，从原格一次性去掉所有中心窗 $W_j=\{-M2^j\}\times Q_j$ 及与它们相接的原边，保留其余全部原最近邻键。这里沿用 (29) 的 $Q_j$ 和充分大的奇数 $M$。不论前缀长度，$B$ 都是调后展开图的子图，其定义与尾强、尾长均无关。记 $h(r)=G_B^{\mathrm f}(0,r e_1)$、$g(r)=G_{\mathbb Z^3}^{\mathrm f}(0,r e_1)$。令 $\mathcal D$ 为删除边的集合，每条边只计一次。

先看 $B$ 自身的逃逸判据。对其中任何含原点的有限站集 $S$，在 $S$ 内计算的自由模型和在原格用同一站集诱导的自由模型完全相同。原格判据中的外向边，只有出口落在被删站时会消失。用原红外界 $G(0,x)\leq C/(1+\|x\|_\infty)$ 及每窗 $O(2^{j/4})$ 枚站，损失的通量至多为
$$
\Theta_M=\beta_c\sum_{\{x,z\}\in\mathcal D}\big[G(0,x)+G(0,z)\big]
 \leq C\sum_{j\geq0}\frac{2^{j/4}}{M2^j-1}\leq C'/M .
$$
因此 $B$ 在原点对**每个**有限集合均有
$$
\beta_c\sum_{\substack{x\in S,\ z\in B\setminus S\\x\sim z}}G_S^{\mathrm f}(0,x)
   \geq \tfrac12-\Theta_M. \tag{CB2}
$$
这条有限集结论也可经 GKS 用在实际展开图含源的有限集合：先删去集合中所有 $B$ 外的站，再保留通往 $B$ 内集合外站的原键。此处只断言该指定源的通量。

删除窗对同一原距的代价也由 $\Theta_M$ 控制。将原键从 $\beta_c$ 连续减为零，Lebowitz 四点界与 GKS 给
$$
0\leq g(r)-h(r)\leq\beta_c\sum_{\{x,z\}\in\mathcal D}
 \left[G(0,x)G(z,r e_1)+G(0,z)G(x,r e_1)\right]\leq\Theta_M g(r).
$$
最后一步用原格坐标单调性。每条受影响边两端都在背侧，故 $G(z,r e_1)\leq g(r)$。先在有限盒删有限条边，各插值两点上界用原无限自由态。再送自由盒趋于全格，正项之和已由 $\Theta_M$ 控制。于是
$$
F_m(r)\geq h(r)\geq (1-\Theta_M)g(r). \tag{CB3}
$$
取原规则中 $M$ 足够大使 $\Theta_M<1/2$。这一单侧证明没有使用全轨迹的累计估计 (31)，也没有预设 $g$ 的下幂指数。下面使用的临界二点增益来自完整原格的定理，(CB3) 给出了实际图中承载它的同一子图。

## 在调后轴值上闭合的二幂不等式

Duminil-Copin–Panis 定理 1.3 在三维临界点给 $g(n)[\chi_{4n}+n\sum_{k\leq4n}(k+2)g(k)]\geq c$，其中 $\chi_{4n}$ 是原点对半宽 $4n$ 盒内的两点和。这个不等式对所有充分大的 $n$ 成立，不要求临界指数存在。用 MMS 对每个半径为 $k$ 的方壳逐站取上界 $g(k)$。令 $r_j=2^j$，$A_j=r_j^{3/2} g(r_j)$。按二幂分组，第一项除以 $r_j^{3/2}$ 后相应的记忆权至多 $C2^{-3(j-i)/2}$，第二项的权至多 $C2^{-(j-i)/2}$。超过 $j$ 的两组由 $g$ 单调吸收到 $A_j$，$k=0$ 可并到 $i=0$。利用 (CB3)，对每个 $j$ 任取已有前缀 $m(j)$，令 $X_j=r_j^{3/2} F_{m(j)}(r_j)$。得到
$$
X_j\sum_{i=0}^{j} 2^{-(j-i)/2}X_i\geq c_B>0 . \tag{CB4}
$$
该式也逐项适用于 $X_j=r_j^{3/2}h(r_j)$。忽略有限个起始 $j$ 或用 (CB1) 缩小常数均可。证明只把 DCP 原定理作用于其假设所覆盖的全空间最近邻模型，式 (CB4) 内的各观测量则可全取自真实调后图。[Duminil-Copin–Panis，式 (1.13)](https://arxiv.org/html/2404.05700#S1.SS1)

对 $j\leq N$ 求和，再用 Cauchy–Schwarz 和几何核的 $\ell^1$ 范数，得 $\sum_{j\leq N}X_j^2\geq c(N+1)$。特别地有无界尺度列 $F_{m(j)}(r_j)\geq c r_j^{-3/2}$。如果处在待排除分支 $p_*\geq3/2$，则对每个小 $\xi>0$ 有 $g(k)\leq C_\xi(1+k)^{-3/2+\xi}$。直接代入 DCP 两项的分母，都至多为 $C_\xi n^{3/2+\xi}$，所以对所有 $r\geq1$，
$$
F_m(r)\geq h(r)\geq c_\xi r^{-3/2-\xi}. \tag{CB5}
$$
同一论证里 $g(r)\geq c_\xi r^{-3/2-\xi}$，与分支定义合起来表明该分支有 $g(r)=r^{-3/2+o(1)}$。这里从临界原理推出端点，未先假设一个两点指数存在。

更强的幅度信息可用同题已有的[临界原宽密度证明，式 (1)、(10)](../20261207-gap-audit/work/magnetic-width-density.md)。对任意 $K_N\geq1$ 且 $\log(2+K_N)=o(\log\log N)$，在 $1\leq j\leq N$ 中满足
$$
r_j^{3/2}F_m(r_j)\geq r_j^{3/2}h(r_j)\geq(1-\Theta_M)K_N
\quad\text{对全部 }m \tag{CB6}
$$
的比例下极限至少 $1/2$。对 $K_N=(\log N)^\alpha$、$0<\alpha<1/604$，该下极限至少为 $\frac12(1-604\alpha)/(1-124\alpha)>0$。在平方边际 $p_*=3/2$ 上，每个固定 $\theta N\leq j\leq N$、$0<\theta<1$ 的窗口也有同一下盖（以窗口长作分母）。这些尺度只用于检验既定轨迹。加尾的规则和源位置没有随之改变。此处多用的原格输入是四点与泡图给出的低谷间距，不单是 DCP 的两点不等式。

这也给出了调后模型**自己的**连续倍尺乘积。令 $D_i(r_i)=F_i(2r_i)/F_i(r_i)$ 及 $s_i=\log[F_{i+1}(r_{i+1})/F_i(r_{i+1})]$。由 (31) 有 $\sum_i|s_i|\leq C$。直接在实际图上望远镜，
$$
\sum_{i<j}\big[\log D_i(r_i)+\tfrac32\log2\big]
=\log\!\left(\frac{r_j^{3/2}F_j(r_j)}{F_0(1)}\right)-\sum_{i<j}s_i .
$$
因此在 (CB6) 的好宽上，左侧至少为 $\log K_N-C$。例如取 $K_N=(\log N)^\alpha$，在所述正比例的终止宽上可得到 $\alpha\log\log N-C$ 的累计正余量。平均到每一步所需的是除以 $j$ 后仍严格大于零的无界尺度列。此处只有次线性的余量。

## 在有限的实际子图里读取证书

在平方边际分支给定 $\delta>0$。轴距 $r$ 的两枚源放在同一自由原盒 $\Lambda_r$ 中，距盒外边界至少 $L=\lceil r^{3/2+\delta}\rceil$，边界站数为 $O(L^2)$，例如取 $[-L,r+L]\times[-L,L]^2$。由[自由盒边界损失 (P8)](plane-source.md#在自由盒中读取原两点)，原格自由盒的加性损失至多 $C_\xi L^{-1+2\xi}$。用上面从 DCP 推出的 $g(r)\geq c_\xi r^{-3/2-\xi}$，取 $\xi$ 足够小满足 $(4+2\delta)\xi\leq\delta/2$，遂有相对损失 $O_\delta(r^{-\delta/2})$。还可直接把 (P8) 的揭示和全协方差证明用在穿孔图 $B$。其相互作用仅有最近邻，盒外相邻的未删站仍是分隔集，给定这些站后的条件模型只有确定外场。边界求和中的两点用 $G_B(x,u)\leq G(x,u)$，分母用 (CB5) 的 $h(r)$ 下界，便有 $0\leq1-G^{\mathrm f}_{B\cap\Lambda_r}(0,r e_1)/h(r)\leq C_\delta r^{-\delta/2}$。合并 (CB3) 得到
$$
F_m(r)\ \geq\ G^{\mathrm f}_{B\cap\Lambda_r}(0,r e_1)
 \ \geq\ [1-\Theta_M-C_\delta r^{-\delta/2}]\,g(r). \tag{CB7}
$$
因此 (CB5)、(CB6) 的固定探针对应一个有限、真实保留的铁磁子图，其边界费用在二幂尺度可和。式中 $\Theta_M$ 是固定穿孔因子。用 (CB7) 对各个宽作下界时只付一次，逐个倍尺比仍按全轨迹公式 (27) 结算。有限子图的数值就是有限 Ising 配分和的两源读数，并不要求先测出无限体积的 $g(r)$ 才能定义它。

## 从原轴推广到调后图的前侧磁窗

在 (CB3) 的删键积分中把终点换为 $y=(k,u)$、$k>0$。原 MMS 给每个背侧端点 $z$ 的 $G(z,y)\leq g(k)$，故对所有 $m$ 同时有
$$
F_m(0,y)\geq G_B^{\mathrm f}(0,y)\geq G(0,y)-\Theta_M g(k).
$$
这里 $F_m(0,y)$ 表示两枚原自旋在指定格点的两点函数。要在整个窗口上有正下盖，需要处理前侧方向差异造成的损失。

记 $R=2^j$。取常数 $b>2$，要求当前宽满足 $g(R)/g(R/2)\geq 2^{-b}$。由 $g(2^N)\geq c2^{-2N}$ 和轴向单调性，对 $1\leq j\leq N$，不满足此条件的宽度比例至多为 $2/b+O(1/N)$。固定 $0<e<1/8$，在正半空间取
$$
\mathcal C_j=\{(k,u):(1-2e)R\leq k\leq(1-e)R,\ \|u\|_\infty\leq e R/2\}.
$$
$\|y\|_1\leq R$ 保证 $G(0,y)\geq g(R)$。原轴两点为正测度的矩，Hölder 不等式给整数 $k\in[R/2,R]$ 上的对数凸插值 $g(k)\leq g(R/2)^{2(R-k)/R}g(R)^{1-2(R-k)/R}$。故在上述窗口 $g(k)\leq 2^{4eb}g(R)$。在原已取定的 $\Theta_M<1/2$ 下，选择 $e$ 足够小使 $2^{4eb}\Theta_M<1$，则 $F_m(0,y)\geq c g(R)$ 对窗口内所有站、所有 $m$ 成立。$e$ 只选择观测区域，调键不变。

具体取 $0<\alpha<1/604$、$K_N=(\log N)^\alpha$。令 $b$ 足够大，使 $2/b$ 小于 (CB6) 对应的正常数密度。故对所有充分大的 $N$，有至少 $c_\alpha N$ 个 $j\leq N$ 同时满足上述倍尺条件及 $g(2^j)\geq K_N 2^{-3j/2}$。在每个这样的前侧窗口均有
$$
\sum_{y\in\mathcal C_j}F_m(0,y)\geq c_\alpha K_N 2^{3j/2},
\qquad
\sum_{y\in\mathcal C_j}F_m(0,y)^2\geq c_\alpha K_N^2 .
$$
这里使用了在充分大 $j$ 时窗口至少有 $c_e 2^{3j}$ 枚站。各二幂窗口的轴向区间互不相交。故每个实际模型固定原点到前方的平方两点和（截断泡图）均满足
$$
\sum_{\substack{y\in H\\\|y\|_\infty\leq L}}F_m(0,y)^2
 \geq c_\alpha \log L\,(\log\log L)^{2\alpha}
 \qquad(L\text{ 充分大，全部 }m). \tag{CB8}
$$
同一结论对裸穿孔子图也成立。该证明同时使用原磁宽的发散幅度与轴向谱插值。单独对一条轴上的 (CB6) 求平方和并不能得到 (CB8)。

## 轴向前缀峰与指定幂环带

若关心单个最大增益，原缓存已有比 (CB6) 更高的前缀峰。对 $Y$ 充分大，它证明 $\log(2+\max_{1\leq r\leq Y}r^{3/2}g(r))\geq c\sqrt{\log\log Y\,\log\log\log Y}$，假设是三维各向同性临界最近邻无限自由态，无须两点指数存在。向下取整到二幂 $2^j\leq r<2^{j+1}$，由 $g$ 单调，振幅最多损失因子 $2^{3/2}$。以 $Y=2^N$ 代入 (CB3)，对实际的对角线读数 $X_j=2^{3j/2}F_j(2^j)$ 得
$$
\max_{j\leq N}\log(2+X_j)\ \geq\
c\sqrt{\log N\,\log\log N}-C. \tag{CB9}
$$
令 $N\to\infty$，选取的峰指标 $j\leq N$ 必有无界子列。将右端的 $N$ 换成较小的 $j$，并在大宽吸收常数，就得到物理距离上的直接表述：存在 $c'>0$ 及无界二幂列 $r$，使
$$
 F_{\log_2 r}(r)\geq r^{-3/2}
    \exp\!\big[c'\sqrt{\log\log r\,\log\log\log r}\big].
$$
实际上同一列上的纯删图 $h(r)$ 已有这一量级的下界。因而截至 $N$ 的某个终止宽，调后累计倍尺正余量也至少达到 (CB9) 的右端减去常数。该峰不保证落在最后一段幂环带中。[前缀峰原证明，式 (1) 后](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-lorentzian/work/marked-bubble-annulus.md) · [同题的前缀与外环区分](../20261207-gap-audit/work/bubble-density.md)

对指定幂环带还有独立的原格输入。设 $\mathcal B_Y=\sum_{\|x\|_\infty\leq Y}G(0,x)^2$。对任意预定 $0<\gamma<1/15$ 和 $0<\theta<1/2$，原格定理给 $\mathcal B_Y-\mathcal B_{Y^\theta}\geq c_{\theta,\gamma}\log Y\,(\log\log Y)^\gamma$。在 $p_*=3/2$ 分支可取任意固定 $0<\theta<1$。用严格介于所需 $\theta$ 和对应上端之间的 $\theta'$ 应用该式，保证整个计数壳位于目标区间。MMS 的原格上界在壳 $2^j\leq\|x\|_\infty<2^{j+1}$ 给出平方和至多 $C[2^{3j/2}g(2^j)]^2$。再用 (CB3) 得
$$
\sum_{\lceil\theta N\rceil\leq j\leq N} X_j^2
   \geq c_{\theta,\gamma}N(\log N)^\gamma,\qquad
\max_{\lceil\theta N\rceil\leq j\leq N} X_j
   \geq c'_{\theta,\gamma}(\log N)^{\gamma/2}. \tag{CB10}
$$
特别地，在该幂环带中至少有一个终止宽 $j$，从第一步起至该宽的真实倍尺正余量至少为 $(\gamma/2)\log\log N-C_{\theta,\gamma}$。式 (CB9)、(CB10) 对裸穿孔图的轴值也成立。前缀峰使用以前的多环四源估计，幂环带使用已有的分布式内源及同窗四阶估计。(29) 的作用是给这些原格增益提供一个逐层保留的磁源见证。[固定幂环带的范围与端点分支](../20261207-gap-audit/work/bubble-density.md#每个固定幂环带中的平均壳质量) · [幂次改进，式 (10) 后](../20261207-gap-audit/work/distributed-source.md#全宽唯一协方差与无条件泡图增长)

(CB1)、(CB2) 是未改区域与临界有限集判据给出的独立证书。(CB4)–(CB10) 用到原格的临界二点或四点定理。已有的发散幅度为物理原距的次幂因子，其对数除以 $\log r$ 可以趋零。上述各式尚无固定 $\epsilon>0$ 的 $r^{-3/2+\epsilon}$ 无界尺度下盖。
