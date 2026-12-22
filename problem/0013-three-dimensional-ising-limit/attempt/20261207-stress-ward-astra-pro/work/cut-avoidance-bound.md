# 原横向通量的整线避让界与单侧薄层

取原来的两枚正磁窗，$q=e_1,\ n=e_3$，切口在相邻格层间 $c_R=R/4$。写 $\delta_R=\chi_R/R^2$，$\epsilon(L)$ 为[相邻根双电流避让上界](fixed-root-cancellation.md)。将物理上半空间内全部四、六次原体项按原系数相加，平面读数为 $\mathcal D_R=\mathcal C_R-rN_1$。这里 $N_1$ 是原一格面元的整面通量。存在只依固定磁窗和模型的常数 $c,C>0$，沿所有合法格距有
$$
 |N_1|\le C\,\frac{\chi_R}{R}\epsilon(\lfloor cR\rfloor),
 \qquad |\mathcal D_R|\le C\big[1+(\chi_R/R)\epsilon(\lfloor cR\rfloor)\big].       \tag{1}
$$
故采用 $\epsilon(L)\to0$ 后，整个原平面检验的余项为 $o(\chi_R/R)$，其中 $\chi_R/R\gtrsim R^{1/3}$。若它在 $\mathcal C_R\ge c_0>0$ 的尺度上达到 Ward 匹配，必有 $\epsilon(\lfloor cR\rfloor)\ge c'R/\chi_R$。式 (1) 给上界和必要条件，仍未计算 $N_1$ 的阶一带符号幅度。

## 通量的固定面一步比较

设 $X=jq+p,\ p\perp q$，$d_X=\sigma_{X-q}-\sigma_{X+q}$，对 $i=e_2,n$ 记
$$
 T_i(X)=d_X\sigma_{X+i},\quad E_X=\sigma_X\sigma_{X+q},\qquad
 M_X(y,z)=\langle d_X\sigma_X\sigma_y\sigma_z\rangle
          =\operatorname{Cov}(E_{X-q}-E_X,\sigma_y\sigma_z).
$$
两相关中的真空奇插入均为零。取过 $X$ 的 $q$ 格点镜，把两磁端放在代表半侧（反射固定面上的点不动）。$d_X$ 的奇臂可接任一非固定面磁端；条件于该臂的奇电流分量，另一枚普通磁端 $w$ 的偶腿在删去这份分量及其镜像的实际铁磁图 $H$ 中测量。对 $M_X$ 它从 $X$ 出发，对 $T_i$ 从 $X+i$ 出发；奇臂的正权完全相同。这两站与连接它们的单键均在固定面，在每一份删图中都保留。由 GKS，
$$
  G_H(X,w)\ \ge G_H(X,X+i)G_H(X+i,w)\ \ge tG_H(X+i,w),
  \quad t=\tanh\beta_c.
