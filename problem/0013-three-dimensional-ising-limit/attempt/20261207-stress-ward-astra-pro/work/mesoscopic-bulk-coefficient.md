# 在同一个介观区域算出六点和八点全连通读数

取[原非零接触尺度](flat-flux-calibration.md)与固定磁窗，记上端为 \(y\)、下端为 \(z\)、\(q=e_1,\ n=e_3,\ Q(k)=G(kq)\)。本节采用 \(RA_R^{-2}g(y/R)f(z/R)\) 的权重，同[原四次、六次的逐槽分拆](transverse-flux-sum.md)。沿这些尺度 \(\mathcal C_R\ge c_0>0,\ Q(R-2)\ge c\chi_R/R^3\)。以下区域在上磁端横向偏出 \(T\) 格，两侧纵向各保留 \(K\) 层。它整体缩到上端的物理位置，但到上端的最短格距发散。给定任意固定 \(w>0\)，可以只根据原二点函数及近根避让上界选择其几何，使得
\[
 S_{4}=-4w(\lambda+E_R)\mathcal C_R+o(1),\qquad
 C_{6}=+4w(\lambda+E_R)\mathcal C_R+o(1).                     \tag{1}
\]
这里取全部 \({:d_Xe_3:}\) 的四枚横向三槽组。\(S_{4}\) 含两个源的全部 \((3+1)(1+1)\) 放置，\(C_6\) 是同一区域的六点全连通项。正数 \(\lambda\) 是四组三槽单磁腿的 IIC 系数负和，\(E_R\) 是[原磁端星上的系数](source-plane-split.md)。式 (1a) 给出带原系数的全部十个四次三槽组。每个读数的误差在绝对 Ward 单位趋零。式 (4) 同时算出原六次各分裂以及八点全连通读数。

## 横截面及两段纵层

沿用[整条管外段估计 (6)](source-dipole-coefficient.md)的相邻根避让率 \(\epsilon\)。取 \(h=h_R\to\infty,\ h\le\log(2+R)\) 足够慢，使 \(h^{24}\epsilon(\lfloor c\sqrt R\rfloor)\to0\)。令 \(T=\lfloor R/h\rfloor,\ K=\lfloor R/h^6\rfloor\)。在 \(q^\perp\) 格面内，以 \(Te_2\) 为中心取正方形 \(\Sigma\)，边长取最靠近 \([w/(KQ(T))]^{1/2}\) 的正奇数。记 \(M=|\Sigma|\)，则
\[
 MKQ(T)=w+o(1),\qquad M\to\infty,\qquad \sqrt M\le C_w R^{1/3}h^3 .
\]
前两式由 \(KQ(T)\le CK/T\to0\) 得到。第三式用 \(Q(T)\ge Q(R-2)\ge c\chi_R/R^3,\ \chi_R\gtrsim R^{4/3}\)。锚点组成
\[
              X=y+s\pm jq,\qquad s\in\Sigma,\quad K\le j<2K .
\]
全区在原上半空间、端点反演交叠带以外。对其中每一对磁端和每个锚，均可使用非磁端条件代数。

甚至把两段纵壳补成同一批 \(s\) 上的所有 \(|j|\ge K\)，完整四、六次的有源矩在逐端点逐锚取绝对值后仍分别为 \(o(1)\)。确实，非磁端的两个完整四次族及完整六次族分别化为 \(m_X,J_X\) 的固定线性组合。[外段估计 (6)](source-dipole-coefficient.md) 的证明先对逐根纵线给界，且对 \(|s|_\infty\le c_*R\) 一致，所以只乘实际选用的 \(M\)。半径取 \(K-1\)，总费用至多
\[
 C M RQ(K-1)\epsilon(\lfloor cK\rfloor)
 \le C_w (R/K)^4 \epsilon(\lfloor cK\rfloor)=o(1).                \tag{2}
\]
这里 \(Q(K-1)\le C\chi_R/K^3\) 由磁盒质量与轴向单调性得到，\(c\) 可一次缩小。纵壳内完整矩的结论对任何子集也成立。

## 两种源放置的绝对费用

