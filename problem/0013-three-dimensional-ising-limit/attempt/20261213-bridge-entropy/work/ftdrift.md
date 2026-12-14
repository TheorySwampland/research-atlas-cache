# 同一铁磁模型中可指定的根磁幅与不变的体标度列

## 1　把有限环的远磁极限变成一份无限格的真实远距律

采用[分层解析增量](ftring.md)、[稀疏改键 (1)–(5)][ann]及所引候选输入。此处是辅助的**非平移不变**模型。以原点为根 $o$，取[分层稿](ftring.md)的同一 $D,r_j,E_j$，同时实施所有片上的最近邻改动 $z_j u_e/\mathcal D_{r_j}$，取实剂量，$\sup |z_j|$ 充分小且 $z_j\to0$，不要求可和。全为严格正耦合。记所得无限体积自由态为 $E_z$，$n(R)=\max\{j:r_j\le R\}$。则以下为纸面候选结论。

* 用**原格**单位 $g_R$，任意有限个固定体磁窗的联合矩与原格之差趋零。因而两格在同一格距序列有相同的体磁极限。
* 对任意固定 $m$，取距根及两两间距均在 $[cR,CR]$ 的格站 $y_1,\ldots,y_m$，有一致关系
$$
 \boxed{\begin{aligned}
      E_z\prod_i\sigma_{y_i}
           &= E\prod_i\sigma_{y_i}+o(g_R^m),\\
      \frac{E_z[\sigma_o\prod_i\sigma_{y_i}]}{M_{n(R)}}
           &= E[\sigma_o\prod_i\sigma_{y_i}]+o(g_R^{m+1}).
 \end{aligned}}                                                     \tag{1}
$$
这里 $M_j$ 恰是[分层稿](ftring.md)对前 $j$ 片定义的远荷。非平凡奇偶阶中右边主项分别可比于 $g_R^m,g_R^{m+1}$，由原格 GKS 和 Wick。特别同一无限模型中，**每个方向**均有 $G_z(o,y)/G(o,y)\sim M_{n(|y|)}$，允许测点直接落在改动片上。

取正片。对任意给定实数列 $v_j\to0$，将有限个早期值改小后，均可让
$$
               G_z(o,y)/G(o,y)\sim
                       \exp\!\left(\sum_{j\le n(|y|)}v_j\right) .    \tag{2}
$$
例如指定 $v_j$ 为 $\epsilon\sin(\log(j+1))$ 的一阶差分，取零阶值为零。所得比值有一整段聚点，且逐层实际剂量平方可和。此时任意固定倍率的比值漂移均趋零。这是严格的慢漂移实现，不要求原格本身已知有幂律。

## 2　切出中间一段

固定大整数 $k$，写 $n=n(R)$，先送 $R\to\infty$。内片为前 $n-k$ 片，内壁 $\Sigma$ 半径 $s=4r_{n-k}$，外壁 $\Lambda$ 半径 $L=4r_{n+k}$，余下 $j>n+k$ 的片都在外壁外。对充分大的 $k$ 有 $s/R,R/L\le C D^{1-k}$。先用有限图或任意外壁条件，所有下文的界一致于外部，因此适用于自由耗尽，实际用自由态的翻号对称。

在真空中记内侧的两份壁函数
$$
       P=\frac{E[\sigma_o B_{n-k}\mid\Sigma]}{\ell(\sigma_o B_{n-k})},
              \qquad Q=\frac{E[B_{n-k}\mid\Sigma]}{E B_{n-k}} .
$$
由[分层稿第 2–3 节](ftring.md)，$E|P|\le C g_s,\ \ell(P)=1$，$Q\ge0,\ EQ=1$。给 $\Lambda$ 的固定图样 $b$，在参考真空的该条件下取平均。以 $V$ 表中间 $2k$ 片的权乘积，$F=\prod_i\sigma_{y_i}$，则目标的两份条件矩分别为
$$
          \frac{E[Q V F\mid b]}{E[Q V\mid b]},\qquad
      M_{n-k}\ \frac{E[P V F\mid b]}{E[Q V\mid b]}.                \tag{3}
$$
这是两次有限区域最近邻分隔。外部所有改变只影响 $b$ 的混合。也可以先给 $\Lambda$ 再做内片，因格上真空给定 $\Sigma$ 后内核不变。

固定 $k$，中间各片的改动 $d$ 满足
$$
       a(d)\le C\sum_{n-k<j\le n+k}|z_j|=o_k(1),
$$
由[单片 (2)][sheet]的 $p_l/p_r\le C(r/l)^{2-\eta}$ 逐档求和。全部改动和各磁点到两壁均有 $c_k R$ 的缓冲。故
$$
 \begin{split}
   E[V\mid\Sigma,\Lambda]/E V&=1+o_k(1),\\
   E[V F\mid\Sigma,\Lambda]/E[V\mid\Sigma,\Lambda]
                      &= E[F\mid\Sigma,\Lambda]+o_k(g_R^m).
 \end{split}                                                       \tag{4}