$$
普通端作镜偶平均仍服从同一界。若 $y,z$ 同在负侧，每一放置非负，故实际 $|T_i|$ 的两端矩由 $t^{-1}M_X(y,z)$ 上盖；同在正侧则用 $-M_X$。若两端异侧，例如 $z_q<j<y_q$，令 $y'_q=2j-y_q,\ y'_\perp=y_\perp$。镜射上端仅反转接上端的那一项，另一项不变。于是两项绝对值之和至多 $t^{-1}M_X(y',z)$。相反次序交换两端即得。此处每锚的 $|T_i|$ 指矩阵元绝对值，强于先沿整线取有符号和。这个比较把以前对 $d_X\sigma_X$、四奇键的[完整射线界 (6)–(7)](source-dipole-coefficient.md)传到真实横向通量 $T_i$，没有改变 $i$ 的位置、原系数或磁归一化。

取 $d>0$ 足够小，使每个 $|p_n-c_R|\le 2dR$ 的截面都与两窗在法向相隔 $\kappa R$，$\kappa>0$。允许两个测试 $f',g'$ 遍历原窗的这些小平移和固定阶差商（统一缩小平移使缓冲仍正），取固定光滑紧支包络。在此带内，以上比较给
$$
 \frac R{A_R^2}\sum_{y,z}|g'(y/R) f'(z/R)|
      \sum_{j\in\mathbb Z}
      |\langle T_i(jq+p)\sigma_y\sigma_z\rangle|
 \ \le C \delta_R \epsilon(\lfloor cR\rfloor)(1+|p_2|/R)^{-2}.       \tag{2}
$$
为证，对每对同侧端点，将 $M_X$ 沿完整外射线望远镜到第一根轴向键能与两端乘积的协方差。远端协方差趋零，且该半线各项同号。异侧区间先固定 $j,z$ 作 $y\mapsto y'$；所有新端点仍落在法向相同、有界倍数的切向窗内。将新上窗权以上述扩大窗的一致常数上盖后，对每一新端点对将 $j\ge\max(y'_q,z_q)$ 的非负项补全，就又只有一个起始键的协方差。另一种异侧次序同理。至多固定数目半线，磁端总数 $O(R^6)$。各起始键到两端的法向距离均至少 $\kappa R-O(1)$，第二坐标距离在 $|p_2|\gg R$ 时还至少 $|p_2|-C R$。switching 给近根避让率 $\epsilon(\lfloor cR\rfloor)$ 乘两组交叉二点积；每条腿的 MMS 与滑动红外上界均为 $C(\chi_R/R^3)(1+|p_2|/R)^{-1}$。[完整纵线的第三种放置 (6)](signed-slab-response.md) 计入 $A_R^2=R^3\chi_R$ 及 $R$ 得 (2)。原 $N_1$ 为 $R\sum_{X_n=c_R-1/2}\langle T_n(X)F_fF_g\rangle$ 的固定常数倍；沿 $p_2$ 积掉 (2) 即证 (1)。局部绝对可和尾也使上述求和兼容[矩形自由耗尽](flat-flux-exhaustion.md)。

## 在实际单侧格层内合回所有放置

分别取完整含中心四次族、纯横邻四次族、完整六次族。令 $B_R(p)$ 为一族在 $X_\perp=p$ 的整条纵线上按原 $R$ 单位的读数（用 $R/2$ 时整体同除二）。[单点条件代数 (5)](fixed-root-cancellation.md)在缓冲区无穿源项。轴键格差沿完整纵线为零，另两项沿该线等于
$$
 \ell R\sum_{i=e_2,n}\sum_j
 \langle[T_i(jq+p)-T_i(jq+p-i)]F_fF_g\rangle
$$
其中 $\ell$ 为本族固定系数。将 $-i$ 移到两磁窗的乘积上，得一个大小 $O(R^{-1})$ 的测试差。另因绕中心切口的法向反射同时作 $X_q\mapsto 3R/2-X_q$ 会交换两窗且反转 $d_X$，整个族有 $B_R(p_2,2c_R-p_n)=-B_R(p_2,p_n)$。把这第二个平移也移至磁窗乘积，因 $2c_R$ 是整数，不需要改变格点锚。两次测试差的离散 Leibniz 展开中，每项合计多得 $C|p_n-c_R|/R^2$；作用在同一测试时使用二阶导数界。将 (2) 应用于这些统一包络，得
$$
 \sum_{\substack{c_R<p_n<c_R+b+1/2\\p_2\in\mathbb Z}} |B_R(p)|
 \ \le C\,\epsilon(\lfloor cR\rfloor)\,\delta_R\,\frac{(b+1)^2}{R},
          \qquad 1\le b\le dR.                                          \tag{3}
