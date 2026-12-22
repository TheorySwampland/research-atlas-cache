# 上磁源两侧格层的有限差与补偿

沿用[上磁源格层](source-layer-cancellation.md)的两窗和原权 $\omega_{yz}=R A_R^{-2}g(y/R)f(z/R)$。若采用得分中的 $R/2$，下文所有体项读数同除以二，$\mathcal C_R$ 仍按既定公式定义。取 $q=e_1$，$n=e_3$，$d=\sigma_{-q}-\sigma_q$。记 $Q=A\sigma_0-(r\sinh(2\beta_c)/2)W$ 为原双线性中与 $d$ 相乘的因子，$P_6$ 为原六次 Wick 多项式中与 $d$ 相乘的固定面奇多项式，含原系数。$B_4$ 含原十组三槽的六点全连通以及全部 $(3+1)(1+1)$，$B_6$ 含八点全连通及全部分裂。取 $X$ 在物理上半空间，在 $X$ 处作 $q$ 镜折叠。以下的“近放置”指 $d_X$ 的反射奇端接上磁端 $y$，“远放置”指它接下磁端 $z$。同一实际双源矩是这两个放置的有向和。

## 两个实际轴邻锚点

仅取 $X=y\pm q$，两项乘各自原权后，完整体项满足
$$
 B_{4+6}^{\rm ax}=2\lambda_Q(1,0)\mathcal C_R+o(1),\qquad
 B_{6}^{\rm ax}=-2\lambda_6(1,0)\mathcal C_R+o(1),\qquad
 B_{4}^{\rm ax}=2[\lambda_Q(1,0)+\lambda_6(1,0)]\mathcal C_R+o(1).       \tag{1}
$$
两个常数都严格为正。这个总和已经包含两个端点的所有放置，因为 $d_X(\sigma_{X-q}+\sigma_{X+q})=0$ 使远放置逐配置为零。各个轴邻锚的朴素绝对估计会丢掉原窗的一次格差。

## 保留原窗作格差

令 $k\ge1,\ s\cdot q=0$，在锚点坐标中置 $u_\pm=s\pm kq$，$Z=(\sigma_{u_-}-\sigma_{u_+})/2$，$S=(\sigma_{u_-}+\sigma_{u_+})/2$。记
$$
 L_M(k,s;v)=\langle d\sigma_0 Z\sigma_v\rangle,\qquad
 L_Q(k,s;v)=\langle dQ Z\sigma_v\rangle,\qquad
 L_6(k,s;v)=\langle dP_6 Z\sigma_v\rangle,
 \qquad D_k(s)=G(s+(k-1)q)-G(s+(k+1)q).
$$
$v=z-X$。当 $v$ 在实锚的宏观远侧，中心与两外端不重合。[奇分量实删图及原系数比较 (6)、(8)、(9)](reflected-ursell-response.md)逐放置给出
$$
  0\le L_M=D_k(s)\mathbb E_{w_{u_-}}G_H(0,v)\le D_k(s)G(v),
  \qquad c L_M\le L_Q,L_6\le C L_M.                                 \tag{2}
$$
这里 $\sigma_v$ 仅保留其偶分量，因为 $dZ$ 及所有固定面自旋均镜偶。删图 $H$ 保留四条中心横键；在 $v\ne0$ 条件积分 $\sigma_0$，原得分均值为零，故原 $B_{4+6}$ 的局部核为 $-dQ$。两放置中若某个偶端恰在删除集则取零。(2) 的号沿用 $u_-$ 方向，对 $u_+$ 的近放置须反号。对固定 $k$，因 $s\cdot q=0$ 且两窗在 $q$ 方向相隔固定宏观距离，所有非零窗上均有 $|v|\gtrsim R$。

