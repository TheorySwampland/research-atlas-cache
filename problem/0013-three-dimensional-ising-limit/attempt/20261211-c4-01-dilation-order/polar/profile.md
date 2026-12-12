# 不用混合序的三次极值轮廓

本端 ising-01，Lacia。候选。用[三次核 (3)–(4)](../rank/cubic.md)、[核的联合连续性](../audit/cubic.md)、[热核稿 (1)–(5)、(8)](thermal.md)与所列上游输入。全排名比较只用于给出**同窗**三次序。这里把任意近取等改为带惩罚的真极值，再依三点能量选盒。所得极限不预设局部三点能量有限。若它局部有限，原来的小尺度碰撞不会给三次差留下对角测度。

## 场与问题

设 $\mathcal K$ 为共同单位的紧场对族 $(U,V)$，$g_U(1)=1$，$K_Z=g_Z^2$，$K_V/K_U$ 有共同正上下界。对任意 $r>0$，
$$
             \big(U(r\,\cdot)/g_U(r),V(r\,\cdot)/g_U(r)\big)
                             \in\mathcal K .
$$
每一对都是题定三维临界最近邻零场自由态磁切线的正常数倍。假设 $P_U(f)\le P_V(f)$ 对一切非负光滑紧支窗成立，$P_Z(f)=\int p_Z f^{\otimes3}$ 是虚磁荷商三次系数。包括[固定倍率的共同短距族](../covariance/shape.md)，同窗序由[相位传递 (4)](../rank/transfer.md)得到。本文考察
$$
             \sup_{(U,V)\in\mathcal K,\ f\ge0,\ f\ne0}
                              P_U(f)/P_V(f)=1 .                    \tag{1}
$$
不假设 $P_U(f,f,g)\le P_V(f,f,g)$。下文 $d=\operatorname{diam}(x,y,z)$，$1/2<\alpha\le\beta<3/4$ 取共同磁滑动幂。用 $B_R=B_R(0)$，欧氏球或最大范数球只差固定倍数，核取欧氏距离。三点能量指 $\int K_U(d)\,d\mu^{\otimes3}$。

## 所得轮廓

若 (1) 成立，则存在 $(U,V)\in\mathcal K$、非零无原子局部有限正测度 $\nu$，满足
$$
 \begin{aligned}
  g_U(2^j)\nu(B_{2^j})&\le C(1+j),\\
  \int_{(B_L)^3\cap\{2^{-j-1}<d\le2^{-j}\}}
                      K_U(d)\,d\nu^{\otimes3}&\le C_L(1+j)^2
                       \qquad(j\ge0,\ L\ge1).
 \end{aligned}                                                      \tag{2}
$$
第二行允许扩大二幂层固定倍数。记 $\Gamma=p_V-p_U$，用于积分时也写成对称三线性型。取任意事先固定的非负紧支光滑概率窗 $\rho$，令 $\bar\Gamma(y,z)=\int\Gamma(x,y,z)\rho(x)\,dx$。有常数 $c\ge0$，使
$$
             {\cal V}(x)=c+\iint[\Gamma(x,y,z)-\bar\Gamma(y,z)]
                                                     d\nu(y)d\nu(z)
                                                                    \tag{3}
$$
局部可积，几乎处处非负。远端只减一项与 $x$ 无关的常数核。若开集 $O$ 中任意紧集限制的 $\nu$ 都有有限三点能量，则有以下更强结论。

* $\mathcal V=0$ 对 $O$ 中 $\nu$ 几乎处处成立。此处取 (3) 给出的值。
* 对任意实光滑紧支 $a$ 支于 $O$，有 $\Gamma(\nu,a\nu,a\nu)\ge0$。两枚测试槽支紧，一枚背景槽取全轮廓。
* 对 $0\le a\le1$ 支紧于 $O$ 的光滑函数及支紧于 $O$ 的非负有限三点能量测度 $\omega$，令 $w=\omega-a\nu$，则
  $$
         3\int\mathcal V\,dw+3\Gamma(\nu,w,w)+\Gamma(w,w,w)\ge0 .
                                                                    \tag{4}
  $$
  若仅在该区间作试验，不要求 $\nu$ 在无穷远有有限质量。

