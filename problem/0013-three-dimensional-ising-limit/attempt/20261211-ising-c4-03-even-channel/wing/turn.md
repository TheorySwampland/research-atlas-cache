# 两根抛物线荷控制远处的全 Lorentz 变化

ising-max-03，Lacia。2026-12-12 UTC，数学候选。取三维最近邻单位耦合、精确临界、零场、无限体积自由态的任一实际磁切线的增广网。常数对实际切线一致。先在原网证明，后面要迭代到任意远处，故本页的前提施加在原列每一项上。

沿用 t16x [外部 Lorentz 估计 (2)–(3)][lorentz]（Git blob `9a97622351f3`）及其所列候选输入，特别是 07 [角频尾 (1)–(4)][angle]（`027ba1cd415c`）、[异轴的零旋转 (1)][axis]、08 [应力 (1)][stress]（`f0ebc07f1990`）、[剖面荷 (1)–(2)][profile]（`7678f3853717`）与 02 [逐切线的光线公式][ward]（`49d4cf4c64b1`）、[二阶矩][orbit]（`39dc20aac097`）。全部取可用这些结论的扇区及切线。这里只用应力的对称闭包和角平均公式。本文不要求固定静止自旋或零长度点源。

## 两根轴

用 $D$ 表物理能量。固定不同的两根未来光轴 $n_1,n_2$，时间分量归一为 $1/\sqrt2$。常数允许依赖二轴间角距的正下界。沿每根轴写 $b=P\cdot n$，$a=P\cdot\bar n$，$k$ 为横动量。记
$$
 H_{n,g}=b\mu(g(Y+x)),\qquad
 G_n=bY,\qquad Q_n=b(Y^2+\Lambda^2),\quad
 Y=i\partial_k,\quad\mu(x)=0,\quad \mu(x^2)=\Lambda^2 .
$$
三荷在真空上均为零。$G_n$ 生成固定该轴的零旋转，$Q_n$ 是原网抛物线荷。给定 $1<p\le2$、$B<\infty$ 和单位向量 $z$，先假设
$$
  \boxed{\quad \mathbf1_{D\le B}z=z,\qquad
      \|Q_{n_1}^{p/2}z\|+\|Q_{n_2}^{p/2}z\|\le B .\quad}             \tag{1}
$$
记 $\mathfrak E_R$ 为闭包紧含 $|\mathbf x|>|t|+R$ 的小菱形代数生成的 von Neumann 代数。以 $\tau_g$ 表时空群共轭。则有 $c>0$，对 $R\ge2$、任意固定 Lorentz 紧集 $K$ 及两根轴均有
$$
 \boxed{\begin{aligned}
  \sup_{C\in\mathfrak E_R,\ \|C\|\le1}
       |\langle G_{n_i}z,Cz\rangle-\langle z,C G_{n_i}z\rangle|
                                           &\le C_B R^{-c},\\
  \sup_{g\in K,\ C\in\mathfrak E_R,\ \|C\|\le1}
              |\omega_z(\tau_g C-C)|&\le C_{B,K}R^{-c}.
 \end{aligned}}                                                       \tag{2}
$$
$K$ 取在正时向连通群内。没有把每个旋转后的 $z$ 当作仍满足原来的两根轴条件。另有对全群单位元附近的上盖
$$
                          \|(U(g)-1)z\|\le C_B |g-1|^{1/2}.          \tag{3}
$$

确实 $G_{n_i}^2\le b Q_{n_i}$，两因子强对易且 $b$ 在输入上有界，给出两根零旋转各自的一阶模。这两个子群可用同一固定标架分别写成 $\mathrm{SL}_2$ 的上下三角幺幂群 $u,l$。任意紧集有长和参数均有界的字分解，由局部 Gauss 分解、连通性及紧致性即可。在恒等附近，除了两个大小 $O(d)$ 的三角项，只需将 $\operatorname{diag}(\lambda,\lambda^{-1})$ 分解，$d=|g-1|$，$|\lambda-1|\le C d$。取 $s=\sqrt d$，直接相乘得
$$
 l(-s/\lambda)\,u((\lambda-1)/s)\,l(s)\,u((\lambda^{-1}-1)/s)
                     =\operatorname{diag}(\lambda,\lambda^{-1}).
