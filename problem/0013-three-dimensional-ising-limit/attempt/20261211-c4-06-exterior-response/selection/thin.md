# 每档精度小的真实报告压低三点量

ising-06 内部 selection，Lacia，2026-12-12 UTC。原格条件证明。采用[树界](cluster.md)、[生成元 (5)](generator.md)、t16v [有号首项 (1)–(2)][signed]以及 t16x [外壁相对投影 (1)][order]。局部有号场的两次投影也参照 10 端的[两盒相对乘法 (5)][product]。与 t16v [数字表三点平方估计][row]比较，本页控制单个三点的任意固定阶矩，点表无需规整，不限制全部距离档的二点行和。

## 结论

在零场临界无限自由原格上取非负、有限支撑的精度 $t_j$，给出独立的高斯仪器 $W_j=\sqrt{t_j}\sigma_j+N_j$。写 $h_j=\sqrt{t_j} W_j$，$C_A(h)=\partial_A P(h)$ 是真实后验自旋累积量，$B_A(h)=\partial_A c(h)$ 是原格[远端磁荷][signed]的导数。精度满足

$$
   \eta=\sup_{x,\ r\ge1}g_r^2\sum_{j\in Q_r(x)} t_j\le\tfrac12,
                   \qquad \psi^2=\eta\log(e/\eta).
$$

取 $\eta=0$ 时 $\psi=0$。对任意 $p\ge2$、任意三枚站 $i,j,k$，允许重复，置 $d$ 为三对距离的最小值与一取大，$D$ 为最大值与一取大。则

$$
 \boxed{\quad
       \|C_{ijk}(h)\|_p\le C_p\psi\,g_d g_D^2,\qquad
       \|B_{ij}(h)\|_p\le C_p\psi\,g_{ij}.
 \quad}                                                            \tag{1}
$$

概率只取真实报告边际。特别地，$\psi$ 中没有表的直径，也没有 $\max_x\sum_j t_j g_{xj}^2$。在 t16v 的[临界数字表][digit]上逐点精度 $t$ 时 $\eta\le Ct$，可用 $C\sqrt{t\log(e/t)}$。两个坐标 $i,j$ 的 $g_{ij}$ 始终指 $g_{1\vee|i-j|}$。

## 两处近场与任意远场

先证确定性估计。设 $i,j$ 之距与一取大为 $l$，$s\ll l\ll T$，近场 $u,v$ 分别支在以 $i,j$ 为心的半宽 $s$ 盒中，外场 $w$ 支在 $Q_T(i)$ 之外。设 $y$ 是 $Q_T(i)$ 之外任一站。则对某固定 $\gamma>0$，

$$
 |C_{ijy}(u+v+w)|\le
      C g_l\,G(i,y)\left[(s/l)^\gamma+(l/T)^\gamma\right].           \tag{2}
$$

若近场为空，可将首项置零，包括 $l$ 有界及 $i=j$ 的情形。$w$ 允许经过 $y$。让 $y$ 送远即得 $B_{ij}$ 的相应上盖。

为证，在无场全格取近场的归一权 $U,V$。写 $\widehat U,\widehat L_i$ 为 $U,(\sigma_i-E_u\sigma_i)U$ 分别投到以 $i$ 为心、半宽 $l/8$ 的格面后的条件均值。$P_i$ 是该面预测原自旋的无场条件均值。则

$$
       \widehat U=1+O_\infty((s/l)^\gamma),\qquad
       \widehat L_i=b_i(u)P_i+O_\infty(g_l(s/l)^\gamma),
                          \qquad \|P_i\|_\infty\le Cg_l .            \tag{3}
$$

第一式用相对混合。第二式先投到半宽 $C_0s$ 的格面，$U$ 的投影有常数上盖，条件磁化与 $E_u\sigma_i$ 的差至多 $C g_s$，由共同实场比较。再用有号首项，磁荷为 $b_i(u)\in[0,1]$。$V,j$ 有同式。无近场时直接取无场预测，若 $l$ 小可读原自旋。

以下用 $\nu=E_w$，$Z=\nu(\widehat U\widehat V)$，$e=(s/l)^\gamma+(l/T)^\gamma$。任一支在 $Q_{2l}(i)$ 的有号读数 $H$ 都有

$$
 \begin{aligned}
   |\nu H-E_0H|&\le C(g_T/g_l)E_0|H|,\\
   \left|\operatorname{Cov}_w(H,\sigma_y)
        -\ell(H)\operatorname{Cov}_w(\sigma_i,\sigma_y)\right|
      &\le C(l/T)^\gamma g_l^{-1} E_0|H|\,
                                      \operatorname{Cov}_w(\sigma_i,\sigma_y).
 \end{aligned}                                                     \tag{4}
$$

第一式用相对混合。第二式先给定外壁，按外壁相对投影，有序壁图样间的误差增量由右端系数乘中心预测增量控制。故该上盖对应的中心预测加减误差都递增，与 $\sigma_y$ 用 FKG 即得。且 $|\ell(H)|\le C E_0|H|/g_l$。减小 $\gamma$ 使 $g_T/g_l\lesssim(l/T)^\gamma$。

令 $a_i=E_{u+v+w}\sigma_i-E_u\sigma_i$，$a_j$ 同样定义。因为 $a_i=\nu(\widehat L_i\widehat V)/Z$，$E_0P_i=0$，故 $|a_i|+|a_j|\le Cg_l e$。两处近场为空且 $i=j$ 时可直接用 $P_i=\sigma_i$ 作下式。设