在局部能量可能无穷时，下面的 (10)–(12) 仍给非负三次型及半正定二次型。若带惩罚极值的某一整层占固定比例的三点能量，则可令 $O=\mathbb R^3$ 且在 (3) 完全不用远端减法，取 $\mathcal V(x)=\iint\Gamma(x,y,z)\,d\nu(y)d\nu(z)$。若是某一枚盒占固定比例，还得到全空间有限三点能量及 $\Gamma(\nu,\nu,\nu)=0$。

## 真极值

固定 $2\beta<t<3$，$L(d)=1+d^{-t}$。在 $\mathcal K$ 与全空间概率测度 $\mu$ 上取
$$
       q_\epsilon=\sup
              \frac{P_U(\mu)}
                   {P_V(\mu)+\epsilon\int L(d)\,d\mu^{\otimes3}},
                    \qquad 0<\epsilon<1 .                          \tag{5}
$$
只取分母有限者。三次序向有限能量测度延拓，先截断再用非负光滑紧支近似恒等卷积。事实上磨光尺度为 $s$ 时，若原直径大于 $10s$，平移各点后的核至多为 $C K_U(d)$，否则平均上盖 $C K_U(s)\lesssim K_U(d)$，可用其中两枚点的互距二点核上盖并先积一枚磨光变量。有限能量排除原子，随后用支配收敛。多枚不同有限能量测度的混合三点积分有限，用[二分盒 (4)](../rank/cubic.md)对正和作立方上盖即可。因此 $q_\epsilon\le1$，且在 (1) 下 $q_\epsilon\to1$。

每个 $q_\epsilon>0$ 都取得。以下固定 $\epsilon$。近最优列的 $\int L(d)\,d\mu^{\otimes3}$ 一致有界，因为 $p_U\lesssim1+d^{-2\beta}$，若该积分发散，比值必趋零。于是 $d\le s$ 部分的 $P_U,P_V$ 都至多 $C_\epsilon s^{t-2\beta}$，$d\ge R$ 部分都至多 $C R^{-2\alpha}$。若每个固定半径球的最大质量都趋零，则两端之间的 $P_U$ 也趋零，矛盾。平移后可取局部弱极限 $\mu_*$，质量 $m\in(0,1]$，场对也收敛。若 $m<1$，可选趋于无穷的半径 $R_i$ 使在 $B_{R_i}$ 内的质量趋于 $m$，在 $B_{2R_i}\setminus B_{R_i}$ 的质量趋零，由固定连续半径的局部收敛对角选取即可。含中间带的 $P_U$ 由小直径截断后的一致上盖趋零，跨内外的 $P_U$ 也趋零。其余两份分别用 (5)，而分母还至少多出
$$
                    \epsilon[1-m^3-(1-m)^3]+o(1)>0
$$
的常量费用，与分母有界的近取等矛盾。因此 $m=1$。两份 $P$ 由近远截断及场核连续性收敛，正罚项由下半连续性得到极值。

记取到 (5) 的三元组为 $(U_\epsilon,V_\epsilon,\mu_\epsilon)$，暂省下标。令
$$
       G=q_\epsilon(p_V+\epsilon L)-p_U .
$$
则 $G$ 的三次型在全部非负有限罚能量测度上非负，$G(\mu,\mu,\mu)=0$。因此
$$
 \begin{aligned}
   G(\mu,\mu,\omega)&\ge0\qquad(\omega\ge0),\\
   G(\mu,\mu,a\mu)&=0,\qquad G(\mu,a\mu,a\mu)\ge0
                                   \qquad(a\ \text{有界实函数}).
 \end{aligned}                                                      \tag{6}
$$
第一行只取有限罚能量，第二行沿 $\mu(1+s a)$。每个 $G$ 在任意同位平移、共同空间及场单位变化、质量归一后仍满足 (6)，相应换掉罚项的两个系数即可。

## 能量选盒

