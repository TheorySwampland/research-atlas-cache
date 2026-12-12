# 小磁荷分组的定量余量

本页及[相对切胞](cut.md)、[随机矩形树](tree.md)尝试补上 09 端[三次幂交接稿][handoff]中的第一处缺口，采用该端[小磁荷组 (1)–(8)][packet]的记号与所列同题候选前提。下面刻意在**实际磁切线**上写定量结论。原格只须在每个固定几何下先沿实现列取极限。无需另给误差对格宽的速率。具体用到的原格投影估计都在该极限以前应用。

## 单位与基本读数

固定最近邻单位耦合三维临界零场无限自由态的一条实际磁切线，可再乘正常数。以 $K$ 表径向二点，$g(r)=\sqrt{K(r)}$，$|x|$ 用最大范数，标量 $K(r)$ 取轴值。使用[滑动幂][pow]
$$
     c(r/R)^\beta\le g(R)/g(r)\le C(r/R)^\alpha,
            \qquad \tfrac12<\alpha\le\beta<\tfrac34,\qquad 0<r\le R.
$$
非负紧支有界密度 $h$，$Q(h)$ 为远端磁荷，$b_x(h)$ 为它的站梯度密度，
$$
  \mu_h(dx)=h(x)\int_0^1 b_x(th)\,dt\,dx,\qquad |\mu_h|=Q(h).
$$
限制在集合 $C$ 的读数写 $h_C,Q_C,b_C,\mu_C$，偶尔以 $C$ 代指该份场。有 $0<b_C(x)\le1$，$\mu_C\ge\mu_h|_C$，以及
$$
  0\le Q(h)-Q_C\le\mu_h(C^c),\qquad
                        |\mu_h-\mu_C|_{\rm TV}\le 2\mu_h(C^c).    \tag{1}
$$
$|\cdot|_{\rm TV}$ 表全变差质量。前两条单调性及 (1) 由 GHS 及同题[分配稿 (1)][packet]。严格正可用[删图稿 (2)][delete]下盖 $b_x\ge M(h)^{-2}$，$M$ 为零场归一矩母函数。对每个固定密度，其分片、割取球、平移矩形，原格以各格胞真实积分作剂量，磁荷按相同场单位读出。对 $Q$ 用[磁荷传递][charge]，对 $b$ 及两点标记用[固定位置极限][point]和[弱尺度稿的传递][scale]。在任意紧盒上，对角二点由可积幂 $C|x-y|^{-2\beta}$ 支配，Wick 展开和有界密度逼近可传到上述有界可测密度。若边界处有格胞取舍，可丢掉一层后取极限。本文涉及的切面、球面都是零体积。固定有限站表的场可先有穷，沿格宽实现时单站剂量趋零，恢复或撤去某一枚读数站的本地剂量不改变极限。

