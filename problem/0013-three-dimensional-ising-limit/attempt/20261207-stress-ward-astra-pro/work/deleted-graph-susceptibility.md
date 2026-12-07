# 局限在锚点盒内的偶磁腿及其平移读数

沿用[成对格层](paired-source-layer.md)中的上磁窗 $g$、下磁窗 $f$、平移方向 $q=e_1$、法向 $n=e_3$ 和切口 $X_n>c_R$。采用 $R A_R^{-2}$ 约定，$A_R^2=R^3\chi_R$；得分取 $R/2$ 时将文中体项读数同除二。在原接触 $\mathcal C_R\ge c_0>0$ 的尺度上，可在偶磁腿中只保留锚点周围一个增长的立方盒。按原系数求完两种磁端放置，保留下来的完整四、六次合计趋于负无穷。这个结论对任意增长速度都成立，盒半径甚至可取一个充分小但固定的宏观长度。下面给出一个可在有限图上测的系数，以及得到幂下界的极限次序。

## 在远磁端的实际奇分量权下取磁化率

令 $D_X(a)=\langle(\sigma_{X-q}-\sigma_{X+q})\sigma_a\rangle$。当下端 $z$ 接奇腿时，以 $X$ 为原点记录其正电流分量 $U$，令 $H$ 为在原格删去 $U$ 及其 $q$ 镜像所得的图。固定面及中心的四条横键都在，两条中心轴键都不在。定义随机根图的概率律 $\nu_R$：以 $g(X/R)f(z/R)D_X(z)$ 对 $X,z$ 抽样，再用该对端点下奇分量的原条件概率抽样。前一步归一化乘 $R/A_R^2$ 后恰为 $2\mathcal C_R$。[实际分量的删图恒等式 (3)、(6)](reflected-ursell-response.md)

写 $\Lambda_L=[-L,L]^3\cap\mathbb Z^3$，
$$
 \Xi_L(H)=\sum_{v\in\Lambda_L}G_{H\cap\Lambda_L}(0,v).
$$
所有边取原耦合及自由边界，缺站的二点取零。存在绝对固定的 $\eta>0$，使充分大整数 $K$ 满足
$$
 \liminf_{\substack{R\to\infty\\\mathcal C_R\ge c_0}}
       \mathbb E_{\nu_R}\Xi_{4K}(H)
 \ \ge\ c_\beta T_{\lfloor\eta\sqrt K\rfloor}
 \ \gtrsim\ K^{1/6},\qquad
 T_j=\sum_{s\perp q,\ |s|_\infty\le j}G(0,s).                         \tag{1}
$$
$\Xi_L$ 是有限邻域的有界函数。因此在任一 $\nu_R$ 的局部弱聚点，**同一随机根图律**满足全部 $K$ 的 (1)。其期望磁化率无穷，(1) 没有给出几乎处处发散。

固定横向偏移 $s$ 和层数 $K$，记 $\mathcal P_R(K,s)$ 为[穿源有限柱 (8)](paired-source-layer.md)右侧对原两窗、原半空间作的 Ward 求和，其中柱的横坐标为 $p=y_\perp-s$。对于固定偏移，当 $R$ 足够大时整根柱在上半空间。沿 $q$ 望远镜后得到过 $y$ 的镜面两侧的一对轴键能之差；镜面上的 $\sigma_y$ 接偶腿，下端接奇腿，故 $\mathcal P_R(K,s)\ge0$。把望远镜前同一读数按奇腿所接的端点拆开。下端接奇腿的一笔为 $2\mathcal C_R\sum_{|j|\le K}\mathbb E_{\nu_R}G_H(0,s+jq)+o_{K,s}(1)$。这里把 $g((X+s+jq)/R)$ 移回 $g(X/R)$ 只花 $O_{K,s}(1/R)$，用平滑包络与 $D_X(z)$ 的原磁窗配对上界。上端接奇腿的一笔已有带原窗格差的系数 $-2\mathcal C_R\sum_{k\le K}k\lambda_M(k,s)+o_{K,s}(1)$，$\lambda_M$ 为[单磁电流极限 (2)–(5)](paired-source-layer.md)给的磁系数。因此
$$
 \sum_{|j|\le K}\mathbb E_{\nu_R}G_H(0,s+jq)
   =\sum_{k=1}^K k\lambda_M(k,s)
       +\frac{\mathcal P_R(K,s)}{2\mathcal C_R}+o_{K,s}(1).           \tag{2}
$$
在 $|s|_\infty\le J=\lfloor\eta\sqrt K\rfloor$ 求和。[成对层 (6a)](paired-source-layer.md)的三角和证明已经在这个有限盘内给出 $\sum_{|s|_\infty\le J}\sum_{k=1}^K k\lambda_M(k,s)\ge c T_J$。故 $\mathscr V_K=\{s+jq: |s|_\infty\le J,\ |j|\le K\}$ 上无限删图二点的和有 (1) 所需下界。它的站数为 $O(K^2)$。

