# 纯有限原子中最高计数项的张量上界

本端 ising-c4-07，Lacia。采用[有限原子扇区](../chart/inverse.md#一份有隙的辅助平移表示)、[互斥端点张量积](../chart/factor.md#结论)与[计数系数 (1)](degree.md)的单纤维候选输入。只在纯有限原子标准楔 $\mathcal N_{\rm fin}$ 及其对楔工作。令 $P_n$ 是总原子数恰 $n$ 的投影，$\mathcal H_n=P_n\mathcal H_{\rm fin}$。$P_0$ 只有真空。以下内积右槽线性。

## 结论

对任意非负整数 $n,m$，有唯一有界线性算子
$$
 \boxed{\begin{aligned}
       C_{nm}&:\mathcal H_n\otimes\mathcal H_m
                        \longrightarrow\mathcal H_{n+m},\\
       C_{nm}(P_n A\Omega\otimes P_m B\Omega)
           &=P_{n+m} F_{nm}(A,B),\qquad
                    \|C_{nm}\|\le\sqrt{\binom{n+m}n}.
 \end{aligned}}                                                      \tag{1}
$$
其中 $A\in\mathcal N_{\rm fin},B\in\mathcal N_{\rm fin}'$，$F_{nm}$ 是[计数稿](degree.md)的系数。对原子位置各限在两个互不相交 Borel 块的输入，$C_{nm}$ 就是互斥端点的等距映射。它交织原子计数、光向份额，以及[逆向平移](../chart/inverse.md)的相加，皆按每个 Borel 块的谱算子读。

这不是满射断言。若某一 $\mathcal H_n$ 非零，则所有 $\mathcal H_{kn}$，$k\ge1$，均非零。并且可将 $\mathcal H_n$ 的非零份额平移到互不相交的有界块后，反复作等距乘积。

## 各分割上的等距映射

设 $D$ 为 Borel 集，$E_D$ 为**全部**原子位于 $D$ 的投影，包含真空。令 $L_D=\sum_{y\in D}l_y$。由于在此空间 $L_D+L_{D^c}=b$，有 $E_D=\mathbf1_{\{L_{D^c}=0\}}$。两端的固定子代数分别以 $E_D,E_{D^c}$ 给真空投影，且
$$
        V_D:E_D\mathcal H_{\rm fin}\otimes E_{D^c}\mathcal H_{\rm fin}
                              \longrightarrow\mathcal H_{\rm fin}
$$
为[端点稿 (1)](../chart/factor.md#结论)的等距映射。所用 $b$ 的平移弱趋真空投影性质在该约化空间仍成立。若 $D_1\subset D$，$D_2\subset D^c$，则 $V_D$ 在 $E_{D_1}\otimes E_{D_2}$ 上不依赖中间块 $D$ 的选取。确实用稠密的有界代表，分别在两个较小支撑上取，公式都是 $A\Omega\otimes B\Omega\mapsto AB\Omega$。

$V_D$ 把两份原子测度交织为逐块相加。对任意块 $H$ 用端点稿的 $L_{H\cap D}+L_{H\cap D^c}$，每份由相应端点的生成元支配。在有理区间上同时使用，再由谱演算得到整份原子测度相加。特别两份位置不交，无合并，因而各块的原子个数、每个 $l_y$ 的函数逐点求和也相加。对逆份额使用非负 Borel 函数及其酉演算，不要求它由 $L_D$ 支配。对空支撑只留下真空作乘法单位。

取有限 Borel 分割 $\mathcal P$，$S\subset\mathcal P$，以 $D_S$ 表相应各格的并。用 $Q_S$ 表每个 $S$ 中的格恰有一枚原子且其余格为空的投影。定义
$$
       C^\mathcal P_{nm}
           =\sum_{\substack{|S|=n,\;|T|=m\\ S\cap T=\varnothing}}
                        V_{D_S}(Q_S\otimes Q_T) .
$$
每项的像在 $Q_{S\cup T}$ 上。对每个指定的 $S\cup T$ 最多有 $\binom{n+m}n$ 项，各项的初始空间在所有配对间正交。按输出集合分组用 Cauchy 得
$\|C^\mathcal P_{nm}\|\le\sqrt{\binom{n+m}n}$。

递增细化时，新算子在原有初始空间和上同旧算子一致，因较细的分块不会改变上述等距映射。沿分开全部位置的分割列，初始空间和的投影强趋 $\mathbf1_{\mathcal H_n\otimes\mathcal H_m}$。确实每个固定位置的原子谱投影为零，由[占格稿](../chart/occupancy.md)中的质心坐标及平移协变性。因此任一简单张量的两个独立有限构形几乎必然无公共点。先在这类输入上用有界收敛，再用稠密性即可。由此定义 $C_{nm}=\mathrm{s}\!-\lim C^\mathcal P_{nm}$。上述上盖和交织均传至极限。对任意指定的分离块，若有格同时碰到两块，仍可在 $Q_S\otimes Q_T$ 上另限两份输入的支撑，用 $E_{D_S\cap D}\otimes E_{D_T\cap D^c}$ 的一致性可知每项与 $V_D$ 相符。这也证明了分离块上的等距性。

## 最高项的识别

仍按[计数系数稿](degree.md#奇格展开)的 $A_S,B_T,K_\mathcal P$ 和 $\Phi_s^\mathcal P$ 工作。将每格独立地涂成红色或蓝色，各半概率，以 $D$ 表红色格的并。用 $R_D$ 表蓝格全为偶数的投影，$R_D'$ 表红格全为偶数的投影。它们在各自一端由相应格的奇偶自同构平均实施。相比之下 $E_D$ 要求蓝格全空，由固定代数的条件期望实施，$E_{D^c}$ 同理。

先在楔、对楔分别施以 $R_D,R_D'$ 的映射，再施以 $\Phi_s^\mathcal P,\Phi_t^{\prime\mathcal P}$，两算子相乘取真空向量，最后对染色平均。所得多项式中 $s^n t^m$ 的系数是
$$
       2^{-(n+m)}\,
            \mathbf1_{\{K_\mathcal P=n+m\}} F^\mathcal P_{nm}(A,B).
                                                                    \tag{2}
$$
确实第一端只能选出 $S$ 全红，第二端只能选出 $T$ 全蓝，故须不交；反过来不交时出现的概率正是上述因子。不交又等价于奇格数达到 $n+m$。

将第一步的两份偶格平均改为空格期望 $E_D,E_{D^c}$。对固定输入 $A,B$，在实方形上的真空乘积差范数至多
$$
         \|B\|\|(R_D-E_D)A\Omega\|
            +\|A\|\|(R_D'-E_{D^c})B\Omega\|.
$$
每个投影差仅在某格含至少两枚原子时非零，故随细化一致于染色趋零。两份多项式都满足[计数稿的单变量上盖](degree.md#共同全纯与系数的稳定性)，因为条件期望和各个奇偶平均在实参数均收缩，且两端对易。故每个固定系数差范数也趋零。这里不能靠对每个格集分别估计再求和，格集数会随细化发散。

在空格期望版本，对每个染色的两个算子均已落在互斥固定代数。故其系数恰为
$$
             V_D\left(
          E_D\mathbf1_{\{K_\mathcal P=n\}}A\Omega\ \otimes\
          E_{D^c}\mathbf1_{\{K_\mathcal P=m\}}B\Omega\right).
$$
在两端分别将奇格数恰 $n,m$ 的投影改为 $\sum_{|S|=n}Q_S,\sum_{|T|=m}Q_T$，误差由同格重复的投影控制，仍一致于染色趋零，因 $V_D$ 等距。现在逐项取染色平均，利用前节的一致性，得到
$$
             2^{-(n+m)} C^\mathcal P_{nm}
                           (P_n A\Omega\otimes P_m B\Omega).
$$
与 (2) 比较取极限，公共因子消去，证 (1)。唯一性由两端循环性。最后，若有非零 $n$ 层，取所有位置落在一有界段上的非零投影，按外部横向平移将该段送到互离区间，反复用分离等距映射即可得到任意倍数的层。

## 结合律及模共轭

令 $J_0$ 为纯有限原子标准楔的模共轭。读数 $L_D$ 与推进有一次权且向内，故由楔模反射关系 $J_0 L_D J_0=L_D$，各原子位置集合及计数投影亦然。有
$$
 \boxed{\begin{aligned}
   C_{n+m,k}(C_{nm}\otimes1)
          &=C_{n,m+k}(1\otimes C_{mk}),\\
   J_0 C_{nm}(\xi\otimes\zeta)
          &= C_{mn}(J_0\zeta\otimes J_0\xi).
 \end{aligned}}                                                       \tag{3}
$$
如需范数至多一的乘法，可改用 $\widehat C_{nm}=\binom{n+m}n^{-1/2} C_{nm}$，两种括号对应相同的 $\sqrt{n!m!k!/(n+m+k)!}$ 因子。

先对支在三个互斥位置块的空间，不限计数。若 $A,B$ 同在楔内，分别固定于两块的互补平移，则 $V_D(A\Omega\otimes B\Omega)=AB\Omega$。确实以对楔中相应块上的固定算子真空向量逼近 $B\Omega$，以 $V_D$ 的等距性和 $A$ 的有界性过极限。$AB$ 仍固定于两块并集之外的所有平移。于是三块中两种乘法次序都给 $ABC\Omega$。由固定代数的循环性和等距性，三重等式在三块支持的张量积上成立。再按各块计数限制，得 (3) 第一式在分离块上的情形。任意三份有限计数输入在张量上几乎处处没有共同位置，可沿同一分割列将三组各自限制到互离的格集合，极限由 (1) 的有界性给出。对模共轭式直接在互斥的第一端楔算子 $A$ 和第二端对楔算子 $B$ 上算，
$$
           J_0 AB\Omega=(J_0 B J_0)(J_0 A J_0)\Omega.
$$
右侧两算子互换时只用了两端对易。再由相同的稠密性及有限计数的分离极限即得。没有使用两枚同楔算子在位置分离时对易。

## 最低项由最高项给出

取 $n\ge m$，$j=n-m$，则对任意 $\xi\in\mathcal H_j$，
$$
 \boxed{\quad
    \langle\xi,F_{nm}(A,B)\rangle
       =\langle C_{jm}(\xi\otimes P_m B^*\Omega),P_n A\Omega\rangle .
        \quad}                                                       \tag{4}
$$
确实先取 $\xi=P_j C\Omega$，$C\in\mathcal N_{\rm fin}$。在实参数下先取 $s^n$ 系数，再移过对楔乘子，得到
$$
   \sum_l t^l\langle\xi,F_{nl}(A,B)\rangle
               =\langle\Phi'_t(B^*)P_j C\Omega,P_n A\Omega\rangle .
$$
取 $t^m$ 系数，右端第一槽为 $F_{jm}(C,B^*)$，因 $j+m=n$ 在对角计数 $n$ 上正好是最高项。由 (1) 及稠密性给 (4)，故
$$
     \|P_{n-m}F_{nm}(A,B)\|
              \le \sqrt{\binom n m}\,\|P_n A\Omega\|\,\|P_m B^*\Omega\| .
$$
另一个次序，$m\ge n$ 时对 $\xi\in\mathcal H_{m-n}$ 有
$$
        \langle\xi,F_{nm}(A,B)\rangle
               =\langle C_{n,m-n}(P_n A^*\Omega\otimes\xi),
                                                        P_m B\Omega\rangle ,
$$
先取 $t^m$ 系数、移过 $\Phi_s(A)$ 即得。注意这里的伴随是真正的算子伴随，没有将 $P_m B^*\Omega$ 直接换作 $J_0 P_m B\Omega$。当 $\min(n,m)\le1$，计数区间的全部项已由上述两端给出。