记 $\rho(x,y,z)$ 为零场负四累积量的一枚标记以二点除去后送远所得的三标核。使用[三边稿 (3) 及碰撞估计][stretch]、[全几何四点 (2)][growth]。它非负、三槽对称，在直径 $D>0$ 上
$$
   \rho\asymp g(D)^2,\qquad
   |\rho(x',y',z')-\rho(x,y,z)|\le C u^\gamma g(D)^2              \tag{2}
$$
当三个位置各移动至多 $uD$、$u<1/10$，$\gamma>0$ 可缩小。为说明幂模，若最短边至多 $D u^a$（$0<a<1$ 待选），两表都用碰撞估计换成两倍直径二点，余量有幂；该二点的相对位移有幂模，亦可直接用径向谱表示。否则每站先在半径 $cDu^a$ 的小界面投影，移位后的差按[奇块相对投影 (3)][odd]至多 $C u^{(1-a)\gamma_0}g(Du^a)$。在 $CD$ 盒内取三份投影的乘积，远端磁荷的范数至多 $C/g(D)$，故只额外损失 $C u^{-3a\beta}$，足够小的 $a$ 即可。三份乘积中各 Wick 项同理，单站的磁荷精确为一。

## 结论

若 $h$ 支在 $r\le |x|\le B r$，$B\ge2$，$\theta=g(r)Q(h)$，则对某个 $c>0$ 与有限 $N$，
$$
 \boxed{\quad
 \left|1-b_0(h)-\tfrac12\iint\rho(0,y,z)\,d\mu_h(y)d\mu_h(z)\right|
                       \le C B^N \theta^{2+c}.\quad}              \tag{3}
$$
常数不依场峰值与 $r$。以下称多项式费用时均指有限个几何倍率的乘积的某一固定幂，指数可增大。只须在 $B^N\theta^c$ 小时精证，因其余范围左端至多 $C B^{N_0}\theta^2$。后者用 $1-b_0\le m_h(0)Q(h)$，以及[单环磁化][annulus]和逐环的 $Q(h_j)\le Q(h)$ 即得，核项由 (2)。

## 相对位置和分片

这里先在原格操作。设一份场 $u$ 与测量集合 $P$ 均在 $B_{Br}$ 内、相距至少 $ar$，$0<a\le1$。用 $W_u$ 表指数权除零场期望，$\pi$ 表条件到 $P$。有
$$
     \|\pi W_u-1\|_\infty\le C(B/a)^N g(r)Q(u)                    \tag{4}
$$
只要求右侧足够小。确实，在作用站添叶并接为自由鬼点，把 $P$ 以 $O((B/a)^3)$ 枚有完整无场大缓冲的小盒覆盖，由本端[实际振幅 (2) 的证明][ampl]，每盒接线时对鬼点的影响至多 $C g(ar)Q(u)$。该证明先在各盒中心以远点和鬼点作二访，全图二点由 GKS 补回，再用单端式，无须整份源只占小盒。用 GHS 合并盒子，对鬼点接线读数使用[任意共同背景赔率 (3)][odds]。只在接线二点足够小时使用赔率上界，这给 (4)。同一理由，对任意已有实背景加入 $u$，在 $P$ 上的新旧相对密度偏一也满足 (4)，因为接线参数仍在撤去共同背景后估计。

还需一阶展开。令 $\theta=g(r)Q(u)$，在 $C(B/a)^N\theta^c$ 充分小时，
$$
 \left\|\pi W_u-1-\sum_i\mu_u(i)\pi\sigma_i\right\|_\infty
                     \le C(B/a)^N\theta^{1+c}.                    \tag{5}
$$
先用边长 $\delta r$ 的平移网格，$\delta<a/C$，丢去每轴距网格面至多 $\eta\delta r$ 的小带。可使三带合计的**单独磁荷**至多 $C\eta Q(u)$。证法按[交接稿][handoff]的提示。每轴取 $m\asymp1/\eta$ 个平移，使对应小带间距至少 $2\eta\delta r$。各带指数权投到自己的无场近界面，由 (4) 归一后分别为 $1+Z_l$，$\|Z_l\|_\infty\le C(B/(\eta\delta))^N\theta$。不同带的邻域互不接触，故可先作此投影再相乘。用 $\sum_l\|Z_l\|_\infty\le1/4$ 时的二次余项界 $C(\sum_l\|Z_l\|_\infty)^2$，在半径 $CB r$ 盒用 $\ell$ 的一次范数上盖，得到
$$
          \sum_l Q(u_l)\le Q(u)+C(B/(\eta\delta))^N\theta^2/g(r).
$$
用到了合并后的场不超过 $u$。在多项式费用乘 $\theta$ 足够小时，这给所选小带的上界。三轴用 GHS 相加。格上取整只用固定几何下充分细的网格。由共同背景版 (4)、(1) 和 $\|\pi\sigma_i\|_\infty\le Cg(ar)$，在 (5) 中丢带的代价至多 $C(B/a)^N\eta\theta$。

对留下的各胞 $u_l$ 以同样的分离投影、乘积及二次余量计算，令 $u'$ 为丢带后的场。则
$$
 \begin{aligned}
  \pi W_{u'}&=1+\sum_l\pi(W_{u_l}-1)
                       +O_\infty(C(B/(\eta\delta))^N\theta^2),\\
  0\le\sum_l Q(u_l)-Q(u')&\le C(B/(\eta\delta))^N\theta^2/g(r).
 \end{aligned}
$$
其中胞数至多 $C(B/\delta)^3$，已计入多项式。单胞项可先改投到 $C_0\delta r$ 的界面，其偏一振幅至多 $Cg(\delta r)Q(u_l)$，再用[有号投影][signed]，见[分配稿 (6) 后][packet]，换成 $\sum_i \mu_{u_l}(i)\pi\sigma_i$，代价至多 $C(\delta/a)^\gamma g(ar)Q(u_l)$。这里可先投到离该胞 $ar/3$ 的整界面，随后再传至 $P$，不损关于 $B$ 的一致性。分配之差用 (1) 及上式第二行。取 $\eta=\delta=\theta^{c_0}$，$c_0$ 充分小，再增大 $B/a$ 的指数，即得 (5)。

## 二次余量

用[分配稿 (7)–(8)][packet]的二胞计算。仍取 $\delta r$ 网格及相对宽 $\eta$ 的缺口，丢带费用在 $1-b_0$ 中至多 $C B^N \sqrt\eta\,\theta^2$，由[斜率 (3)][slope]及 (1) 得出。二次核改动同阶或更小。将每胞 $u_l$ 的权投到自己的 $c\eta\delta r$ 近界面，写作 $1+Z_l$，将原点自旋投到固定小比例 $r$ 的界面写作 $M$。令 $m_l=E M Z_l$。保留至二次的式子为
$$
 \begin{aligned}
   1-b_0(u')={}&\sum_l(1-b_0(u_l))\\
    &+\sum_{l<k}\big[m_l Q(u_k)+m_k Q(u_l)+E Z_l Z_k
                                     -\ell(M Z_l Z_k)\big]
           +O(C(B/(\eta\delta))^N\theta^3).
 \end{aligned}
$$
这里 $\|M\|_\infty\le C g(r)$，$\ell$ 的代价至多 $C/g(Br)$。乘积的三次尾按 $C(\sum_l\|Z_l\|_\infty)^3$ 控制，次数与胞数无关。用 (5) 在各自近界面把每枚 $Z_l$ 换成单标投影，总误差至多 $C(B/(\eta\delta))^N\theta^{2+c}$，得到 (3) 中各跨胞项。对单胞用[振幅 (1)][ampl]和 (2)，费用至多 $C\delta^\gamma g(r)^2 Q(u_l)^2$。上段的总荷上盖给 $\sum Q(u_l)\le 2Q(u)$。分配的恢复使用 (1) 和二次余量。最后另选更慢的幂 $\delta=\eta=\theta^{c_1}$ 即得 (3)。

(4)、(5) 在[下一页](cut.md)中仍以格上形式使用。上述几何参数都可按先取的切线磁荷确定，再沿实现列取格宽极限。若某一份场为零可直接略去。胞数和幂余量只要求在每份固定的切线场上有统一常数，不交换网格宽度与极值列。

[handoff]: ../../20261211-ising-c4-09/audit/handoff.md
[packet]: ../../20261211-ising-c4-09/cosine/packet.md
[pow]: ../../20261211-tangent-uniqueness/rigidity/upper.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
[point]: ../extremal/point.md
[scale]: ../../20261211-ising-c4-09/polar/weak-scale.md
[delete]: ../../20261211-conformal-locality/choice/magnetic/delete.md
[stretch]: ../../20261211-ising-c4-09/cosine/stretch.md
[growth]: ../../20261211-ising-c4-09/growth.md
[odd]: ../../20261211-tangent-uniqueness/higher/odd-projection.md
[signed]: ../../20261211-tangent-uniqueness/higher/signed.md
[annulus]: ../../20261211-ising-c4-09/annulus.md
[ampl]: ../amplitude.md
[odds]: ../../20261211-tangent-uniqueness/box/posterior.md
[slope]: ../../20261211-ising-c4-09/slope.md