对 $i=M,Q,6$ 置 $\lambda_i(k,s)=\lim_{|v|\to\infty}L_i(k,s;v)/G(v)$。这是一个固定有限支撑奇多项式的比值，按[磁源近邻的奇边翻转证明](magnetic-source-neighborhood.md)，用单源电流局部极限即存在且与方向无关。各 $\lambda_i$ 满足 (2) 的同一比较。轴邻情况有 $\lambda_M(1,0)>0$。此时 $u_-=-q$，奇分量删图展开允许孤立单点 $U=\{-q\}$，其未归一化权有一致正下界，因为只删去两个点及其有限条关联键，余下配分函数与原图的比有一致正下界。该项的普通腿是删掉 $\pm q$ 的 $G_H(0,v)$，对 $|v|$ 大仍 $\ge cG(v)$。为见后一比，取包住删点的固定立方盒 $K=[-3,3]^3$，记 $\mathcal N$ 为与盒相邻的外站。原 FK 中从 $v$ 到 $0$ 的路径必先抵达某个 $b\in\mathcal N$。盒外各边的边缘律相对于盒外自由 FK 律，由有限个边界点引起的配分函数比一致有界（条件边界连线的线数因子在 $2^{-|\mathcal N|}$ 与一之间）。故 $G(v)\le C\sum_{b\in\mathcal N}G_{G\setminus K}(b,v)$。在 $H$ 中从 $0$ 沿有界长度路径可达每个 $b$，GKS 给 $G_H(0,v)\ge cG_{G\setminus K}(b,v)$。这也从 (2) 确定 (1) 的严格号。[单源电流 IIC，Panis 定理 3.1](https://arxiv.org/html/2406.15243v2#S3.SS1)

在 $\{y_q=X_q\pm k\}$ 的两整个格层合并近放置，保持 $X$ 和 $z$ 不动。对于 $B_{4+6}$，两侧恰给
$$
 \frac{R}{A_R^2}\sum_{s\perp q,X,z}
 [g((X+s+kq)/R)-g((X+s-kq)/R)]\,f(z/R)L_Q(k,s;z-X),                \tag{3}
$$
其中 $X$ 限在物理上半空间。$B_6$ 把 $L_Q$ 换为 $-L_6$。固定 $s,k$ 的窗格差乘 $R$ 为 $2k\,\partial_q g(X/R)+O_{s,k}(R^{-1})$，物理切口在这一固定格距偏移上始终落在窗外。由 IIC 的一致远点极限和磁窗平滑，原读数为 $2k\lambda_Q(k,s)\mathcal C_R+o_{s,k}(1)$，因为
$\mathcal C_R=A_R^{-2}\sum_{X,z}\partial_qg(X/R)f(z/R)G(X-z)+O(R^{-2})$。
整个平面的求和也成立。[格层红外界 (4)](flat-displacement-order.md) 将 $D_k$ 写作两个相邻层差并给 $\sum_sD_k(s)\le C$。磁窗格差由 $Ck/R$ 乘平移的固定紧支包络上盖，包络和下窗与 $G(X-z)$ 的总配对除以 $A_R^2$ 一致有界于所有 $s$（任一平移的边长 $O(R)$ 盒的二点总和依轴向单调性至多为 $C\chi_R$）。因此 $|s|>L$ 的误差至多 $Ck\sum_{|s|>L}D_k(s)$，固定 $k$ 时趋零。这证明 (1)，并得每对整层的近放置公式
$$
 N_{4+6,R}(k)=2k\,\mathcal C_R\sum_{s\perp q}\lambda_Q(k,s)+o_k(1),
 \qquad
 N_{6,R}(k)=-2k\,\mathcal C_R\sum_{s\perp q}\lambda_6(k,s)+o_k(1).    \tag{4}
$$

## 层系数之和

记 $\ell(P)=\lim_{|v|\to\infty}\langle P\sigma_v\rangle/G(v)$，
$F_k(s)=\ell(\sigma_{-q}\sigma_0\sigma_{s-kq})$，$g_1=G(q)$。这个线性泛函对局部奇多项式有平移与反射不变性，前者用 $G(v-a)/G(v)\to1$，后者用 $G$ 的原格对称及极限无关方向。将 $dZ$ 的四项展开，成对反射并将含 $+q$ 的一项平移 $-q$，恰得
$$
 \lambda_M(k,s)=F_k(s)-F_{k+1}(s)\ge0.                                \tag{5}
$$
四点 GKS 给 $F_k\ge g_1$，Lebowitz 的两种跨配对给
$F_k-g_1\le G(s-kq)+G(s-(k-1)q)$，故 $F_k\downarrow g_1$。此外四点随机流分拆给
$$
 \operatorname{Cov}(\sigma_a\sigma_b,\sigma_u\sigma_v)
 \ge |G(u-a)G(v-b)-G(u-b)G(v-a)|.
$$
具体地，在四源加无源的双流中，四根全连的配置在三种配对权里贡献相同，其余配置按两两连通分类。左侧含两个交叉类的权之和，右侧为其权之差的绝对值。重根由 $\sigma_i^2=1$ 或开关的带标签形式同样成立。取 $a=-q,b=0,u=s-kq$，除以 $G(v)$ 令 $|v|\to\infty$，由 $q$ 方向单调性得
$$
 F_k(s)-g_1\ge G(s-(k-1)q)-G(s-kq)\ge0.
$$
对 (5) 的非负差重排，得到
$$
 \sum_{k\ge1}k\lambda_M(k,s)=\sum_{k\ge1}(F_k(s)-g_1)\ge G(s).
 \quad
 A_i(K):=\sum_{1\le k\le K,\ s\perp q} k\lambda_i(k,s),
 \qquad A_Q(K),A_6(K)\longrightarrow+\infty .                        \tag{6}
$$
最后一步用 $\sum_{|s|_\infty\le L,\ s\perp q}G(s)\ge\chi_L/(2L+1)\gtrsim L^{1/3}$ 及 (2)。因此在非零接触的同一尺度列，可以对角取 $K_R\uparrow\infty,\ K_R=o(R)$，使厚层上完整的两个近放置之和分别为 $+2A_Q(K_R)\mathcal C_R+o(1)$ 和 $-2A_6(K_R)\mathcal C_R+o(1)$，误差均为绝对小量。可取逐级阈值 $R_j\ge j^2$，使 $R\ge R_j$ 时 (4) 两式自 $1$ 至 $j$ 的误差和各小于 $1/j$，在 $R_j\le R<R_{j+1}$ 取 $K_R=j$。这里尚无预先规定的幂律厚度。

系数的增长还有直接的两侧尺度界。对任意 $1\le L\le K$，在 $k$ 重计数的三角形中只保留下层 $1\le j\le L$，得到
$$
 \sum_{k\le K}k\lambda_M(k,s)\ge\sum_{j\le L}\sum_{j\le k\le K}\lambda_M(k,s)
 =\sum_{j\le L}[F_j(s)-F_{K+1}(s)]
 \ge G(s)-G(s-Lq)-L[F_{K+1}(s)-g_1].
$$
取 $L=\lfloor\sqrt K\rfloor,\ J=\lfloor\delta\sqrt K\rfloor$。对 $|s|_\infty\le J$，用 $F_{K+1}-g_1\le G(s-(K+1)q)+G(s-Kq)$，再用[滑动红外界 (3)](flat-flux-exhaustion.md)的 $G(hq)\le C\chi_J/(J^2 h)$（$h$ 至少是 $J$ 的固定大倍数）。盘内求和至多扣去 $C\chi_J(1/L+L/K)$。而 $T_J\ge\chi_J/(2J+1)$，取固定 $\delta>0$ 充分小即可吸收损失的一半。因此对所有充分大的整数 $K$，
$$
 A_Q(K),\,A_6(K)\ \ge c_\beta T_{\lfloor\delta\sqrt K\rfloor}\ \gtrsim K^{1/6}.  \tag{6a}
$$

若同时使用[固定近根避让率 $\epsilon(m)\to0$](fixed-root-cancellation.md)，则两者也都是 $o(\chi_K)$。由非负差公式
$\sum_{k\le K}k\lambda_M(k,s)\le\sum_{k\le K}(F_k(s)-g_1)$；开关将每个被加项上盖为
$\epsilon(\operatorname{dist}_\infty(s-kq,\{-q,0\}))[G(s-kq)+G(s-(k-1)q)]$，近距取 $\epsilon=1$。在 $|s|_\infty\le MK$，对含 $m$ 邻域的项以 $C\chi_{m+2}$ 上盖，余下花 $C_M\epsilon(m)\chi_K$，用到固定倍率盒比较。外区 $l=|s|_\infty>MK$，$M\ge4$，用 $0\le\lambda_M\le D_k(s)\le C k\chi_l/l^5\le C k\chi_K/(K^2 l^3)$。第一条二阶差来自 $q$ 反射偶性，逐层累加横向二阶差；第二条用滑动红外界的盒比较 $\chi_l/l^2\le C\chi_K/K^2$。[二维横差的格上证明](fixed-shift-spectrum.md) · [各阶格差 (4)](translation-current-estimate.md) 因 $\sum_{k\le K}k^2=O(K^3)$，二维外尾总计 $O(\chi_K/M)$。先送 $K$，再送 $m,M$ 即得
$$
             A_Q(K),\, A_6(K)=o(\chi_K).                              \tag{6b}
$$
(6a)–(6b) 是层系数的结论；把有限 $R$ 近放置以绝对 $o(1)$ 换为这些系数时，仍使用上文的对角厚度。

## 同一批格层上的六点连通项与四次分裂

在接上磁端的放置中，还能分别计算四次的两部分。在 $u=s-kq$，写 $L_B(u)=\kappa(d,(\sigma_i)_{i\in B},\sigma_u)$，$L_\varnothing(u)=D_k(s)$，$\ell_J^\kappa=\lim_{|v|\to\infty}\kappa((\sigma_i)_{i\in J},\sigma_v)/G(v)$，$\ell_{\{i\}}^\kappa=1$。十个带原权 $b_P$ 的三槽组取遍 $P\subset I=\{0,\pm e_2,\pm n\}$、$|P|=3$。定义
$$
 T_4(k,s)=-\sum_{|P|=3}b_P
       \sum_{\substack{B\subset P\\ |B|=0,2}}L_B(s-kq)\ell_{P\setminus B}^\kappa,
 \qquad H_4(K)=\sum_{k\le K,\ s\perp q}kT_4(k,s).
$$
内和恰枚举反射奇腿与上端同块、其余槽与下端同块的 $(3+1)(1+1)$ 分裂。前置负号来自下、上两层的窗差方向，与 (3) 相同。[三槽系数及逐放置比较 (1a)–(1b)](mesoscopic-bulk-coefficient.md)给
$cD_k(s)\le T_4(k,s)\le C D_k(s)$ 对所有 $k\ge1,s$ 成立。具体地，$-\sum b_P\ell_P^\kappa>0$，对每个两槽 $B$ 有 $\sum_{i\notin B}b_{B\cup\{i\}}>0$，且 $-L_B(u)\asymp D_k(s)$；这些事实没有要求近端 $u$ 趋于无穷。远端始终取 IIC 系数。

对同一个缓慢增厚的 $K_R$，近放置的四次分裂 $S_{4,R}^{\rm near}$ 和带原系数的六点全连通 $C_{6,R}^{\rm near}$ 分别为
$$
 \begin{split}
 S_{4,R}^{\rm near}
      &=2 H_4(K_R)\,\mathcal C_R+o(1),\\
 C_{6,R}^{\rm near}
      &=-2\,[H_4(K_R)-A_Q(K_R)-A_6(K_R)]\,\mathcal C_R+o(1).
 \end{split}                                                         \tag{6c}
$$
在有限 $k,s$，第一式直接在 (3) 中换成各分裂的两条腿，并对远端普通腿用 $\ell^\kappa$。由 $|L_B|\le C D_k(s)$ 和 $\sum_s D_k(s)<\infty$ 得固定 $k$ 的整层结论；把这有限种读数一并列入对角选择。第二式是完整四次减去分裂的精确恒等式，使用 (4) 的完整四次系数。场导数恒等式保证这个差恰为同一放置的六点累积量。[端点放置及全连通的场导数 (6)](reflected-ursell-response.md)

这里有所有整数 $K$ 的量级
$$
     H_4(K)\asymp\sum_{k\le K,\,s\perp q}kD_k(s)\asymp\chi_K.         \tag{6d}
$$
取 $J=\lfloor\eta K\rfloor$，$\eta>0$ 固定且充分小。为得下界，在 $|s|_\infty\le J$ 的三角和中只取 $1\le j\le J$：
$$
 \sum_{k\le K}kD_k(s)\ge\sum_{j\le J}\sum_{k=j}^K D_k(s)
   =\sum_{j\le J}\big[G(s+(j-1)q)+G(s+jq)\big]
       -J[G(s+Kq)+G(s+(K+1)q)] .
$$
正项在盘内的和至少为 $c\chi_J$（两个端层各少至多一个重复，亦可取 $J+1$ 层）。负项由滑动红外界上盖为 $C(J/K)\chi_J$。吸收后用固定倍率盒比较 $\chi_J\gtrsim_\eta\chi_K$。上界在 $|s|\le4K$ 用同一望远镜保留全部正项，上盖 $C\chi_{4K}$。其外用 (6b) 证明中的 $D_k(s)\le Ck\chi_K/(K^2|s|^3)$ 对整个二维外区求和，花 $C\chi_K$。这两个量级界都不依赖近根避让率。

因此在采用 (6b) 的近根输入时，(6c) 的两笔分别为正、负的 $\Theta(\chi_{K_R})$，相对误差趋零；它们加起来仍至少有 $cK_R^{1/6}$ 的绝对幅度。六次各块也可用同一求和。对 $|I|=5$ 将 $T_4$ 内的和换成 $b_I\sum_{B\subset I,\;|B|=0,2,4} L_B(s-kq)\ell^\kappa_{I\setminus B}$（这里取正系数的幅度）。按 $|B|=0,2,4$ 恰分成轴差单独的 $(5|1)$、$(3|3)$ 与普通单槽的 $(5|1)$。每一类都与 $D_k(s)$ 在固定正常数因子内可比，由[单磁腿与奇分量比较 (1)、(5)](reflected-ursell-response.md)。三类配过层后的分裂均带负号，各为 $-\Theta(\chi_{K_R})$；八点全连通补回三者的合计，完整六次剩下 $-2A_6(K_R)\mathcal C_R+o(1)$。上述阶数均指非零接触尺度上的近放置。

## 另一放置和全半空间

对 $k\le K_R$，$z_q<X_q$，故每格的远放置对 $B_{4+6}$ 非正，对 $B_6$ 非负，其权为两窗的和。记 $F_R(K_R)\ge0$ 为这批格层中原 $B_{4+6}$ 远放置的绝对值，$E_R(K_R)$ 为 $|X_q-y_q|>K_R$ 的完整读数，$\mathfrak B_\Pi$ 为 $X_q=y_q$ 的原中心层。整个原上半空间的和精确到
$$
 \mathfrak B_R^{+}=\mathfrak B_\Pi+2A_Q(K_R)\mathcal C_R-F_R(K_R)+E_R(K_R)+o(1).      \tag{7}
$$
在最近一对完整平行层还有 $F_R(1)\le C(-\mathfrak B_\Pi)+O(R^{-1})$。在接 $z$ 的实际删图中，$s$ 总在固定面；若 $s\pm q$ 没被删掉，连接它与 $s$ 的一条原键仍在。GKS 给 $G_H(0,s\pm q)\le t^{-1}G_H(0,s)$（删掉时左边取零）。用 (2) 的逐放置比较及[中心层逐点比较 (3)](source-layer-cancellation.md)将远核上盖为中心层核的常数倍。窗和换回 $2g((X+s)/R)$ 的误差是 $O(R^{-2})$ 乘平移原窗的固定光滑包络；其 $D_X(z)G(s)$ 总读数为 $O(T_R)$（原[源层估计](source-plane-split.md)同样适用于这个包络），而格上红外界给 $T_R=O(R)$。这给出所述误差。

## 同一薄层内另一种磁端放置也发散

记 $M_{\Pi,R}$ 为中央层 $M_X=\langle d_X\sigma_X\sigma_y\sigma_z\rangle$ 的原权和。$F_{M,R}(K)$ 为 $1\le|X_q-y_q|\le K$ 内，$z$ 接奇腿时的 $M_X$ 之和。它非负。$y$ 接奇腿的 $M_X$ 之和则由 (3) 将 $L_Q$ 换为 $-L_M$ 给出。取上文同一对角厚度时，让 (4) 对 $i=M$ 的误差也趋于零。

首先，连同中央层在内，对**完整的** $M_X$ 有一个逐磁端、逐横坐标的符号。固定 $p\perp q$，$p_n>c_R$，$a=p+(y_q-K-1)q$，$b'=a+q$，$\theta$ 是过 $y$ 的 $q$ 格点镜。$d_X\sigma_X$ 是相邻两根轴键能的差。故
$$
 \sum_{\substack{X_\perp=p\\ |X_q-y_q|\le K}} M_X
 =\langle(\sigma_a\sigma_{b'}-\sigma_{\theta a}\sigma_{\theta b'})
                    \sigma_y\sigma_z\rangle\ \ge 0.                    \tag{8}
$$
$K\ge1$ 时 $a,b',z$ 都在负半侧，$y$ 为固定面自旋。左键减右键是 $2(D_aS_{b'}+S_aD_{b'})$。镜像对称只留下 $\sigma_z$ 的 $D_z$ 分量。条件于活跃的奇、偶站，非零项是奇二点乘以偶二点，两个条件模型的边权均铁磁，故 (8) 定号。物理切口不依赖 $X_q$，每根纵线仍完整。对 $p$ 可先限制在有限框，再取极限，固定 $K,R$ 的绝对可和性来自各层的 $D\,G$ 上盖。乘回原磁窗即得
$$
       F_{M,R}(K_R)+M_{\Pi,R}\ge2A_M(K_R)\mathcal C_R-o(1).          \tag{9}
$$

还须排除 (9) 中的增长全部落在已知中央层。固定 $X,z,U$，以 $X$ 为原点，写 $G_H(s)=G_H(0,s)$。对固定面中任何 $s$，高温奇子图从 $s$ 抽去第一根占据键，所得子图对相邻站和 $0$ 带源。同一键给出的映射是单射，边权花 $t=\tanh\beta_c$。对可选首键求和，$s=0$ 则直接用 $G_H(0)=1$，得
$$
 G_H(s)\le {\bf1}_{s=0}
       +t\sum_{i\in I'}G_H(s+i)+t\sum_{\pm}G_H(s\pm q),
 \qquad I'=\{\pm e_2,\pm n\}.                                        \tag{10}
$$
缺站给零。将 (10) 乘 $D_X(z)g((X+s)/R)f(z/R)$，在中央层 $s$ 上求和，再对实际 $U$ 平均。四个横移位成对，换回四倍原窗的误差由 $O(R^{-2})$ 乘固定光滑包络控制。两份 $G_H(s\pm q)$ 由删图的 $q$ 镜对称恰相等，故它们的窗也可成对换成 $g((X+s\pm q)/R)$，从而得到厚一格的两个**实际**远放置。在上面两步中误差的原权至多 $C T_R/R^2=O(R^{-1})$，因为中央二点受 $G(s)$ 上盖，邻层二点受 $G(s\pm q)\le G(s)$ 上盖。[中央层的包络与远尾](source-plane-split.md) 常数项在原窗上恰为 $2\mathcal C_R$。所以
$$
 (1-4t)M_{\Pi,R}\le2\mathcal C_R+tF_{M,R}(1)+O(R^{-1}).
                                                                        \tag{11}
$$
[原临界区间](full-source-star.md)给 $t<0.226$，故左系数严格正。又 $F_{M,R}(K_R)\ge F_{M,R}(1)$，$\mathcal C_R=O(1)$。联立 (9)–(11) 与逐放置比较 (2)，可得
$$
 F_R(K_R)\ge c_\beta A_M(K_R)\mathcal C_R-O(1),\qquad
 F_{6,R}(K_R)\ge c'_\beta A_M(K_R)\mathcal C_R-O(1),                 \tag{12}
$$
其中 $F_R$ 是 (7) 以负号计入原四、六次合计的远放置幅度，$F_{6,R}$ 是以正号计入六次的同一批远放置。在 (6a) 的下界中也可取 $i=M$。于是沿 $\mathcal C_R\ge c_0$ 的尺度，**同一批非中央的完整格层**里，两个原磁端放置经层间有符号配对后均至少为 $cK_R^{1/6}$ 量级，且符号相反。对 $B_4$ 分别用 $B_4=(B_4+B_6)-B_6$ 得同样的相反符号与下界。此处 $K_R$ 可缓慢增长，(12) 不声称关于 $R$ 本身的幂律。

这一下界还允许同时去掉上端的一个增长中的纵向圆柱。令 $J_R=\lfloor K_R^\alpha\rfloor$，其中 $0<\alpha<1/12$，$s=(y-X)_\perp$。在 $|s|_\infty\le J_R$ 内，两种放置分别经过左右配对后的幅度至多为
$$
                   C(1+J_R)^2\log(2+K_R)=o(K_R^{1/6}).              \tag{13}
$$
事实上，对近放置由 (2)–(3)，两窗的格差给 $C k/R$，剩余平移包络与 $G(z-X)$ 的磁配对一致有界，所以每个 $(s,k)$ 至多花 $CkD_k(s)$。对 $k$ 作带权望远镜，$\sum_{k\le K}k D_k(s)\le 2\sum_{j=0}^{K}G(s+jq)\le C\log(2+K)$，最后用格上红外与轴向单调性。对远放置，每个 $(s,k)$ 的两个读数都由 $C G(s\pm kq)$ 乘平移上窗与 $D_X(z)$ 的 Ward 配对上盖。整个柱中 $k+|s|_1=o(R)$，故平移窗与下端保持固定缓冲，配对一致为 $O(1)$。对 $k$ 再求同一调和和。两式乘柱的横截面站数即得 (13)，六次和十组四次的原系数合计也服从这两种完整矩的上盖。在 $\mathcal C_R\ge c_0$ 上，(6a)、(12) 中的正、负发散幅度因此同时保留在这个圆柱之外。另因 $F_R(K)$ 对 $K$ 单调至两窗的固定纵向缓冲，只要 $K(R)\to\infty$ 且 $K(R)=o(R)$，便有 $F_R(K(R))\to\infty$ 于同一非零接触尺度。此断言对每个固定 $j$ 先由 (8)–(11) 和 (4) 得 $\liminf_R F_R(K(R))\ge c_\beta c_0 A_M(j)-C$，再送 $j\to\infty$；它没有给任意此种厚度上的统一增长率。

[三个格层中的偶磁腿](three-layer-response.md)式 (1)–(3) 表明，在远放置中将每个锚点的偶磁腿限制在它自己的三个格层，所得幅度在上述整个薄层上一致为 $O(1)$。近放置中 $z$ 的 $q$ 坐标离这些锚点至少为固定正数乘 $R$，其三层读数恒为零。因此 (12) 中远放置的发散也保留在恢复三层外耦合所得的差中。即便判明正、负两笔均发散，式 (7) 的绝对匹配仍缺少
$$
 F_R(K_R)-E_R(K_R)-\mathfrak B_\Pi
                 =2A_Q(K_R)\mathcal C_R+o(1).
$$
左边包含同一上半空间的层外读数。只知道两端放置同阶下界，无法确定这一差的阶一部分。

## 把两个放置合回同一批实际锚点

进一步沿[穿源层 (4)–(6)](source-layer-cancellation.md)的非零接触记录尺度，$T_R\asymp\chi_R/R$。对任一固定 $k\ge1$，$z$ 接奇腿的**完整**四次、六次在两层的幅度均为 $o(T_R)$。证明须保留均匀的横向远尾。令 $y'=X+s\mp kq$ 为 $y=X+s\pm kq$ 关于 $X$ 的镜像，则比较 (2) 中远放置的非负矩恰为
$$
 D_X(z)\mathbb E_{w_{X,z}}G_H(X,y)=
 \tfrac12\langle d_X\sigma_X(\sigma_y+\sigma_{y'})\sigma_z\rangle.
$$
在 $\eta R\le |s|_\infty\le M R$，选横向单位向量 $i$ 使 $s\cdot i=|s|_\infty$。沿 $i-q$，两枚上端 $y,y'$ 对 $X$ 的深度均至少 $\eta R-k$；下端 $z$ 仍在同侧，因为两窗的 $q$ 间隔大于横向坐标差并留固定宏观缓冲。对两项分别使用穿源层 (4) 的键能混合二阶差与反射 Schwarz，得到 $C_{\eta,M}\sqrt{\epsilon(c_\eta R)}(\chi_R/R^3)^2/R$ 的每锚上界。内盘与外区用 $D_X(z)G(s\pm kq)\le D_X(z)G(s)$，将上窗再平移 $\pm kq$ 仍留原缓冲。因此沿同一记录尺度，除以 $T_R$ 后内盘花 $O(\eta^{d-1})$，$d>1$ 为记录指数，外区花 $O(1/M)$。先取 $R\to\infty$，再去截断即证。

与此相对，该放置原四次的分裂为负，幅度在每对层是 $\Theta(T_R)$（允许 $O(1)$ 个近位移的有界误差）。原六次的三种分裂分别为正，同样与 $T_R$ 同阶。逐项上盖均是 $C D_X(z)G(s\pm kq)$。在 $|s|_\infty\ge L_0$ 时，远放置的四次分裂的负值及三种六次分裂各有同型下盖，沿用 (6c) 之前的严格普通腿系数及固定面奇腿比较。这些比较只需要普通腿足够长。取 $bR/2\le |s|_\infty\le bR$、$b>0$ 充分小，格移上窗与 $D_X(z)$ 的原配对一致有正下界，物理切口自动满足。MMS 的轴向下界和所选尺度的 $G((R-2)q)\gtrsim \chi_R/R^3$ 给 $G(s\pm kq)\gtrsim\chi_R/R^3$，因为 $|s\pm kq|_1\le2bR+k<R-2$。环内有 $\asymp R^2$ 个 $s$，故下界为 $c\chi_R/R\asymp T_R$。这两个常数可取与固定 $k$ 无关，允许起始 $R$ 依赖 $k$。

将固定 $k$ 的上述界同纳入同一个对角选择，可进一步令 $K_R\le\log(2+R)$ 且远放置前 $K_R$ 对层的完整矩之和为 $o(T_R)$，例如到第 $j$ 档使各前 $j$ 对层的误差都小于 $T_R/j^2$。由 (6c)–(6d) 近放置的各项至多 $O(\chi_{K_R})=O((\log R)^2)=o(T_R)$。于是保留两个外端放置、整层原权和全部横坐标后，在 $1\le|X_q-y_q|\le K_R$ 有
$$
 -S_{4,R}\asymp C_{6,R}\asymp K_R T_R,\qquad
  B_{4,R}=S_{4,R}+C_{6,R}=o(T_R),\qquad
  B_{6,R}=S_{6,R}+C_{8,R}=o(T_R).                                    \tag{14}
$$
这里 $S_{6,R}$ 的三类分裂各自为正的 $\Theta(K_R T_R)$，$C_{8,R}$ 为负且与其总和抵消到上述精度。式 (14) 给两端都回到原位置后的抵消精度，采用近根避让输入；式 (12)–(13) 同时给同批格层内两个放置在绝对单位的发散下界。尚不能把 (14) 的 $o(T_R)$ 换为绝对 $o(1)$。

Ising cache 在另一立方剪切上，已将四源的两个交叉配对分解为真实并合概率，并对一条有界改源路径抽出了带符号通量。此处估的是指定四、六次得分的原两窗，在整个横截面配对上磁端两侧的格层，因而 (6c)、(12)、(14) 仍要保留六点、八点以及各自的原分裂系数。[四源剪切](https://github.com/TheorySwampland/ising-model-cache/blob/eb7fe6055152af4ab16f0c7c010594cf629c5ada/research/critical-3d-ising-stress-renormalization/work/paired-current-shear.md) · [局部改源路径](https://github.com/TheorySwampland/ising-model-cache/blob/eb7fe6055152af4ab16f0c7c010594cf629c5ada/research/critical-3d-ising-stress-renormalization/work/marked-current-bridge.md)
