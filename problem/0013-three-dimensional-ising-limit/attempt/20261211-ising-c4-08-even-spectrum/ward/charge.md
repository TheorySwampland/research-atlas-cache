# 从欧氏平移到实时间推进荷

取 [t13t 的平移 Ward (3)、(5)](../../20261211-conformal-locality/stress/contact.md)、[t13v 的面磁能量界](../../20261211-ising-kac-fold/modular/energy.md)及[实时间应力](../operator.md) 为候选输入。下面先在单条实际切线上工作。这里补的是使用 [OpenAI 第 3 节](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Scale-and-conformal-symmetry-in-four-dimensional-operational-quantum-field-theory-September-26-2026/build/sections/03-null-current.tex#L183-L278) 前所需的荷归一化。只对磁场的一个插槽用欧氏接触公式，无需应力与应力的欧氏接触项。

## 单个锐时插槽

写 $t=(v+u)/\sqrt2$、$x=(v-u)/\sqrt2$，空间坐标为 $(x,y)$。推进 $e^{isB}$ 对应向量场 $x\partial_t+t\partial_x$。采用内积第二变量线性、$U(t)=e^{itD}$ 和 $t=i\tau$ 的 Wick 约定。令
$$
   j_\alpha=xT_{\alpha t}+tT_{\alpha x}
                =vT_{\alpha v}-uT_{\alpha u},\qquad \partial^\alpha j_\alpha=0.
$$
取实面窗 $h$，记 $M=M(h)$ 为零时面磁乘法。给定 $t_0\in\mathbb R$。在时间 $t_0$ 平移回零的坐标 $s=t-t_0$ 中令
$$
 j^{(0)}_\alpha(s)=xT_{\alpha t}(s)+(s+t_0)T_{\alpha x}(s),\qquad
 Q(s)=\int \eta(x,y) j^{(0)}_t(s,x,y)\,dx\,dy.
$$
$\eta$ 为实光滑紧支函数，在 $\operatorname{supp}h$ 的 $d$ 邻域等于一。对实 $\chi\in C_c^\infty((-d,d))$、$\int\chi=1$，记 $Q_\chi=\int\chi(s)Q(s)ds$。则在 $\mathcal D_\infty$ 上按型有
$$
       [Q_\chi,M(h)]
         =[D,M(xh)] + i t_0 M(\partial_x h).                         \tag{1}
$$
两项交换子都取伴随配对，例如左边为 $\langle Q_\chi\xi,M\psi\rangle-\langle M\xi,Q_\chi\psi\rangle$。从未把 $Q(0)M$ 当成逐点乘积。

证明。取 $\xi,\psi$ 为严格正欧氏时间间隔的有限磁字真空向量，最外各留一段正阻尼。此类向量在任意有限阶能量图范数中全系，由 [t13v 的重构](../../20261211-ising-kac-fold/modular/energy.md#与-os-重构的一致) 及额外的 $e^{-\varepsilon D}$ 即得。对复 $s=z$ 写
$$
 F_L(z)=\langle\xi,Q(z)M\psi\rangle,\qquad
 F_R(z)=\langle M\xi,Q(z)\psi\rangle .
$$
左式取小的负虚部，右式取小的正虚部。$Q(z)$ 用 $U(z)T(0)U(-z)$ 的型及系数 $z+t_0$。例如左式的 $M\psi$ 一侧由 $U(-z)$ 阻尼，另一侧 $U(-\bar z)\xi$ 耗用原有阻尼的一小部分。[实时间应力 (4)](../operator.md) 的能带界给全纯性和至多逆虚部多项式的增长。实边界按 $s$ 积光滑窗时就是上述伴随配对，两侧分别用 $Q_\chi$ 的平滑能量估计。也可把能带分开后，在 $s$ 积分分部支付全部高带。

在各自半条带，守恒使两函数的导数把 $Q$ 换成
$$
                   -\sum_{i=x,y}\int(\partial_i\eta) j^{(0)}_i .
$$
在 $|s|<d$ 的实边界，这一侧壁与磁窗严格类空，故导数边值相等。确实对任一小片的实测试，磁乘法及侧壁应力的闭包从属于对易的局域代数，先取有界谱或极截断再按型取极限。由一复变量边值唯一延拓，两导数是同一全纯函数的两半。可在小圆盘内取足够高次原函数使边界连续，其边界差为多项式，减去后用 Morera 定理，再求导。因此 $F_L,F_R$ 在实区间有边值，差为常数，可由 $F_L(-i\epsilon)-F_R(i\epsilon)$ 的极限计算。

计算此常数。在欧氏坐标取复速度
$$
              V=x\partial_\tau+(-\tau+i t_0)\partial_x .
$$
它是刚性速度。将 $\eta V$ 乘时间窗，近似 $\mathbf1_{[-\epsilon,\epsilon]}(\tau)$，用所引 t13t (3) 的零单位接触公式。时间窗的两面分别给欧氏流 $xT^E_{\tau\tau}+(-\tau+i t_0)T^E_{\tau x}$ 在 $-\epsilon$ 的积分及在 $+\epsilon$ 的负积分。侧壁在 $\epsilon\downarrow0$ 时为 $O(\epsilon)$，因距全部磁插槽有统一正距。可先把磁窗换为薄体窗，时间窗的跃迁离其有正距，再以分离核光滑性取面极限。接触侧只在所选插槽有贡献，按 $V$ 微分磁核。其他磁字的所有欧氏时间均与零相隔，可先逐个取严格互异的时间。

Wick 号 $T_{tt}=-T^E_{\tau\tau},\,T_{tx}=-iT^E_{\tau x}$ 使 $j^{(0)}_t(i\tau)$ 正好为上述欧氏流的负值。故 $F_L(-i\epsilon)-F_R(i\epsilon)$ 趋于所选磁插槽的 $-x\partial_\tau-i t_0\partial_x$ 响应。在中心插槽，$-\partial_\tau$ 给 $[D,M]$ 的型，空间导数分部给 (1) 的第二项。这证明 (1) 在阻尼磁字上成立。两边按能量界在有限阶图范数上连续，故延至所述整域。

## 固定紧支磁字

设一批时空窗紧含于右楔 $W$。取 $\eta$ 在全部支撑的零时因果投影的固定邻域为一，紧支于 $x>0$。令 $\chi_0(t)$ 为零点附近积分一的实光滑窗，取支撑足够小。于是
$$
     J=\int\chi_0(t)\eta(x,y)j_t(t,x,y)\,dt\,dx\,dy
$$
对每枚磁窗 $f$ 满足
$$
      [J,\phi(f)]=i\phi\big((x\partial_t+t\partial_x)f\big)
                                     \quad\text{于 }\mathcal D_\infty. \tag{2}
$$
确实，对固定 $t_0$ 取 $h=f(t_0,\cdot)$，(1) 的 $\chi(s)$ 取 $\chi_0(t_0+s)$。因 $\eta$ 保留了因果投影及余量，可以取 $d>|t_0|+\sup_{\operatorname{supp}\chi_0}|t|$。共轭回 $t_0$ 后对 $t_0$ 积分，第一项用 $[D,\phi(xf)]=i\phi(x\partial_t f)$，第二项给 $i\phi(t\partial_x f)$。若各时片的因果余量不同，只需相同的严格正下界。涂抹后两成员均保持公共域，故型等式为算子等式。

对任一此类磁多项式 $A$，Leibniz 规则及协变性给
$$
                         [J,A]\Omega=B A\Omega.                    \tag{3}
$$
事实上对磁字在真空上的推进直接搬运各光滑窗，故导数给 (2) 的逐因子和。对左楔的同一计算取 $\eta$ 支在 $x<0$，使用的仍是同一个 $B$。如果 $j_F=\int F_\alpha j^\alpha$ 的实紧支窗在靠近磁字全部因果交处与 $\chi_0(t)\eta(x,y)\,dt$ 一致，差的支撑与磁字严格类空，按小片局域性可把 (3) 中的 $J$ 换成 $j_F$。

## 有界测试的混合公式

以下进入[增广实空间 (1)](algebra.md) 的直积分。取 $A$ 为右楔内局域、Hermitian 的有限磁多项式，$C_*$ 为有界 Hermitian 算子，局域在与磁字和 $j_F$ 各片均类空的区域。假定 $j_F$ 满足上一段的替换条件。则
$$
 \langle C_*\Omega,B A\Omega\rangle
   =\mathcal I(j_F\Omega,C_* A\Omega),\qquad
 \mathcal I(\xi,\eta)=\langle\xi,\eta\rangle-\langle\eta,\xi\rangle .  \tag{4}
$$
由 (3) 成立即可，第一项把 $j_F$ 移到 $C_*\Omega$ 上，第二项把 $A$ 移到 $C_*\Omega$ 上。每次移动用从属性。多项式可先取各闭场的自然乘积和，伴随在公共域上含反序伴随字，所以可闭，且其闭包从属于相应局域代数。在第二项，$C_*$ 与每个因子的闭包强对易，故也能直接在自然乘积域中移动。中心有界实权可乘在 $A$ 上。纤维结论过直积分只用共同的磁、应力能量估计及协变性。

更一般地，设 $A_0$ 是有限个 $\exp(i\phi(f))$ 之乘积的实部或虚部，可乘中心有界实权。每个 $f$ 是实紧支 Gevrey 窗，阶 $\sigma$ 满足 [系数判据 (5)](../criterion.md) 的 $\sigma\nu<1$。取小邻域内的实光滑紧支 Poincaré 卷积，得到有界 Hermitian 的 $A$。若 $C_*,j_F$ 对搬运后全部支撑满足上述条件，则 (4) 仍成立。确实，该稿的幂级数估计使 $A_0\Omega$ 为同支撑 Hermitian 磁多项式真空向量的 Hilbert 极限。先对多项式作共同群卷积，推进导数落在卷积核，故也有 $B A\Omega$ 的图极限。右侧仅需 $C_*$ 有界。这样没有求 $C_*$ 的推进导数，也没有假定其具有紧支撑。反向交换左右楔给予对称结论。

上述 $A\Omega$ 的复张成在任意固定右楔小菱形内对 $\sqrt b$ 图范数稠密，左楔同理。小菱形内实 Gevrey 窗稠密，幂级数或强预解逼近给原磁场小菱形的循环性，加上中心权给直积分的 Hilbert 稠密性。再用较小菱形中的逼近和保持定位的小群卷积。固定卷积从 Hilbert 范数有界到 $\sqrt b$ 图范数，近似单位卷积在该图范数对平移光滑向量收敛，后者已经稠密。

## 把推进固定在任一有界局域算子上

还需对增广代数中的有界算子使用 (4)，因为应力的有界极截断可能只在增广代数中。设 $A$ 为任一紧含右楔的有界 Hermitian 算子，$\Omega$ 上的推进导数存在。$C_*$ 为对楔内的有界 Hermitian 算子。取上述固定 $J_A$，窗为 $\chi_A(t)\eta_A(x,y)\,dt$，在一个薄层中覆盖 $A$ 的零时因果投影且紧含右楔。则
$$
           \langle C_*\Omega,B A\Omega\rangle
                          =\mathcal I(J_A\Omega,A C_*\Omega).        \tag{5}
$$
这里紧含的定位可用有限个紧含楔内的菱形之并。

先以左楔 Hermitian 磁多项式 $C_0$ 代替 $C_*$。按 (4) 左右换位，再取复共轭，左边等于 $-\mathcal I(J_{C_0}\Omega,A C_0\Omega)$。为把它转移至 $J_A$，先选一层足够薄的共同时间窗，对 $A,C_0$ 各取同一时间窗及分居左右半空间的空间截断。下述整层流可用该共同时间窗在两者的因果投影附近定义。

取正光滑 $w(u,y)$，与 $1+|u|+|y|$ 可比，在所需大紧集为常数，在更大的紧集外为一次齐次，导数有界。令 $\rho=\sigma((u+v)/(\epsilon w))$，$\sigma$ 在 $[-1,1]$ 外分别为零和一，$\sigma'$ 光滑。取小 $\epsilon>0$，使 $d\rho$ 在紧集内为上述共同时间窗乘 $dt$，且在紧集外与两紧支严格类空。具体地，$|u+v|\le\epsilon w$ 使 $|t|$ 小于空间半径的固定小倍加一常数。因此与任一给定紧支有因果交的部分一致有界，预先使 $w$ 在该部分为常数即可。令 $F_R=\chi(u/R,y/R)d\rho$，$\chi$ 为紧支光滑实窗，在零附近恒一。则
$$
       \sup_{R\gg1}\|j_{F_R}\Omega\|<\infty,\qquad
                    j_{F_R}\Omega\rightharpoonup0.                  \tag{6}
$$
确实，另取 $\rho_{\rm ref}$ 在外部具有相同齐次形状，且在 $\operatorname{supp}d\chi$ 处已齐次。将 $\rho(u,v,y)$ 换为 $\rho_{\rm ref}(u/R,v/R,y/R)$。两步骤之差乘 $\chi_R$ 紧支，$d\chi_R$ 处两步骤相同，故守恒给相同流。换后是固定流向量的酉伸缩，按 [net (2)](../net.md) 应力量纲三，坐标一次和微分负一次相消。其谱向零动量收缩，[应力谱 (2)](../average.md) 没有零动量分量，故弱趋零。

整层流减去左右两块后只剩与 $A,C_0$ 均类空的片，对 $A C_0\Omega$ 的 $\mathcal I$ 为零。可逐片用从属性在公共域中移动 $C_0$ 与流，$A$ 与二者均强对易。于是 (6) 给两块配对相反。右块的共同时间窗可以换回原来的固定 $\chi_A$。两窗之差有紧支原函数，按守恒把时间导数移到 $\eta_A$ 的空间导数，所得处于右楔并与 $A$ 严格类空，故配对不变。这一步让右块独立于 $C_0$，左块的范数不需一致控制。

左楔 Hermitian 磁多项式真空向量实稠密于 $K(W^{\rm opp})$。由上节 Gevrey 幂级数、磁生成元的强预解逼近以及有界强星逼近即可，允许有界实中心权。此时两边均为 $C_0\Omega$ 的有界实线性泛函，故 (5) 成立。若 $j_F-J_A$ 的支撑与 $A$ 严格类空，且 $j_F$ 的每一片与 $C_*$ 的实际定位严格类空，也可用 $j_F$ 代替 (5) 中的 $J_A$。同样有左右对调版本。
