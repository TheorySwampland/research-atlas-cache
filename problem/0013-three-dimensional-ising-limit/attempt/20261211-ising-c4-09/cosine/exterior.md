# 指定一站的外部损失与整表磁荷分配

本页使用[逐环损失](increment.md)、[无缝窗口 (3)、(6)](ledger.md)、[切口费用](fringe.md)与其候选输入。目标是在外侧总势很小时，允许内侧积累任意大的损失，仍将外侧增量写成**整表**的二次式。

## 约定

$h$ 为原格有限支撑非负有限实场，站距至少 $L\ge1$，记支撑为 $H$，$g(r)^2=G(0,\lfloor r\rfloor e_1)$，半径用最大范数。设
$$
  e=\sup_{x,\ r\ge L}g(r)Q(h\mathbf1_{B_r(x)})\ll1,\qquad
  U_x(r)=g(r)Q(h\mathbf1_{B_r(x)}),\qquad
  T_x(r)=\sum_{j\ge0}U_x(2^jr)^2 .
$$
$e$ 只用作小量上盖。任一子表的同类量均不超过原值。$\mu=\mu_h$ 是[逐站磁荷分配](packet.md)，$\mu_A=\mu_{h\mathbf1_A}$。这里的 $T_x$ 用累积球而非环带。起始半径改固定倍，对应的尾和至多增至原来的固定倍再加 $C e^2$，前提是两半径均至少 $L$。这由固定倍二点比较、包含和有限次补项得到。

## 一站上界

