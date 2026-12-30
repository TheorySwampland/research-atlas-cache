# 只检验一个高度的整面迹

**候选等价条件，上盖待证。** 用[单高度恢复 (1)](trace.md)、[整面传递 (5)](plane.md)、[固定倍率选择 (4)](stress.md#两种外门)和 10 端[法向流局部化 (1)–(5)](../../20261211-ising-c4-10-replica-coupling/boundary/locality.md)。从每一枚实际切线都有尺度律到 Comparator C，还需 07 端[有限阶共轭](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)及[量词归约](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)，这条长链此处未独立复核。

取同一体窗的方差归一化，记 $X^{[a]}=X(a\,\cdot)/a_X(a)$，其中 $a_X(a)$ 是相应标准差。对任意一枚实际归一切线 $X$，设
$$
                r_m=2^{-m},\qquad Y_m=X^{[2^m]} .
$$
在 $Y_m$ 的两份独立副本上，考虑如下奇光滑面柱函数 $G_m$。

* $0\le\nabla_zG_m\le g(z)$ 逐表成立，$g$ 是同一固定光滑紧支面概率窗。$G_m$ 可限制为水平正方形群不变。
* 底窗是同一径向概率窗在宽度 $\rho_m$ 的平移，$c m\le\log(1/\rho_m)\le C m$ 且 $\rho_m\le r_m$。可限制叶中心在 $\rho_m\mathbb Z^2$ 的同一紧片。窗数、各固定正阶变分及其各固定阶位置导数的上确界至多 $e^{C_j m}$。
* 对某个 $\gamma>0$ 有 $p(G_m)+d(G_m)+q(G_m)+\|G_m\|_2\le C e^{-\gamma m}$。各项在 $Y_m$ 计算，常数可依序列。

用 [10 端的线性扣除项](../../20261211-ising-c4-10-replica-coupling/boundary/flux.md#公式)，则
$$
 \boxed{\quad
  \text{Comparator C}\quad\Longleftrightarrow\quad
    \forall X,\ \forall (G_m),\quad
        \liminf_{m\to\infty} R_{r_m,Y_m}^{\Theta}(G_m)\le0 .
       \quad}                                                       \tag{1}
$$
$\forall (G_m)$ 允许共同窗和常数随序列选取。这里没有跨高度绝对积分，不用逐片绝对值，也不要求跨轨道常数一致。若把 $R^\Theta$ 换为未扣项的绝对值 $|B^\Theta|$，同样成立。此时使用[未扣项判据](trace.md#水平零动量范数)即可，不依赖[双层障碍](obstruction.md)。

## 将一枚真探针放在中间尺度

若 C 成立，固定单位的唯一切线在全部重新归一的伸缩下不变，连续乘法性给尺度律。分离迹为零，故 (1) 右侧成立。

反之，若有一条实际切线 $X_*$ 无尺度律，由[单高度恢复 (1)](trace.md)可选 $u\in(1,2)$ 和一枚光滑递增奇柱 $V_*$，各阶正次偏导有界，$p(V_*)=1$，且 $R_{u,X_*}^{\Theta}(V_*)>0$。取 $X=X_*^{[u]}$ 并将读数也重标成
$$
                  V(d)=a_{X_*}(u)^{-1}
                            V_*(a_{X_*}(u)d(\cdot/u)).
$$
则 $p_X(V)=1$，$R_{1,X}^{\Theta}(V)=b_0>0$。这是[应力单位 (3)](../../20261211-conformal-locality/stress/separated.md#单位换算)和[法向流定义](../../20261211-ising-c4-10-replica-coupling/boundary/locality.md)的直接换元。特别 $Y_m^{[r_m]}=X$ 对每个 $m$ 精确成立。

在 $Y_m$ 上取[逐片稿 (4)](stress.md#两种外门)的 $W$，词长 $n=\lfloor \epsilon m\rfloor$，$\epsilon>0$ 待取小。以 $r=r_m$ 作该稿的固定间距倍数求积，微观门取上述 $V$，得 $G^*$。令 $J_t(z)$ 表 10 端[法向流局部化 (1)](../../20261211-ising-c4-10-replica-coupling/boundary/locality.md)的插入，改用如下壳代表
$$
   Z_{r,z}=2 r^3(\Theta^{(1)}-\Theta^{(2)})(z,r)
                              -2 k_{Y_m}(r) r^2 J_r(z).
$$
在[整面稿](plane.md)的归一中 $\frac{1}{2r^2}\int\mathcal L_+[Z_{r,z}G]\,d^2z=R^\Theta_{r,Y_m}(G)$。$Z_{r,z}$ 的微观代表正是 $X$ 单位下 $Z_{1,0}$ 的平移重标。$k_{Y_m}(r)=k_X(1)$，应力和法向流都在半径 $r/4$ 的小壳上有统一范数。于是对任意充分大的固定 $M$，
$$
       R^\Theta_{r,Y_m}(G^*)
             = b_0\,d_{Y_m}(W)
                +O_L(M^{-\delta})+O_L(r^\delta)
                      +O_{L,M}(e^{Cn}r^\eta),\qquad
                             \delta=2\alpha-1>0 .                  \tag{2}
$$
具体沿用[整面稿 (5)](plane.md#把整面响应传过两种选择)。法向流在固定水平大方片外的尾为 $O(r^\delta)\|G^*\|_1$，在撤掉 $Mr$ 附近网点后按[局部化 (5)](../../20261211-ising-c4-10-replica-coupling/boundary/locality.md#尾部及挖孔)有 $O_L(M^{-\delta})$ 的积分上盖。微观水平截断亦为 $O(M^{-\delta})$。所有 Taylor 项只用起始壳的有界性。一次项中壳代表乘 $V$ 是翻号奇、交换偶的局部读数，两枚磁荷均等于截至半径 $M$ 的 $b_0$，不要求两层独立分解这份代表。用同一有限分组求积和二次误差得到 (2)。

先取 $L$ 为足够大的固定二幂，再取 $M$ 充分大，最后取 $\epsilon$ 充分小，得 $R^\Theta_{r,Y_m}(G^*)\ge b_0/2$ 于全部充分大的 $m$，且 $p(G^*)+\|G^*\|_2$ 指数小。底层再按[逐片稿](stress.md#再压低两种梯度)在 $h=2^{-\lceil Bm\rceil}$ 上加一枚 $P$，词长同为 $n$。固定方片上 $R^\Theta$ 的变化由 $C r^{-2}\|\widetilde G-G^*\|_2$ 上盖，片外尾仍是 $O(r^\delta)$，故取 $B$ 大使正下盖保留。乘固定小正常数并作水平正方形群平均，真正的标量迹和法向流都保留，且得到所要求的 $G_m$。这给 (1) 右侧的反例。改取负号的 $V_*$ 还可造出相反偏移。因为被扣项在所有线性窗上为零，改符号后加线性项不改变该方向。

对于未扣的 $B^\Theta$ 要求一侧时需单独说明。若 $k(1)>0$，线性门给正值。若某条非固定切线所有高度 $k(t)\le0$，不可直接说将负响应翻号后再加线性项仍为正。无条件的未扣项版本取**绝对值**，即将 (1) 右侧的 $R^\Theta$ 换为 $|B^\Theta|$；取任意非零的单层插入值，线性项本身不为零或两门至少一项非零，(2) 保留相应绝对下盖。对扣除后的 (1) 没有这个符号问题。

故 (1) 右侧成立时每枚实际切线均有尺度律，再用 07 端的候选链得 C。此页还没有证明右侧，亦没有推出只需一条预定的原格子列。