$$
酉性和望远镜给 (3)。

## 单轴局域近似的尺度

以下给出角频尾用于收缩角窗时的常数，避免从定性连续性推速率。取实奇 Schwartz 函数 $g$，使 $\widehat g$ 支于 $1<|q|<2$，$g'(0)=1$。取 $h$ 为实 Schwartz 函数，积分一，$\widehat h$ 光滑紧支。令 $r\ge2$，
$$
       g_r(y)=r g(y/r),\qquad h_r(u)=r^3 h(r^3u),\qquad
       A_\theta=\int h_r(u)e^{iua_\theta}H_{n_\theta,g_r}
                                      e^{-iua_\theta}\,du .
$$
在 $D\le B$ 上算子界为 $C_B r$，物理能量转移至多 $Cr^3$。取 $\theta=0$ 为被检验的轴 $n_i$，由 $|y-g_r(y)|\le C r^{1-p}|y|^p$、概率矩比较及 (1)，
$$
       \|(G_{n_i}-H_{n_i,g_r})z\|
           \le C r^{1-p}\|b^{1-p/2} Q_{n_i}^{p/2} z\|
           \le C_B r^{1-p}.
$$
$H_{n_i,g_r}(e^{-iua}-1)z$ 的范数至多 $C_B r|u|$，而 $G_{n_i}z$ 仍在 $D\le B$，这由 $G_{n_i}$ 群的动量搬运对微分取闭带极限得到。因此
$$
                         \|(G_{n_i}-A_0)z\|\le C_B r^{1-p}.          \tag{4}
$$

对某个固定有限 $N$，在单位角段内有
$$
    \int_{-1/2}^{1/2}\|(A_{\theta+s}-A_\theta)z\|^2d\theta
                           \le C_B r^N |s|^{1/4}\quad (|s|\le1/4). \tag{5}
$$
下面补所用 [07 角频稿][angle] 的多项式依赖。将其角频尺度记为 $J$，取固定角截断。$r$ 的所有固定次半范数成本均为多项式，转移在 $|\lambda|\le C r^3,\ r^{-1}\le |q|\le 2r^{-1}$。在 07 的式 (2) 后分片时，可取至多 $Cr^C$ 份，每份的严格降幅至少 $c r^{-C}$，时间轴与其倒换标架矩阵至多 $Cr^C$。例如空间转移长度与时间分量绝对值之差至少 $c r^{-5}$，取沿空间转移或其反向、速度 $1-c' r^{-8}$ 的相应类时轴，取 $c'$ 足够小，参数网格用固定充分高的 $r$ 负幂。角及频率可用矩形光滑分割，权及有限阶导数皆为多项式。可作乘积窗，故各片的 $L^1$ 卷积界也是多项式。

当 $J\ge r^{C_1}$，在 07 的式 (3) 取固定充分小的 $\rho$。其中 $|q(v-u)-\lambda y|\asymp J$ 强制 $c r J\le\pm v\le C r J$，号由两频片确定。其余 $|u|+|y|\le C J^\rho$ 的结论不变，可在分部积分前将 $\rho$ 略缩小。明确地，逆坐标每次微分只多用 $r$ 的固定幂，角权第 $j$ 阶导数再付 $J^j$，故在 $|X|>J^{1+\rho/4}$ 用足够多的分部积分即可，$X$ 为时空坐标。在剩余区，角参数 $t/J$ 先截 $|t|\le J^{\rho/4}$，再在 $\lambda,q$ 上分部，最后对角相位展到一次，其二阶余量为 $O(r^3 J^{-1+3\rho/4})$。有限次 Taylor 及恢复 $t$ 积分后得到上述纵向支撑。此处只要求在应力图界所用的有限个半范数有误差 $O(J^{-M})$。先取 $M$ 超过两次图界对截断窗所付的固定次数，再定各分部及展开次数，最后增大 $C_1$ 支付全部固定 $r$ 幂。故同号角片间距 $>J^{-1/2+1/10}$ 时仍有该稿 (4) 及其积分估计，常数至多 $Cr^C$。在降能递推中每步用的是
$$
       t(K)\le C r^C J^{-1/2+1/10}+t(K-\gamma),
