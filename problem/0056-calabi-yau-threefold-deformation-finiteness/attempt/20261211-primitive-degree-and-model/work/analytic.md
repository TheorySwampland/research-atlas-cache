# 正则集内闭环的定量填充与局部原函数

2026-12-11（America/Los_Angeles），atlas-56。下文是本次研究的证明稿，尚待独立复核。适用对象是六维非塌缩 Ricci-flat 极限，包括本题取定直径界以后出现的紧极限。

## 结论

* 在正则集里，充分短的任意闭环都有一个统一正整数倍，在正则集里以二次面积和线性半径填充。填充是链，可以有抵消，不要求是圆盘。
* 因而在正则集上，一个有界光滑闭二形式若在某个球的整个正则部分上 de Rham 正合，缩球后就有直到奇异集仍有界的弱原函数。正合性只要求普通二周期全为零。它和局部弱 $L^2$ 原函数存在性在此等价。
* 只要整二周期值群在某个固定邻域离散，缩球后就能取得上述有界原函数。若此条件作为芽失败，则每个邻域的整二周期值群都稠密，非零周期可用质量至多为半径平方乘固定常数的整循环实现。
* 对 Picard 数一的收敛序列，定理 7 和推论 8、9 给出只依赖度量极限的次数二分法。若次数不趋于无穷，则整列次数有界，极限 Kähler 形式在整个正则集上的整二周期值群离散且非零。若次数趋于无穷，正则集上每个非零有界普通二类都在某奇点的每个邻域有稠密周期。
* 这消除了[旧热流归约](https://github.com/TheorySwampland/calabi-yau-threefold/blob/82c442eae87668790e0afd82f610fde7358cef9d/research/calabi-yau-threefold-deformation-finiteness-3/work/metric-heat-primitive.md)中，已知普通正合性后仍需处理的负谱矩。并未证明 Kähler 形式的局部二周期必然消失，也没有给出跨变形类的单位体积直径界。

[Sun–Wang–Zhang, arXiv:2505.02630v1](https://arxiv.org/html/2505.02630v1) 的 Theorem 1.1 控制正则小球到大球的第一同调像的指数。下面使用其按体积比归纳、把填充分割成正则小环的思路，另给本场景的论证。这里记录的面积、支撑和有界原函数结论均须下文论证。无需套用该稿的群阶断言或 Remark 4.3。[Sun–Zhang, arXiv:2610.29891v1 §5.1](https://arxiv.org/html/2610.29891v1#S5.SS1) 的局部 Hörmander 问题仍是提问，以下不使用局部 $\bar\partial$ 解算器。

## 范围与文献输入

设 $Y$ 是完备光滑六维 Ricci-flat 流形的非塌缩 pointed Gromov–Hausdorff 极限，允许常值序列。用 $U_Y$ 表示正则集，用 $\mu=\mathcal H^6$ 表示黎曼归一化体积，并写

$$
\Theta_Y(x,R)=\frac{\mu(B_R(x))}{\omega_6 R^6}.
$$

在以下所有取极限的论证中，非塌缩指某个固定半径的基点球有正体积下界。对有界距离的其它中心，Bishop–Gromov 比较给出相应的局部下界。此类空间对再次非塌缩取极限封闭，取定义序列的对角列即可。

采用如下通常定理。

* 非塌缩体积收敛、体积比单调、体积锥刚性和直线分裂。可参看 [De Philippis–Gigli](https://arxiv.org/abs/1512.03113) 与 [Gigli](https://arxiv.org/abs/1302.5555)。特别地，若某点的密度等于正的无穷远体积比，则所有尺度体积比恒定，整个空间以此点为锥顶。直积拆出的欧氏因子带 Lebesgue 测度。
* 正则集开且稠密，带 Ricci-flat 光滑度量，收敛在正则紧集上光滑。有维数常数 $\varepsilon>0$，若 $\Theta_Y(x,s)\ge 1-\varepsilon$，则 $x$ 正则，同样的条件在固定尺度上保证极限点正则。用 Anderson 的 Einstein $\varepsilon$ 正则性与体积收敛，阈值取严格小于该定理的阈值。见 [Cheeger–Naber](https://annals.math.princeton.edu/wp-content/uploads/annals-v182-n3-p05-p.pdf) 的 Einstein 正则性及 Theorem 1.4。正则端点之间存在正则极小测地线，见 [Colding–Naber](https://arxiv.org/abs/1102.5003)。仅需存在性。
* 正无穷远体积比的六维非塌缩 Ricci-flat 极限有有限基本群。若它是锥，去掉最大欧氏因子后可写为 $\mathbb R^k\times C(L)$，横向锥不含直线。非欧氏情形有 $6-k\ge4$，因为 $\mathbb R^k\times\{o\}$ 是奇异点集的子集。横向锥的链环 $L$ 满足 $\mathrm{RCD}^*(4-k,5-k)$，由 [Ketterer, Theorem 1.2](https://arxiv.org/pdf/1311.1307) 得到。特别地 $4-k>0$，故 $\pi_1(L)$ 也有限。两处有限性分别使用 [Mondino–Wei, Theorems 1.6、1.2](https://arxiv.org/pdf/1605.02854) 及 [J. Wang 的半局部单连通定理](https://doi.org/10.1515/crelle-2023-0058)，借后者将 revised fundamental group 识别为普通基本群。

所有关于链的论证可在正则集的光滑流形中用分片光滑链进行。也可取分片 Lipschitz 参数链，质量取按绝对系数加权的参数面积之和。路径按细分、反向及保向重参数化识别，或在奇异链模型里补上秩至多一的零面积链。正则集上已有的普通有限奇异填充可相对分片光滑边界作光滑逼近，得到某个有限面积。此步骤只在一个固定空间的紧子集上使用，不能预设对变化空间一致。

## 两个尺度事实

称 $x$ 在尺度 $a$ 正则，若 $\Theta_Y(x,a)\ge1-\varepsilon$。减小尺度保留这个条件。对每个 $b>0$ 有如下事实。

1. 若 $\Theta_Y(x,s)\ge b$，则 $B_s(x)$ 中有一个点在尺度 $c(b)s$ 正则。
2. 固定 $a>0$ 和 $D<\infty$。若 $\Theta_Y(x,s)\ge b$，且两点在 $B_{Ds}(x)$ 内、均在尺度 $as$ 正则，则可以用长度至多 $C s$ 的正则路径连接，整条路径在尺度 $c's$ 正则。常数只依赖 $a,b,D$。

两者均可缩放至 $s=1$ 后反证。第一项在极限单位球内任选一个正则点并取体积比严格超过阈值的固定小球，体积收敛即得矛盾。第二项中两端点的极限均正则，正则极小测地线为紧集，沿线在某个一致正尺度体积比严格超过阈值。用光滑收敛转移此线段，连接到实际端点所需的两小段也在正则坐标邻域中。点重合的极限直接在一个坐标邻域中处理。由此得到一致常数。下文选点时可全程采用同一套维数阈值。

## 定量填充定理

**定理 1。** 给定 $v>0$，存在 $t>0$、$C<\infty$ 和正整数 $m$，仅依赖 $v$。若 $\Theta_Y(p,R)\ge v$、$p\in U_Y$，$\gamma$ 是始于 $p$ 的分片光滑正则闭环，长度 $0<\ell\le t R$，则有整系数二维链 $A$ 满足

$$
\partial A=m\gamma,\qquad
\operatorname{supp} A\subset U_Y\cap B_{C\ell}(p),\qquad
\operatorname{Mass}(A)\le C\ell^2.
$$

**证明的归一化。** 对以 $q$ 为基点的正则闭环 $\sigma$ 和尺度 $s>0$，令 $J_s(\sigma)$ 为以下约束同时可行的最小正整数 $N$，不存在时为 $+\infty$。需有正整数 $h\le N$ 及整二维链 $A$，使

$$
\partial A=h\sigma,\quad
\operatorname{supp}A\subset U_Y\cap B_{Ns}(q),\quad
\operatorname{Mass}(A)\le Ns^2.
$$

允许各闭环用不同的 $h$。一旦 $N$ 统一有界，取 $1,\ldots,N$ 的最小公倍数并相应放大链即可得定理的统一 $m$。$J$ 在距离和尺度同步缩放下不变。

若定理不成立，存在坏序列，意指

$$
\ell_i/R_i\longrightarrow0,\qquad
J_{\ell_i}(\gamma_i)\longrightarrow\infty,\qquad
\liminf_i\Theta_{Y_i}(p_i,R_i)>0.
$$

取所有坏序列的体积比下极限的上确界 $v_*>0$。由对角选取，可取一条坏序列使 $\Theta_{Y_i}(p_i,R_i)\to v_*$，并缩放到 $R_i=1$。这里及下文的 $Y_i$ 允许任意上述极限空间。

**从任意环抽取自尺度正则的坏环。** 对每个 $\gamma_i$ 作有限层二进逼近，暂去下标 $i$。令 $s_j=2^{-j}\ell$。在第 $j$ 层取 $2^j$ 个等弧长顶点，用第一个尺度事实把每个点移动至距离小于 $s_j$ 的点，使新点在尺度 $c s_j$ 正则。体积下界可统一取定，因为中心距 $p$ 为 $O(\ell)$ 且 $\Theta(p,1)\ge v_*/2$。零层只需一个点，闭边取常路径。相邻点、父点与其对应子点间用第二个尺度事实连线，长度至多 $C_0s_j$，沿线在尺度 $c_0s_j$ 正则。足够细的终层直接用原环各段作边，因为每条原环的像是正则紧集。层数允许随环任意增大。

相邻两层用每个父边、两条子边与两条层间边围成一个环。各层公共边用反向同一路径，故所有这些环相加就是 $\gamma$。第 $j$ 层有 $2^j$ 个环，每个长度至多 $C_1s_j$，在尺度 $c_1s_j$ 正则，基点均在 $B_{C_1\ell}(p)$。若它们的 $J_{s_j}$ 一致有界，取共同整倍数后相加，因

$$
\sum_{j\ge0}2^js_j^2=2\ell^2,
$$

就得到 $J_\ell(\gamma)$ 一致有界。因此从坏序列每项的有限组环中取 $J_{s_j}$ 最大者，得到 $\sigma_i$、尺度 $s_i\le\ell_i$ 及基点 $q_i$，其中 $J_{s_i}(\sigma_i)\to\infty$。环长度至多 $C_1s_i$，整环在尺度 $c_1s_i$ 正则，$d(q_i,p_i)\le C_1\ell_i$。

**放大极限。** 把 $(Y_i,q_i)$ 的距离除以 $s_i$，取极限 $(W,q)$。对每个固定 $x\in W$ 和半径 $a>0$，原距离中对应中心 $x_i$ 满足 $d(x_i,p_i)=o(1)$。由 $B_1(p_i)\subset B_{1+o(1)}(x_i)$ 及体积比较，

$$
\Theta_W(x,a)\ge v_*.
$$

故 $W$ 完备，具有正的无穷远体积比。在放大度量中匀速参数化 $\sigma_i$，取一致收敛子列得到长度至多 $C_1$ 的极限环 $\sigma$。尺度 $c_1$ 的正则性使其整个像位于 $U_W$。

必有 $[\sigma]\ne0$ 于 $H_1(U_W;\mathbb Q)$。否则在一个正则紧集中存在 $\sigma$ 某整数倍的有限面积填充。这里可先在正则紧核内用短测地多边形逼近 Lipschitz 环并附上有限面积同伦。把填充用光滑收敛转移，实际 $\sigma_i$ 与转移环之间也有统一面积的连接带。具体地，在包含极限环的相对紧正则邻域中用收敛微分同胚拉回 $\sigma_i$，两环一致接近且 Lipschitz 常数有界。用固定光滑背景度量的短测地线逐点连接，其映射导数一致有界。所得整链在放大度量中半径、面积和倍数均有界，与 $J_{s_i}(\sigma_i)\to\infty$ 矛盾。

**把填充放在密度严格较高之处。** 令

$$
G=\{x\in W:\lim_{a\downarrow0}\Theta_W(x,a)>v_*\}.
$$

固定半径的体积比连续，故这是开集。若 $v_*=1$，体积刚性使 $W$ 欧氏，已矛盾。以下有 $U_W\subset G$。

若 $G=W$，由整体基本群有限，$\sigma$ 的某整数倍在 $G$ 上有普通奇异二维链填充。若有点不在 $G$，以此点为中心的全部体积比都为 $v_*$，故 $W$ 是锥。把最大欧氏因子拆出得到 $W=\mathbb R^k\times C(L)$。除 $\mathbb R^k\times\{o\}$ 外的点都属于 $G$。若 $Q$ 是该轴外密度等于 $v_*$ 的点，则 $W$ 也以 $Q$ 为锥顶。令 $P$ 为 $Q$ 在轴上的投影。平移欧氏坐标，记 $P=(0,o)$ 和 $Q=(0,(d,y))$。以 $Q$ 为顶，把从 $Q$ 到 $P$ 的射线继续到 $P'$，使 $d(P,P')=d$，$d(Q,P')=2d$。在原来的 $\mathbb R^k\times C(L)$ 距离公式中，三角等号迫使 $P'$ 的欧氏分量为零、径向分量为 $d$，且其方向和 $y$ 在 $L$ 中相距 $\pi$。于是 $C(L)$ 含直线，矛盾。所以上述例外集合正是全部可能锥顶。

$\sigma$ 避开该集合。保持横向半径为正，将其连续变形至 $\{0\}\times\{1\}\times L$。由于 $\pi_1(L)$ 有限，某整数倍可在此链环填充。连同变形得到一条普通奇异填充，像为 $G$ 内紧集。两种情形都只要求此时的填充位于 $G$，可经过 $W$ 的奇异点。

**最后一次分割。** 上述有限填充及边界的像 $K\Subset G$ 有共同的 $a>0$ 与 $\delta>0$，使全部 $x\in K$ 满足 $\Theta_W(x,a)>v_*+2\delta$。这是固定半径体积连续性、单调性及有限子覆盖的结果。足够近的中心在半径 $a$ 仍有体积比 $>v_*+\delta$。

任取充分小 $u>0$。把填充连同边界作相容三角细分，使每个面像的直径小于 $u$，并使边界弧长小于 $u$。保持边界，内点顶点移至距离小于 $u$ 的正则点。替换每条内部边为正则短路，长度至多 $3u$，相邻面沿公共边取相反方向。由此得到有限个正则三角边界环，长度至多 $9u$，总和为 $\sigma$ 的上述整数倍。此处只改一维骨架，未宣称三角形内部能移进正则集。若各小环在有理同调中均为零，则 $[\sigma]=0$，矛盾。选一个在有理同调中非零的小环，可把个别 Lipschitz 边在正则集内光滑逼近，保持同调类且总长至多 $10u$。其 $J$ 为无穷。令 $u\downarrow0$，外半径取固定的 $a$，就在 $W$ 中得到体积比下极限至少 $v_*+\delta$ 的坏序列，违背上确界定义。定理得证。$\square$

## 有界原函数与周期

**推论 2。** 固定 $\Theta_Y(x,R)\ge v>0$，这里 $x$ 可以是奇点。存在 $c(v)>0$、$C(v)<\infty$。任取 $0<r\le c(v)R$，在 $B_{2r}(x)\cap U_Y$ 的任意正则闭环 $\gamma$ 都有某个统一整数倍的整链填充，支撑于 $B_R(x)\cap U_Y$，质量至多 $C(v)r\ell(\gamma)$。

事实上，长度 $\ell\le r$ 时直接用定理 1。对 $\ell>r$，取 $B_r(x)$ 中一个正则点，按长不超过 $r$ 将环等分为 $\lceil\ell/r\rceil$ 段，从正则点向各分点用正则极小测地线连线。得到每条长至多 $7r$ 的小环。各基点在半径 $R/2$ 有仅依赖 $v$ 的正体积比下界，例如 $2^{-6}v$。先固定定理 1 对该下界的常数，再选 $c(v)$ 足够小，所有小环的填充均在 $B_R(x)$ 中。相加并用 $\lceil\ell/r\rceil\le2\ell/r$ 即得。$\square$

**推论 3。** 沿用推论 2 的记号。设 $F$ 是 $B_R(x)\cap U_Y$ 上有界光滑闭二形式，$M=\|F\|_\infty$。若 $F$ 在此正则开集的所有紧二周期都为零，则在 $B_r(x)\cap U_Y$ 存在弱原函数 $A$ 满足

$$
dA=F,\qquad \|A\|_\infty\le C(v)r M,\qquad 0<r\le c(v)R.
$$

由光滑流形上的 de Rham 定理可取任意光滑 $\beta$ 满足 $d\beta=F$。开始时不要求它在奇异集附近有任何增长界。对 $B_{2r}(x)\cap U_Y$ 的每一闭环，按推论 2 取填充后作 Stokes 并除去倍数，得到

$$
\left|\int_\gamma\beta\right|\le C(v)r M\,\ell(\gamma).
$$

在此正则开集的每个路径分支取基点 $z$，令 $D=C(v)rM$ 并定义

$$
f(y)=\inf_{P:z\leadsto y}\left(\int_P\beta +D\ell(P)\right).
$$

取任意一条固定回程路，闭环不等式给出有限下界。沿任意局部短路往返比较，得到 $f$ 局部 Lipschitz 且 $|df-\beta|\le D$ 几乎处处。故 $A=\beta-df$ 是所需有界原函数。只在正则开集上取分布微分，无需把 $f$ 先延拓到奇异集合。$\square$

对任意一点，存在局部弱 $L^2$ 原函数反过来也蕴含在某个正则邻域上的普通 de Rham 正合性，因为分布形式复形与光滑 de Rham 复形有相同的上同调。故以下三项作为芽条件等价。

1. 存在直到奇异处仍局部 $L^2$ 的弱原函数。
2. 存在一个球，$F$ 在其整个正则部分的每个普通二周期都为零。
3. 存在直到奇异处仍局部 $L^\infty$ 的弱原函数。

只知周期在球缩小时趋于零不够。上面需要所有周期在某个固定球内同时为零。特别地，定理 1 比较的是闭环的填充质量，不使两个填充对 $F$ 的积分自动相等。

## 离散周期判据

**推论 4。** 沿用推论 2、3 的几何和有界性假设，暂不假设 $F$ 正合。设某个 $B_r(x)\cap U_Y$ 有非零的 $F$ 周期，$r$ 充分小。则存在整二维循环 $Z_r$ 满足

$$
\operatorname{supp}Z_r\subset B_{C_2r}(x)\cap U_Y,\qquad
\operatorname{Mass}(Z_r)\le C_2r^2,\qquad
0<\left|\int_{Z_r}F\right|\le C_2Mr^2.
$$

这里 $C_2$ 只依赖 $v$，小尺度取到 $C_2r<R$。特别地，在推论 3 的三个等价芽条件中可以加入第四项，即某固定球的正则部分的整二周期值群在 $\mathbb R$ 中离散。

**证明。** 取给出非零周期的光滑整二维循环 $Z$。细分每个单形，使每个面面积至多 $r^2$、边长至多 $r$。整系数重数可先拆成带符号的多份单形。取 $b\in B_r(x)\cap U_Y$，为每个顶点 $u$ 选从 $b$ 出发的正则极小测地线 $P_u$。对每条有向边 $e=[u,w]$，闭环 $P_u+e-P_w$ 长度至多 $5r$。由定理 1，可用同一个正整数 $m$，选整链 $A_e$，使

$$
\partial A_e=m(P_u+e-P_w),\qquad
\operatorname{Mass}(A_e)\le C_3r^2,\qquad
\operatorname{supp}A_e\subset B_{C_3r}(x)\cap U_Y.
$$

相同边始终用同一选择，反向边取负链。每个有向面 $f$ 给出一个整循环

$$
Z_f=m f-\sum_{e\subset\partial f}\pm A_e,
$$

取边界定向的符号。其支撑和质量有上述统一界。所有 $Z_f$ 按重数相加恰得 $mZ$，所以至少一个有非零积分。此论证不约束原来 $Z$ 的面数或质量。$\square$

因此普通正合的芽不存在的点，在每个固定球内都有稠密的整二周期值群。若某固定球正则部分的 $H_2(-;\mathbb Z)$ 模挠后有限生成且秩至多一，或 $[F]$ 是某个整类的实倍数，则可排除此障碍。单有有限秩不够推断离散性，$\mathbb Z+\sqrt{2}\mathbb Z$ 已经稠密。也没有把变化中的光滑簇的 $b_2=1$ 当作极限正则邻域的同调假设。

## 与 CY₃ 选择的关系

令 $X_i$ 满足[原题](../../../problem.md)的条件，取 Ricci-flat Kähler 度量使 $\int_{X_i}\omega_i^3=1$，并假设 $\operatorname{diam} X_i\le D$。令紧 GH 极限为 $Z$，正则集为 $U$，光滑极限 Kähler 形式为 $\omega$。以下的收敛序列总指已固定正则部分的光滑收敛识别且 Kähler 形式也随之收敛的序列，必要时先取子列。

这里还可补齐旧稿中两处对局部第一同调的依赖。

* 推论 2 直接给出 $H_1(B_{2r}(x)\cap U;\mathbb Q)\to H_1(B_R(x)\cap U;\mathbb Q)$ 为零。故正则部分上的分布闭一形式在缩球后有标量原函数。若初始一形式局部 $L^2$ 到奇异集，则沿用[旧稿的截断论证](https://github.com/TheorySwampland/calabi-yau-threefold/blob/82c442eae87668790e0afd82f610fde7358cef9d/research/calabi-yau-threefold-deformation-finiteness-3/work/metric-cech-class.md)得到局部 $W^{1,2}$ 标量原函数。可用于该文细层论证。
* $H_1(Z;\mathbb Q)=0$。例如由 [Pan–Wei](https://arxiv.org/abs/1904.06877) 给出的半局部单连通性及 [Sormani–Wei, Theorem 1.1](https://web.math.ucsb.edu/~wei/paper/Sormani-Wei2001.pdf)，有充分大 $i$ 时 $\pi_1(X_i)\twoheadrightarrow\pi_1(Z)$，且 $b_1(X_i)=0$。对任意正则闭环，取其一个整倍数在 $Z$ 上的普通有限填充。用定理 1 证明的最后一次分割，仅把一维骨架移至正则集。每个新环充分短，在正则集上有有理填充。由紧性和体积比较可统一短环阈值，于是 $H_1(U;\mathbb Q)=0$。

由第二项可得[旧稿的一形式谱隙](https://github.com/TheorySwampland/calabi-yau-threefold/blob/82c442eae87668790e0afd82f610fde7358cef9d/research/calabi-yau-threefold-deformation-finiteness-3/work/metric-regular-period-gap.md)。简述如下。若单位 $L^2$ 范数的第一特征一形式的特征值趋零，Ricci-flat 的 Bochner 公式使其协变微分的 $L^2$ 范数趋零。Kato 不等式及标量热核上界给一致 $L^\infty$ 界。正则紧集上椭圆收敛得到平行一形式，体积收敛及奇异集零体积保证其非零。但 $H_1(U;\mathbb Q)=0$ 使其为全局标量梯度，正则极小测地线给出 Lipschitz 延拓。奇异集的二容量为零，截断分部积分表明这个梯度的平方积分为零，矛盾。

## 秩一的独立判据

下文直接对 $Z$ 和 $U$ 证明一个判据，不使用上面的一形式谱隙、峰截面或任何双有理模型替换。

**引理 5。** 设 $F$ 是 $U$ 上的有界光滑二形式。如果 $F$ 在 $U$ 上普通正合，则有一个在整个 $U$ 上一致有界的弱原函数。特别地，$[\omega]\ne0$ 于 $H^2_{\mathrm{dR}}(U)$。

**证明。** 取全局光滑 $\beta$ 满足 $d\beta=F$。由紧性、体积比较和定理 1，存在 $s>0$、$C<\infty$，使长度至多 $10s$ 的正则闭环满足 $|\int_\gamma\beta|\le C\ell(\gamma)$。取由正则点组成的有限 $s$ 网。每对相距至多 $3s$ 的网点间预选一条正则极小测地线。$\beta$ 沿这些有限条边的积分绝对值有一个共同上界 $B$。

对长 $\ell>s$ 的环按弧长等分为 $\lceil\ell/s\rceil$ 段，分别把端点用正则极小测地线连向所选的邻近网点。每段连同两条连接线及一条网边构成长度至多 $6s$ 的闭环。相加抵消连接线，取绝对值得

$$
\left|\int_\gamma\beta\right|\le \lceil\ell/s\rceil(6Cs+B)\le (12C+2B/s)\ell.
$$

所以推论 3 的路径下确界构造能在 $U$ 上一次完成。

若 $F=\omega$，则对所得有界 $A$ 有 $dA=\omega$。由奇异集余维至少四，取光滑截断 $0\le\chi_j\le1$ 紧支于 $U$，趋于 $1$ 且 $\|d\chi_j\|_1\to0$。例如用总半径五次方和趋零的球覆盖奇异集，每球在两倍球内截断并取最大值，再在正则紧支集内光滑逼近。由分布分部积分，

$$
0<\int_U\omega^3
=\lim_j\int_U\chi_j\omega^3
=-\lim_j\int_Ud\chi_j\wedge A\wedge\omega^2=0,
$$

矛盾。$\square$

**引理 6。** 设 $F$ 是 $U$ 上有界光滑闭二形式，且每点邻域中 $F$ 的整二周期值群离散。则 $[F]$ 属于限制映射

$$
\check H^2(Z;\mathbb R)\longrightarrow H^2_{\mathrm{dR}}(U)
$$

的像。

**证明。** 在 $Z$ 上取局部 Lipschitz 实函数层 $\mathcal L$，及正则部分上 $A,dA$ 均局部有界到奇异集的弱一形式层 $\mathcal A$。这两层对局部 Lipschitz 分割封闭，均为细层。令 $\mathcal Z=\ker(d|_{\mathcal A})$，$\mathcal B$ 为层意义下的 $d\mathcal A$。有正合列

$$
0\to\mathbb R_Z\to\mathcal L\xrightarrow{d}\mathcal Z\to0,\qquad
0\to\mathcal Z\to\mathcal A\xrightarrow{d}\mathcal B\to0.
$$

第一列右端的满射由推论 2 直接得到。具体地，分布形式的 de Rham 类在缩球后为零，故有分布标量原函数。其导数有界，故在光滑部分有局部 Lipschitz 代表。再次缩球后任意两个正则点由仍在前球内的正则极小测地线相连，沿线用局部 Lipschitz 界相加，原函数成为一致 Lipschitz 并延拓到整个小球。相同论证给出核为局部常数。第二列由定义正合。

由推论 3、4，$F$ 是 $\mathcal B$ 的全局截面。连续取两次连接同态得到 $H^2(Z;\mathbb R_Z)=\check H^2(Z;\mathbb R)$ 中的类。限制到 $U$ 后，将上述层映到通常分布形式复形，由连接同态的自然性和 de Rham 比较，所得即 $[F]$，统一取相同的符号约定。$\square$

**定理 7。** 再设每个 $X_i$ 的 Picard 数为一，$H_i$ 是模挠的原始正生成元，$d_i=H_i^3$。若 $U$ 有一个有界光滑闭二形式 $F$ 满足 $[F]\ne0$ 且每点邻域的整二周期值群离散，则 $d_i$ 有界。尤其，若 $H_2(U;\mathbb Z)$ 模挠后有限生成且秩至多一，结论成立。

**证明。** 由引理 6 及有限开覆盖在紧空间上的共尾性，

$$
\check H^2(Z;\mathbb R)=\check H^2(Z;\mathbb Z)\otimes\mathbb R.
$$

这个系数变换先对每个有限神经复形成立，再取滤过余极限。必有一个整类 $c$ 在 $U$ 上的实限制非零。取紧支撑的光滑整二维循环 $T\subset U$ 使 $\langle c,T\rangle\ne0$。

连续指数列把 $c$ 实现为一条拓扑复线丛的第一 Chern 类。用有限平凡化与分割可取分类映射 $f:Z\to\mathbb P^N$，$c=f^*c_1(\mathcal O(1))$。将目标光滑嵌入欧氏空间，借有限细网的 Lipschitz 分割近似，再作管状投影，可假定 $f$ 为 Lipschitz。把 $X_i,Z$ 等距嵌入实现在同一个 GH 环境空间，逐坐标 McShane 延拓后投影，得 $f_i:X_i\to\mathbb P^N$，Lipschitz 常数一致。在 $T$ 附近的光滑收敛识别下 $f_i$ 一致趋于 $f$，因而与 $f$ 同伦。这里令共同环境的对应点采用与正则收敛相容的 GH 识别，或直接在这些识别对应的有限网上构造同一延拓。

于是 $c_i=f_i^*c_1(\mathcal O(1))$ 与转移循环的配对非零。用归一化 Fubini–Study 形式 $\omega_{\rm FS}$，有 $c_i=k_iH_i$ 模挠，$k_i\in\mathbb Z\setminus\{0\}$。因 $[\omega_i]=d_i^{-1/3}H_i$，得到

$$
d_i^{1/3}\le |k_i|d_i^{1/3}
=\left|\int_{X_i} f_i^*\omega_{\rm FS}\wedge\omega_i^2\right|
\le C\operatorname{Lip}(f_i)^2.
$$

积分可用 Lipschitz 拉回的通常公式，或先把映射光滑逼近并保持统一导数界。后一做法只需对欧氏坐标在各自流形的小坐标球上卷积，取误差足够小以控制分割导数项，再投影回去。最后一个特例取 $F=\omega$ 并用引理 5。$\square$

所以若 $d_i\to\infty$，则 $U$ 上每个有界光滑闭二形式的非零普通上同调类都须在某一奇异点的每个小球内有稠密整二周期值群。这里可以用任意辅助形式，毋须它是正的或具有 $(1,1)$ 型。此判据的直径假设仍然存在。

**推论 8。** 对定理 7 的固定收敛序列，以下条件等价。

1. $d_i$ 有界。
2. $d_i$ 有有界的无限子列。
3. $\omega$ 在整个 $U$ 上的整二周期值群离散且非零。
4. $U$ 有定理 7 的辅助形式 $F$。

**证明。** $1\Rightarrow2$ 显然。若有界子列存在，取更细子列使 $d_i=d$ 恒定。任取 $U$ 中一个紧整二维循环，沿正则光滑收敛转移到 $X_i$。其 $\omega_i$ 周期属于同一离散群 $d^{-1/3}\mathbb Z$，故极限周期也在此群中。引理 5 保证非零周期存在。即使 $U$ 没有有限拓扑型，也可以对每个循环各自取足够大的起始指标。由此 $2\Rightarrow3$。取 $F=\omega$ 得 $3\Rightarrow4$，定理 7 给出 $4\Rightarrow1$。$\square$

于是同一带极限 Kähler 形式的收敛序列上，要么次数有界，要么 $d_i\to\infty$。前一情形的所有无限次出现的整数 $d$ 有同一个无立方因子部分。事实上取一个固定非零周期 $a$，则每个这样的 $d$ 都有 $a d^{1/3}\in\mathbb Z$，故任意两个之比为有理数的立方。

## 不带复结构的度量极限

**推论 9。** 仍限 Picard 数一、$\int\omega_X^3=1$ 和直径至多 $D$。仅考虑相应紧度量空间的 GH 闭包 $\mathcal K_D$，此处忘掉复结构和定向。在这个紧空间中，每个 $Z$ 恰有以下一种情形。

* 有一条趋于 $Z$ 的光滑序列，其次数有界。此时在 $Z$ 的某个 GH 邻域内，所有题定秩一光滑成员的原始次数都属于同一个有限集合，且这些整数两两之比为有理数的立方。凡从这些光滑成员沿收敛子列在正则集上得到的极限 Kähler 形式，在同一度量识别下都只相差符号。
* 每条趋于 $Z$ 的光滑序列的原始次数都趋于无穷。

**证明。** 假设第一种情形的首句。度量等距同构保持正则集，并在其上光滑，故可固定同一正则光滑流形。由平行性和正则光滑紧性，可取子列使 Kähler 形式在每个正则紧集上一致光滑收敛。由推论 8 和定理 7 的证明，在 $Z$ 上固定一个整类 $c$，其在 $U$ 上有非零实限制。这是固定度量空间上的拓扑类。任取另一条秩一序列趋于同一度量极限。定理 7 的转移估计只需这个 $c$ 和非零配对循环，所以新序列次数亦有界。若不存在次数一致有界的邻域，就能在距离小于 $1/j$ 的成员里依次选出次数大于 $j$ 的序列，矛盾。

对任意固定次数 $d$ 的趋近子列和所选极限 Kähler 形式 $\Omega$，转移 $c$ 后得 $c_i=k_iH_i$ 模挠。与定理 7 一样，$k_i$ 有界且非零，故再取子列可设 $k_i=k$。对 $U$ 的每个紧整二维循环 $T$ 取极限得到

$$
\langle c,T\rangle=k d^{1/3}\int_T\Omega,
\qquad c|_{U,\mathbb R}=k d^{1/3}[\Omega].
$$

若对另一子列得 $(d',k',\Omega')$，则 $P=k d^{1/3}\Omega-k'(d')^{1/3}\Omega'$ 是普通正合的平行二形式。由引理 5 有全局有界原函数 $A$。用同一截断分部积分，$\int_U|P|^2=\lim\int_U\chi_j dA\wedge*P=0$，因为 $d(*P)=0$。故 $P=0$。两种 Kähler 形式点态范数均为 $\sqrt3$，所以 $\Omega'=\pm\Omega$ 且 $|k|^3d=|k'|^3d'$。在已得的次数有界邻域内只可能有有限多个整数。对所有不能在趋于 $Z$ 的序列中无限重复的整数，再缩小邻域同时排除，即得第一种情形的全部结论。若没有任何有界次数趋近序列，第二种情形由取子列立得。$\square$

例如，两个无立方因子部分不同的固定次数，其归一化、限径的秩一光滑对象在 GH 空间中的闭包不相交。非空时这两个紧集的距离严格为正。还没有得到对所有次数共同的正距离，或排除第二种极限的依据。

## 任意秩的条件性应用

若 $\omega$ 在每点附近都有离散的整二周期值群，则推论 3 给出旧稿所需的局部原函数。再采用[原稿的近似极化](https://github.com/TheorySwampland/calabi-yau-threefold/blob/82c442eae87668790e0afd82f610fde7358cef9d/research/calabi-yau-threefold-deformation-finiteness-3/work/metric-cech-polarization.md)及[峰截面选择论证](https://github.com/TheorySwampland/calabi-yau-threefold/blob/82c442eae87668790e0afd82f610fde7358cef9d/research/calabi-yau-threefold-deformation-finiteness-3/work/metric-approximate-polarization-selector.md)，就可排除这样的收敛序列上 $\eta(X_i)\to\infty$。该应用保留旧稿后续论证待复核的状态。

因此在上述有界直径前提与旧稿接口下，若出现逃逸序列，其任一 GH 子极限均须存在某点 $z$，每个充分小的球 $B_s(z)$ 的正则部分都含对 $\omega$ 有非零积分的紧二维循环。由推论 4，循环可取质量至多 $C s^2$（先把半径缩小一个固定倍数），每个这样的球的整二周期值群均稠密。它们可以是一般光滑奇异链，不必代数或有效。旧稿中孤立光滑链环、某些可积解析模型等已知局部原函数的情形仍各自适用。
