# 随上磁端移动的完整纵线与穿源层的连通系数

取[原两窗和分裂记号](mesoscopic-bulk-coefficient.md)，用 $RA_R^{-2}g(y/R)f(z/R)$ 的 Ward 单位，$y$ 在上窗，$z$ 在下窗。每条线写为 $X=y+s+jq$，其中 $s\perp q$、$j\in\mathbb Z$。线随实际磁端移动，$j=0$ 也是原求和的一层。以下在非零接触尺度上取正经典二点分支，记 $a_R=\chi_R/R^3,\ \delta_R=Ra_R$，$G(\lfloor Rv\rfloor)/a_R\to K(v)=c_*/|v|$。可以固定 $\delta_R\to d_*>0$ 的子列。沿用[原点自旋的单源局部极限与固定面偶极](longitudinal-slab-cancellation.md)。

取增长充分慢的整数 $h=h_R$。横向位移 $s$ 在以 $\lfloor R/h^4\rfloor e_2$ 为中心、格边长 $2\lfloor\sqrt h/2\rfloor+1$ 的方块 $\Sigma_R$ 内，记 $M_R=|\Sigma_R|\asymp h$。取 $k_-=\lceil R/h^2\rceil,\ k_+=\lfloor R/h\rfloor$。这批线全在物理上半空间，离上端的最短格距趋于无穷，而两端和所有耦合都取原值。采用原仓相邻根回避率趋零时，下文还分别估计完整四、六次矩和各自的全连通项；单独分裂项的估计不需要这项输入。

1. 在整段 $k_-\le j\le k_+$，每条线把 $y+s+jq$ 与 $y+s-jq$ 配对。原四次的分裂、六次的三类分裂、六点和八点全连通项各自都是绝对 $o(1)$；可以对每对真实磁端、每条线、每个 $j$ 先作配对、取绝对值，再求和。两种磁腿放置均须保留。两份单侧的原四次总分裂及三种六次分裂，每一种的两侧都有相反符号和 $\Theta(M_Rh^2)$ 的幅度。六点和八点全连通在各自一侧补回相应分裂，完整四次与六次各自的逐锚绝对和为 $o(1)$。这个厚段含全部中间位移，两端半径之比趋于无穷。
2. 对 $k_-$ 和 $k_+$ 之间的**每一个**整数 $k$，含中心层的完整内段 $|j|\le k$ 与无限外段 $|j|>k$ 给出相反的显式分裂系数。如下文 (4)，同一绝对误差统一于这些截断。因而即使内段和外段的分裂各自随 $M_R$ 发散，将它们按原权合回整根线已经达到绝对 $o(1)$。

## 在固定磁端处使用两种放置

每个分裂的基本项为
$$
 H(y-X)L_B(z-X)+L_B(y-X)H(z-X),                                     \tag{1}
$$
其中 $H$ 为面上普通奇槽的单磁腿，$L_B(v)=\kappa(\sigma_{-q}-\sigma_q,(\sigma_i)_{i\in B},\sigma_v)$，$|B|=0,2,4$。置 $\lambda_H=\lim_{|v|\to\infty}H(v)/G(v)$，按两原窗定义
$$
 \ell_{B,R}=\frac{R}{2\mathcal C_R A_R^2}
    \sum_{x,z}g(x/R)f(z/R)L_B(z-x).
$$
空集给 $1+O(R^{-2})$，若接触取精确中心差则等于一。在每个使归一化 $L_B$ 有分布聚点的子列，此聚点为 $2\ell_B\partial_qK$，且 $\ell_{B,R}\to\ell_B$。后者由在两正窗上测试前者、对空集用格上分部求和得到。有限多种 $B$ 可以同时取子列。[整层磁偶极的唯一系数](odd-layer-amplitude.md)进一步给出 $\ell_{B,R}$ 在正分支上的唯一极限。随横截面增长时，以下公式保留有限格距的系数，并将其收敛误差计入同一慢增长选择。普通腿有极限 $a_R^{-1}H(\lfloor Rv\rfloor)\to\lambda_H K(v)$。