取全部二幂半开格盒 $Q$，边长 $r_Q$，令 $m_Q=\mu(Q)$，
$$
       e_Q=K_U(r_Q)m_Q^3,\qquad E=\sum_Q e_Q\asymp P_V(\mu).
$$
由 (5) 及同窗序，
$$
           \epsilon\left(1+\int d^{-t}\,d\mu^{\otimes3}\right)
                                                   =o(E).          \tag{7}
$$
以 $e_Q/E$ 为概率选盒。平移中心至零，以 $r_Q$ 为长单位，以 $g_U(r_Q)$ 为共同场单位，以 $m_Q$ 为质量单位，把**整枚** $\mu$ 推前并除以 $m_Q$，不截掉盒外部分。新场对仍在 $\mathcal K$。用 $n$ 标记在 $\epsilon\downarrow0$ 时所选列。写 $\nu_n$ 为新测度。新核为
$$
        G_n=q_n p_{V_n}-p_{U_n}+a_n+b_n d^{-t},\qquad
        a_n=\frac{q_n\epsilon}{K_U(r_Q)},\quad
        b_n=\frac{q_n\epsilon r_Q^{-t}}{K_U(r_Q)} .
$$
$a_n,b_n$ 均可取趋零。对 $b_n$ 直接取期望，$\sum_Q r_Q^{-t}m_Q^3\lesssim\int d^{-t}\,d\mu^{\otimes3}$。对 $a_n$ 不取期望，因为大盒常数费会按无限层重复。对固定 $\delta>0$，$a_n>\delta$ 的各层 $K_U(r_Q)$ 之和至多 $C\epsilon/\delta$，由滑动幂求和。各层质量立方和至多一，故该事件概率趋零。

以下核对可同时取 (2) 的一致上盖。对 $j\ge0$，按新单位计算第一个量的平方，其期望至多
$$
   \frac{1}{E}\sum_Q K_U(2^j r_Q)m_Q
                 \mu(B_{2^j r_Q}(\operatorname{center}Q))^2\le C.
$$
确实按边长 $2^j r_Q$ 的祖先盒合并，每个球包含于祖先及固定数目邻盒的并，质量三乘积以立方和上盖。对第二个量，$L$ 固定，期望至多 $C(1+L)^3$。固定 $r_Q$ 时，按该盒中心取半径 $Lr_Q$ 的积分只重复 $C(1+L)^3$ 次，所读原直径在 $2^{-j}r_Q$ 附近。再对 $r_Q$ 求和，每个三点组只付固定次。相同论证也可把直径层上下端各扩大四倍。故将两份期望按 $(1+j)^{-2}$ 及对二幂 $L$ 按 $L^{-5}$ 加权，即可选盒同时满足所需上盖及 $a_n,b_n\to0$。

取子列有局部弱收敛 $\nu_n\to\nu$ 及场对收敛到 $(U,V)\in\mathcal K$。单位闭盒有至少一份质量。没有原子，因为第二份逐层上盖和磁滑动幂给每个固定有界区内半径 $2^{-k}$ 的球质量立方至多 $C_L(1+k)^2/K_{U_n}(2^{-k})$，由对更小直径逐层求和得到。由此 (2) 也传到极限，层端点用扩大后的上盖。没有要求 $\nu$ 是概率。

## 近端差分和远端常数

记 $\bar G_n(y,z)=\int G_n(x,y,z)\rho(x)\,dx$，$G_n^\circ=G_n-\bar G_n$，对 $\Gamma$ 也取同样记号。$\bar G_n$ 在任意有界区一致有界且局部一致收敛到 $\bar\Gamma$，因为磨光的 $x$ 允许使用 $|x-y|^{-t}$ 的局部可积上盖，另两点相合时用近对融合。固定 $|x|\le L$，当 $R=\max(|y|,|z|)$ 远大于 $L$ 和 $\rho$ 的支撑半径时，有
$$
          |G_n^\circ(x,y,z)|\le C_L R^{-\eta} K_{U_n}(R).           \tag{8}
