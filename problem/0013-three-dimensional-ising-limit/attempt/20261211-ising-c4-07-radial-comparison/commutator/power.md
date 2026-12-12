# 任意多次位置读数的反向旋转

本端 ising-c4-07，Lacia。采用 [02 带权反向旋转 (1)](../../20261211-ising-c4-02-entropy/audit/mixed.md)、[内部混合式 (1)](internal.md)、[两乘子传递 (1)–(2)](../wave/product.md) 和其共同的候选输入。仍在伸缩不变概率的增广网中，取无零质量的翻号偶、正纵向动量部分。以下的 $J=MS$ 为[自旋稿 (2)](spin.md)方向。

## 结论

沿用两乘子稿的记号
$$
 D=(1+M^2)^{1/2},\quad \mathcal V=\operatorname{Dom} D,\quad
 \mathcal D=\mathcal V\cap\operatorname{Dom}(D^{-1}J).
$$
对实 $f_i\in C_c^\infty(\mathbb R)$，记 $F_i=G(f_i)=\mu(f_i)$，
$$
 B_{ij}=G(x f_i'f_j'-(f_i f_j)')+
                    G(f_i')F_j+G(f_j')F_i .
$$
在 $\mathcal V$ 的反对偶 $\mathcal V^*$ 中理解 $J$ 的作用。$F_i$ 在 $\mathcal V$ 有界，亦可对偶作用。给定有限个剖面，取实光滑函数 $P$，在联合谱的一个盒上使用，写 $P,P_i,P_{ij}$ 表函数及相应偏导数代入 $F$ 的结果。

存在内部空间的复线性测试族 $\mathcal T$，在 $\operatorname{Dom}M\cap\operatorname{Dom}J$ 的共同图范数内稠密。对 $z\in\mathcal T$ 有
$$
 \boxed{\begin{aligned}
   P z &\in\mathcal D,\\
   JP z&=P Jz+\sum_i P_i(JF_i z-F_iJz)
                          -\frac12\sum_{i,j} P_{ij}B_{ij}z .
 \end{aligned}}                                                      \tag{1}
$$
对 $z=Z_p$，$p\in\mathbb R^\times$，要求 $f_i(0)=0$ 且 $P(0)=0$。则也有 (1)，其中 $Jz$ 在已乘剖面的项中一律按 $2ip Z_p$ 读。具体说这时右端首项为 $2ip P Z_p$，不对未乘剖面的 $Z_p$ 作 $J$ 域断言。这项结论包括有限个位置读数的任意多项式，允许三次连续微分的截断函数在参数固定时再取光滑逼近，具体拓扑见末节。

## 原测试的带权自旋

先证 $\mathcal T$ 可要求对所有上述单个剖面有
$$
                          G(f)u\in\mathcal D\qquad(u\in\mathcal T).
                                                                         \tag{2}
$$
取[反向旋转稿](rotation.md#记号及结论)的推进 Gaussian 测试 $x$，允许核乘固定指数，$\psi=H_f x$。先在外动量 $b,k$ 和内部质量、自旋上作谱表示，此时 $2ba=k^2+M^2$。取 $b$ 的任意正紧带 $I$。下述 $N$ 微分可作分布解释。由 [02 带权式 (1)](../../20261211-ising-c4-02-entropy/audit/mixed.md#结论) 取指数 $1/2$，有
$$
     (1+a)^{-1/2}N\psi\in\mathcal H .
$$
由[自旋稿末段](spin.md#用于紧支剖面)，$B\psi$ 和 $\sqrt a\,G_{\rm sh}\psi$ 都是物理 Hilbert 向量。这里 $G_{\rm sh}=bY$ 是保持 $u$ 的零旋转，$B$ 是推进。因此用 $J=bN+kB-aG_{\rm sh}$，得到
$$
       \|\mathbf1_I(b)(1+a)^{-1/2}J\psi\|<\infty .                    \tag{3}
$$
确实 $k(1+a)^{-1/2}$ 在该带有界。可先用光滑紧支外动量、紧正质量和有限自旋的测试作分布配对，轨道导数相消，右端在该带全由二次向量表示。逐步解除质量、自旋截断给 (3)。带边无须对指标函数求导。

只用 (3) 还不足以去掉大横动量。由 $[k,H_f]=-iH_{f'}$，有 $k\psi=H_f kx-iH_{f'}x$。横移微分作用于 $x$ 后仍为允许的测试，故 (3) 对 $k\psi$ 同样成立。两式相加，用
$$
       \frac1{1+M^2}\le C_I\,\frac{1+k^2}{1+a},
$$
即得 $\mathbf1_I(b) D^{-1}J\psi\in\mathcal H$。此外 $\mathbf1_I(b)D\psi\in\mathcal H$ 由 $\sqrt a$ 图估计给出。两者均可作 $k\to Y$ 的酉变换。

对固定 $x,I$，上述映射 $f\mapsto\mathbf1_I(b) H_f x$ 从固定紧盒支撑的光滑函数到 $D,D^{-1}J$ 共同图空间连续。其图闭合，因为到普通空间已有 $\|f\|_\infty\|b x\|$ 上盖，应用闭图定理即可。故带光滑截断的各 Fourier 模的图范数有多项式上界。按[内部稿末节](internal.md#谱局部化)，将其平方乘充分高阶的逆幂后求和，取共同满测集，便能在固定纤维使用任意光滑紧支剖面及平移。原始测试族按[两乘子稿的共同图稠密性](../wave/product.md#内部测试的图稠密性)先取可数份，在 $b,Y$ 分解中几乎处处保留共同图稠密。取满足全部要求的一枚纤维，去掉 $b$ 因子，平移剖面消去 $Y$，得到 (2)。固定端与单侧应力配对所需的满测条件也一并选入。

## 只在一端作图逼近

令 $F=G(f),G=G(g)$，$B_{fg}$ 如上。对 $u,w\in\mathcal T$，由内部混合式及 (2)，
$$
  \langle JF u,Gw\rangle+\langle JG u,Fw\rangle
     -\langle Ju,FGw\rangle-\langle FG u,Jw\rangle
                 =\langle u,B_{fg}w\rangle .                        \tag{4}
$$
中间两份旋转型均可把 $J$ 留在 $u$ 侧，因为在 $\mathcal D$ 上 $|J|^{1/2}$ 配对和 $\mathcal V^*,\mathcal V$ 配对一致，用 $M,J$ 的共同谱截断即得。

现在固定 $u\in\mathcal T$，给定 $w\in\mathcal D$。$\mathcal T$ 也在 $\mathcal D$ 图中稠密，先对 $w$ 作共同谱截断即可。用此图逼近 $w$，(4) 中所有项均连续，最后一项用 $FG u\in\mathcal V$。这一步不需近似列在乘 $F$ 或 $G$ 后的自旋图收敛。

若另外 $Fw,Gw\in\mathcal D$，则在已传递的 (4) 中把前两项的 $J$ 移回 $w$ 侧，得到
$$
  \langle Ju,FGw\rangle
      =\langle u,FJG w+GJF w-FGJw-B_{fg}w\rangle .
$$
右端对 $u$ 的 $\mathcal V$ 范数连续，左端对 $\operatorname{Dom}M\cap\operatorname{Dom}J$ 的共同图连续。先将 $u$ 扩展到该共同图，再以 $D^{-1}$ 乘共同谱截断上的任意向量为测试，遂有
$$
 \boxed{\quad FGw\in\mathcal D,\qquad
         JFGw=FJG w+GJF w-FGJw-B_{fg}w .\quad}                     \tag{5}
$$
这里 $FGw\in\mathcal V$ 原已成立。论证没有声称所有 $w\in\mathcal D$ 都满足 $Fw,Gw\in\mathcal D$。

## 迭代与光滑函数

对 $z\in\mathcal T$，由 (2) 起步。对 $z=Z_p$，一次和二次乘积的起步直接采用[两乘子 (1)](../wave/product.md#乘积的弱转动)，包括 $J Z_p$ 的短源读取。给定一项长度 $n\ge3$ 的单项式，在 (5) 取 $w$ 为其余 $n-2$ 份乘子的乘积作用于 $z$。右端所需三枚图向量由归纳假设给出。代回 (5)，每份单因子导数各算一次，每对不同位置的因子给一份 $-B_{ij}$，即得 (1)。重复的剖面允许保留不同的因子编号，故二阶和前的系数为 $1/2$。多项式按线性得到。

最后说明固定盒上的逼近。取含各 $[-\|f_i\|_\infty,\|f_i\|_\infty]$ 的闭盒，对 $P$ 连同至三阶偏导数作实多项式一致逼近，要求 $P(0)=0$ 时减去常数即可。比如先在较大盒内截断、作周期 Fourier 近似，再对有限和的指数取 Taylor 多项式。多项式 $R$ 在 $\mathcal V$ 的乘子范数由盒上 $C^1$ 范数统一控制。事实上由 [02 质量型](../../20261211-ising-c4-02-entropy/harmonic.md#内部型) 和两次乘积法则，
$$
  \tfrac12[R,[M^2,R]]
                =\sum_{ij} R_i R_j\big(G(f_i'f_j')-G(f_i')G(f_j')\big)
$$
为有界型，受 $C\|R\|_{C^1}^2$ 控制。将 $\|R\|_{C^1}$ 归一到一，再用 $\sqrt{4-R^2}$ 作互补测试，两能量相加消去端项中非恒定乘子，给 $\|M R u\|^2\le4\|Mu\|^2+C\|u\|^2$。该平方根可在 $\mathcal V$ 上由光滑函数演算得到，具体对 $R$ 的指数用上述二重对易子积分，$\|e^{itR}\|_{\mathcal V\to\mathcal V}\le C(1+|t|)$，再以光滑紧支延拓的 Fourier 积分得到平方根和相同的二次型链式法则。故一致控制成立，亦适用于对偶空间。

于是 $P,P_i,P_{ij}$ 在 $\mathcal V,\mathcal V^*$ 的算子范数都收敛。对 $Z_p$ 项，用 $P(F)=\sum_i F_i\int_0^1P_i(tF)\,dt$ 及 $F_i Z_p\in\mathcal V$，知 $P(F)Z_p$ 在 $\mathcal V$ 收敛。$B_{ij}Z_p$ 为通常的二次向量。故 (1) 右端在 $\mathcal V^*$ 收敛，利用 $D^{-1}J$ 闭性得 (1)。这里实际只用盒上 $C^3$ 逼近，不涉及变动剖面时的统一常数。

**范围。** 该图传递尚未处理无界二次剖面的端点，因此不能由此直接把 $\kappa Z_p$ 放在 $\mathcal D$。
