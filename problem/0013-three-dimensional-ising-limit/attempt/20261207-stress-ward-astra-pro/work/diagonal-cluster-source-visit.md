# 无磁端对角分量访问磁端邻域后的再接通

取[六源单面键检验 (1)–(2)](marked-diagonal-bridge.md)。在 $2+1+1$ 型，$K$ 为不含两磁端的实际对角分量。对每种取向、每个面元及磁端对均先取非负权，再遍及**整个**无限切面求和，记这个量为 $\mathfrak M_2(E)$。写 $B_h(s)$ 为无穷范数格盒，$a_R=\chi_R/R^3,\ \delta_R=Ra_R$。下文最终证明，中性分量访问任一增长源盒的全部绝对费用至多 $C h^2\epsilon_*(cR)\delta_R^3$，两侧 Coulomb 界还给显式双对数速率，见 (6)–(7)。先对访问后的物理路径作估计。在两种二点分支上都可取 $h_R\to\infty$，使下列事件的上述绝对费用之和为 $o(1)$。

1. $K$ 同时进入 $B_{h_R}(y)$ 和 $B_{h_R}(z)$。
2. 从 $K$ 删去其中一个源盒后，原来那一对面对角不再连通。

对第一项允许任何 $h=o((R/\delta_R)^{1/4})$，其绝对费用已有显式的 $Ch^4\delta_R^4/R$ 上界。

第二项推广到只要 $K$ 访问 $B_{h_R}(y)$，切断同心的更大盒 $B_{k_R}(y)$ 便使两近根不通，$k_R/h_R$ 可趋于无穷；交换两端亦然。单个源盒被访问时，正 Coulomb 分支的旧上界为 $O(h^2)$。上述两类可以在这个分支也从原桥读数中按绝对 Ward 精度扣去。

## 一枚访问标记与另一端的局部真空律

以 $BC$ 为中性对角，$A,D$ 各接一个磁端。$H$ 为删四面键的图，$G_d=G_H(B,C)$。给定分量 $K$ 后，另四个源的正协方差由交叉配对和 GKS 上盖为 $C a_l^2$，内盘 $l\asymp R$，外部二倍壳 $l\asymp |x|_\infty$。当 $K$ 进入 $B_h(y)$ 时，$B_{2h}(y)$ 至少有 $h$ 个不同的访问站。对其中一个 $v$ 和任一无色记录 $F$，带访问的开关给
$$
 G_d\,\mathbb E_H^{BC,0}[\mathbf1_{v\in K}F(K)]
  =G_H(B,v)G_H(C,v)\,\mathbb E_H^{Bv,Cv} F(K_v).                    \tag{1}
$$
$K_v$ 是含三个根 $B,C,v$ 的分量。源窗间距及切面的法向缓冲均为固定宏观正数。在另一端 $z$ 取盒 $B_b(z)$，$4h\le b\le cR$，$c>0$ 足够小。若 $K_v$ 访问 $B_h(z)$，则在 $B_b(z)$ 内存在从 $B_h(z)$ 至内边界的开路。以 $p_0(h,b)$ 记临界无限自由态两份无源流的这一概率。对下式左侧的实际有源权，有
$$
 G_H(B,v)G_H(C,v)\,\mathbb P_H^{Bv,Cv}
              (K_v\cap B_h(z)\ne\varnothing)
       \le C a_l^2[p_0(h,b)+C b^2 a_R].                              \tag{2}
$$

为证，对全格 $G$、窗外的两源 $i,v$ 及盒内全部边 $E$，有总变差估计
$$
 G_G(i,v)\,\|\mathcal L^{iv}(n|_E)-\mathcal L^0(n|_E)\|_{\rm TV}
       \le \sum_{w\in\partial_{\rm in} B_b(z)}G_G(i,w)G_G(v,w).       \tag{3}
$$
取 $iv,0$ 两流。在并图盒外可以接通 $i,v$ 时，沿避开盒子的路径换色，互换两色的源，完整的盒内整数记录不动。给定总重数，可用该路径上可辨单位的颜色翻转，路径按总图选取。因此这部分的两色局部边缘相同。其余构形的磁分量一定达到盒的内边界。逐边界站用 (1) 的两源占据恒等式，得到 (3)。在本几何右侧至多为 $Cb^2 a_l a_R$。两份源边缘均独立，以两次 (3) 比较其乘积与两个真空边缘，未归一化误差至多 $C b^2 a_l^2 a_R$；无需对极远切面点的二点函数取倒数。从删面图上盖到全格时，在两原流上指定四面键皆零，费用至多 $(Z_G/Z_H)^2$，再丢掉该指定。格盒远离方格，盒内开路是同一局部事件。由此得 (2)。所有比较均可先在有限自由图上进行，再对固定端点及盒取物理耗尽。[有限源及临界真空分量的有限性](six-source-boundary-partition.md)