$$
这比[此前薄层 (1)](longitudinal-slab-cancellation.md)多出原模型的近根避让率。三种完整族可同时使用 (3)，每根完整纵线也允许任意有界权。例如写 $a_R=\max\{\epsilon(\lfloor cR\rfloor),R^{-1}\}$，取 $b_R=\lfloor R^{1/2}a_R^{-1/4}\rfloor$；此厚度是 $o(R)$，且 $b_R/\sqrt R\to\infty$，于是整个单侧薄层及其无限横截面上每个完整族为绝对 $o(1)$。这包括原四次的六点连通与所有 $(3+1)(1+1)$ 按原系数组合。式 (3) 单独不将两个分量各自压到此精度。

对于完整上半空间，对同一条件代数作纵线及横向求和，轴向差、另一切向差的边界消失，只留下原切口的 $T_n$ 面与上磁窗穿源的中心条件期望；远切面的极限及穿源恒等式见[原法向层求和](source-crossing-drift.md)与[完整线尾 (6)–(7)](longitudinal-slab-cancellation.md)。穿源项对各族皆为 $O(1)$，由[单点条件接触 (6)](fixed-root-cancellation.md)。于是各完整族在全半空间求完原符号后也各是 $O(1+(\chi_R/R)\epsilon(\lfloor cR\rfloor))$。将 (3) 的单侧层剔除到 $o(1)$ 后，层外半空间仍须与既定接触精确匹配，此处没有给出所需的带符号常数。

## 原上磁端两侧的格层与切口薄层的交集

还有一块区域不需要先完成纵线求和。对每对实际磁端 $y$（上）、$z$（下），取
$$
 \mathcal A_{K,b}(y)=\{\, |X_q-y_q|\le K,\quad
           c_R<X_n<c_R+b+1/2,\quad X_2\in\mathbb Z\,\}.
$$
取正整数 $K,b=o(R)$。每个原完整四次族及六次族均有
$$
 \frac{R}{A_R^2}\sum_{y,z}g(y/R)f(z/R)
    \sum_{X\in\mathcal A_{K,b}(y)}
       |\langle O_{\rm family}(X)\sigma_y\sigma_z\rangle|
 \ \le C(2K+1)b\,\delta_R\sqrt{\epsilon(\lfloor cR\rfloor)}.          \tag{4}
$$
绝对值置于每对磁端及每个锚上。若以 $S_4,C_6$ 表示同一区域上带原系数的全部 $(3+1)(1+1)$ 与六点全连通，在原正接触尺度 $R=N+2$ 上有
$$
 -S_4(\mathcal A_{K,b})\asymp(2K+1)b\,\delta_R,\qquad
 C_6(\mathcal A_{K,b})=-S_4(\mathcal A_{K,b})
     +O\big((2K+1)b\,\delta_R\sqrt{\epsilon(\lfloor cR\rfloor)}\big). \tag{5}
$$
此处包含 $X_q=y_q$ 的中央层。在这个交集中两磁端到所有锚的法向距离都至少为固定常数乘 $R$，故没有局部条件接触。

先证 (4)。逐锚条件代数将本族换为 $d_X(c_0\sigma_X+c_1 W_X)$，$W_X=\sum_{i\perp q,\ |i|=1}\sigma_{X+i}$。用上述固定面一步比较，同侧时以 $C M_X(y,z)$ 上盖绝对值；异侧时把 $y$ 改为 $y'$ 再用同一界。记改动后（或未改动）的上端为 $\widehat y$，它的法向坐标未动，且 $|\widehat y_q-X_q|\le K$。在 $|X_2|\le MR$ 的固定宏观条带，沿 $w=n-q$ 两端对锚的投影都至少为 $cR$：上端在法向有正缓冲，下端的纵向差超过其法向差并留固定余量。因此可将 $\widehat y,z$ 与 $X$ 用法向为 $w$ 的合法格点镜分开，两侧及中央都留 $c'R$ 的深度。使用[穿源层的混合能量差证明 (4)–(5)](source-layer-cancellation.md)，$M_X=\operatorname{Cov}(E_{X-q}-E_X,\sigma_{\widehat y}\sigma_z)$ 的两个 OS 因子各至多
$C\sqrt{\epsilon(cR)}\,(\chi_R/R^3)/R$ 与 $C\chi_R/R^3$。前者因为斜镜把 $q$ 步换成法向步，能量差和它反射副本的协方差含两个格差；后者由 Lebowitz 的两条跨镜线给出。只需两枚外端同时与锚被该镜分开，不要求 $\widehat y_q=X_q$。

