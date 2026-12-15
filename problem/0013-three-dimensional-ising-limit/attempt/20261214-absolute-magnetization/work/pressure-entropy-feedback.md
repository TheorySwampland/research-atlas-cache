# 截断协方差的正反馈区间

本篇取有限零场铁磁 Ising 图，在一组活动站施正场 $H=h\cdot\sigma$。记 $Z=E_0 e^H$，$m=E_h\sigma$，$\Gamma=\operatorname{Cov}_h(\sigma,\sigma)$，$G=\Gamma_0$，$P=h\cdot m$。令
$$
           J(h)=P-\log Z,\qquad F(h)=\nabla J(h)=\Gamma h .
$$
$J$ 是[固定倾斜相对熵](pressure-entropy.md)。假定各活动站在同一正键连通分量，否则先分量分开。[熵的尖锐凸序稿 (8)](pressure-entropy-order.md)已经给出固定熵下 $D_\rho\Gamma_h h=\alpha h$ 的唯一正方向。本篇改成暂时固定 $\alpha$，证明场本身在一段熵区间内对增键逐项保序，然后回到固定熵的主特征值。

## 两份零场自旋的分歧集

对任意 $h\ge0$，
$$
 \begin{aligned}
    Z^2\Gamma_h&\succeq G,\qquad
                 Z^2\Gamma_h(i,k)\ge G(i,k),\\
    \nabla^2 J(h)&\succeq (1-2P)\Gamma_h,\qquad
                 \partial_k F_i\ge(1-2P)\Gamma_h(i,k).              \tag{1}
 \end{aligned}
$$
令 $K_{ab}$ 为任一边的无量纲耦合，活动站内外均可。固定场求导时还有
$$
    \partial_{K_{ab}} F_i
             \ge (1-2P)\operatorname{Cov}_h(\sigma_i,\sigma_a\sigma_b).
                                                                        \tag{2}
$$
右边协方差由 GKS 非负。

