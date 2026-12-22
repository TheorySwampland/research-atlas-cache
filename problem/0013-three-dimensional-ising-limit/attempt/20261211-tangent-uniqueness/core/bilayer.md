# 双层临界压强的全尺度比较

两份独立三维临界最近邻零场 Ising 自由态，在每个站 $x$ 加同站层间键 $\lambda\sigma_x\tau_x$，$\lambda>0$。$F(\lambda)$ 是每个三维格点的热力学对数配分增量，两层共用一个体积。记号见[单层响应](response.md)。对每个固定 $0<c_0<C_0<\infty$，当 $c_0\le\lambda u_R\le C_0$ 时有
$$
 F(\lambda)\asymp\lambda^2 B_R,\qquad
 F'_\pm(\lambda)\asymp\lambda B_R.                               \tag{1}
$$
常数只依固定区间与原模型。$u_R$ 的固定倍数比较和发散性使这覆盖全部充分小正耦合。既有[双层压强稿](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-uniqueness-fk-geometry/work/bilayer-overlap-pressure.md)给出亚临界弱耦合估计和临界下界。这里在两层各加一份辅助正场，使截断相关可以求和，单层的[正场反泡估计](../field/positive-field.md)支付该场所需的代价。

## 正场中至少有一条腿不接鬼

任意有限铁磁 Ising 图，非负外场用一个自由鬼点 $g$ 表示。写 $Q_{ij}=\langle\sigma_i\sigma_j\rangle$，$m_i=Q_{ig}$，$C_{ij}=Q_{ij}-m_i m_j$。对物理站有
$$
 0\le \partial_{J_{kl}}Q_{ij}\le
 C_{ik}Q_{jl}+Q_{ik} C_{jl}+C_{il}Q_{jk}+Q_{il}C_{jk}.             \tag{2}
$$

在增广零场图中，取第一色带四标 $i,j,k,l$、第二色无源的权重，除以两份无源配分。换源给出 $Q_{ij}Q_{kl}$ 恰是其中 $i,j$ 同分量的权重。其余部分只有 $ik|jl$ 和 $il|jk$ 两种分开方式。对 $ik|jl$，至少一枚分量不含 $g$。若 $ik$ 不含 $g$，令 $K$ 是 $ik,0$ 的源分量，披露后余图的 $jl$ 二点不大于 $Q_{jl}$。又 $Q_{ik}\Pr(g\notin K)=C_{ik}$，由沿通鬼路径换源而得。另一枚分量和另一个配对同理。重复标号按所在顶点的分量计算，重合的两标可用空路径切换。此上界允许重复计数两边都不接鬼的分量。

## 用辅助正场限制磁化和行和

取有限自由双层盒，竖键同时从 $s=0$ 增至 $s=\lambda$，两层都施齐次场 $H>0$。记
$$
 H=A b_R\sqrt{w_R},\qquad M=m(2H),
$$
右边只读单层无限格。由[正场稿 (1)](../field/positive-field.md)，$A\ge 1$ 时
$$
 M\le C A^{1/3}\sqrt{v_R w_R},\qquad
 M/H\le C A^{-2/3} u_R,\qquad M^2\le C_A B_R/u_R.                \tag{3}
$$
取固定大 $A$ 使 $\lambda M/H\le1/16$。

记 $m_i(s,h)$ 为实际双层有限盒磁化。沿任意物理键 $kl$，GHS 的三阶截断非正给
$$
 \partial_{J_{kl}} m_i\le m_k C_{il}+m_l C_{ik}.
$$
在场 $h(s)=2H-2Ms$ 上，全部站磁化始终至多 $M$。起点由增域单调性成立。在上界成立期间，每站磁化全导数至多 $-M\sum_j C_{ij}<0$，因为竖键是匹配，且有限场下本点方差严格正。由连续性不可首次向上穿破。$h(s)\ge H$，所以固定 $H$ 时也有该上界。再由 GHS 沿齐次场的凹性，
$$
 \sum_j C_{ij}(s,H)\le m_i(s,H)/H\le M/H=:L .                   \tag{4}
$$
此处只用到有限盒，未要求双层零场临界或零场磁化率有限。