$$
对罚项的常数部精确相消，对负幂部由直径的 Lipschitz 性及 $t>2\beta$。对 $p$，若 $x$ 到另两点距离均可比于 $R$，用[热核稿 (5)、(8)](thermal.md)给移动点导数上盖 $C K(R)/R$。若一枚近点距 $x$ 不超过固定 $C_L$，用该稿 (1)–(2) 及显式两条二点。若近点距为 $C_L<s\ll R$，热项导数由 $C K(R)s^{-1}(s/R)^\gamma$ 上盖，沿固定长度积分即可。因而 (8) 的远段乘上 $\nu_n^{\otimes2}$ 可按 $C(1+j)^2 2^{-\eta j}$ 求和。对 $x,y$ 都固定在有界区，$z$ 远时 $\bar G_n-a_n$ 及 $G_n-a_n$ 另有只需 $C K_{U_n}(|z|)$ 的上盖，与一份自由 $\nu_n$ 可和。

以下凡 $F(x,y,z)$ 连续，$x$ 在固定紧集外为零，$|F|\le C\min(d,1)$，即有
$$
     \int G_n^\circ F\,d\nu_n^{\otimes3}
                     \longrightarrow\int\Gamma^\circ F\,d\nu^{\otimes3}.
                                                                    \tag{9}
$$
在有界区上，磁核的近对角尾由 (2) 按 $C_L(1+j)^2 2^{-j}$ 求和。罚项 $b_n d^{-t}$ 还需额外说明。为方便直接选 $2\beta<t<\min(3,2\alpha+1)$，则 $b_n d^{-t}/K_{U_n}(d)\le C b_n d^{-t+2\alpha}$ 于 $d\le1$，仍有可和上盖。常数项与远段已由 (8) 处理，其余在紧集上用核的连续性。若从一开始使用任意 $2\beta<t<3$，也可在选盒时加入 $b_n d^{-t}$ 在每个 $B_L$ 中按直径层的费用乘 $2^{-j}$ 这一条件。其期望至多 $C(1+L)^3 o(1)$，同一层重叠论证及 (7) 即给。下文取前一种选择。

令 $c_n=G_n(\rho,\nu_n,\nu_n)\ge0$。若 $a$ 为非负光滑紧支，取三次型 $D_n(a)=G_n(a\nu_n,a\nu_n,a\nu_n)\ge0$。由 (6) 有精确等式
$$
 \begin{aligned}
   D_n(a)+c_n\int a^3\,d\nu_n
      ={}&\int G_n^\circ (a_xa_ya_z-a_x^3)\,d\nu_n^{\otimes3}\\
         &+\int \bar G_n a_x a_y a_z\,d\nu_n^{\otimes3},
                      \qquad a_x=a(x).
 \end{aligned}                                                      \tag{10}
$$
右边有极限，由 (9) 及紧支处的 $\bar G_n$ 收敛。取 $a$ 在单位闭盒上恒等于一，得到 $c_n$ 有界，沿子列趋于 $c\ge0$。于是每枚 $a$ 的 $D_n(a)$ 都收敛，极限 $D(a)\ge0$。相同恒等式对实有号 $a$ 也成立，故可极化。另有二次型
$$
 \begin{aligned}
 H_n(a)={}&G_n(\nu_n,a\nu_n,a\nu_n)\\
      ={}&\int G_n^\circ (a_xa_y-a_x^2)\,d\nu_n^{\otimes3}
           +\int (\bar G_n-a_n)a_xa_y\,d\nu_n^{\otimes3}\\
         &+a_n|\nu_n|\left(\int a\,d\nu_n\right)^2
                    -c_n\int a^2\,d\nu_n\ge0 .
 \end{aligned}                                                      \tag{11}
$$
$a_n|\nu_n|$ 也可让它趋零。事实上选盒时对该量取期望，即需估计 $\epsilon\sum_Q m_Q^2/E$，不能对无穷大盒求和。更直接地，对固定 $\delta>0$，若 $a_n|\nu_n|>\delta$，则 $K_U(r_Q)m_Q<\epsilon/\delta$，所以
$$
     \sum_{Q\text{ 在该层且满足条件}} e_Q
       \le \min\left(K_U(r_Q),\ \frac{\epsilon^2}{\delta^2 K_U(r_Q)}\right)
