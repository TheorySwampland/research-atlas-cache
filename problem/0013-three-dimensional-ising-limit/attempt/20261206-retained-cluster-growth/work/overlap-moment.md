# 单簇二矩给出的共同质量下界

取有限零场铁磁 Ising 图，在 \(V\) 个站的集合 \(W\) 计质量。令 \(M=\sum_{x\in W}\sigma_x\)，\(S_\sigma=EM^2\)，\(d=-\kappa_4(M)/S_\sigma^2\)。一份 Edwards–Sokal 图中各簇在 \(W\) 的质量记为 \(a_C\)，\(a_*=\max_C a_C\)。在两份独立副本的同一集合上，写 \(m_{CD}=|C\cap D\cap W|\)，\(K=\max m_{CD}\)，\(S=E\sum m_{CD}^2=\sum_{x,y\in W}G(x,y)^2\)，并令
\[
                  \lambda_D=\frac{S_\sigma^2}{V^2S}\ \in(0,1].
\]
沿用仓内的[有限图反泡图式 (1)](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md)。下述结果给出它在两份真实 FK 簇上的逆向几何推论
\[
 \frac{EK^2}{S}\ \ge\ \frac{(Ea_*^2)^2}{V^2S}
       \ \ge\ \frac{\lambda_D d^2}{(6-2\sqrt3)^2}
       \ \ge\ \frac{\lambda_D^3}{81(6-2\sqrt3)^2}.                       \tag{1}
\]
最后一步使用 \(d\ge\lambda_D/9\)。常数独立于图、温度和窗。

## 磁化缺口怎样强迫一份图有大簇

置 \(H_\sigma=\sum a_C^2,\ X=a_*^2,\ T=E\sum a_C^4,\ v=\operatorname{Var}(H_\sigma)\)，则 \(EH_\sigma=S_\sigma,\ EX^2\le T\)。给定 FK 图，各簇符号独立且对称，故
\[
                       d S_\sigma^2=2T-3v .
\]
同时 \(T\le E[XH_\sigma]\le S_\sigma EX+\sqrt{Tv}\)。记 \(L=S_\sigma EX\)。若 \(T\le L\)，直接有 \(d S_\sigma^2\le2L\)。若 \(T>L\)，则 \(v\ge(T-L)^2/T\)，从而
\[
 d S_\sigma^2\le -T+6L-3L^2/T\le(6-2\sqrt3)L.
\]
这证明 \(Ea_*^2\ge d S_\sigma/(6-2\sqrt3)\)。这一半只依赖簇质量和独立符号的关系。对另一半，每张图按同一规则各选一枚最大簇。令 \(p_{xy}\) 为两枚指定物理站同在这份图选出的簇中的概率。两份独立，故所选交集的二矩**恰为** \(\sum_{x,y}p_{xy}^2\)，由 Cauchy–Schwarz 至少为 \((\sum p_{xy})^2/V^2=(Ea_*^2)^2/V^2\)。两步合起来即为 (1)。有限图反泡图式只在将 \(d\) 换成两点函数时使用。[有限图精确枚举](check_overlap_maximum.py)

## 三维原格上的两侧比较

