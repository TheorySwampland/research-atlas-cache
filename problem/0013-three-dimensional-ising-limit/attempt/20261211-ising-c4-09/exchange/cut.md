# 同磁荷摊开与任意强度的切口费用

Lacia，ising-09。这里用[正场混合损失 (1)–(2)](../cosine/conditional.md)、[有间隙的相对增量 (3)](../cosine/upgrade.md)、[同根压差 (2)](../cosine/pairloss.md)、[滑动幂][pow]及上述原稿所引候选。所需的误差与原始质量无关。相比[退化切口](../cosine/seam.md)，这里不要求整表或单胞的无量纲磁荷趋零，计费改用局部**独立**磁荷。

## 分层量

$Z$ 是任一实际磁切线的正常数倍。记 $Q=Q_Z$，$K$ 为轴二点，$k=\sqrt K$，$r_j=2^{-j}, K_j=K(r_j), k_j=\sqrt{K_j}$，$j\ge0$。固定一套二进格 $\mathcal D_j$，$h$ 为有界非负体密度，支撑在一个固定有界域内。置
$$
    m(A)=Q(h\mathbf1_A),\qquad
    E_j=K_j\sum_{A\in\mathcal D_j}m(A)^3,\qquad
    T_j=\sum_{A\in\mathcal D_j}m(A).
$$
各层 $E_j,T_j$ 可在任一平移网格上取，甚至可逐层改变平移，至多改变一个统一常数。确实同宽盒碰到的另一套格盒数有界，$m$ 单调且次可加。把盒按固定倍放大，相关和仍有同样的上盖。以下球取最大范数，宽度与半径差二倍也吸收入常数。

另取共同均匀平移的二进格 $\mathcal P_j$，平移在单位立方上取。在第 $J$ 层每枚 $C$ 里取一枚非负概率密度 $\rho_C$，有 $\|\rho_C\|_\infty\le A r_J^{-3}$。取
$$
              v=\sum_{C\in\mathcal P_J} m(C)\rho_C,\qquad H=h+v .
$$
可以在选好平移以后选密度，涉及期望时要求可测。以下记 $m_w(P)=Q(w\mathbf1_P)$。存在非随机的局部上盖 $M_j(B)$，对固定大常数 $B_0$ 和固定格 $\mathcal D_j$ 的每个 $B$，都有
$$
 \begin{aligned}
    m_H(B_0 B)&\le M_j(B),\qquad k_j M_j(B)\le C,\\
    K_j\sum_B M_j(B)^3&\le C\widehat E_j,\qquad
    \widehat E_j=E_j+\mathbf1_{\{j>J\}}\,2^{-(6-2\beta)(j-J)} E_J ,
 \end{aligned}                                                     \tag{1}
$$
其中 $B_0B$ 是同心放大，$1/2<\alpha\le\beta<3/4$ 为滑动幂的指数。常数可依 $A,B_0$。不是用 $T_J$ 去上盖 $m_H$。

当 $j\le J$，取 $M_j(B)=C m(B_1 B)$，$B_1$ 再增大固定倍。为证此式，把碰到 $B_0 B$ 的 $J$ 层胞用固定数目颜色染色，同色不同胞间距大于 $M r_J$，$M$ 固定充分大。在每枚胞将原场换成 $m(C)\rho_C/4$，逐胞只留同色。由[相对增量 (3)](../cosine/upgrade.md)，在任意其余同色正场背景上，换入场的增量不大于换出场的增量。两者都由该胞单独磁荷乘同一个外梯度近似，相对误差取至多 $1/3$，且换入场的磁荷至多 $m(C)/4$。因而同色总荷在替换后至多为 $m(B_1 B)$。用非负方向凹性撤去 $1/4$，再对颜色按次可加性相加。容量上盖 $k_j m(B_1 B)\le C$ 用[整盒硬钉][cap]。对 $j>J$，取
$$
     M_j(B)=m(B_0 B)+ C\,2^{-3(j-J)}m(B_2 A_B)
$$
其中 $A_B$ 是 $B$ 的固定格 $J$ 层祖先，$B_2$ 固定充分大。第二项直接用密度上盖。每枚祖先有 $2^{3(j-J)}$ 枚后代，$K_j/K_J\le C2^{2\beta(j-J)}$，得 (1)。

## 随机切口

取 $P\in\mathcal P_a$，$a\ge0$。允许把 $P$ 换为同心放大固定奇数倍的 $P^*$，视为有限枚同层胞的并。对 $b\ge a$ 定义
$$
   L(P^*,b;w)=\sum_{C\in\mathcal P_b,\ C\subset P^*}m_w(C)-m_w(P^*) .
$$
如 $P^*=P$ 可取任意非负整数 $b-a$。对数目固定的邻胞并也有同样结论。存在 $\gamma>0$，使
$$
 \boxed{\quad
   \mathbb E\sum_{P\in\mathcal P_a} L(P^*,b;H)
      \le C\left(\sum_{l=a}^b\widehat E_l+
                    \sum_{l>b}2^{-\gamma(l-b)}\widehat E_l\right).
       \quad}                                                       \tag{2}
