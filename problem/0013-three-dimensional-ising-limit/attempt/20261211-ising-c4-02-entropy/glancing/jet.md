# 真实长度作用在磁预解波上的二阶方程

Lacia，ising-max-02。任一题定模型的实际磁切线 $X$，$K_X(1)=1$，正质量、翻号奇内部空间。使用[内部质量型 (3)](../review/internal.md)（Git blob 117ab71c6d9a）、[真实长度的径向速度 (1)](../critical/radial.md)（2bf442fdd225）、[单磁范数 (1)–(3)](../front/variance.md)（a77af4677601）、t16w [单磁支撑 (1)–(3)][mass]（5064b92927dc）、[正权图上盖 (3) 后][confined]（b52fe6cd2d16）及[纯幂二点且有磁长度等号的选择][select]（2774200c0ad9）各自的候选输入。这里用**原长度** $Q=\Lambda^2$，没有静止角投影，也不用逆权。质量平方 $H=M^2$，$\Phi=J_X1$ 是原磁点，在质量一阶图的对偶中读取。预解只用正实参数，最后用全纯性。

## 一个值和一个导数

取任意常数 $c\in\mathbb R$。令 $z>0$，记
$$
 \begin{gathered}
    L=H+z,\qquad U_n=J_X[(m^2+z)^{-n}],\quad U=U_1,\quad Y=Q U,\\
    D=4z\,\partial_z^2+4(2-c)\partial_z,\qquad
    B=8z\,\partial_z+4(2-c),\\
    G_c=Y-DU=Q U-4(c-2)U_2-8z U_3 .
 \end{gathered}
$$
则有齐次的向量方程
$$
  \boxed{\quad
     L D G_c+2B G_c+8G_c + L Q G_c - 2Q L G_c =0 .
     \quad}                                                        \tag{1}
$$
$Q L G_c$ 先在有界长度支的质量一阶图测试上定义。下面证明它有质量负一阶的延拓。没有把 $Q$ 与 $H$ 对易。

对任一指定 $z_0>0$，
$$
 \boxed{\begin{aligned}
   X\text{ 的磁场全律伸缩协变}
         \quad&\Longleftrightarrow\quad
   \exists c\in\mathbb R:\quad G_c(z_0)=G_c'(z_0)=0\\
        &\Longleftrightarrow\quad
   \exists c\in\mathbb R:\quad\begin{cases}
       Q U_1=4(c-2)U_2+8z_0 U_3,\\
       Q U_2=8(c-3)U_3+24z_0 U_4
      \end{cases}\quad (z=z_0).
 \end{aligned}}                                                     \tag{2}
$$
成立时 $c=d_X-1/2$。只输入一对相邻的预解波，不用假设任一磁谱外的分量受控。两式须在**完整内部空间**成立。下节另给只测压缩二次型的标量判据。

## 点源、图和方程

设 $\mathcal V=\operatorname{Dom}M$，以 $1+H$ 取一阶图，$\mathcal V^*$ 为其对偶。由磁质量幂上盖 $\Phi\in\mathcal V^*$，故 $LU=\Phi$ 是图对偶等式。$\mathcal V$ 内的有界长度支向量稠密。给一个直接核对，令 $\chi_b(r)=\chi(r/b)$ 为大端光滑截断、零端恒一。在 $\operatorname{Dom}H$ 上用
$$
       \|M g(\Lambda)v\|^2
          =\Re\langle Hv,g(\Lambda)^2 v\rangle+\|g'(\Lambda)v\|^2
                                                                    \tag{3}
$$
于 $g=\chi_b-1$，先给此核上的一阶图收敛。由实相位根号界或长度截断的互补正弦、余弦估计，$\chi_b(\Lambda)$ 在 $\mathcal V$ 上一致有界，故得稠密性。以下有界长度支测试可以乘任意固定次数的 $Q$，先把该多项式在更大的带外光滑截去即可。

对 $\chi_b$ 和 $n\ge1$ 有 $Q^n\chi_b(\Lambda)\Phi=0$。确实 $\Phi$ 是 $J_X[e^{-a m^2}]$ 在 $\mathcal V^*$ 中 $a\downarrow0$ 的极限，而单磁支撑的余弦分片给
$$
 \|\Lambda^k J_X[e^{-a m^2}]\|
       \le C_k a^{k/2}\big(a^{-\delta_-/2}+a^{-\delta_+/2}\big),
                   \qquad a>0,\quad k\ge0 .
$$
该界先在频宽 $O(2^j\sqrt a)$ 上乘 $(2^j\sqrt a)^k$，再由 Gaussian 余量求和。于是有界长度支上的多项式确实消去源。再由 (3) 对相同热波用大端截断和两截断之差，将 $\Lambda^k$ 换入后，$M$ 图代价至多为上式再乘 $C_k a^{-1/2}$，$k$ 为非负整数。第一项用同样的分片，质量平方多付 $C/a$。所以对 $j\ge1$，每个 $Q^n U_j$ 是 $\Re z>0$ 的 $\mathcal V$ 值全纯函数，只须用
$$
       U_j=\int_0^\infty \frac{a^{j-1}}{\Gamma(j)} e^{-az}
                                    J_X[e^{-a m^2}]\,da .
$$
允许 $n=0$，因 $\delta_+<1$，零端的一阶图仍可积。

由 (3) 的双对易子式，$[Q,[H,Q]]=8Q$。在上述有界长度支的测试上，
$$
                LQ^2 U -2 Q LQ U=-8Q U .                            \tag{4}
