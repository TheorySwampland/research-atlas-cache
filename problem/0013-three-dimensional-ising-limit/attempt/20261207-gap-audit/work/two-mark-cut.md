# 同一枚磁根命中两个物理切口

采用 [单站容量](cut-site-capacity.md) 的自由有限图、非负窗 \(X,Y\)、跨窗二点 \(G=\langle XY\rangle>0\) 和完整源根 \(K\)。写 \(A_z=\langle X\sigma_z\rangle,B_z=\langle Y\sigma_z\rangle\)，以及 \(g_{zw}=\langle\sigma_z\sigma_w\rangle\)。所有无下标磁矩都在该有限图上取。

## 双站下界

令 \(D=-\kappa_4(X,Y,\sigma_z,\sigma_w)\)，以及 \(\delta=g_{zw}-g_{H-K}(z,w)\)，删掉的端点取零。由铁磁单调性 \(0\le\delta\le g_{zw}\)。单站容量笔记的删域式和双站恒等式是
\[
 2G E\delta=D,\qquad GP(z,w\in K)=g_{zw}(A_zB_w+A_wB_z)-GE\delta^2.
\]
对固定 \(x,y,z,w\)，换源给出 \(-\kappa_4(x,y,z,w)=2g_{xz}g_{yw}\,P^{xz,yw}(x\leftrightarrow y)\)。交换 \(z,w\) 后也成立。按窗积分，得 \(0\le D\le 2\min(A_zB_w,A_wB_z)\)。故
\[
 \boxed{\frac{g_{zw}}G\max(A_zB_w,A_wB_z)\le P(z,w\in K)
 \le \frac{g_{zw}}G(A_zB_w+A_wB_z).} \tag{1}
\]
左边使用 \(E\delta^2\le g_{zw}E\delta\)，在 \(z=w\) 时正好给一站命中率。两个物理站可以相距随窗增长。若两端势与 \(G\) 均和 \(V\) 可比，则同根双站访问与 \(Vg_{zw}\) 可比。

## 一族双站切口的联合命中

固定独立普通 FK 图和原先连通的有序 \(X\) 窗对 \(u,v\)。令 \(\mathcal P\) 包含任意选择的内部无序站对 \(p=\{z,w\}\)，要求同时删两站即断开 \(u,v\)。可只保留删任意一站仍然连通的真二站切口。令 \(l_p\) 为 (1) 左边。给 \(p,q\) 写 \(I=p\cup q\)，共用的站只计一次。记 \(m(J)=\langle\prod_{j\in J}\sigma_j\rangle\)。下式给出只用原磁矩的四标记上盖
\[
 b_{pq}=\min_{J\subseteq I}\frac1G
 \begin{cases}
 \langle XY\prod_{j\in J}\sigma_j\rangle\,m(J),& |J|\text{ 偶},\\
 \langle X\prod_{j\in J}\sigma_j\rangle\,\langle Y\prod_{j\in J}\sigma_j\rangle,& |J|\text{ 奇}.
 \end{cases} \tag{2}
\]
可进一步与 (1) 对 \(I\) 中各二站的右端取最小。证明先固定原实际源 \(x,y\)。只要 \(I\subseteq K\)，任何偶数个 \(K\) 内的站都能在并电流内配对。若 \(|J|\) 为偶，交换 \(J\) 的源，把两色源从 \((xy,\varnothing)\) 改写成 \((xy\triangle J,J)\)。若 \(|J|\) 为奇，交换 \(\{y\}\triangle J\)，两色源变为 \((\{x\}\triangle J,\{y\}\triangle J)\)。带着同一事件 \(I\subseteq K\) 换源后舍去事件，按原窗权积分归一化即得 (2)。这里 \(\triangle\) 是对称差，故实际端点重合也成立。

对切口权 \(\lambda_p\ge0\) 令 \(N=\sum_p\lambda_p\mathbf1_{\{p\subseteq K\}}\)。对 \(N\) 用二阶矩，
\[
 P(\exists p\in\mathcal P:p\subseteq K)\ \ge\ C_2(\mathcal P):=
 \sup_{\lambda\ge0}\frac{(\sum_{p\in\mathcal P}\lambda_p l_p)^2}{\sum_{p,q\in\mathcal P}\lambda_p\lambda_q b_{pq}}. \tag{3}
\]
空集取零，零分母舍去。以 \(f_uf_v\mathbf1_{\{u\leftrightarrow v\}}/V_X\) 对观察图与已连接窗对加权，记这个概率律为 \(P_{\rm pair}\)，其中 \(V_X=\langle X^2\rangle\)。由删完整根的冻结 FK 比较得到
\[
 d_\infty(F)\ge \frac{8G V_X}{V^2}\,E_{\rm pair}\big[C_2(\mathcal P_\omega(u,v))\big]. \tag{4}
\]
这里 \(V\) 为全格方差。一对原连通窗站只要有某个切口包含于磁根，其对总平方和的损失便已确定，即使其端点随后也被删。若只研究端点均幸存的纯碎裂，须另外排除端点被删；原笔记已证这种直接删窗贡献在四阶单位为 \(O(V)\)。整根碎裂的有限盒概率本身没有测出 (3)。