若 $i\in H$，删去站集与 $i$ 间距至少 $d\ge L$，保留场 $h'$，则
$$
  0\le\log\frac{b_i(h')}{b_i(h)}
                   \le C\big(T_i(d)+ e^2\big).                     \tag{1}
$$
先将本站剂量去掉。按[逐环 (6)](increment.md)在每一环 $j$ 分别取
$a=\sup_{l\le j}2^{pl}t_l$，其中 $t_l$ 为该中心的原格环磁荷乘 $g(2^l)$。仅对 $j$ 及以前的场用该式，故第 $j$ 次损失至多 $C\sum_{l\le j}2^{-2p(j-l)}t_l^2$。把距 $d$ 以上的场全部删去，按 GHS 上盖原改动。将估计从与 $d$ 相遇的一层起相加，内端残项至多 $C e^2$，后段由 $T_i(d)+C e^2$ 支付。这里非空环外半径大于 $L$，故 $t_l\le C e$。本站恢复用[切口稿 (4) 后](fringe.md)的单站分式，$\tanh h_i$ 与环磁荷都由涵盖它们的球磁荷上盖，额外代价也为右端量级。

若 $x\in H$，$r\ge L$，$T_x(r)\le\tau\ll1$，$y\in B_{C_0r}(x)$，则从半径 $d$ 开始的 $T_y$ 至多
$$
         C_{C_0}(\tau+e^2)+C e^2\log_+(r/d)\qquad(d\ge L).
$$
只需把半径大于 $2C_0r$ 的球移心放大二倍，较小半径用 $e$。对任意 $A\subset H$ 和 $y\in A\cap B_{C_0r}(x)$，令 $d_y=\operatorname{dist}(y,H\setminus A)$。将 (1) 用于 $s h$，$0<s\le1$，再积分，得
$$
   1\le\frac{\mu_A(y)}{\mu(y)}
       \le \exp\{C_{C_0}(\tau+e^2)+C e^2\log_+(r/d_y)\}.           \tag{2}
$$
补表为空时取 $d_y=\infty$ 即可。对 $B_R(x)$、$R\ge r$ 的应用可将这里的 $r$ 换成 $R$，因为 $T_x(R)\lesssim\tau+e^2$。

## 外部二次式

记 $d_{iy}=|i-y|_\infty$，并写
$$
  R_i(r;\mu)=\tfrac12\sum_{\max(d_{iy},d_{iz})\ge r}
                             \rho(i,y,z)\mu(y)\mu(z).
$$
对 $i\in H$，$r\ge L$，$T_i(r)\le\tau$，有
$$
    \boxed{\quad
        \log\frac{b_i(h\mathbf1_{B_r(i)})}{b_i(h)}
             =R_i(r;\mu)+o(\tau).
     \quad}                                                        \tag{3}
$$
下文 $o(\tau)$ 的一致含义为，误差除以 $\tau$ 后先取 $e\to0$ 的上极限，再令 $\tau\downarrow0$，结果为零。同一式对任意子场也适用，但应换为该子场自己的分配。由全几何核上盖，右边的主项至多 $C(\tau+e^2)$。

### 改作外环表的损失

先去掉 $i$ 本站。不论还保留哪些外站，恢复本站对 (3) 左边之差仅有 $O(e^2)$。事实上额外代价至多
$$
        C\tanh h_i\sum_{2^j\ge r/2}g(2^j)^2 Q(h_j)
                \le C e^2 \sum_{2^j\ge r/2}g(2^j)/g(r)
                \le C'e^2
$$
由单站分式与 $\tanh h_i\le e/g(r)$。按[无缝稿 (6)](ledger.md)，内端半径取不大于 $r$ 的最近二幂时，内外两份的梯度比误差为 $O(e^2\log^2(1/e))$。将切口移到 $r$ 只付 $O(e^2)$，内端用[逐环 (1)](increment.md)，外部单独读数用[无缝稿 (4)](ledger.md)。所以 (3) 左边等于 $1-b_i(h\mathbf1_{B_r(i)^c})$ 加上 $O(\tau^2)+o_{e\to0}(1)$。外表损失至多 $C(\tau+e^2)$ 由同稿 (3)，故此处取对数与普通损失相差为二次小量。

### 外表窗口

另选随机 $a\in[1,2]$ 均匀，取以 $i$ 为心的环 $[2^j a r,2^{j+1}a r)$，$j\ge0$，记相应场为 $w_j$，负环号全置零。丢掉原切口到首环的部分仍至多付 $C e^2$，因其包含在固定数目的环中。任意 $K\ge2$ 先固定，$J=[l,l+K-1]$，$w_J=\sum_{j\in J}w_j$。由[无缝稿 (3)](ledger.md)和[小组 (2)](packet.md)，外表损失等于
$$
     \frac1K\sum_{l\in\mathbb Z}
                 R_i(0;\mu_{w_J})
          +O(\tau/K+\tau^2)+o_{e\to0;K}(1).                        \tag{4}
$$
$\mu_{w_J}$ 表 $w_J$ 的分配。无缝稿 (3) 的压强、同根估计按固定倍率环带直接适用，起点乘 $ar$ 不改任何常数。每窗起始半径 $R=2^{\max(l,0)}ar$，$g(R)Q(w_J)\le C_K e$，且其平方按窗求和至多 $C_K(\tau+e^2)$，这保证小组误差可求和。

在 (4) 里把每个 $\mu_{w_J}$ 换成 $\mu$ 在同一组的限制。说明费用。对一站 $y$ 在该窗的事件，$d_y$ 为到窗外其余源的距离。内外两张窗边界连续随机，故
$$
  \Pr(y\text{ 入窗且 }d_y\le s R)\le C_K s\qquad(0<s\le1).
$$
这里补表包括 $i$ 本站及被丢掉的最内环段。由 (2) 用固定 $K$，对每站有
$$
   E_a\left[\left(\mu_{w_J}(y)-\mu(y)\right)
                              \mathbf1_{y\text{ 入窗}}\right]
                      \le C_K(\tau+e^2)\mu(y).
$$
这是因为 $d_y/R$ 的上述下尾足以对 $(R/d_y)^{C e^2}-1$ 在 $d_y<R$ 上积分为 $O_K(e^2)$。仅须对可能入窗的站使用该式。核在窗上至多 $C g(R)^2$，两种测度质量均不超过 $Q(h\mathbf1_{B_{2^{K+1} R_0}(i)})$，$R_0=R/a$。乘起再按窗相加，费用至多 $C_K(\tau+e^2)^2$。

### 拆去窗口

以整表分配限制到各窗后，某对站的权重等于 $(1-|j-j'|/K)_+$，其中 $j,j'$ 为所在环号。用 $\rho(i,y,z)\le C g(2^{\max(j,j')}ar)^2$ 及滑动幂，漏项至多
$$
      C\sum_{j,j'\ge0}\frac{|j-j'|}K 2^{-\alpha|j-j'|}
               t'_j t'_{j'}\le C(\tau+e^2)/K,
               \qquad t'_j=g(2^j a r)Q(w_j).
$$
这给出只取两站均在外表的 $R_i$。补回一站半径小于 $ar$、另一站半径至少 $r$ 的项，费用至多 $C e^2$，因为内站总质量至多 $e/g(2r)$，外站逐环质量至多 $C e/g(2^jr)$。至此得到 $R_i(r;\mu)$。全部误差除以 $\tau$ 后先令 $e\to0$，再令 $\tau\to0$，上极限至多 $C/K$。最后送 $K\to\infty$，证明 (3)。

[signed]: ../../20261211-tangent-uniqueness/higher/signed.md
