# 一次能改变体窗方差的删除必须走入多深

用[最终接缝的揭示](terminal-erasure.md)，设 \(Z_i=H(U_i,J_{>i})\) 是终端原磁化方差的条件期望，\(Z_0=V-C\)，\(Z_n=v_\mathrm{end}\)。体窗支撑距缝 \(c_0R\)，盒长为 \(O(R)\)，权重为固定非负光滑形状的缩放、总重一。其无限格方差记为 \(V_\infty\asymp\chi_R/R^3\)。写 \(b=1+B_{\lceil C_0R\rceil}\)。以下界对揭示顺序一致。

## 弱变化的累积上限

在每条实现上分别写 \(V_i=\langle M_{U_i}^2\rangle\)、\(C_i=\langle M_{U_i}\theta M_{U_i}\rangle\)，均用尚未查的全部原键。一步只去掉本次缝强及已接分量的顶点和键。正窗与 GKS 给 \(V_i,C_i\) 各自逐步不增。虽然差 \(Z_i=V_i-C_i\) 是鞅，路径总变差受两个单调量共同控制，并满足
\[
 \sum_{i=1}^n |Z_i-Z_{i-1}|
   \le (V_0-V_n)+(C_0-C_n)\le 2V_\infty .                            \tag{1}
\]
此处下标 \(0,n\) 表揭示步数，尤其 \(C_n=0\)。因此任意 \(a>0\) 都有
\[
 \sum_{|\Delta Z_i|\le a V_\infty}(\Delta Z_i)^2\le 2a V_\infty^2.
\]
在一条无界尺度列上，\(\operatorname{Var} v_\mathrm{end}\ge cV_\infty^2\) 等价于有固定 \(a,p>0\) 使 \(\Pr(\max_i|\Delta Z_i|\ge aV_\infty)\ge p\)，允许改变两边的常数。向前用 \(\operatorname{Var}v_\mathrm{end}=E\sum(\Delta Z_i)^2\le2V_\infty E\max_i|\Delta Z_i|\) 及 \(0\le Z_i\le V_\infty\)，向后直接用平方和。任一个这样的跳动都足以给原场非高斯。也有 \(E\max_i|Z_i-Z_0|^2\le4\operatorname{Var}v_\mathrm{end}\)。该等价专指这一删除域机制。原场还可能通过其它四点项得到缺口。

若本次关闭，\(|\Delta Z_i|\le C t_i q(cR)^2\)，这由同一实际图的单键有限差和磁窗至面站的两条腿得到。若本次打开并删去 \(K\)，先只去掉这枚增量，再删除 \(K,\theta K\)。当 \(1+\operatorname{diam}_\infty K\le l\le c_1 R\) 时，它们分别位于以实际面站为中心的 \(O(l)\) 盒中。两条物理协方差的损失分别由[小盒磁捕获界](bulk-capture.md)控制。于是
\[
 \frac{|\Delta Z_i|}{V_\infty}
 \ \le\ \frac{Cq(cR)^2}{V_\infty}
          \left[1+l^{3/2} b_{Cl}^{3/2}\right]
 \ \le\ Cb^2(l/R)^{3/2}.                                               \tag{2}
\]
最后用 \(q(cR)\lesssim V_\infty\)、\(q(cR)\lesssim R^{-3/2}\sqrt b\)。因此，固定份额 \(aV_\infty\) 的打开步必须删除直径至少 \(c_a R/b^{4/3}\) 的**一枚**内部电流分量。在 \(q(R)=R^{-3/2+o(1)}\) 分支，关闭及直径至多 \(R^{1-\epsilon}\) 的全部步，其平方贡献除以 \(V_\infty^2\) 至多 \(R^{-3\epsilon/2+o(1)}\)，任意固定 \(0<\epsilon<1\)。这里使用 (1)，无须给大量小分量各付一次最坏误差。

## 薄膜限制

一张自由临界膜的厚度为 \(d\ge1\)，两个原站的切向间距为 \(l\ge2d\)。同一结论适用于它的任意物理自由子图及键弱化。令 \(b_l=1+B_{\lceil C_0 l\rceil}\)。有一致上盖
\[
                   G_{\rm film}(x,y)\le C
           \exp\!\left[-\frac{c}{b_l^2}\sqrt{\frac l d}\right].        \tag{3}
\]
全高斯反设下，已有[真膜在 \(l\ge d^{1+\eta}\) 时的伸展指数尾](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-yang-mills-transfer/work/face-path-survival.md)。这里保留有限半径的泡图费用。