外尾 $|X_2|>MR$ 取 $M$ 固定充分大，$\ell=|X_2|$；两磁端的第二坐标都有界于 $CR$，改动 $y_q$ 不影响此性质。改用垂直 $e_2$ 的格点镜，留 $c\ell$ 的深度。局域能量差与其镜像均沿 $q$；其反射平方是一个横向二阶差。用
$2\delta_q=\delta_{e_2+q}+\delta_{e_2-q}-(\tau_q+\tau_{-q})\delta_{e_2}$
及上述能量协方差 (5)，其绝对值至多
$C\epsilon(c\ell)(\chi_\ell/\ell^3)^2/\ell^2$。两源因子在此镜下的范数至多 $C\chi_\ell/\ell^3$。故内外统一有
$$
 |M_X(\widehat y,z)|\le C\sqrt{\epsilon(cR)}\,
                  \chi_\ell^2/\ell^7,\qquad \ell=\max(R,|X_2|).
$$
滑动红外 $\chi_\ell\le C(\ell/R)^2\chi_R$ 使右端沿 $X_2$ 总计至多 $C\sqrt{\epsilon(cR)}\chi_R^2/R^6$。计入 $O(R^6)$ 对窗端、$(2K+1)b$ 对纵向与法向格距以及原权，得到 (4)。

为证 (5)，写 $D_X(w)=\langle d_X\sigma_w\rangle$。接下端的远放置在每个锚的四次分裂为负，其幅度与 $D_X(z)G(y-X)$ 可比。普通腿与锚在法向隔开 $\gtrsim R$，满足[十个三槽的合并比较](mesoscopic-bulk-coefficient.md)及[原两放置的符号](paired-source-layer.md)所需的远腿条件。另一放置绝对值至多 $C|D_X(y)|G(z-X)$。在内外统一的 $\ell$ 上，固定阶格差和 $q$ 镜偶性给
$$
 |D_X(z)|\le C\chi_\ell/\ell^4,\quad
 |D_X(y)|\le C(K+1)\chi_\ell/\ell^5,\quad
 G(y-X)+G(z-X)\le C\chi_\ell/\ell^3 .
$$
第二条沿 $q$ 从 $X_q=y_q$ 累加横向二阶差，整个路径始终在法向宏观缓冲外。沿 $X_2$ 积分可知远放置至多 $C(2K+1)b\delta_R$，近放置绝对量再多出 $(K+1)/R$。

下界只取 $|X_2|\le .001R$、两个磁端的第二坐标都在中心小正窗，法向坐标也限制在各自中心的固定小正窗。此时 $G(y-X)\ge G(Nq)\gtrsim\chi_R/R^3$，因 $|y-X|_1<N$。固定 $k=X_q-y_q,\ |k|\le K$，对每一种 $m=y_q-z_q\in[.6R,2.2R]$ 的上、下磁端纵坐标至少有 $cR$ 的源权。$D_X(z)$ 在全段非负，纵坐标位移是 $m+k$，加完这段的二点格差即给两项近端减远端。近端 $\ell^1$ 距离小于 $N$、远端 $\ell^\infty$ 距离大于 $2N$，一致于 $b,K=o(R)$，故由 MMS 与所选尺度，其和至少 $2[G(Nq)-G(2Nq)]\gtrsim\chi_R/R^3$。[原窗位移计数](flat-flux-calibration.md) 再计入 $\asymp R^4$ 组磁端第二、三坐标和 $\asymp R$ 个 $X_2$，乘回 $R/A_R^2$ 后，对每个 $k,X_n$ 均留下 $c\delta_R$。近放置的总量是远放置的 $O((K+1)/R)$，故不能撤销这个负份额。这证明第一式；第二式用完整四次减分裂和 (4)。同理，[三个六次分裂的两种放置](paired-source-layer.md)在此区域的远放置各为正，幅度同阶，近放置各低一因子 $O((K+1)/R)$，八点全连通补回三个分裂的和到 (4) 的精度。

