# 只给出差路径后的漂移与关联预算

采用[正鞅稿](martingale.md)，保留其 $H,U,c,C$ 等记号。以下给一份不需要优化的测试以及相应的控制问题。若尺度历史反复可分辨，则任何候选控制都须付至少成比例的累计费用。与[配平时钟][clock]不同，本页不按先前的报告改变观测系数。

## 在初始时间选一枚标签

固定两层共同观测终时 $T>0$。用 $A_s,B_s$ 表两层的原观测，$\mathcal F_s$ 为联合路径资料，$\mathcal D_s$ 只给出 $D_u=A_u-B_u$，$0\le u\le s$。这里 $D_s$ 没有除以 $s$。外站取[正鞅稿末节](martingale.md)的各自一枚单站。两层均使用同一个 $w$，只保留 $w_i>0$ 的位置。写
$$
 \pi_i^j=\frac{w_i c^j_i(0)}{h_j},\qquad
 R_{i,s}^j=\frac{H^j_{s,i}+(T-s)U^j_{s,i}}{T c_i^j(0)},
               \qquad j=X,Y .
$$
$c_i^j(0)>0$。由正鞅稿 (1)，
$$
       R_{i,s}^j=E[R_{i,T}^j\mid\mathcal F_s],\qquad
       d R_{i,s}^j=\frac{T-s}{T c_i^j(0)}\,dU_{s,i}^j .               \tag{1}
$$
故可先以 $\pi^j$ 选标签 $i$，再按 $R_{i,T}^j$ 倾斜两层观测的路径。记只给出 $i,\mathcal D_T$ 后的概率为 $\mathbf P,\mathbf Q$，分别对应 $j=X,Y$。投到 $i,D_T$ 的两份律恰为[正鞅稿 (5)](martingale.md)，并且
$$
       J_T\ \ge\ 1-\|\mathbf P-\mathbf Q\|_{\rm TV}
                    \ \ge\ \tfrac12 \mathcal A_T^2,
       \qquad \mathcal A_T=\int\sqrt{d\mathbf P\,d\mathbf Q}.         \tag{2}
$$
第一步是投影缩小总变差。第二步用小者和大者的平方根作 Cauchy。

## 只需过滤一对差路径

为书写漂移，取单层任一固定方向 $i$，定义向量
$$
    G_{i,s}=\nabla c_i(Y_s)+\sum_l H_{s,l}\nabla C_{il}(Y_s),
     \qquad
    r_{i,s}=\frac{(T-s) G_{i,s}}{H_{s,i}+(T-s)U_{s,i}} .              \tag{3}
$$
$G_{i,s}$ 是 $U_{s,i}$ 的鞅系数。$R_{i,s}$ 的对数鞅系数为 $r_{i,s}$，有限表上有界。具体地，若 $X_a$ 取 $\pm q_a$，则
$$
                   |(r_{i,s})_a|\le 4q_a .                          \tag{4}
$$
每一项 $\partial_a C_{il}$ 都是两份后验同背景副本的协方差表示的导数。用分歧 FK 簇，
$\operatorname{Cov}(\sigma_i,\sigma_l)=2\Pr(i,l\text{在同一分歧簇})$。共同实场只施加在一致域。对实场 $y_a$ 求导，事件权乘上 $X_a+X_a'-2m_a$，其绝对值至多 $4q_a$。外站所在的 $c_i$ 也一样，因此由 $H\ge0$ 得 $|(G_{i,s})_a|\le4q_a U_{s,i}$。可先在有限宿主求该不等式再取极限。有限表还允许直接用 FKG 比较，给任意一个自旋附加二值实场时，其余两个自旋的协方差作为该自旋后验正概率的函数等于两份条件协方差的线性插值加一个非负常数乘 $p(1-p)$，同样给有界对数导数。