固定 \(X,z\) 作 \(q\) 向镜射。设 \(H(u)\) 是一条普通单磁腿，\(D_*(v)\) 是另一条带 \(d_X=\sigma_{X-q}-\sigma_{X+q}\) 的单磁腿。所有本题分裂均由这类乘积构成，包括 \(H_i(u)=G(u-i)\)。把 \(D(v)=G(v+q)-G(v-q)\) 作为远差腿单位。在对应磁窗上 \(D(z-X)\ge0\)，有 \(|D_*(z-X)|\le C D(z-X)\)。在近端有同样的绝对上盖。普通腿满足 \(H(u)/G(u)\to\lambda_H\)（有界步二点腿取 \(\lambda_H=1\)），收敛对趋向无穷的方向一致。这分别来自[折叠差腿及五槽界](transverse-flux-sum.md)和[单磁源极限及有界步换源](signed-slab-response.md)。

对 \(-s\pm jq\) 处的普通近腿，一致有 \(H(-s\pm jq)=(\lambda_H+o(1))Q(T)\)。实际上格梯度在整个比较路径上至多 \(C\chi_R/T^4\)。由 \(Q(T)\ge c\chi_R/R^3\)，除以 \(Q(T)\) 后，从 \(-Te_2\) 到近端及其有界步平移的总相对误差至多 \(C(K+\sqrt M+1)h^4/R=o(1)\)。对远端差腿，将 \(g((X-s\pm jq)/R)\) 换成 \(g(X/R)\) 只付 \(O_w(T/R)\)。每个格移前的普通近腿为 \(O(Q(T))\)，而 \(R D(z-X)\) 与稍扩大的上窗包络和原下窗按 \(A_R^{-2}\) 配对一致有界。于是这一放置给
\[
 4w\,\mathcal C_R\,\lambda_H\,\overline{D_*}_R+o(1),\qquad
 \overline{D_*}_R=
 \frac{R}{2\mathcal C_R A_R^2}\sum_{X,z}g(X/R)f(z/R)D_*(z-X).
                                                                    \tag{3}
\]
系数四来自正负两段各 \(K\) 层及原中心差给出的 \(2\mathcal C_R\)。

另一个放置把差腿接近源。它随 \(\pm j\) 精确变号，外端普通腿不动。所得上窗权差至多 \(C j/R\) 乘固定紧支包络。普通远腿与包络的磁质量按 \(A_R^{-2}\) 为 \(O(1)\)。近差腿由 \(C\chi_R/T^4\) 上盖。故整个区域的费用为 \(O(MK^2\chi_R/T^4)=O_w(Kh^4/R)=o(1)\)。

## 远差腿系数与原磁端

用 \(I_4=\{\pm e_2,\pm e_3\},\ I=\{0\}\cup I_4\)。记 \(\lambda_A=\lim_{|v|\to\infty}\kappa((\sigma_i)_{i\in A},\sigma_v)/G(v)\)（\(|A|=3,5\)），以及 \(L_B(v)=\kappa(d,(\sigma_i)_{i\in B},\sigma_v)\)（\(|B|=0,2,4\)）。空集给 \(L_{\varnothing}=D\)。用 (3) 定义 \(\overline L_{B,R}\)。四次的远端差腿只有 \(D,L_{\{j,l\}}\)。有 \(\lambda=-\sum_{P\subset I_4,\ |P|=3}\lambda_P>0\)，以及 \(\sum_{P}\sum_{i\in P}\overline L_{P\setminus\{i\},R}=-E_R\)。故 (3) 给出 (1) 第一式。完整四次等于六点全连通加上述全部分裂，(2) 给 (1) 第二式。

现在放回[原四次系数 (3)](reflected-split.md)，同时计入含中心的六个三槽组。令 \(\mathcal P_+=\{P\subset I:|P|=3,\ 0\in P\}\)，\(\mathcal P_-=\{P\subset I_4:|P|=3\}\)。记 \(C=\cosh(2\beta_c),\,S=\sinh(2\beta_c)\)。若 \(P=\{0,i,j\}\) 且 \(\{k,l\}=I_4\setminus\{i,j\}\)，原权为 \(b_P=(C^2S^2+S^4 G(k-l))/2>0\)。若 \(P\subset I_4\) 且 \(I_4\setminus P=\{l\}\)，原权为 \(b_P=(-CS^3+S^4G(l))/2<0\)。两组的完整分裂及六点全连通各有
\[
 \begin{split}
 S_{4,\pm}^{\rm nat}
 &=4w\mathcal C_R\sum_{P\in\mathcal P_\pm} b_P
       \left(\lambda_P+\sum_{i\in P}\overline L_{P\setminus\{i\},R}\right)+o(1),\\
 C_{6,\pm}^{\rm nat}&=-S_{4,\pm}^{\rm nat}+o(1).
 \end{split}                                                        \tag{1a}
\]
第一行由 (3) 逐三槽组求和。第二行在每一整个横向对称的原族上用 (2)，没有对单个未作横向对称的三槽完整矩使用轴向奇键比较。每个括号严格为负且幅度一致有正下界，所以含中心组的带系数分裂为负，纯横向组的带系数分裂为正。把两行各自按 \(\pm\) 求和，即得原四次总分裂和六点总和的原系数公式。两组加回后的严格符号见下文。若采用 \((R/2)A_R^{-2}\) 的得分约定，本文各局部读数和对应公式的右边同除以二。区域内部截取的对象是原体项，另行截断纵向散度修正时须计其端面。