例如取 $h_R=\min\{(\epsilon(\lfloor cR\rfloor)+R^{-2})^{-1/4},R^{1/4}\}$，$K=b=\lceil\sqrt{h_R/\delta_R}\rceil$。$\delta_R=O(1)$ 且 $\delta_R\gtrsim R^{-2/3}$，故两个格厚均趋无穷、均为 $o(R)$。在原非零接触尺度，(5) 的六点与分裂读数各以相反符号达到 $\Theta(h_R)\to\infty$，同区的两个完整四次族及完整六次族各为绝对 $o(1)$。这给[配对源层 (7)、(14)](paired-source-layer.md)中一块仍处于原物理上半空间的实际子区域；在这个子区域剔去完整体项后的层外绝对匹配仍开放。

## 预定厚度的整个源随动薄层

将法向限制恢复到整个原物理上半空间，保留 $|X_q-y_q|\le K$、全部 $X_2$。沿[穿源层的记录尺度](source-layer-cancellation.md)，存在固定 $d_*>1$ 使 $\chi_k\le C(k/R)^{d_*}\chi_R$ 对 $1\le k\le R$ 成立，且 $T_R\asymp\chi_R/R$。现对**任何预先给定**的 $1\le K=K(R)=o(R)$ 都有
$$
 |B_{4,R}|+|B_{6,R}|=o((2K+1)T_R),\qquad
 -S_{4,R}\asymp C_{6,R}\asymp(2K+1)T_R .                            \tag{6}
$$
三个六次分裂各为正且同阶，八点连通项以相反符号给出同阶幅度。此处绝对值在两端放置与所有锚点求和后取。原[慢对角 (14)](paired-source-layer.md)对足够慢的厚度给更小的 $o(T_R)$；式 (6) 也适用于固定的 $K=\lfloor R^\alpha\rfloor,\ 0<\alpha<1$。

事实上，接上端的近放置成对合并两侧时，上窗给 $O(k/R)$ 格差。完整族以及各类分裂的近放置逐核皆由 $C D_k(s)G(z-X)$ 上盖。将格差的固定紧支包络平移后，其与下窗及 $G(z-X)$ 的配对在磁单位下统一有界，因为任意 $O(R)$ 大小的盒内二点总和至多 $C\chi_R$；当 $k\le K=o(R)$ 时，差商沿纵坐标移过的窗支撑也由同一个扩大窗支配。因此近放置的已带符号和至多 $C\sum_{k\le K,s} kD_k(s)\le C\chi_K$，最后用[带权层差 (6d)](paired-source-layer.md)。记录性质给 $\chi_K/[(2K+1)T_R]\le C(K/R)^{d_*-1}=o(1)$。

