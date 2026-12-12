# 有限零线段上共用波的整表幂界

采用[正报告与算子检验 (1)–(7)](report.md)及其所列输入，另用 t16w [整列稿的外投影 (1)][grid]，07 [方片谱隙 (7)][gap]，本端[片迹比较 (2) 后][plane]，t16x [楔对偶 (1)、(5)][wedge]和[真面磁场 (3)][field]。以下只对**两楔共用的同一向量**，不将 05 [有限零线段 (1)][line]中任意两端的有号配对都当作已获幂率。

## 一枚局域算子的窄横频带

固定实际切线 $X$，记 $A_X$ 为物理能量，$k$ 为横向 $y$ 动量。$P_l$ 表给出零时半宽 $l$ 方片外记录的条件投影。令 $B$ 是半宽 $h\ge1$ 的中心方片内有界局域算子，$l\ge C_1 h$。对有界 $B$，
$$
   \|B P_l\|\le C\big[\|B\Omega\|+(h/l)^p\|B\|\big],\qquad
   \|P_l(B-\omega(B))P_l\|\le C(h/l)^{\alpha/2}\|B\| ,
                                                                   \tag{1}
$$
$\omega(B)=\langle\Omega,B\Omega\rangle$，$1/2<\alpha<1$ 为体臂幂。第一式即[整列稿 (1)][grid]。说明第二式。由于 $B$ 与方片外乘法对易，压缩为外部乘法，值为 $P_l B\Omega$。照同稿的纤维矩阵，内片和外部之间先留半宽 $2h$ 至 $4h$ 的缓冲 $m$。给出 $2h$ 方片外全部资料，$B\Omega$ 的条件均值为
$\langle\theta,B_m\theta\rangle$，$\theta$ 是内片条件密度对只给 $m$ 的参考律的平方根。把条件在半宽 $l_*=\sqrt{hl}$ 以外的资料删去，替为 $\theta_0$。有
$\|\theta-\theta_0\|_\infty\le C(h/l_*)^p$
由整列稿的证明，增大 $C_1$ 即可。对几乎处处的外部资料，两向量为单位，故这种替换的绝对误差至多 $C(h/l_*)^p\|B\|$。替后是 $l_*$ 方片内资料的有界函数，按[片迹条件比较][plane]，在给 $l$ 方片外资料后，其均值改变至多 $C(l_*/l)^\alpha\|B\|$。由塔式即得 (1)。并不要求 $B\Omega$ 在整面本身有界。

令 $v$ 为单位向量，$\langle v,A_X v\rangle\le E_0$，并有
$$
       \sup_{|u|\le4Nl}\|(e^{iuk}-1)v\|\le e_0 ,
                   \qquad N\ge1\text{ 为整数}.
$$
则
$$
 \boxed{\begin{aligned}
      \|Bv\|&\le C\|B\Omega\|
                 +C\|B\|[(h/l)^p+e_0+\sqrt{l E_0/N}],\\
      |\langle v,(B-\omega(B))v\rangle|
            &\le C\|B\|[(h/l)^{\alpha/2}+e_0+\sqrt{l E_0/N}] .
 \end{aligned}}                                                     \tag{2}
$$
事实上沿横向以步长 $3l$ 取 $N$ 个中心，记相应的外投影为 $P_{l,i}$。由 07 [方片谱隙 (7)][gap]及方片不交，
$$
       \sum_{i=1}^N\|(1-P_{l,i})v\|^2
              \le C l\int |Dv|^2 d\mu\le C l E_0 .
$$
在至少一个中心有相应平均上盖。平移该中心回原点只多付 $e_0$，故 $\|(1-P_l)v\|\le e_0+C\sqrt{l E_0/N}$。代回 (1) 即得 (2)。对许多份 $v$ 取平方和时，不必挑同一个好中心；也可直接用下节的算子范数。

## 推进和换单位

取 $0<\epsilon\le1,\ R\to\infty$，$Y=X_{[R]}$。把 $X$ 的物理向量先作 $U_\epsilon^*$ 再换成 $Y$ 的真面单位，记作酉 $V$，使时空坐标按 05 [有限零段 (2) 前][line]变成
$$
                  (u,v,y)\longmapsto
            \big(u/(\epsilon R),\,\epsilon v/R,\,y/R\big).
$$
$u=(t-x)/\sqrt2,\ v=(t+x)/\sqrt2$，动量分别记 $a,b$。$V$ 保持真空，左、右楔仍各在同侧。令
$$
   \sigma=1/48,\qquad
   R^{-\sigma}\le\epsilon R\le R^\sigma,\qquad
   P=\mathbf1_{A_Y\le R^\sigma} .
$$
对 $v=V^*P w$ 范数一，谱上有
$$
      A_X=(\epsilon a_Y+\epsilon^{-1}b_Y)/(\sqrt2 R)
                    \le R^{2\sigma},\qquad
      |k_X|=|k_Y|/R\le R^{-1+\sigma} .                              \tag{3}
$$
此处两侧按酉等距换元比较乘子。无需原动量在径向紧带，只用前向谱锥。

令 $C_0,J_0$ 是 $X$ 上左、右楔内有界算子，均局域在半宽 $h\le R^{1/24}$ 的零时方片中。允许在固定常数倍方片内。设
$$
   \|C_0\|+\|J_0\|+\|z_0\|\le M,\qquad
   \|C_0\Omega-z_0\|+\|J_0\Omega-z_0\|\le e,\qquad M\ge1 .