由 (1)、(2) 和另四源的协方差界，对第一类事件在 $B_{2h}(y)$ 求和，每个面元及端点只花 $C h^2 a_l^4[p_0(h,b)+b^2a_R]$。用 $a_l\le C\delta_R/l$、$\sum_{yz}\omega_{yz}\le C R/a_R$ 及每壳的 $O(l^2)$ 个面元，得
$$
 \mathfrak M_2(K\text{ 访问两个源盒})
      \le C h^2\delta_R^3[p_0(h,b)+b^2a_R].                          \tag{4}
$$
可以预先取 $b=\lfloor R^{1/3}\rfloor$，因为 $a_R=O(1/R)$。每个固定 $h$ 都有 $p_0(h,b)\to0$，由临界无源双流几乎必然没有无穷分量得到。于是可使 $h=h_R\to\infty$ 且 $h_R^2[p_0(h_R,b)+b^2a_R]\to0$。特别是 (4) 给 $o(\delta_R^3)$。在弱分支，也可以用球面点占据上盖 $p_0(h,b)\le C h^3 b^2 G(\lfloor b/2\rfloor e_1)^2$：由临界无源双流的换色，任意一对站同分量的概率恰是二点函数的平方。

## 两个增长源盒的显式尺度

对访问事件本身还可以去掉 (4) 的真空一臂率。Aizenman–Duminil-Copin 的两次访问不等式给出
$$
 G_d\,\mathbb P_H^{BC,0}(v,w\in K)
 \le G_H(v,w)\{G_H(B,v)G_H(C,w)+G_H(B,w)G_H(C,v)\}.
