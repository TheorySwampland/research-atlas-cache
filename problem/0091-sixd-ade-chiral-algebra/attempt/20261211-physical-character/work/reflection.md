# 一张 Heisenberg 映射的反射定理

**新主定理。** 普通上界只需**一张**来自固定正规张量真空的非负模映射。下文的根超平面完全在多项式代数中使用。没有在物理模空间上趋近奇点，没有剩余 $A_1$ 物理，也不需要[不同墙之间的比较](compare.md)。本文先证明一个独立的代数命题，再说明怎样使用它。

## 1　前提和结论

令 $E$ 为不可约简单 ADE 根系的实 Cartan，长根平方二，$W$ 为 Weyl 群，$\ell=\dim E$。$\mathcal H$ 为其复化上的真空 Heisenberg 代数，电流 $J^a$ 的二阶极点为 $\delta^{ab}$。以通常振子权分级，记 $p(X)$ 为 Wick 表达式中将有导数的项置零、把 $J$ 换为变量 $x$ 所得的多项式。对齐次权 $h$，它就是长度 $h$ 的部分。

假设一个正能顶点代数 $V$ 有一张保权、保真空的线性单射 $M:V\to\mathcal H$，满足

* 对 $m\ge0$，$M(a_{(m)}b)=M(a)_{(m)}M(b)$。
* 对所有 $a$，$pM(a)$ 都属于 $\mathbb C[E_{\mathbb C}]^W$。允许它为零。
* 有权 $d_i$ 的 $w_i$，使 $pM(w_i)=f_i$ 为基本齐次不变量。次数二的一个是应力张量 $T$，其中心荷 $c$ 实且 $c>\ell$。还要求 $pM((w_i)_{(2)}w_j)=0$，它在物理应用中由 R 选择律给出。

则
$$
\dim V_h\le [q^h]\prod_i\prod_{k\ge0}(1-q^{d_i+k})^{-1}.
\tag{1}
$$

证明中不预设 $M$ 保正规乘积。特别地，不会先将 $M(V)$ 当成顶点子代数。因 Heisenberg 真空空间只有整数权，非整数权在前提下自动消失。

## 2　平移到一般反射点

取 $\mathcal A$ 为 $M(V)$ 生成的顶点子代数。它由 $M(V)$ 中的字母的负模词作用于真空张成。事实上把非负模向右移动时，
$$
[X_{(m)},Y_{(n)}]=\sum_{j\ge0}\binom mj (X_{(j)}Y)_{(m+n-j)}
$$
右边的字母由假设仍在 $M(V)$。按词长和逆序数归纳即可。Wick 展开给 $p(X_{(-1)}Y)=p(X)p(Y)$，更低的负模的无导数部分为零，因每个收缩均要由正阶 Taylor 导数补回。故
$$
p(\mathcal A)=\mathbb C[E_{\mathbb C}]^W .
\tag{2}
$$

选择任意根 $\alpha$，$n=\alpha/\sqrt2$，$t=(n,x)$，$E_0=n^\perp$。在 $E_{0,\mathbb C}$ 上选一个仅落在该反射超平面的点 $y$。使用纯代数平移
$$
s_y:\quad J\longmapsto J+y\,1 .
$$
它保持电流的奇异乘积及真空关系，是不保权的顶点自同构。记 $A=s_y\mathcal A$。过滤 $A$ 用**最低**振子权，$A_{\ge j}$ 是在权 $j$ 以下无分量的子空间。记
$$
G_j=\{X_{[j]}:X\in A_{\ge j}\}\subset\mathcal H_j,\qquad G=\bigoplus_jG_j .
$$
对两个初项取任意 $m$ 模，若非零，它就是原两元素乘积在权 $j+k-m-1$ 的初项。所有更高分量的贡献均在更高权。故 $G$ 为通常分级的顶点子代数。

由 (2)，$G_1$ 只有切向电流，因为不变多项式的法向一阶导数在 $y$ 为零。另一方面，$s_yM(w_i)-f_i(y)1$ 的一级恰为 $df_i(y)\cdot J$，这些梯度张满切向空间。因 $y$ 的稳定子为二元反射群，局部不变坐标可选为切向坐标与 $t^2$。也可用 Chevalley 行列式在该处为简单零点来核实。因此
$$
G_1=E_{0,\mathbb C}\cdot J .
\tag{3}
$$

## 3　法向 Virasoro 向量

