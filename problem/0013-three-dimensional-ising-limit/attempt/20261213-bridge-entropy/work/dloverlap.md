# 有号重叠扰动下的 GHS 等号方程

## 1　对任意真实切线

取[正壁位移 (1)–(5)](dfield.md)、[三次幂 (1)](dlwall.md)、[磁幂](lineentropyfield.md)和[双副本分区](lineentropytransfer.md)的候选输入。以下为纸面候选。位移 $D_x$ 用正凸起的规范，$x\in\mathbb R^2$；体磁点 $\phi_u$ 在上半空间，$u=(v,t)$，$t>0$。以 $\kappa$ 表正壁律的联合累积量，简记
$$
 \begin{split}
   H_x(u)&=\kappa(D_x,\phi_u)>0,\qquad m(t)=E_+\phi_u>0,\\
   C_{xy}(u)&=\kappa(D_x,D_y,\phi_u)\le0,\qquad
   J_{xyz}(u)=\kappa(D_x,D_y,D_z,\phi_u).
 \end{split}
$$
位移各位置始终互异。

**定理。** 若在某个三角形（可共线）上 $\kappa(D_x,D_y,D_z)=0$，则对每个 $u$，
$$
 \boxed{\quad
   H_x C_{yz}=H_y C_{xz}=H_z C_{xy}=m J_{xyz} .
       \quad}                                                       \tag{1}
$$
特别若三位移核恒零，则有只依赖高度的光滑函数 $A(t)\ge0$，
$$
       C_{xy}(u)=-A(t)H_x(u)H_y(u),\qquad
       J_{xyz}(u)=-\frac{A(t)}{m(t)}H_x(u)H_y(u)H_z(u) .            \tag{2}
$$
[旋转稿](dlrotation.md)将排除这一整核等号。这里没有把有限格上的严格 GHS 直接传到极限。

## 2　保留符号的双副本扰动

在格上取正壁下两份独立副本 $\sigma,\tau$，记
$$
         S_i=(\sigma_i-\tau_i)/2,\quad
         T_i=(\sigma_i+\tau_i)/2,\quad P_i=\sigma_i\tau_i .
$$
允许乘以 $\exp\sum_i q_i P_i$ 后重新归一，$q$ 为有限支撑的**任意有号**实表。则
$$
                  \operatorname{Cov}_{q}(S_a S_b,T_c)\le0 .         \tag{3}
$$
先用有限图。给定分歧域和一致域，$S,T$ 条件独立，分别是分歧域上的双倍键零场自旋、一致域带正壁的双倍键自旋，在非所属区域取零。分歧域有 FKG，因分区权是两份铁磁配分乘上逐站单体因子，重叠场只是单体因子。见[双盒稿](lineentropytransfer.md)所用的分区证明。由 GKS，给定分区的 $S_a S_b$ 条件均值随分歧域递增，$T_c$ 条件均值递减，故有 (3)。固定格上的有限扰动可由自由耗尽传递。

在无重叠倾斜处用 $\Gamma_{ij}=\kappa(\sigma_i,\sigma_j)$，多指标 $\kappa_{abi\cdots}$ 为单副本累积量，$m_i=E\sigma_i$。由独立性，
$$
        4\operatorname{Cov}_0(S_aS_b,T_c)=\kappa_{abc},
   \qquad
     2\partial_{q_i} E_q(S_a S_b)|_{0}
                      = m_i\kappa_{abi}-\Gamma_{ai}\Gamma_{bi}.
$$
第二式可把两个 $S$ 都写为两副本中心化自旋之差，乘 $P_i$ 展开。再对两份副本在站 $c$ 的**共同**磁场求导，在任意 $q$ 上该导数是插入 $2T_c$。故
$$
 \begin{split}
 4\partial_{q_i}\operatorname{Cov}_{q}(S_a S_b,T_c)|_0
  ={}&\Gamma_{ci}\kappa_{abi}+m_i\kappa_{abci}\\
     &-\Gamma_{bi}\kappa_{aci}-\Gamma_{ai}\kappa_{bci}.             \tag{4}
 \end{split}
$$

## 3　不能逐个格点用极值条件

取任意紧含上半空间的小光滑测试 $f$，令
$$
                 W_R=\frac1{R^3g_R^2}\sum_i f(i/R)P_i ,
        \qquad\sum_i q_iP_i=h W_R .
$$
在固定零邻域 $E e^{c_f|W_R|}\le C_f$，这里用原正壁无重叠的两份独立律。只需在完整零场格证明，因为 $f$ 有正缓冲，正壁的局部密度相对真空有统一上盖，两副本各付常数。

证明此指数矩。设 $B$ 为支撑上的真空二点阵，$L$ 为对角阵 $|f(i/R)|/(R^3g_R^2)$。对 $W_R$ 的 $2n$ 次矩用两个独立 Wick 上盖，各端先取绝对系数，就不超过两份协方差为 $B$ 的独立中心高斯向量的双线性型 $\xi^\top L\zeta$ 的同阶矩。该型的二次矩为
$$
           \operatorname{tr}(LBLB)
           \le C_f (R^3g_R^4)^{-1}
                      \sum_{|i|\le C_f R} G(i)^2\le C_f
$$
由 $4\beta<3$。作奇异值分解，其小参数母函数为 $\prod_j(1-h^2 s_j^2)^{-1/2}$，$\sum_j s_j^2\le C_f$，一致有界。用偶次级数及 $e^{|x|}\le2\cosh x$ 即得。这里若用重叠场的逐站绝对值之和会失去整个极值条件。

取 $a,b,c$ 分别为边界点 $x,y,z$ 对应的第一层站，$k_0>0$ 为[台阶稿](dshape.md)的 $\kappa$。函数
$$
             \Psi_R(h)=4(k_0 R^3)^3
                        \operatorname{Cov}_{h W_R}(S_a S_b,T_c)
$$
在 $|h|\le c$ 的复盘内一致有界全纯。确实取三枚互离半盒，半径为充分小固定倍 $R$，避开重叠源。$T_c$ 可先减去真空正壁均值 $m_c$。分别给定两份格上的各自半盒壁，三枚标签的单端条件预测均为 $O(R^{-3})$，由[正壁三次幂](dlwall.md)。内部条件独立且不受外部重叠的乘权影响。于是指数矩上盖吸收全部归一因子，分母在小复盘靠近一，得到断言。

现在若极限三位移矩为零，$\Psi_R(0)\to0$，实轴两侧均非正，二阶导有共同上盖，故 $\Psi_R'(0)\to0$。用 (4) 及[位移场稿](dfield.md)的分离收敛，得到
$$
       \int f(u)
           \big[ H_z C_{xy}+m J_{xyz}
                      -H_y C_{xz}-H_x C_{yz}\big]\,du=0 .
$$
由任意 $f$ 及内点连续性逐点成立。轮换 $x,y,z$ 相减即 (1)。若所有三角形都满足等号，则 $C_{xy}/(H_xH_y)$ 在任意两共有一端的边上相同，故与两端无关，水平平移不变给 (2)。对体磁点的位置微分可先用[原格差分 (1)][diff]给定清洁小壁后的上盖，再将位移各端投到互离小半盒壁，保证任意固定阶光滑性。$H_x>0$ 保证比值同样光滑。

[diff]: ../../20261213-single-source-dynamics/work/difference.md
