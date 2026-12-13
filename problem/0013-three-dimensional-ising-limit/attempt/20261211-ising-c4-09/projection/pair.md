# 同一项中抽两枚不同插槽，允许任意微观位置对事件

Lacia，ising-max-09。候选。用[共同盒 (1)–(5)](pulse.md)（978c0d7b）、[共同位置 (4)–(5)](site.md)（197c8cd5）、[中央选面](levy.md#选盒和切面)（688a480d）、[有源方向 (2)–(4)](active.md)（33b250bf）。单位置的每阶版本见协调端 [slot (1)–(8)](https://github.com/ACACIA0047/research-task/blob/8713a5402f87962e27a25a09c6660850fb570d17/task/research-swarm/ising/review/uniqueness/slot.md)。此处是两枚位置的联合分布，先在阶数上作指数加权。仅有两个一维边际的共同零集不足以作这一步。

## 记号及结论

用共同盒的前提，$d=-\log\rho=o(t)$，可有 $e=e_D\to0$ 或 $e$ 有正下盖。按中央选面稿的共同单位，$P=Q_l$，$E=D/2\subset Q_{1/16}$，$h_U=f_U|_P$，$f_Z=z=w/\rho,f_W=w$，$U=Z,W$。共同的实际输入为 $f=h_W$。记 $P_{j,U}$ 为 $J_U$ 的 $j$ 次齐次项，$j$ 为正奇数。$\Lambda_{j,U}$ 是 $P_{j,U}(f)$ 的正对称核乘 $df^{\otimes j}$ 后再除以 $te$。给定 $r>0$，对任一可测 $C\subset E^2$ 取
$$
   B_{U,r}(C)=t\sum_j \exp(-rtj)
          \int t^2 \sum_{i\ne k}\mathbf1_C(x_i,x_k)\,d\Lambda_{j,U}.
$$
有序对取不同的槽，允许任意逐行选取的配对规则 $C$，无需是两个位置集的直积。等价地，
$$
       dB_{U,r}(x,y)=\frac{t^2}e J^U_{xy}(\exp(-rt)f)
                 \exp(-2rt)\,df(x)df(y)\quad\text{在 }E^2.          \tag{1}
$$

对任一 $0<a<b<\infty$，在例外总盒权任意小的意义下，充分晚各行对两种次序 $(U,V)=(W,Z),(Z,W)$、任一 $r,s\in[a,b]$ 和所有这样的 $C$ 有
$$
  \boxed{\begin{aligned}
        &B_{U,r}(E^2)\asymp1,\\
        &B_{U,r}(C)\le
         C_0[\log(2+1/B_{V,s}(C))]^{-\gamma}
                       \qquad(\gamma>0).
  \end{aligned}}                                                   \tag{2}
$$
常数读固定选择，零读数按极限。以下也证明在一份同选的位置集上，原格对齐的未退步二阶测度逐对可比，且阶数尾有效可控。

## 未退步时的逐对比较

先用各自原格的 $h_U$，记 $H_i^U=D_i J_U(h_U)$。对于 $i,j\in E,\ i\ne j$，
$$
      \boxed{\qquad H_i^Z\asymp H_i^W,\qquad
             J^Z_{ij}(h_Z)\asymp J^W_{ij}(h_W).\qquad}             \tag{3}
$$
用 04 [同胞权 (1)–(3)](../../20261211-scale-information/contact/harnack.md)（6fa2cc58）、[全部内荷 (1)](../../20261211-scale-information/contact/host.md)（899dec65）、[全点权 (1)](../../20261211-scale-information/contact/equal.md)（29089b80）、[两标和 (1)](../../20261211-scale-information/contact/weighted.md)（201a15cf）。共同盒给 $J_U(h_U)\asymp1$。内点的 $H_i^U\asymp L_1(i;f_U)$ 给首项。两标和给
$$
       J^U_{ij}(h_U)/H_j^U\asymp
                \sum_{q\ge |i-j|_\infty}^{\rm dyad}
                          g_U(q)L_q(i;h_U)\tau_q(i;h_U) .
$$
$\tau_q$ 为半宽 $q$ 的截顶局部荷。取两场全部内荷比较的固定放大倍数 $L$，上调至二次幂。$q\le 1/(2L)$ 时上移至 $Lq$，各项由另一场该项的常数倍上盖，因所有局部表仍与原表相同。较大档的总量 $\asymp_L H_i^U$。下盖看一枚包含整个 $P$ 的固定档，上盖用 $L_q(i;h_U)\lesssim H_i^U$ 和几何求和。这给 (3)。同一证明适用于稍大的固定位于内部的中央集。

## 只在保留位置上要求再次增量

取 $r_0=\min(a/4,1/2)$，写 $v_U=\exp(-r_0t)h_U$，$d\mu_U=t h_i^U(v_U)\,dh_U(i)$。这里 $dh_U$ 表空间剂量。已知 $\mu_U(P)\lesssim e$。由共同位置 (4)–(5) 的证明，可同时对全部整数 $N\ge1$，使
$$
     \mu_U(E\cap\{A^W(i,r_0t)>N\})
                                 \le C e\exp(-cN) .                \tag{4}
$$
$A$ 是到固定宿主尺度的累计量，可以上移固定档。具体地，两场 $A$ 由 04 [删量 (3)](../../20261211-scale-information/contact/decline.md)（629fcd23）及逐项上移互相控制至有界加数。在共同位置 (5) 中仍能用 $e_D\lesssim d_W(D,r_0t)$，因为正规化删量导数沿删除准单减，前 $r_0$ 份至多损失常数倍下盖。对每个整数用 Markov，指数速率减半后例外总权可和。另要求所有二次幂 $K\ge1$ 同时有
$$
      J_U(h_U)-J_U(\exp(-t/K)h_U)
                                   \le C e K^{-1/4} .              \tag{5}
$$
这由共同盒 (4) 的平方和及有界宿主荷直接给出，两场均为原格剂量。

对每个 $N$ 取同一可测集 $G=G_N\subset E$，使下列估计成立，
$$
 \begin{aligned}
       \mu_U(E\setminus G)&\lesssim e\exp(-cN),\\
       a_U=t h_U|_G,\qquad
       D_{a_U} J_U(h_U)&\lesssim e\exp(CN),\qquad
              R^U_{h_U}(a_U)\gtrsim\exp(-CN).
 \end{aligned}                                                     \tag{6}
$$
$R$ 是沿方向至首根的长度。给出常数的依赖，避免从定性选点推出对数速率。先保留 (4) 的好点，此处 $H_i^U/h_i^U(v_U)\lesssim\exp(CN)$，两侧 $\mu_U$ 密度彼此至多相差此倍数，由 (3) 和[局部对数差 (1)](terminal.md)（729e0733）。对两侧取有源方向 (2) 的被积量，以 $v_U$ 及 $t h_U$ 计算。其 $\mu_U$ 积分至多 $C_{r_0}e$，因在 $v_U$ 可加 $(r_0/2)t h_U$。只保留两个被积量均不超过 $\exp(C_1N)$ 的点，$C_1$ 大固定，由密度比较给 (6) 的首行。第二行的第一界直接积分。

在 $G$ 上，对 $h_U,v_U$ 使用有源方向 (3) 的证明，局部权比至多 $C\exp(CN)$，截顶差的平方和至多 $C(1+N)$。故按有源方向 (4) 的 Cauchy 估计，$h_U,a_U$ 的两份势之和在 $G$ 上至多 $C\exp(CN)$。这里不用扩大到原格，也不需支撑外上盖。对方向测度 $H_i^U da_U(i)$ 积分，每个盒限制到向下的层只会减小和。故 04 [方向容量 (1)–(3)](../../20261211-scale-information/contact/capacity.md)（f2c24132）给出 (6) 的最后一界。

## 计全阶再截去尾部

按 $P_{j,U}(h_U)$ 的真实各项质量求和，写作 $\sum\mathrm{wt}_U$，含阶数求和。$N_G$ 为落入 $G$ 的插槽数。方向分式、(6) 及前四阶阶乘矩给
$$
       \sum\mathrm{wt}_U(tN_G)^4\le C e\exp(CN).
$$
确实 $D_{a_U}^kJ_U(h_U)=\sum\mathrm{wt}_U t^k(N_G)_k$，由 (6) 至多 $C_k e\exp(C_k N)$。另一方面，(5) 给 $\sum_{tj>K}\mathrm{wt}_U\lesssim e K^{-1/4}$。故
$$
         \frac1e\sum_{tj>K}\mathrm{wt}_U(tN_G)^2
                       \lesssim \exp(CN)K^{-1/8}.                  \tag{7}
$$
把两点都落在 $G$ 的事件取 $C'=C\cap G^2$。在 (1) 中，原格对齐的 $h_U$ 换成 $\exp(-rt) f$ 时每个 $j$ 次项仅乘
$\exp[-(rt+\mathbf1_{U=Z}d)j]$。因而 $r\in[a,b]$ 时丢掉 $E\setminus G$ 所损质量至多 $C\mu_U(E\setminus G)/e$，用 $tj\exp[-(r-r_0)tj]\lesssim_a1$，点对至少有一个端点被丢弃。余下部分去掉指数因子，再用 (3) 改成另一场原格的真实总和，$dh_Z=dh_W/\rho$。按 (7) 去掉 $tj>K$，在 $tj\le K$ 补回另一场的指数，得
$$
      B_{U,r}(C)\lesssim \exp(-cN)+
                   \exp(CN)K^{-1/8}
                         +\exp((b+1)K)B_{V,s}(C).                 \tag{8}
$$
已用 $0\le d\le t$。对充分大二次幂 $K$ 取 $N=\lfloor c'\log K\rfloor$，$c'$ 小固定。若右端读数小，取 $K$ 为 $\log(1/B_{V,s}(C))$ 的小固定倍向下取二次幂，得 (2) 次行。

总量上盖由 $\mu_U(P)$ 即得。下盖用共同位置 (1) 在 $1/K_0\le tj\le K_0$ 段给 $t\sum\mathrm{wt}_U N_E\gtrsim e$，该段总质量至多 $C_{K_0} e$。Cauchy 给 $t^2\sum\mathrm{wt}_U N_E^2\gtrsim e$，扣同槽只损失 $O_{K_0}(t e)$，加指数仍有固定倍。完成 (2)。这里保留了两端之间的任意关系，但阶数已经加权求和，不能直接判定一枚精确阶的双位置事件。