对四次中普通单槽与外端相配的那一部分，原权的两组还能一起定号。将 (1a) 中所有 \(\overline L_{B,R}\) 的系数收在一起。若 \(0\in B\)，每一项系数均是正的中心三槽权。若 \(B=\{i,j\}\subset I_4\)，则系数为一个中心权和两个纯横向权之和，至少为 \(CS^2(C-2S)/2>0\)。末一不等式只需 \(\tanh(2\beta_c)<1/2\)，由[原临界区间](full-source-star.md)的 \(\tanh\beta_c<0.226\) 得到。因此把十个三槽组按原符号合并后，普通单槽分裂的合计仍有严格负上界 \(-c w\mathcal C_R+o(1)\)。
另一部分含三槽普通磁腿系数 \(\lambda_P\)，在两个原族合并后也严格为负。取从 \(0\) 到 \(v\) 的一条有源电流，记 \(b_e\) 为键上电流的奇偶指示，先令 \(|v|\to\infty\)。单键换源和固定格移磁腿比趋一给每根根键同一极限
\[
       p=\lim\mathbb E^{0v} b_{0i}=(1-t)/(t^{-1}-t)=t/(1+t).
\]
根点奇键总数 \(d\) 恒取 \(1,3,5\)，其极限均值为 \(6p\)。故任意两根不同的横向根键有
\[
 \liminf\Pr^{0v}(b_{0i}+b_{0j}\ge1)
 \ge 2p-\limsup\Pr^{0v}(d\ge3)
 \ge \tfrac12-p.
\]
在四点 switching 表示中，\(-\lambda_{\{0,i,j\}}\) 等于 \(2G(i-j)\) 乘 \((0,v)\)、\((i,j)\) 两条独立电流的两源簇在并图相连的极限概率。只要上述一根根键为奇，两个簇就已经相连。因此
\[
 -\lambda_{\{0,i,j\}}\ge2G(i-j)(\tfrac12-p)\ge2Q(2)(\tfrac12-p).
\]
末式用 MMS 的 \(\ell^1\) 轴向下界。每个纯横向三槽组 \(P\) 则含一对相反横邻。以这两个点为一对，余下一点配到 \(v\)，同一 switching 式和有界步二点比趋一给 \(-\lambda_P\le2Q(2)\)。带回 (1a) 的六个正中心权与四个负横向权，有
\[
 -\sum_{|P|=3,\ P\subset I}b_P \lambda_P
 \ \ge\ 2Q(2)\big[3C^2S^2(\tfrac12-p)-2CS^3\big]>0 .
\]
确实 \(\tfrac12-p>0.315\) 而 \(2S/(3C)=4t/(3(1+t^2))<0.302\)。所以在同一指定包内，合并所有原系数和全部分裂后
\[
       S_{4,+}^{\rm nat}+S_{4,-}^{\rm nat}\ \le -c w\mathcal C_R+o(1),
       \qquad
       C_{6,+}^{\rm nat}+C_{6,-}^{\rm nat}\ \ge c w\mathcal C_R+o(1)
\]
且各有 \(O(w\mathcal C_R)+o(1)\) 上界（取幅度）。两者的带符号和由 (2) 给绝对 \(o(1)\)。