取零场两独立副本，写 $U_i=(\sigma_i+\sigma'_i)/2$，$V_i=(\sigma_i-\sigma'_i)/2$。给定分歧集 $D=\{i:\sigma_i\ne\sigma'_i\}$，$V$ 在 $D$ 上和 $U$ 在补集上是独立的零场铁磁自旋，键各加倍，离开对应集合则取零。由副本恒等式，
$$
 \begin{aligned}
        Z^2\Gamma_h(i,k)&=2E_0^{\otimes2}[V_i V_k e^{2h\cdot U}],\\
        Z^2\operatorname{Cov}_h(\sigma_i,\sigma_a\sigma_b)
          &=2E_0^{\otimes2}[V_i(V_a U_b+U_a V_b)e^{2h\cdot U}] .
 \end{aligned}                                                     \tag{3}
$$
第一式关于 $h$ 的各阶 Taylor 系数矩阵都逐项非负并半正定。给定 $D$ 后，它们是 $V$ 的零场二点矩阵乘 $U$ 上一个非负的自旋积期望及正常数。零次项为 $G$。第二式的所有系数也非负，且只含奇次项。沿射线求导并用 $h\cdot\nabla \log Z^2=2P$，再用
$$
 \nabla^2 J=\Gamma_h+(h\cdot\nabla)\Gamma_h,\qquad
 \partial_{K_{ab}}F_i
           =(h\cdot\nabla)\operatorname{Cov}_h(\sigma_i,\sigma_a\sigma_b),
$$
得 (1)–(2)。特别在[熵稿 (6)](pressure-entropy.md)的下盖中可把常数三删掉，且 (1) 第一式的矩阵下盖也允许带号窗。上盖 $\Gamma_h\preceq G$ 则来自[有号 GHS 矩阵比较](pressure-current.md#插层时的第三累积量)。

## 反馈解及其线性化

给 $\rho_i>0$，$\alpha>0$，置
$$
       B_0=\lambda_{\max}(D_{\sqrt\rho}G D_{\sqrt\rho}),\qquad
       \mathcal F_\alpha(h)=J(h)-\tfrac\alpha2\sum_i h_i^2/\rho_i.
$$
当且仅当 $\alpha<B_0$，有唯一正解
$$
                         \alpha h=D_\rho F(h),                     \tag{4}
$$
它也是 $\mathcal F_\alpha$ 在 $h\ge0$ 上的唯一最大点。其余情形最大点为零。

证明在 $h>0$ 上，
$$
        \nabla^2 J(h)\preceq\Gamma_h
                   \preceq D_{F(h)/h} .                            \tag{5}
$$
第一步是上述有号 GHS，第二步按 $\Gamma_h(i,k)\ge0$ 作平方差。第二步在非径向严格，因正键连接使所有截断二点严格正，这里也可用 (1)。径向上第一步严格，由通常 GHS 及 $\kappa_{3,h}(\sigma_i,\sigma_i,\sigma_i)=-2m_i(1-m_i^2)<0$。故 $J(\sqrt y)$ 关于各站平方严格凹，减去线性项仍然如此。$J(h)$ 在有限图上有界，因为倾斜相对熵不超过负的最小零场构型概率的对数。若非零最大点有缺失站，补一小正场的一阶收益由 $\Gamma_h h$ 严格正给出，故不可能。零附近 $J(h)=h^\top G h/2+O(|h|^4)$，全局 $J(h)\le h^\top G h/2$，于非零处严格，由射线 GHS 得到。这给出门槛及唯一性。正解处
$$
                M=\alpha D_{1/\rho}-\nabla^2 J(h)\succ0            \tag{6}
$$
由 (4)–(5) 即得。因此正支光滑，跨门槛连续，后者也可由最大点唯一及紧性取得。

## 对增键与增权逐站保序

在 $P\le1/2$ 的正解处，(1) 使 $M$ 非对角元非正，所以 $M^{-1}$ 逐项非负。例如取 $s>\|M\|$，对 $I-M/s$ 作 Neumann 展开即可。对活动站权及原图的键同时作微分，
$$
       M\,\delta h
       = \alpha D_{h/\rho^2}\delta\rho
         +\sum_{ab}\delta K_{ab}\,\partial_{K_{ab}} F(h)
         - D_{1/\rho} h\,\delta\alpha.                              \tag{7}
$$
由 (2)，增加 $\rho$、增加任意铁磁键、减小 $\alpha$ 均使解逐站不减，磁化也由 GKS 不减。

在两端间以连续单调路径实行上述改动，若终点解满足 $P<1/2$，则整段都有此序。事实上在含终点的 $P<1/2$ 区段上，$P=h\cdot m$ 自身也沿路不减，向前追溯时不可能从边界 $1/2$ 进入该区段。若遇门槛则更早均为零，因为 $B_0$ 沿增键或增权不减。整个证明只要求正支的活动站维持连通，端点可用极限放宽。

## 固定熵后主特征值的比较

令 $\lambda_\diamond>0$ 满足 $\lambda_\diamond\tanh\lambda_\diamond=1/2$，置 $c_\diamond=1/2-\log\cosh\lambda_\diamond$。给 $0<c<c_\diamond$，记 $\alpha_c(\rho)$ 为[熵稿的反馈特征值 (8)](pressure-entropy-order.md#纯截断协方差反馈)，即 (4) 上满足 $J(h)=c$ 的 $\alpha$。按[对称倾斜的界 (4)](pressure-entropy.md)，对应 $P\le p_c<1/2$。有
$$
    \boxed{\quad
       \frac{B_0}{\cosh^2\lambda_c}\le\alpha_c(\rho)\le B_0,\qquad
       \alpha_c(\rho)\ \text{对增键和增权均不减}.
       \quad}                                                       \tag{8}
$$
上、下盖直接用 (1)、(5)，因为 $D_{\sqrt\rho}\Gamma_h D_{\sqrt\rho}$ 以 $D_{1/\sqrt\rho}h$ 为正特征向量。沿固定图的正支，(6) 给
$$
       \frac d{d\alpha}J(h_\alpha)
             =-\alpha(D_{1/\rho}h_\alpha)^\top
                      M^{-1}(D_{1/\rho}h_\alpha)<0 .                 \tag{9}
$$
现在先在终图取 $\alpha=\alpha_c$，保持它固定向初图回溯。由 (7) 场和磁化沿正方向均不减。$J$ 对场逐项不减，因为 $F\ge0$。固定场增键也使 $J$ 不减。确实
$$
       \partial_{K_{ab}}J
       =(h\cdot\nabla-1)(E_h\sigma_a\sigma_b-G(a,b))
       \ge(1-P)(E_h\sigma_a\sigma_b-G(a,b)).
$$
最后一步因为 $Z(E_h\sigma_a\sigma_b-G(a,b))$ 按零场 GKS 的展开只有非负系数，次数至少二。沿此路 $P<1/2$，故初图在相同 $\alpha$ 下的 $J\le c$。由 (9) 得初图 $\alpha_c$ 不大于终图。由连续性 (8) 延至 $c=c_\diamond$。

还可把它与平方单位的变分值精确联系。在正支上 $s=\sum h_i^2/\rho_i$，由 (4) 得 $dJ=\alpha\,ds/2$，故
$$
        \frac1{\Theta_c^{\rm ent}(\rho)}
                   =2\int_0^c \frac{du}{\alpha_u(\rho)} .            \tag{10}
$$
零端 $s\to0$ 由 (1) 或小场展开给出。(10) 本身在 $0<c<\log2$ 上成立。

## 逐站结论不能越过该阈值

仅有两枚正耦合自旋时，(3) 给 $Z^2\Gamma_h(1,2)=G(1,2)$，因为两站都在分歧集时没有剩余的场项。因此
$$
              \partial_2 F_1=(1-2P)\Gamma_h(1,2).
$$
给 $P>1/2$ 的正场，取 $\rho_i=h_i/F_i(h)$、$\alpha=1$ 使它成为反馈解。此时 $M_{12}>0$，故 $M^{-1}_{12}<0$，增大 $\rho_2$ 使第一站的场严格减小。给定 $c_\diamond<c<\log2$，可取两枚极强耦合自旋以等正场调至 $J=c$。耦合趋无穷时退化成单自旋，$P\to p_c>1/2$，所以反例在该熵值下也存在。这里改动 $\rho_2$ 时固定的是 $\alpha$。

同样，增键时的逐站方向也能反过来。取 $h_1$ 固定、$h_2>0$ 足够小，使 $h_1\tanh h_1>1/2$。由 (3)，$Z^2\operatorname{Cov}_h(\sigma_1,\sigma_1\sigma_2)$ 是与场无关的正常数乘 $\sinh(2h_2)$，交换两站也成立。于是 $\partial_{K_{12}} F_1$ 的符号为 $2h_2\coth(2h_2)-2P$ 的符号，$\partial_{K_{12}} F_2$ 的符号为 $2h_1\coth(2h_1)-2P$ 的符号。令 $h_2\downarrow0$，因 $P\to h_1\tanh h_1$，前者严格负，后者严格正。故 (7) 的第一行给 $dh_1/dK_{12}<0$。这两例只表明逐站正反馈区间尖锐，不声称 (8) 的固定熵特征值在更高水平失去保序。

(8) 比较的是同一站表上的增键和增权。把不同格距的表嵌回同一图通常同时含有增减，尚未得到这种改动下的特征值顺序。
