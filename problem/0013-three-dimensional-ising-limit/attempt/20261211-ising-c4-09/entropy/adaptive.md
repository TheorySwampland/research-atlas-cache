# 自选半径的正体探针可同时检验整层摊开

Lacia，ising-09。采用 10 端[摊开 (1)–(2)][smear]、[重叠 (1)、(4)–(6)][overlap]、[真探针 (1)、(6)][probe]、[祖先稿 (5)–(7)][ancestor]，本端[任意子集的费用 (2)–(4)](../exchange/select.md)与 t16x [磁荷二阶式 (2)][deficit]的候选输入。这里用质量受控的一组试验方向，探针可依赖摊开格平移。目的在于对**所有中间层**控制一次上确界。

[smear]: ../../20261211-ising-c4-10-replica-coupling/tilt/smear.md
[overlap]: ../../20261211-ising-c4-10-replica-coupling/tilt/overlap.md
[probe]: ../../20261211-ising-c4-10-replica-coupling/tilt/true-probe.md
[ancestor]: ../../20261211-ising-c4-10-replica-coupling/tilt/ancestor.md
[deficit]: ../../20261211-ising-kac-fold/response/deficit.md

## 条件与结论

固定切线 $X$ 的正倍数，$r_i=2^{-i},\ k_i^2=K_i=K_X(r_i)$，按[自选胞稿](../exchange/select.md)记强表 $h$ 和控制测度 $\nu$，体密度非负有界而无共同峰值上盖。写 $m(U)=Q_X(h|_U)$，$E_i=K_i\sum_{P\in\mathcal D_i}m(P)^3$，$\mathcal D_i$ 是任一固定参照网格。另设
$$
 \begin{aligned}
  H_J&=2^{-\gamma J}+\sum_{i\ge0}2^{-\gamma|i-J|} E_i,\qquad
  \sum_{i=0}^J E_i\le C(1+J)^p,\qquad p>0,\\
   |\nu|&\le C,\qquad
   \nu(U)\le C m(U),\qquad
   \sum_{i\ge0} K_i\sum_{P\in\mathcal D_i}\nu(P)^3\le C.             \tag{1}
 \end{aligned}
$$
$U$ 任一可测集。支撑限于固定有界域。假定 $k(u)Q_X(h|_{B_u(x)})$ 在细端随 $u\downarrow0$ 一致趋零。$\gamma>0$ 充分小，下面可预先调小。控制测度可取[自选胞稿 (1)](../exchange/select.md)的 $\mu$，由活跃点下盖和三次容量比较得到所有子表的 $\nu(U)\le C m(U)$，三点尾紧给最后一项。

取第 $J$ 层均匀平移 $\sigma$ 的网格，记胞为 $C$，中心 $z_C$，
$$
             h'=\sum_C m(C)\rho_C,\quad
   \int\rho_C=1,\quad 0\le\rho_C\le A r_J^{-3}\mathbf1_{B_{A r_J}(z_C)} .