还须把普通磁腿的相互作用真正限制在 $\Lambda_{4K}$。以下比较对每个确定的最近邻子图 $H$ 都成立。若 $0\ne v\in\mathscr V_K$ 在图内，取 $2K\le m<4K$，在 $S=(H\cap\Lambda_m)\setminus\{v\}$ 上对 $0,v$ 用 Simon–Lieb 不等式。越出 $S$ 有两种可能。通过邻站 $b$ 直接进入 $v$ 的项至多 $tG_{H\cap\Lambda_m}(0,b)\le G_{H\cap\Lambda_m}(0,v)$，因为 $b,v$ 的键在盒内，GKS 可沿这条键补一步，$t=\tanh\beta_c$。这种项至多六个。经 $b\in\partial\Lambda_m$ 到盒外 $b'$ 的项，末段由 $G_H(b',v)\le G(b'-v)\le C/K$ 上盖，首段由 $G_{H\cap\Lambda_{4K}}(0,b)$ 上盖。因此
$$
 G_H(0,v)\le 6G_{H\cap\Lambda_{4K}}(0,v)
     +\frac C K\sum_{b\in\partial\Lambda_m}G_{H\cap\Lambda_{4K}}(0,b).
$$
若 $v=0$ 用第一项即可，缺站则左边为零。对 $m$ 平均，径向边界各只出现一次，单站误差至多 $C\Xi_{4K}(H)/K^2$。对 $\mathscr V_K$ 求和即得 $\sum_{v\in\mathscr V_K}G_H(0,v)\le C\Xi_{4K}(H)$。结合 (2) 得 (1)；末一幂界使用 $T_J\ge\chi_J/(2J+1)\gtrsim J^{1/3}$。这里无需估计近根避让率或加边后两个不同磁化率的差。[Simon–Lieb 的自由内图形式，引理 2.7](https://arxiv.org/abs/1502.03050)

## 一条纵线上两种磁端放置的系数差

式 (2) 的非负端面还可从上方控制。置 $Q(K)=G(Kq)$。对任何固定 $s\perp q$ 及整数 $K\ge1$，
$$
 0\le \limsup_{\substack{R\to\infty\\\mathcal C_R\ge c_0}}
 \frac{\mathcal P_R(K,s)}{2\mathcal C_R}
 \le C_{f,g,c_0}(K+1)G(s+Kq)\le C_{f,g,c_0}.                        \tag{3}
$$
确实关于过 $y$ 的镜，轴键与其镜像之差拆成两份“奇自旋乘偶自旋”，轴键两端的镜深为 $K,K+1$。用[源旁环的逐键折叠上界 (3)](source-annulus-flux.md)，固定面到偶端的二点至多为 $G(s+Kq)$，奇端连下磁窗的核为两个横向同位、纵向相隔 $2K$ 或 $2K+2$ 的二点之差。把此差移到平滑的窗上，恢复 Ward 因子后至多花 $C(K+1)$，因为每个定步平移的两窗二点质量在 $A_R^2$ 单位有一致上界。对固定 $s,K$ 取极限时这个常数可与 $s,K$ 无关。末式用轴向单调性和 $G(Kq)\le C/(1+K)$。

沿某一 $\nu_R$ 的局部弱聚点 $\nu$，(2)–(3) 对无限删图的 $G_H$ 也能传极限。对固定 $v$，把 $G_H(0,v)$ 换成半径 $m$ 的自由盒二点；误差在所有 $H$ 上一致趋零。具体地，在内图用任意外配置和自由边界的测度都夹在全正与全负边界律之间。单调耦合中 $0,v$ 任一站在两个极端边界下不同号的概率，至多由相应站的正边界磁化强度之和上盖。GKS 将两项上盖为完整临界格在距边界 $m-|v|_\infty$ 处的正边界磁化强度，由临界自发磁化为零而趋零。[临界磁化连续性](https://doi.org/10.1007/s00220-014-2093-y) 这样先传有限盒，再送 $m$，得到
$$
 0\le\sum_{|j|\le K}\mathbb E_\nu G_H(0,s+jq)
             -\sum_{k=1}^K k\lambda_M(k,s)
        \le C(K+1)G(s+Kq).                                          \tag{4}
$$
这是同一近源轴柱中两个放置的加性误差，不随纵向层数增长。若 $\sum_{k\ge1}Q(k)<\infty$，则上盖趋零，两和各由 $\sum Q$ 上盖。用成对层的望远镜 (5) 得每条纵线的绝对匹配
$$
 \sum_{j\in\mathbb Z}\mathbb E_\nu G_H(0,s+jq)
     =\sum_{k\ge1}k\lambda_M(k,s)
     =\sum_{k\ge1}\big[F_k(s)-G(q)\big].                             \tag{5}
$$
$F_k(s)$ 为三枚局部自旋的单磁 IIC 系数。这项等式在纵线可和的分支确定了左侧的值，与选择哪一个上述聚点无关。它只涉及逐柱的轴键响应 $M$；原体项另含四个横邻槽。

## 原半空间内完整四、六次的盒内部分

对每个锚点及每个磁端放置，保持原奇分量权，只把剩余偶腿所处的图 $H$ 换成 $H_L=H\cap\Lambda_L(X)$。令 $B_{4,R}^{[L]},B_{6,R}^{[L]}$ 为两个阶数由此定义的半空间读数，按原位移恢复磁窗及原系数。逐阶可直接在[原 Wick 场导数 (6)](reflected-ursell-response.md)的完整项中用 $e^{F_G-F_{H_L}}\partial_v F_{H_L}$，其中 $G$ 仍为原三维真空图。于是普通外端在盒外时该放置为零。所有固定面星槽均在盒内，$L\ge2$，中心四横键完整；原得分的条件均值和三个、五个平面槽的删图估计照用。[原系数及重合槽](source-layer-cancellation.md) 具体地，在负侧磁端接奇腿时，去掉公因子 $D_X(a)>0$ 后，有
$$
 B_{6}^{[L]}\asymp G_{H_L}(X,v),\qquad
 -(B_4^{[L]}+B_6^{[L]})=h_{H_L}(X,v)\asymp G_{H_L}(X,v),
 \qquad -B_4^{[L]}\asymp G_{H_L}(X,v).                              \tag{6}
$$
这里 $h_J=A G_J(X,v)-b\sum_{i=\pm e_2,\pm n}G_J(X+i,v)-{\bf1}_{v=X}$，$b=r\sinh(2\beta_c)/2$；符号比较也可由[三层计算 (1)](three-layer-response.md)对同一中心条件图直接复用。截断前后各自的四次都包含六点全连通及 $(3+1)(1+1)$ 分裂，六次包含原八点项及分裂项。

固定 $\ell_*>0$，小于上窗到下窗沿 $q$ 的间隔以及下窗到物理切口沿 $n$ 的间隔（单位为宏观长度）。若 $L\le\ell_*R$，下端 $z$ 总在锚点盒外，只有 $z$ 接奇腿、$y$ 接偶腿能贡献，且非零项必有 $z_q<X_q$。因此 (6) 在整个半空间同号。记
$$
 U_{R,L}=\mathbb E_{\nu_R}\sum_{v\in\Lambda_L}h_{H_L}(0,v),
 \qquad c\,\mathbb E_{\nu_R}\Xi_L\le U_{R,L}\le C\chi_L .
$$
沿任一 $L=L(R)\to\infty,\ L\le\ell_*R$，在非零接触尺度有
$$
 B_{4,R}^{[L]}+B_{6,R}^{[L]}\longrightarrow-\infty,\qquad
 -B_{4,R}^{[L]},\ B_{6,R}^{[L]}\longrightarrow+\infty.              \tag{7}
$$
为证，只在非负幅度中留下每个固定 $4K$ 盒内的位移。比较 (6) 后用 GKS，将普通腿的图缩到 $H_{4K}$。把有限个平移上窗移回 $X$，误差为 $o_K(1)$，此时 $X$ 自动在物理上半空间。故三笔正幅度的下极限均 $\ge c\,\liminf_R(2\mathcal C_R\mathbb E_{\nu_R}\Xi_{4K})$。由 (1) 再令 $K\to\infty$。这个次序允许原定 $L$ 任意慢或取到 $\lfloor\ell_*R\rfloor$。

当 $L=o(R)$ 且上窗相对切口的缓冲固定，完整合计还满足
$$
 -(B_{4,R}^{[L]}+B_{6,R}^{[L]})
       =2\mathcal C_R U_{R,L}
            +O\!\left(\frac{L\chi_L}{R}\right).                      \tag{8}
$$
将 $g((X+v)/R)$ 移到 $g(X/R)$ 的点态代价为 $C L/R$ 乘一个固定光滑包络。用 (6)、$G_{H_L}\le G$ 求和，再用该包络与下窗的原偶极配对一致有界，即得误差。特别是 $L=o(R^{1/3})$ 时，误差为绝对 $o(1)$，而 $U_{R,L}\to\infty$。由 (1) 可选 $L=L_R\to\infty$ 足够慢，使 $U_{R,L_R}\gtrsim L_R^{1/6}$ 与 (8) 的绝对误差同时成立；对于任意预定增长速度，(7) 给发散，不给这个幂的统一速率。

记 $\mathfrak B_R^+$ 为同一平移检验的原完整四、六次体项，在两个逐放置展开中分别扣掉上述有限图读数，得 $\mathfrak B_R^{\mathrm{out},L}$。这是恢复盒外耦合所造成的带符号差。若完整 Ward 余项为 $o(1)$，在 $L=o(R^{1/3})$、$L\to\infty$ 时必须有
$$
              \mathfrak B_R^{\mathrm{out},L}
                  =2\mathcal C_R U_{R,L}+o(1).                       \tag{9}
$$
对固定正宏观半径 $\ell_*R$，所需恢复量同样趋于正无穷，由 (7) 即得。固定三层只能留下阶一的负量；(1)、(7) 将原奇分量周围三维有限盒的累积效应算进了缺口。盒外恢复同时改变 $h_J$ 中符号相反的中心及四横邻二点，式 (9) 的绝对余差仍开放。