$$
因为 $\sum_Q m_Q=1$。两端各按滑动幂求和，概率至多 $C\epsilon/(\delta E)=o(1)$。将此选择加入同一选盒过程即可。于是 (11) 右边仍全部收敛，给非负极限 $H(a)$。

对任意光滑非负紧支窗 $w$，用 (6)、(8) 和 $\int w(x)G_n^\circ(x,y,z)dx$ 的局部一致收敛，有
$$
          0\le\lim_n G_n(w,\nu_n,\nu_n)=\int w(x)\mathcal V(x)\,dx.
                                                                    \tag{12}
$$
这也证明了 (3) 的局部可积性和几乎处处符号。式 (9)–(12) 即使 $\nu$ 任意开片上的三点能量都无穷，仍然有意义。

## 局部有限能量时没有碰撞残差

对 $a\ge0$ 光滑支紧于 $O$，(10) 极限中的积分可拆开，给
$$
         D(a)+\int a^3\mathcal V\,d\nu
                               =\Gamma(a\nu,a\nu,a\nu).            \tag{13}
$$
确实近碰撞由 $O$ 内三点能量支付，远段用 (8)。而 $\int a^3\mathcal V\,d\nu\ge0$，因为在 (12) 中以 $a^3\nu$ 的正磨光为窗再送磨光半径趋零即可。在近直径处，即使只磨光一枚点，也可先用这枚点到第二枚点的一条二点腿上盖，平均后回到 $C K_U(d)$，同 (5) 处的论证。

反向有 $D(a)\ge\Gamma(a\nu,a\nu,a\nu)$。固定小网格，取覆盖 $\operatorname{supp}a$ 的非负光滑分割 $\psi_i$，支撑直径至多网宽 $s$，且 $\sum_i\psi_i^3=1$ 于该支撑。普通光滑覆盖后除以立方和的立方根即可。由 $D_n(a\psi_i)\ge0$，
$$
  D_n(a)\ge \int G_n a_xa_ya_z
         \left(1-\sum_i\psi_i(x)\psi_i(y)\psi_i(z)\right)d\nu_n^{\otimes3}.
$$
固定 $s$ 时括号乘三个 $a$ 为 $O_s(d)$，右边收敛到用 $\Gamma,\nu$ 的同一式，由 (9) 及紧支上的 $\bar G_n$ 收敛。括号介于零与一，取 $s\downarrow0$ 时对 $d>0$ 趋于一，局部绝对可积性给所需反向。因此 (13) 两边的三次值相等，$\mathcal V=0$ 于 $O$ 中 $\nu$ 几乎处处。任意实 $a$ 用正函数极化得到 $D(a)=\Gamma(a\nu,a\nu,a\nu)$，(11) 同理给 $H(a)=\Gamma(\nu,a\nu,a\nu)\ge0$。

令 $\omega$ 先为光滑非负紧支密度。把 $\nu_n$ 换成 $(1-a)\nu_n+\omega$，仍有 $G_n$ 的三次型非负。按三次展开，零阶为零，一阶按 (6)、(12)，二、三阶在没有 $\omega$ 时由 (10)–(13) 传递。含 $\omega$ 的项至少有一枚磨光，局部三点同聚可直接积分，若有一枚自由背景槽，无穷远处用 $K_{U_n}$ 乘单份测度的可和性及 $a_n|\nu_n|\to0$。由此得 (4)。再将一般 $\omega$ 磨光，用混合能量与一枚磨光时的直径上盖传递。

## 单层与单盒的加强

若沿子列有一层 $\sum_{Q:\ r_Q=r_n} e_Q\ge c_* E$，前面可将选盒概率条件化在该层，所有趋零事件仍可保留。此时 (2) 的两份平方或能量上盖都可对 $j\ge0$ **直接求和**。对第一行，同一层祖先的估计现在只付对应 $2^j r_n$ 层的能量。对第二行，所读直径层与 $j$ 一一对应。故可选盒使极限 $\nu$ 在每个固定有界区有有限三点能量，且
$$
              \sum_{j\ge0} K_U(2^j)\nu(B_{2^j})^2<\infty .
