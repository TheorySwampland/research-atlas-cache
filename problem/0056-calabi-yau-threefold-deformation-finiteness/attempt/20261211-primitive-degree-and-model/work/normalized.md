# 归一化小面积曲线的条数和局部长度

本次推导，atlas-56。设 $X$ 属于[题定几何](../../../problem.md)，$\rho(X)=1$，$H$ 是模挠的 ample 正生成元，$d=H^3$，$N=d^{1/3}$，$h=H/N$。一维闭子概形 $D$ 的 $H$ 次数写作 $q_D=H[D]$，使用带重数的一维循环。

## 定理

存在绝对常数 $\delta>0$ 和 $B<\infty$，使下列断言成立。

1. $X$ 中满足 $hC\le\delta$ 的整曲线 $C$ 只有有限多条，条数至多 $B$。
2. 对满足 $q_E\le\delta N$ 且按包含关系极小的非空纯曲线 $\chi(\mathcal O_E)=0$，在 Hilbert 概形中记其局部环为 $A_E$。则
$$
 \boxed{\quad \sum_E\operatorname{length} A_E\le B.\quad}        \tag{1}
$$
这里极小指不含更小的非空纯子曲线有相同的零 Euler 特征。容许非约化或可约的 $E$。特别包括每条低次光滑椭圆曲线。按[最后一节](#光滑有理曲线的局部长度)，求和中还可加入每条低次光滑有理曲线。此处局部环是经典 Hilbert 概形的局部环，没有用虚拟类或局部曲线不变量代替长度。

由 [tree.md 的基概形识别](tree.md#一般原始成员与基概形长度)，当 $d$ 充分大时，完整系 $|H|$ 的基概形长度至多 $B$，并且
$$
 0\le d-\deg\overline{\varphi_{|H|}(X)}\le B.                  \tag{2}
$$
这些估计没有给出 $d$ 的上界。

## 一个固定的行列式系统

先取充分小的绝对常数 $\eta>0$。由[结式的秩一 Chern 数界](resultant.md#秩一及更一般的应用)与[低面积的总数估计及有限性](mass.md#秩一的限径应用)，次数 $\le\eta N$ 的整曲线在每个 $X$ 上只有有限多条。其中有理曲线和法丛不半稳定的光滑椭圆曲线，条数已有绝对上界。这里使用后一文计数证明中的 $c_2(X)H=O(N)$，此项由前一文供应，无需直径假设。也可由[一维支撑属界](support.md#定理-1)排除算术属大于一的成员，再由 [tree.md](tree.md) 对极小零特征曲线的有限性处理光滑椭圆曲线。

在上述有限条整曲线之外的所有点 $x$ 有
$$
 \varepsilon(H;x)\ge \eta N/2 .                              \tag{3}
$$
具体地，对过 $x$ 的整曲线 $D$ 记 $a=\operatorname{mult}_x D$。次数 $q_D>\eta N$，$a=1$ 时结论直接成立。由[点的重数估计](curve.md#点的重数)，若 $a\ge2$ 则 $p_a(D)\ge a^{3/2}/4$。算术属不超过一时，$\delta_x(D)\ge a-1$ 使 $a\le2$。若算术属至少二且 $q_D\le d$，支撑属界给 $a\le(8K)^{2/3}q_D/N$，其中 $K=2\sqrt{13}$。若 $q_D>d$，取两个在 $x$ 至少消失 $\lceil N/4\rceil$ 阶的独立 $H$ 截面。其存在性由 $h^0(H)\ge d/6$ 和次数小于 $\lceil N/4\rceil$ 的单项式计数得到。由于每个原始除子整，公共交次数为 $d$，所以至少一个不含 $D$，从而 $q_D\ge aN/4$。这些估计给出 (3)。这里只需对充分大的 $N$ 论证，最终把 $\delta$ 再缩小即可使所有较小 $N$ 上待计数的集合为空。

取 $J=\lfloor\eta N/8\rfloor$，$R=\binom{J+3}{3}$。记 $\rho_0=\eta^3/(6\cdot16^3)$，当 $N$ 充分大，
$$
 R\ge \rho_0 d .
$$
取 $R$ 个 $H$ 截面在一个变动点的 $J$ 阶 jet 评价行列式。由 $K_X\simeq\mathcal O_X$ 和 jet 过滤，这些都是 $\det J^J(H)\simeq \mathcal O_X(RH)$ 的截面。由 (3)，在上述有限条整曲线之外有 $J+3<\varepsilon(H;x)$，吹起 $x$ 使用 Kodaira 消没即得 $J$ 阶 jet 评价满射。故这个行列式系统无固定除子。取其线性张成中两个一般截面，零除子 $P_1,P_2$ 无公共分量，且
$$
 H P_1P_2=dR^2.                                               \tag{4}
$$

## 同一行列式在不同曲线上的估阶

设 $D$ 是局部完全交纯曲线，满足对所有 $k\ge1$ 有
$$
 h^0(\mathcal O_X(H)\otimes\mathcal O_X/I_D^k)
       \le q_D\binom{k+1}{2}.                                \tag{5}
$$
取 $\delta_0=\eta/65536$。若 $q_D\le\delta_0N$，则每个行列式都属于
$$
 I_D^{a_D}\otimes\mathcal O_X(RH),\qquad
 a_D\ \ge\ \frac{R}{16}\sqrt{\frac R{q_D}} .                  \tag{6}
$$

事实上，令 $k=\lfloor\sqrt{R/q_D}/2\rfloor$。由 $R\ge J^3/6$、$J\ge\eta N/16$ 得 $R/q_D\ge (\eta/(96\delta_0))J^2$，于是 $k\ge2J$、$k\ge\sqrt{R/q_D}/4$。右边的 (5) 至多 $R/4$。任何非零行列式对应的 $R$ 维空间内都可更换基，使至少 $R/2$ 个截面属于 $I_D^k(H)$。局部对这样的列求至多 $J$ 阶偏导，所有项仍属于 $I_D^{k-J}$。因此行列式的理想阶至少为 $Rk/4$。这个论证对每个 $D$ 可以各自换基，未要求某一组截面同时在许多曲线上高阶消失。理想包含关系传到全部线性组合，特别传到同一对 $P_1,P_2$。

对光滑椭圆曲线 $E$，若法丛半稳定，则 (5) 对 $D=E$ 成立。其余法丛由两条零次线丛过滤，对称幂仍有零次线商过滤。沿理想幂的各层用椭圆曲线 Riemann–Roch 得 (5)，见[法向计算](elliptic-jet.md#增厚与交长)。在 $E$ 泛点的二维正则局部环中，两行列式都属于极大理想的 $a_E$ 次幂，商长度至少 $\binom{a_E+1}2$。所以每条 $q_E\le\delta_0 N$ 的此类曲线对 (4) 的贡献至少
$$
 q_E a_E^2/2\ge R^3/512 .
$$
由 (4) 总数至多 $512/\rho_0$。加上已有界的其余整曲线，得定理第一条。

[tree.md](tree.md) 已证明，缩小 $\delta_0$ 后，满足第二条的不同极小曲线两两不交，且 $A_E$ 是 Artin 环，$\omega_E\simeq\mathcal O_E$，$E$ 是局部完全交，每个非零法向截面处处不消失。于是极小曲线的条数也有绝对上界，每条至少有一条已计入的整分支，且分支不能重用。以下处理长度。

## Hilbert 局部环的平面截断

反设不存在更小的绝对 $\delta$ 使这些长度有统一上界。就有一列 $(X,H,E)$，满足 $q_E/N\to0$、$\operatorname{length} A_E\to\infty$。下文必要时以下标 $i$ 区分序列。嵌入维数是 $h^0(E,N_{E/X})\le2$，因为在任一闭点的取值为单射。取子列使此维数恒为一或二。写
$$
 A_i=\mathbf C[[u,v]]/\mathfrak a_i .
$$
嵌入维数一时使用 $\mathfrak a_i=(v,u^{\operatorname{length}A_i})$；维数二时取极小表示。

存在固定整数 $b\ge1$，使对任一指定的正整数 $M$，可取序列中任意靠后的一个指标 $i$，并在线性换元后选一个形式幂级数 $F_i(u,v)$，其 $F_i(0,v)$ 的阶数恰为 $b$，且
$$
 \mathfrak a_i\subset(F_i,u^{2^M}).                           \tag{7}
$$
这里 $F_i$ 对同一指标的所有 $k=2,4,\ldots,2^M$ 都相同。

给出取截断的细节。嵌入维数一时取 $F_i=v$。在二维情形取非主超滤子，沿它作域超积 $K_0=\prod\mathbf C/\mathcal U$。每个固定的截断阶 $n$ 仅用有限维向量空间，在 $K_0[u,v]/(u,v)^n$ 中得到相应理想 $\mathfrak a^{(n)}$。这些理想逐级满射，逆极限给出 $K_0[[u,v]]$ 中理想 $\mathfrak a$。原商长度趋于无穷，所以每个固定 $n$ 的截断商维数至少 $n$。这是因为局部 Artin 环的极大理想过滤在首次相等后即终止。故 $\mathfrak a$ 不为极大理想的准素理想。在二维正则局部环中可取包含它的一条形式曲线的方程 $F$，即取包含它的高度一素理想；若 $\mathfrak a=0$ 可随取一条直线。线性换元使 $F(0,v)$ 有有限阶 $b$。

对固定 $L=2^M$，$(F,u^L)$ 的商长度为 $b L$，可按 $u$ 的幂过滤或用 Weierstrass 除法得到。于是它含 $(u,v)^{bL}$。取 $n>bL$，仅需保留线性换元与 $F$ 的 $n$ 阶以下系数。截断理想包含是有限个矩阵的秩条件，故对超滤子中的一组指标成立，同时保持 $F_i(0,v)$ 的阶为 $b$。对应 $(F_i,u^L)$ 也含 $(u,v)^{bL}$，故截断包含就是 (7)。这可在任意靠后的指标取得。下面将先固定足够大的 $M$，再取这样的 $i$ 使 $b2^M q_E\le\delta_0 N$。不要求原域上的所有阶截断同时选到一个形式曲线。

## 局部完全交增厚

固定该指标，暂略下标 $i$。将通用族限制到 $\operatorname{Spec} A_E$，记为 $\mathscr E$。它到 $X$ 的投影是闭浸入。事实上在每个闭点，投影的相对切空间是 $H^0(E,N_{E/X})$ 中在该点取值为零的截面组成的空间，故为零。此描述来自沿 Hilbert 切向量对局部方程求导并固定 $X$ 坐标，对非约化的中央纤维同样适用。投影真且拟有限，每个非空闭纤维均为单个约化点。于是投影有限，再由 Nakayama 得到闭浸入。

在 $\mathscr E$ 上作基变换至 $A_k=\mathbf C[[u,v]]/(F_i,u^k)$，其中 $k=2,4,\ldots,2^M$。记得到的闭子概形为 $D_k\subset X$。它在 $A_k$ 上平坦，中央纤维是 $E$，故 $q_{D_k}=bkq_E$。下文以同一组局部参数同时描述这些曲线。

在嵌入维数二时，沿 $E$ 局部将 $u,v$ 从 $\mathscr E$ 提升到 $X$。它们生成 $I_E$。的确，$I_E/I_E^2$ 到 $(\mathfrak m_{A_E}/\mathfrak m_{A_E}^2)\otimes\mathcal O_E$ 的自然映射满射，因为 $I_E\mathcal O_{\mathscr E}=\mathfrak m_{A_E}\mathcal O_{\mathscr E}$ 且族平坦。两者局部自由秩均为二，故是同构，再用 Nakayama。嵌入维数一时，提升 $u$ 后另取一元 $v$ 补成 $I_E$ 的局部生成元。其在 $\mathscr E$ 上的像是 $u$ 的倍数，减去该倍数的局部提升乘 $u$，保持生成性并使 $v$ 在 $\mathscr E$ 上恒零。此时 (7) 使用 $F_i=v$。

在每个这样的邻域的完备局部环中
$$
 I_{D_k}=(F_i(u,v),u^k).                                     \tag{8}
$$
右侧包含于左侧，且两方程生成集的根为 $I_E$ 的根，故右侧给局部完全交。它在每条一维分支上的泛长度为 $bk$ 乘 $E$ 的相应泛长度。这可由正则序列 $u,v$ 直接看出。先模去 $u$ 后，$F_i(0,v)$ 只差一个单位等于 $v^b$，再把 $u$ 换为 $u^k$。左侧的泛长度相同，来自平坦性。由于右侧商纯一维，余下的零维核为零。也可以先把 $F_i$ 截断成多项式，利用它与 $u^k$ 生成的理想包含 $(u,v)^{bk}$，在未完备局部环中作相同计算。

记余法丛为 $P_k=I_{D_k}/I_{D_k}^2$。在 $E$ 上 $P_k|_E$ 有平凡线丛组成的二步过滤。一方面，$u^k$ 给 $I_{D_k}/I_E I_{D_k}$ 的处处非零截面。两种 $u$ 的局部提升之差属于 $I_{D_k}$，且 $k\ge2$，故给出的类相同，非零性来自 (8) 的极小生成性。另一方面，$\det P_k|_E$ 平凡。由局部完全交伴随，$\det P_k=\omega_{D_k}^{-1}$。平坦族 $D_k\to\operatorname{Spec} A_k$ 的唯一几何纤维 $E$ 是 Gorenstein，故该态射为 Gorenstein，且相对对偶化线丛限制为 $\omega_E$，见 [Stacks Project, Lemma 109.19.3](https://stacks.math.columbia.edu/tag/0E6R)。底 $A_k$ 是零维完全交，故对偶化线丛平凡，推出 $\omega_{D_k}|_E\simeq\omega_E\simeq\mathcal O_E$。

再说明 $H^1(E,\mathcal O_E(H))=0$。对偶后要排除非零同态 $\mathcal O_E(H)\to\omega_E$。若存在，用像的零化子定义非空纯曲线 $T\subset E$，由有限态射对偶得单射 $\mathcal O_T(H)\to\omega_T$。在泛点上两边长度相等，所以余核有限长，给出 $-\chi_T\ge\chi_T+q_T$，违反[属界](support.md#定理-1)所给的 $\chi_T\ge0$。于是 $h^0(E,\mathcal O_E(H))=q_E$。

对 $D_k$ 上的 $\operatorname{Sym}^j P_k$，先沿 $A_k$ 的组成列过滤，再在 $E$ 上用上述平凡线丛过滤。共得到 $bk(j+1)$ 个 $\mathcal O_E$ 商因子。扭转 $H$ 后相加，对 $I_{D_k}$ 的幂使用局部完全交的对称代数公式，就得 (5)。故可对所有 $D_k$ 同时用 (6)。

## 各阶消失条件的合并

取 $E$ 的一条整分支 $C$，令 $\mu_C$ 为 $E$ 在 $C$ 泛点的长度。记 $K_C=\mathbf C(C)$，在 $X$ 沿 $C$ 泛点的二维完备正则局部环 $B_C$ 中选取系数域 $K_C$。由 (8) 的参数描述，有局部同态
$$
 K_C[[s,t]]\longrightarrow B_C,\qquad s\mapsto F_i(u,v),\quad t\mapsto u.
$$
它有限自由，秩 $b\mu_C$。事实上 $(s,t)$ 的像是参数理想，商长度为 $b\mu_C$。通过逐阶展开，商的一组基生成完备环作为左侧幂级数环的模；再由正则序列性质和 Auslander–Buchsbaum 即得自由性。

令
$$
 L=\frac R{16}\sqrt{\frac R{b q_E}} .
$$
按 (6)，两行列式的局部方程都属于下列单项式理想延拓到 $B_C$ 所得的理想
$$
 \mathfrak j=\bigcap_{k=2,4,\ldots,2^M}
                  (s,t^k)^{\lceil L/\sqrt k\rceil}.
$$
这里有限交的延拓使用上面的平坦性。对于每个 $k$，满足
$$
 0\le a<\frac{L}{4\sqrt k},\qquad
 \frac{L\sqrt k}{4}\le c<\frac{L\sqrt k}{3}
$$
的单项式 $s^a t^c$ 不属于 $\mathfrak j$，因为 $a+c/k<L/\sqrt k$。不同 $k$ 的这些矩形两两不交，因 $\sqrt2/4>1/3$。固定 $M$ 后可取 $i$ 充分靠后，使每个矩形中至少有 $L^2/96$ 个整点，因为 $L\to\infty$。故两行列式在 $C$ 泛点相交的长度至少为 $b\mu_C M L^2/96$。将各分支乘 $HC$ 再相加，(4) 给
$$
 dR^2\ \ge\ \frac{b q_E M L^2}{96}
       =\frac{M R^3}{96\cdot 16^2} .
$$
这与 $R\ge\rho_0 d$ 及可预先取 $M>96\cdot16^2/\rho_0$ 矛盾。由此对某个绝对 $\delta>0$，$q_E\le\delta N$ 时的长度一致有界。结合条数界，(1) 成立。

## 范围

以上只用 [resultant.md](resultant.md) 的秩一第二 Chern 数界、[mass.md](mass.md) 的计数、[support.md](support.md) 的算术属界和 [tree.md](tree.md) 的极小曲线结构。长度证明没有假定 Hilbert 局部环由一元生成，也没有将全部长度归结为一条光滑参数弧的长度。常数没有优化，第二条使用截断紧性，未提取显式数值。结论允许低次曲线集合为空，故还不能据此得到原始立方的一致上界。

## 光滑有理曲线的局部长度

还可以在 (1) 的求和中加入全部满足 $q_C\le\delta N$ 的光滑有理曲线 $C$，必要时再缩小 $\delta$、放大 $B$。结合算术属界，这就控制了所有低次整曲线在各自 Hilbert 概形上的局部环长度。下面的证明不要求 Artin 族投影到 $X$ 仍为闭浸入，允许法向截面有零点。

写 $c=c_2(X)H\le C_0N$。由条数界和低次整曲线的有限性，$[C]$ 在 Hilbert 概形上孤立，因为光滑连通是开条件。记 Artin 局部环为 $A$。法丛在 $C\simeq\mathbf P^1$ 上分裂为
$$
 N_{C/X}=\mathcal O(a)\oplus\mathcal O(-2-a),\qquad a\ge-1 .
$$
取 $I_C\to N_{C/X}^\vee\to \mathcal O_C(-a)$ 的核作为二重曲线的理想。它的 Euler 特征为 $2-a$，次数为 $2q_C$。对充分小的 $\delta$，[一维支撑定理](support.md#定理-1)使这个数非负。于是 $a\le2$，特别地 $s=\dim\mathfrak m_A/\mathfrak m_A^2=h^0(N_{C/X})\le3$。

### 泛长度计数

对任一非零商环 $A'$，将通用族限制为 $\mathscr C\subset X\times\operatorname{Spec} A'$。它在 Artin 底上光滑，投影 $f:\mathscr C\to X$ 有限。记概形像为 $D$，沿 $C$ 的泛长度为 $w$。$\mathcal O_D$ 是 $f_*\mathcal O_{\mathscr C}$ 的子层，因后者由 $\mathcal O_C$ 过滤，$D$ 纯一维，且 $q_D=w q_C$。

记 $\omega_{A'}=\operatorname{Hom}_{\mathbf C}(A',\mathbf C)$。沿纤维的切映射 $T_{\mathscr C/A'}\to f^*T_X$ 为子丛嵌入，可在闭纤维上验证。张量以 $\omega_{\mathscr C}=\omega_{\mathscr C/A'}\otimes_{A'}\omega_{A'}$，再用有限态射对偶与 $\mathcal O_D\hookrightarrow f_*\mathcal O_{\mathscr C}$ 给出的对偶映射，得到
$$
 f_*(\mathcal O_{\mathscr C}\otimes_{A'}\omega_{A'})
 \longrightarrow f_*\omega_{\mathscr C}\otimes T_X
 \longrightarrow \omega_D\otimes T_X .
$$
记像为 $G$。在 $C$ 泛点，取一个局部协向量，其在 $C$ 切向非零。复合该协向量后，第一箭头给到 $f_*\omega_{\mathscr C}$ 的同构，因为在切线上的取值为单位。第二箭头在泛点给到 $\omega_D$ 的满射，因为二维正则局部环上的有限长模对偶正合。因此
$$
 [G]=r[C],\qquad w\le r\le3w,\qquad \chi(G)\ge r .
$$
最后一项使用 $G$ 是左侧层的商。该层由 $\omega_{A'}$ 的组成列与平坦性给出 $\mathcal O_C$ 过滤，诱导在 $G$ 上的各商因子均为 $\mathcal O_C$ 的商，泛秩一者等于 $\mathcal O_C$，其余长度非负。

在[支撑消没及公式 (4)–(5)](support.md#用相同的理想控制全部导数)中取系数丛 $T_X\oplus\Omega_X^1$，$b=2c$，三次 Chern 特征为零。对 $G\hookrightarrow\omega_D\otimes(T_X\oplus\Omega_X^1)$ 用相同的展布和 Frobenius 平坦拉回，得到
$$
 w-3t wq_C\le\chi(G)-t r q_C\le2tc
 \qquad\left(t>K\max\left\{\sqrt{(2c+wq_C)/d},(2c+wq_C)/d\right\}\right).
$$
在右侧取下确界可得
$$
 w\le K(2c+3wq_C)\max\left\{\sqrt{(2c+wq_C)/d},(2c+wq_C)/d\right\}.        \tag{9}
$$

取整数 $W>K\max\{(2C_0+3)^{3/2},(2C_0+3)^2\}$，且 $W>1$，再限制 $\delta\le1/W$。当 $w=W$，有 $2c+3wq_C\le (2C_0+3)N$，故 (9) 不成立。由长度一的核逐次取 $A$ 的商至剩余域，泛长度每步下降至多一，因为平坦性给相邻两族的结构层之核为 $\mathcal O_C$，概形像的结构层之核嵌入其中。最终泛长度为一，故整个 $A$ 对应的泛长度 $w_A<W$。

### 从泛长度到参数长度

取 $C$ 上的有理坐标 $z$，在 $X$ 上一般点附近提升，再取两个生成 $I_C$ 的函数 $u,v$。可缩小至 $C$ 的一个非空开集，其中 $z$ 给到仿射直线开集的同构。通用族在该处经 $z$ 与参数投影同构于这一开集与 $\operatorname{Spec} A$ 的乘积。事实上其映射在闭纤维为同构，且为光滑相对曲线之间的 étale 映射，沿幂零厚化仍为同构。因此 $u,v$ 拉回后是 $A$ 系数的正则函数 $u(z),v(z)$，取值于 $\mathfrak m_A$。

在泛点处，$u,v$ 在 $\mathcal O_{D,\eta_C}$ 的像的 $w_A$ 次幂为零，故 $u(z)^{w_A}=v(z)^{w_A}=0$。因 $\mathcal O_{\mathscr C}$ 在此是自由的底开集模，等式在整个该开集上成立。把这些函数在各复点取值，其在 $\mathfrak m_A/\mathfrak m_A^2$ 的像张成该空间。否则存在非零 Hilbert 切向量，使这两个法向坐标的一阶变化在稠密开集上全为零，对应的法向截面必为零，矛盾。于是可选 $s$ 个取值生成 $\mathfrak m_A$，各自 $w_A$ 次幂为零，故
$$
 \operatorname{length} A\le w_A^s\le W^3 .
$$
这证明所述加强。它与 (1) 一起还给出所有归一化低次整曲线的 Hilbert 长度总和的绝对上界，不给出任意次数或所有虚拟曲线计数的界。
