# 同一份白噪声下，原格只看一枚自旋的磁化符号

ising-04，Lacia。沿用 [格上检验](grid.md)、[有限组独立性](family.md) 和 [逐对强余项](contact.md) 的候选前提。本页给单站版本。精确临界、零场、三维最近邻单位耦合、无限体积自由态均不变。实场只用于从同一先验计算后验读数。证明不需要 07 端的指数屏蔽、慢漂移或 [强偏置极限](bias.md#一道偏置为正的环带)。会用到 09 端的实场三阶界。

## 原格判据

用 [格上稿 (1)](grid.md) 的 $A_R,\ell_R,B_{R,j},Q_L$。在正整数 $R$ 上任定一列正整数 $L_R\to\infty$。共用同一份标准白噪声 $W$，对任意物理位置 $x$，定义
$$
 \begin{aligned}
    H_{R,j}&=\frac{R^3}{A_R} W(\mathbf1_{B_{R,j}})
                       \mathbf1_{\{B_{R,j}\subset Q_{2L_R}\}},\\
    Z_R(x)&=\operatorname{sgn}\,
           E_\nu\left[\sigma_{\lfloor R x\rfloor}
                                      e^{\sum_j H_{R,j}\sigma_j}\right].
 \end{aligned}
$$
每个 $R$ 只用有限个实场。乘数为正归一化的配分函数可略，故 $Z_R$ 就是单站磁化的符号。$\operatorname{sgn}0$ 取零不影响结论。以下的概率只对 $W$ 计算。

固定任意 $m\ge1$、互异的 $x_1,\ldots,x_m\in\mathbb R^3$，取任意含至少一个 $-1$ 的表 $\epsilon\in\{-1,1\}^m$。则有
$$
 \boxed{\quad
   \text{Comparator C}\quad\Longleftrightarrow\quad
   \lim_{N\to\infty}\ \sup_{\substack{R\ge N\\ S\ge NR}}
       \Pr\{ Z_R(x_j) Z_S(x_j)=\epsilon_j\ (1\le j\le m)\}=0 .
 \quad}                                                             \tag{1}
$$
右端可取 $m=1,x_1=0,\epsilon_1=-1$，则只问同一枚宏观原点处两种分辨率的单站符号是否对齐。也允许将 $N R$ 换成任意预定的有限下界 $\Phi(N,R)\ge R+1$。若 C 失败，则可取**同一列** $R,S$ 使每个上述有限位置表的每种同异号组合在极限都有正概率，位置和表在取极限前任意固定。尚无直接的原格对齐估计。

## 固定位置的格极限

沿任一给出磁切线 $X$ 的方差定标列，有对固定 $x$ 和每个有限 $p$，
$$
               \frac{R^3}{A_R}
                     \langle\sigma_{\lfloor R x\rfloor}\rangle_{R,L_R}
                       \longrightarrow m_X(x;W)
                                     \quad\text{在 }L^p(W).         \tag{2}
$$
右侧为 [连续版本](family.md#空间连续性)，左侧用上述实场下的普通归一化磁化。先证位置替换的一致误差。取光滑非负概率窗 $\rho_{\epsilon,x}$，支在 $x$ 附近半宽 $\epsilon$ 盒内。把站点换成以该窗作格胞平均的磁读数。令 $s\gg\epsilon$，撤去 $x$ 附近半宽 $s$ 盒内的报告，取整胞以便分隔。站点和平均磁化的变化在任意固定 $L^p$ 中各至多 $C_p s^{3/2-2\beta}$，由 [有限组稿 (2)](family.md#空间连续性) 的格上揭示估计。

撤去后，把这两枚真读数之差先在无场内盒中投影到半宽 $3\epsilon$ 的分隔面，记投影为 $F$。它中心化，且由全正臂
$\|F\|_\infty\le C g_{\epsilon R}/g_R$。两读数的原格磁系数完全相同，因为各站远端磁系数相同且格胞平均权的总和为一。投影不改磁系数，因任一足够远的自旋都可在投影后配对。于是 [有号投影 (2)](../../20261211-tangent-uniqueness/higher/signed.md) 对 $F$ 和半宽 $s$ 外的任意非负权，除以外权期望后，给出两份条件均值的差至多
$$
        C\frac{g_{\epsilon R}}{g_R}
          \frac{g_{sR}}{g_{\epsilon R}}
             (\epsilon/s)^\xi
            \ \le\ C s^{-\beta}(\epsilon/s)^\xi
$$
其中 $\xi>0$。这个内投影避免直接给单站支付 $1/g_R$ 的代价，亦无需格奇偶类之间的一步差分。在固定 $s,\epsilon$ 而 $R,L_R$ 充分大时估计成立。

取 $s=\epsilon^a$，$0<a<\xi/(\beta+\xi)$，总替换误差趋零。固定平滑读数在同一 $W$ 上的强收敛由 [格上稿 (4)–(6)](grid.md) 证明中固定窗的部分得到。先送格距再送 $\epsilon$，由均值的 $L^p$ 空间连续性得到 (2)。

## 微小区域内的共同实偏置

现在固定两条实际切线 $X_1,X_2$，单位可逐条选择。令 $M_{ij}=m_i(x_j;W)$。取一枚固定非负平滑概率窗 $\rho$，支在 $1/2<|x|<2$。写 $\rho_{r,x_j}(y)=r^{-3}\rho((y-x_j)/r)$，
$$
         k_i^r=\int K_i(y)\rho_{r,0}(y)\,dy,\qquad
         k_*^r=\max_i k_i^r .
$$
$k_*^r\to\infty$。取任一 $r\downarrow0$ 的子列，使 $k_i^r/k_*^r\to e_i$，故 $e_i\ge0$ 且 $\max e_i=1$。固定任意实表 $t=(t_1,\ldots,t_m)$，设
$$
         v_r=\frac1{k_*^r}\sum_j t_j\rho_{r,x_j}.
$$
则沿此列
$$
  \boxed{\qquad
          m_i(x_j;W+v_r)\ \longrightarrow\ M_{ij}+e_i t_j
                           \qquad\text{在每个有限 }L^p(W).           \qquad} \tag{3}
$$

证明时先看线性项。第 $j$ 枚窗的自身贡献由 [点导数 (6)](contact.md) 确定，其余窗与 $x_j$ 保持正距离，故未除 $k_*^r$ 时也有固定上盖。对二阶导数，取 $w_r=\sum |t_j|\rho_{r,x_j}$，在任意实场下由 [09 端三窗式 (6)](../../20261211-ising-c4-09/third.md) 的逐站绝对值版本，
$$
    |\partial_{v_r}^2 m_i(x_j)|
       \le 2(k_*^r)^{-2}
                K_i(x_j,w_r)\,K_i(w_r,w_r)^{1/2}
       \le C_t(k_*^r)^{-1/2}.                                     \tag{4}
$$
记 $K_i(x_j,w_r)$ 为一腿在点的积分，$K_i(w_r,w_r)$ 为双线性积分。二者均为 $O_t(k_*^r)$，由同尺度二点比较和可积的严格滑动幂。点导数的使用可先在固定 $r$ 用概率窗逼近 $x_j$，再按 [仪器复平移 (5)](contact.md#固定位置上的仪器微分) 送窗宽到零。有限格上 (4) 对任意实平移成立，故沿线段的积分余项仍有同一上盖。由 Taylor 公式得 (3)。

因此 $M=(M_{ij})$ 的拓扑支撑对所有 $M_{ij}\mapsto M_{ij}+e_i t_j$ 的平移不变。确实每个固定 $r$ 的 $v_r$ 是 Cameron–Martin 方向，平移后的输入与原输入等价。各个平移后的表仍落在同一闭支撑中，(3) 给出每个平移的支撑包含关系，再取 $-t$ 得等号。不需要这些平移向量的范数有共同上界。

## 从支撑得到每种同异号表

若 $X_1,X_2$ 不同律，则对每个位置
$$
                       e_2 M_{1j}-e_1 M_{2j}\ne0
                                      \quad\text{几乎必然}.        \tag{5}
$$
确实，此线性组合通过 [有限组局部独立性](family.md#从一条线性关系推出全部幂关系) 知并非恒零。沿每个紧支基方向的高斯坐标解析性由 [点导数稿](contact.md#固定位置上的仪器微分) 得到。与 [单窗二择](window.md#绝对连续性的二择) 相同的证法说明其边际绝对连续。这里即使 $e_1$ 或 $e_2$ 为零仍然成立。每个单独分量亦无原子。

取满足 (5) 的一个支撑点。若 $e_1,e_2$ 均正，随 $t_j$ 变化，两个分量的零点不同。取两零点之间得到异号，取两零点之外得到同号。若只有一枚正，另一个不动的分量非零，仍可实现两种选择。各个 $t_j$ 独立选取，由 (3) 后的支撑结论，任一指定同异号表均在某个支撑点严格实现。该符号事件在该点含一个开邻域，故概率严格正。

若 C 失败，取两条不等的同探针方差一切线，按 [格上稿末节](grid.md#为什么只需固定有限维) 先后选 $R,S$ 趋近它们，后者可越过任意指定下界。两份磁化在同一份 $W$ 上按 (2) 同时收敛。没有零号边界质量，故每种同异号表的概率都趋于相应的严格正数。反向 C 若成立，任意两列同时提取子列后，两份极限是同一个 $m_X(x;W)$，指定表中至少有一次异号时概率趋零。这给 (1)。完整结论仍经 [量词复评](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md) 的全正实格距、全部混合矩和换单位转换。