取常系数 $\gamma_i$ 使 $f=\sum_i\gamma_i f_i$ 满足
$$
df(y)=0,\qquad \partial_n^2 f(y)=1 .
\tag{4}
$$
该行向量唯一，因 $f_i$ 是上述局部商坐标系。求导时系数固定。记 $c_y=\sum_i\gamma_i w_i$，可为不同权的和。$s_yM(c_y)$ 无一级。它的二级必为
$$
\tfrac12:J_0^{\mathsf T}H_0J_0:
+\tfrac12:J_n^2:+\beta_\alpha(y)\partial J_n
+v_0\cdot\partial J_0 .
\tag{5}
$$
$H_0$ 是切向 Hessian，$J_0$ 为切向电流。无交叉项因反射对称。切向 $v_0$ 实际为零。在物理应用中，$pM((w_i)_{(2)}w_j)=0$ 由 R 选择给出，因可能贡献的半 BPS 标量秩为 $d_i+d_j-3$，三个对称无迹 R 张量秩和为奇，不能两两缩并，也不能填满五指标反对称张量。将 $s_yM(w_i)_{(2)}s_yM(c_y)$ 投到零级，只能是一级对二级，得到 $2\,df_i(y)\cdot v_0=0$，即 $v_0=0$。

在应用中若应力张量行的归一化与原物理 $w_i$ 不同，只需先作一次常数重定标。该退化排除只用指定的 $w_i$ 来构造探针，未要求其它场的三阶极点也有这个零值。

用 (3) 的电流正规乘积减去切向二次型，得到
$$
T_\beta=\tfrac12:J_n^2:+\beta_\alpha(y)\partial J_n\in G_2.
\tag{6}
$$
它的中心荷为 $1-12\beta_\alpha(y)^2$。注意其系数依赖于在墙上选择的临界组合，不能预设为背景荷的简单投影。

## 4　足够好的一般点存在

对任意 $w\in W$，在 $wy$ 及 $wn$ 下 (4) 的同一组 $\gamma_i$ 仍然适用。考虑
$$
pM((c_y)_{(3)}c_y)(y)
=\tfrac12\operatorname{tr}(H_0^2)+\tfrac12-6\beta_\alpha(y)^2 .
\tag{7}
$$
左边的括号内在 $V$ 中先算。右边只用未减去切向项的 (5) 自乘，因为零级无奇异模、一级已为零。左边是不变多项式在 $y$ 处的值，$H_0$ 到 $wy$ 只变正交标架。因此 $\beta_\alpha(y)^2$ 在 Weyl 共轭的根墙上相同。ADE 不可约且所有根共轭。

下面直接证明 $\beta_\alpha$ 在每面墙上为常数，且共同的平方严格为负。

记未平移的 $M(w_i)$ 的一导部分为 $G_i(x)\cdot\partial J$，令 $P_{ia}=\partial_a f_i$，并以 $G_i$ 为矩阵 $G_{\partial}$ 的行。矩阵
$$
\mathcal C(x)=P(x)^{-1}G_{\partial}(x)
$$
齐次次数 $-1$。Chevalley 行列式为各正根线性式之积乘非零常数。故只有每面墙的一阶极点。由 (4)，在 $t_\alpha=(n_\alpha,x)=0$ 处 $P^{-1}$ 的极点系数为 $n_\alpha\gamma^{\mathsf T}$。由 (5) 且 $v_0=0$，$\mathcal C$ 的极点系数为 $\beta_\alpha n_\alpha n_\alpha^{\mathsf T}$。
$\beta_\alpha$ 在墙内的极点只能来自与其它墙的交。取一个余维二交的一般点，通过它的墙组来自 $A_1\times A_1$ 或 $A_2$，共二或三面。其法向二维平面上的 $n_jn_j^{\mathsf T}$ 线性独立，因为至多三个不同射影方向的二次 Veronese 像线性独立。取矩阵线性泛函 $\ell_0$ 使它对本墙的矩阵为一，对该组其余矩阵为零。于是 $\ell_0(\mathcal C)$ 在此附近除本墙外无极点，故 $t_\alpha\ell_0(\mathcal C)$ 在本墙上的限制 $\beta_\alpha$ 沿该交正则。排除所有余维一极点后，墙上的次数零齐次有理函数必为常数。秩一时矩阵只有单个常系数留数，同样成立。

逐墙减去极点后，负次数的无极点有理矩阵全为零。于是
$$
\mathcal C(x)=\sum_{\alpha>0}\frac{\beta_\alpha n_\alpha n_\alpha^{\mathsf T}}{t_\alpha}.
\tag{8}
$$

