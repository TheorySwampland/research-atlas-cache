# 用同簇双标检验两个折叠域的排斥

取原临界自由盒的镜像折叠。记整盒总磁化方差为 \(U^2\)，折叠 FK 簇的磁质量为 \(a_C=2|C|/U\)。同号域的 \(X=\sum a_C^2\) 和异号域的 \(Y=\sum a_C^2\) 满足 \(EX=1,EY\le1,EX^2,EY^2\le3\)。已有 \(0\le H_L=-\operatorname{Cov}(X,Y)\le d_I\)，其中 \(d_I\) 是原整盒归一化负四阶。域内增函数在两个互补域之间负相关。[原分域与固定窗回传](seam-fold.md)

## 一种固定的标记实验

半盒每个原站独立放均值 \(2\lambda/U\) 的 Poisson 标记。令 \(B_+\)、\(B_-\) 分别表示对应域内至少有一枚 FK 簇收到两枚或更多标记。给定划分，一枚质量为 \(a\) 的簇没有发生双标的概率是 \(u_\lambda(a)=(1+\lambda a)e^{-\lambda a}\)。同一域中令
\[
 K_\lambda=1-\prod_C u_\lambda(a_C),\qquad W_\lambda=2K_\lambda/\lambda^2.
\]
这是条件碰撞概率及其归一值。两域的标记独立，所以
\[
 d_I\ge H_L\ge H_{L,\lambda}
 =\frac4{\lambda^4}\{\Pr(B_+)\Pr(B_-)-\Pr(B_+\cap B_-)\}\ge0.             \tag{1}
\]
要证明它，把两枚质量 \(a,b\) 的簇合并。只有它们原先各有一标、其余簇均无双标时才会新生事件，故
\[
 \Delta W_\lambda=2ab\,e^{-\lambda(a+b)}\prod_{C\ne a,b}u_\lambda(a_C)\in[0,2ab].
\]
添孤立质量 \(a\) 的增量也介于 0 与 \(a^2\)，由 Poisson 标点对数的期望得出。因此 \(W_\lambda\) 及 \(X-W_\lambda\) 均随同号域的添点、并簇增加，异号域同理。条件 FK 随域增大及归属 FKG 给 (1)，也说明每一步被舍的协方差贡献均非负。

反过来，对**任何预先固定的** \(\lambda>0\)，\(\limsup H_L>0\) 即迫使式 (1) 的标记概率差沿某子列有固定正下界。具体地，设 \(C>0\)，\(r=\exp[-\lambda\sqrt{2C}-\lambda^2 C/2]\)。合并前 \(X<C\) 时 \(a+b\le\sqrt{2C}\)，所有其余无碰撞因子的乘积至少为 \(e^{-\lambda^2 C/2}\)。所以 \(\Delta W_\lambda\ge r\,\Delta(X\wedge C)\)。添孤立质量时可先把新质量截为 \(\sqrt C\)，再用 \(1-(1+t)e^{-t}=\int_0^t v e^{-v}dv\) 得同样的界。当 \(X\ge C\) 时封顶值已经饱和。于是 \(W_\lambda-r(X\wedge C)\) 也单调，进而
\[
 H_{L,\lambda}\ge r^2[-\operatorname{Cov}(X\wedge C,Y\wedge C)]\ge r^2(H_L-6/C).
\]
最后一步是原封顶误差。可先按假定的正余量选定有限 \(C\)。这证明了等价性；所给比较常数可以很小。

## 真正改动接缝耦合

