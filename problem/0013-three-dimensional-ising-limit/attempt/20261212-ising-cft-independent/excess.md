# 比热的有限部分没有遗漏的接触项

用[分离点型 (2)](point.md)和[压力 (1)](pressure.md)。把实齐次温、磁表 $(\kappa,s)$ 的极限截断矩阵及其格上版本写作
$$
     \mathcal K(z)=
        \begin{pmatrix}E(z)&B(z)\\ B(z)&C(z)\end{pmatrix},
      \qquad
      \mathcal K_R(j)=\begin{pmatrix}E_R(j)&B_R(j)\\ B_R(-j)&C_R(j)\end{pmatrix}.
$$
格上热键取三方向平均。临界热二点为 $K_X$，格上对应为 $K_{0,R}$。矩阵中的 $C$ 始终是实际态的截断磁二点。设
$$
                   \mathcal U=\{(\kappa,s):\ \kappa<0
                                               \ \text{或}\ s\ne0\}.
$$
则有绝对收敛的积分
$$
       \boxed{\quad
          \operatorname{Hess}_{\kappa,s}\Pi_X
                =\int_{\mathbb R^3}
                 \begin{pmatrix}
                   E(z)-\mathbf1_{|z|_\infty\le1}K_X(z)&B(z)\\
                   B(z)&C(z)
                 \end{pmatrix}d^3z
                          \qquad ((\kappa,s)\in\mathcal U).
               \quad}
 \tag{1}
$$
右边左上项在相减以后取绝对值。下面的短距估计也适用于零场降温正相，不要把 (1) 的长距收敛直接带到那里。

## 在格上先消去近距离差

存在 $\eta>0$，使得对全部实参数紧集、$1/R\le h\le1$ 有
$$
      \boxed{\quad
          R^{-3}\sum_{|j|_\infty\le hR}
          \big(|E_R(j)-K_{0,R}(j)|+|B_R(j)|+|C_R(j)|\big)
                         \le C h^\eta .
                   \quad}
 \tag{2}
$$
$B_R,C_R$ 由[有场投影 (1)](strip.md)与磁小盒上盖，逐二幂壳 $r$ 付 $C(r/R)^{3-d-\beta}$ 与 $C(r/R)^{3-2\beta}$。下证热热项。

取两枚起点距 $r=1\vee |j|_\infty$ 的键 $e,f$，先不乘 $\lambda_R$。$r\le cR$，在距起点 $O(R)$ 的一完整盒内，把所有参数插值回零场临界。最终外图任意，比较成全格临界的误差至多 $C p_r p_R$。确实用[双标振荡 (1)](strip.md)于共同内盒的零场临界规格，改变单标均值以重新居中的费用至多 $C p_R^2$。若 $r$ 与 $R$ 可比，直接由单标上盖就够。

热插值中，活动键 $a$ 距较近的一端 $u\le C r$，上盖
$$
           |\langle A_e;A_f;A_a\rangle|\le C p_r p_u^2 .
$$
由各自居中后向三个相离小盒投影，$u$ 在一格截断。若 $a$ 距两端为 $l\gg r$，先将两枚居中标记的乘积投至半宽 $c l$ 的面，减其常数项。再给 $a$ 一枚分开的单标盒，得
$$
           |\langle A_e;A_f;A_a\rangle|\le C p_r p_l^2 .
$$
近端的第一个上盖在 $u\ll r$ 时如直接求和，会损失很大的近邻方差。此时应把 $e,a$ 作为近对，**先**在 $c r$ 处对该对使用同一双标振荡。于是第一个上盖可改为 $C p_u p_r^2$，包括 $u=1$。因此全部热插值代价至多
$$
      \frac C{R^3p_R}
              \left[r^3p_r^3+
                       p_r\sum_{r\le l\le C R} l^3p_l^2\right],
 \tag{3}
$$
$l$ 及以下求和尺度都走二幂。磁插值在近端用[三标 (3)](strip.md)，在远端付 $C p_r p_l g_l$，合计至多
$$
        \frac{C p_r}{R^3g_R}\sum_{1\le l\le C R}l^3 p_l g_l
                             \le C' p_r p_R .
$$
插值时把有限支撑改动作为**整个宿主**的指数倾斜，取真实宿主的累积量，内盒外部边际会随插值改变。只有最后变到共同内盒规格时才直接比较任意边界的混合。无需对无穷体积的温度参数求导。

乘 $\lambda_R^2$ 后，直径 $r$ 一壳的体元至多 $C (r/R)^3$。其中 $p_r p_R$ 项付 $C(r/R)^{3-d}$。(3) 中首项付 $C(r/R)^{6-3d}$，余项至多
$$
          C (r/R)^{3-d}\sum_{r\le l\le CR}(l/R)^{3-2d}
                                  \le C'(r/R)^{6-3d}.
$$
使用[输入 (2)](input.md)中放大过的 $3/2<d<2$。所有指数严格为正，证 (2)。尤其 (2) 覆盖起点重合以及同一键的重复，未把最小壳归入未知余项。

## 传递

在 $\mathcal U$ 上，每个固定 $R$ 的压的二阶导数为
$$
                R^{-3}\sum_j
                    [\mathcal K_R(j)-
                \mathbf1_{|j|_\infty\le R} K_{0,R}(j)e_t e_t^t],
               \qquad e_t=(1,0)^t.
$$
这由[正场联合展开](propagate.md)或[升温展开](gas.md)的均匀表导数求和得到。先在一逐渐放大的盒中取导数，再除以体积。在体积边界附近按局部导数界，可忽略该层，远作用的尾则按树长求和。升温展开中改过基点的二次项须换回 (1) 的临界扣除。格距极限用[压力解析性](pressure.md#离开相变集合)传递左侧。[分离点型 (2)–(3)](point.md)传递右侧的固定正距壳及全部远尾，(2) 给近零的一致可积，证 (1)。

由此在 $K_X$ 局部可积的分支，取
$$
        \Pi_X^{\rm int}(\kappa,s)=
            \Pi_X(\kappa,s)+\tfrac12\kappa^2
                      \int_{|z|_\infty\le1} K_X(z)\,d^3z .
 \tag{4}
$$
其 Hessian 正好等于整份去心矩阵的积分。按[换尺 (1)](anomaly.md)，(4) 在整条轨道上满足齐次变换，无额外二次项。即使有[微观接触白噪声](contact.md)，其对格上真二阶导数和临界短扣除的贡献也恰好一致。若 $K_X$ 不可积，不能把 (1) 左上格的两项拆开，(2) 仍给出无歧义的有限部分。