$$
    A=\widehat U\widehat V,\qquad
    H=(\widehat L_i-a_i\widehat U)(\widehat L_j-a_j\widehat V).
$$

由条件独立和中心化，

$$
     C_{ijy}(u+v+w)
         =\frac{\operatorname{Cov}_w(H,\sigma_y)}Z
              -\frac{\nu H}{Z^2}\operatorname{Cov}_w(A,\sigma_y).
$$

$A-1=O_\infty(e)$，$Z\asymp1$。$H=b_i(u)b_j(v)P_iP_j+O_\infty(g_l^2 e)$，首项整体翻号为偶，故其磁荷为零。在 (4) 中分别用 $H,A-1$，再用 $\operatorname{Cov}_w(\sigma_i,\sigma_y)\le G(i,y)$，得到 (2)。

## 三个相近端点

还有一个确定性估计。三站互异，最小间距 $d$ 充分大，$s\ll d$，$T\gg D$。场由三处半宽 $s$ 的近场和 $Q_T(i)$ 之外的远场组成，则

$$
        |C_{ijk}(h)|\le
          C g_d^3\left[(s/d)^\gamma+(D/T)^\gamma\right].            \tag{5}
$$

在三站各用半宽 $d/8$ 的投影，(3) 中 $l$ 改成 $d$。近场联合投影的归一常数与一的差至多 $C(s/d)^\gamma$。各自中心从单独近场到全场的变化至多 $C g_d[(s/d)^\gamma+(D/T)^\gamma]$，用 (4) 第一式在半宽 $2D$ 上即可。把三枚中心化读数相乘，首项是三枚 $P$ 的积乘三份 $b$，整体翻号为奇。它在原格均值为零，远场下的均值用 (4) 第一式，其余各项按上确界求和，得到 (5)。

若三处近场均为空，(5) 可删去第一项。此时还允许 $d$ 有界或标签重合。$d$ 小时直接读原自旋的中心化乘积，因 $g_d$ 有固定正下盖，原格奇性和相对混合给出同一估计。

## 只延后揭示中间的报告

取 $M$ 充分大，取正数 $L>2$ 为固定常数，稍后选定。考虑 $B_{ij}$，仍记 $l=1\vee|i-j|$。保留两端半宽 $l/M^L$ 内以及 $Q_{Ml}(i)$ 外的报告。若某近区半宽小于一，该近区**完全不保留**，包括端点自身。其余报告最后才读。后读站到每个端点的距离与一取大，介于 $\max(1,l/M^L)$ 与 $C M l$ 之间。所以由逐档求和，

$$
             \sum_{z\ \text{后读}} t_z(g_{iz}+g_{jz})^2
                                      \le C_L\eta\log M .          \tag{6}
$$

给定先读报告后仍是铁磁实场，且后读报告仍按这一后验真实产生。对先读的场用 (2)，再由[生成元 (5)](generator.md)与 (6)，有

$$
          \|B_{ij}(h)\|_p
                \le C_{p,L}g_l(M^{-\gamma}
                    +\sqrt{\eta\log M}+\eta\log M).                 \tag{7}
$$

这里绝没有先把后读报告看成固定实场，再用它们自己的无条件高斯分布平均。

对 $C_{ijk}$ 令 $i,j$ 是最近对。若 $D\ge4Md$，按上法以 $l=d$ 保留报告，用 (2) 取 $y=k$。所有后读站到 $k$ 的距离与 $D$ 可比，故在 (6) 中再加 $g_{kz}$ 仍成立。$K(\{i,j,k\})\asymp g_d g_D^2$，由三边中两条大边与 $D$ 可比。于是有 (7) 的相应版本。

若 $D<4Md$，则保留三个半宽 $d/M^L$ 近区内及 $Q_{M^L D}(i)$ 外的报告，沿用半宽小于一的约定。(6) 加上 $g_{kz}$ 后仍成立。先读场由 (5) 给 $C g_d^3 M^{-L\gamma}$。因为 $g_d^2/g_D^2\le C M^{2b}$，取 $L$ 使 $L\gamma\ge2b+\gamma$ 即可。最后在所有式中取 $M$ 为足够大常数乘 $\eta^{-1/(2\gamma)}$，得到 (1)。

## 适用边界与版本

外部先有确定偏置时，三个互近端点的整体奇性可能消失。结论只针对零场先验和真实报告，不宣称任意数值的后验场都有小三点。由此导出的线性近似见[线性稿](linear.md)，未证明 Comparator C。

[生成元](generator.md)、有号首项、外壁相对投影、10 端两盒乘法、t16v 行和与数字表的 Git blob 前缀依次为 `059a64f518ea`、`9ab10a0ac2c8`、`19c6e49d1e86`、`3a04d83aa542`、`de394c8d2a50`、`a109deafa89b`。写作时 atlas 缓存 HEAD 为 `da009288c8ede6192d1751b8e133e014731b4653`。

[signed]: ../../20261211-tangent-uniqueness/higher/signed.md
[order]: ../../20261211-ising-kac-fold/extremal/order.md
[product]: ../../20261211-ising-c4-10-replica-coupling/hinge/product.md
[row]: ../../20261211-tangent-uniqueness/transport/bridge/row.md
[digit]: ../../20261211-tangent-uniqueness/transport/bridge/digit.md
