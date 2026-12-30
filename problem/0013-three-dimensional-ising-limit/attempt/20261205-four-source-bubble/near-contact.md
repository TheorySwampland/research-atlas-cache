# 把许多近遇接回原来的两条磁根

取两枚独立、同一非负磁窗 \(f\) 的普通有源电流，记各自的完整本色根为 \(P,Q\)，令 \(d_f=-\kappa_4(M_f)/\operatorname{Var}(M_f)^2\)。给定窗 \(W\) 和距离 \(r\ge1\)，把 \(P\cap W\) 与 \(Q\cap W\) 当作二部图的两侧，若 \(|a-b|_\infty\le r\) 就连边。记 \(\mathcal M_r\) 为最大匹配的边数。可以看完两根再选匹配；两个端点列在各自一侧互异，配对的方向和距离可各不相同。

**结论。** 在剩余幂边际 \(q(t)=t^{-3/2+o(1)}\)，对每个 \(0<\epsilon<1/3\) 和整数 \(n\to\infty\)，有
\[
 (1-o(1))\,\Pr_{P,Q}\{\mathcal M_{\lfloor n^{1/3-\epsilon}\rfloor}
                          \ge n\}\ \le\ 2d_f .                         \tag{1}
\]
误差仅依 \(n,\epsilon\) 与原二点，对 \(W\)、磁窗尺度和所选站的形状一致。证明另抽一份独立双真空。只要选定的任一对在这份真空中相连，就有一个分量同时触及 \(P,Q\)。已知后一事件在同窗原律的概率至多为 \(4p_f=2d_f\)。所以只需在普通两根的固定正概率样本上供应 (1) 左侧的匹配，即可得到非高斯子列。[同一份双真空接两枚本色根，式 (1)](https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-yang-mills-transfer/work/marginal-cell-fusion.md)

## 不分格胞的 \(n\) 对真端口

冻结任意 \(n\) 对站 \((a_i,b_i)\)，两侧各自无重复，都满足 \(1\le t_i=|a_i-b_i|_\infty\le r\)。有零距边时已经接通。令
\[
 g_i=G(a_i,b_i),\quad S=\sum_i g_i^2,\quad
 L_r=\max_{1\le t\le r}\frac{q(\lfloor t/2\rfloor)}{q(3t)},\quad
 X=\sum_i\mathbf1_{\{a_i\leftrightarrow b_i\}},
\]
其中全部连接都在**同一份**双真空中测量，\(q(0)=1\)。则有
\[
 EX=S,\qquad \operatorname{Var}X
      \ \le\ C(1+L_r^2)\,B_{\lceil C n^{1/3}\rceil} S .              \tag{2}
\]
所有 \(n\) 点集 \(A\) 和站 \(x\) 都满足 \(\sum_{a\in A}G(x,a)^2\le C B_{\lceil C n^{1/3}\rceil}=:D_n\)。因为轴向单调，MMS 的径向平方上盖在最近的 \(n\) 站上求和最大，用内接菱形及有限倍半径比较即可转为原平方泡。此估计不假设端口的空间均匀性。

对第 \(i,j\) 对，若各自由不同的分量接通，揭开第一簇后第二对的余图连接率至多为 \(g_j^2\)。这部分被协方差中扣除的 \(g_i^2g_j^2\) 支付。余下四站同簇，采用既有的三条 Hamilton 圈上盖，重复的物理站按槽计。[双真空四站同簇上界，式 (2)](https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-lorentzian/work/vacuum-magnetic-angle.md)

* 前两圈各含 \(g_i g_j\)，其余两腿的乘积分别为 \(G(a_i,a_j)G(b_i,b_j)\)、\(G(a_i,b_j)G(b_i,a_j)\)。两矩阵均对称。固定 \(i\)，由各侧无重复和 Cauchy–Schwarz，其行和至多 \(D_n\)。用 \(2g_i g_j\le g_i^2+g_j^2\)，这两圈的总和至多 \(2D_n S\)。
* 第三圈是 \(a_i,b_i\) 至 \(a_j,b_j\) 的四条腿的乘积。以 \(a_j\) 为终点的两腿至少一条长 \(t_i/2\)，以 \(b_j\) 为终点的两腿也至少一条这么长。这两腿的乘积至多 \(q(\lfloor t_i/2\rfloor)^2\le L_r^2 g_i^2\)。剩下两腿分别止于 \(a_j,b_j\)，对选择长腿的至多四种情况分别用同一平方行和，合计至多 \(4D_n\)。最后对 \(i\) 求和。