接下端的远放置按每个 $k$ 成对，读数有固定符号。将 $s=(y-X)_\perp$ 分为 $|s|_\infty<\eta R$, $\eta R\le |s|_\infty\le MR$, $|s|_\infty>MR$。在中环取 $i$ 为 $s$ 的最大有向横坐标，若 $K\le\eta R/4$，则 $\widehat y$ 和 $z$ 对 $X$ 的 $i-q$ 投影各有 $\gtrsim_\eta R$ 缓冲，恰如原[两键格差 (4)–(5)](source-layer-cancellation.md)。因而用 (4) 的同一逐端点混合差反射估计，每对层该区的原完整族远放置至多 $C_{\eta,M}\sqrt{\epsilon(c_\eta R)}\,T_R$，常数独立于 $k$。内外均用 $C D_X(z) G(s\pm kq)\le C D_X(z)G(s)$，移位后上窗仍有原横向与法向范围、固定正纵向缓冲。于是与原中央层同样，除以 $T_R$ 的内、外费用分别至多 $C\eta^{d_*-1}$ 和 $C/M$，一致于 $k\le K$。先送 $R$ 再送 $\eta\downarrow0,M\uparrow\infty$，得每层 $o(T_R)$，含中央层（其接触 $O(1)$）。对远放置的四次分裂与三类六次分裂，取固定小 $a>0$ 的环 $aR/2\le |s|_\infty\le aR$；由于 $K=o(R)$，普通腿 $\ell^1$ 距离仍小于 $R-2$，而 $z$ 的纵向差与磁窗的正配对下界同原 (14)，一致于 $k$。故每层分别承担有严格符号的 $\Theta(T_R)$，加回近放置及完整各族得 (6)。对于预定介观厚度，该整个区的绝对 Ward 误差仍缺少消除 $K T_R$ 尺度的进一步估计。

## 源旁奇腿在预定增长厚度的完整矩

对任意 $K\to\infty,\ K=o(R)$，接上磁端的两层配对还有
$$
 \left|N^{\rm near}_{4,R}(K)\right|+
 \left|N^{\rm near}_{6,R}(K)\right|=o(\chi_K).                       \tag{7}
$$
此处完整四次、六次仍按累积量 Wick 约定。它将[成对层 (6b)](paired-source-layer.md)对 IIC 系数的估计移到有限 $R$ 的原磁源，无需 IIC 的定量收敛率。证明使用 $\epsilon(m)\to0$。

取 $s=(y-X)_\perp$。由成对层 (2)–(3)，每个 $s,k$ 的有符号近放置的绝对值，至多是
$$
 \frac{Ck}{A_R^2}\sum_{X,z}\psi((X+s)/R)f(z/R)L_M(k,s;z-X),
$$
$\psi$ 为正紧支包络，$k$ 来自原上窗格差。先取 $|s|_\infty\le MK$，$M$ 固定，将 $y=X+s-kq$ 作求和变量。用固定扩大窗 $\widetilde g(y/R)$ 支配 $\psi((y+kq)/R)$，仍使 $y_q>z_q$。$X=y-s+kq$ 右侧的 $k\ge1$ 处两磁端都在负半侧，故 $L_M$ 作为一个正放置，至多为完整 $M_X(y,z)$。在每对固定端点、每条这样的纵线上，记 $E_j$ 为 $y-s+(j-1)q$ 到 $y-s+jq$ 的轴键能。所有 $k$ 项非负，望远镜给
$$
     \sum_{k\le K} kM_{y-s+kq}(y,z)
       \le\sum_{j=1}^{K}\sum_{k\ge j}M_{y-s+kq}(y,z)
       =\sum_{j=1}^{K}\operatorname{Cov}(E_j,\sigma_y\sigma_z).
$$
物理切口条件只约束 $p=y_\perp-s$，补齐纵线不改变它。每个右端键到 $z$ 的法向距离至少 $cR$，故 switching 将协方差上盖为
$C(\chi_R/R^3)\epsilon(\lfloor c\min(R,\max(|s|_\infty,j))\rfloor)[G(s-(j-1)q)+G(s-jq)]$，小距离用常数代 $\epsilon$。两窗总质量除以 $A_R^2$ 后抵消 $\chi_R/R^3$。在 $\max(|s|,j)\le m$ 的内区花 $C\chi_{m+2}$；其外至 $MK$ 花 $C_M\epsilon(\lfloor cm\rfloor)\chi_K$。在 $|s|>MK$ 将 $L_M$ 改用 $D_k(s)G(z-X)$ 的上盖；由成对层 (6b) 中带权二阶差的远尾，花 $C\chi_K/M$。除以 $\chi_K$ 后依次令 $R,m,M$ 趋于无穷，即得 (7)。