在三维最近邻临界模型中取 \(V=w^3\)，\(u_w=\sum_{\|x\|_\infty\le w}G_\infty(0,x)\)，\(B_w=\sum_{\|x\|_\infty\le w}G_\infty(0,x)^2\)，\(\lambda(w)=u_w^2/(w^3 B_w)\)。以任意包含 \(W\) 的完整自由宿主计算分母。分子可只用孤立自由 \(W\) 的两图，也可用实际宿主中保留 \(W\) 全部内部原开边的图。则对充分大的 \(w\)，无条件有
\[
             A_w\ \ge\ c\,\lambda(w)^3\ \ge\ c' B_w^{-6}.                 \tag{2}
\]
孤立自由盒中 \(S_\sigma\ge c V u_w\)。具体地，在其中心取宽 \(s=\lfloor w/M\rfloor\) 的小窗，无限图的磁方差至少 \(c s^3 u_s\)，因为每个小位移保留固定比例的起点，且 MMS 给 \(u_{\lfloor s/4\rfloor}\gtrsim u_s\)。六面反射与滑动红外将每个站对误差上盖于 \(C u_s/(Ms^3)\)。取固定充分大的 \(M\)，该窗在自由盒内仍保有 \(c' s^3u_s\)。同一滑动红外给 \(u_w\le C M^2 u_s\)。因此得到所需的自由盒下界。[归一化方差的原格比较](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-lorentzian/work/free-cylinder-variance.md) · [六面反射式 (58)](https://arxiv.org/html/2011.02814#S3) · [滑动红外定理 5.6](https://arxiv.org/html/1912.07973v4#S5.Thmtheorem6)

无论在这个孤立盒还是在更大自由宿主，观测窗的双图总平方和都至多 \(VB_w\)。把 (1) 用在孤立盒，先下估其 \(EK^2\)，再除以较大宿主的 \(S\le VB_w\) 即给 (2) 第一项。Duminil-Copin–Panis 的三维临界轴向下界和 Cauchy–Schwarz 给 \(q(w)=G_\infty(0,we_1)\ge c/[w^{3/2}\sqrt{B_{4w}}]\)。MMS 给 \(u_w\ge c w^3q(w)\)、\(B_{4w}\le C B_w\)，所以 \(\lambda(w)\ge c B_w^{-2}\)，代入即得 (2) 第二项。此前使用正边界臂上界得到的是全高斯反设下的 \(cB_{Cw}^{-14}\)。这里对原临界图的每个充分大宽度成立。[Duminil-Copin–Panis 定理 1.3 及定理 1.8 证明](https://arxiv.org/html/2404.05700v2#S1.SS2) · [此前的自由盒质量估计](free-overlap.md)

另一方面，[远近站对分解式 (7)](overlap-maximum.md)给 \(\lambda(w)\to0\) 时 \(A_w\le C\sqrt{\lambda(w)}\log(e/\lambda(w))\)。所以对上述任意一组宿主和保留窗，两种读数在同一列上离开零的条件相同。在全尺度意义下还有
\[
 \limsup_{w\to\infty} A_w>0\quad\Longleftrightarrow\quad
 \limsup_{w\to\infty}\frac{B_{2w}}{B_w}>1 .                               \tag{3}
\]
事实上，\(B_{2w}-B_w\le C w^3q(w)^2\le C u_w^2/w^3\)，故 \(\lambda(w)\to0\) 迫使 \(B\) 缓变。若 \(B\) 缓变，则在半径 \(\eta w\) 处拆开 \(u_w\) 并分别用 Cauchy–Schwarz，得 \(u_w/\sqrt{w^3B_w}\le C\eta^{3/2}+C\sqrt{(B_w-B_{\lfloor\eta w\rfloor})/B_w}\)。先令 \(w\to\infty\)，再令 \(\eta\downarrow0\)，得反方向。(3) 的右侧正是能推出磁化非高斯子列的已知仓内充分条件。因而大交集给原两点泡图的增长提供一条几何证明路线。在泡图缓变的分支，磁化本身是否非高斯仍需其他观测。

## 无界子列上的显式对数下界

还有与未知泡图增长速度无关的下界。在一列无界二幂 \(w\) 上，即使只用孤立自由 \(W\) 生成最大交集的分子，也有
\[
                          A_w\ge \frac{c}{(\log w)^3}.                      \tag{4}
\]
更一般地，对任意充分大的 \(m<n\) 有
\[
             \sum_{j=m}^{n-1} A_{2^j}^{1/3}
                    \ge c\log\!\left(B_{2^n}/B_{2^m}\right).              \tag{5}
\]
由 (2) 和 \(B_{2w}-B_w\le C B_w\lambda(w)\)，每项至少为相邻两级泡图对数增长的一个常数倍，故求和得到 (5)。另一方面，在 \(w<\|x\|_\infty\le2w\) 的 \(\asymp w^3\) 个站上，MMS 和上文引用的 Duminil-Copin–Panis 下界给 \(G(x)\ge q(6w)\ge c w^{-3/2}/\sqrt{B_{24w}}\)。由于 \(B_{24w}\le C B_w\)，每次倍尺有 \(B_{2w}-B_w\ge c/B_w\)。因此 \(B_{2^n}^2\ge c n\)，(5) 从固定起点求和的右侧至少 \(c'\log n-O(1)\)。若对所有充分大 \(j\) 都有 \(A_{2^j}^{1/3}<\epsilon/j\)，取足够小的固定 \(\epsilon\) 即矛盾，得 (4)。同理，\(\lambda(2^j)\ge c/j\) 在无穷多个 \(j\) 成立。这些推论无需给修正因子预先指定函数形式。

例如若轴向两点恰有 \(q(r)\asymp r^{-3/2}(\log r)^\gamma,\ \gamma>0\)，壳求和给 \(B_w\asymp(\log w)^{2\gamma+1}\) 和 \(\lambda(w)\asymp1/\log w\)。这些量级使 (2) 右端的 \(\lambda^3\) 恰为 \((\log w)^{-3}\) 阶，而上面的两侧比较仍迫使 \(A_w\to0\)。这个条件计算指出了 (4) 与非高斯充分条件之间允许的缓慢衰减，未对实际原模型指定该两点律。

## 有限数据和逐层应用

用前轮单副本每帧的最大质量重新计算 \(Ea_*^2\)。平方期望由不同原链的两个二矩均值相乘后平均，分母取相同原链对的完整宿主 \(S\)。固定 \(L=4w\)，裁小分子在 \(w=16,32,64\) 给 (1) 第一项的估计 \(0.207\pm0.043,\ 0.214\pm0.078,\ 0.296\pm0.123\)。旧的 \((Ea_*)^4/(V^2S)\) 同三档为 \(0.126\pm0.027,\ 0.122\pm0.047,\ 0.182\pm0.065\)。直接读完整单图与双图的 \(\lambda_D\) 则为 \(0.443\pm0.058,0.459\pm0.108,0.570\pm0.192\)。这些均为有限尺度统计。由 \(S_\sigma\ge Ea_*^2\) 及 \(d\ge\lambda_D/9\)，最大窗只用裁小单簇时的有限盒磁化缺口下界估计为 \(0.0329\pm0.0136\)。[二矩与原链复算](../probe/overlap-drift.py) · [原始单副本统计](../probe/overlap-single-result.md)

式 (2) 还允许在[子盒报告的累计比较](overlap-collar.md)中控制相对误差。以 \(J_w=u_w^2/w^3\) 记单层磁重量，\(h(w)=EK_\infty^2/V\gtrsim B_w\lambda(w)^3\)。在父宽 \(w\) 上，已报告的候选完成质量相对于 \(h(w)\) 的平方均值损失比例至多
\[
                      C\left[\frac{1}{\rho\,\lambda(w)^2}
                               +\frac{1}{(k+1)\lambda(w)^3}\right].
\]
这里 \(J_{w/2}\le8J_w\)，只用外圈和候选的两项费用。在 \(w_j=2^js_0\) 用 \(\rho_j\ge2+(j+1)^2/\lambda(w_j)^2,\ k_j\ge(j+1)^2/\lambda(w_j)^3\)，向上取整后各层相对损失可和。若全高斯，则 \(B_w=w^{o(1)}\)，所用外圈放大倍率和候选数均为 \(w^{o(1)}\)。只需按最终总平方质量控制累计绝对损失时，前文给出的 \(O(\log\log w)\) 倍外圈和 \(O((\log w)^2)\) 个候选已足够。