## 一个不含磁根的无界尺度充分条件

在一列尺度上设 \(G,V_X\asymp V\)。假设在磁对概率至少 \(p_0>0\) 的观察图上，存在两个不交内部站集 \(S,T\) 和其上的概率权 \(\mu,\nu\)，使得每个 \((z,w)\in S\times T\) 都是所选窗对的切口。此外假设

1. 两集合上的 \(A_z,B_z\asymp V\)，所有跨集合二点 \(g_{zw}\asymp V\)，所有比较常数与尺度无关。
2. 两个能量 \(\sum_{z,z'\in S}\mu_z\mu_{z'}g_{zz'}^2,\ \sum_{w,w'\in T}\nu_w\nu_{w'}g_{ww'}^2\) 均至多为 \(C V^2\)。

则式 (4) 给出 \(d_\infty(F)\ge c\,p_0>0\)。为证，取乘积权 \(\lambda_{zw}=\mu_z\nu_w\)。式 (1) 给出 \(\sum \lambda l\ge cV^2\)。对两独立抽样 \((z,w),(z',w')\)，记 \(a=g_{zz'}\)，\(b=g_{ww'}\)。在 (2) 中同时交换全部四个标记出现的源（重合的标记在源上抵消），允许使用对应的四标记 Wick 上盖。零场铁磁 Wick 上界给
\[
 m(z,z',w,w')\le ab+C V^2,\qquad
 \langle XY\sigma_z\sigma_{z'}\sigma_w\sigma_{w'}\rangle
 \le C\{Vab+V^2(a+b)+V^3\}.
\]
这里的 Wick 上界也由换源直接得到。对任意偶源 \(S\)，在 \(S,0\) 双流中，一个指定源 \(i\) 必与另一枚源同分量。对其余源 \(j\) 作并集上界，换 \(i,j\) 后舍去连通条件，得 \(m(S)\le\sum_{j\ne i}g_{ij}m(S\setminus\{i,j\})\)。迭代即得配对上界，相同标签可先相消。因此
\[
 E_\lambda b_{pq}\le C\,E[(ab+V(a+b)+V^2)(ab+V^2)]\le C' V^4.
\]
末步用 \(a,b\) 独立以及二者的二阶矩界。代回 (3) 得常数。这个充分条件容许原 FK 图没有分离给定两端的单站割点，例如分别在两条并联通路上取其内部串联站。平方能量要求较强，上述论证未证明三维 FK 产生这类集合的概率或其能量界。一般的 (3) 可处理非乘积的割对族。

[独立有理数检查](check_two_mark_cut.py) 复用六站、非匀耦合的四环夹两尾夹具，枚举所有两色电流支持。15 个不同的无序站对和 225 种割对组合全部通过。观察图全开时，1 与 3 的两条并联通路没有内部单站割点，只有真割对 {2,4}。完整磁根同时占据这两点的精确概率为 .09430397009，式 (1) 下盖为 .07646575133，式 (3) 下盖为 .06062008225。对一般切口族可将 (3) 与最大的单对下盖取大；这项小图核验只验证有限图恒等式和常数。

## 所有有界阶、宏观分散的切口接受同一次独立稀释检验

设 \(G\asymp V\)，检测区域的 \(A_z,B_z\le C V\)。固定 \(m\)。对给定的普通 FK 图和已连通的不同窗点 \(u,v\)，取任意一族内部割集 \(\mathcal W\)，每个 \(p\in\mathcal W\) 满足 \(1\le |p|\le m\)，且同一个 \(p\) 内所有不同站的 \(g_{ij}\le CV\)。这个二点上界给“宏观分散”的精确定义。不同割集之间可以任意重叠，数量可以随尺度任意增长。令 \(D_s\) 为独立以概率 \(s\) 删除各站的集合。对任意固定 \(a>0\) 及满足 \(aV\le s<1\) 的删率，存在与尺度和观察图都无关的 \(C_{m,a}\) 使
\[
 P_K(\exists p\in\mathcal W:p\subseteq K)
 \le C_{m,a}\,P_{D_s}(\exists p\in\mathcal W:p\subseteq D_s). \tag{5}
\]

为证，对每个这样的 \(p\) 和非空 \(I\subseteq p\) 令 \(h=|I|\)。式 (2) 的换源对任意 \(h\) 个站都成立。偶数 \(h\) 时，所有标记同时换源给上盖 \(\langle XY\sigma_I\rangle\langle\sigma_I\rangle/G\)，其中 \(\sigma_I=\prod_{i\in I}\sigma_i\)。Wick 上界分别为 \(O(V^{h/2+1})\) 和 \(O(V^{h/2})\)。因为六阶及更高偶数阶 Wick 配对里每一条腿都是 \(G,A_i,B_i\) 或不同标记的 \(g_{ij}\)，均至多 \(CV\)；这里对实际端点先配对、再取窗平均。奇数 \(h\) 时交换 \(\{y\}\triangle I\)，给上盖 \(\langle X\sigma_I\rangle\langle Y\sigma_I\rangle/G\)，两个因子各是 \(O(V^{(h+1)/2})\)。因此
\[
 P_K(I\subseteq K)\le C_h V^h . \tag{6}
\]

