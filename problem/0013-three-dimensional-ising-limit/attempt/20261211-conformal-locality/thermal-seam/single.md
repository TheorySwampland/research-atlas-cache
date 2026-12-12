# 一张原格与一枚中心磁点已足够

沿用[同心环带 (1)–(5)](ring.md)及其候选输入。下面的检验只用题定的**一份**最近邻临界自由态。两个乘法系数中只有一个仍保证在全部非负测试上非负。检验仍待估计。

## 单层量

面窗 $f$ 实、光滑、紧支且支撑避开标记 $z$，取 $H$ 为有限个 $\cos X(f)$ 的实线性组合。$\mathcal L$ 是这层的远磁荷。记

$$
 \begin{aligned}
   m_z(H)&=\mathcal L[X(z)H],\\
   n_z(H)&=\lim_{L\to\infty}
          \frac{E[X(z,L)\partial_3X(z)H]}{E[X(z,L)\partial_3X(z)]},\\
   a_z(H)&=-\tfrac12\int_P |z-w|^2
       \mathcal L[\partial_3X(z)\partial_3X(w)\nabla_w H] \,d^2w .
 \end{aligned}                                                     \tag{1}
$$

$\partial_3X(z)$ 是该处的法向反号导数，$X(z,L)$ 是水平位置 $z$、高度 $L$ 的磁标。$\nabla_w H$ 对面输入求变分。固定模板下三量存在，证明同[面点稿](mark.md)的固定阶删除与 Wick 传递。此处**不**沿用该稿的 (2)，因为 $H$ 不再只读两层的差表。$m_z(1)=n_z(1)=1$，$a_z(1)=0$。$n_z$ 是概率，$m_z$ 只是实泛函。

**单层判据。** 对一条实际磁切线 $X$ 和任意实数 $\lambda$，若上面的所有模板均满足

$$
                      a_0(H)=\lambda(n_0(H)-m_0(H)),               \tag{2}
$$

则该切线以维数 $\lambda$ 尺度协变。反向在 t13t [尺度律的共形提升](../ward/sum.md)的输入下也成立。与 t16x [逐槽修正 (1)](../../20261211-ising-kac-fold/generator/velocity.md)相比，(2) 在所有矩中另有一枚远磁腿，且只在 $a$ 里不对该腿做形变。其贡献正是下面的法向偶极项。

## 每个槽的权

以下是条件证明。对面内互异 $x_1,\ldots,x_k$、$k$ 奇，记

$$
             U(\mathbf x)=\mathcal L\left[\prod_j X(x_j)\right].
$$

引入 $m_i,n_i,a_i$ 表示 (1) 取标记 $x_i$，其余 $k-1$ 枚点的乘积为 $H$。由余弦取零处 Taylor 系数、极化及分离小窗缩点即可在 (2) 中用这些点。各阶的传递用[反号标记](../../20261211-ising-c4-10-replica-coupling/energy/normal.md)及[分离核](../stress/kernel.md)，$\mathcal L$ 取更外壳上的有界代表，$n_i$ 的远端可在各点自身小壳分离后用[镜奇首项 (2)](../../20261211-tangent-uniqueness/defect/mirror-rank.md)。有

$$
 \boxed{\begin{aligned}
 m_i&=U,\qquad n_i\ge0,\qquad \sum_i n_i=U,\\
 a_i&=-\tfrac12\sum_{j\ne i}|x_i-x_j|^2\partial_{h_i}\partial_{h_j}U
                 \le0,\qquad
 \sum_i a_i=\left.\partial_s\right|_0 U(e^s\mathbf x).
 \end{aligned}}                                                   \tag{3}
$$

$h_i$ 是槽 $i$ 的法向位置，求导后取零。符号分别来自两反号腿删图后其余面标的 GKS。对 $a_i$ 把远磁点也放在面上。$n_i$ 用远反号腿。为求 $a_i$ 的和，先把磁点放在三维空间。$U$ 具有普通平移、旋转不变性，因为远磁荷的逼近与方向无关。对第 $b$ 枚水平坐标与法向的旋转恒等式求 $h_i$ 导数，再取全部 $h_j=0$，得

$$
           \partial_{x_i^b}U
              =\sum_{j\ne i}(x_j^b-x_i^b)
                              \partial_{h_i}\partial_{h_j}U .
$$

这用了全部点共同法向平移的导数为零。乘 $x_i^b$ 求和即得 (3) 的末式。

