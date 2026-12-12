# 许多小片共用的标记能量

用 07 [标记闭型 (1)–(2)][form]、[正下盖 (3)][lower]、[位置字典 (3)][dictionary]，03 [能量测度微分 (1)][regular]，05 [小片逐面比较 (1)][cell]，t16v [跳率 (1)–(5)][rate]与 t16x [换参考及单位][band]及其候选前提。采用同一真面标记梯度。$p$ 在本页及[传播应用](spread.md)指一份严格壁臂幂，$1<p<3/2$，不指动量。置
$$
                     \tau=(3-2p)/3\in(0,1/3).
$$
以下给有能量代价的跳核估计。不要求标记场有高于二的可积矩。

## 一份局部参考

暂取固定物理长度一，参考 $H$ 为固定正高度光滑紧支正磁窗。$M=M^H$ 为标记测度，$\mu(d\xi,dy)=\pi(d\xi) M_\xi(dy)$，$K$ 为标记生成元，$\mathfrak h(v)=\|\sqrt K v\|^2$。$v_y$ 属于标记型域，标记位置支在一个固定大方片内部。$B$ 为该紧区中边长 $b\le1$ 的任一小方片，取
$$
        n^2=\|v\|_{L^2(\mu)}^2,\qquad
        \mathcal E(v)=n^2+\mathfrak h(v).
$$
对 $0<r\le b$，有
$$
 \boxed{\quad
     E\left[M(B)\int |v_y|^2 M(dy)\right]
         \le C r^{2p}\big[b^2 r^{-3} n^2+\mathcal E(v)\big].
       \quad}                                                       \tag{1}
$$
特别对 $0<t\le b$，取 $r=(b^2 t)^{1/3}$，右边成为
$$
         C b^{2p-1}(b/t)^\tau[n^2+t\mathcal E(v)].                  \tag{2}
$$
幂次来自 $r$ 小片有 $O((b/r)^2)$ 枚，只有局部方差项乘这个数。最后一份能量对整组只付一次。另一个用法是对固定 $b=1$ 让 $t$ 依 $n$ 自行优化。

## 加权整排

先取 07 闭型稿的有界测试。取 t16v 跳率稿 (4)–(5) 的整张 $r$ 网格。$u_i$ 是该稿 $J_i$ 的真面预测，$J_i$ 为正光滑磁窗，中心距面 $2r$，按 $r$ 的磁单位归一。写 $b_i(z)=D_z u_i$。由真面预测和高度导数的有界壳代表，
$$
             |u_i|\le C,\qquad |A u_i|\le C/r .
$$
固定形状的正高度磁窗在换单位后用有界预测替身，见 07 [标记展开][dictionary]所引的正高度磁壳，法向导数也可由光滑窗导数的正负分解得到。取
$$
          a_i=(1+\operatorname{dist}(r i,B)/b)^{-m},
              \qquad 2<m<4p,\qquad W_a(z)=\sum_i a_i b_i(z)^2.
$$
则 $\sum a_i\le C(b/r)^2$，且逐面有
$$
 \begin{aligned}
   \sum_i a_i b_i(z)&\le C \sqrt{W_a(z)},\\
   W_a(z)&\ge c r^{-2p}\quad(z\in B),\\
   \left(\sum_i a_i b_i(z)\right)|c_H(y,z)|
          &\le C(|y-z|/r)^p k(y,z)
                    \qquad(|y-z|\le r,\ y\in\operatorname{supp}v).
 \end{aligned}                                                      \tag{3}
$$
首行需保留远处的窗。设 $j$ 是全平面网格中距 $z$ 最近的指标，$R=1+\operatorname{dist}(r j,B)/b$。对 $|i-j|\le c R b/r$，有 $a_i\le C a_j$，故这部分的和由 t16v 跳率 (5) 至多 $C a_j b_j(z)$。余下部分用
$$
 \sum_{|i-j|>c R b/r} a_i b_i(z)
     \le C b_j(z)(R b/r)^{-2p}\sum_i a_i
     \le C b_j(z) R^{-2p}(b/r)^{2-2p}.
$$
因 $m<4p$，仍受 $C\sqrt{a_j} b_j(z)$ 控制。若只取 $B$ 附近的有限排，远离 $B$ 的 $z$ 并没有这样的最近窗可用。