$$
第一式由[稀疏改键 (3) 后][ann]的外记录比。说明第二式在有内孔时的依据。沿中间改动线段求导，每条热键 $e$ 到最近磁点的距离记 $l\ge1$。若 $l\gtrsim_k R$，对各磁点和减去固定壁均值的键作互离小盒预测，付 $C_k g_R^m p_R$。若 $l\ll_k R$，先在最近磁点和热键各自半径小比例 $l$ 的盒预测，减去键的一份固定常数，两个预测范数乘积至多 $C g_l p_l$。键所减常数可取对翻号配对壁相同的值。乘积翻号奇，传至半径 $c'_k R$ 的壁再付 $C_k g_R/g_l$。有界 $l$ 直接把奇乘积传出。余下磁点各付 $C_k g_R$。协方差的均值乘积也由这些上盖控制。这正是该稿第 2 节的证明，各盒避开两壁即可。故导数至多 $C_k g_R^m p_l$，求和得 (4)。未动时 $|E[F\mid\Sigma,\Lambda]|\le C_k g_R^m$ 由小盒预测。

将 (4) 代入 (3)，内外壁分离赔率给任意 $b$ 下 $E[Q\mid b]\asymp1$、$E[|P|\mid b]\le C g_s$。对固定 $k$，$g_s/g_R$ 有界，故可删掉 $V$，代价在第一式为 $o_k(g_R^m)$，第二式除以 $M_{n-k}$ 后为 $o_k(g_R^{m+1})$。这个次序避开了对全体片的总剂量作小量假设。

## 3　把两端还原成真空

先把 $F$ 各点预测到半径小固定倍 $R$ 的独立小盒壁，乘积 $\widetilde F$ 范数至多 $C g_R^m$。这一步在删掉 $V$ 后完成，小盒离 $\Sigma,\Lambda$ 都有固定的 $R$ 级缓冲。用[有号首项 (2)][signed]，外读数取 $\widetilde F\,1_{\Lambda=b}/\Pr(\Lambda=b)$，内读数分别取 $Q,P$。由 $Q$ 偶、$P$ 奇及其归一，
$$
 \begin{split}
    E[Q F\mid b]&=E[F\mid b]+O((s/R)^\zeta g_R^m),\\
    E[P F\mid b]&=E[\sigma_o F\mid b]+O((s/R)^\zeta g_R^{m+1}),\\
    E[Q\mid b]&=1+O((s/R)^\zeta).
 \end{split}                                                       \tag{5}
$$
第二式中有号首项的 $g_R/g_s$ 与 $E|P|\le Cg_s$ 相乘是关键。再在根处也取半径小固定倍 $R$ 的预测，按真空赔率去掉 $b$，另付 $O((R/L)^\alpha)$ 乘各自的磁价格。所有 (5) 的常数现在均独立于 $k$。对固定 $k$，$M_{n-k}/M_n\to1$，由[解析增量 (1)](ftring.md)。先对外表积分，送 $R\to\infty$ 再送 $k\to\infty$，得 (1)。$m=1$ 时取 $R=|y|$ 即为所需，范数选择只影响有界多个末项。(2) 直接由[解析增量第 4 节](ftring.md)逐步实现。

## 4　体窗包含根和碰撞

对有界区域中的任意磁标签，把 $d_i$ 取成站 $i$ 到其余标签和根的最短距离，截在一以上。每个半径小倍 $d_i$ 的盒内总改动量 $a$ 统一小，因为这盒距根可比于站的根距，至多碰到固定片数。不同盒的内部互不相邻。预测到各自壁，用[稀疏改键 (2)][ann]得逐点乘积上盖 $C_m\prod_i g_{d_i}$。有界 $d_i$ 无须预测，对重合站保留原乘积即可。除以 $g_R^m$ 后，缩放坐标中的上盖由各点至其余点和原点最短距的 $-\beta$ 次幂相乘，$\beta<1$。格胞内按物理距离可增大固定常数。此上盖局部可积，例如将最近邻选择展开为有限个有向图，树叶逐个积分，二环付 $2\beta<3$，更长环可先对一顶点用 Cauchy 再删链。故 (1) 第一式给所有体窗矩。二次界同样给局部负 Sobolev 紧性，极限由真空矩确定。

**关于 C。** 这给出一个必须区分的现象。即使全体体窗的极限资料逐列完全相同，把一枚宏观磁腿固定在非齐次中心仍能测到人为规定的漂移。它不构成 Comparator C 的反例。原格在每一站的平移等价性，恰是这种构造没有保留的条件。将此法用于 C，仍须把所有中心共用的、补温后的作用与单根的局部乘因子分离开。

[ann]: ../../20261213-single-source-dynamics/work/annulus.md
[sheet]: ../../20261211-conformal-locality/choice/seam/sheet.md
[signed]: ../../20261211-tangent-uniqueness/higher/signed.md