取以 \(x\) 为中心、切向半宽 \(l/4\) 的膜内柱 \(P\)，令 \(T=b_l^{-2}\sqrt{l/d}\)。有界 \(T\) 由 \(G\le1\) 处理。大 \(T\) 时在柱内冷却，使用[局部冷长](bulk-capture.md#一次访问的局部厚度)，令 \(r=\lfloor c_0 l/T\rfloor\)、温差 \(D b_l^{3/2}/r^{3/2}\)。\(T\le\sqrt l/b_l^2\) 保证该温差足够小。在柱中少于 \(k=\lfloor c_2 l^{3/2}/(b_l^{3/2}\sqrt T)\rfloor\) 个不同站的原骨架，其未归一权至多 \(C e^{-cT}\)，因为在混合温度下可以从起点迭代锐集，终点一直在柱外，末次磁腿可用一。[有序骨架降温](../../20261130-euclidean-parity-tensor/work/thermally-filled-backbone.md)

对其余骨架，加一份独立同温无源电流。在两流支撑之并的每个分量上赋独立公平号，两份独立 Ising 的重叠自旋给出
\[
 G(x,y)\Pr^{xy}(|\gamma\cap P|\ge k)
 \le 2e^{-gk}\,E_{\sigma,\tau}\exp\!\left(g\sum_{u\in P}\sigma_u\tau_u\right)
 \qquad(g\ge0).
\]
确实，磁根在柱中占至少 \(k\) 站时，其符号给因子 \(\cosh(g|K\cap P|)\ge e^{gk}/2\)。插入两个左色磁标的全权等于 \(E[\sigma_x\sigma_y\exp(g\sum_P\sigma\tau)]\)，由无磁标的正指数期望上盖。[有源折叠权](folded-current.md#一枚子盒的正权图)

以 \(\Gamma\) 表全格二点限制到 \(P\) 的矩阵。展开指数，逐项用零场铁磁普通偶矩的 Wick 上盖，比较两份独立协方差为 \(\Gamma\) 的高斯向量的内积。若 \(g\|\Gamma\|\le1/2\)，所得行列式上盖为 \(\det(I-g^2\Gamma^2)^{-1/2}\le\exp(Cg^2\operatorname{tr}\Gamma^2)\)。行和与三维平方泡图分别给 \(\|\Gamma\|\le C d\sqrt{l b_l}\)、\(\operatorname{tr}\Gamma^2\le C d l^2 b_l\)。前一界把各横层按二维壳求和并用 Cauchy–Schwarz。取 \(g=c k/(d l^2 b_l)\)，满足算子范数条件。所得指数上盖为 \(2\exp[-c k^2/(d l^2 b_l)]\)，此处 \(k^2/(d l^2 b_l)\asymp T\)。两部分相加得 (3)。

## 水平伸展如何约束深度

对折叠真空的一枚普通分量 \(K\)，固定其准确站集及内部图，其权含一个与外宿主有关的因子 \(\mathcal Z(D-K)/\mathcal Z(D)\)。折叠配分 \(\mathcal Z(D)\) 与归一自旋双盒配分之比为逐站常数 \(2^{|D|}\exp(-\sum j_u)\)。若固定 \(K\subset P\subset D\)，将原宿主换为只含 \(P\) 的双盒，这个外部比值只增大。证明时对加回 \(K\) 的物理键逐条积分，较大宿主有更多非负边且其相同键能由 GKS 增大。指定分量的内部权和边界零电流权相同。

对 \(x,y\in P\)，据此把 \(K_x\subset P,\ y\in K_x\) 的概率上盖于小宿主中的折叠连通率。后者至多为小宿主上的原同侧二点 \(G_{H(P)}(x,y)\)。为证，在零源分量上按[折叠符号](folded-current.md)取 \(q_x=\sigma_x\sigma_{\theta x}\)。给定 \(q\)，电流是同号诱导图中的普通 \(2\beta_c\) 无源电流。补一份独立真空，连通概率至多是条件同号图二点 \(g_q(x,y)\) 的平方，继而至多为 \(g_q(x,y)\)。对 \(q\) 平均 \(g_q\) 正好是原同侧自旋二点。不同符号时 \(g_q=0\)。

取 \(P\) 为缝旁深度 \(d\) 的层，\(H(P)\) 由厚 \(2d+O(1)\) 的原自由膜支配。选定 \(a>0,A>0\)，设
\[
                d_*=\left\lfloor
                c_{a,A}\frac{R}{b^{16/3}[\log(2+R)]^2}\right\rfloor . \tag{4}
\]
在 \(d_*\ge1\) 时，以至少 \(1-O(R^{-A})\) 的概率，所有可能造成 \(|\Delta Z_i|\ge aV_\infty\) 的打开步都删除了伸到深度 \(d_*\) 的分量。确实，若 (2) 要求的直径发生在更浅的层内，可在该层取两个相距 \(l\ge c_aR/b^{4/3}\) 的切向站。由 (3)，其同属一枚始终留在层内的分量的概率至多 \(C\exp[-c\sqrt{l/(2d_*+2)}/b^2]\)。当 (4) 的右端未取整量较小但仍至少一，可用 \(2d_*+2\le4d_*\)。选 \(c_{a,A}\) 后对至多 \(O(R^6)\) 对站求和即得结论。关闭步在此非空尺度范围也被 (2) 的 \(l=1\) 排除。伸展与深度是原最终真空的性质，对如何选择揭示顺序一致。在平方边际 \(b=R^{o(1)}\)，(4) 给出 \(R^{1-o(1)}\) 的必需纵深。

相反，[深内盒的计数](bulk-capture.md#实际被命中的介观盒)在可用尺度给真实分量到达固定比例深内区的正概率。尚缺的是它们在被揭出时对两条**仍保有未来缝键**的磁通造成的差，是否能以固定正概率达到 \(aV_\infty\)。仅有纵深、体积或面接触数还未定价这个差。