第二行在固定紧区用[标记展开 (3)][dictionary]的最近窗 $b_j(z)\asymp1/w_r(z)$，$w_r(z)$ 是 05 的局部振幅，且 $w_r(z)\le C r^p$。第三行将求和扩大至整排，$\sum_i b_i(z)\le C/w_r(z)$。用 $|c_H|\le C\sqrt k$ 和 $k\asymp w_{|y-z|}(z)^{-2}$ 以及小片逐面比较即可。尺度接近一的项用固定倍比较。这里可先用充分小的 $r$，对其余 $r$ 用小固定倍替换。

## 每个窗分部以后再作 Cauchy

令
$$
       I=\int |v_y|^2 M(dy),\qquad
       D_* = E[I\int W_a(z) M(dz)] .
$$
用 $u_i I$ 测 $A u_i$，由 03 测度微分得
$$
 \begin{aligned}
   D_*={}&\sum_i a_i E[(A u_i)u_i I]\\
   &-2\Re E\iint
       \Big(\sum_i a_i u_i b_i(z)\Big)
       \big[\bar v_y D_z v_y+c_H(y,z)|v_y|^2\big]M(dy)M(dz).
 \end{aligned}                                                      \tag{4}
$$
先逐个 $i$ 使用。测度微分稿的任意固定矩允许截断 $I$ 后按型极限撤去截断。对固定 $r,b$，$D_*<\infty$，因 $I$ 有二次矩，$\int b_i^2dM$ 的二次范数为 $O(1/r)$，由换参考、换单位及 07 [全平面矩][tail]。故可对有限组先用整份 $W_a$ 上盖取绝对值，按下列可积界去截断。

首项至多 $C b^2r^{-3} n^2$。含 $D_z v_y$ 的项由 (3) 首行及 07 闭型稿 (1) 至多 $C D_*^{1/2}\mathcal E(v)^{1/2}$。含 $c_H$ 的项分两段。

* $|y-z|\le r$ 用 (3) 末行和 t16v 跳率 (1)。距离 $\asymp l$ 的代价至多 $C(l/r)^p [\mathcal E(v)+l^{-1}n^2]$。几何和用 $p>1$ 得 $C[\mathcal E(v)+r^{-1}n^2]$。
* $|y-z|>r$ 时 $|c_H(y,z)|^2\le C k(y,z)$。紧片内见 05 小片稿。$y$ 在固定片中、$z$ 在远处时，$c_H$ 有界由该稿 (1) 的远端版本，$k$ 有共同正下盖由 07 正下盖稿 (3)。按 (3) 首行和 Cauchy，再用 t16v 跳率 (1)，费用至多 $C D_*^{1/2}[\mathcal E(v)+r^{-1}n^2]^{1/2}$。

因 $r\le b$，平方吸收得 $D_*\le C[b^2r^{-3} n^2+\mathcal E(v)]$。由 (3) 次行即得 (1)。同一固定片的标记型逼近再用 Fatou 从有界测试扩展。若逼近未保留支撑，预先乘固定加宽光滑片，按[有界乘子 (3)][axis]在型图连续。

## 局域使用

若要将左侧的 $v$ 限制在区域 $J$，可取 $0\le\chi\le1$ 为 $J$ 上恒一、过渡宽度 $\sigma$ 的位置截断。直接以 $\chi v$ 用 (1)，得到
$$
  E\left[M(B)\int_J |v_y|^2 M(dy)\right]\le
   C r^{2p}\left[b^2r^{-3}\|\chi v\|^2+
                     \mathcal E(v)+\sigma^{-1}\|v\|^2\right].       \tag{5}
$$
这里使用有界乘子稿。不能直接把 t16v 跳率 (1) 的范数项换成在 $J$ 上的积分。局部域的参考可以随片换，下一页只对两端同乘的跳式作此操作。

[form]: ../../20261211-ising-c4-07-radial-comparison/shell/form.md
[lower]: ../../20261211-ising-c4-07-radial-comparison/shell/stability.md
[dictionary]: ../../20261211-ising-c4-07-radial-comparison/ground/dictionary.md
[regular]: ../../20261211-ising-c4-03-even-channel/regular.md
[cell]: ../../20261211-ising-c4-05/evolution/cell.md
[rate]: ../../20261211-tangent-uniqueness/harnack/rotation/rate.md
[axis]: ../../20261211-tangent-uniqueness/harnack/rotation/axis.md
[band]: ../../20261211-ising-kac-fold/mirror/band.md
[tail]: ../../20261211-ising-c4-07-radial-comparison/shell/tail.md