在同号域施加“全域无同簇双标”的条件。积分掉标记后，整张构形的相对权重为 \(P_0=\prod_{C\subset +}u_\lambda(a_C)\)。各层并簇时，开键合并两枚实际磁质量 \(a,b\) 所需的额外权重恰为
\[
 \frac{u_\lambda(a+b)}{u_\lambda(a)u_\lambda(b)}
 =\frac{1+\lambda(a+b)}{(1+\lambda a)(1+\lambda b)}.
\]
闭键及不改变分量的开键的额外倍率为一。初始叶簇的权重和历次合并倍率相乘，精确给最终权重。下一层使用已经合并的质量。精确采样可在原完整模型上以 \(P_0\) 作接受率；若按层生成，应保留未来的条件配分函数。由 Jensen 有 \(EP_0\ge e^{-\lambda^2/2}\)。异号域在修改前后的真实碰撞率满足
\[
 \Pr(B_-\mid B_+^c)-\Pr(B_-)
  = \frac{\lambda^4 H_{L,\lambda}}{4\Pr(B_+^c)} .
\]
这是在固定 \(\lambda\) 时把修改端读数接回原盒的恒等式。

小强度还有同类的定量版本。原分布与施加无双标条件后的构形分布，总变差至多为 \(\Pr(B_+)\le\lambda^2/2\)，可用原构形与标记的联合抽样直接耦合。由 \(t-\log(1+t)\) 的二阶展开与 \(1-e^{-s}\ge s-s^2/2\) 得
\[
 0\le X-W_\lambda\le(2\lambda/3)\sum a_C^3+(\lambda^2/4)X^2 .
\]
结合负相关、\(E\sum a_C^3\le E X^{3/2}\le\sqrt3\)，得到 \(0\le H_L-H_{L,\lambda}\le(4\sqrt3/3)\lambda+3\lambda^2/2\)。因此取 \(\lambda_L\to0\)，两模型有相同场子列极限，修改引起的异号域响应按 \(4/\lambda_L^4\) 放大后等于 \(H_L+O(\lambda_L)\)。该比较没有给 \(H_L\) 的统一正下界。

## 原二点已能保障边际事件

