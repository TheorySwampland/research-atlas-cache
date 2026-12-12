# 单层剪切应力片的整层和

**候选，条件反例。** 采用 10 端[分离应力片](../../20261211-ising-c4-10-replica-coupling/energy/stress.md)、[外层选择](../../20261211-ising-c4-10-replica-coupling/boundary/join.md#构造外端)、[互离求积](../../20261211-ising-c4-10-replica-coupling/conic/local.md)、t16w [分离应力](../../20261211-conformal-locality/stress/separated.md)、[点插入](../../20261211-conformal-locality/local/point.md)及下文所引原稿的候选输入。沿用 10 端[平方和 (1)](../../20261211-ising-c4-10-replica-coupling/relay/square.md)的 $b_i$。取任意实际归一切线 $X$，$Y$ 独立同律，平面 $\Pi=\{z_3=0\}$，$D=X-Y$，$S=X+Y$。记
$$
 p(G)=\mathcal L_X E_Y G(D),\qquad
 d(G)=\tfrac12\mathcal L_+[S(\nabla G(D))],\qquad
 q(G)=E\!\int_\Pi\nabla_zG(D)\,d^2z .
$$
没有假设切线有尺度律，亦没有假设全律不唯一。

## 结论

存在 $c,C>0$、非负光滑紧支面概率窗 $g$，每个足够大的 $n$ 有奇光滑差场柱函数 $G_n$、片尺度 $r=2^{-\lceil A n\rceil}$ 和 $N\asymp r^{-2}$ 枚同高度、同形平移的分离应力片 $H_i$，满足
$$
 \boxed{\begin{aligned}
   &0\le\nabla_zG_n\le g(z)\quad\text{逐表成立},\\
   &p(G_n)+d(G_n)+q(G_n)+\|G_n(D)\|_2\le C e^{-cn},\\
   &\sum_i b_i(G_n)\ge c,\qquad
     b_i(G)=\tfrac12\mathcal L_+[(T_X(H_i)-T_Y(H_i))G(D)] .
 \end{aligned}}                                                     \tag{1}
$$
片心位于固定紧片上方，高度可比于 $r$，间距至少 $Lr$，$L$ 是充分大的固定常数。每片上确界至多一，支在片心半径 $c' r$ 的球内，$c'$ 可预先取小。每片仅用一个剪切分量，单层壳代表翻号偶。用该片在两层的代表之差按 [10 端局部检验 (2)](../../20261211-ising-c4-10-replica-coupling/boundary/probe.md)计算，**每片的整面线性系数 $k$ 恰为零**。片形可从固定有限集合选取。只需一列时可固定片形。

全部底窗可取同一光滑径向概率窗在同一宽度 $\rho_n$ 的平移，$c n\le \log(1/\rho_n)\le C n$，数目、各固定正阶变分与其各固定阶位置导数上盖均为 $e^{C_j n}$。因此即使允许 $\rho_n^{-o(1)}$ 损失，任意片层的绝对和仍不能由第二行小量的固定正幂统一控制。式 (1) 未对真正的伸缩导数 $b(G_n)$ 给下界，伸缩公式中不同片和不同高度可以抵消。

## 一枚局域剪切对非线性读数的响应

以下在任意归一化的微观切线 $U$ 上计算，本节将 $U$ 暂记为 $X$。先找固定的光滑奇门 $V(D)$，一阶变分非负且由固定窗控制，各固定正阶偏导有界，$0<c\le p(V)\le C$。要求某枚分离小片 $H$ 有
$$
          m=\tfrac12\mathcal L_+[(T_X(H)-T_Y(H))V(D)]\ge c>0 .       \tag{2}
$$
这与 $k=0$ 不冲突，因 $V$ 可以非线性。

在原点取半径 $\epsilon$ 的光滑面概率窗 $\varphi$。另一枚小半径的光滑面概率窗 $\psi$ 沿 $e_1$ 平移，写 $\psi_u(z)=\psi(z-u e_1)$，$\bar\psi=\int_1^2\psi_u\,du$。用 $A_0=D(\varphi)$、$B_0=D(\bar\psi)$。速度 $v$ 紧支光滑，在 $\varphi$ 附近为零，在全部 $\psi_u$ 附近为 $e_1$，并取
$$
     v=(\partial_2(z_2\chi),-\partial_1(z_2\chi),0),
$$
其中 $\chi$ 在前区为零、后区为一。其应变 $e(v)$ 只有 $11-22,12,13,23$ 四种分量，支撑与两窗相隔固定正距。

对 $A_0^2 B_0$，用[接触公式 (3)](../../20261211-conformal-locality/stress/contact.md)让两层以 $v,-v$ 相反移动。右端等于
$$
 \begin{aligned}
 &\tfrac12\mathcal L_+
       [(T_X(e(v))-T_Y(e(v)))A_0^2B_0]\\
 &\quad =\left.\frac{d}{ds}\right|_0\mathcal L_X E_Y
            [A_0^2 (X(\bar\psi_s)-Y(\bar\psi_{-s}))]\\
 &\quad = M(2)-M(1)-2[K(2)-K(1)],\\
 &M(u)=\mathcal L_X[X(\varphi)^2 X(\psi_u)],\qquad
        K(u)=E[X(\varphi)X(\psi_u)] .                              \tag{3}
 \end{aligned}
$$
这里 $\bar\psi_s=\int_1^2\psi_{u+s}\,du$。第一步先留一枚在速度为零处的远端窗，两层交换消去 $1/2$。面窗用薄层逼近，位置导数只落在第二窗的水平坐标，真面收敛和分离壳代表允许取极限。最后用[磁荷传递 (2)–(3)](../../20261211-tangent-uniqueness/transport/charge.md)送远。展开时 $E X(\varphi)^2$ 乘单位荷的项无导数，交叉项为 $2K(u-s)$，故得所示符号。

由[短磁对 (3)](../../20261211-tangent-uniqueness/defect/thermal-slope.md)，$M(u)=E X(\varphi)^2+O(\epsilon^\xi)$，$u=1,2$。正距外把远荷先投到固定开壳即可，证明也见 [10 端单面稿 (4)](../../20261211-ising-c4-10-replica-coupling/plane/charge.md)。分离二点沿径向递减且凸，配合滑动幂，从距二到某一固定大距离作割线得 $K(1)-K(2)\ge c$，只须两窗半径固定充分小。故 (3) 一致严格为正。

令
$$
 V(D)=2\tau^{-3}(1-\cos(\tau A_0))\sin(\tau B_0)
                  +5\tau^{-2}(A_0+B_0).
$$
两偏导处处至少 $\tau^{-2}$，亦有固定上盖。由 FKG 及线性荷得到 $p(V)$ 的统一正下盖和上盖。附加线性项在 (3) 的应变下给零，因为平移保质量。余项在一次范数趋于 $A_0^2 B_0$，固定支撑远荷有界，分离应力有界，故选 $\tau>0$ 充分小后 (3) 的配对仍一致正。不需对复合函数使用接触公式。

抹去 $e(v)$ 中离面小于 $\delta$ 的光滑薄条，费用 $O(\delta)$，因为应变支撑与观测相隔固定正距，可在每个点用固定半径的[外侧代表 (1)](../../20261211-conformal-locality/local/point.md)。剩余用光滑分割分成固定有限枚小球和四种分量，至少一项有统一正下盖。下半空间的项对面反射，$11-22$ 项绕法向旋转 $\pi/4$ 化为 $12$，同时旋转 $V$ 的窗。按固定常数缩小张量且选球充分小，得到 (2) 及所述有限形状。每一剪切分量的 $k=0$，因为线性磁点的整面平移积分在水平反射下不变，而适当的水平反射将该张量分量变号。片内各点的标量窗可任意，先平移积分消掉水平中心，再逐点应用反射。交换积分用[局部检验的线性窗上盖](../../20261211-ising-c4-10-replica-coupling/boundary/probe.md#统一估计)，点应力外预测给三次衰减。这里不需要线性剪切核逐点非零。

## 两种外门

回到固定 $X$。在任意实际归一切线上，用 10 端[外层读数 (2)–(3)](../../20261211-ising-c4-10-replica-coupling/boundary/join.md#构造外端)、[典型词](../../20261211-ising-c4-10-replica-coupling/boundary/fixed.md#典型词)的两个事件，可取得 $W=W_n$ 和 $P=P_n$，满足
$$
 \begin{aligned}
    &1-Ce^{-cn}\le d(W),p(P)\le1,\\
    &p(W)+q(W)+\|W\|_2+d(P)+q(P)\le C e^{-cn},\qquad \|P\|_2\le C,\\
    &0\le\nabla W,\nabla P\le w
 \end{aligned}                                                       \tag{4}
$$
于固定紧片和固定光滑包络 $w$。具体地一项取 $M_n\ge n\gamma/4$，另一项取 $|M_n|\le n\gamma/4$，两者分别在 $d,p$ 下有指数小补集。单路径 $p=1$ 的二次范数统一有界，所选路径按实际 $p$ 概率求和，故二次范数分别至多 $C p(W),C p(P)$。固定平移平均后仍然如此。若要底窗位在其自身宽度的二幂网上，末步平移取[停时稿的网步](../../20261211-ising-c4-10-replica-coupling/conic/stop.md#逐表梯度与叶窗宽度)，对每枚底窗位置只有固定个平移能碰到给定点，单个平移权至多底窗宽度的平方乘常数。

写 $W=\Phi((D(f_j))_j)$。两读数均为有限柱，底窗均为非负光滑概率窗，合并共同叶标签后 $\partial_j\Phi\ge0$，$\sum_j f_j(z)\partial_j\Phi\le w(z)$。叶数、各固定阶窗范数、柱函数各固定正阶偏导的全实上盖均至多 $e^{C_j n}$。两者可在不同切线上选择。

## 固定间距倍数的求积

令 $r$ 小，$\ell=Lr$，$L$ 固定充分大，$x_i\in\ell\mathbb Z^2$ 取覆盖全部窗支撑的固定大方片内所有网点。$a_r\asymp g_X(r)=\sqrt{K_X(r)}\le C r^{-\beta}$，$\beta<3/4$，为 $X(r\cdot)$ 在共同体窗的标准差。在 $\widehat X=X(r\cdot)/a_r$ 和其独立副本上取翻号奇的任一局域读数 $J$，允许读两层体壳。支撑留在固定球，$\|J\|_2\le C$。记 $J_i$ 为将微观场换成 $X(x_i+r\cdot)/a_r,Y(x_i+r\cdot)/a_r$ 后的读数，$p_1,p_2$ 是其微观两份磁荷。对任一支在固定片内的面窗 $f$，
$$
 \left\| a_r\ell^2\sum_i f(x_i)J_i
                -p_1 X(f)-p_2 Y(f)\right\|_2
       \le C_L\|f\|_{C^1} r^\eta,\qquad \eta>0 .                    \tag{5}
$$
这里用 [10 端互离求积 (3)](../../20261211-ising-c4-10-replica-coupling/conic/local.md#一次与二次上盖)的证明，将 $\ell\asymp r^\omega$ 改为 $\ell=Lr$，且不改权重总和。具体地扣除相应两枚半径 $r$ 的线性磁窗后，分离网点距 $s\ge Lr$ 的残量二次配对至多 $C K_X(s)(r/s)^{2\eta}$，取 $2\beta+2\eta<2$。对角总贡献至多 $C\ell^2 a_r^2\|f\|_\infty^2$。给每个网点分配边长 $\ell$ 的格，将线性磁窗换成格内均匀窗，距离 $O(\ell)$ 的配对总费用仍至多 $C\ell^2 a_r^2\|f\|_\infty^2$。其余用分离二点的一阶界 $C\ell s^{-1-2\beta}$ 积分，费用 $O(\ell^{2-2\beta})\|f\|_\infty^2$。将格上的阶梯权换回 $f$ 再付 $C\ell\|f\|_{C^1}$ 的二次范数。上述估计只用固定倍数缓冲及大于该倍数的 $L$，正幂可统一选择。

## 每格撤去局域门

在 $\widehat X$ 上取 (2) 的 $V,H$，记 $p_0=p_{\widehat X}(V)$。令 $Z_i=T_X(H_i)-T_Y(H_i)$，$H_i(z)=H((z-(x_i,0))/r)$。求积网点 $x_i$ 是第 $i$ 格微观窗的参考中心，若 $H$ 的球心为 $b$，实际片心是 $(x_i,0)+r b$。这个固定偏移只影响 $L$ 的选择。应力总用球内固定小壳的有界代表，按[分离应力 (3)](../../20261211-conformal-locality/stress/separated.md)重标。定义
$$
      U_j=\frac{a_r\ell^2}{p_0}\sum_i f_j(x_i)V_i,\qquad
      G^*=\Phi(U),\qquad
      F_i=\Phi\left(U-\frac{a_r\ell^2}{p_0}(f_j(x_i)V_i)_j\right).
$$
由 (5)，$\|G^*-W\|_2\le C_L e^{Cn}r^\eta$。两者都是奇函数。对任一输入，求积槽来自同一原子表，故在相同的 $U$ 上先对 $j$ 求和可用 (4) 的上盖。由链式法则，各微观块互离，
$$
       0\le\nabla G^*,\nabla F_i\le C L^2                          \tag{6}
$$
在同一固定紧片内成立。确实每个微观梯度由 $r^{-2}/a_r$ 乘固定包络上盖，外部乘数是 $a_r\ell^2/p_0$ 乘 $w(x_i)$。常数 $C$ 不依赖 $L,n$。

$F_i$ 与第 $i$ 片距离至少 $\ell/2$，只需选 $L$ 大于全部微观支撑半径的十倍。由[分离片 (1)、(4) 的证明](../../20261211-ising-c4-10-replica-coupling/energy/stress.md)，
$$
   \left|\tfrac12\mathcal L_+[Z_i F_i]\right|
          \le C L^2 (r/\ell)^3\ell^2,\qquad
   \sum_i\left|\tfrac12\mathcal L_+[Z_i F_i]\right|\le C/L .         \tag{7}
$$
具体从半径 $u_0=c\ell$ 开始逐倍取应力预测差，点应力外侧上盖乘片的体积为 $C r^3/u^3$。每档撤去面上半宽 $C_1u$ 的观测，小盒估计的费用为 $C L^2 u^2$。用塔式性消去未撤部分后求和，末档用固定支撑磁荷上盖。这一步保留了真实体积因子，不把片当成边长 $\ell$ 的满片。

把 $G^*-F_i$ 在 $U$ 展开到一次。按固定支撑的磁荷一次范数上盖、$\|Z_i\|_\infty\le C$ 及 $\|V_i\|_2\le C$，全部二阶余项至多 $C e^{Cn}\ell^2 a_r^2$，因为每项只有一次 $\ell^4 a_r^2$，共有 $O(\ell^{-2})$ 项。一次项的总和恰为
$$
   \frac1{2p_0}\mathcal L_+\left[
      \sum_j\partial_j\Phi(U)
             \left(a_r\ell^2\sum_i f_j(x_i) Z_i V_i\right)\right].
$$
$Z_i V_i$ 翻号奇、交换偶，两枚微观磁荷均等于 (2) 的 $m$。用 (5) 换成 $m S(f_j)$，再把 $\partial_j\Phi(U)$ 换成 $\partial_j\Phi((D(f_k))_k)$，Cauchy 及二阶偏导上盖给误差至多 $C_L e^{Cn}r^\eta$，可减小 $\eta$。从而
$$
       \boxed{\quad
          \sum_i b_i(G^*)=\frac{m}{p_0}d(W)
                          +O(1/L)+O_L(e^{Cn}r^\eta).
          \quad}                                                     \tag{8}
$$
$O(1/L)$ 的常数统一于 $n$。先定充分大 $L$，再取 $r=2^{-\lceil A n\rceil}$，其中 $A$ 充分大。由 (2)、(4) 得到和的固定正下盖及 $\|G^*\|_2+p(G^*)\le C e^{-cn}$。后者只用固定紧片的磁荷一次范数上盖。此步已经排除只按 $p$ 控制整层的估计。

## 再压低两种梯度

为了同时压低 $d,q$，在 $G^*$ 的全部线性输入槽下再放一层 (4) 的 $P$。写 $G^*=\Psi((D(u_j))_j)$，保留 $V$ 使用的两种非负面窗的全部平移缩放，重复输入取共同标签。数量、$\Psi$ 的固定正阶偏导及各窗的固定阶范数至多 $e^{C_A n}$，指数可依赖所取阶数和已固定的 $L,A$。这是由 $O(r^{-2})$ 个平移、(4) 的复杂度、有限种 $V$ 及 $a_r\lesssim r^{-\beta}$ 得到。

取 $h=2^{-\lceil B n\rceil}$，$B$ 充分大，$P$ 用 $X(h\cdot)/a_h$ 的实际律。以步长 $\lambda=L' h$ 的网点 $y_j$ 在另一固定方片作 (5)，$L'$ 固定充分大。令线性表 $\nu$ 对窗 $u$ 的读数为
$$
              \nu(u)=\frac{a_h\lambda^2}{p(P)}
                              \sum_j u(y_j)P_j,\qquad
              \widetilde G=G^*(\nu).
$$
由 (5)，$\|\widetilde G-G^*\|_2\le C e^{C_A n} h^\eta$。$B$ 选到使这一误差乘 $r^{-2}$ 后仍指数小。则 (8) 的下盖仍保留，因为每片的代表一致有界，远荷对固定支撑读数的一次范数有界。$p$ 和二次范数也仍指数小。

逐表令 $c_j=(\nabla_{y_j} G^*)(\nu)$，由 (6) 有 $0\le c_j\le C_L$。对 $P$ 的微观梯度用下标 $j$ 表在该网点的微观场上求值，故
$$
    \nabla_z\widetilde G
       =\frac{\lambda^2}{p(P)h^2}
           \sum_j c_j\left(\nabla_{(z-y_j)/h}P\right)_j .
$$
由 (4) 和有限重叠，右侧在固定片有共同常数上盖。用[和场标记正性](../../20261211-ising-c4-10-replica-coupling/boundary/replica.md#两种一阶标记)及普通积分的正性将 $c_j$ 换为 $C_L$，每个 $a_h P_j$ 的 $d,q$ 分别恰是微观 $P$ 的 $d,q$。于是
$$
       d(\widetilde G)+q(\widetilde G)
          \le C_L\lambda^2\sum_j\frac{d(P)+q(P)}{p(P)}
          \le C_L' e^{-cn}.
$$
最后乘固定小正常数，选覆盖紧片的光滑概率窗 $g$，得 (1)。全部叶均来自 $P$ 的同形窗，宽度为 $h$ 乘其原宽。各固定阶上盖由多项链式法则和所有层的 $e^{C_j n}$ 上盖得到。选 $L,L'$ 均为充分大的二的整数次幂，各步倍率、网步也取二幂，还可将全部叶放在最细网格上。本证明对固定切线始终只用同一场在实际尺度下的重标，未作任何原格收敛速度假设。

## 边界

(8) 是将中间尺度的一枚非线性门放在应力片旁。逐格相同的平移是有意安排的，不能将这对齐的阵列自动换成连续整面平移平均。$k=0$ 只保证线性磁点对整面平移的积分为零。上式未证某个指定高度的连续均匀剪切积分非零，也未否定应变来自同一全局速度时的跨片有号估计。