$M(T)$ 的非零二次型由不可约性及 $T_{(1)}T=2T$ 定标为 $:J\cdot J:/2$。记其一导部分为 $B\cdot\partial J$。取 $G_{\partial}=P\mathcal C$ 的应力行得 $B=\sum_{\alpha>0}\beta_\alpha n_\alpha$。若 $\beta_\alpha^2=b^2$，就有
$$
\ell-c=12(B,B)=12 b^2\left\|\sum_{\alpha>0}\pm n_\alpha\right\|^2 .
$$
由于 $c>\ell$，签名和非零且 $b^2$ 为严格负实数。故法向 Vir 中心荷严格大于一。权一 Verma 模无奇异向量。例如用 $c'=13-6(t+t^{-1})$ 的 Kac 参数，权一退化要求 $(rt-s)^2=(t+1)^2$，$r,s\ge1$。这只可能给正有理 $t$，故 $c'\le1$。若使用物理 $c=\ell+48\|\varrho\|^2$，还可由 $\|\sum\pm n_\alpha\|\le\sqrt2\|\varrho\|$ 得 $b^2\le-2$。上述禁值论证不依赖后一个加强。

## 5　初项空间

固定刚选好的 $y$。记 $U_\beta$ 为 (6) 生成的 Vir 真空子空间。按[秩一引理](wall.md)，$\mathcal H(\mathbb R n)/U_\beta$ 恰是权一简单 Verma 模。事实上 $T_\beta$ 的导数正规单项以 $(J_n^2)^{(k)}$ 的乘积为最高长度项，彼此独立，故商的角色正好为 $q\prod_{m\ge1}(1-q^m)^{-1}$。$J_n$ 在商中为最高向量，非退化的权一 Kac 行列式即保证它生成全商。

已有 $\mathcal H(E_0)\otimes U_\beta\subseteq G$。若包含为严格，在
$$
G/(\mathcal H(E_0)\otimes U_\beta)
\ \subseteq\ \mathcal H(E_0)\otimes(\mathcal H(\mathbb R n)/U_\beta)
$$
中取最低权非零向量。它被所有切向正 Heisenberg 模和法向正 Vir 模杀掉。前者迫使切向只是真空，后者只留下法向的权一最高线，与 (3) 矛盾。这里的商是对保留模的表示商，无须分母是顶点理想。因此
$$
G=\mathcal H(E_0)\otimes U_\beta .
\tag{9}
$$

## 6　把最低权转换成原来的最高长度

这一步只用有限个振子权。选出 $A$ 中有限组探针，最低项分别为各切向 $J^j_0$ 和 $T_\beta$，如 (3)、(6) 的构造。它们的无导数部分记为 $m_j$。由 (2) 及 $y\perp n$，所有 $m_j$ 对 $s_\alpha$ 不变，故属于 $\mathbb C[x_\parallel,t^2]$。最低齐次项分别为 $x_\parallel^j,t^2/2$。

对任意齐次的 $X=M(a)$，权为 $h$，在 $s_y X$ 上由低到高依次减去上述探针的有序正规导数词，直至余项的权严格高于 $h$。这是因为由 (9) 每一级的初项均有对应的 PBW 基。每一步只用初项正好为该权的词。固定一个正规化次序后，词的标签在各步不会重复。

对自由 Wick 单项取总导数数 $s=\sum k_i$，即振子权减电流长度。一个探针正规导数词的最小可能总导数数是施加在探针上的导数总数 $s_{\rm word}$。达到该数的部分正是普通多项式乘积 $\prod_i\partial^{k_i}m_{j_i}$。理由是一次收缩的极点要用 Taylor 系数补回，恢复被收缩的导数后至少还多两个导数。取出的所有词中令 $s_0$ 为最小的 $s_{\rm word}$，再看这些词中的最低振子权 $r_0\le h$。在总导数 $s_0$、权 $r_0$ 上得到普通 $\partial^k x_\parallel^j,\partial^k(t^2/2)$ 的互异单项的非零线性组合，秩一三角 Jacobian 保证不能抵消。高于权 $h$ 的余项也不能贡献。故 $s_y X$ 的最低总导数数就是 $s_0$。平移 $s_y$ 不改变最低总导数数，因其为可逆的零阶变量替换。

设 $X$ 最大长度为 $L$，刚证明 $s_0=h-L$。在权 $h$、导数 $s_0$ 处，平移前后相同。该项即 $\sigma_L X$。按探针表达，它是一组 $\prod_i\partial^{k_i}m_{j_i}$ 之和的权 $h$ 部分，故
$$
\sigma_L X\in
\mathbb C[\partial^k x_\parallel^j,\partial^k(t^2)\mid k\ge0]
=\mathbb C[J_\infty(E_{\mathbb C}/s_\alpha)] .
$$
每面墙各自选 $y$ 重复。始终比较**同一个** $M(a)$ 的最高长度。用[反射 jet 交集引理](wall.md)得 (1)。证毕。
