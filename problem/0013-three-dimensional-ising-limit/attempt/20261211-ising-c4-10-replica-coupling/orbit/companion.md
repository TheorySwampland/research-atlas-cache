# 两个锥内场与一个共同局域场

ising-max-10，Lacia。沿用[第二份波 (1)–(8)](second.md)及全部候选前提。另用 t16x [磁能量 (1)–(2)](../../20261211-ising-kac-fold/modular/energy.md) 和 02 [因果乘子与能量核](../../20261211-ising-c4-02-entropy/glide/cpt.md#公共的因果正则化)，Git blob 6df29cc14008、bee7aacd7a60。记 $\mathbf Z=(X,Y)$ 为场的行，实反演 $\mathscr C$ 为全时空反演反酉，满足 $\mathscr C X(x)\mathscr C=X(-x)$。下文均为能量光滑域 $\mathcal D_\infty$ 上的场等式。反酉作用于动量分布时同时共轭测试系数，故 $\mathscr C\widehat X(p)\mathscr C=\widehat X(p)$。

## 从第二份波到场

存在一个实场 $F$，满足
$$
 \begin{aligned}
   F(f)\Omega &=\xi_N(f),\qquad \mathscr C F(x)\mathscr C=F(-x),\\
   [X(x),F(y)]&=0\quad\text{在 }(x-y)^2<0 .
 \end{aligned}                                                       \tag{1}
$$
这里 $N$ 是充分大的固定整数，$\xi_N$ 取第二份波 (4)，$P$ 为该式的实向量多项式。没有先假设 $Y$ 与 $X$ 相对局域。

记 $\beta=\alpha+2N$，$h=T^{-1}P$，$z(p)$ 为未来管 $\Im p\in V_+$ 上 $\sqrt{p^2}$ 的上半平面支的边值。对动量传递定义
$$
    d(p)=z(p)^\beta h(\log z(p)),\qquad
                       \widehat F(p)=\widehat{\mathbf Z}(p)d(p).
                                                                       \tag{2}
$$
$z(p)$ 在正负类时处为 $\pm\sqrt{p^2}$，在类空处为 $i\sqrt{-p^2}$。由[第二份波 (7)](second.md#整锥实性排除同阶普通多项式)，$d(-p)=\overline{d(p)}$。特别类空时系数实。取 $N$ 大使乘子有固定充分多阶连续导数，这些导数在锥边趋零。在每个闭实片可直接微分 $z^\beta(\log z)^j$，一阶最多付 $|z|^{-2}$ 乘动量多项式，故任一指定有限阶均可如此实现。管内全纯函数有多项式上盖。

说明 (2) 的域与支撑。每个分量乘进测试的 Fourier 变换，得到的逆变换光滑，任意阶时空导数有同一固定幂次的空间时间衰减，所用光滑阶数由 $N$ 预先支付。按磁能量 (2) 可取例如二十次衰减，足以在时间上积分空间四次权并容许紧截断。把时间平移微分移到测试，任何正整数 $k$ 有
$$
       \|(1+D)^k F(f)\psi\|\le C_k(f)\|(1+D)^{k+1}\psi\|,
$$
$D$ 为能量，$C_k$ 可取 Schwartz 半范数，$\psi\in\mathcal D_\infty$。对 $Y$ 只需固定 $V_{\pi/(2a)}$ 的能量换元。故可连续定义场及其有限乘积，并有实测试上的对称性。实动量光锥外的光滑乘法不加限制。在紧支测试 $f$ 下，每个逆变换的支撑在 $\operatorname{supp}f+\overline V_+$，按 02 因果乘子证明将轮廓沿未来虚向平移即可，亦可先只对 $d$ 本身作闭锥支撑证明再与 $f$ 卷积。

从而若 $f$ 紧含于某个平移未来锥，$F(f)$ 在能量光滑域上与该锥交换代数内时间光滑的有界元交换。对紧支的共用测试由 $X,Y$ 的锥定位成立，对非紧支取保持定位的光滑截断，按上段的能量界传极限。由 (2) 的正类时值及[第二份波 (1)–(3)](second.md)，有 $F(f)\Omega=\xi_N(f)$。

## 由实空间的局域性移动交换代数

取实 $f$ 紧支于菱形 $O$，选平移未来锥 $K$ 严格含 $\bar O$。由 $\xi_N(f)$ 属 $O$ 的实空间，可取有界自伴 $A_l\in\mathcal M(O)$ 使 $A_l\Omega\to F(f)\Omega$。这里不控制 $A_l$ 的算子范数。对时间光滑有界 $B\in\mathcal M(K)'$ 和 $L\in\mathcal M(O)'$ 有
$$
 \langle F(f)B\Omega,L\Omega\rangle
   =\lim_l\langle A_l B\Omega,L\Omega\rangle
   =\lim_l\langle B\Omega,A_l L\Omega\rangle
   =\langle B\Omega,L F(f)\Omega\rangle .                            \tag{3}
$$
第一步只用锥交换和 $A_l B\Omega=B A_l\Omega$。$B\Omega$ 在任一所需能量图稠密。可先取更早的锥 $K'$，用 $\mathcal M(K')'\Omega$ 的普通稠密性再作窄时间卷积，保留在 $\mathcal M(K)'$，最后缩窄卷积。由对称性和能量界，在 $L\Omega\in\mathcal D_\infty$ 时即得 $F(f)L\Omega=L F(f)\Omega$。

进一步 $F(f)$ 在 $\mathcal D_\infty$ 上与所有时间光滑的外部局域有界元 $L$ 交换。可对 $L B_0$ 使用上式，$B_0$ 在一枚与 $\bar O$ 保持类空间隔的开菱形内取时间光滑有界元。$B_0\Omega$ 的图稠密性同样来自较小菱形的真空循环性及时间卷积。时间光滑元在各能量图连续，故交换延至全域。要在 (1) 用磁场测试，先把实磁场作有界自伴截断再取支撑保有间隔的窄时间卷积。在两端的能量光滑向量上作弱配对，有界截断去掉时由单磁能量界控制，微卷积去掉时由强连续性得结论。分割小测试得 (1) 的相对局域性。

反演后的场 $\mathscr C F(-x)\mathscr C$ 同样与菱形外部的时间光滑有界元交换。由于 $P$ 实且 $\mathscr C$ 在 $\mathcal H_{\mathcal R}$ 作系数共轭，它与 $F(x)$ 有同一真空波。再用外部光滑有界元作用真空的图稠密性即得 (1) 的反演式。这一论证未将一般实空间向量直接换成作用于整条能量核的点场。

## 传递动量上的反演矩阵

在类空、正类时、负类时三个开集分别有
$$
        \mathscr C\widehat{\mathbf Z}(p)\mathscr C
                =\widehat{\mathbf Z}(p)
           \begin{cases}
               I,&p^2<0,\\
               T^{-1}\bar T,&p\in V_+,\\
               \overline{T^{-1}\bar T},&p\in V_- .
           \end{cases}                                             \tag{4}
$$
确实 $X,F$ 两个传递都被 $\mathscr C$ 固定。在 (2) 中 $d_2$ 于这三个开集都不为零，因为 $h_2=P_2/v_2$ 是非零常数，故可在每个紧片上反解。类空系数实。在正类时，由
$$
   (e,d)=T^{-1}(e,m^\beta P(\log m))
$$
及右端第二因子实可逆，得到 (4)。负类时由共轭给出。没有在零锥上作除法。

令
$$
       U_s=V_s\mathscr C V_s^*\mathscr C,\qquad
                    R_s=e^{isB}e^{is\bar B}.
$$
$U_s$ 保真空并与 Poincaré 正连通分支对易，保能量光滑域。它在 $\mathcal H_{\mathcal R}$ 上就是常矩阵 $R_s$。由[第二份波 (3)](second.md)，$V_s$ 对两场换单位后的作用为实矩阵 $T^{-1}e^{isB}T$，它将第一列变为 $\cos(as),\sin(as)$，第二列按群律得到。由 (4)，
$$
         U_s\widehat{\mathbf Z}(p) U_s^*
                =\widehat{\mathbf Z}(p)
           \begin{cases}
              I,&p^2<0,\\
              T^{-1}R_s T,&p\in V_+,\\
              \overline{T^{-1}R_s T},&p\in V_- .
           \end{cases}                                             \tag{5}
$$
全时空缩放和测试 Jacobian 在两次相反的变换中抵消。这里既没有要求每个 $U_s$ 是内对称，也没有假定 $s\mapsto U_s$ 是群。