上述符号还给不依赖介观选区的逐锚结论。将锚点平移至 \(0\)，记 \(u=y-X,\ v=z-X\)。在 \(|u|_\infty,|v|_\infty\ge L_0\) 且 \(u_q,v_q<0\) 时，完整十个三槽组按原权相加的点态分裂满足
\[
 c\,[D(v)G(u)+D(u)G(v)]
 \le -S^{\rm nat}_4(u,v)
 \le C'[D(v)G(u)+D(u)G(v)] .                                     \tag{1b}
\]
这里尚未乘磁窗及 \(RA_R^{-2}\)。固定 \(L_0\) 只需足够大。把差腿接 \(v\) 的一份写作
\(D(v)\sum_P b_P U_P(u)+\sum_{|B|=2} L_B(v)\sum_{i\in I\setminus B}b_{B\cup\{i\}}G(u-i)\)，其中 \(U_P\) 是普通三槽腿。首项除以 \(D(v)G(u)\) 的系数趋向上面证明严格为负的 \(\sum_P b_P\lambda_P\)（若 \(D(v)=0\)，该放置为零）。次项内的每一个键对权除以 \(G(u)\) 一致趋于上述严格正的合并系数，而 \(-L_B(v)\) 介于 \(\delta_BD(v)\) 和 \(C'D(v)\) 之间。交换 \(u,v\) 补回另一放置即得 (1b)。在 \(u_q,v_q>0\) 时，对两端一起作纵向反射，点态分裂改为正，右边的 \(D\) 取绝对值。这尤其把[同侧壳上原横向三槽和的比较](bulk-shell-response.md)推广到含中心项在内的全部原四次分裂。

六次原系数为 \(b_I=\sinh^4(2\beta_c)/2\)。令 \(\mathcal A=4wb_I\mathcal C_R\)。在同一区域，完整六次的八点全连通及三个分裂族分别满足
\[
\begin{split}
 S_{51}^{d}&=\mathcal A\,\lambda_I+o(1),\\
 S_{33}&=\mathcal A\sum_{\substack{B\subset I\\|B|=2}}
                      \lambda_{I\setminus B}\overline L_{B,R}+o(1),\\
 S_{51}^{\rm tr}&=\mathcal A\sum_{i\in I}\overline L_{I\setminus\{i\},R}+o(1),\\
 C_{8}&=-S_{51}^{d}-S_{33}-S_{51}^{\rm tr}+o(1).                   \tag{4}
\end{split}
\]
每项均含两种外源放置，最后使用 (2)。原单磁腿比较给 \(\lambda_I>0,\ \lambda_{I\setminus B}<0,\ \overline L_{B,R}\le-\delta_B<0\) 对二元 \(B\) 成立。所以前两项有严格正下界。

四槽的 \(\overline L_{B,R}\) 也仅需原磁端有限星记录及真空局部矩。对偶数个面上槽 \(A\subset I\) 记 \(m_A=\langle\sigma_A\rangle\)。在含这些槽的局部外场中，反射使 \(\langle d e^{\sum h_i\sigma_i}\rangle=0\)。故 \(\kappa(d,\sigma_v,(\sigma_i)_{i\in B})\) 是
\[
 \left.\partial_{h_B}
   \frac{\langle d\sigma_v e^{\sum_i h_i\sigma_i}\rangle}
        {\langle e^{\sum_i h_i\sigma_i}\rangle}\right|_{h=0}.
\]
因此用同一端点平均定义 \(l_B=\overline L_{B,R}\)，有 \(l_\varnothing=1\)，以及有限递推
\[
 l_B = n_B-
   \sum_{\substack{A\subseteq B,\ |A|>0\\ |A|\ {\rm even}}}m_A\,l_{B\setminus A},\qquad
 n_B=\overline{\prod_{i\in B\setminus\{0\}}(t+d_0 b_i)} .
\]
此处 \(t=\tanh\beta_c,\ d_0=t^{-1}-t\)，最右横线正是[上端六键的原有符号平均](source-plane-split.md)。把 \(\sigma_B\) 写成所有 \(i\in B\setminus\{0\}\) 上的中心横键能量之积，这在 \(|B|\) 为偶时也包含中心槽的正确奇偶。用 \(\{X,z\}\) 为源作有限键换源，每条横键贡献 \(t+d_0b_i\)，两轴向键之差贡献 \(d_0m_X\)。这是 \(n_B\) 的精确式。奇数个面上槽的真空矩及相应含两外槽矩均为零。上述递推于是由乘回分母逐个取导得到。

这组算式只扣除指定介观区域。即使补齐 (2) 的纵尾，四、六次完整读数均为绝对小量。其它横截面以及剩余纵层的带符号总和，仍须在完整切面上与固定接触匹配。