$$
见该稿交换中间两项后除以 $\langle w,Zw\rangle$ 的证明。步数至多多项式，未让一个大常数在每步相乘。小于 $r^{C_1}$ 的 $J$ 用平凡上盖。所有片求和得到角 Sobolev 阶 $1/8$ 的多项式界，故得 (5)。

由旋转协变，对 $0<w\le1/4$，将 (5) 限于 $|\theta|\le w$ 并在输入上撤去旋转，(3) 给
$$
      \|(A_s-A_0)z\|\le C_B r^{N/2}w^{-1/2}|s|^{1/8}
                                      +C_B r w^{1/2} .
$$
先取 $w=r^{-8}$，再将 $s$ 按宽度 $r^{-N'}$ 的光滑紧支概率平均，$N'$ 取固定充分大。结合 (4)，角平均给出的真实应力 $T(F_r)$ 在 $z$ 上距 $G_{n_i}z$ 至多 $C_B r^{1-p}$。这里全过程只用一根给定轴的 $Q$ 矩及 (3)。

## 由应力到外代数

该平均的动量窗由 07 角频稿 (2) 将 $(\theta,\lambda,q)$ 换为 $\lambda n_\theta+q e_\theta$ 得到。支撑半径多项式，Jacobian 的模为 $|q|/\sqrt2$。因 $N'$ 已固定，第 $k$ 阶动量导数的一次范数至多 $C_k r^{C_2(1+k)}$，可由显式坐标 $\lambda=\sqrt2 p^0$、$q=\pm\sqrt{|\mathbf p|^2-(p^0)^2}$、转动方向由平面向量的辐角相减得到。取 $r=R^\epsilon$，$0<\epsilon<1/(2C_2)$，即可在应力图所用的每个固定半范数以任意 $R$ 负幂截到 $|t|+|\mathbf x|<R/2$。截后取实对称应力，闭包与外代数对易。故 (2) 第一式由 (4) 及图误差成立，$c$ 可取充分小的正数。

对任一紧参数的零旋转段，外余量在段上始终至少是原来的一份固定倍数。这由到闭因果锥的欧氏距离与 $|\mathbf x|-|t|$ 可比及标架逆矩阵有界给出。于是可直接对共轭后的 $C$ 在态上求导，代入第一式，沿前述有界字积分得到第二式。特别，任一方向上推进距离 $s\ge0$ 时，若初始余量为 $L$，将路分成单位段得
$$
   |\omega_z(\tau_{\mathrm{boost}(s)} C-C)|
                             \le C_B(Le^{-s})^{-c}
         \quad(Le^{-s}\ge C_0,\ \|C\|\le1,\ C\in\mathfrak E_L).      \tag{6}
$$
费用按几何级数求和。下一页接[长角锥](horn.md)。

[lorentz]: ../../20261211-ising-kac-fold/generator/lorentz.md
[angle]: ../../20261211-ising-c4-07-radial-comparison/massless/angle.md
[axis]: ../../20261211-ising-c4-07-radial-comparison/lattice/axis.md
[stress]: ../../20261211-ising-c4-08-even-spectrum/operator.md
[profile]: ../../20261211-ising-c4-08-even-spectrum/ward/profile.md
[ward]: ../../20261211-ising-c4-02-entropy/balance/ward.md
[orbit]: ../../20261211-ising-c4-02-entropy/review/orbit.md