## 截断协方差的平方行和

令 $E=\max_{i,j,\,0\le s\le\lambda}[Q_{ij}(s,H)-Q_{ij}(0,H)]$。任意两站，起点满足 $Q_{ij}(0,H)\le G^0_{ij}+M^2$，其中 $G^0$ 在同层为原格全空间二点，异层为零。这由 GHS 的协方差单调性和自由增域给出。故 $C_{ij}\le G^0_{ij}+M^2+E$。在距离 $R$ 内用该式乘 $C_{ij}$ 并对剩余 $G^0 C$ 再用一次该式，距离 $R$ 外直接用 $G^0\le C_* v_R$。得到
$$
 \sum_j C_{ij}^2\le B_R+(M^2+E)u_R+(C_*v_R+M^2+E)L.
$$
为避免 $E u_R$ 的系数过大，近处改用 $G^0 C\le ((G^0)^2+C^2)/2$ 吸收，实际有
$$
 \sum_j C_{ij}^2\le B_R+2(C_* v_R+M^2+E)L.                       \tag{5}
$$
对 (2) 按全部竖键求和，合并为 $C P Q+ Q P C$，其中 $P$ 交换两层。在 $Q=C+mm^\top$ 中，第一部分用两次平方行和及 Cauchy–Schwarz，第二部分用 (4)。积分得
$$
 E\le 2\lambda B_R+4\lambda L(C_*v_R+M^2+E)+2\lambda L M^2 .
$$
由 $\lambda L\le1/16$，$v_R\lesssim B_R/u_R$ 和 (3)，$E\lesssim B_R/u_R$。特别是对任意层间站对，固定场 $H$ 上的二点至多 $C B_R/u_R$。由 GKS 撤去正场后仍然成立。沿同站竖键积分即给 $F(\lambda)\lesssim\lambda^2 B_R$。

## 下界和极限

在无限自由背景，只在立方子盒 $V$ 中开竖键，取边长 $l=\max(1,\lfloor cR w_R^{-1/2}\rfloor)$，其中 $c>0$ 固定且小。由 $u_s/u_R\le C(s/R)^{1+\eta}$（$1\le s\le R$），对壳求和给
$$
 B_R-B_t\le C J_R R/t,\qquad 1\le t\le R.
$$
因 $w_R\lesssim R$（取 $t=1$ 且 $B_R$ 发散时吸收 $B_1$，若有界则沿用 $u_R\gtrsim R^{1+\eta}$），大 $R$ 时 $l\gtrsim_c R^{1/2}$。在 $w_R$ 足够大时 $B_R-B_{l/4}\lesssim_c J_R\sqrt{w_R}=o(B_R)$，有界情形用固定倍数比较。因此 $\sum_{i,j\in V} G(i-j)^2\gtrsim |V|B_R$，且 $\lambda^2|V|B_R\lesssim1$。用一层整体翻号，
$$
 P_V(\lambda)=|V|^{-1}\log E e^{\lambda\sum_{i\in V}\sigma_i\tau_i}
 \ge |V|^{-1}\log\left(1+\frac{\lambda^2}{2}\sum_{i,j\in V}G(i-j)^2\right)
 \gtrsim\lambda^2 B_R.
$$

无限自由背景的盒压可用有限自由宿主耗尽。多个不交盒的联合指数期望至少是各自期望之积，因为展开后系数非负，适用 GKS。平铺后 $F\ge P_V$，由切边对数配分代价至多常数乘表面积，有限自由盒与无限背景的热力学压相同。最后 $F(\lambda)/\lambda\le F'_-(\lambda)\le F'_+(\lambda)\le F(2\lambda)/\lambda$，完成 (1)。

## 唯一性所需的压力条件

定义 $P_R^*=R^3 F(1/u_R)$。由 (1) 有 $P_R^*\asymp w_R$。因此[响应稿](response.md)的四个条件等价于 $\sup_R P_R^*<\infty$。二点已唯一且采用 t13d 的幂改进时，$u_R=R^{p+o(1)}$，$p>3/2$，$w_R$ 有界，因而 $F(\lambda)=\lambda^{3/p+o(1)}$。这仍容许压强在固定倍率下的比值振荡。