二点换源给 \(EX=S\)，从而得到 (2)。故在冻结的端口上
\[
 \Pr_{00}(X=0)\ \le\ \frac{C(1+L_r^2)B_{\lceil C n^{1/3}\rceil}}{S},
                    \qquad S\ge n q(3r)^2.                            \tag{3}
\]
在剩余幂边际，\(L_r=r^{o(1)},\ B_{\lceil C n^{1/3}\rceil}=n^{o(1)}\)。对 \(r=\lfloor n^{1/3-\epsilon}\rfloor\)，(3) 的右侧至多为 \(n^{-3\epsilon+o(1)}\)。在 \(\mathcal M_r\ge n\) 的报告上选定 \(n\) 对，随后抽双真空，即得 (1)。相反，对任何预定的 \(n\) 对，若每对距离都至少为 \(n^{1/3+\epsilon}\)，则并界 \( \Pr_{00}(X>0)\le\sum_i g_i^2\le n^{-3\epsilon+o(1)}\)。故这个指定配对试验的幂阈值为 \(1/3\)；在临界幂处，慢因子和端口形状仍能影响命中率。

此论证在全格使用平移不变的二点。有限站间的双真空换源、异簇比较和四站圈上盖可先在自由盒中证，再作自由耗尽。原根选靶先限于有限 \(W\)；单侧增广的上盖适用于共用的独立双真空。整个比较没有在原两根上强制开通任何连接。

## 同一位移时保留端口形状

先取任意确定的有限站集 \(T\)、位移 \(v\) 和非负权 \(\lambda\) 支持于 \(T\)。记 \(g=G(v)\)、\(q_*=q(\lfloor|v|_\infty/2\rfloor)\)（\(q(0)=1\)），
\[
 I_t=\mathbf1_{\{t\leftrightarrow t+v\}}\quad\text{于同一双真空中},\quad
 X=\sum_t\lambda_t I_t,\qquad
 \mathcal E(\lambda)=\sum_{t,s}\lambda_t\lambda_s G(t-s)^2 .
\]
则
\[
 EX=g^2\sum_t\lambda_t,\qquad
 \operatorname{Var}X\le C(g^2+q_*^2)\mathcal E(\lambda).              \tag{2′}
\]
若两对连接由不同分量实现，先揭第一簇，第二对在余图中的连接率至多为 \(g^2\)，故这部分至多为 \(g^4\)，正好由协方差中的均值项支付。余下四站同簇，使用已有的三条 Hamilton 圈上盖；它允许不同槽落于同一站。令 \(h=t-s\)，三个乘积为
\[
        g^2G(h)^2,\qquad g^2G(h+v)G(h-v),\qquad
                     G(h)^2G(h+v)G(h-v).
\]
核 \(G^2\) 是平移不变的正定核，来自自旋协方差的逐元平方。因此对任意位移 \(u\)，\(\sum_{t,s}\lambda_t\lambda_sG(t-s+u)^2\le\mathcal E(\lambda)\)，这是同一半内积中电荷与其平移的 Cauchy–Schwarz。再用 Cauchy–Schwarz 支付第二圈的混合乘积。第三圈在 \(|h|\le |v|/2\) 时 \(G(h\pm v)\le q_*\)，否则 \(G(h)\le q_*\)。两区的其他非负因子分别用上述原能量或平移能量上盖即可。所有距离均为最大范数。[有限图双真空四站圈上界，式 (2)](https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-lorentzian/work/vacuum-magnetic-angle.md)

记 \(\mathrm{Cap}_2(T)=\sup_{\lambda\ge0,\ \operatorname{supp}\lambda\subset T}(\sum\lambda)^2/\mathcal E(\lambda)\)，零荷及空靶读零。以 (2′) 对 \(X\) 用二矩法并优化，得
\[
 \Pr_{00}(\exists t\in T:\ t\leftrightarrow t+v)
 \ \ge\
 \frac{g^4\mathrm{Cap}_2(T)}
      {g^4\mathrm{Cap}_2(T)+C(g^2+q_*^2)}.                           \tag{3′}
\]
令 \(T_v=\{t\in P\cap W:t+v\in Q\cap W\}\)。在 (3′) 中将 \(T\) 换成 \(T_v\)，先就已冻结的 \(P,Q\) 对 \(v\) 取上确界，再对根取期望，所得数至多为 \(2d_f\)。这是不用另给候选位移数付费的原四点下界。固定 \(R,W,T,v\) 时可先在充分大自由盒计算再作耗尽；(2′) 中平移能量的比较在全格作，有限点二点及有限组连接可用自由态极限。应用于普通根时可先截取有界位移及有限观察窗。


同位移是一般匹配的一个特例，式 (3′) 额外保留了端口形状。若原两根在尺度 \(R\) 上能以固定正概率产生 (1) 所需的匹配，则 \(d_{f_R}\) 有正常数下界。尚未取得这一普通根取样下的概率估计。