事实上该近放置的原分裂系数能按同一预定厚度算到 $o(\chi_K)$。在 $|s|\le MK$，普通远腿的支撑只有原星固定槽，与 $z$ 相距 $\gtrsim R$，可按单磁 IIC 将其一致换成相应固定系数乘二点，原窗差给 $k/R$，代价为 $o(1)\sum_{k,s} kD_k(s)=o(\chi_K)$。下一步把上窗的中心差商换成 $\partial_q g(X/R)$，误差至多 $C_M(K/R)\chi_K$。$|s|>MK$ 再用同一 $C\chi_K/M$ 尾。因而沿非零接触尺度，在[成对层 (6c)](paired-source-layer.md)的记号下，
$$
 S_{4,R}^{\rm near}=2H_4(K)\mathcal C_R+o(\chi_K),\qquad
 C_{6,R}^{\rm near}=-2H_4(K)\mathcal C_R+o(\chi_K).
$$
误差比慢对角式 (6c) 中的绝对 $o(1)$ 大，但这里 $K$ 可直接取指定幂 $R^\alpha$。六次的三类分裂按原五槽的对应系数同证。

另可控制固定小宏观厚度。存在只依磁窗的 $\tau_0>0$，在非零接触记录尺度，对每个固定 $0<\tau<\tau_0$，整个 $|X_q-y_q|\le \lfloor\tau R\rfloor$ 的原完整四、六次各为 $o_\tau(\chi_R)$。对近放置，用刚才的望远镜。取 $\tau_0$ 小到平移 $2\tau_0 R$ 后 $y_q>z_q$ 的缓冲仍在；在 $|s|\le MR$，$z$ 到起始键仍有物理切口保证的法向缓冲，费用为 $C\chi_{m+2}+C_M\epsilon(cm)\chi_R$，外尾为 $C\chi_R/M$。远放置由 $C D_X(z)G(s+kq)$ 上盖。令 $0<\eta\ll1$，若 $k,|s|\le 4\eta R$，对平移原窗后的每个位移，$D_X(z)$ 的 Ward 和一致有界；这整个近区花 $C\chi_{\lceil 4\eta R\rceil}\le C'\eta^{d_*}\chi_R$。若 $|s|>MR$，远区总费用为 $C\chi_R/M$。所余有界宏观环内，$k\ge\eta R$ 时将上端折到负侧，局部完整 $M_X$ 支配远放置。两外端离锚的 $q$ 深度至少 $c_\eta R$；沿 $q$ 在它们与锚之间作镜，$E_{X-q}-E_X$ 的反射平方是能量协方差的纵向二阶差，按[源层 (5)](source-layer-cancellation.md)至多 $C_\eta\epsilon(c_\eta R)(\chi_R/R^3)^2/R^2$。其余 $k<\eta R,\ |s|>4\eta R$ 用 (6) 的 $i-q$ 镜，深度仍 $\gtrsim_\eta R$。因此这两个部分经磁窗、$O_M(R^3)$ 个相对位移及 Ward 权求和后至多 $C_{\eta,M}\sqrt{\epsilon(c_\eta R)}\chi_R$。去掉截断即得结论。

Ising cache 的[时间带 Ward 构造](https://github.com/TheorySwampland/ising-model-cache/blob/ca2f7275ef70ec26ecabe165d1f4fdd54ca7c836/research/critical-3d-ising-stress-scale-path/work/slab-ward.md)在具有时间片磁迹的子列上选择无散度应变，使用两个法切张量分量。[原电流多磁源公式 (1)](https://github.com/TheorySwampland/ising-model-cache/blob/ca2f7275ef70ec26ecabe165d1f4fdd54ca7c836/research/critical-3d-ising-stress-renormalization/work/magnetic-source-current.md)描述一般偶磁阶的近根避让。本篇固定七点星的原系数、单位切口和两窗，用二磁端的避让率得到式 (1)、(4)，这两项参考结果都未计算这里所需的单位切面系数。
