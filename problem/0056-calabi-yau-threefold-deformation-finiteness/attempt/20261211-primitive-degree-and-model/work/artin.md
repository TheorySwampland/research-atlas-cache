# 固定归一化面积下的 Hilbert 长度

本次推导，atlas-56。已作同端独立纸面复核，未外部审定。沿用[统一条数界](energy.md)的记号和输入。

**定理。** 对任意固定实数 $A>0$，有常数 $K_A,B_A$ 使得 $k=(H^3)^{1/3}\ge K_A$ 时
$$
             \sum_{C\text{ 整},\ HC\le Ak}
                    \operatorname{length}\mathcal O_{\operatorname{Hilb}(X),[C]}
                    \le B_A .                                  \tag{1}
$$
允许奇异和非局部完全交的整曲线。这里控制嵌入曲线的经典 Hilbert 局部环。没有把它等同于虚拟计数。

由[极小面积判据](singular-elliptic.md#结论)与[该范围内的长度界](normalized.md#光滑有理曲线的局部长度)，只需考虑 $\eta k<q=HC\le Ak$。由[统一条数界](energy.md#固定归一化面积下全部整曲线的统一条数界)，每个所考虑的点已孤立，因为几何整性在射影平坦族中开。只需排除局部长度无界的序列，反设有这样的序列且 $k\to\infty$。由[一维支撑属界](support.md#定理-1)，$p_a(C)$、正规化亏格及全部奇点的 $\delta$ 不变量之和都为 $O_A(1)$。下文的常数允许依赖 $A,\eta$。

## 余法层与厚化

令 $I=I_{C/X}$，$\nu:\bar C\to C$ 为正规化，$f:\bar C\to X$ 为复合，$M=\nu^*(I/I^2)/\mathrm{tors}$。先记录
$$
 \begin{split}
  &\mu_{\min}(M)\ge-O_A(1),\\
  &h^0(X,(\mathcal O_X/I^a)(H))\le C_A k a^2
                         \qquad(1\le a\le k).                    \tag{2}
 \end{split}
$$

对第一式，$M$ 经微分嵌入 $N^*=\ker(f^*\Omega_X^1\to\Omega_{\bar C}^1)$，后者为秩二子丛。由[余切斜率](energy.md#在一条曲线附近的截面代价)及 $\deg N^*\ge 2-2g(\bar C)$，得 $\mu_{\min}(N^*)\ge-O_A(1)$。只需界二者余长。对第二式，模掉 $\mathcal O_X/I^a$ 的零维子层后，可与[首个非零符号的证明](energy.md#在一条曲线附近的截面代价)一样，逐次在 $C$ 泛点过滤。具体地，第 $j<a$ 层的局部截面先在 $X$ 上提升，低于 $j$ 阶的符号因泛点消失而沿正规化消失，第 $j$ 阶符号落在 $\operatorname{Sym}^j N^*$ 中，与提升无关。得到各层到 $\nu_*\operatorname{Sym}^j N^*$ 的单射。故模去零维子层后的截面数已满足 (2)。下面同时给出余长和该零维子层的长度界。

在任一奇点的完备局部环，设 $R=\mathbf C[[x,y,z]]$，$x$ 一般，$R/I$ 对 $\mathbf C[[x]]$ 有限自由秩 $e$，等于点重数，$e\le\delta+1$。在每条正规化分支上可选坐标 $s$ 使 $x=s^{e_j}$，$\sum e_j=e$。令 $x=w^n$，$n=e!$，并把在此换底下分裂的 $e$ 个参数值记为
$$
                    (y_i(w),z_i(w)),\quad 1\le i\le e.
$$
换底后的 $I$ 等于所有 $J_i=(y-y_i,z-z_i)$ 的交。确实，反演 $w$ 后这就是可分的分裂，且原商无 $w$ 挠。

任意两个不同的参数值至少在一个坐标上的差的阶数不超过 $n(\delta+1)$。因为 $x^\delta$ 消去正规化环模原环的商，在不同分支上先用分支幂等元，在同一分支上用 $s$，乘 $x^\delta$ 后即得取值之差阶数至多该界的原环元素。代入任一原环元素时，差都在两坐标差所生成的理想中。经 $y,z$ 的一般可逆线性变换，可同时使每个坐标差都有此阶数界。

取首一多项式 $\prod_i(Y-y_i)$、$\prod_i(Z-z_i)$，系数在 $\mathbf C[[x]]$ 中，代入 $y,z$ 属于 $I$。两微分在各分支上的 $dy\wedge dz$ 子式是各自其余根差的乘积，$w$ 阶至多 $2(e-1)n(\delta+1)$。这就界住 $M$ 在 $N^*$ 中的余长，因为 $N^*$ 是饱和子丛，两个微分都来自 $M$。计算允许用完备环中的方程，模 $I^2$ 与相应微分在完备化下相容。

对 $I^a$，换底后的 $w$ 挠子为
$$
                    (\bigcap_i J_i^a)/(\bigcap_i J_i)^a .
$$
这是因为各单支商对 $\mathbf C[[w]]$ 自由，而反演 $w$ 后诸支互素。对每一对 $i,j$ 有 $w^{n(\delta+1)}\in J_i+J_j$，所以 $w^{2an(\delta+1)}\in J_i^a+J_j^a$。对全部对相乘，展开所得各项都含除至多一个指标外的所有 $J_i^a$ 的乘积。再乘 $\bigcap_i J_i^a$ 后便属于 $\prod_i J_i^a\subset(\bigcap_i J_i)^a$。故该挠子被 $w^{O_A(a)}$ 消去。整个商由 $y^i z^j$、$0\le i,j<ae$ 在 $\mathbf C[[w]]$ 上生成，因有上述首一方程的 $a$ 次幂。由离散赋值环上的模分解，挠长 $O_A(a^3)$。忠实平坦换底前也有此界。奇点数有界且 $a\le k$，这完成 (2)。

附带地，Hilbert 切空间 $\operatorname{Hom}_C(I/I^2,\mathcal O_C)$ 嵌入 $H^0(\bar C,M^\vee)$，故嵌入维数有界。

## 长度无界产生固定起始阶的任意长截断弧

对上述序列，有一个固定正整数 $h$，使对每个固定 $m>h$，任意靠后的对象中都可以找到一个带有平坦变形
$$
        \mathscr C\subset X\times\operatorname{Spec}\mathbf C[t]/t^m,
        \qquad \mathscr C_0=C ,
$$
其参数映射的起始阶为 $h$。意即模 $t^h$ 为常值，模 $t^{h+1}$ 的首个变化是非零的 Hilbert 切向量。这个切向量在 $C$ 泛点非零，因为目标 $\mathcal O_C$ 无挠。下文需要 $h$ 固定，不能先给定 $m$ 再容许 $h$ 与 $m$ 同阶。

为说明此断言，写各局部环为 $\mathbf C[[x_1,\ldots,x_s]]/Q_i$，允许多余生成元而使 $s$ 固定。取序号上的非主超滤及相应的系数超积域 $K$。它代数闭，特征零，这也可逐坐标选多项式根看出。对每个 $n$，将 $Q_i$ 模 $(x)^n$ 的像在有限维截断空间中取超积，得到 $K$ 上的理想 $Q^{(n)}$。选阶梯基即可计算，有限维下像、维数和相邻截断满射相容。取逆极限理想 $Q\subset K[[x]]$，它的各截断正是 $Q^{(n)}$。原局部长度趋于无穷，故对任意 $n$，这些截断商的长度至少为 $n$，可由 Nakayama 逐层看出。于是 $K[[x]]/Q$ 有正维数。

取一维整商并正规化得非恒定局部同态到 $K[[t]]$。这里一维完备整局部环有限于一元幂级数环，正规化可取其分式域扩张中该幂级数环的整闭包，是剩余域为 $K$ 的完备离散赋值环，见 [Stacks 09E8](https://stacks.math.columbia.edu/tag/09E8) 和 [Cohen 结构定理](https://stacks.math.columbia.edu/tag/0323)。令 $h$ 为各变量像的最小非零阶。模 $t^m$ 的代入只涉及 $Q^{(m)}$ 的有限个基向量及有限个系数运算，故对超滤中一集的原序号也存在同样阶数的截断弧，直接选系数代表序列即可。没有假定原 Artin 环本身有非恒定形式弧。

## 以参数模的生成元数计费

令 $S=\mathbf C[[t]]$，在 $X_S$ 内取上述截断变形的理想 $\mathcal I$，它含 $t^m$。置 $\mathcal B_a=\mathcal O_{X_S}/\mathcal I^a$。存在 $c_A>0$，使 $1\le a\le c_A k$ 时
$$
               \mu_S H^0(\mathcal B_a(H))\le C_A k a^2 .           \tag{3}
$$
$\mu_S$ 指最小生成元数。关键是界与截断长度 $m$ 无关。

记 $\mathcal P=(0:_{\mathcal B_a}t)$。先证 $H^1(\mathcal P(H))=0$。有映射
$$
 \operatorname{Sym}^{a-1}(\mathcal I/(\mathcal I^2+t\mathcal I))
       \xrightarrow{\ \cdot t^{m-1}\ } \mathcal P
$$
在 $C$ 泛点满射。此处源按 $C\to X_S$ 推前，像被 $(I,t)$ 消去，$\mathcal P$ 自身无需是 $\mathcal O_C$ 模。事实上在光滑点处局部可用沿弧变动的两个横向参数 $u,v$，写 $\mathcal I=(u,v,t^m)$。被 $t$ 消去的项恰由 $u^i v^j t^{m(a-i-j)-1}$、$i+j<a$ 生成。另有正合列
$$
     \mathcal O_C\xrightarrow{\,t^m\,}
     \mathcal I/(\mathcal I^2+t\mathcal I)\longrightarrow I/I^2
                      \longrightarrow0 .
$$
中间到右侧为模 $t$，其核由 $t^m$ 生成，因为 $\mathscr C$ 对 $S/(t^m)$ 平坦，从而 $\mathcal I\cap(t)=t\mathcal I+(t^m)$。左箭头在泛点单射，故在整曲线上单射。拉到正规化并去挠后所得向量丛的最小斜率至少 $-O_A(1)$，由 (2) 与零次线丛的像饱和化后次数非负得到。更明确地，拉回后向 $M$ 的满射的核为所述像的饱和，因泛秩差恰为一。

因此上式中的对称幂拉回去挠后最小斜率至少 $-O_A(a)$。由曲线对偶，只要 $q>O_A(a)+O_A(1)$，加 $H$ 后在 $C$ 上一次上同调为零。这里可用 $\operatorname{Hom}(-,\omega_C)$ 判别，非零态射拉回去挠仍非零，而 $\nu^*\omega_C/\mathrm{tors}$ 的次数为 $O_A(1)$。事实上由有限对偶，$\nu_*\omega_{\bar C}\subset\omega_C$ 的商在每个奇点长度为相应的 $\delta$。故在该处 $x^\delta\omega_C\subset\nu_*\omega_{\bar C}$，拉回正规化后的极点次数总共至多 $\sum e\delta$。取 $c_A$ 充分小即可。该对称幂到 $\mathcal P$ 的余核至多零维，全部相关层支撑维数至多一，故所需 $H^1$ 消失。

由 $0\to\mathcal P\to\mathcal B_a\xrightarrow{t}t\mathcal B_a\to0$ 得
$$
 H^0(\mathcal B_a(H))/tH^0(\mathcal B_a(H))
                     \hookrightarrow H^0((\mathcal O_X/I^a)(H)).
$$
(2) 蕴含 (3)。这一步若直接计算 $\mathcal B_a$ 的全部截面维数，就会损失随 $m$ 增长的因子。

## 在所有标记同时移动的方向上估阶

取足够大的固定 $r$，用[条数界](energy.md#一个排除高重数的判据)的 $F,L,b,n_b,D$，并置 $a=2b+2$。要求 $a\le c_A k$ 及 $C_A k a^2\le rn_b/2$，其中 $C_A$ 来自 (3)。仍可通过先增大 $r$、后增大 $k$ 做到。记 $T=C^r$。在 $F_S$ 上令 $\mathcal J$ 是各因子的 $\mathcal I$ 的和。若 $d_D$ 是 $D$ 的局部方程，则
$$
                d_D\in \mathcal J^{M_0},\qquad
              M_0=\lfloor rn_b(b+2)/2\rfloor\ge\delta_0 k^4,        \tag{4}
$$
其中 $\delta_0>0$ 固定，与 $m,h$ 无关。

事实上，对任一最大子式，从 $S^{rn_b}$ 到 $H^0(\mathcal B_a(H))$ 取所选截面的限制。由 (3)，像作为离散赋值环上的子模也只需至多 $rn_b/2$ 个生成元。对映射的核用初等因子分解，可在 $S^{rn_b}$ 中换基使至少一半列限制为零，即截面属于 $\mathcal I^a(H)$。这里是 $S$ 上的可逆换基。各点的 jet 只对 $X$ 方向求导，故换基与求导相容。这些列的每个条目都属于 $\mathcal J^{a-b}$，给出 (4)。此处在整个理想的 $a$ 次幂内计算。若只在长度 $m$ 的参数底上把行列式逐阶取值为零，不能得到 (4)。

在 $T$ 泛点处取环境完备局部环
$$
                  R=K_0[[z_1,\ldots,z_{2r}]],\qquad K_0=\mathbf C(T).
$$
每个坐标点的两个横向参数各占一对变量。可在 $C$ 的光滑开集上取分离参数再作 étale 局部坐标，把沿 $T$ 的函数域提升为系数域。因为截断族在一般点光滑并且闭纤维为嵌入，形式隐函数定理在 $R[[t]]$ 中给
$$
                 \mathcal J=(t^m,z_i-g_i(t):1\le i\le 2r).
$$
每对 $g_i$ 的最小起始阶恰为 $h$，因为首个非零 Hilbert 切向量在每个一般标记点非零。必要时交换第一对的次序，写 $g_1=\alpha t^h u(t)$，其中 $\alpha\in K_0^\times$、$u(0)=1$。用 $z_1/\alpha$ 和 $tu(t)^{1/h}$ 代替相应变量，可设 $g_1=t^h$。这无需扩大系数域。

取 $m>2h$ 并置
$$
      J=\ker\left(R\longrightarrow K_0[[t]]/(t^{m-h}),
                                 \quad z_i\mapsto g_i(t)\right).
$$
则
$$
       d_D^{\,h}\in J^{M_0},\qquad
       \operatorname{length}(R/J)\ge\left\lceil(m-h)/h\right\rceil . \tag{5}
$$
第二式看 $z_1$ 的幂。为证第一式，将 $z_1=t^h$ 代入，得 $R$ 的有限自由扩张 $R'=K_0[[t,z_2,\ldots,z_{2r}]]$。由 (4) 及所有 $h$ 次单位根 $\lambda$ 的作用，
$$
 d_D\in J_\lambda^{M_0},\qquad
 J_\lambda=(t^m,z_i-g_i(\lambda t):i\ge2).
$$
故 $d_D^h\in(\prod_\lambda J_\lambda)^{M_0}$。乘积理想在单位根作用下不变，任一元素写成 $\sum_{j=0}^{h-1} t^j p_j$，$p_j\in R$，每个分量 $t^j p_j$ 仍在乘积中。特别在 $J_1$ 中，故 $p_j(t^h,g_2(t),\ldots)$ 被 $t^{m-j}$ 整除，即 $p_j\in J$。于是乘积包含于 $JR'$，忠实平坦性给出 (5)。

## 按局部理想的重数切割

对 $V$ 为 $F$ 中包含 $T$ 的整子簇，记 $R_V$ 为 $\mathcal O_{V,\eta_T}$ 的完备化。令
$$
             e_J(V)=e(JR_V,R_V),\qquad
             \deg V=L^{\dim V}V .
$$
这里用 Hilbert–Samuel 重数，零维时用长度。对 $V=F$ 有 $e_J(F)\ge\operatorname{length}(R/J)$。简证是用无穷剩余域在 $\operatorname{gr}_J R$ 模其零次环的极大理想后取一次参数系，提升回 $J$ 得参数理想 $Q\subset J$，高次有 $J^{l+1}=QJ^l$，由分次有限性与 Nakayama 即得。因此 $Q,J$ 的重数相同。正规局部环为 Cohen–Macaulay，参数理想重数即其余长，从而得所需下界。

从 $V=F$ 开始。只要 $e=\operatorname{ord}_V(hD)<M_0/2$，就对 $hD$ 作[高重数切割](multiplicity.md#横向符号的转化)。这里 $hD$ 是同一个有效 Cartier 除子的 $h$ 倍。由 (5)，取 $e$ 阶绝对 jet 后所有系数在 $R_V$ 中属于 $J^{M_0-e}R_V$。这可直接在完备局部环中使用 Leibniz 法则，环境导数将极大理想的每一幂送入低一幂，故连续延拓。按该文用某个充分大次幂 $j$ 的符号收缩后，在 $V$ 上得到非零标量截面，其除子写为 $\sum n_iV_i$，满足
$$
 \begin{split}
   \sum_i n_i\deg V_i&\le C_{A,h} j k^3\deg V,\\
   \sum_{V_i\supset T} n_i e_J(V_i)
                       &\ge j(M_0-e)e_J(V).
 \end{split}                                                       \tag{6}
$$
第二式只须在该文的长度差证明中用 $J$ 代替极大理想。结合公式在完备化后仍给所写的代数分支和系数。也可在未完备的局部环内使用 $J$ 的收缩，因为 $J$ 含一幂极大理想，且 (5) 可先经忠实平坦下降。更明确地，对切割商在原局部环取素过滤再作此平坦基变换，最高维项的出现次数仍为 $n_i$，较低维项无贡献。相同论证对每个 $V$ 适用。

故有某个包含 $T$ 的分量使 $e_J(V_i)/\deg V_i$ 至少为原比值的 $c_{A,h} k$ 倍，$c_{A,h}>0$ 与 $m$ 无关。每次取这样的分量。由 (5) 在 $T$ 泛点已有 $\operatorname{ord}_T(hD)\ge M_0$，故至多 $2r$ 步后必停在某个 $V$，写 $v=\dim V$。由 $\deg F=(3r)!k^{3r}/6^r$ 得
$$
       \operatorname{ord}_V D\ge \frac{\delta_0}{2h}k^4 ,
       \qquad
       \frac{e_J(V)}{\deg V}\ \ge\ c'_{A,h}(m-h)k^{-v}.            \tag{7}
$$

现在用[条数证明中的高重数判据](energy.md#一个排除高重数的判据)，取 $\delta=\delta_0/(2h)$。有一个高重数覆盖分支 $W$ 包含 $V\supset T$，它的某个坐标投影像恰为 $C$。因此 $V$ 也有这个性质。在 $R_V$ 中，相应一对横向参数都是零。由每对 $g_i$ 的起始阶恰为 $h$，
$$
                    \mathfrak m_{R_V}^{h}\subset JR_V .
$$
事实上在 $R/J$ 的像代数中，一个被置零的参数像有 $t$ 阶 $h$，但未必生成这个像代数中全部 $t$ 阶至少 $h$ 的元素。为精确证明上述包含，对这一参数同样以换元并除以首项系数写为 $u^h$。在未截断的 $K_0[[u]]$ 中取全部参数像生成的完备子代数 $B$，它在 $K_0[[u^h]]$ 上无挠有限，秩至多 $h$。故 $B/(u^h)$ 长度至多 $h$，再截断或再作商仍如此。Nakayama 即给所需包含。

于是 $e_J(V)\le h^{v-r}\operatorname{mult}_T V$。取 $T$ 上一般闭点，各个坐标均在 $U$。由乘积 Seshadri 下界，
$$
        \deg V\ge(\sigma k)^v\operatorname{mult}_T V .
$$
为核对闭点重数，取 $\mathfrak a=I_{T/V}$，在光滑 $T$ 上缩小后，由分次有限型代数 $\operatorname{gr}_{\mathfrak a}\mathcal O_V$ 的泛平坦性可设各次分量都局部自由，秩记为 $r_j$。在一般闭点完备化，提升 $T$ 参数给子环 $B_0=\mathbf C[[u_1,\ldots,u_r]]\subset\widehat{\mathcal O}_{V,x}$。模 $\mathfrak a^n$ 的过滤按 $B_0$ 模可逐次分裂，且极大理想为 $\mathfrak a+(u)$，故模极大理想的 $n$ 次幂所得长度为 $\sum_{j<n}r_j\binom{n-j+r-1}r$。因此闭点分次 Hilbert 级数等于泛点的级数乘 $(1-z)^{-r}$，重数相等。在该闭点的吹起上用 nef 类求交便得上式。结合 (7)，得到 $m-h\le C'_{A,h}$。这与起始阶固定而截断长度任意矛盾。故 (1) 成立。

本证明的低阶输入是截面数和 Seshadri 常数。参数模估计、有限自由降阶和按 $J$ 的重数切割分别用来避免三个损失，即截断长度、非浸入的参数弧和高重数支撑中额外的切向维数。未使用数值半丰沛性、广义 BMT 或直径假设。