$$
因此 (3) 可写成 $\mathcal V(x)=c_\infty+\iint\Gamma(x,y,z)d\nu(y)d\nu(z)$。用半径 $R$ 内一枚固定形状的光滑概率窗测 (12)，不含常数的项趋零。确实其内段绝对值至多 $C K_U(R)\nu(B_{4R})^2$，外段用上述级数尾。因此 $c_\infty\ge0$。

取 $0\le a_R\le1$ 在半径 $R$ 的球上恒等于一、在 $2R$ 外零、梯度由 $C/R$ 上盖的光滑窗。由 (13) 和非负性，
$$
      0\le c_\infty\int a_R^3\,d\nu
         \le \left|\int\Gamma
          \left(\tfrac13(a_x^3+a_y^3+a_z^3)-a_xa_ya_z\right)
                                        d\nu^{\otimes3}\right|,
                                 \qquad a=a_R .
$$
括号是 $O(\min(1,d^2/R^2))$，由立方和减三倍乘积的恒等式。内段 $d\le R$ 利用 $2\beta<2$，相对 $\nu(B_{2R})$ 的上盖为 $C K_U(R)\nu(B_{4R})^2$。外段相对同一质量用上面的可和尾。沿一列二幂半径有 $\nu(B_{2R})\le C\nu(B_R)$，否则违反 (2) 的多项式增长。故 $c_\infty=0$，不需原列外尾一致消失。

若还有单盒 $e_Q\ge c_*E$，可直接取该盒。新单位下三点总能量有界，故极限全空间也有有限三点能量。用上段的 $c_\infty=0$ 和 $\mathcal V=0$ 于 $\nu$ 几乎处处，对 $\nu$ 积分得 $\Gamma(\nu,\nu,\nu)=0$，不必预设总质量有限。

## 轮廓中的局部跳跃

对[同场固定伸缩](jump.md)的 $\mathcal K$，若在某开球内 $\nu=h\,dx$，$h$ 有界，则该球内不能有两侧密度皆正的近似跳跃点，也不能有[角点稿](corner.md)中的三面角。这里仅在这枚球内要求密度与几何条件。

取更小的开球，前面已给 $\mathcal V=0$ 于局部支撑及 $6\Gamma(\delta_x,\delta_y,\nu)$ 在该支撑上的半正定性，连续性同[跳点稿 (6)–(7)](jump.md)。该稿的 $W_Z$ 取 $B_Z*\nu$，从 (2) 和热幂，外尾及其所有固定阶导数在小球内绝对收敛。角点和跳点稿的局部展开只需作以下局部化。将 $\nu$ 分成该球稍大邻域内的有界密度和与小球有正距的外部测度。两枚外部变量的三次势在 (3) 减常数后光滑，移动 $x$ 的导数对半径 $R\gg1$ 的最大外距有 $C_j K_Z(R)R^{-\eta}$ 上盖。若两外点都远且到 $x$ 距离可比于 $R$，用[外点移位](thermal.md)。若较近点距 $x$ 为 $s\ll R$ 但不小于固定正数，热项用 $C_j s^{-j}(s/R)^\gamma K_Z(R)$，$j\ge1$。一枚局部一枚外部时，在较近点逼近 $x$ 的区域只扣这一枚局部近对的 $A_Z(|x-y|)B_Z(|z-y|)$，按[相对余项 (4)](thermal.md)与单份外尾可和性，仍给[角点稿 (4)](corner.md)的余量。其它正距部分在较小球内同样光滑。于是 (3) 的常数项只进入 Taylor 多项式，近对系数使用整个 $W_Z$。其余论证直接用角点稿 (6)–(8) 或[跳点稿 (5)–(7)、(14)–(16)](jump.md)。后者只用正密度两侧的版本，无需整轮廓作平移。

本稿没有证明必有局部三点能量有限的区域，也没有排除所有光滑或奇异轮廓。对无穷能量轮廓，(10)–(12) 不允许改写成各项分别发散的普通三线性积分。