$$
取 $z=V z_0,\ C=VC_0V^*,\ J=VJ_0V^*$。这时[报告稿 (4)](report.md)确切为零，因为两个搬移后的算子各同另一侧的整个半面乘法对易。它们在新真面的因果支撑可以很大。用 $l=R^{1/6}, N=\lfloor R^{1/3}\rfloor$，有 $e_0\le C R^{-1/2+\sigma}$。将 (2) 分别用于 $C_0-J_0$、$J_0^* J_0$，得
$$
 \boxed{\begin{aligned}
      \|(C-J)P\|&\le C_1(e+M R^{-1/32}),\\
      \|P(J^*J-\|z\|^2)P\|&\le C_1(M e+M^2 R^{-1/32}) .
 \end{aligned}}                                                     \tag{4}
$$
确实 $\sqrt{l E_0/N}\le C R^{-1/12+\sigma}$，$(h/l)^{\alpha/2}\le C R^{-\alpha/16}$。第二行只要两面都在能带，直接用自伴压缩的数值半径。第一行则没有截输出。特别，对 (4) 中 $C-J$ 的输入允许任意有限或可数个能带向量，二次和上盖的常数不变。

## 共用波上的幂次误差

假设 $\|z_0\|\le C_*$，对每个 $H\ge2$ 有上述 $C_0,J_0$，其中
$$
   h\le C_* H,\qquad M\le C_* H^m,\qquad e\le C_n H^{-n}
                        \quad(n=1,2,\ldots).
                                                                    \tag{5}
$$
$m$ 固定。所有条件可对一族变化的实际切线共同使用。存在只依上游共同幂及 $m$ 的 $\delta,\nu>0$，使
$$
 \boxed{\quad
       \big|\langle V z_0,E_Y[F\mid\xi]\,V z_0\rangle
                    -\|z_0\|^2 E_Y[F]\big|
          \le C R^{-\nu}\|F\|_\infty .
       \quad}                                                       \tag{6}
$$
这里 $F$ 是 $Y$ 上任意体读数，支在 $|x|,|y|\le R^\delta$ 及 $R^{-\delta}\le x_3\le R^\delta$。允许 $F$ 随 $X,R$ 变化。常数只需 (5) 的有限项。特别若[报告稿 (7)](report.md)前只用 (5) 的整张表，$|b|\le1$ 的全部表在该稿选出的一个 $s$ 上也有共同的负幂。

给出可行选择。沿用[报告稿 (7)](report.md)的 $t,d,L$，取
$$
     \tau=\sigma/8,\quad D=(p-1)\tau/(4p),\quad
     B=(p-1)D/4,\quad \delta=B/4,\qquad
           t=R^{-\tau},\quad d=R^{-D},\quad L=R^B .
$$
$K_0=R^\delta,\ a=R^{-\delta}$。则
$$
 \eta=R^{B-(p-1)\tau+pD},\qquad
 D_*/R^{\sigma/2}=R^{B+3\tau/2-\sigma/2},\qquad
 Ld^{p-1} a^{-p}=R^{B-(p-1)D+p\delta} .
$$
三幂均严格为负，$(K_0/L)^\alpha$ 也有负幂。取它们的相反数和 $1/32$ 的最小值为 $\omega>0$。选 $H=R^\lambda$，$0<\lambda<\min(1/24,\omega/(4+4m))$，再选固定 $n$ 使 $\lambda(n-m)>\omega/2$。于是 (4) 和报告稿 (7) 给 (6)，可取 $\nu=\omega/2$。小 $R$ 用普通上盖即可。

## 满足假设的测试

* 取 05 [双楔磁波 (4)][packet]的 $\psi(b,k,m)=h(b)h_0(k)f(m)$，含其任意固定光动量多项式，作 $z_0$。有左右楔 Schwartz 磁场表示。在两份测试中分别把 $|u|,|v|,|y|$ 限在 $H$ 内并留各自楔边 $1/H$ 余量，取固定形状光滑截断。由边界无限阶消失和快速衰减，任意固定 Schwartz 半范数下的误差是 $O_n(H^{-n})$。在 t16x [实时间表示 (3)][field]中再把每个实时间的零面磁乘法数值截在 $[-H,H]$，复窗按实虚部分开。每个截断后的算子范数至多 $C H^2$，由积分长度。支撑在同一楔，亦在半径 $C H$ 的菱形内，故在相应真面方片内。真空向量误差为任意逆幂，由各时刻单面磁乘法作用于真空时的共同全阶矩，积分时至多损一份 $H$。这里仅在真空向量上要求逼近，未把原磁场算子当作有界。
* 对 10 [变化测试 (2) 中的共同双楔元][moving]，左右楔表示由同一推进 Gaussian 作半圈平移。将两边的实推进参数都截在 $|s|\le\log H$，每个有界局域元的支撑扩大至半径 $C H$ 的菱形内，算子范数仍有固定上盖，Gaussian 尾小于任意逆幂。若取固定群导数，可依导数阶数用有限个指数权，仍有同样的结论。固定词表的常数一致。

同一假设对有限线性组合保持，故 (6) 可极化到两份都满足 (5) 的向量。若仅知 $\phi=C_0\Omega,\psi=J_0\Omega$，没有各自两侧的表示，则 $C_0-J_0$ 未必在真空上小，本页没有据此给该异槽版 (6)。这在使用 05 的二次尾分档时需要区别。幂率不读任何磁尺度极限唯一性。

[grid]: ../../../20261211-conformal-locality/light/grid.md
[gap]: ../../../20261211-ising-c4-07-radial-comparison/exterior/gap.md
[plane]: ../../fk/subplane.md
[wedge]: ../../../20261211-ising-kac-fold/modular/wedge.md
[field]: ../../../20261211-ising-kac-fold/modular/energy.md
[line]: ../../../20261211-ising-c4-05/energy/line.md
[packet]: ../../../20261211-ising-c4-05/energy/packet.md
[moving]: ../../../20261211-ising-c4-10-replica-coupling/orbit/moving.md
