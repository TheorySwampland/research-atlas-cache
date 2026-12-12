# 不预置尺度律的磁、热短距展开

沿用[临界算子](operator.md)和[类空乘积 (1)](spacelike.md)的候选输入。令 $a,b\in\{\sigma,\epsilon\}$，乘积为奇时 $k=\sigma$，为偶时 $k=\epsilon$。写 $w_\sigma=M,w_\epsilon=P$，分别是磁、热欧氏二点的正平方根。以下 $\|\cdot\|_s=\|e^{-sH}(\cdot)e^{-sH}\|$。对 $r>0$ 取时间零面的 $x_\pm=\pm r e_1/2$，
$$
  F_{ab}(r)=\Phi_a(x_-)\Phi_b(x_+),\qquad
  G_{ab}(r)=\langle\Omega,F_{ab}(r)\Omega\rangle
            =\mathbf1_{a=b} w_a(r)^2 .
$$
令 $S_{abk}$ 为分离欧氏三点。则系数
$$
     C_{ab}^k(r)=\lim_{|y|\to\infty}
                    \frac{S_{abk}(x_-,x_+,y)}{w_k(|y|)^2}
 \tag{1}
$$
存在，且有
$$
 \boxed{\begin{aligned}
     |C_{ab}^k(r)|&\le C\,w_a(r)w_b(r)/w_k(r),\\
  \| F_{ab}(r)-G_{ab}(r)1-C_{ab}^k(r)\Phi_k(0)\|_s
     &\le C w_a(r)w_b(r)\frac{w_k(s)}{w_k(r)}
                           (r/s)^\zeta,\qquad s\ge C_0 r .
 \end{aligned}}
 \tag{2}
$$
某个统一 $\zeta>0$。特别在固定能带上，$\sigma\sigma-G_{\sigma\sigma}1$ 除以 $C_{\sigma\sigma}^{\epsilon}(r)$ 后按算子范数收敛到能量点型。这里两份涉及磁场的系数满足
$$
       C_{\sigma\sigma}^{\epsilon}(r)\asymp M(r)^2/P(r),\qquad
       C_{\sigma\epsilon}^{\sigma}(r)
         = C_{\epsilon\sigma}^{\sigma}(r)\asymp P(r).
 \tag{3}
$$
它们严格为正。第二式的严格下盖另用[临界外键比较 (1)](cell.md)，其它结论只用临界磁、热秩一等输入。不声称 $C_{\epsilon\epsilon}^{\epsilon}$ 非零。

## 先压到共同壳

先在[两份有界近似](spacelike.md#两种有界近似)上做证明，宽 $\rho\ll r$。在格上给出相距 $r$ 的两个中心周围半径 $c r$ 小盒的共同外部。两枚条件投影范数分别至多 $C w_a(r),C w_b(r)$，意为在格距极限的上极限中有此界。每一项对任意外部资料成立。故整对在半径 $2r$ 的一张壳上投影后有上界 $C w_a(r)w_b(r)$。半径 $\rho$ 固定传递前的常数用原格单位 $u_R g_{rR},\lambda_R p_{rR}$。往外测试保留此前投影，不取两个点的未投影绝对一阶矩。

按 $k$ 的奇偶性，用 t16v 的[有号磁首项 (2)](../20261211-tangent-uniqueness/higher/signed.md)或[热秩一 (1)](../20261211-tangent-uniqueness/thermal/rank.md)于此壳。令 $L_k$ 为相应格荷，按磁点 $u_R\sigma_o$ 或热键 $Y_{R,e}$ 的荷等于一归一。它不因内函数对壳作条件投影而改变，因定义用任意远的探针。壳上的取值绝对值至多 $C w_a(r)w_b(r)/w_k(r)$。在物理半径 $s$ 外配对时，去均值和首项后的误差至多
$$
           C w_a(r)w_b(r)\,(w_k(s)/w_k(r))(r/s)^\zeta
                                      E|\text{外部测试}| .
 \tag{4}
$$
这先是格上的不等式，右侧各尺度用上段的格上单位。

## 确定系数

取距中心 $D\gg r$ 的单个 $k$ 标作外部探针。可取格磁点或近邻热键。它先在自己半径 $D/10$ 的盒投影，所以在 (4) 中只付 $C w_k(D)$。以该标与中心标准标的二点作分母，绝对误差至多
$$
                   C \frac{w_a(r) w_b(r)}{w_k(r)}(r/D)^\zeta .
 \tag{5}
$$
内对的近似半径送零时，其分离配对及均值有极限，见[正间隙点型](operator.md#正能量间隙的点型)。可先把外点用有界近似在其自身小盒中替换，再将各近似依次撤去，所有误差在各自的投影成本后有正幂。磁点在任意方向上的条件连续模用[面迹 (6)](../20261211-tangent-uniqueness/fk/trace.md)。各固定分离点取极限后，任意两枚满足距离下界 $D$ 的远端比值之差均至多 (5) 的两倍，故存在 (1)。这也给出未知荷在先格距后 $\rho$ 的极限，分离核的欧氏对称性给其径向性及 $a,b$ 交换对称。用两端为平面磁迹函数的乘积作 (4) 的外部测试，由 Cauchy 取 $E|\text{外部测试}|\le\|\xi\|\,\|\eta\|$，再用[类空乘积](spacelike.md)，即得 (2) 的算子范数式。无须逐个选取依赖两端向量的子列。

同一证明给分离的欧氏观测版。若两点沿任意欧氏方向分开，且其它读数都在半径 $s$ 外，可对后者先在各自缓冲内投影。余项为 (4) 乘这些外读数的投影上盖。对实时间的一般严格类空分离，取两点的中点和固有距离 $r$，由[推进换间隙](spacelike.md)得同一估计，常数对紧类空方向集一致。

## 严格下盖

对 $\sigma\sigma$，原格的[两点热荷 (4)](../20261211-tangent-uniqueness/thermal/charge.md)直接给 (3) 第一式。确实用裸格磁点的内对，在两处先投影后作同样的 (4)–(5)，其极限由分离配对决定，所以同一个 $C_{\sigma\sigma}^{\epsilon}$ 也是裸格磁对的归一化热荷极限。

对 $\sigma\epsilon$，平移使能量位于 $o$，近磁点 $x$ 距它 $r$ 且在坐标轴上，远磁点 $y$ 距中心 $D\gg r$。在格上取半宽 $(1-\delta)r R$ 的临界盒，$x,y$ 都在外部。沿轴在内区取 $a,b$，$a$ 离 $x$ 约 $2\delta r R$，$b$ 是其关于中心的镜像。由磁幂和反射比较，先取 $\delta$ 充分小，有
$$
       G(x,a)G(y,b)-G(x,b)G(y,a)\ \ge\ c q_{rR} q_{DR}.
$$
这里 $a$ 可在任意固定严格内区，常数允许依赖 $\delta$。故由[行列式](cell.md#行列式的来源)与[临界有序热差 (1)](../20261211-conformal-locality/thermal-seam/thermal.md)，
$$
           \operatorname{Cov}(\sigma_x\sigma_y,A_e)
                  \ge c p_{rR} q_{DR},\qquad e\text{ 自中心出发}.
$$
要用的内区分离磁对比较取自同一上游的 (5) 后。归一化后，先传格距再送 $D\to\infty$，得第二式。$M(r)^2/P(r)\le C r^\gamma$ 于 $r\le1$，因此第一式给的是磁乘积减真空后在能量型拓扑中趋零的正次幂量级。