这里需要在移动的线上逐磁端用上述极限。只要 $v$ 有一个横向坐标 $|v\cdot e|\ge c>0$，$R L_B/a_R$ 的分布极限就在这样的紧集上局部一致。沿这个横向坐标把距离分成三份，在第一份作格镜反射，固定面多项式 $O_B=d_0 P_B$ 的反射范数至多 $C_c\sqrt{a_R}/R$；上界正是[双奇腿范数 (3)](longitudinal-slab-cancellation.md)，两镜保持同一个 $q$ 固定面。另一端的单磁反射范数至多 $C_c\sqrt{a_R}$。在中间 $m\ge c'R$ 层，沿 $e$ 的一步差花 $\|(1-T)T^m\|\le C_c/R$。垂直 $e$ 的一步格移 $S_i-1$ 可在**单磁端**一侧支付，因点自旋的联合谱有 $|P_i|\le C H_e$，$\|(S_i-1)T^m\|$ 在该循环子空间中也至多 $C_c/R$。[原磁谱的坐标轮换及式 (1)](cut-transfer-cone.md) 三个方向的归一化单步差均为 $O_c(1/R)$；格插值紧性给逐点一致收敛。普通腿的同一结论由二点梯度和普通磁比值给出。

先固定实数 $0<\sigma<.01$，取 $s/R\to S=\sigma e_2$。写 $Y=y/R,\ Z=z/R,\ V=Z-Y,\ t=j/R$。上端腿的第二切向坐标与零相隔 $\sigma$，下端腿的法向坐标有原窗缓冲；所有 $|t|\le P$ 的固定紧段因此都能用上段一致极限。对 (1) 乘回 Ward 权并将 $j$ 换成 $t$，带符号的连续线密度是
$$
 -2\delta_R\lambda_H\ell_{B,R}\,g(Y)f(Z)\,
 \frac{d}{dt}\big[K(-S-tq)K(V-S-tq)\big]\;dY\,dZ\,dt .            \tag{2}
$$
式 (2) 意指对紧段上的格 Riemann 和有 $o(1)$ 的绝对近似误差，包括先将点态误差取绝对值再作和。两个放置共同产生乘积的导数。若不同子列的偶极幅度不同，在 (2) 保留实际 $\ell_{B,R}$，由任意子列再取聚点即得原分支上的近似。上述收敛还统一于 $s/R$ 趋向同一固定 $S$ 的有界格点扰动。无穷段亦可耗尽：在 $|j|>PR$ 两条磁腿分别受 $C\delta_R/|j|$、$C\delta_R/|j|^2$ 上盖，恢复原窗后，一条线的绝对尾至多 $C\delta_R/P^2$。因此固定 $\sigma$ 时，按每对磁端先作整线求和再取绝对值，(1) 的总读数为 $o(1)$。

把 (2) 在 $t,-t$ 配对，保留每一对 $Y,Z$ 不变，右端即 $-2\delta_R\lambda_H\ell_{B,R}g f\cdot J'(t)$，其中
$$
 J(t)=\frac{c_*}{\sqrt{\sigma^2+t^2}}\big[K(V-S-tq)-K(V-S+tq)\big].
$$
$V$ 在分离紧集上。对 $0<a\le t\le b$ 且 $b$ 足够小，Taylor 展开给一致估计
$$
 \begin{split}
 |J'(t)|&\le C\sigma^2(\sigma^2+t^2)^{-3/2}+Ct,\qquad
 \int_a^b |J'(t)|dt\le C(\sigma^2/a^2+b^2),\\
 J(t)&=-2c_*\partial_q K(V)+O(\sigma+\sigma^2/a^2+b^2).
 \end{split}                                                        \tag{3}
$$
在第一式中，一次项是 $-2c_*\partial_q K(V-S)t/\sqrt{t^2+\sigma^2}$，其导数已取得 $\sigma^2$ 因子；三次余项求导至多 $Ct$。同时，(2) 在正、负两个单侧的未配对主项分别来自近端的 $q$ 偶极，积分幅度与 $\int_a^b t(t^2+\sigma^2)^{-3/2}dt$ 同阶。余下的远端差腿只花 $O(\log(b/a))$，$K(V-S-tq)>c$ 在原窗上一致。故在 $\sigma=h^{-4},a=h^{-2},b=h^{-1}$ 时，任何 $|\lambda_H\ell_{B,R}|\ge c$ 的基本项两侧各有严格相反的 $\Theta(h^2)$ 幅度。这两笔原读数没有乘额外的角向测试。

## 内段、外段与完整体项

