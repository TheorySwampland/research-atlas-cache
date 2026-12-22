# 穿过上磁端的整层仍有严格的原体项剩余

取原来的两个非负固定磁窗，记上端为 $y$、下端为 $z$，$q=e_1$，物理切口的法向为 $n=e_3$。对每对实际磁端，只取 $X_q=y_q$ 的格层，并保留该格层与原物理上半空间的全部交集。所有读数都按 $\omega_{yz}=R A_R^{-2}g(y/R)f(z/R)$ 求和，$A_R^2=R^3\chi_R$。若取原得分中的 $R/2$，各读数同除以二。写 $B_{4,\Pi},B_{6,\Pi}$ 为按原系数求和的完整四次与六次体项，$\mathfrak B_\Pi=B_{4,\Pi}+B_{6,\Pi}$。定义 $T_L=\sum_{s\cdot q=0,\ |s|_\infty\le L}G(s)$。

在一列原接触 $\mathcal C_R\ge c_0>0$ 的尺度，有
$$
\begin{split}
 c_\beta\mathcal C_R\le B_{6,\Pi}=o(T_R),\qquad
 c_\beta\mathcal C_R\le-\mathfrak B_\Pi=o(T_R),\qquad
 c_\beta\mathcal C_R\le-B_{4,\Pi}=o(T_R).
\end{split}                                                        \tag{1}
$$
三个下界在原窗的全部非零接触尺度上都成立。上界所选尺度满足 $T_R\asymp\chi_R/R\gtrsim R^{1/3}$。因而这一整层上，十组三槽的带权六点全连通和与全部 $(3+1)(1+1)$ 分裂、八点全连通与全部三类六次分裂，各自抵消到相对 $o(1)$。完整原体项在同一格层还须由层外提供严格正的补偿，才能在整个平移区域达到绝对 $o(1)$。

## 包括与上端重合的锚

设 $s=y-X$，$d_X=\sigma_{X-q}-\sigma_{X+q}$，$D_X(z)=\langle d_X\sigma_z\rangle\ge0$，
$$
   M_X=\langle d_X\sigma_X\sigma_y\sigma_z\rangle .
$$
过 $X$ 的 $q$ 镜固定 $y$，故只有 $z$ 接奇腿的放置。[奇磁臂的原分量删图 (3)、(6)、(8)](reflected-ursell-response.md) 直接给
$0\le M_X=D_X(z)\mathbb E[G_H(X,y)]\le D_X(z)G(s)$，其中 $H$ 是删去该分量及其镜像后的铁磁图。固定面上的边全部保留。在此层中 $B_{6,X}\asymp M_X$，包括 $y=X$，因为取场导数时允许两个带标签的槽重合。对 $y\ne X$，同一删图的四横键条件均值给 $-(B_{4,X}+B_{6,X})\asymp M_X$。

在 $y=X$，条件化须保留中心自旋的额外插入。记 $p=\sigma_X$，$W$ 为四横邻自旋之和，$S=\sinh(2\beta_c),\,C=\cosh(2\beta_c)$。原得分为 $d_X[p H_0+K_0]$，其中 $H_0=\cosh^2(\beta_c W),\ K_0=-\sinh(\beta_c W)\cosh(\beta_c W)$。在删图中 $\mathbb E[p\mid W]=\tanh(\beta_c W)$，故 $\mathbb E[p(pH_0+K_0)\mid W]=1$。扣掉原双线性部分后，每份删图携带的完整体项系数为
$$
 1-A+\frac{rS}{2}\langle W\tanh(\beta_c W)\rangle_H,\qquad
 A=\langle\cosh^2(\beta_c W)\rangle_G,\quad 0<r<1,                  \tag{2}