在根命中一整个割集的样本上，按预定顺序选一枚已命中的 \(p\)，其未归一选中概率记为 \(\mu_p\)，总和 \(q\) 就是 (5) 的左端。于是 \(\sum_{p\supseteq I}\mu_p\le C_h V^h\)，因为选到任何包含 \(I\) 的割集都意味着 \(I\subseteq K\)。在独立删点图上设 \(Z=\sum_p\mu_p s^{-|p|}\mathbf1_{\{p\subseteq D_s\}}\)。有 \(EZ=q\)，每一对 \(p,r\) 对 \(EZ^2\) 的贡献为 \(\mu_p\mu_r s^{-|p\cap r|}\)。使用 \(s^{-|p\cap r|}=\sum_{I\subseteq p\cap r}(s^{-1}-1)^{|I|}\)，按交集展开得
\[
 EZ^2\le q^2+q\sum_{h=1}^m {m\choose h} C_h (V/s)^h.
\]
故 \(P(Z>0)\ge q/(q+\sum_{h=1}^m{m\choose h} C_h a^{-h})\)，结合 \(q\le1\) 即得 (5)。该论证用的是所有实际证书的联合命中率，未按割集总数作并集上盖。

若某个内部 \(p\) 属于 \(D_s\)，\(u,v\) 必失连。事件“存在这种 \(p\)”只看端点以外的独立删点。故
\[
 (1-s)^2\,P_{D_s}(\exists p\subseteq D_s)\ \le\
 P_{D_s}(u,v\notin D_s,\ u\not\leftrightarrow v\text{ 于 }\omega-D_s).
 \tag{7}
\]
两个端点相同时没有内部断连证书。若度量总损失，可以直接用 (5) 而省去 (7) 的存活因子。逐磁对积分可见，若某个 \(s\to0\) 满足 \(V/s\) 有统一上界，且这种独立稀释只切散趋零比例的原连通磁对，则任一固定阶的宏观分散割集证书，在同一列尺度也只能贡献趋零。特别地，三维红外上界 \(V\le C/W\) 使 \(s=1/W\) 或 \(4/W\) 足以作这项必要检验，毋须对 \(WV\) 作下界。反过来，独立稀释造成正损失本身不足以给原磁根下界。

固定微观半径也可容纳。设每个原割集分成至多 \(m\) 组，每组有一枚属于该割集的代表站，该组包含在其代表的半径 \(r\) 球里；各代表不同且满足前面的二点上界，\(r\) 与尺度无关。若根包含整枚证书，就包含所有代表。上述选取和交集证明可直接对代表站集的概率权使用（同一代表集合的权相加）。独立种子 \(D_s\) 若选中全部代表，则膨胀删除 \(\bigcup_{z\in D_s}B_r(z)\) 包含整个原割集。故以种子膨胀稀释的磁对损失继续上盖成功概率，常数只涉及 \(m,a\) 和势比较。若专取两端幸存，可在删除后强制恢复两个端点；原割集在内部，恢复端点仍不能恢复这对的连通。与实际膨胀删点要求端点幸存相差的概率至多 \(s(|B_r(u)|+|B_r(v)|)=O_r(s)\)。

正读数的一般逆命题有简单反例。取 \(n\) 条互不相连的 \(n\) 边零场 Ising 路径，\(n\) 为偶数，\(\tanh J_n=e^{-1/n}\)。\(X\) 是各链两端自旋的等权平均，\(Y\) 是各链中点自旋的等权平均。这些是同号归一窗。此处令 \(V=\operatorname{Var}(X+Y)\) 用于有限图比较。每枚 \(X\) 端的权为 \(1/(2n)\)，每枚 \(Y\) 中点的权为 \(1/n\)。树上二点等于沿路的 \(\tanh J_n\) 乘积，故 \(V_X=(1+e^{-1})/(2n),\,G=e^{-1/2}/n,\,V=V_X+(1+2e^{-1/2})/n\)，所有站的 \(A_z,B_z\asymp1/n\)。在连通磁对分布下，取到某条链相异两端的概率恰为 \(e^{-1}/(1+e^{-1})\)。给定这一事件，链上所有内点都是单站割点。独立以 \(a/n\) 删除时，两端幸存且失连的条件概率趋于 \(1-e^{-a}\)。另一枚独立完整磁根只在均匀选出的一条链内，其撞到给定磁对内部割点的概率至多 \(1/n\)。此外，\(\sqrt n(X+Y)\) 是独立有界链贡献的归一和，方差与常数可比，标准化四阶累积量为 \(O(1/n)\)，标准化场有高斯极限。这族辅助图容许耦合随 \(n\) 变化，只用于检查 (5) 的推理方向。
