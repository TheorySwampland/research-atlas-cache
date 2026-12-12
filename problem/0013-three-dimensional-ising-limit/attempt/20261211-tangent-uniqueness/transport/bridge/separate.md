# 高斯替换可先保留两份旧表

采用 [skeleton 的一次复制 (1)–(11)](../skeleton/decision.md)与[逐槽投影 (1)–(7)](../skeleton/projection.md)的候选前提。这里只改动证明中生成高斯试验前的旧表观测。最终费用的允许函数仍只读逐站和。此改动使两层的输入 Gram 矩阵从起点就对角，可直接在单标起点用到[双权投影](../skeleton/projection.md)。

## 允许校准叶

固定 $0<\theta_X,\theta_Y\le1$。每标每层只读一枚二值叶，条件均值为 $\theta_X\sigma_i$ 或 $\theta_Y\tau_{ki}$。给定真实两格后叶之间独立，$\theta_i=1$ 即真站。令
$$
          \ell_X^0=\ell_X/\theta_X,\qquad
          \ell_Y^0=\ell_Y/\theta_Y,\qquad
          \lambda_0=\lambda\,\theta_Y/\theta_X .
$$
$\ell_X,\ell_Y$ 是两层原站单位的磁荷，先平均掉私有叶噪声及另一层。对于固定旧表 $E$，令 $D_l=A_l+B_l$ 为叶和，$\bar D$ 为平均。写
$$
       \mathfrak J_E^0(a,b)=\inf_g
            \{a\,\ell_X^0(g(D))+b\,\ell_Y^0(\bar D-g(D))\},
                                                                    \tag{1}
$$
其中 $g,\bar D-g$ 都逐标递增，$g(0)=0$。这就是各层用归一磁荷后的[费用对偶](../skeleton/decision.md)。有限表的微分流表示按同一证明，只需把两份无穷远端的倾斜分别除以 $\theta_X,\theta_Y$，可先将叶作为原图上的额外铁磁边。初始单对叶有 $\mathfrak J_0^0(a,b)=\min(a,b)$，因为任一单标叶的边际都是公平符号，两份归一磁荷对和表作用相同。

## 证明中增加的资料

在一次规则复制中，给位置 $l$ 的旧表仪器取为整张 $(A,B)$，两层分开。其零场边际 $\nu=\nu_X\otimes\nu_Y$。令 $F_X(A),F_Y(B)$ 为这两张各自完整的叶表关于**原站磁荷**的分数。即 $E_\nu[F_i g]=\ell_i(g)$，对全表函数成立。用
$$
     J_0=E_\nu FF^{\mathsf T}
       =\operatorname{diag}(E F_X^2,E F_Y^2),\qquad
     A_R=\sqrt N J_0^{1/2}\operatorname{diag}(b_R,b_{kR})
$$
作高斯替换。这里 $N$ 为复制数。即使旧表只有一对，$J_0=\operatorname{diag}(\theta_X^2,\theta_Y^2)$ 也是正定的。

对任一新表允许函数 $g'$，代入这些完整报告时先逐标取和。于第 $l$ 个位置，其余输入固定，令
$$
       g_l(d)=N[g'(d,D_{-l})-g'(0,D_{-l})].
$$
$g_l$ 仍是 (1) 的允许函数，$\xi_l=\ell_X^0(g_l)$，$\zeta_l=\ell_Y^0(\bar D-g_l)$。在[一次复制稿 (4)](../skeleton/decision.md)中对完整报告使用指数族，给第 $i$ 层信号方向求导再归一时，得到的恰是 $E_\nu[F_i g_l]/\theta_i$。$g_l$ 只通过和表依赖本位置，所以这些积分与使用和表的分数完全相同。$|g_l|\le2$，该稿 (5) 的统一二阶界及全部有号标记替换原样适用。实际表的正关联可在两层叶图上使用，增加有限叶不改其它原格边际。

在[逐槽投影稿 (5)–(6)](../skeleton/projection.md)中相应的第零槽列现在是
$$
        A_X^0=A_X/\theta_X,\qquad
        A_Y^0=A_Y/(\lambda_R\theta_Y),\qquad
        \lambda_R=b_{kR}/b_R.
$$
确实 $\ell_i^0(g_l)=N E_\nu[F_i(Y_l)g'(D)\mid Y_{-l}]/\theta_i$，$Y_l$ 表本位置完整报告。这仍给不同位置上全部标号与位置槽的对称性。用费用权 $a,b$ 时，正交投影的法向是 $a A_X^0-b A_Y^0$，所以切向两列幅度比换成
$$
              r=\lambda_R\theta_Y a/(\theta_X b).                  \tag{2}
$$
该稿的标记差张量用的是两份原归一场 $X_R,X_{kR}$，只在配比 $r$ 处变化。逐标应用 (1) 时两种密度可以依赖整份高斯报告，因 $\xi_l,\zeta_l$ 在每个固定其余输入下已由 (1) 控制。这里没有把可读原站分量加入 $g'$ 的允许输入。

## 从起点即有共同条件数

单标起步，先取复制强度比 $\delta$，以后均为 $1+\delta$。每次在替换前都取两份完整叶表，所以各自的分数只读本层。在逐次大半径极限中，输入矩阵 $H_i=A_R^{\mathsf T}A_R$ 从
$$
     H_1=\delta\operatorname{diag}(\theta_X^2,\lambda^2\theta_Y^2)
$$
开始，后续按 $H_{i+1}=(1+\delta)\mathcal G(H_i)$。这里的 $\mathcal G$ 对对角输入就是两份各自的一层分数迭代，由[整表替换的磁荷二次型](../skeleton/gram-table.md)分别传递。故 $H_i$ 全为对角，按[比值稿](ratio.md#两枚真标就可得到正定初始矩阵)的逆矩阵归纳有 $c\delta I\preceq H_i\preceq C\delta I$。在 $O(\delta^{-1}\log(1/\delta))$ 步后，$H_i/\delta$ 一致趋于 $\operatorname{diag}(1/d_X,1/d_Y)$。

因而以 $\lambda_0$ 代替 $\lambda$，对每一步都可用[比值稿 (3)](ratio.md)及其指数误差版。第一行的旧表和新表费用均取 (1)，加性误差中的常数可依赖固定叶强度。这个做法只用于证明下盖，实际最优费用仍是在原来给出的两份叶表上计算。特别是 $\theta_X=\theta_Y=1$ 时，无须额外的原站种子来取得满秩。若所用报告仅是未分层的和，则该报告本身的磁荷 Gram 仍可能为秩一，两种 Gram 不可混同。