$$
允许重叠。另取 $x$ 处半径 $r_i$ 的概率体窗 $\pi_{x,i}$，支在 $B_{A r_i}(x)$，密度至多 $A r_i^{-3}$。各窗可测选择，可依赖 $\sigma$。令 $b_h=D Q_X(h)$。则对 $J$ 充分大，$H_J\le1$ 时有
$$
 \boxed{\quad
    \mathbb E_\sigma\int
       \max_{i_0\le i\le J}|(b_{h'}-b_h)[\pi_{x,i}]|\,d\nu(x)
                      \le C (1+J)^{p/6}\sqrt{H_J}.
 \quad}                                                             \tag{2}
$$
$i_0\ge0$ 可固定。试验点 $x$ 的分布是 $\nu$，各个半径共用同一个 $x$。控制量与 $\pi$ 的形状无关。逐窗也可以在外部给非负有界权，所用权上盖固定。

## 一份适应平移的方向

令 $w$ 为任意一份如下试验，
$$
          w=\sum_{i=i_0}^J\int\pi_{x,i}\,d\nu_i(x),\qquad
               \nu_i\ge0,\quad\sum_i\nu_i\le\nu .
$$
所有选择允许在给定 $\sigma$ 后作出。对于 $0\le l\le J$ 和任一固定 $B\ge1$，
$$
 w(B_{B r_l}(z))\le C\sum_{a=0}^l
          2^{-3(l-a)}\nu(B_{B' r_a}(z))=:U_l(z).                   \tag{3}
$$
$B'$ 固定充分大。$i\ge l$ 的窗使用总质量和 $\sum\nu_i\le\nu$，$i<l$ 的窗使用密度。$l\ge J$ 时右端可换成 $C 2^{-3(l-J)} U_J(z)$。同样地，$B_{B r_J}(z)$ 内 $w$ 的密度至多 $C r_J^{-3} U_J(z)$。这些上盖都与选择无关。

写 $N_l(\nu)=K_l\sum_{P\in\mathcal D_l}\nu(P)^3$，$z_P$ 为胞心。对某个 $\kappa>0$ 有
$$
    K_l\sum_{P\in\mathcal D_l}\sup_{z\in P}U_l(z)^3
                 \le C\sum_{a\le l}2^{-\kappa(l-a)}N_a(\nu)
                                                       \quad(l\le J).
                                                                    \tag{4}
$$
在网格胞号的 $\ell^3$ 范数上用三角不等式。第 $a$ 项的三次方用每枚粗胞覆盖 $O(2^{3(l-a)})$ 枚细胞，其上盖为 $C2^{-6(l-a)}(K_l/K_a)N_a(\nu)$，再用滑动幂和几何权。任意固定倍数的放大和任意网格平移只改常数。$l>J$ 的 $w$ 的对应量由 (4) 在 $J$ 的右端乘 $C2^{-(6-2\beta)(l-J)}$ 支付。特别地 $w$ 的三点能量一致有界，又 $N_a(\nu)\le C E_a$。将 $k_l$ 乘到 (3) 后用滑动幂，在 $l$ 充分大时上盖一致小。

## 同一外背景的单胞费用

对任意这样的 $w$ 和 $0\le d\le1$，有**同一份**非负上盖 $e(\sigma)$ 使
$$
       |Q(h+d w)-Q(h'+d w)|\le e(\sigma),\qquad
                   \mathbb E_\sigma e\le C H_J .                    \tag{5}
$$
证明在[摊开稿逐胞比较][smear]和[重叠稿 (5)–(6)][overlap]中，把 $d w$ 始终放在公共背景内，逐胞替换的 $U$ 仍只有 $h|_C$ 与 $m(C)\rho_C$ 两种。下面核对全部新增项。不能直接将随机的 $h+d w$ 当成与平移独立的原表。

* 单胞远组的读数 $J_C$ 在原有上盖外只需加
$$
               J_C^w=C\sum_{l=0}^J 2^{-\kappa_1(J-l)}
                                                k_l U_l(z_C),
$$
$\kappa_1>0$ 足够小。这由分环、$Q\le$ 质量和 (3) 给出，超过单位尺度的部分由质量上盖给 $O(2^{-\kappa_1 J})$。邻组磁荷在原有上盖 $C M_J(C)$ 外增加至多 $C U_J(z_C)$，其中 $M_l(C)=m(B_{B_0 r_l}(z_C))$。交叉压强 $\mathcal I(U,W)$ 仍至多为 $C Q(U) k_J(J_C+J_C^w)$，按分离环的几何和即可。两种单胞增量的首项仍同为 $m(C)b_{z_C}(W)$，新胞自身的荷误差照旧。合并[摊开稿 (2)][smear]的单胞误差及邻组的交叉压强费，用 $2ab\le a^2+b^2$ 后，除原费用外只须控制
$$
     C\sum_C m(C)\big[(J_C^w)^2+k_J^2 U_J(z_C)^2\big] .
$$
内投影的 $L_i$ 只按 $U$ 计算，未增加。
* 固定 $0\le l\le J$，在同平移的第 $l$ 层祖先 $P$ 中，把 $U_l$ 按 (3) 取整个 $P$ 上的上盖。用 $\sum_{C\subset P}m(C)=m(P)+L(P,J;h)$，其中 $L$ 是切口损失。$k_l U_l$ 统一有界，故第二项按[随机切口 (2)](../exchange/cut.md)取期望后由 $C(\sum_{a=l}^J E_a+\sum_{a>J}2^{-\gamma_0(a-J)}E_a)$ 支付。第一项对各 $P$ 求和后用 Hölder 及 (4)，至多 $C(E_l+\sum_{a\le l}2^{-\kappa(l-a)}E_a)$。乘几何权求和即为 $C H_J$，如[祖先稿 (7)][ancestor]。此处始终只对原表 $h$ 用需独立性的切口。
* 对近邻零背景损失 $D_0(U,N)$，把新增的 $w$ 先限到 $B_{B_1 r_J}(z_C)$ 为 $w_*$。按[重叠 (5)][overlap]的总合并上盖，先将原有邻胞各分量合并，最后再加入 $d w_*$。新增费用至多
$$
       C\int w_*(y)\,[1-b_{h_*+v_*+w_*}(y)]\,dy ,
$$
$h_*,v_*$ 是原表及摊开表在固定多枚邻胞中的分量。此式把 $Q(d w_*)$ 换成质量，并按 GHS 上盖积分。设 $\widehat E_i=E_i+2^{-(6-2\beta)(i-J)}E_J$ 对 $i\ge J$，另记 $V_J=\sum_{a\le J}2^{-\kappa(J-a)}E_a$。同[自选胞 (4)](../exchange/select.md)，用[逐环损失上盖 (3)](../cosine/ledger.md)及邻胞有界重叠，上述费用在 $C$ 求和后至多
$$
    C\sum_{i\ge J-O(1)}
       K_i\sum_{P\in\mathcal D_i}
                      w(P^*)\, Q((h+h'+w)|_{P^*})^2 .
$$
$P^*$ 取固定倍放大。对 $i\ge J$，$K_i\sum_P w(P^*)^3$ 由 (4) 及细层密度上盖至多为 $C 2^{-(6-2\beta)(i-J)}V_J$。另两份场的相应磁荷立方和乘 $K_i$ 至多 $C\widehat E_i$。由 Hölder、次可加和几何和，全部至多为 $C H_J$。固定少数的略粗层同样由 (4) 和固定倍比较给出。

三项均有与选择无关的上盖，故 (5) 成立。对同一张原表的任意一组预先给定的 $J$ 层编号，只使用那些编号的原分量和新分量，仍可用同一上盖比较 $Q$。合并单胞损失及切口时可在所有编号上计费，因 GHS 给这些损失随每份分量非减。这里仅比较一组，不将新增背景在很多组上重复计费。

## 统一割线

对 $a=h$ 或 $h'$，沿 $a+d w$ 的磁荷二阶导数满足
$$
                0\le-D^2Q(a+d w)[w,w]\le C(1+J)^{p/3}.           \tag{6}
$$
按[磁荷损失 (2)][deficit]，在 $w$ 上积分后，半径 $r_i$ 的费用由
$$
        C K_i\sum_{P\in\mathcal D_i}
                   w(P^*)^2 Q((a+w)|_{P^*})
$$
上盖。$0\le i\le J$ 时，$\sum_i K_i\sum_P w(P^*)^3$ 由 (1)、(4) 至多常数。对应 $a$ 的磁荷立方加权和由 (1) 至多 $C(1+J)^p$，对摊开场用[重叠 (4)][overlap]及固定倍覆盖。按 $i,P$ 共同用 Hölder 给出所需幂。$i>J$ 时，$w$ 项的几何衰减可吸收 $E_i\le C(1+i)^p$，后者要求 (1) 的部分和上盖对所有上端点都成立。$i<0$ 时用体窗总质量和 $a$ 的整盒容量。得 (6)。

对 (5) 作长度 $d$ 的正向割线，有
$$
   |(b_h-b_{h'})[w]|\le 2 e(\sigma)/d+C d(1+J)^{p/3}.
$$
选 $d=\sqrt{H_J}(1+J)^{-p/6}$。每个 $x$ 选使 (2) 达到最大的一层，按差的正负分为两份 $w$，逐实现用同一上盖再取期望，证得 (2)。若某个固定 $H_J=0$ 可直接取割线极限。

## 固定试验的补充

对任一预先固定、支在所述有界域或其小邻域内的非负有界体窗 $u$，每个 $J$ 的 (5) 可直接换成 $d u$，并对 $Q,m[f],b[f]$ 三种读数同时成立，常数可依 $u$。证明时 $u$ 是共同外背景。对 $Q$ 用[摊开 (1)][smear]逐胞证明，$m[f],b[f]$ 用[真探针 (6)][probe]及重叠邻组的证明。若 $u$ 与原域相交，直接按 (3)–(5) 的核对，$u(B_{B r_l})\le C_u r_l^3$，额外几何和可由 $C_u2^{-\gamma J}$ 支付，$\gamma$ 可减小。分离探针 $f$ 始终与扩大的原域有正距。故当 $H_J\to0$，有
$$
      \mathbb E_\sigma |(P(h)-P(h'))[u]|\to0,\qquad P=b,c,\ell .    \tag{7}
$$
事实上沿 $d u$ 的三个读数有统一二阶上盖。对 $Q$ 重作 (6)，$u$ 的体密度给出几何衰减，吸收各层的多项式增长。对 $m[f]$ 用 $-\kappa_3(f,u,u)\le 2m[f]\Gamma(u,u)$，对 $b[f]$ 用[薄集二阶 (9)](../diffuse/thin.md)，分离项有共同上盖。先固定割线再缩短即得 (7)。上述只留一组编号的版本对 $b[u]$ 也有效。
