# 一个真实消元窗对两点贡献多少

沿用[式 (29) 的那一条轨迹](one-sided-flow.md#每层真正逐枚消去一个扩大的方窗)。两枚原自旋固定在 $x=0$、$y=re_1$。第 $j$ 张窗位于 $k=-M d_j$，$d_j=2^j$，横半宽为 $\lceil d_j^{1/8}\rceil$。两翼分别在 $k=-(M-1)d_j,-(M+1)d_j$，$M$ 为预先选定的充分大奇数。$g(r)$ 为原临界自由两点。$H_m(x,y)$ 表示撤掉前 $m$ 张窗的原键后、尚未接上任何翼键的两点；孤立中心可保留。$F_{a,m}(x,y)$ 表示同一删图接上这 $m$ 张窗所有翼键后的两点。一律先在自由盒中计算。在有无穷多张窗时，删图或调后图的自由态指给定完整耦合表后由有限自由域穷尽所得的态。

## 星形权重如何进入磁源

固定一位已孤立的中心 $c$，其翼站集记为 $W$，边强 $a b_v=J_j(c,v)$。两个翼面均计入，故 $\sum_v b_v\leq2$。宿主可含此前接回的所有真实中心。令 $t_v=\tanh(a b_v)$，$A=\{x,y\}$，$\sigma_S=\prod_{v\in S}\sigma_v$，$\langle\cdot\rangle_H$ 为接回该中心前的宿主平均。对中心自旋求和，式 (29) 在原源的分子和分母中给出同一因子
$$
\frac{\cosh(\sum_v a b_v\sigma_v)}{\prod_v\cosh(a b_v)}
 =\sum_{S\subset W:\,|S|\ {\rm even}} t_S\sigma_S,\qquad
t_S=\prod_{v\in S}t_v .
$$
因此接回中心的增量具有确切公式
$$
\Delta_c F(x,y)=
\frac{\displaystyle\sum_{|S|\ {\rm even},\, S\ne\varnothing}
 t_S\,\operatorname{Cov}_H(\sigma_A,\sigma_S)}
{\displaystyle\sum_{|S|\ {\rm even}}t_S\langle\sigma_S\rangle_H}.
\tag{W1}
$$
分子各项由 GKS 非负，分母介于一与 $\cosh(2a)$ 之间。后者用基本对称多项式的上界 $(\sum_v t_v)^l/l!$。故仅保留 $|S|=2$ 的项已经给出正下界。这也是在计算 (29) 后首先遇到的未知量：给定两根翼臂，宿主中两枚原源和两枚翼端的四点协方差是多少。该量始终由真实宿主决定，不能用翼端独立来代替。有限盒公式可由绝对收敛扩大到整张翼面。

这个四点还有具体的几何贡献。在零场自由 FK-Ising 图中（每个开簇独立赋同一自旋符号），四个互异端点满足
$$
\operatorname{Cov}_H(\sigma_x\sigma_y,\sigma_v\sigma_w)
\geq \phi_H(x\leftrightarrow v,\ y\leftrightarrow w,\ x\not\leftrightarrow y).
\tag{W2}
$$
给定簇划分，对四个符号求平均，会计入两种交叉配对各自分属两个簇的情形，也计入 $x\leftrightarrow y$ 与 $v\leftrightarrow w$ 同时成立的情形。后者减去两连通概率的乘积，由 FK 正关联仍非负。因此 (W2) 是在归一化的原两点上真实增加信号的一个通道。

## 不借用原两点幂律的正下界

在首张窗只选横坐标为零的中心，并只保留其两根同列臂。两个端口为 $v=(-M+1,0)$、$w=(-M-1,0)$。其余所有中心暂处于孤立态。两臂各强 $a p_0$，其中 $p_0=P_{q_0}(0)$。这一次求和精确等价于加一条 $vw$ 边，其高温权为 $t_*^2$，$t_*=\tanh(a p_0)$。因此 (W1) 的分子只有 $t_*^2$ 乘 (W2) 左边，分母至多为二。

为算出该通道的正常数下盖，取盒 $B=[-M-3,2]\times[-3,3]^2$，令 $P$ 为原点到 $v$ 的轴向路径，盒内仅有首张纯删窗的孔。闭掉 $P$ 到外界的边，沿 $P$ 开边，同时在 $B$ 内其余未删除的站上开一棵连通树。每个横截面去掉中点或至多一个 $3\times3$ 方窗后仍连通，各层可由同一横向边缘列串起。所以这棵树包含 $w$ 和盒的整个边界。只需固定 $O(M)$ 条原最近邻边，且 $P$ 在盒内部。任给盒内边的外部状态，该指定的条件概率至少为 $\pi^{C(M+1)}$，其中 $\pi=\min\{\tanh\beta_c,e^{-2\beta_c}\}>0$；这是自由随机簇单边条件概率的上下界。设 $D_y$ 是 $y$ 沿不使用盒内边的路径抵达某个盒边界点。$r>2$ 时 $x\leftrightarrow y$ 蕴含 $D_y$。在 $D_y$ 上取指定的盒内状态，就发生了 (W2) 右边的事件。得到与 $m,r,a,q_j$ 无关的 $\kappa_M>0$（可取 $c e^{-CM}$），使
$$
F_{a,m}(0,y)\ \geq\ (1+\kappa_M t_*^2)H_m(0,y)
       \ \geq\ (1+\kappa_M t_*^2)c(1+r)^{-2},
\qquad m\geq1,\ r>2 . \tag{W3}
$$
最后一个下界只用纯删图包含整个未动的临界右半格和其有限集通量证书，见[式 (CB1)](clean-bulk-bound.md)。接回其余臂和中心只会提高两点。若改为在纯删图恢复同一中心的两根**原**最近邻边，再由原模型支配，还得到 $g(r)\geq (1+\kappa_M \tanh^2\beta_c)H_m(0,y)$。于是同时看得见剪去原通道的损失和新星形通道的收益。证明只要求 $M$ 足够大使下一张窗在盒外。

## 远窗的两根翼臂必须分别连向原源

写 $E$ 为所有中心至翼的正键强度矩阵（包括两种方向），$G(s,t)$ 为原临界两点矩阵，$\mathcal R=\sum_{n\geq0}(GE)^n G$。只在本节把非负矩阵的元素记作 $G(s,t)$，不与标量 $g(r)$ 混用。[式 (26)、(31)](one-sided-flow.md) 已给 $\omega_0=\|GE\|_{\rm row}<1$，以及 $\mathcal R$ 对每个调键中间模型的逐元上盖。对 $k\leq0$ 处的改键端点 $z$，有更精确的纵向距离估计
$$
\mathcal R(z,r e_1)\leq \frac{C}{1+r+|k|},\qquad
\mathcal R(z,r e_1)\leq \frac{g(r)}{1-\omega_0}\qquad(r\geq0).
\tag{W4}
$$
此处及以下可在原先允许的“小而固定的 $a$”中再固定一个与 $M,r,j,q_j$ 无关的上界。

证明第一式时，将 $GE$ 的行、列都限于新键端点集，赋权 $h_r(z)=1/(1+r+|k|)$。由原三维红外上界，$G(z,r e_1)\leq C h_r(z)$。对第 $i$ 组端点写 $L_i=M d_i$，该组实际高度与 $L_i$ 的比介于 $1-1/M$ 与 $1+1/M$ 之间。由 (23)，中心 $c=(k,u)$ 两侧臂强的总和至多为
$a[w(u)+(P_{q_i}*w)(u)]$。所有中心的总臂强至多为 $Ca d_i^\nu$，$\nu=(2-7/4)/8=1/32$：对 $w$ 在任意半宽 $d_i^{1/8}$ 的平移方窗求和即可。令 $K=|k_z|$。对于 $K/2\leq L_i\leq2K$，权比 $h_r({\rm 端点})/h_r(z)$ 有一致上界，依 (26) 证明中的平面卷积估计，此固定项数的总贡献为 $O(a)$。对于 $L_i>2K$ 用总臂强和轴距，得至多 $Ca\sum_i d_i^\nu/L_i$。对于 $L_i<K/2$，用
$$
\frac{1+r+K}{(1+K)(1+r+L_i)}
 \leq C\left[\frac1{1+K}+\frac1{1+L_i}\right] .
$$
该组的贡献至多为 $Ca[(1+K)^{-1}\sum_{L_i<K/2}d_i^\nu+\sum_i d_i^\nu/(1+L_i)]$，也是 $O(a)$。如此得限于端点的加权行和 $\|GE\|_{h_r}\leq Ca<1$，逐级几何求和证明第一式。第二式是 (25) 及普通行和估计。对 $z$ 在两翼读 (W4) 时 $\mathcal R$ 对称；路径两端都能这样估。

将一张窗的每根臂乘 $t\in[0,1]$。在给定其他真实调节的宿主 $F_t$ 中，中心 $c$ 除翼站外没有邻居。在单站集 $\{c\}$ 上用 Simon–Lieb 不等式，
$$
F_t(x,c)\leq t a\sum_v b_v F_t(x,v).
$$
对 $y$ 也成立。用 Lebowitz 四点界求调臂导数，并对 $t$ 积分；两个方向的 $t$ 各积出 $1/2$。若 $\Delta_j^+ F$ 表示在删图中接回本窗的**全部**星形权重导致的原两点增量，则
$$
0\leq \Delta_j^+F(0,r e_1)
 \leq a^2\sum_{c\ {\rm 本窗}}\ \sum_{v,w} b_{cv}b_{cw}\,
                       \mathcal R(x,v)\mathcal R(w,y)
 \leq \frac{C a^2}{1+M d_j}
             \min\!\left(g(r),\frac1{1+r+M d_j}\right).
\tag{W5}
$$
关键在于 $\sum_{c\ {\rm 本窗}}(\sum_v b_{cv})^2\leq C$：$w\in\ell^2(\mathbb Z^2)$ 且概率卷积不增大 $\ell^2$ 范数。这笔二阶费用统一于窗的增长与尾长。比较时其他窗可以任意开、闭或只开一部分。此估计利用了被消中心的度数结构，比对每根正键直接付一次一阶代价更小。

撤去本窗原最近邻键的代价可在同一插值上用 (W4) 及 Lebowitz 估计。涉及 $O(d_j^{1/4})$ 条边，各端点轴距约 $M d_j$，故绝对值至多
$$
\frac{C d_j^{1/4}}{(1+M d_j)(1+r+M d_j)} . \tag{W6}
$$
端点包括距窗面一格的旧站；(W4) 的证明对这些点以相同的首步行估计成立，再接端点集上的几何级数即可。删键后再加臂，所有中间模型都被 $\mathcal R$ 支配。

特别地，对 $r=2^n$，把 $j\geq n$ 的所有新窗接回所产生的两点增量加在一起，至多为 $C a^2 M^{-2}r^{-2}$。同时算入它们撤掉的原键，总改动绝对值之和至多 $C M^{-2}(r^{-7/4}+a^2 r^{-2})$。若取 $2^j\geq r^\theta$，$0<\theta\leq1$，相应费用分别至多为 $C_M a^2 r^{-1-\theta}$ 及 $C_M(r^{-1-3\theta/4}+a^2 r^{-1-\theta})$，由 $1+r+M d_j\geq r$ 后的几何和得到。因此仅取 $\theta>2/3$，这一整段真实调节的信号就已小于 $r^{-3/2}$ 一个固定幂次。这里使用原红外上界，没有假设 $p_*\geq3/2$。

从另一端把 (W5) 对**全部**层求和，得到
$$
0\leq F_{a,m}(0,y)-H_m(0,y)\leq C a^2 M^{-1}g(r). \tag{W7}
$$
此式与 (W3) 同时成立，故对 $m\geq1,r>2$，固定 $q_0,M$ 后真实窗的磁性收益相对于 $g(r)$ 是 $a^2$ 量级（纯删图与 $g$ 的一致比较见 [CB3](clean-bulk-bound.md)）。即使完全解决 (W1) 中的高阶项，也只能在这样的振幅范围内改动未接星形时已有的信号；要取得幂余量，尚须证明宿主的长距磁响应。

## 小尾强时可分辨的远源振幅

固定 $M,q_0,q_1,\ldots$，实际轨迹使用预先选定的 $a>0$。这一节沿同一组边连续开强度，用来识别哪一项首先增加磁响应。令 $H=H_\infty$ 为全部窗均已撤去原键的图，把它的两点仍记为 $H(0,y)$。令
$$
A(a)=\lim_{r\to\infty}F_{a,\infty}(0,re_1)/g(r),\qquad
A(0)=\lim_{r\to\infty}H(0,re_1)/g(r).
$$
极限的存在来自[原双源流的单远端局部极限及统一截断](magnetic-amplitude.md)。首张星的 (W3) 与全星的 (W7) 给
$$
0<\kappa_M A(0)\tanh^2(a p_0)
 \leq A(a)-A(0)\leq C a^2/M,\qquad
A(0)\leq(1+\kappa_M\tanh^2\beta_c)^{-1}<1. \tag{W8}
$$
因而 $M,q_0$ 固定时，减小 $a$ 可使 $A(0)<A(a)<1$。在这个区间，接回真窗确实提高了截断宿主的远源振幅，但尚未付回删去原键的全部振幅损失。

可以逐个翼对写出精确的二阶系数。$\mathcal I$ 记有限个中心及每个中心上有限多根保留的翼臂，仍用 $b_{cv}$ 表示剥去 $a$ 的臂强。令
$$
K_{\mathcal I}(r)=\frac1{g(r)}\sum_{c\in\mathcal I}\ \sum_{v<w}
 b_{cv}b_{cw}\operatorname{Cov}_{H}
  (\sigma_0\sigma_{r e_1},\sigma_v\sigma_w).
$$
对 $v<w$ 任选固定次序，每对只计一次。先扩大臂的范围、再增加层数，或按任何递增耗尽，定义 $K(r)=\sup_{\mathcal I}K_{\mathcal I}(r)$。全体和存在，并有
$$
\begin{aligned}
&\lim_{a\downarrow0}\sup_{r\geq1}
 \left|\frac{F_{a,\infty}(0,re_1)-H(0,re_1)}{a^2g(r)}-K(r)\right|=0,\\
&A(a)=A(0)+a^2K_*+o(a^2),\qquad
K_*=\lim_{r\to\infty}K(r)=\sup_{\mathcal I}\lim_{r\to\infty}K_{\mathcal I}(r)>0 .
\end{aligned}\tag{W9}
$$

对固定 $\mathcal I$，相对于 $H$ 的权重是 $\prod_c\cosh(a\sum_v b_{cv}\sigma_v)$。分子和分母展开到二次，常数和重复翼端相消，留下 $K_{\mathcal I}(r)$。余项在除以 $g(r)$ 后仍为 $O_{\mathcal I}(a^4)$。确实，有限翼集上的每个偶自旋单项式 $\sigma_U$ 都满足
$$
0\leq\langle\sigma_0\sigma_y\sigma_U\rangle_H/g(r)
\leq H(0,y)/(g(r)\langle\sigma_U\rangle_H)
\leq1/\langle\sigma_U\rangle_H .
$$
第一处上界是 GKS 用于 $\sigma_0\sigma_y\sigma_U$ 与 $\sigma_U$。翼站不在任何被孤立的中心内，穿孔图上的这些站仍由原边连通，故有限个所需的偶矩均严格为正。横向可绕过任一有限方窗，在两个给定有限轴坐标之间只有有限张窗。有限自旋集上解析展开的四次余项在单项式基下仍是 $O_{\mathcal I}(a^4)$。给定有限 $\mathcal I$ 的调后两点除以 $g(r)$ 具有远源极限：在磁振幅证明中只开 $\mathcal I$ 的正臂，其他层只撤键，原来的上界全部适用。于是以上对 $r$ 一致的展开，先固定 $a$ 送远源、再让 $a\downarrow0$，保证 $K_{\mathcal I}(r)$ 自身有极限。

余下的截断在除以 $a^2$ 后也一致。由 (W5)，略去第 $J$ 层及以后的全部正臂，误差除以 $a^2g(r)$ 至多为 $C M^{-1}2^{-J}$。前 $J$ 层只有有限个中心。对已有部分翼臂、只插值补回漏臂的中心，同一单站不等式和 Lebowitz 界给每个中心的误差至多
$C a^2g(r)(\sum_v b_{cv})(\sum_{v\ {\rm 漏臂}}b_{cv})$。这是因为导数的一端必落在漏臂，中心至另一端的相关由全部翼臂展开，最右磁腿使用由 (25) 得到的 (W4) 第二界；两种取向都满足同一估计。对固定的 $J,q_0,\ldots,q_{J-1}$，横向扩大到整面时，这笔误差除以 $a^2g(r)$ 趋零。因而有限 $\mathcal I$ 的二阶系数关于 $r$ 一致地逼近全系数，它们由 GKS 随 $\mathcal I$ 单调。结合 (W8) 得 (W9) 及 $K_*\geq\kappa_M A(0)p_0^2$。这里的 $o(a^2)$ 由固定轨迹的几何耗尽得到，没有假定临界三维模型在均匀加键下可解析。

## 在同一枚星的翼端读出未知体相量

首窗中心的每根横向臂都非零。将 (W9) 中这枚星的两臂贡献除去**已知的** $b_v b_w$，得到确切的宿主磁响应
$$
\Gamma(v,w)=\lim_{r\to\infty}
 \frac{\operatorname{Cov}_{H}(\sigma_0\sigma_{r e_1},\sigma_v\sigma_w)}{g(r)} .
$$
固定 $v,w$ 的极限存在：在同一删图只接这两臂，(W1) 是 $t_vt_w\operatorname{Cov}_H/(1+t_vt_w H(v,w))$，接前、接后的两点除以 $g(r)$ 都有磁振幅极限。$H(v,w)$ 是 $H$ 中的两点。这个诊断可以完全在原定的 (29) 内作各项分解。

在近翼高度 $-M+1$ 取横方窗 $V_L=\{ |u|_\infty\leq L\}$，在远翼高度 $-M-1$ 取横环 $W_L=\{9L\leq |z|_\infty\leq10L\}$。写 $\overline\Gamma_L$ 为对 $v\in V_L,w\in W_L$ 的均匀算术平均（高度隐入站标）。则
$$
\liminf_{L\to\infty}\frac{-\log\overline\Gamma_L}{\log L}=p_* .
\tag{W10}
$$
在待排除分支 $p_*\geq3/2$ 上，实际上 $\overline\Gamma_L=L^{-3/2+o(1)}$ 于全部大 $L$。这是翼端的空间尺度 $L$，远源原距 $r$ 已先送至无穷。真正送入 (W9) 的这组项仍须乘臂因子；它们的和夹在
$\tfrac14 p_0^2 q_0^{22L}|V_L||W_L|\overline\Gamma_L$ 和
$p_0^2 q_0^{9L}|V_L||W_L|\overline\Gamma_L$ 之间。全程未更换尾长或探针位置。

**上界。** 对宿主 $H$ 用 Lebowitz 和 $H(v,r e_1)\leq G(v,r e_1)\leq g(r)$，得
$0\leq\Gamma(v,w)\leq G(0,v)+G(0,w)$。根据 $p_*$ 的定义和原格坐标单调性，任何 $0<\rho<p_*$ 都有 $G(0,v)\leq C_\rho(1+|v|_\infty)^{-\rho}$。已知 $1\leq p_*\leq3/2$，后一个界也由 (CB4) 的原格版本得到。在二维方窗逐环求和给 $\overline\Gamma_L\leq C_\rho L^{-\rho}$。

**下界所需的两根磁腿。** 记 $\chi_P(s)=\sum_{|u|_\infty\leq s}G(0,(0,u))$ 为原模型一张平面上的方窗磁量。原格有 $g(|z|_1)\leq G(0,z)\leq g(|z|_\infty)$。下界可逐对合并坐标证明：点 $(a+b,0,c)$ 与 $(a,b,c)$ 关于整数对角面 $x_1-x_2=a$ 互为镜像，$a,b\geq0$ 时后者与原点同侧，由给定面后的 FKG 和镜像独立性得其两点较大。平面磁量至少按 $\sum_{k\leq s}1/k$ 增长，这是原临界轴下界 $g(k)\geq c/k^2$ 的直接推论。

对每个固定轴向位移 $h$，$G((h,0),(0,u))/G(0,(0,u))\to1$ 当 $|u|_\infty\to\infty$。事实上，将[奇边翻转恒等式 (MA1)](magnetic-amplitude.md)用于偶集 $\{0,(h,0)\}$。Panis 定理 3.1 给对任何远端方向都相同的极限。在轴上取远端，得到 $g(n-h)/g(n)\to1$：$\log g(n)$ 凸且递减、$g(n)\geq c n^{-2}$，故步长对数差趋零。由平面磁量发散，上述定比可对横方窗求和。

删除孔的全部边时，在 Lebowitz 上界中对靠翼站的那一根磁腿先求和。以 $v$ 遍历 $V_s$，对任一删边端点 $z$ 有 $\sum_v G(z,v)\leq\chi_P(s)$。沿轴把间距降到零，再对每个横坐标把求和区间居中，两步都用原格镜面对称和逐坐标单调性。结合 [CB2 中的 $\Theta_M<1/2$](clean-bulk-bound.md) 得
$$
 \sum_{v\in V_s}H(0,v)\geq (1-\Theta_M-o(1))\,\chi_P(s).
$$
另一方面，对每个固定的远翼站 $w=(-M-1,z)$，$G(w,r e_1)/g(r)\to1$，可用轴向上下夹在 $g(r+M+1+|z|_1)$ 与 $g(r)$ 之间。在删边插值中靠近 $r e_1$ 的那一腿仍至多为 $g(r)$，故
$$
\liminf_{r\to\infty}H(w,r e_1)/g(r)\geq1-\beta_c
       \sum_{\{u,u'\}\ {\rm 已删}}[G(w,u)+G(w,u')] .
$$
右端在 $|z|_\infty\to\infty$ 时趋一。确实，足够晚的各层按轴距上盖后由 $C M^{-1}\sum_i d_i^{-3/4}$ 的尾部控制，对 $z$ 一致。任何有限批早期删键只涉及有限站，单项随横距趋零。对 $\sigma_0\sigma_v$ 和 $\sigma_{r e_1}\sigma_w$ 用 GKS，再用 $H(0,r e_1)/g(r)\leq1$ 扣去归一化项。因此对大 $L$ 的所有 $w\in W_L$ 有
$$
\Gamma(v,w)\geq (1-o_L(1))H(0,v)-H(v,w).
$$
这里先按定义取远源极限，再扩大翼环。任一 $v\in V_s,\ s\leq L$ 都有 $H(v,w)\leq g(8L)$。在近翼只计 $V_s$、其余项保留非负下界零，得到
$$
\overline\Gamma_L\geq\frac{|V_s|}{|V_L|}
 \left[\tfrac13 g(2s)-g(8L)\right]
\qquad(L\geq s\ \text{且 }s\text{ 充分大}). \tag{W11}
$$
系数 $1/3$ 来自 $1-\Theta_M>1/2$ 及上述两处趋零量，且 $\chi_P(s)/|V_s|\geq g(2s)$。

取 $s=L$，沿 $L,4L,\ldots$ 迭代。因 $3^h g(2\cdot4^h L)\leq C(3/4)^h/L$，余端消失，得
$$
 g(2L)\leq3\sum_{h=0}^\infty 3^h\overline\Gamma_{4^h L}. \tag{W12}
$$
若 $\overline\Gamma_L$ 的下衰减指数大于 $p_*$，级数右边将至多为 $C L^{-p_*-\epsilon}$，因为 $3<4^{p_*+\epsilon}$。这与 $g$ 单调及 $p_*$ 的定义矛盾。合并上界即得 (W10)。在 $p_*\geq3/2$ 分支，[推论 (CB5)](clean-bulk-bound.md) 给每个 $\epsilon>0$、全部 $s$ 的 $g(2s)\geq c_\epsilon s^{-3/2-\epsilon}$，而 $g(8L)\leq C_\epsilon L^{-3/2+\epsilon}$。在 (W11) 取 $s=\lfloor L^{1-\delta}\rfloor$，先取 $\epsilon$ 小到 $(1-\delta)(3/2+\epsilon)<3/2-\epsilon$，再让 $\delta\downarrow0$，得到所述全尺度结论。

(W12) 还说明已知的次幂增益确实出现在这一个窗内的翼响应中。令 $Y_j=2^{3j/2}\overline\Gamma_{2^j}$，$U_j=2^{3j/2}g(2^j)$。则 $U_{j+1}\leq C\sum_{h\geq0}(3/8)^hY_{j+2h}$。由红外界和 Lebowitz 上界可直接取 $Y_i\leq C2^{i/2}$。当 $j\leq N$ 时，$h>2N$ 部分至多 $C2^{N/2}(3/4)^{2N}$。因此
$$
 \max_{i\leq5N}\log(2+Y_i)\geq c\sqrt{\log N\,\log\log N}-C,
$$
用到的额外输入是[原模型的前缀峰](clean-bulk-bound.md#轴向前缀峰与指定幂环带)。若把宿主的这些双翼响应估到严格越端点，(W10) 表明原体相也就具有同一严格幂增益。已知星形系数把这些响应以正权组装，但固定尾长在远翼环上另有前述的指数权重。

## 保留其他所有真实窗权后的同一检验

以上 $K_*$ 是在全部穿孔的背景上展开总强度时的二次系数。对预先固定的非零 $a$，还可以把求和次序安排为**最后接回首窗中心的这一枚星**。令 $\widehat H$ 为其余所有星和删键全已生效的真实宿主，只有这一枚中心暂时孤立。在它的 (W1) 中定义
$$
\widehat\Gamma(v,w)=\lim_{r\to\infty}
 \frac{\operatorname{Cov}_{\widehat H}
       (\sigma_0\sigma_{r e_1},\sigma_v\sigma_w)}
      {\widehat H(0,r e_1)} .
$$
分母现在也来自真实宿主。该极限仍可用只打开所选两臂的精确公式识别。对 $\widehat H$ 和仅接回这两臂的图，[磁振幅的统一截断](magnetic-amplitude.md)原样成立，因为只是第一层少开部分正键。所以分子、分母所需的振幅极限存在，$\widehat A=\lim_r\widehat H(0,r e_1)/g(r)$ 位于 $[1-\mathcal E,1+\mathcal E]$，其中 $\mathcal E<1/2$。

对同样的 $V_L,W_L$，(W10)–(W12) **全部适用于 $\widehat\Gamma$ 的平均**，包括 $1/3$ 和 $3$ 两个常数。证明中新增的费用只涉及翼与翼之间已能通过其他窗传播的磁量。记 $P_s=\chi_P(s)/|V_s|$，令 $E$ 为所有正臂强的矩阵。对 $s\leq L$ 和任意原站 $z$，$G(z,w)$ 在 $w\in W_L$ 上的均值至多为 $C P_s$。可将整个环带盖以 $O((L/s)^2)$ 个横向平移的 $V_s$，沿轴降距再居中各个横方窗。对 $V_L$ 也有同一估计。由 $\mathcal R=\sum_{n\geq0}(GE)^nG$、(W4) 的右磁腿上盖及 Lebowitz，这就给出 $\widehat\Gamma$ 的平均上界 $C_\rho L^{-\rho}$，任意 $0<\rho<p_*$ 均可。

对下界，把 $\widehat H(v,w)\leq\mathcal R(v,w)$ 分成裸项与至少一次经过正臂的余项。对 $v\in V_s,w\in W_L$ 取双重平均，裸项至多 $g(8L)$。余项至多
$$
 \frac{C P_s}{1-\omega_0}\cdot
 \frac{1}{|V_s|}\sum_{v\in V_s} (GE\mathbf1)(v)=o_s(P_s).
$$
事实上，在固定的近翼高度横向移远，$(GE\mathbf1)(v)\to0$。有限批窗的端点强度是可求和的，原两点横向移远趋零。所有更晚的窗用轴向距离估计，其尾部由 $C aM^{-1}\sum_i d_i^{1/32-1}$ 一致控制，如 (W4) 的证明。这也说明这里的趋零可晚于某一既定的极长翼尾尺度。

正项中 $\widehat H(0,v)\geq H(0,v)$，而远翼的 $\liminf_r\widehat H(w,r e_1)/\widehat H(0,r e_1)\geq(1-o_L(1))/\widehat A$。故在 $V_s\times W_L$ 的平均上，GKS 的正项至少为 $[(1-\Theta_M)/\widehat A-o_s(1)]P_s$。由于 $\Theta_M<1/2$、$\widehat A<3/2$，支付上述 $o_s(P_s)$ 后系数最终仍大于 $1/3$。再用所有其余翼对的真实协方差非负，得到 (W11)；其余迭代和前缀峰证明不变。

这给出**固定非零尾强、所有旧权重在场**时的含义。某个有限翼环的 $\widehat\Gamma$ 平均必为正，且在无界翼宽列上有上述定量下盖。该环上每对臂的 $t_vt_w$ 都严格为正，因此 (W1) 证明即使把这一中心留到最后接入，它仍严格提高远源振幅。剥去已知臂因子后的响应所含的幂信息，恰与未简化三维体相的原指数相同。这里的环宽只用来分解同一枚星，没有为测量改变任何一层的物理耦合。
