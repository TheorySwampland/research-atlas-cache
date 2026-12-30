# 从格点正场读出唯一性

**状态。** [Ising I](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/main/research/ising-i-lean/output/README.md) 的已有结论给出[严格滑动幂](direct-power.md)。只用三条统计力学界、反射正性与每条切线的场论重建，存在[保留格点反射正性的多极限自旋反例](direct-barrier.md)。放松格点正性而保留切线的次二次磁压上盖，仍有[不含独立高斯分量的反例](direct-response.md)。下文给出一个额外原格条件的充要判据。临界最近邻模型是否满足这个条件仍未证明。上述推导均为纸面结果。

与[早先的正压判据](../../20261214-absolute-magnetization/work/pressure.md)及[两个计数门槛](../../20261214-absolute-magnetization/work/pressure-count.md)相比，每个尺度只加**一张二值外场表**。表上恰有 $\lfloor R^3\rfloor$ 个站受场，各站强度相同。只看这张表里的分块磁化，不改变背景、不做第二次倾斜、不引入齐次正场的极限。所需的稀释操作完全确定。另一路从[同剂量奇镜比较](direct-mirror.md)进入，[同路正序](direct-walk.md)将需要控制的项压到一份零场路径律内。

## 单表判据

令 $Q=(-1/2,1/2)^3$。固定 $p\in C_c^\infty(Q)$ 非负非零。对实 $R\to\infty$ 写

$$
 M_R(f)=R^{-3}\sum_x f(x/R)\sigma_x,\qquad Z_R=\|M_R(p)\|_2,\qquad \Phi_R=M_R/Z_R .
$$

记 $\mathrm C$ 为 $\Phi_R$ 有全弱极限。由 Ising I 的紧性、矩界与每个非零非负窗的严格正极限方差，可以在等价命题中改用任一固定非零非负 Schwartz 窗的方差单位。

取一列 $0\le f_j\le1$ 的非零 $C_c^\infty(Q)$ 函数，$j\ge1$，由一份对该类一致稠密的可数集构成，每个成员出现无穷次，且含有 $p/\|p\|_\infty$。令

$$
 b_j=2^{-j-4},\qquad z_j=2^{j^2}e_1,\qquad g_j(x)=f_j(x-z_j).
$$

按下节取有限站集 $A_{R,j}$，近似 $b_jg_j$。只用 $1\le j\le k(R)$，其中 $k(R)\to\infty$ 可任意慢。以稀疏站集 $A_{R,*}$ 补足总数，写 $A_R$ 为这些不交集的并。未列入的 $A_{R,j}$ 视为空集。对大 $R$ 取唯一 $h_R>0$ 使

$$
 h_R E_{h_R1_{A_R}}\sum_{x\in A_R}\sigma_x=1 .
$$

这里 $E_{h1_A}$ 表示用 $\exp(h\sum_{x\in A}\sigma_x)$ 倾斜零场无限体积临界态，再归一。记

$$
 c_R(j)=h_R E_{h_R1_{A_R}}\sum_{x\in A_{R,j}}\sigma_x .
$$

各数非负，计入 $*$ 后和为一。

**命题。** $\mathrm C$ 等价于对每两个固定正整数 $i,j$ 有

$$
 \liminf_{R,T\to\infty}
 [c_R(i)-c_T(i)] [c_R(j)-c_T(j)]\ge0 .                         \tag{1}
$$

也可只在 $R/T\to\infty,\ T\to\infty$ 时检验。换言之，一旦 $\mathrm C$ 失败，就有两块，沿同一对尺度列出现一块严格上升、另一块严格下降，两差都不趋零。这里不要求各对尺度遵循同一方向。

## 原格上的确定性取整

[严格滑动幂](direct-power.md)中 $G(x)\asymp q(1+|x|)$，$Z_R^2\asymp q(R)$，

$$
 C^{-1}(r/R)^{p_+}\le q(R)/q(r)\le C(r/R)^{p_-},\qquad
 1<p_-<p_+<3/2,\qquad 1\le r\le R .                              \tag{2}
$$

本页只用 $p_->0,\ p_+<2$。对 $v_x=b_jg_j(x/R)$，沿第一坐标每条线将奇偶位置分开。依次从左向右累计 $v_x$，将累积和向下取整。每一次整数增加时选取该站，得 $A_{R,j}$。记 $e_x=1_{A_{R,j}}(x)-v_x$。沿每条奇偶子线每段之和的绝对值不超过一。由 $v_x\le b_j$，

