# 逆质量迹在纵向薄片上的半阶上盖

本端 ising-c4-02，Lacia。输入取 03 端的[外部初值 (1)–(8)](../../20261211-ising-c4-03-even-channel/wave.md)、08 端的[实时间应力](../../20261211-ising-c4-08-even-spectrum/operator.md)和 07 端的[半空间实现](../../20261211-ising-c4-07-radial-comparison/metric/halfspace.md)。本页仅用正能量谱、真空协变、应力局域性和正面乘法的实结构。以下为候选证明，逐条实际切线，无伸缩平均。

## 结论

写实时间坐标 $(t,x,z)$，$x$ 横向，$z$ 纵向。$\ell=M^{-2}\Theta$ 只表示**真空波**，$\Theta$ 取欧氏应力迹的 Wick 符号。令 $H$ 为能量，在零时面取两份有固定横向正间隔的有界开集 $I,J\subset\mathbb R$，二者可不连通。令 $f\in C_c^\infty(I)$、$g\in C_c^\infty(\mathbb R)$，$A>0$ 固定。对 $N\ge2$ 设
$$
      D_N=J\times(-A/N,A/N),\qquad
      F_N(x,z)=N^{1/2} f(x)g(N z).
$$
记 $\Pi_N$ 为只给 $D_N$ 的磁面迹时的条件期望。则
$$
 \boxed{\quad
   \left\|\lim_{h\downarrow0}\Pi_N H e^{-hH}\ell(F_N)\right\|_2
                           \le C_{f,g,I,J,A}N^{1/2}.\quad}             \tag{1}
$$
左侧是 [t13t 真面外法向导数](../../20261211-conformal-locality/shellflux/boundary.md) 的范数。03 端已在一般外记录上给出 $H^{3/4}$ 上盖，对此窗给 $O(N^{3/4})$。本页把纵向记录和测试同时收窄。原始 $g$ 不需要矩消去。

更细地，令 $B_N$ 任取只读 $D_N$ 的实面函数，$\|B_N\|_2\le1$，把它当成真空向量。取 $v=\sqrt{1-N^{-2}}$，$U_\pm$ 为将 $t=0,z$ 变为 $t'=\pm v N z,z'=N z$ 的 Lorentz 推进。对任意 $L$，有
$$
 \left|N^{-1/2}\lim_{h\downarrow0}
       \langle B_N,H e^{-hH}\ell(F_N)\rangle\right|
     \le C_L \sum_\pm \|(1+H)^{-L} U_\pm B_N\| .                    \tag{2}
$$
对每个固定 $L$，常数均只花 $f,g$ 的有限阶测试半范数，支撑紧集先固定。这里不可把薄片外的任意乘法同时放入 $B_N$。

## 选取推进方向

