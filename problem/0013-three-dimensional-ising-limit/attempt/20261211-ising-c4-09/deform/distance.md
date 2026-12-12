# 长键的导数与路径的费用

采用有限零场 Ising 图，键 $J_{ij}$ 有限非负。下文每条无向键算一次，允许添键的一侧导数。写 $G_{ij}=E_0\sigma_i\sigma_j$，$M(v)=E_0\cos(v\cdot\sigma)$，$Z(h)=E_0e^{h\cdot\sigma}$。暂设图连通，窗非负非零。切线与有限图的结论分开。

## 三种导数

记 $q_i$ 为相应磁向量，$H_{ik}$ 为对一条键的导数。置 $H_{ii}=0$。以下每行自定单位。

| 对象 | $q_i$ | $H_{ik}$ |
| --- | --- | --- |
| $P=\log Z(h)$，$h\ge0$ | $E_h\sigma_i$ | $\partial_{J_{ik}}P=E_h\sigma_i\sigma_k-G_{ik}$ |
| $p=-\log M(v)$，$v\ge0$ 且在首根前 | $-\partial_i\log M(v)$ | $\partial_{J_{ik}}p=G_{ik}-E_{iv}\sigma_i\sigma_k$ |
| $M(v)=0$ 且为首根 | $E_0[\sigma_i\sin(v\cdot\sigma)]$ | $-\partial_{J_{ik}}M(v)=-E_0[\sigma_i\sigma_k\cos(v\cdot\sigma)]$ |