说明 $n_i$ 的和。使用原格在第一层镜奇磁首项上的 $\mathcal D_3$，$\mathcal D_3(T_0)=1$。t15q [磁偶极 (4)](../../20261211-ising-c4-10-replica-coupling/boundary/lattice.md#原格的一阶偶极)给任意局部镜偶表 $F$ 有 $\mathcal D_3((\tau_{e_3}-\tau_{-e_3})F/2)=\ell(F)$，其中 $\tau$ 表平移。取 $F$ 为半径 $R$ 上相应 $k$ 格点的原磁乘积，全部沿同一个站镜。左边展开为奇数枚反号半差 $T_{x_i}$ 与其余同号平均的乘积之和。每个标记先投到互离的固定正比例壳，半差上盖 $C g_R/R$，同号平均上盖 $C g_R$。外偶极泛函在共同壳上上盖 $C R/g_R$。故乘 $g_R^{1-k}$ 后，至少三枚反号的项全为 $O(R^{-2})$。同号平均可换回面上格站，因每个单站的磁荷相同，差在上述投影中由[有号磁首项](../../20261211-tangent-uniqueness/higher/signed.md)为 $o(g_R)$。仅含一枚 $T_{x_i}$ 的项在同一归一下趋于 $n_i$，用[单环稿 (5)](ring.md)及单环传递即可；这些点与标记已有正距。$\mathcal D_3$ 的水平中心可移动，因为对镜奇读数换远端横坐标固定有限距离不改其系数。具体地，对每个固定格位置先取远端极限，用同一镜奇秩一式及竖向二点一格差在固定水平平移下的相对误差 $o(1)$，后者由[差分上盖](../fold/difference.md)和远轴斜率下界得到。右边乘 $g_R^{1-k}$ 后趋于 $U$，证毕。

## 全律与反向

按平移可在任一点用 (2)。由 (3) 求和，

$$
         U(e^s\mathbf x)=e^{-(k-1)\lambda s}U(\mathbf x).
$$

让一枚面点沿水平射线趋于无穷，$U$ 趋于其余 $k-1$ 点的原矩。确实远端泛函先投到半径为移动距离的固定大倍数的外壳，移动点也投到其自身固定比例壳，两者范数代价相消。它们与全部固定点的有界小壳代表按[相对混合 (4)](../../20261211-tangent-uniqueness/fk/mixing.md)可分开，均值恰为一。故面上所有偶阶分离点核以 $\lambda$ 伸缩。面内 Wick 的可积上盖和指数矩将其传给全部迹读数，由[单面重建](../../20261211-tangent-uniqueness/fk/single.md)得到体场尺度律。

反向，设已有维数 $\lambda$ 的尺度律及共形提升。$K(L)=L^{-2\lambda}$，标记 $i$ 移到零。对多加一枚高 $L$ 远点的普通矩 $S$ 使用速度 $|x|^2e_3-2x_3 x$ 的特殊共形 Ward 式，在 $h_i$ 上求一次导数再令各面点回到面上。得到

$$
   \sum_{j\ne i}|x_j|^2\partial_{h_i}\partial_{h_j} S/K(L)
       -2\lambda S/K(L)
          = L^2\partial_L\left(\partial_{h_i}S/K(L)\right).
$$

左边趋于 $-2a_i-2\lambda U$。右边括号是 $(2\lambda n_i+o(1))/L$，因分母中的远二点法向导数为 $2\lambda K(L)/L$。既然整个右边的极限已由左边给出，积分至无穷知该极限为 $-2\lambda n_i$。故 (2) 在分离点上成立，再以两反号腿的删除上盖及绝对窗 Wick 传给余弦。即使只使用从 (2) 到尺度律的方向，也可知 $n\ne m$。否则 (3) 在 $k=3$ 时迫使 $3U=U$，而由 GKS 有 $U\ge K(|x_1-x_2|)>0$。

## 同心环带仍相乘

回到原格，面上偶表只读 $\sigma$。记

$$
 \begin{aligned}
   M(F)&=\ell[\sigma_0 F],\qquad N(F)=\mathcal D_3[T_0F],\\
   A(F)&=-\tfrac14\sum_{w\in P}|w|^2
                   \ell\big[T_0(F(\sigma^{w,+})-F(\sigma^{w,-}))\big].
 \end{aligned}
$$

$\sigma^{w,\pm}$ 只把位置 $w$ 的输入换为上下相邻站。实现 $H_R$ 时按 $1/(R^2g_R)$ 读取单层面窗。对每个固定 $F$，(2) 以外的所有切线上也有

$$
          (M,N,A)(F H_R)\longrightarrow
            \big(M(F)m(H),\ N(F)n(H),\ A(F)m(H)+N(F)a(H)\big).  \tag{4}
$$

这是[格环乘法](ring.md)证明的单层版，(3) 的两项磁投影只留一项，(4) 的镜奇投影直接用单层，(6) 的误差仍用一枚反号实臂。只需固定余弦的 Wick 估计，原格 $F$ 仍可任取。没有在此处用双层差表的变差估计或 $M$ 的正性。

若 $U$ 无尺度律，由 (2) 及 $n\ne m$ 仍可选一枚固定环带余弦组合，满足 $m(H)=n(H)=0, a(H)=1$。故[单个相位 (1)–(2)](phase.md)及正乘积 (3) 完全适用。三路实读数版本也适用，只需选系数充分小，使所用三枚单环测试的 $m,n$ 都在 $(1/6,1/2)$ 内，且测试本身非负。这样两枚字母概率向量仍是正的。这里不对一般单层非负表假定 $M$ 为正。