先取实 $f,g$。固定一个待定的大整数 $K$，可把 $g$ 改到前 $K$ 个矩为零，改动限在 $(A+1,A+2)$ 内。取支在此区间的小概率窗的零至 $K-1$ 阶导数，矩矩阵下三角且对角元非零。改动不改变左端极限，因为支撑和 $D_N$ 有严格直线分隔，见 [03 端 (7)](../../20261211-ising-c4-03-even-channel/wave.md#真面上的单侧法向导数)。允许间隔随 $N$ 缩小，先在各个 $N$ 上取此极限。

相位约定 $e^{iEt-ikx-ipz}$，$\widehat g(q)=\int e^{-iqz}g(z)\,dz$。按 $\pm q\le0$ 将 $\widehat g$ 分为两份。无需对单份声称真面局域性。先对 $h>0$ 作分割，此时都是普通 Hilbert 谱乘子。每份用对应 $U_\pm$，证明一份即可，另一份反射纵轴。以下取 $q\le0$，$U=U_+$。在推进后的变量 $(E,k,p)$ 中记
$$
         q=p-vE,\qquad \alpha=E-vp,\qquad
         m^2=E^2-p^2-k^2,\qquad \delta=1-v^2=N^{-2}.
$$
原能量为 $N\alpha$，原纵动量为 $Nq$。按标量波协变，除去 (2) 的 $N^{1/2}$ 后，这一份正是将 $UB_N$ 与下面的向量配对，
$$
        \alpha e^{-hN\alpha}\widehat f(k)
                     \mathbf1_{q\le0}\widehat g(q)\ell .           \tag{3}
$$
这里的 $\ell$ 在有界能带上由 [03 端 (1)](../../20261211-ising-c4-03-even-channel/wave.md#外实空间) 给出，取开正谱。整个能带 $E\le 2P$ 上的范数至多 $CP$，因为先按空间动量径向积分，再用 $\rho_0([0,2P])\le CP$。同带的 $\Theta$ 范数至多 $CP^3$。

## 推进后应力在一条斜面附近光滑

记 $b=UB_N$，$d=\operatorname{dist}(\operatorname{supp} f,J)>0$。在
$$
           t=vz+\tau,\qquad |\tau|\le c/(1+|z|),\qquad
             x\in (\operatorname{supp} f)_{d/4}                    \tag{4}
$$
取 $c>0$ 充分小并留固定倍数余量。则 $Z(t,x,z)=\langle b,\Theta(t,x,z)\rangle$ 为实分布。确实 $b$ 来源于 $x_0\in J, |z_0|\le A, t_0=vz_0$ 的记录，平方类空间隔至少
$$
        (3d/4)^2-2|\tau|(|z|+A)-\tau^2>0 .
$$
先取有界实面函数及面内有余量的紧支柱逼近，再用局域性和真空二次收敛。$Z$ 的正、负能量支撑取决于相位，本页的 $Z$ 只有正能量。对任一固定导数阶数 $a$，有
$$
      |\partial^a Z(t,x,z)|
         \le C_{a,L}(1+|z|)^{C_{a,L}}\|(1+H)^{-L}b\|                \tag{5}
$$
于 (4) 中。为此按 [03 端 (8) 的证明](../../20261211-ising-c4-03-even-channel/wave.md#外部真面上的零时值) 取半径 $c'/(1+|z|)$ 的实截断。测试时先将 $(1+H)^L$ 移到应力真空波上，只有固定多项式费用。截断后的 Fourier 变换在负时间频率半空间迅降，因为该半空间内的向量与正谱锥内向量之差的模至少为二者模之和的固定倍数。截断分布为实，故另一侧也迅降。截断导数费用至多为 $(1+|z|)$ 的固定幂，给出 (5)。在 (4) 外，$Z$ 在全时空为温和分布，相同负能量范数乘固定个 Schwartz 半范数即控制其配对。

## 高能带上的除法

证明 (3) 与 $b$ 的配对在每个二幂带 $E\asymp P$ 上至多为 $C_L P^{-1}\|(1+H)^{-L}b\|$，$P$ 充分大。用固定光滑二幂分割，记带截断为 $\lambda(E/P)$，支在 $1/2<E/P<2$。只须在
$$
      P^{-1/4}\le |q|\le P^{1/4},\quad q<0,\qquad |k|\le P^{1/4}    \tag{6}
$$
工作，各界限用二倍余量的光滑截断。其余区域由 $\alpha\le2E$、$\ell$ 的能带上界和测试迅降支付。小 $|q|$ 用 $\widehat g(q)=O(|q|^K)$，$K>4(L+4)$ 已能支付这一项。

在 (6) 上，有
$$
         B=E^2-p^2=\delta E^2+2vE |q|-q^2
                    \asymp P(\delta P+|q|),\qquad
         \alpha=\delta E+v|q| .
$$
故 $B\gtrsim P^{3/4}$，$k^2/B\lesssim P^{-1/4}$。将 $\ell$ 换为 $\Theta/(B-k^2)$，作几何展开到第 $j_0-1$ 项。余项的乘子至多 $C P^{-1-j_0/4}$，乘 $CP^{3+L}$ 即可，$j_0>4(L+4)$ 足够。保留项中撤去 $k$ 截断，误差任意次迅降，由 $\widehat f$ 支付。这时每一项是应力真空波乘
$$
   k^{2j}\widehat f(k) a_{P,j}(E,q),\qquad
   a_{P,j}=\lambda(E/P)\,\chi_P(q)\widehat g(q)\,
                     e^{-hN\alpha}\frac{\alpha}{B^{1+j}},          \tag{7}
$$
$\chi_P$ 是 (6) 的负 $q$ 截断。不存在把应力的逆质量波当局域场使用的步骤。

对任意事先指定的有限阶数 $a,b',m$，使 $K$ 足够大，有
$$
 |\partial_E^a\partial_q^{b'} a_{P,j}|
         \le C P^{-1-3j/4-a}(1+|q|)^{-m}.                          \tag{8}
$$
导数对独立变量 $E,q$ 取。每个 $E$ 导数只花 $P^{-1}$，每个 $q$ 导数至多花 $|q|^{-1}$。对指数项使用 $y^l e^{-y}\le C_l$ 于 $y=hN\alpha\ge0$。对 $B$ 和 $\alpha$ 直接微分验证。$\widehat g$ 在零的消去及无穷的迅降给 (8)，常数对 $h,N$ 一致。

## 斜面上的求和

令 $a_{P,j}$ 的逆 Fourier 核为 $A_{P,j}(\tau,z)$，使用 $e^{iEt-ipz}=e^{iE(t-vz)-iqz}$ 对应的测试约定。由 (8)，对事先指定的任意有限阶数有
$$
  |\partial_\tau^a\partial_z^{b'} A_{P,j}|
    \le C P^{a-3j/4}(1+P|\tau|)^{-m}(1+|z|)^{-m}.                  \tag{9}
$$
$E$ 积分长度花 $P$，$q$ 积分有固定上盖。横变量 $k^{2j}\widehat f$ 对应 $(-1)^j f^{(2j)}$，仍支在原横窗内。

在 (4) 内取光滑截断使之在半宽处为一。对这部分用 (5) 与 (9)，先取 $m$ 大于 (5) 的幂加三，积分得到 $C P^{-1-3j/4}\|(1+H)^{-L}b\|$。在其余部分，$|\tau|\gtrsim (1+|z|)^{-1}$，有 $(1+P|\tau|)(1+|z|)\gtrsim P$。由 (9) 对全部所需的固定 Schwartz 半范数取 $m$ 充分大，连同截断导数也为 $O(P^{-2})$，用全时空温和分布上盖即可。因此所有带可绝对求和。有限个低带由 Hilbert 范数直接支付。选 $K$ 的顺序为先固定 $L$，由全时空温和性及 (5) 固定 (9) 所需导数和幂数，最后增大 $K$。有限低带及各个固定带可按 Hilbert 范数送 $h\downarrow0$。于是 (2) 成立，取实 $B_N$ 的上确界得 (1)。

## 与线段缺项的距离

设两端横坐标在互隔的 $J_1,J_2$ 中，$I$ 在其间。用 [03 端线段式 (1)](../../20261211-ising-c4-03-even-channel/chord.md) 可在内段缺项非零时选固定 $f,g$ 和两枚实磁窗
$$
       G_{i,N}(x,z)=N a_i(x)b_i(Nz),\qquad i=1,2 ,
$$
使得 (1) 中向量与 $\xi(G_{1,N})\xi(G_{2,N})$ 的配对为非零常数乘 $N^{1/2}$。具体以 $x_1,x_2$ 表两端横坐标，$z_i=s_i/N$。横向插值为 $(1-\lambda)x_1+\lambda x_2$，纵向测试的自变量为 $(1-\lambda)s_1+\lambda s_2$，距离趋于 $|x_1-x_2|$。取 $g$ 在两端纵窗的凸包为一。于是除 $N^{1/2}$ 后配对趋于
$$
  \left(\prod_i\int b_i\right)\!
     \iint a_1(x_1)a_2(x_2)
        \big\langle a_{|x_1-x_2|}^{\rm seg},
                  f((1-\lambda)x_1+\lambda x_2)\big\rangle
                                                \,dx_1dx_2 ,         \tag{10}
$$
其中 $a_r^{\rm seg}$ 为该稿的内段分布，按该稿的局部 Hölder 性取极限。可先在一对横点上以 $f$ 检出，再取这两点附近的小窗，故 (10) 可非零。

按平面二点 $|x|^{-2\beta}$ 的上盖，先对横坐标积分得 $\|\xi(G_{i,N})\|_2\le C N^{\beta-1/2}$。两片相隔正距，乘积范数至多 $C N^{2\beta-1}$。所以内段非零会给 (1) 左侧 $cN^{3/2-2\beta}$ 的下盖，和 [t13t 的窄条下界](../../20261211-conformal-locality/shellflux/strip.md) 同幂，但这里外部资料也在纵向收窄。由于 $\beta>1/2$，这还不与 (1) 矛盾。式 (2) 把余量放在两份推进后的低能量读数里，本页未证明它们有更严格的衰减。即使有两磁点内段的消去，仍须处理高阶读数。