以 $S_{H,B}^{\rm in}(k)$ 记在 $\Sigma_R$ 的全部线上、$|j|\le k$ 的 (1) 读数，$S_{H,B}^{\rm out}(k)$ 记其余纵坐标的读数。积分 (2) 给内段端点差 $-2\delta_R\lambda_H\ell_{B,R}J(k/R)$。又 $\int g(Y)f(Z)\partial_q K(Z-Y)dYdZ=\mathcal C_R+o(1)$，由原接触格差只作用在光滑上窗得到。选 $h_R$ 充分慢后，由 (3)
$$
 \begin{split}
 S_{H,B}^{\rm in}(k)&=+4M_R\delta_R c_*\lambda_H\ell_{B,R}\mathcal C_R+o(1),\\
 S_{H,B}^{\rm out}(k)&=-4M_R\delta_R c_*\lambda_H\ell_{B,R}\mathcal C_R+o(1),
 \qquad k_-\le k\le k_+. 
 \end{split}                                                         \tag{4}
$$
误差为整束线的绝对误差。同一个阶段选取适用于全部固定星槽的 $R$ 阈值，使 $M_R$ 乘紧段 Riemann 误差、磁接触近似误差和整线误差之和小于 $1/h$。固定 $h$ 时候选横坐标只有有限枚，都有 $s/R\to h^{-4}e_2$；也可规定 $R>h^{10}$。Riemann 和的一致绝对收敛使同一阈值适用于所有截断。分析余项乘过 $M_R$ 后至多 $C M_R(h^{-4}+h^{-2})=o(1)$。类似地，将 (3) 的变差界按磁端和 $s$ 累加，给出首段所述先逐端点、逐位移配对再取绝对值的 $o(1)$。在 $|j|>k$ 必须保留直至无穷的全部纵坐标。

在相同的线上，**完整**的四次与六次分别满足逐锚绝对和 $o(1)$，此步采用[相邻根避让及混合镜侧换端 (6)–(7)](source-dipole-coefficient.md)。具体地，固定 $h,s$ 后，照该证明取整个 $j\in\mathbb Z$。正半射线从 $j=0$ 或 $1$ 起；左侧在 $X_q\le z_q$ 开始同号射线；中间将上端反射成 $y'$、换用固定正包络后再补齐同号射线。各起始轴键到 $y$ 或 $y'$ 至少有 $|s_2|-1\ge\sigma R/2$ 的**横向**距离，至 $z$ 始终有原法向缓冲，中心层 $j=0$ 亦可直接包括在正向半线。故两个交叉配对给每线 $C_\sigma\delta_R\epsilon(\lfloor c_\sigma R\rfloor)=o_\sigma(1)$。原完整族为轴向键差与四奇键取向的固定线性组合，中心条件接触在这几条线上不出现。可将上述误差加到同一慢增长的阈值中。这样在内、外两段，真实六点（八点）全连通均为相应四次（六次）分裂之和的相反数加绝对 $o(1)$。在正、负单侧的 $k_-\le |j|\le k_+$ 上，该结论仍分别成立。

最后按原系数组合 (4)。十个三槽的四次总分裂使用
$\sum_P b_P(\lambda_P+\sum_{i\in P}\ell_{P\setminus\{i\},R})$ 代替 $\lambda_H\ell_{B,R}$。六次三个分裂依次使用 $b_I\lambda_I$、$b_I\sum_{|B|=2}\lambda_{I\setminus B}\ell_{B,R}$、$b_I\sum_{i\in I}\ell_{I\setminus\{i\},R}$。原十组三槽的联合系数有严格负上界，后三个各有严格正下界，见[原系数的符号 (1a)–(1b)、(4)](mesoscopic-bulk-coefficient.md)及[四槽偶极的下界](longitudinal-slab-cancellation.md)。它们给上述单侧 $\Theta(M_Rh^2)$ 及内外段 $\Theta(M_R)$ 的断言。该几何同时穿过上端的纵层并恢复整条双向尾。完整平移 Ward 仍须估计这些线之外的原体项，特别是横向格面积与 $R^2$ 可比时的剩余连通读数。

## 弱分支上可预置的整线半径

在 $\delta_R\to0$ 的分支，给定 $1\le|s|_\infty=l\le c_0R$，$c_0$ 小于两窗和切口的法向缓冲。按同一 $X=y+s+jq$ 取遍全部 $j$，逐磁端、逐锚的原四次、六次完整体项以及上文每个分裂、全连通族的绝对和均至多
$$
 C\big[R G(lq)+\delta_R\big]\le C'\delta_R (R/l)^3.                \tag{5}