$$
 |A_{R,j}|\le b_j(R+1)^3,\qquad \sum_j |A_{R,j}|\le (R+1)^3/16 .
$$

给定任一 $y$，沿每条奇偶子线，$G(x-y)$ 在 $x_1\ge y_1$ 及 $x_1\le y_1$ 两侧均随距离非增。确实相差两个格距的比较可用中间的站面反射，即 [MMS 源码](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/main/research/nonzero-qft/output/NonGaussianQFT/Mirror/MMS.lean) 用于轴向单调性的 `siteMirrorComparison.coordinate`，其余两坐标任取。故逐线分部求和，

$$
 \sup_y\left|\sum_x e_x G(x-y)\right|
 \le C \sup_{y'}\sum_{x'\in\mathbb Z^2\cap R(-1/2,1/2)^2}
                   q(1+|x'-y'|)\le C R^2 q(R).
$$

最后一步对距离 $\le R$ 的部分用 $p_+<2$ 按二进环求和，余项用单调性。由 $\sum|e_x|\le2b_j(R+1)^3$，得到

$$
 \left\|Y_{R,j}-b_j\Phi_R(g_j)\right\|_2^2\le C b_j/R,\qquad
             Y_{R,j}=(R^3Z_R)^{-1}\sum_{x\in A_{R,j}}\sigma_x .    \tag{3}
$$

这对列入的所有 $j$ 一致成立。特别地 $\|\Phi_R(g_j)\|_2\le C$，因为仅需在边长 $R$ 的立方上求和，任一行和至多 $C R^3q(R)$。于是 $\|Y_{R,j}\|_2\le C\sqrt{b_j}$。

补足至 $\lfloor R^3\rfloor$ 个站时，可从所有已选站右方沿第一坐标每隔 $\lceil R^2\rceil$ 个格距取一个新站，第一枚也与旧站相隔至少该距离。由 (2)，

$$
  \|Y_{R,*}\|_2^2\le C\big[R^{-3}/q(R)+q(R^2)/q(R)\big]\to0 .
$$

若希望减小直径，也可把新站放在边长 $O(RL)$、步长 $L$ 的正方格上，$L\to\infty$ 任意慢，再令该盒与旧站不交。每行除对角外的和至多 $C R^3 q(RL)$，由 (2) 也有同一消失结论。

## 外场单位与分块极限

写 $Y_R=\sum_jY_{R,j}+Y_{R,*}$。它的二阶矩一致有界，且由第一块和正关联有正下界。沿任一 $\Phi_R\Rightarrow\Phi$ 的列，(3) 及可和的 $\sqrt{b_j}$ 尾界给出共同收敛

$$
 (Y_R,Y_{R,1},Y_{R,2},\ldots)\ \Longrightarrow\
 (Y,b_1\Phi(g_1),b_2\Phi(g_2),\ldots),\qquad
 Y=\sum_{j\ge1} b_j\Phi(g_j)
$$

其中右边级数依 $L^2$ 收敛。所有总和及分量均为零场非负系数线性型，Wick 上盖给 $\log E e^{tV}\le t^2 E V^2/2$，从而指数矩和每一固定阶导数在实紧区间上一致收敛。

记 $L_R(t)=\log E e^{tY_R}$。外场单位方程为 $t_R L_R'(t_R)=1$，$t_R=h_R R^3Z_R$。由对称性与严格凸性，左边从零严格递增。并且

$$
 \log(1+t^2 E Y_R^2/2)\le L_R(t)\le t L_R'(t)\le L_R(2t)\le 2t^2 E Y_R^2 .
$$

故 $t_R$ 存在唯一，且留在正紧段。沿所选子列 $t_R\to t_\Phi$，后者由 $Y$ 的同一方程唯一决定。写 $X=t_\Phi\Phi$，$U=\sum b_jX(g_j)$，有

$$
 c_R(j)\longrightarrow c_\Phi(j)
  =b_j\,\frac{E[X(g_j)e^U]}{E e^U},\qquad
 \sum_{j\ge1}c_\Phi(j)=1 .                                         \tag{4}
$$