在原生成律下令 $m_s^X=m^X(A_s), m_s^Y=m^Y(B_s)$。定义适应于差路径的两漂移
$$
 \begin{aligned}
 b^X_{i,s}&=
   \frac{E[R^X_{i,s}(m_s^X-m_s^Y+r^X_{i,s})\mid\mathcal D_s]}
        {E[R^X_{i,s}\mid\mathcal D_s]},\\
 b^Y_{i,s}&=
   \frac{E[R^Y_{i,s}(m_s^X-m_s^Y-r^Y_{i,s})\mid\mathcal D_s]}
        {E[R^Y_{i,s}\mid\mathcal D_s]} .
 \end{aligned}                                                       \tag{5}
$$
在 $\mathbf P$ 给定标签 $i$ 时，$D$ 有漂移 $b^X_i$，噪声协方差速率 $2I$，$\mathbf Q$ 时用 $b^Y_i$。事实上按 (1) 对原有两份创新作 Girsanov，只改变被选那一份的漂移，再用 Bayes 公式取到差路径的可预测投影，二次变差不变。所有漂移在固定有限表上有界。即使两层原先独立，条件在同一差路径后两次取的隐藏路径条件律也不同，不能只将 (5) 化为 $r^X+r^Y$。

## 平均漂移的单一实验

令
$$
     Z_0=\sum_i\sqrt{\pi_i^X\pi_i^Y},\qquad
     \pi_i^0=Z_0^{-1}\sqrt{\pi_i^X\pi_i^Y},\qquad
     b_i^0=\tfrac12(b_i^X+b_i^Y).
$$
以 $\pi^0$ 选标签，给该标签按 $b_i^0$ 和噪声协方差速率 $2I$ 生成差路径，记为 $\mathbf R^0$。路径漂移用对 Wiener 测度的指数变换定义。则
$$
 \boxed{\quad
     \mathcal A_T=Z_0 E_{\mathbf R^0}
             \exp\!\left[-\frac1{16}
               \int_0^T |b^X_{i,s}-b^Y_{i,s}|^2ds\right].
 \quad}                                                             \tag{6}
$$
确实对噪声协方差速率 $2I$ 的 Wiener 律，漂移 $b$ 的对数密度为 $\int b\cdot dD/2-\int |b|^2ds/4$。两份取平均并提出 $b^0$ 的密度就给 (6)。相同网格时，交换两层再同时翻号保持差路径和初始律，将两种倾斜互换，所以两漂移相同。

更一般地，取标签分布 $\lambda$，在各标签让路径按漂移 $v$ 生成，记为 $\mathbf R$。对有界适应漂移有
$$
 \begin{aligned}
 -\log (\mathcal A_T/Z_0) \le
     D(\lambda\Vert\pi^0)+
     E_{\mathbf R}\int_0^T
          \left(\frac{|v-b_i^0|^2}4+
                       \frac{|b_i^X-b_i^Y|^2}{16}\right)ds .          \tag{7}
 \end{aligned}
$$
这是对 (6) 换律后用 Jensen，第一项和第一个积分恰为 $D(\mathbf R\Vert\mathbf R^0)$。若允许一般有限熵路径律，用相对熵代替前两项再取下确界即等号，极小律按 (6) 中的指数倾斜。

## 从历史上盖读出必要耗散

按[正鞅稿 (7)](martingale.md)选 $T$，则 $Z_0\ge c>0$，因为每一层的标签质量均可比于 $w_i/\sum w_i$，由[弱键 (6)](contact.md)中的外站距离和二点上下盖即得。由 (2) 和该稿的历史上盖，
$$
 \boxed{\quad
       -\log(\mathcal A_T/Z_0)
                 \ge c_\epsilon H_\epsilon(R,k)-C_\epsilon .
 \quad}                                                             \tag{8}
$$
所以 (7) 右边的**任何**控制也有这个下盖。若能给出固定倍率 $2,3$ 各一条无界列上有界的控制费用，再在某列 $R$ 上给出 $\limsup_{k\to\infty}$ 为 $o(\log R)$ 的费用，即得 C。只要求沿某个选取的 $T$ 达成，$T$ 可随 $R,k$ 改变。这个累计上盖仍缺。

[innovation]: ../20261211-tangent-uniqueness/box/innovation.md
[clock]: ../20261211-tangent-uniqueness/transport/dynamics-clock.md