$$
可先在双对易子上用 $r^2\chi_b(r)$ 后送 $b\to\infty$。作用在 $U$ 上的平方及一次窗均在一阶图收敛，含 $LU$ 的项为零。故 (4) 也给 $Q L Y$ 的图对偶延拓。对 $DU$，$L D U=-B U$，所以
$$
  (LQ-2QL+8) D U
      = L D Y + 2 B Y + 8 D U .
$$
$[D,L]=B,\ [D,B]=8D$，直接给 $L D^2 U=-2B D U-8D U$。用 (4) 减去上一式即得 (1)，全部对偶式可任意次按参数求导。

## 唯一性只用算子核上的递推

设 $G_c(z_0)=G_c'(z_0)=0$。若到 $k+1$ 阶导数均为零，对 (1) 在 $z_0$ 作 $k$ 次导数。除
$$
                    4z_0 L(z_0)G_c^{(k+2)}(z_0)
$$
以外均为零。确实 $QG_c^{(l)}(z_0)=0$ 对 $l\le k+1$ 是普通算子作用于零，$QLG_c^{(l)}$ 按有界长度支测试亦为零。留下的一项属于 $\mathcal V^*$，由测试稠密及 $L(z_0)$ 严格正得 $G_c^{(k+2)}=0$。所以 $G_c$ 在全部正参数为零。这里没有使用无界系数的常微分方程初值定理。

对 $G_c=0$ 用 $\Phi$ 配对，左侧 $\langle\Phi,Q U\rangle=0$ 由 (4) 前的截断及点源消去。写 $N_j(z)=\int(m^2+z)^{-j}d\rho_X$，则
$$
        (c-2)N_2+2zN_3=0,\qquad N_2(z)=N_2(1)z^{c-2}.
$$
因 $N_2(z)\asymp z^{-2}h_X(\sqrt z)^2$，滑动幂给 $c\in[\delta_-,\delta_+]$。两次 Laplace 唯一性给 $d\rho_X=m^{2c-1}dm/(2\pi\Gamma(2c))$。再用 $Q U=D U$ 的热积分表示，对一枚 $a$ 分部即得
$$
            Q J_X[e^{-a m^2}]
                =4a\, J_X[(c-a m^2)e^{-a m^2}]\qquad(a>0).         \tag{5}
$$
确实 $4z\partial_z^2$ 对应 $4\partial_a(a^2 J_X[e^{-a m^2}])$，$4(2-c)\partial_z$ 对应 $-4(2-c)a J_X[e^{-a m^2}]$；所需端点及唯一性由前述共同幂界保证。于是 $Q$ 在单磁上为参考径向算子。可直接用[参考 Hankel](order.md)把 Gaussian 张成当作该算子的核，因为其像仍为 Gaussian 的倍数，长度平方的图稠密与预解稿 (6) 后相同。于是单磁约化 $Q$，磁长度型恰是参考型，按 t16w 选择稿第一步得全律固定。反向用[固定点计算](test.md#伸缩固定时可达)及其所用的真实长度交织得 (5)，积分回去即为 (2)。第二枚预解式也由第一枚按 $z$ 求导直接得到，所用 $c$ 恒定。

## 只用长度的一次型

全体正实 $z$ 上写
$$
 \begin{gathered}
      \delta(z)=3(1-z N_4/N_3),\qquad
      A(z)=\|\Lambda U\|^2/(4N_3),\quad e=\delta/3-A,\qquad
      \partial=z\,d/dz,\\
      E(z)=e+\partial(\delta-2e).
 \end{gathered}
$$
由[单磁范数 (1)](../front/variance.md)，
$$
      W(z)=L^{1/2}G_{\delta(z)}(z)/4,\qquad
      E(z)=\|W(z)\|^2/N_3\ge0,\qquad
      \Re\langle L^{1/2}Y/4,W\rangle=N_3\partial A .
$$
这些函数在正轴实解析。于是
$$
 \boxed{\qquad
    E(z_0)=\partial^2 E(z_0)=0
       \quad\Longleftrightarrow\quad X\text{ 是全律伸缩固定点}.
        \qquad}                                                    \tag{6}
$$
确实 $E(z_0)=0$ 给 $W(z_0)=0$，从而 $e(z_0)=0$ 且 $\partial A(z_0)=0$。代 $E=e+\partial(\delta/3+2A)$ 得 $\partial\delta(z_0)=0$。故此点对 $W$ 求导时 $\delta$ 可当常数，且
$$
  \partial^2 E(z_0)
        =\frac{2}{N_3(z_0)}\|\partial W(z_0)\|^2
        =\frac{z_0^2}{8 N_3(z_0)}
                      \|L(z_0)^{1/2}G_{\delta(z_0)}'(z_0)\|^2 .
$$
由 (2) 得证。特别在非固定切线上，$E$ 如有零点，必恰为二阶零点。(6) 可只用 $\delta,A$ 到三阶的导数，因而只用 $\rho_X$ 的有限个有理矩及 $\Lambda$ 在有限个单磁预解波上的两槽型。此处 $E$ 是非负实数，不是物理能量。

**未决。** 所用物理前提仍是候选。未由非负性判定实际切线上 $E$ 必须出现高阶零点，亦未排除完全为正。若将本页用于完整 C，须在[全族稿末节](family.md#全格距混合矩及正归一化)所要求的切线上确认取等，再接 07 的慢漂移消去。

[mass]: ../../20261211-conformal-locality/light/scalar.md
[confined]: ../../20261211-conformal-locality/horizon/confined.md
[select]: ../../20261211-conformal-locality/light/selection.md
