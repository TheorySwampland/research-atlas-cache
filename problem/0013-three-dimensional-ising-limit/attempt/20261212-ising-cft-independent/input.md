# 格点、切线和本端采用的输入

以下主文限定于三维单位最近邻铁磁 Ising，精确临界、零场、无限体积自由态 $\mathbb P$。写 $R=1/a\to\infty$，格盒用最大范数，实半径取整且至少为一。$q_s=\mathbb E\sigma_0\sigma_{\lfloor s\rfloor e_1}$，$g_s=\sqrt{q_s}$。$p_s=P(1,s)$ 见[两端乘积 (1)–(2)](../20261211-tangent-uniqueness/thermal/product.md)，即两个副本的一致域与分歧域由相邻两点各出一枚异域实臂到半径 $s$ 的概率除以 $q_1$，小尺度按该文约定。$p_s,g_s$ 取固定倍径可比的版本。$e=(i,i+e_j)$，$1\le j\le3$，每条键只计一次，$\varepsilon_e=\sigma_i\sigma_{i+e_j}-\mathbb E\sigma_i\sigma_{i+e_j}$。

## 证明所需的量词

下表所引 t16v 正文均可按本仓提交 176765b9 读取。这是上游候选包。下文把它们当作明确输入，未对这些文稿整链复核。

1. **局部条件估计**。存在统一常数 $A,C$。中心化、仅依赖半径 $r$ 盒内自旋的 $U$ 投影至同心半径 $l\ge Ar$ 盒外的自旋，满足
   $$
   \|\mathbb E[U\mid\mathcal F_{\rm out,l}]\|_\infty
      \le C\,\mathbb E|U|
      \begin{cases}p_l/p_r& U\ \text{偶},\\g_l/g_r& U\ \text{奇}.\end{cases}
   \tag{1}
   $$
   奇偶指全部自旋同时反号。对一般内读数的绝对值有条件一阶矩上界 $C\mathbb E|U|$。分别用[偶混合 (2)](../20261211-tangent-uniqueness/thermal/even.md)、[准乘 (2)](../20261211-tangent-uniqueness/thermal/product.md)及[图样混合 (4)](../20261211-tangent-uniqueness/fk/mixing.md)和其全正臂前提。特别地，分开的两个小盒可各自先投影到各自的缓冲面，给定共同外部时两盒独立。这里及以后用到的独立性只限最近邻 Gibbs 规格。
2. **滑动幂**。可固定 $1/2<\alpha\le\beta<3/4$、$3/2<d<2$ 使所有 $1\le s\le l$ 满足
   $$
       c(s/l)^\beta\le g_l/g_s\le C(s/l)^\alpha,\qquad
       c(s/l)^d\le p_l/p_s\le C(q_l/q_s)(s/l)^\gamma
       \quad(\gamma>0).
   \tag{2}
   $$
   来自[磁幂 (2)](../20261211-tangent-uniqueness/rigidity/upper.md)、[热下界 (1)](../20261211-tangent-uniqueness/scale/boundary.md)和[偶融合 (3)](../20261211-tangent-uniqueness/thermal/even.md)。可放大 $d$。其中 $d$ 只是一致上指数。既未假设 $d<3/2$，也未假设任何精确临界指数存在。
3. **磁切线及热单位**。用题面探针的方差单位 $u_R\asymp g_R^{-1}$，或任意可比正单位。写
   $$
   X_R(f)=R^{-3}\sum_i u_R\sigma_i f(i/R),\qquad
   \lambda_R=L(X_R(\phi)^2)\asymp 1/p_R,\qquad
   Y_{R,e}=\lambda_R\varepsilon_e .
   \tag{3}
   $$
   $\phi$ 是全篇固定的非负光滑紧支概率窗，可取径向。$L$ 是[热秩一 (1)–(3)](../20261211-tangent-uniqueness/thermal/rank.md)的线性泛函，近邻自旋积上取一。见[热荷 (1)–(6)](../20261211-tangent-uniqueness/thermal/charge.md)。与格胞积分版本相差的磁窗为 $O_f(1/R)$，磁矩用绝对权和 Wick 上盖，热单位的相对误差由热秩一 (2) 得同阶。沿一条实际原格序列假定 $X_R$ 在 $\mathcal S'$ 弱收敛且全部混合矩收敛至 $X$。
4. **分离插入**。热位置互异，磁窗不受此限制。对任意固定磁窗单项式 $F$，有连续核
   $$
     J_X(z_1,\ldots,z_n;F)
       =\lim_R\mathbb E\left[F(X_R)\prod_iY_{R,e_i}\right]
       =\lim_{h\downarrow0}\mathbb E\left[F(X)\prod_i V_h(z_i)\right],
   \quad
     V_h(z)=\frac{X(\phi_{h,z})^2-\mathbb EX(\phi_{h,z})^2}
                     {\Lambda_X(X(\phi_{h,z})^2)} .
   \tag{4}
   $$
   此处 $\phi_{h,z}=h^{-3}\phi((\cdot-z)/h)$，$\Lambda_X$ 用[热荷 (1)](../20261211-tangent-uniqueness/thermal/charge.md)的远端比值，键起点除以 $R$ 趋于 $z_i$。见[分离插入 (1)](../20261211-tangent-uniqueness/thermal/insertion.md)，对紧支光滑窗和互异点紧集一致，方向无关。该稿同样证明用特征指数或实磁指数。下文先取单项式。记 $K_X(z)=J_X(0,z;1)$，$z\ne0$。由[两端乘积 (1)](../20261211-tangent-uniqueness/thermal/product.md)，$K_X(z)>0$，且对 $0<h\le1$、$|z|\asymp h$，
   $$
       K_X(z)^{1/2}\asymp\limsup_R p_{hR}/p_R
            \asymp\liminf_R p_{hR}/p_R\lesssim h^{-d}.
   \tag{5}
   $$
   这里 $R$ 只在取到 $X$ 的序列上走，比较常数与 $h$ 无关，无需比例本身有极限。平移不变性来自 (4)。若 $X$ 欧氏不变，径向 $\phi$ 使这些插入随所有点、磁窗的共同欧氏变换协变。

## 范围与先例

[热级数 (4)–(10)](../20261211-tangent-uniqueness/scale/thermal-series.md)用至多五个标签成组，扣除到五阶，给小复圆盘。[白噪声分支 (1)–(5)](../20261211-tangent-uniqueness/scale/energy.md)给热场按自身方差归一的两支，不能推出 $K_X$ 局部可积。[平面整函数 (2)–(3)](../20261211-conformal-locality/choice/seam/entire.md)（7c230337）保留了有根森林计数的阶乘余量。本端用 (2) 中严格小于二的指数，在三维体中仅收缩热对，处理任意多、可重叠的磁窗，并另证扣除后的分母严格正。

[A、B 及同列正窗加强的证据](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/result.md#lean)给出可选定的同一原格序列、磁单位及非高斯 OS 见证。上列热输入和滑动一致界各自保留候选状态。把本端结论用到那一列时也需这些输入。这里没有用一次存在量词把任意给定的另一条切线换成该见证。