$$
事实上两种放置分别由近奇腿乘远普通腿、近普通腿乘远奇腿控制，原系数只带固定常数；完整矩用[两放置的折叠比较](paired-source-layer.md)，全连通减回本族分裂。$|j|\le C_0R$ 时远腿分别至多 $Ca_R$、$Ca_R/R$，因 $X_n-z_n$ 有正宏观缓冲。在近奇腿上 $\sum_{j\in\mathbb Z}|G(s+(j-1)q)-G(s+(j+1)q)|\le4G(s)$，由单调性逐半线望远镜。普通近腿逐项至多 $C G(lq)$，包括固定格步的平移（沿该步用 GKS）。乘回 $RA_R^{-2}$ 与 $O(R^6)$ 对端点即得第一项。$|j|>C_0R$ 用 (2) 之后的 $|j|^{-3}$ 乘积尾界；最后按较小立方盒的二点质量用 $G(lq)\le C\chi_R/l^3$。这也给一般分支上的定量估计 (5)。

例如预置 $l=\lceil R\delta_R^{1/4}\rceil$，在 $l e_2$ 旁取 $M\asymp\delta_R^{-1/8}$ 条邻接纵线。在这些无限线的**全部真实纵坐标**，各族逐端点逐锚的绝对和至多 $C\delta_R^{1/8}$。横截面可取正方形，因 $\delta_R\gtrsim R^{-2/3}$ 保证其格边长是 $o(l)$；$l$ 自身趋于无穷，且 $l/R\to0$。这条弱分支界不需偶极幅度、近根避让率或磁 IIC 的收敛速度。

在原非零接触记录上还可确定 (5) 的正确逐线尺度。令 $L_0\le l\le\tau R$，$L_0$ 充分大，$\tau>0$ 固定充分小。$\mathfrak A_4^+(s)$ 表示右段 $1\le j\le\lfloor\tau R\rfloor$ 的原十组三槽总分裂取逐端点逐锚绝对值后的和。$\mathfrak A_4^{\rm all}(s)$ 允许所有整数 $j$。同时以 $\mathfrak B^{\rm all}(s)$ 表示完整四、六次合成后各族的逐端点逐锚绝对和。则
$$
 c RG(s)\le \mathfrak A_4^+(s)\le\mathfrak A_4^{\rm all}(s)\le C RG(s),
 \qquad \mathfrak B^{\rm all}(s)\le C R G(s)\epsilon(\lfloor c l\rfloor). \tag{6}
$$
第一式的上下界无需避让输入。(5) 上盖中可保留 $G(s)$，因为普通近腿关于 $q$ 坐标单调，且在这些记录上 $G(s)\ge G((R-2)q)\ge ca_R$。完整矩的上界照上节三类同号射线作换端。起始键的近腿始终是 $G(s+j'q)$ 或只差一步，至多 $C G(s)$。远腿至多 $Ca_R$，局部键距两源至少 $c l$，恢复磁权即得 (6) 第二式。这一比较对增长的 $s$ 一致。

为证下界，右段内两个磁端均在锚点同侧，十组三槽的总分裂符号严格为负，幅度由[逐点下界 (1b)](mesoscopic-bulk-coefficient.md)同时下盖为两个 $|D|G$ 乘积之和的正常数倍。令 $J=\lfloor\tau R\rfloor$。近差腿沿 $j=1,\ldots,J$ 的望远镜下界为 $G(s)-C_\tau a_R$。另一条普通腿 $G(X-z)\ge c_\tau a_R$ 在相隔宏观距离的原窗上统一成立，由[记录尺度的对数凸性 (3)](decreasing-source-response.md)；故此接法给 $\mathfrak A_4^+\ge cR G(s)-C_\tau\delta_R$。交换接法后，在同段 $G(s+jq)\ge G((R-2)q)\ge ca_R$。每个 $s,j$ 的远差腿乘原窗的 Ward 读数为 $2\mathcal C_R+O(\tau+R^{-1})$，换元到 $X$ 将上窗向 $s+jq$ 平移即得，绝对磁梯度由宏观缓冲控制。定 $\tau$ 使该值有一致正下界；$J$ 层共给 $c_\tau\delta_R$。联立两个下界即得 (6)。因此对任意一组满足上述范围的横向位移，能否把**原四次分裂单独逐锚取绝对值**后压为 $o(1)$，精确等价于 $R\sum_s G(s)=o(1)$。若最短横向格距趋于无穷，在每条右段上原六点全连通补回其负分裂，绝对误差至多 (6) 的第二项；比值一致趋于负一。对全体半空间仍需不同相对位移之间的有向估计。