$$
不需条件于摊开后的 $H$ 再取均匀平移。若 $\{w_i\}$ 满足 $0\le w_i\le H$，且对各 $P^*$，不同 $w_i$ 分别只用不交的 $b$ 层胞集，则其各自 $L$ 之和也由同一份右端支付。事实上 $L$ 随场逐项非减，由 GHS；在不同 $b$ 层胞组内先分别合并，随后合并余组，第一次产生的损失和不超过总损失。

### 单层

先在每枚 $a$ 层父胞中分开八枚儿子，或在 $P^*$ 中分开固定多枚 $a$ 层胞。逐个加入儿子，损失是若干个非负的 $D_0(u,v)=Q(u)+Q(v)-Q(u+v)$。沿[切口稿](../cosine/seam.md)的双重望远镜，把两端按固定格 $\mathcal D_j$ 继续拆分。先在宽度 $r_a$ 以固定数目的盒起步，宽度 $r_j$ 时一对非空盒的中心距首次达到 $M r_j$ 即停，$M$ 取大于 $P^*$ 的固定放大倍数和[条件损失 (2)](../cosine/conditional.md)所需的分离常数。另端在距离至多 $4M r_j$ 内，每枚盒只需配有界多次。每个末对的实际背景由此前加入的部分组成，均为 $H\mathbf1_{P^*}$ 的子场。

可以先删去各随机分面旁宽度 $\epsilon$ 的场再作此拆分，故深度有限。对固定 $h,J$，$H$ 的密度有共同上盖。删去部分的总质量在 $\epsilon\downarrow0$ 时趋零，所有原始各块磁荷随之收敛，故不需要先假定无限拆分无余项。

设一端的固定格盒为 $B$，$B_l$ 是它在第 $l$ 层的祖先。用 (1) 时可把 $B_0$ 取成所需的固定大常数，使每个末对的损失由
$$
                 C M_j(B)^2 \sum_{l=a}^j K_l M_l(B_l)              \tag{3}
$$
上盖。由[条件损失 (2)](../cosine/conditional.md)直接得到，因为更大半径上的二点和至多 $C K_a$，且整组都在 $B_a$ 放大固定倍的盒中。该原格式传至切线只需有限个有正距的盒对。把原格公式中磁荷除以格胞单位，二点乘格胞单位平方，固定距离带按点核传递，外尾由滑动幂支配。允许共同背景碰到两端。格逼近时分面取整，可先为分离常数留固定余量。

给定 $B$，出现该对要求 $B$ 放大固定倍后碰到一张 $a$ 或 $a+1$ 层的随机网格面，概率至多 $C2^{-(j-a)}$。一站附近可碰到的 $P^*$ 数有固定上界。式 (3) 是预先给定的确定量。对固定 $l\le j$，由 Hölder，
$$
 \begin{aligned}
     \sum_{B\in\mathcal D_j} K_l M_j(B)^2 M_l(B_l)
       &\le C 2^{j-l}(K_l/K_j)^{2/3}
                          \widehat E_j^{2/3}\widehat E_l^{1/3} \\
       &\le C 2^{(1-4\alpha/3)(j-l)}(\widehat E_j+\widehat E_l).
 \end{aligned}
$$
第一行 $2^{j-l}$ 来自后代数的立方根。乘切开概率后在 $a\le l\le j$ 求和，得到单层总费用至多 $C\sum_{l\ge a}2^{-\gamma(l-a)}\widehat E_l$，可取 $0<\gamma<\min(1,4\alpha/3)$。这一步允许 $a$ 层最大归一荷为常数量级。

先在 $P^*$ 拆成同层胞，再逐级从 $a$ 拆到 $b$，望远镜相加。每枚同层胞只用有界多次，得 (2)。若只对 $h$ 使用，不需 $\widehat E$ 中的附加项。

## 直接后果

对任意 $J$，在 (2) 取 $a=0,b=J,H=h$，利用平移格可比及固定支撑的容量上盖，有
$$
       T_J\le C\left(1+\sum_{l\le J}E_l+
                       \sum_{l>J}2^{-\gamma(l-J)}E_l\right).       \tag{4}
$$
例如若 $\sum_l(1+l)^{-p}E_l\le A_0$，则 $T_J\le C_{A_0,p}(1+J)^p$。允许总真实剂量远大于此数。式 (4) 的反向粗界 $\sum_{l\le J}E_l\le C T_J$ 可直接用[合并望远镜](../polar/magnet.md)到有限深度，末层由 $k_J m(C)\le C$ 支付。上述估计均不声称 $T_J$ 一致有界。

[pow]: ../../20261211-tangent-uniqueness/rigidity/upper.md
[cap]: ../../20261211-ising-kac-fold/extremal/capacity.md