在原好尺度上，存在与 \(L\) 无关的 \(m>0\) 使 \(EY\ge m\)。在左半盒选一个边长 \(b\asymp\epsilon L\) 的立方体 \(Q\)，距镜面至少 \(L/8\)。其磁化方差至少为 \(c b^3\chi_b\)，与镜像块的磁化协方差至多为 \(C b^6\chi_L/L^3\)。后者用相距宏观距离的二点上界。滑动尺度界 \(\chi_L/\chi_b\le C(L/b)^2\) 使两者之比（跨块除以块内）至多为 \(C'\epsilon\)。固定足够小的 \(\epsilon\)，则 \(E(M_Q-M_{Q^*})^2/U^2\ge c'\epsilon^5\)。异号域连接核逐点非负，由此得到整个异号域的所需下界。[自由盒块方差与滑动尺度界](scale-allocation.md#一层在多大程度上改变整盒) · [远距二点上界](../../20261205-four-source-bubble/crossover.md)

对一域的 \(T=X\) 或 \(Y\)，有
\[
 K_\lambda\ge1-\exp\{-\lambda^2 T/[2(1+\lambda\sqrt T)]\}.
\]
这是 \(t-\log(1+t)\ge t^2/[2(1+t)]\) 的逐簇求和。Paley–Zygmund 和上述一、二矩界确保固定 \(\lambda\) 时两个碰撞事件各自都有统一正概率。两者同时碰撞相对于边际乘积少多少，仍须控制联合律。

## 只读少量站能带回多少

令 \(F_c(A)=E[X\wedge c\mid A]\)，\(G_e(A)=E[Y\wedge e\mid A]\)，\(I_x=1_{x\in A}=(1+\sigma_x\sigma_{x^*})/2\)。对只查询归属标签的决策树，记完整前缀为 \(\mathcal T\)，站 \(x\) 被查询的概率为 \(\delta_x\)。已结算的非负鞅贡献满足
\[
 0\le-\operatorname{Cov}(E[F_c\mid\mathcal T],G_e)
 \le c\sum_x\delta_x q_xq_{x^*},\qquad q_x=\langle S\sigma_x\rangle .
\]
确实，\(e-G_e\) 递增。分别对它与 \(E[F_c\mid\mathcal T]\) 的阈值指示函数使用单调测度的双函数 OSSS，积分阈值后有上界 \(c\sum_x\delta_x\operatorname{Cov}(e-G_e,I_x)\)。\(E[(Y-e)_+\mid A]\) 递减，所以该单站协方差至多为 \(-\operatorname{Cov}(D^2,I_x)\)。展开有符号磁窗，GKS 和 Lebowitz 给
\(0\le\operatorname{Cov}(\sigma_u\sigma_v,\sigma_x\sigma_{x^*})\le G_{ux}G_{vx^*}+G_{ux^*}G_{vx}\)，求和即得 \(q_xq_{x^*}\)。允许依赖过去的选点及独立外部随机数。[Hutchcroft 定理 2.2 与式 (2.3)](https://arxiv.org/pdf/1901.10363) · [此前的非负前缀](seam-fold.md#非负的逐站贡献)

由 \(\max q_x\le C\chi_L/U\)，这个上界为 \(Cc\,(\chi_L/L^3) E|\mathcal T|\)，这里 \(|\mathcal T|\) 数查询到的不同站。旧 \(3/2\) 分支上，若希望从这样的前缀取固定正额，平均至少需要 \(c' L^3/\chi_L=L^{3/2+o(1)}\) 个标签。双标试验本身只投放平均 \(\lambda L^3/U=L^{3/4+o(1)}\) 枚标记。测出它们是否同簇还需要连接几何的信息。此查询界适用于只读归属的算法，不度量整簇 oracle 或物理键查询的成本。

## 双桥的局部试验

逐站鞅还给一条有限盒的正向几何下界。在半盒的内点 \(x\) 暂时移除一对镜像物理站，分别在删点后的两个归属域读真实 FK 簇。以 \(M_x=\sqrt{m_1^+m_2^+m_1^-m_2^-}\)，其中每色取邻接 \(x\) 的两枚最大不同簇的站数，缺两枚则取零。若 \(\mu_x^0\) 为删物理站对后的正确 Gibbs 律，\(t=\tanh(2\beta)\)，\(B=\cosh^2(6\beta)\)，\(\epsilon=(1+e^{12\beta})^{-1}\)，则
\[
 H_L\ge\epsilon(1-\epsilon)\left(\frac{8t^2}{B}\right)^2
      \sum_{x\ {\rm 内点}}\left(\frac{E_{\mu_x^0} M_x}{U^2}\right)^2.
\]
此处内点避开所有盒面及镜面。加回 \(x\) 时，旧 FK 边的边际随机支配删点图。新增星边即使给定其它边，开率也至少为 \(t\)。若每色的两枚邻簇此前尚未被额外旧边合并，连到它们的两条星边同时开的概率至少为 \(t^2\)。若已合并，其平方质量增益已经发生。故给定其余归属，该色二阶的插点增益至少为 \(8t^2 E[m_1m_2]/U^2\)。

给定鞅前缀，下一站取 1 的余标号条件律支配取 0 的条件律。对于递增的条件二阶（异号侧取相反数），两种归属的条件均值之差分别下盖在这两种余标签分布中平均的直接插点增量，故也下盖在它们的混合分布中平均的增量。\(x\) 的条件取值概率在 \([\epsilon,1-\epsilon]\) 中，由给定其它物理自旋时的有限能量界得到。对两边乘积先用 Cauchy–Schwarz 下盖以平均几何均值的平方，再对前缀用 Jensen。给定余标签，两域的删点 FK 可独立抽样。原余标签的边际与 \(\mu_x^0\) 的边际之比至少为 \(1/B\)，因为恢复两个非相邻物理点的配分因子是 \(4\cosh(\beta h_1)\cosh(\beta h_2)\in[4,4B]\)。这给出上式，对所有站按预定顺序加总。

固定删点簇图时还有一个准确的星形更新。若邻簇 \(j\) 有 \(n_j\) 条物理边通向新站，重新赋予旧图权重 \(W=\prod_j\cosh(2\beta n_j)\)，再独立以 \(t_j=\tanh(2\beta n_j)\) 接到邻簇。以未归一站数计，原平方和 \(T\) 的条件增量为
\[
 \frac{\operatorname{Cov}(T,W)}{EW}+
 E^W\!\left[1+2\sum_j t_j m_j+2\sum_{j<k}t_j t_k m_jm_k\right].
\]
第一项是整域原簇分布的改变，第二项是星的直接合并。权重和加星后平方质量的条件期望对旧开边递增，可用 FK 正关联直接以原测度的平均直接增量作下界。

每个尺寸六条链、每链 192 份。逐站单独用删去镜像对的配分因子倒数重权。在 \(16^3,32^3,64^3\)，两色分别至少有两枚邻簇的频率约为 0.649、0.635、0.626。令 \(N\) 为纳入的内点数，取空间平均 \(\overline{E M_x}\)，\(N(\overline{E M_x}/U^2)^2\) 分别为 \(1.43\times10^{-4},1.63\times10^{-5},1.32\times10^{-6}\)。保留所有邻簇的直接加星项，同类几何读数为 \(2.32\times10^{-4},2.08\times10^{-5},1.44\times10^{-6}\)。这些数字描述所选局部下界的质量项，尚未计入改变整域簇分布的协方差，亦不构成 \(H_L\) 的上界。[计算](../script/seam-fold-cavity.py) · [64³ 删点对照](../output/seam-fold-cavity-star-64-6-192.json)

## 原构形上的标记读数

以此前独立估计的 \(U_{\rm ref}\) 固定标记强度，主试验 \(\lambda=1\)。在同一 FK 构形上解析积分标点，边际概率乘积用不同原链估计。与封顶试验逐行配对。按原盒真实方差单位报告下界时，式 (1) 的系数改为 \(4(U_{\rm ref}/U)^4/\lambda^4\)；删一条原链时重新归一。

| 自由盒边长 | 独立概率减去同盒概率，百分点 | 对原整盒负四阶的下界估计 |
| ---: | ---: | ---: |
| 32 | \(0.286\pm0.013\) | \(0.01145\pm0.00040\) |
| 64 | \(0.238\pm0.008\) | \(0.00966\pm0.00027\) |
| 128 | \(0.218\pm0.015\) | \(0.00799\pm0.00047\) |
| 256 | \(0.294\pm0.063\) | \(0.00950\pm0.00191\) |

在 \(256^3\)，两域同时碰撞的独立预测为 4.924%，实际为 4.630%。按同一批数据，禁止同号域碰撞后，异号域碰撞率的上升估为 \(0.414\pm0.090\) 个百分点。把强度降为 1/2，归一后的四阶下界估为 \(0.02462\pm0.00513\)。主试验复用原来的 FK 构形，八条原链的误差反映抽样波动。这些结果支持优先研究改后异号域对整枚同号簇的响应；直接在一个站接合四枚邻簇的数值表现较弱。当前仍缺精确临界、无界好尺度上的正余量。[32](../output/seam-fold-mark-32-8-256.json) · [64](../output/seam-fold-mark-64-8-256.json) · [128](../output/seam-fold-mark-128-8-128.json) · [256](../output/seam-fold-mark-256-8-64.json)

在尝试目录重放。采样使用本机 Metal，原始构形和摘要均保存在 output 内。

~~~sh
mkdir -p output/raw/seam-fold-mark output/raw/seam-fold-cavity
clang++ -O3 -std=c++20 -fobjc-arc -framework Metal -framework Foundation script/seam-fold-clip.mm -o output/raw/seam-fold-mark/sample
clang++ -O3 -std=c++20 -fobjc-arc -framework Metal -framework Foundation script/seam-fold-cavity.mm -o output/raw/seam-fold-cavity/star
output/raw/seam-fold-mark/sample --verify
output/raw/seam-fold-cavity/star --verify
python3 script/seam-fold-mark.py --sides 32 64 128 256 --collect
python3 script/seam-fold-cavity.py 16 32 64
~~~

## 单站加回时整域重权付了多少

固定删点域和归属，记 \(R=\operatorname{Cov}(T,W)/EW\)，\(G=1+2\sum_j t_jm_j+2\sum_{j<k}t_jt_km_jm_k\)。上文的完整插点增益是 \(R+E^W G\)。积分掉星边后，一条旧边若连接两个尚未合并、分别有 \(i,j\) 个端口的簇，其热浴开率变为 \(p r/[p r+2(1-p)]\)，其中 \(p=1-e^{-4\beta}\)、\(r=1+t_it_j\)。该核随其余开边增加，并支配普通旧键核。三条链共用更新随机数：普通链从删点平衡态起步，两条倾斜链分别从同一状态、全开状态起步。用两条倾斜链的旧簇平方和各减普通链读数，就夹住 \(R\) 的条件均值。所有已采报告在第 16 扫末两条倾斜链均已合流，表列第 17 至 32 扫的平均。两域的比值为删点权重下 \(R\) 与 \(E G\) 的外层均值之比。[耦合与精确小图核验](../script/seam-fold-tilt.cpp)

每份原构形均匀选一个半盒内点，以 \(w=[\cosh(\beta h_1)\cosh(\beta h_2)]^{-1}\) 校正其镜像对。记 \(d_\pm\) 为相应域下界链的平方和差加该链的 \(G\)，再按上述 16 扫平均。由 \(T+G\) 单调、条件 Cauchy–Schwarz 及前述逐站鞅，\(H_L\ge16\epsilon(1-\epsilon)N(E[w\sqrt{d_+d_-}]/U^2)^2\)，\(N\) 为内点数。此处保留未另行归一的 \(w\)：给定 \(x\)，原余标签边际相对于删点边际的密度至少为 \(E[w\mid x]\)。右端分子的平方由不同原链的均值乘积估计。每档八条原链，预热 512 步、间隔 6 步，± 为删整链的一倍标准误。

| 边长 | 每链报告 | 同号域重权 / 直接项 | 异号域重权 / 直接项 | 合并支付对 \(H_L\) 的下界估计 |
| ---: | ---: | ---: | ---: | ---: |
| 8 | 256 | \(0.404\pm0.013\) | \(0.243\pm0.015\) | \((9.40\pm0.37)\times10^{-4}\) |
| 16 | 192 | \(0.598\pm0.033\) | \(0.460\pm0.023\) | \((3.05\pm0.21)\times10^{-4}\) |
| 32 | 96 | \(0.870\pm0.177\) | \(1.011\pm0.197\) | \((5.89\pm0.58)\times10^{-5}\) |

整域重权在 \(32^3\) 已与直接加星同量级，两域在同一站共同支付的下界仍明显衰减。实际合流检验约束了本批的热浴截断误差，有限原链及逐站几何均值的不等式仍限制这项下界的分辨力。[8](../output/seam-fold-tilt-8-8-256.json) · [16](../output/seam-fold-tilt-16-8-192.json) · [32](../output/seam-fold-tilt-32-8-96.json)

~~~sh
mkdir -p output/raw/seam-fold-tilt
clang++ -std=c++20 -O3 script/seam-fold-tilt.cpp -o output/raw/seam-fold-tilt/sample
output/raw/seam-fold-tilt/sample --verify
python3 script/seam-fold-tilt.py 8 --chains 8 --kept 256
python3 script/seam-fold-tilt.py 16 --chains 8 --kept 192
python3 script/seam-fold-tilt.py 32 --chains 8 --kept 96
~~~
