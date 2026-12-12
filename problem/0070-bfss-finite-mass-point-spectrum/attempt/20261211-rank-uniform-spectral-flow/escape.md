# 对秩有数量控制的波长逃逸

取任意 $N\ge2$ 和 $H\ge2$。有绝对常数 $C>1$，使得对 $0<q,\delta\le (2H)^{-C^N}$，
\[
 \boxed{\qquad
 \left\|\mathbf1_{\{qr\le H\}}\,
       \mathbf1_{\{|h_N-q^2|\le\delta q^2\}}\right\|\le H^{-1}.
 \qquad} \tag{1}
\]
这是对整个物理谱带的估计。在固定秩趋零时，它蕴含[波长逃逸 (15)](threshold.md#波长逃逸) 中带符号准模的结论。这里重做证明，将真分层的 $L^2$ 紧性改成有常数控制的局部频率估计；还用正能 Clifford 作用消去中心原点。未使用内部算符的低能常数或零模唯一性。常数 $C$ 没有优化。

## 第一部分　避开原点的环

令 $y=q x,\ t=q^{3/2}$，$D$ 为[内禀切片](tube.md#尺度和结论) 的一个固定实单位超荷。先取 $\|f\|\le1$ 及 $\|(D-p)f\|\le e\le1$，$p=\pm1$。要证明
\[
 \|\mathbf1_{\{H^{-1}\le |y|\le H\}}f\|\le H^{-1}
 \quad\text{若}\quad t,e\le (2H)^{-C^N}. \tag{2}
\]
常数 $C$ 在各结论中可逐次增大。

### 逼近同时对角形

记 $\Delta(y)^2=\sum_{i<j}\|[y_i,y_j]\|_{\rm HS}^2$。在 $|y|\le L$，$L\ge1$，有
\[
 \|\mathbf1_{\{|y|\le L\}}\Delta f\|\le (CNL)^C t . \tag{3}
\]
取 $2L$ 截断后用 $D^2$ 的四次势 $t^{-4}\Delta^2/2$ 和 Yukawa 下界即得。由[九维近对易构造](reduction.md#九维联合的版本)，存在同时对角化的无迹组 $Y$，满足
$|y-Y|\le C N^{3/2}\sqrt{\Delta(y)}$。因此在给定球内不能以误差 $\sigma\le1$ 达成此种逼近的范数至多 $(CNL/\sigma)^C t$。所有下述集合均可在有界闭集取投影来检验可测性。

令 $\mathcal E_k(L,d,\sigma)$ 表示存在这样的 $Y$，满足 $|Y|\le L$、$|y-Y|\le\sigma$，并有 $k$ 个联合本征点两两距离至少 $d$。此处 $0<d\le1$。令
\[
 B\ge \exp(N^2),\qquad L,\ d^{-1},\ \epsilon^{-1}\le B,\qquad
 L\ge1,\quad 0<\epsilon\le1 .
\]
对 $2\le k\le N$，证明
\[
 \boxed{\quad
 \|\mathbf1_{\mathcal E_k(L,d,\sigma)} f\|\le\epsilon
 \quad\text{若}\quad \sigma,t,e\le B^{-C_1^{\,N-k+1}}
 \quad} \tag{4}
\]
其中 $C_1$ 为充分大的绝对常数。$\mathcal E_{N+1}$ 为空。按 $k$ 从大到小归纳。

### 两个几何观察

以下各参数可按次序选取。取本层[中心估计 (1)](center.md#碰撞集以外的局部方程) 的目标区为 $|c|\le4L,\rho\ge d/4$，给定所需精度 $\eta>0$。取得 $T>8L$、$a<d/12$ 以及可接受的方程误差 $e_*>0$。再按[内禀切片](tube.md#尺度和结论) 取 $s$ 很小，使 $P\sqrt s\le e_*/4$。可要求 $s$ 对 $a/T$ 和 $N^{-1}$ 的任意事先固定的正幂都充分小。取
\[
 d'=\frac{s}{1000N},\qquad L'=4T .
\]
以下理想对角形的误差一律要求 $\sigma\ll d'$。由 (3) 可将 $\sigma$ 改为任意需要的更小精度，付相应的坏集范数；在 (4) 的证明中直接选一个满足下一层要求的共同精度，并只增大事件的允许误差到此精度。

* 若 $y\in\mathcal E_k(L,d,\sigma)$ 且不在 $\mathcal E_{k+1}(L',d',\sigma)$，则 $Y$ 的每个联合本征点都在所选 $k$ 点之一的 $d'$ 邻域中。把每组替换成组内平均，所得 $k$ 块中心无迹、范数至多 $L$、两两距离至少 $d-2d'$，与 $y$ 的距离至多 $\sigma+2\sqrt N d'$。由[几何覆盖](tube.md#几何与重数)，$y$ 属于某一相应的 $\mathcal I_s(4L,d/4)$。
* 在某一 $k$ 块切片的 $\mathcal B_s$ 中，除去在 $|y|\le 3T$ 不能逼近到精度 $\sigma$ 的部分，必有 $y\in\mathcal E_{k+1}(L',d',\sigma)$。事实上在该切片中 $|y-c|\le4s$。写 $P_i$ 为块投影，$Y$ 的联合本征对为 $(\lambda_j,v_j)$，则
\[
  \sum_{i,j}|c_i-\lambda_j|^2\|P_i v_j\|^2
                  = |c-Y|^2\le25s^2 .
\]
每个 $\lambda_j$ 在且只在一个中心的 $5s$ 邻域中，且每个中心都被用到。若没有 $k+1$ 个相距至少 $d'$ 的点，则同组直径小于 $d'$。令 $\mu_i$ 为每组中一个代表。对 $P_i(Y-\mu_i)P_i$，同组部分全部块合计的 Hilbert–Schmidt 范数至多 $\sqrt N d'$，异组部分至多
\[
 C T\sum_{i,j\ \mathrm{异组}}\|P_i v_j\|^2\le C T s^2/a^2 .
\]
后式用 $\|P_i v_j v_j^* P_i\|_{\rm HS}=\|P_i v_j\|^2$。故 $|u|\le \sigma+\sqrt N d'+C T s^2/a^2<s$，与 $\mathcal B_s$ 冲突。此步使用块对角压缩后的二次误差，仅用 $|Y-c|\le 5s$ 无法得出矛盾。

### 完成归纳

选 $\eta=\epsilon/(10\cdot 2^N)$。按[参数选择](center.md#参数选择) 可用 $B$ 的固定次幂控制 $T,a^{-1},e_*^{-1}$，使方程误差至多 $e_*$ 时的中心局部范数至多 $\eta$。按上文使 $s^{-1}$ 仍至多 $B$ 的固定次幂。选下一层目标 $\epsilon'$ 使
\[
  \epsilon'\le\min(\epsilon/4,s e_* /(8C_2)),
\]
$C_2\ge1$ 为[切片 (2)](tube.md#尺度和结论) 的截断常数。取 $B'=B^{C_3}$，固定的 $C_3$ 足以支配 $L',1/d',1/\epsilon'$ 及本层所需全部正参数和倒数。令本层实际使用的对角逼近精度为
\[
 \sigma_*=(B')^{-C_1^{\,N-k}},
\]
包括 $k=N$ 的情形。增大 $C_3$ 保证 $\sigma_*\ll d'$。在 (4) 中 $\sigma\le \sigma_*$，所以可用 $\sigma_*$ 代替 $\sigma$。按归纳假设，$\mathcal E_{k+1}(L',d',\sigma_*)$ 上的范数至多 $\epsilon'$。由 (3)，只需
$t\le\epsilon'(\sigma_* /(C N T))^{C}$ 即可使另一坏集范数至多 $\epsilon'$。只要 $C_1$ 大于固定倍数的 $C_3$，(4) 的参数要求就同时保证这个条件、下一层 $e,t$ 要求、本层 $P_s t\le\min(e_*/4,\eta)$、切片成立条件及 $e\le e_*/4$。这说明常数的选择没有循环。

第二个几何观察给 $\|\mathbf1_{\mathcal B_s} f\|\le 2\epsilon'$。由 (2) 的切片估计，中心方程误差至多 $e_*$。故每一个 $\mathcal I_s(4L,d/4)$ 上的范数至多 $2\eta$。有序块大小列表总数至多 $2^{N-1}$，几何切片已包括全部规范像。第一个观察给出总范数至多 $\epsilon'+2^N\eta\le\epsilon$，证得 (4)。

在 $H^{-1}\le |y|\le H$ 上，若逼近精度远小于 $1/H$，则 $|Y|\in[1/(2H),2H]$。由于迹零，至少有两个联合本征点距离不小于 $1/(2\sqrt N H)$。在 (4) 用 $k=2,\ L=2H,\ d=1/(2\sqrt N H),\ \epsilon=1/(2H)$，取 $B=\exp(N^2)(4H)^2$。对角逼近取 (4) 允许的精度上端，按 (3) 再将 $t$ 减到该端点的一个固定次幂乘 $(CNH)^{-C}$ 即得 (2)。因 $N^2\le C^N$，损失可吸收入 (2) 的 $C$ 中。

## 第二部分　不留中心原点的质量

回到未伸缩坐标。令 $J=J^{\rm ph}_{12}$，$P_{\rm hi}=\mathbf1_{\{|J|\ge2\}}$。首先有一个和秩无关的角动量 Hardy 界
\[
 \boxed{\quad
 \|r^{-1}P_{\rm hi} u\|\le \sqrt2\,\|h_N^{1/2}P_{\rm hi}u\| .
 \quad} \tag{5}
\]
事实上，对权为 $m$ 的 $J$ 本征列，取[反对易式 (5)](rotation.md#核心恒等式) 中 $a_1=a_2=1$，其余为 $-2/7$。令 $w=(r^2+\ell^2)^{-1}$。以 $wu$ 与 $\{Q_\alpha,B_\alpha\}u$ 配对并在十六行上平均。$\|B_\alpha(x)\|\le r/\sqrt2$、$\|[Q_\alpha,w]\|\le |\nabla w|/\sqrt2$、$r|\nabla w|\le 2w$ 给出
\[
 (|m|-1)\|w^{1/2}u\|^2\le
            \sqrt2\,\|w^{1/2}u\|\|h_N^{1/2}u\| .
\]
先在投影到 $m$ 的光滑紧支撑核心上作此计算，旋转投影保持核心且与 $h_N$ 对易。闭包、$\ell\downarrow0$ 及各权正交即得 (5)。它并未声称零模正交补整体具有相同 Hardy 常数。

令 $\Pi=\mathbf1_{\{|h_N-q^2|\le\delta q^2\}}$。其上取 $\Gamma_\alpha=Q_\alpha h_N^{-1/2}$。按单个超荷的符号分解 $\Pi$ 中的任意单位列，两分量在伸缩变量中分别满足 (2) 的前提，$e\le 2\delta$。故任给 $H_1\ge2$，只要 $q,\delta\le(2H_1)^{-C^N}$，有
\[
 \|\mathbf1_{\{H_1^{-1}\le qr\le H_1\}}\Pi\|\le 2/H_1 . \tag{6}
\]
前提中的常数已吸收固定倍数。

取 $0<\beta<1/4$，令 $\chi$ 为 $qr\le\beta$ 上为一、$qr\ge 2\beta$ 为零的固定轮廓截断，$0\le\chi\le1$。取 $H_1^{-1}\le\beta$，置 $A=\Pi\chi\Pi$，作为 $\operatorname{Ran}\Pi$ 上的算符。因为 $A$ 与 $P_{\rm hi}$ 对易，
\[
 \|P_{\rm hi} A\|\le C\beta^2
\]
由 (5) 及 $h_N\le2q^2$ 得出。另一方面，在窗上 $\|\Gamma_\alpha-q^{-1}Q_\alpha\|\le2\delta$。故 (6) **在截断导数两侧**都可用，给出
\[
 \|[\Gamma_\alpha,A]\|\le C(\delta+\beta^{-1}H_1^{-2}). \tag{7}
\]
它使原点质量不能只藏在低旋转权的正能伙伴上。

具体地，写 $\Gamma_I$ 为任意子集的有序积，定义
\[
 B_0=2^{-16}\sum_I \Gamma_I^* P_{\rm hi}\Gamma_I .
\]
在整个窗上，
\[
 B_0\ge 256^{-1} I .
\]
这是[旋转分解 (4)](rotation.md#算符与空间) 的同一 Clifford 代数事实，允许任意重数。$\operatorname{Ran}\Pi=\mathcal F\otimes V$，$J=R_{12}\otimes I+I\otimes T_{12}$，可先在旋转有限型核心验证再指数化。等价地，物理旋转乘以 $R$ 旋转的逆保持所有 $\Gamma_\alpha$，因此作用在乘数空间。平均共轭是对 $\mathcal F$ 的归一化偏迹，因其结果与全部 $\Gamma_\alpha$ 对易且保持偏迹。$R_{12}$ 的谱含 $2,-2$ 各一次，对 $T_{12}$ 的任意谱值至少有一个选择使和的绝对值不小于二。于是
\[
 \|A\|\le 256\|B_0 A\|
        \le C(\beta^2+\delta+\beta^{-1}H_1^{-2}),
\]
最后一步将 $A$ 逐次交换过至多十六个 Clifford 生成元，用 (7)。此处不能未经交换就在带权质量中用偏迹下界。

先取 $\beta=c/H$，$c$ 为充分小的绝对正常数。再取 $H_1=(C H)^2$ 充分大。由最后一式和 (6)，
\[
 \|\mathbf1_{\{qr\le H\}}\Pi\|^2\le
 \|A\|+4/H_1^2\le H^{-2} .
\]
在 (1) 中增大常数即可保证全部参数条件，证毕。该结论给出缩窄的正能谱带上向波长之外的定量逃逸。它本身容许全部质量留在更远的区间。