三行均有 $q_i>0$。实轴用连通及 GKS，虚轴用 [删图 (2)](../../20261211-conformal-locality/choice/magnetic/delete.md) 的正系数和线性项。首根用 [tube 末端碰撞](../tube.md#区间末端发生首根碰撞) 的条件配分非零论证，有限连通图的首根单纯。

置
$$
              d_{ik}=\frac{H_{ik}}{q_i q_k}.
$$
则三行均满足 $d_{ik}\ge0$，且 $d$ 为条件负定核，即
$$
      \sum_i a_i=0\quad\Longrightarrow\quad
                    \sum_{i,k} a_i a_k d_{ik}\le0 .                 \tag{1}
$$
**第一行和第三行**还有
$$
 \boxed{\quad d_{ik}\le d_{ij}+d_{jk}.\quad}                         \tag{2}
$$
这里允许不同点的距离为零。(2) 比 $\sqrt d$ 的三角界更强。第二行暂不声称 (2)。

令 $F_J(v)$ 为正窗首根倒数。第三行时 $F_J(v)=1$，且
$$
              \partial_{J_{ik}}F_J(v)=\frac{H_{ik}}{q\cdot v}.
                                                                    \tag{3}
$$
这是 $M_J(v/F_J(v))=0$ 的隐式微分。未定标的窗先乘以首根再应用，导数左侧换为 $\partial_{J_{ik}}\log F_J$。

## 条件负定性

令 $K=qq^T-H$。前两行中 $K$ 分别为 $G-\nabla^2P$ 和 $\nabla^2p-G$，对角元为 $q_i^2$。实轴的矩阵半正定性见 [t13s 非均匀场](../../20261211-tangent-uniqueness/scale/spectrum.md#非均匀场的矩阵正性)，虚轴见 [tube (4)](../tube.md)。所以存在单位向量 $u_i$ 使 $K_{ik}=q_i q_k\langle u_i,u_k\rangle$，从而
$$
                     d_{ik}=\tfrac12\|u_i-u_k\|^2 .
$$
对第三行，把第二行用于 $sv$，再把 $d$ 除以 $M(sv)$，令 $s\uparrow1$ 即得。也可用首根曲面凸性直接在切向上测试 $H=\nabla^2M$。归一后每行的 $d$ 均有某个平方 Hilbert 距离表示，第三行不必保持单位向量。

## 双带场恒等式

实或复场用 $z$ 表示，$Z(z)\ne0$。写 $m_i=E_z\sigma_i$，$Q_{ik}=E_z\sigma_i\sigma_k$，$T=E_z\sigma_i\sigma_j\sigma_k$。取三个互异点。令 $w_{ik}(K)$ 为零场双流第一色带 $i,k$、第二色无源时完整根分量 $K$ 的未归一概率权，分母为两份无源配分，总质量 $G_{ik}$。令 $D=G-K$，$Z_D$ 取各自零场归一，删点的磁化视为零。则
$$
 m_k Q_{ij}+m_i Q_{jk}-m_j Q_{ik}
   =T-2\sum_K w_{ik}(K)
                     \left(\frac{Z_D(z)}{Z(z)}\right)^2 m_j^D .
                                                                    \tag{4}
$$
右端中 $Z_D^2 m_j^D$ 在零点按整函数取值。

先取实非负场，使用两色都带场的双流。加公共鬼点 $o$，第一色源为 $i,j,k,o$，第二色无源。按四标全连通或配成两对分解总权 $T$。沿路径换源可知三项乘积分别是 $k,i,j$ 接鬼的质量。左侧组合恰好只在 $i,k$ 同团且 $j,o$ 在另一团时把系数一换成负一。该事件的 $ik$ 团没有鬼边，揭出完整团 $K$ 后余图第一色是 $j,o$ 源，第二色无源，给出求和项。等式乘 $Z(z)^2$ 后两侧都是整函数，故可延至复场。此式亦可直接由[删图稿 (2)](../../20261211-conformal-locality/choice/magnetic/delete.md)中 $\Gamma_{ik}$ 的导数得到。

## 首根三角式

令 $z=iv$，将 (4) 乘 $Z(z)^2$，再到首根。$T Z^2$ 消失，余项用第三行记号，得
$$
 \boxed{\quad
 q_k H_{ij}+q_i H_{jk}-q_j H_{ik}
         =2\sum_K w_{ik}(K)M_D(v)q_j^D(v)\ge0 .
 \quad}                                                             \tag{5}
$$
这里 $q_j^D(v)=E_{0,D}[\sigma_j\sin(v\cdot\sigma)]$ 不除以 $M_D$。右侧各项非负用删图不提前遇根和在根以前虚磁化非负，再连续到端点。除以 $q_i q_j q_k$ 即 (2)。站点重合时直接用对角为零及非负性。

## 实正场三角式

仍用 (4)，这次再取一份第一色带场、第二色零场的混合流。第一色源为 $i,j,k,o$，第二色无源。分母为各自的无源配分。混合流总质量亦为 $T$。只看删去鬼点和鬼边后的物理分量，按[混合换源 (6)](../../20261211-tangent-uniqueness/scale/field.md)的方法，$m_kG_{ij}$ 为 $i,j$ 物理连通的质量。另两对同理。设 $W$ 是三点分属三个物理分量的质量，$V$ 是 $i,k$ 同物理分量而 $j$ 在别处的质量。逐情形得
$$
       T-(m_k G_{ij}+m_i G_{jk}-m_j G_{ik})=W+2V .
$$
$V$ 内只保留 $ik$ 物理分量无鬼边的情形。揭出该分量，其余第一色带场，第二色无场，得到
$$
       V\ge\sum_K w_{ik}(K)\frac{Z_D(h)}{Z(h)}m_j^D .
$$
由实非负场的 GKS 或直接展开 $Z$ 的磁矩，$r_D=Z_D(h)/Z(h)\le1$。将 (4) 与上两式相减即得
$$
     q_k H_{ij}+q_i H_{jk}-q_j H_{ik}
          \ \ge\ W+2\sum_K w_{ik}(K) r_D(1-r_D)m_j^D\ \ge0 .        \tag{6}
$$
此处各 $H$ 用第一行。物理分量的换源在给定总边重数后操作，第二色没有鬼边，故只能沿物理路径换色。对 $i,k$ 同团但带偶数鬼边的项所作的是非负舍弃。虚场下没有这一步。

## 改键比较

令 $B_{ik}=B_{ki}$ 为键强的实增量，记 $c_{ik}=B_{ik}q_i q_k$。若对每个实 $u$ 都有
$$
                     \sum_{i<k} c_{ik}(u_i-u_k)^2\ge0 ,
$$
则由 (1) 的距离表示，$\sum_{i<k} B_{ik}H_{ik}\ge0$。按 (2)，对第一、三行还有另一充分条件。给每条负费用边分配若干连接它两端的正费用路径，每条路径分得非负额，每份负费用的绝对值都分完，正费用边上所经的总额不超过 $c_{ik}$。于是把每个 $d_{ik}$ 用沿路径的和上盖即得同一不等式。换成一串长 $n$ 的同权短键时，后一比较每段只需一份原费用，前一比较一般需 $n$ 份。

在分段光滑的有限图插值中，只要相应条件在沿途的 $q$ 下逐步成立，便可积分比较 $P,p$ 或 $F$。首根情形由 (3) 的正因子传递。这里要求沿途每步验证，未用某一端点的 $q$ 来代替全程。