由正关联，各分量非负。最后等式也可由 $c_R(j)\le C\sqrt{b_j}$ 与 $c_R(*)\to0$ 得到。此处只需 Cauchy 不等式和指数矩上盖。

若 $\mathrm C$ 成立，(4) 立即给 (1)。反过来，任选两条切线 $\Phi,\widetilde\Phi$，可令逼近它们的半径列交错增长，且 $R/T\to\infty$。由 (1) 两个极限向量的坐标差不能同时有正有负，由和均为一得逐坐标相同。

## 一张表读出全部局部矩

固定 $j$，令 $V=X(g_j)$，$W=\sum_{i\ne j} b_iX(g_i)$。由非负窗的正关联及 (2)，

$$
 0\le\operatorname{Cov}(V,W)
 \le C\sum_{i\ne j}b_i |z_i-z_j|^{-p_-}
 \le C e^{-c j^2}.
$$

此处每一项在固定的两块上先取原格极限，再对正系数求和。$V,W$ 共同正关联，因为有限个非负线性型在格点上正关联，可沿依律和 $L^2$ 极限传递有界连续递增测试。对实 Lipschitz 函数 $F,H$，

$$
 |\operatorname{Cov}(F(V),H(W))|
 \le \operatorname{Lip}(F)\operatorname{Lip}(H)\operatorname{Cov}(V,W).
$$

确实 $\operatorname{Lip}(F)x\pm F(x)$ 递增，先固定一个递增测试得一边的界，再把 $H$ 写成两个递增函数之差，二者之和为 $\operatorname{Lip}(H)x$。无界测试可先截断再取 $L^2$ 极限。

将 $V,W$ 分别截到 $[-j,j]$ 后，$e^{b_j V}, V e^{b_j V},e^W$ 作为各自的函数有 $Ce^{Cj}$ 的 Lipschitz 上盖。去掉截断的 $L^2$ 误差由统一的亚高斯尾界至多 $Ce^{-c j^2}$。因此 (4) 的分子和分母均可将 $e^W$ 独立取期望，误差至多 $Ce^{-c' j^2}$。分母均至少一，由平移不变性，

$$
 \frac{c_\Phi(j)}{b_j}
 =\left.\frac{d}{ds}\log E e^{sX(f_j)}\right|_{s=b_j}
         +O(e^{-c'j^2}).                                          \tag{5}
$$

对另一枚切线也有同式。固定可数族中的某个 $f$，沿 $f_j=f$ 的无穷子列，两边导数之差为 $o(b_j^N)$，对每个 $N$ 成立。两函数在零点解析。若 Taylor 系数有首个不同项，便与此估计矛盾。故 $X(f)$ 与 $\widetilde X(f)$ 的全部矩相同，矩母函数存在于整个实轴，进而同律。

取 $f=p/\|p\|_\infty$ 得 $t_\Phi=t_{\widetilde\Phi}$。由一致稠密和二阶矩上盖，任意非负光滑紧支于 $Q$ 的窗均有相同的边缘律。对非负线性组合极化，得到任意此类窗的混合矩。任意实紧支光滑窗可写成两枚非负窗之差，故 $\Phi,\widetilde\Phi$ 在 $Q$ 上同律。

## 返回全空间

以上说明**所有切线**限制到 $Q$ 都为同一律。任取有限组紧支光滑窗 $f$，固定充分大 $D>1$ 使 $f_D(x)=f(Dx)$ 及 $p_D$ 均支在 $Q$ 内。原格恒等式

$$
                    \Phi_R(f)=\frac{\Phi_{DR}(f_D)}{\|\Phi_{DR}(p_D)\|_2}
$$

把问题归到 $Q$ 上。分母的所有聚点相同且严格正，分子联合律也只有一个聚点。由 Schwartz 连续性、紧性及测试边缘对场律的决定性，得到 $\mathrm C$。这避免了从某一对切线的局部相等直接宣称全空间相等。

## 缺口

正关联给出同一格距内磁化对外场的单调性。式 (1) 则要比较两个不同格距，且各自只用一份经过同样规则定标的外场。已有的[坐标间距比较](../../20261211-c4-01-dilation-order/gauge/layer.md)控制未定标的拉开操作，尚未给出 (1)。[自旋反例](direct-barrier.md)也说明需要用到额外的真实 Ising 条件。