$$
还需乘 $D_X(z)$ 并对该分量平均。$\sinh^2(\beta_c W)$ 的非常数 Walsh 系数全非负（展开 $\cosh(2\beta_c W)$），GKS 因此给
$A-1\ge\langle\sinh^2(\beta_c W)\rangle_H$。逐个 $|W|=2,4$ 有
$$
 \frac{\sinh^2(\beta_c W)}{W\tanh(\beta_c W)}
 =\frac{\sinh(2\beta_c|W|)}{2|W|}
 \ge\frac{\sinh(4\beta_c)}4=\frac{SC}{2}.
$$
$W=0$ 时两边的原读数均为零。又 $W\tanh(\beta_c W)\ge W^2\tanh(4\beta_c)/4$，而铁磁图中 $\langle W^2\rangle_H\ge4$。故 (2) 至多为 $-S(C-r)\tanh(4\beta_c)/2<0$，有界性给相反方向的常数界。此时 $M_X=D_X(z)$。综上，在穿源整层上逐锚有
$$
 B_{6,X}\asymp -\mathfrak B_X\asymp -B_{4,X}\asymp M_X\ge0.        \tag{3}
$$
仅留 $s=0$，原权下的 $D_y(z)$ 求和恰为 $2\mathcal C_R$；其余锚的符号相同。特别地，$-\mathfrak B_\Pi\ge S(C-r)\tanh(4\beta_c)\mathcal C_R$。这证明 (1) 的正下界。

## 从近根避让率给轴向键差的反射范数

以下 $a_R=\chi_R/R^3$，$\epsilon(l)$ 为[近邻根双电流避让率的上一致界](fixed-root-cancellation.md)。在宏观紧环 $\eta R\le |s|_\infty\le M R$，其中 $0<\eta<M<\infty$ 固定，证明
$$
 0\le M_X\le C_{\eta,M}\sqrt{\epsilon(\lfloor c_\eta R\rfloor)}
                         \frac{a_R^2}{R}.                            \tag{4}
$$
这一步保留每一对真实磁端及两键格差的符号。主要估计是一个真正的二阶格差，须在恢复 Ward 因子以前支付 $1/R$。

写 $E$ 为任一减去真空均值的单位键能。若两个这样的键（取向可异）相距 $\asymp R$，switching 与两点上界给
$|\langle E E'\rangle|\le C\epsilon(cR)a_R^2$。下述比较中的 $c,C$ 允许依赖已固定的宏观缓冲。设 $F(v)=\langle E_0 E'_v\rangle$，其中两个键的类型固定。对任一坐标或面对角步 $b$，若 $|v\cdot b|\gtrsim R,\ |v|=O(R)$，记 $\delta_b=\tau_b+\tau_{-b}-2$，则
$$
 |\delta_b F(v)|\le C\epsilon(cR)a_R^2/R^2.                        \tag{5}
$$
沿 $b$ 作正转移，在两端各保留长度 $\asymp R$ 的反射深度。每端的反射平方范数就是两个相隔 $\asymp R$ 的中心键能协方差，至多 $C\epsilon(cR)a_R^2$；面对角反射也将单位键映为单位键。中央的 $T^{k}(1-T)^2$ 算符范数至多 $C/R^2$。沿面对角走一步跨过两个整数层。[正转移及逐方向格差](rectangle-shear-response.md)

对垂直于 $q$ 的坐标步 $i$，在 $q$ 镜外深度 $\asymp R$ 的一个中心键能和它的一阶横差，反射范数分别至多 $C\sqrt{\epsilon(cR)}a_R$ 与 $C\sqrt{\epsilon(cR)}a_R/R$。后者的平方为 $-\delta_i F(hq+O(1))$，$h\asymp R$。应用精确恒等式
$$
 2\delta_i=\delta_{q+i}+\delta_{q-i}-(\tau_i+\tau_{-i})\delta_q