$$
这一定理在有限铁磁图上以开关和删去一个分量后的 GKS 比较证明，故可直接用于删面的 $H$ 再自由耗尽。[命题 A.3，式 (A.11)](https://arxiv.org/html/1912.07973v4#A1) · [Ising cache 的原生磁腿两次访问 (4)](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-lorentzian/work/native-ray-recurrence.md)

$K$ 同时进入两盒时，各在 $B_{2h}(y),B_{2h}(z)$ 留下至少 $h$ 个不同站。记为 $v,w$ 后，二者相隔 $\asymp R$，分别距 $B,C$ 为 $\asymp l$。GKS 与原磁盒上界使所引不等式右侧为 $C a_R a_l^2$。另一对角的删簇协方差仍为 $O(a_l^2)$。对两盒取访问数，支付 $O(h^6)/h^2$，再按 (4) 的同一整面壳和便得
$$
 \mathfrak M_2(K\text{ 访问两个源盒})\le C h^4 a_R\delta_R^3
           = C h^4\delta_R^4/R.                                     \tag{4a}
$$
因此在两个分支上，每个给定 $0<\alpha<1/4$ 都可预定 $h=\lfloor R^\alpha\rfloor$，费用为 $O(R^{-1+4\alpha}\delta_R^4)$。式 (3) 还控制访问第一盒后第二处的整个局部整数记录，(4a) 则利用两处都在同一个真实分量中。

## 进入磁端盒后，近根仍可在较大盒外接通

设 $h\le k$，$k+h\le cR$。记 $E_y(h,k)$ 表示 $K$ 进入 $B_h(y)$，但其两近根在 $K\setminus B_k(y)$ 中不通。用已有固定近根回避函数 $\epsilon$，则有
$$
 \mathfrak M_2(E_y(h,k))+\mathfrak M_2(E_z(h,k))
   \le C h^2\delta_R^3\exp[C(k+2h+1)^2]\,\epsilon(\lfloor c'R\rfloor). \tag{5}
$$
仍在 (1) 的 $v\in B_{2h}(y)$ 上。若 $E_y$ 成立，则两近根也在 $K_v\setminus B_{k+2h}(v)$ 中不通。先把删面条件写回原两流，再去掉四面键皆零的限制。对于全格两个从 $v$ 分别通向 $B,C$ 的独立有源流，[共同近根的外部再接通界 (5)](pivotal-bypass.md) 将此不通概率上盖为 $C\exp[C(k+2h+1)^2]\epsilon(\lfloor c'R\rfloor)$。该估计允许两个远端彼此相邻或相隔固定格距；这里只要求它们距 $v$ 的宏观缓冲。乘回 $G(B,v)G(C,v)\le Ca_l^2$，同 (4) 逐壳求和即证。两式可同时用，例如在 (4) 的慢增 $h_R$ 上进一步取小，并令 $k_R=h_R^2$，使 (5) 的右侧也为 $o(\delta_R^3)$。

在原格单键双单位的桥读数中，先去掉删桥后原面对角差为零的记录（它们在四个键位置的和中抵消）。再除去 (4)、(5) 的物理分量，只让一根访问磁端的无磁端对角分量访问至多一个源盒，并在其较大同心盒外已连通两近根。保持所有非桥部分。这样所得的完整读数仍为 $\pi_{11}N_1+o(\delta_R^3)$，对两分支和整个切面成立。剩下的真实桥、非桥方向差仍须补足 $\pi_{11}\mathcal C_R/r$ 至绝对 $o(1)$。这一计算只控制同时访问或绕行失败。单盒访问的其余部分在下节另以两磁分量的实际不交来估计。

## 先取出两个磁分量可排除单个源盒的全部访问

其实无需在 (5) 限制绕开源盒失败。记 $\epsilon_*(L)$ 为相距一条面对角的两近根各接一远端时，原两流不接通的最大概率，两个远距离都至少为 $L$。[任意固定根距的近根不交界 (2)](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-lorentzian/work/current-ergodic-intersection.md)给 $\epsilon_*(L)\to0$。在原两个分支、整个无限切面分别有
$$
 \begin{aligned}
 \mathfrak M_2(K\text{ 访问任一源盒})
    &\le C h^2\epsilon_*(c'R)\delta_R^3,\\
 \mathfrak M_2(K\text{ 同时访问两个源盒})
    &\le C h^4a_R\epsilon_*(c'R)\delta_R^3.                           \tag{6}
 \end{aligned}
$$
特别是每个 $h_R\to\infty$、$h_R^2\epsilon_*(c'R)\to0$ 的选择使第一行成为 $o(\delta_R^3)$。第二行在 $h_R=O((R/\delta_R)^{1/4})$ 也给 $o(\delta_R^3)$；仍要求两盒在原磁窗缓冲内。在两侧 Coulomb 二点界上，原仓[径向命中定量界 (5)](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-lorentzian/work/native-ray-recurrence.md)给 $\epsilon_*(c'R)\le C(1+\log\log R)^{-1/2}$，故单个源盒的半径可以预定为 $(\log\log R)^\alpha$，任意 $0<\alpha<1/4$。

固定有标号分划 $BC\mid Ay\mid Dz$。在 $H$ 上另取 **独立的** $Ay,Dz$ 两流，并图中两磁分量记为 $K_A,K_D$。在它们不通且 $B,C$ 均在两分量之外时，置 $J=H\setminus(K_A\cup K_D)$。任一只读中性分量的有界非负 $Q$ 给出
$$
 \begin{split}
 A_6\mathbb E_H^{6,0}[\mathbf1_{BC\mid Ay\mid Dz}Q(K)]={}&
 G_H(A,y)G_H(D,z)\,\mathbb E_H^{Ay,Dz}\!\Big[
 \mathbf1_{A\not\leftrightarrow D,\ B,C\notin K_A\cup K_D}\\[-2pt]
 &\hspace{35mm}{}\cdot G_J(B,C)\,\mathbb E_J^{BC,0}Q(K)\Big].       \tag{7}
 \end{split}
$$
证法先固定两个不同磁分量的顶点集以及两色内部重数。所有离开它们的边都为零。$Ay$ 分量在原律和右侧第一色带相同的一对源。在 $Dz$ 分量交换两色后，原律的内部权也精确变成右侧第二色带 $Dz$ 的权。外面原有 $BC,0$ 两流，参照律两份均为真空；把其配分比和分量检验留在 $J$ 中即得 (7)。未规定的旁观分量都已求和，并可使用前述固定源耗尽。

在每个实现的 $J$ 上，$G_J(B,C)\mathbb P_J^{BC,0}(v\in K)=G_J(B,v)G_J(C,v)\le Ca_l^2$；对 $v,w$ 用 (A.11) 则至多 $Ca_l^2a_R$。两处上盖由 GKS 通过删图一致成立。于是 (7) 的另一个因子始终保有真正的两臂不交：
$$
 G_H(A,y)G_H(D,z)\mathbb P_H^{Ay,Dz}(A\not\leftrightarrow D)
 \le (Z_G/Z_H)^2G_G(A,y)G_G(D,z)\epsilon_*(c'R).
$$
这是在原两臂中先要求四条删面键两色皆空，再去掉该条件的正权上界。由此逐壳作 (4)、(4a) 的占据计数，就得 (6)，并允许对调磁端及对角取向。

因而在上段的双单位物理检验中，可以进一步要求**无磁端对角分量完全避开两个增长源盒**。保持全部三角分量的非桥份额，这个限制读数仍为 $\pi_{11}N_1+o(\delta_R^3)$。在给定 $h^2\epsilon_*(c'R)=o(1)$ 下，所有剔除成本在取对角差前已经趋零。式 (7) 的剩余正删图配分权对两种取向的差尚须按原窗估至绝对 $o(1)$。