$$
和 (5)，所有右侧方向均有纵深。[原格二阶横差恒等式 (4)](https://github.com/TheorySwampland/ising-model-cache/blob/a15eecfe028937410aea98c6255db7921d81240b/research/critical-3d-ising-stress-scale-path/work/plaquette-covariance.md)
于是只要两键的 $q$ 投影相隔 $\gtrsim R$，一端取 $q$ 差、另一端取 $i$ 差的协方差绝对值至多 $C\epsilon(cR)a_R^2/R^2$。确实在 $q$ 方向的中央留下 $T^k(1-T)$ 支付纵差，余下两端恰由上述普通键能及横差的反射范数控制。键放置的有界步变化只需缩小固定缓冲。

取横向坐标 $i$ 并定向使 $s\cdot i=|s|_\infty$。镜法向取 $w=i-q$。两枚磁端对 $X$ 的 $w$ 投影均至少 $\eta R$：原两窗的纵向投影间隔大于 $0.37R$，横向坐标差小于 $0.12R$。取在 $X$ 与两个磁端之间并离两侧各有 $\gtrsim_\eta R$ 深度的合法格点镜。$d_X\sigma_X$ 是相邻两根 $q$ 键的有向差，反射将差的方向 $q$ 变为 $i$。两份有向差的锚在 $q$ 投影上相隔 $\gtrsim_\eta R$。因此其反射平方范数正由上一段的混合二阶差上盖。磁端一侧用 $\sigma_y\sigma_z-G(y-z)$，其反射平方范数由 Lebowitz 的两种跨镜配对上盖为 $C_\eta a_R^2$。反射 Schwarz 即得 (4)。这也给出宏观紧环内逐锚的六点、八点与对应原分裂合计的同一界，由 (3) 即可。

## 求和至整张源层

选 $1<d<4/3$。存在无穷多个 $\chi_N/N^d$ 创记录的整数 $N$，因为 $\chi_N\gtrsim N^{4/3}$。在每枚这样的 $N$ 的固定倍率邻域内有一个二进 $k$ 使 $Q(k)-Q(2k)\gtrsim\chi_k/k^3$，$Q(j)=G(jq)$；于是 $R=k+2$ 有 $\mathcal C_R\ge c_0$。[记录尺度、轴向落差与原磁窗](translation-current-estimate.md) 固定倍率的盒比较及记录性质共同给 $\chi_j\le C(j/R)^d\chi_R$ 对 $1\le j\le R$ 成立。每个半径 $j$ 的二进平面环质量至多 $C\chi_j/j$，这是因为 $G(s)\le C\chi_j/j^3$。从小到大累加得到
$$
       T_{\lfloor\eta R\rfloor}\le C\eta^{d-1}\chi_R/R,\qquad
       T_R\asymp\chi_R/R,                                          \tag{6}
$$
第一式取 $1/R\le\eta\le1$，后一式的下界沿 $q$ 对磁盒分层即可。

按 $s$ 拆成内盘、紧环与外区。内盘由 $M_X\le D_X(z)G(s)$ 及上磁窗的平移偶极读数一致有界，花 $O(T_{\lfloor\eta R\rfloor})$。紧环用 (4)，每对磁端有 $O_M(R^2)$ 个锚，$\sum_{y,z}\omega_{yz}=O(R^4/\chi_R)$，故花 $C_{\eta,M}\sqrt{\epsilon(\lfloor c_\eta R\rfloor)}\chi_R/R$。若 $|s|>MR$ 且 $M$ 充分大，滑动红外与原格梯度给
$G(s)\le C\chi_R/(R^2|s|)$ 与 $D_X(z)\le C\chi_R/(R^2|s|^2)$，整个外区花 $C\chi_R/(MR)$。[原格层的磁窗奇投影与远尾](source-plane-split.md) 合计 $\sum\omega_{yz}M_X$ 除以 $T_R$，先令 $R\to\infty$，再令 $\eta\downarrow0,\ M\to\infty$，得零。上述三处均可先对完整局部矩取绝对值再求和。

在该整层，六次三类分裂分别为 $+\Theta(T_R)$，八点全连通为 $-\Theta(T_R)$。[原八点与逐族符号](reflected-ursell-response.md) 四次原分裂 $S_{4,\Pi}$ 也有 $-S_{4,\Pi}\asymp T_R$。实际上[原十组三槽的严格系数 (1b)](mesoscopic-bulk-coefficient.md)在 $y$ 位于固定面时，接 $y$ 的奇腿恒为零，接 $z$ 的放置仍在 $|s|_\infty\ge L_0$ 上满足 $-S_{4,X}\asymp D_X(z)G(s)$。固定多个小 $s$ 各花 $O(1)$；$\sum\omega_{yz}D_X(z)G(s)\asymp T_R$ 由[原磁窗的整层估计 (1)–(3)](source-plane-split.md)给出。故 $C_{6,\Pi}/(-S_{4,\Pi})\to1$，$(-C_{8,\Pi})/S_{6,\Pi}\to1$，但 (1) 的正下界在绝对 Ward 单位保留下来。式 (4) 只在两源都能与锚点作上述分离时成立，式 (6) 的内盘紧性通过选取记录尺度传入，均未将层外或混合镜侧锚点计入。

## 正经典密度子列上的整层系数

若 $\liminf \chi_R/R^2>0$，整个源层上各个原分裂的首项还能由同一个明确的几何积分求出。这里沿原窗的合法格距，不要求创记录。令 $a_R=\chi_R/R^3$，$K(\xi)=a_*/|\xi|$，其归一化是
$$
 a_*^{-1}=\int_{[-1,1]^3}|\xi|^{-1}\,d^3\xi .
$$
这是[正经典分支的两点切点](mixed-cut-fluctuation.md)在盒磁化率单位下的核；由 $R^{-3}\sum_{|v|_\infty\le R}G(v)/a_R=1$ 及红外的可积上盖确定常数。对 $s\in q^\perp$、$Y,Z\in\mathbb R^3$ 定义
$$
 \mathcal J=\int d^3Y\,d^3Z\,g(Y)f(Z)
    \int_{q^\perp}d^2s\,{\bf1}_{(Y-s)_n>1/4}\,
          K(s)\,2\partial_qK(Z-Y+s) .                               \tag{7}
$$
其中 $\partial_q$ 对核的自变量取导。下端满足 $Z_q<Y_q$，而 $s_q=0$，故导数严格为正；$Y$ 邻域有一片满足切口限制的 $s$，所以 $\mathcal J>0$。$s=0$ 的奇性 $1/|s|$ 在二维可积，远尾即使用 $O(|s|^{-2})$ 的普通梯度界也可积。$T_R/(\chi_R/R)\to\int_{[-1,1]^2\subset q^\perp}K(s)\,d^2s$，因此换成 $T_R$ 单位时只需再除这个常数。

以 $P\subset I=\{0,\pm e_2,\pm n\}$ 表示三槽或五槽组，$\lambda_A=\lim_{|s|\to\infty}\kappa((\sigma_i)_{i\in A},\sigma_s)/G(s)$，单个槽有 $\lambda_{\{i\}}=1$。令 $L_B(v)=\kappa(d_0,(\sigma_i)_{i\in B},\sigma_v)$，$|B|$ 为偶数。下式所用的幅度可以在同一批**原磁源**上计算，
$$
 l_{B,R}=\frac{\sum_{X,z}g(X/R)f(z/R)L_B(z-X)}
                    {\sum_{X,z}g(X/R)f(z/R)D_X(z)},\qquad l_{\varnothing,R}=1 .
$$
在每个固定在 $X$ 的锚上，$y$ 接奇腿的放置严格为零，包含两个外端的完整分裂只留下 $L_B(z-X)\,\kappa((\sigma_{X+i})_{i\in P\setminus B},\sigma_y)$ 这一放置；每个 $B$ 各有一项。定义
$$
 \begin{split}
 h_{d,R}&=\lambda_I,\\
 h_{33,R}&=\sum_{\substack{B\subset I\\ |B|=2}}l_{B,R}\lambda_{I\setminus B},\\
 h_{{\rm tr},R}&=\sum_{i\in I}l_{I\setminus\{i\},R},\qquad
 h_{6,R}=h_{d,R}+h_{33,R}+h_{{\rm tr},R},\\
 h_{4,R}&=\sum_{\substack{P\subset I\\ |P|=3}}b_P
                \left(\lambda_P+\sum_{i\in P}l_{P\setminus\{i\},R}\right).
 \end{split}                                                        \tag{8}
$$
这里 $b_P$ 为[十个原四次系数](reflected-split.md)，$b_I=\sinh^4(2\beta_c)/2$。对于本节未额外除二的 Ward 权，整层读数依次为
$$
 \begin{split}
 \frac{R}{\chi_R}\big(S_{51,\Pi}^{d},S_{33,\Pi},S_{51,\Pi}^{\rm tr},
                                  C_{8,\Pi}\big)
    &= b_I\mathcal J\,(h_{d,R},h_{33,R},h_{{\rm tr},R},-h_{6,R})+o(1),\\
 \frac{R}{\chi_R}(S_{4,\Pi},C_{6,\Pi})
    &=\mathcal J\,(h_{4,R},-h_{4,R})+o(1).                          \tag{9}
 \end{split}
$$
每种六次分裂占总分裂的比例为 $h_{\alpha,R}/h_{6,R}+o(1)$。三笔 $h_{\alpha,R}$ 各有一致正的上下界；$h_{4,R}$ 有严格负上界。这些幅度的同列收敛无需另作假设，(9) 准许 $l_{B,R}$ 随格距变化。幅度若取聚点，其比例也随之取聚点。[物理端点上的 $l_{B,R}$ 递推与局部奇偶记录](mesoscopic-bulk-coefficient.md)

为证，先取有限多个 $B$ 的共同偶极聚点。在上述归一化下，
$R^{-3}\sum_v(R/a_R)L_B(v)\,\delta_{v/R}\Rightarrow \ell_B\,2\partial_q K$，且将其与 $f$ 卷积后在紧集一致收敛；$B=\varnothing$ 时 $\ell_\varnothing=1$。[固定面单磁偶极的分布极限及卷积](longitudinal-slab-cancellation.md) 直接与 $g$ 再积分，$l_{B,R}\to\ell_B$；分母乘 $R/(2A_R^2)$ 后趋于 $\int g(Y)f(Z)\partial_qK(Z-Y)\,dYdZ>0$。对 $\eta R\le|y-X|\le MR$ 的格层，相对坐标只有两维。普通腿除 $a_R$ 在这块紧环上一致趋于 $\lambda_{P\setminus B}K(s)$。先对 $z$ 作上述卷积，再对 $y$ 和横向位移作 Riemann 和。切口仅保留 $(Y-s)_n>1/4$，等号是零测超平面。归一化可直接数出：两个端点及二维相对坐标给 $R^8$，磁权给 $R/A_R^2$，两腿给 $a_R^2/R$，乘积恰为 $\chi_R/R$。原 $d$ 的中心差已给 (7) 中的二倍，固定面上只有一个奇腿放置。

内盘用 $|L_B|\le C|D|$、普通腿 $\le CG(s)$，给 $O(T_{\eta R})=O(1+\eta R)$；当前 $\chi_R/R\gtrsim R$。外区在 $\chi_R/R$ 单位花 $O(1/M)$，与上节相同。式 (4) 也使完整矩在这个分支直接为 $o(\chi_R/R)$，无需 (6) 的记录条件。先去内外截断，便得到 (9) 在所选共同聚点上的等式。再将 $\ell_B$ 换回同列的实际 $l_{B,R}$；任一子列都可作此抽取，即得所述形式。$\mathcal J$ 固定，局部幅度的严格符号来自[原删图比较](reflected-ursell-response.md)和[四次带原系数的严格比较 (1b)](mesoscopic-bulk-coefficient.md)。绝对 Ward 精度所留的完整矩仍受 (1) 的非零下界。

## 固定面本身的接触系数

上述严格剩余还可分出一个可求系数的部分。记 $P=q^\perp\cap\mathbb Z^3$，$G_P(s)$ 为只保留 $P$ 上全部最近邻键、耦合仍取三维 $\beta_c$ 的二维零场二点函数，$\chi_P=\sum_{s\in P}G_P(s)$。每个承载奇磁臂的分量 $U$ 在开半侧，删去它及其镜像后，$P$ 完整留在 $H$。这里的坐标以 $X$ 为原点。

对固定的 $s=y-X$，用 $G_H(i,s)$ 表示删图中两点的相关。由 (2) 及非重合时的中心条件均值，真实合计逐端点恰为
$$
 -\mathfrak B_X =
 D_X(z)\left(
     \mathbb E_{U}\!\left[A\,G_H(0,s)-\frac{rS}{2}
                       \sum_{i=\pm e_2,\pm n}G_H(i,s)\right]
                -\mathbf1_{s=0}\right).                              \tag{10}
$$
在 $s=0$，$\sum_iG_H(i,0)=\langle W\tanh(\beta_cW)\rangle_H$，故接触的单位系数与 (2) 相符。把 (10) 中每条普通磁腿精确分成 $G_P(s-i)$ 及 $G_H(i,s)-G_P(s-i)$。各腿的后一项由 GKS 非负，它们在 (10) 带不同系数。第一部分连同 $\mathbf1_{s=0}$ 记为 $\mathfrak B_\Pi^{P}$，采用 $\mathfrak B_\Pi$ 的原符号。则在相同两窗及 $R/A_R^2$ 权下有
$$
 -\mathfrak B_\Pi^{P}=
       2\big[(A-2rS)\chi_P-1\big]\,\mathcal C_R+O(R^{-2}),
 \qquad (A-2rS)\chi_P-1>0 .                                        \tag{11}
$$
这里的三维磁窗、接触、奇磁腿及其质量均保持原值。只对删图中的偶磁腿抽取固定平面给出的项。

具体地，令 $h(s)=A G_P(s)-(rS/2)\sum_iG_P(s-i)-\mathbf1_{s=0}$。对确定图 $H=P$，中心的四根横键仍在，故 (2) 的不等式及非重合时的[四横键估计 (8)–(9)](reflected-ursell-response.md)仍适用，给 $h(s)\ge c_\beta G_P(s)$，包括 $s=0$。图 $P$ 上的高温自避路上界及 $3t<1$ 给 $G_P(s)\le C(3t)^{|s|_1}$；这里可用[原临界耦合区间](full-source-star.md)。因此 $h$ 为偶函数且具有有限二次矩，求和得 (11) 中的正系数。对于 $|s|\le cR$，上窗固定法向缓冲保证 $X=y-s$ 在物理上半空间。将 $s,-s$ 平移回上窗，两个平滑权的中心二阶差至多为 $C|s|^2/R^2$ 乘固定紧支包络。该包络与 $D_X(z)$ 的归一化读数为 $O(1)$，因为一格差可移到窗上。原未移位的读数为 $2\mathcal C_R$。对 $|s|>cR$ 用指数尾支付全部平移及物理半空间截断，至多乘固定的 $R$ 次幂，即证 (11)。

还可在真实体项中删去磁端附近任意**固定**半径 $k$ 的圆盘。对 $|s|_\infty>k$，(3) 与 GKS 逐项给 $-\mathfrak B_X\ge c_\beta D_X(z)G_P(s)$。用同一磁窗平移估计求和，剩余整层的原读数满足
$$
 -\mathfrak B_{\Pi,\,|s|_\infty>k}\ge
     2c_\beta\mathcal C_R\sum_{|s|_\infty>k}G_P(s)-O(R^{-2}).       \tag{12}
$$
每个固定 $k$ 的平面尾和严格为正。因此即使移去整个有限磁源星，仍必须由源层以外的锚点或被移去的区域补偿这笔负量；而在同一层被移去的完整体项也为负。式 (11) 给出了固定平面所付的绝对系数，$H$ 中延伸至平面之外的磁腿仍按 (10) 的原系数求差。
