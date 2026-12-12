# 秩二无限端的墙体积与 Chern 交数

2026-12-11，atlas-56。本次推导以 [Frobenius 判据](birational.md) 及其中的数值和消没论证为输入。以下给出所需的一阶算子改进和墙估计的证明。该判据若需修订，须同步检查本节。没有假定这里的无限标记端具有无限多个非同构模型。

## 结论

设一个题定光滑三维簇的 Picard 数为二，在共同标记下有依次相邻的无限 ample 室 $X_i$，公共墙上均为 flop。记 $w_i$ 为正向原始整墙向量，$X_i$ 的室由 $w_i,w_{i+1}$ 张成，$F_i,c_i$ 分别是其三次交形式与第二 Chern 线性形式。则沿此端

$$
 \boxed{\quad F_i(w_i)=O\big(c_i(w_i)^3\big).\quad}                 \tag{W1}
$$

因而若存在一条墙 Chern 交数有界的无限子列，所有光滑射影极小模型只给有限个非同构类型。实际上这条子列上各有一个整 nef-big 立方一致有界，由 [Martinelli–Schreieder–Tasin, Corollary 10](https://arxiv.org/pdf/1610.08932#page=4) 及 [Szendrői, Corollary 4.4](https://people.maths.ox.ac.uk/szendroi/finite_JLMS.pdf) 得有限个非同构类型，再按[原论证中 (6) 下方的区间平移](birational.md#bounded-chern-degree-on-an-infinite-rank-two-tail)覆盖整个可动区间。若有无限多个非同构类型，则每条这样的无限端上 $c_i(w_i)\to\infty$。这比仅排除整端 Chern 交数有界更强。

## 一阶算子的独立扭转

在 [判据 (1)](birational.md#criterion) 中保留 $A$ 为研究模型 $X$ 上的很 ample 整除子。允许用以下 $R$ 代替原来的 $8A+\sum U_j$，不再要求它的表达中出现一组生成完整数值空间的类。假设有一个光滑射影 flop 模型 $X'$，其上有线丛 $R'$，严格变换为 $R$，且

$$
 H^1(X',\mathcal O(R'))=0,\qquad T_{X'}(R')\text{ 在余维一由全局截面生成}.       \tag{W2}
$$

其余假设均保留，特别是 $P_t=D-tR$ 的所有数值条件仍须证明。

**证明。** 把该模型、与 $X$ 的大开集同构、线丛和足够多的截面一起铺开。经缩小底，(W2) 在大特征的几何闭纤维上继续成立，由上半连续性和生成失败集的纤维维数可见。取整格基求 $D_p=pD+O(1)$，毋须用 $R$ 中的除子去取整。仍令 $L_j=D_p-jR$。对余维一极点 $P$，在 $X'$ 上取 $T_{X'}(R')$ 的一个全局截面 $v$，使其在 $P$ 的严格变换处泛横截。对 $N_j=\mathcal O_{X'}(-L_j')$ 有一阶符号正合列

$$
 0\longrightarrow\mathcal O(R')
 \longrightarrow\operatorname{Diff}^1(N_j,N_j(R'))
 \longrightarrow T_{X'}(R')\longrightarrow0.
$$

局部平凡化时，一阶算子就是向量场作用加一个零阶项，符号为该向量场，所以此列在任意特征正合。由 (W2) 可对每一个 $j$ 将同一 $v$ 提升为全局算子。幂次 Frobenius 拉回的转移矩阵各项都是 $p$ 次幂，在 Frobenius 标架中逐坐标施加该算子即给出张量积上的算子。借两模型的大开集同构，它在 $X$ 上给

$$
 G_j=F^*B(-L_j)\longrightarrow G_{j+1}.
$$

这一步可在大开集上先转移线丛的一阶算子，再利用一阶 jet 丛局部自由，将算子视为同态丛的截面，跨余维二延拓至光滑 $X$。这样不需要 $R$ 在 $X$ 上 nef。局部正则标架下，等阶的零阶项不会抵消阶数在 $1,\ldots,p-1$ 内的极点微分所产生的高一阶首项。其它极点至多各升一阶，局部上同调中 $I_C^e$ 的湮灭条件由一阶交换子恒等式传为 $I_C^{e+1}$。所以[小极点比较与求导证明](birational.md#pole-growth)原样适用。判据的其余部分只需对给定 $R$ 使用数值假设，未再用 $R$ 的具体来源。

**统一构造。** 若 $J$ 是某个 $X'$ 上的 ample 整类或相邻小收缩的 nef-big 整类，存在绝对整数 $m_*$ 使 $R'=m_*J$ 满足 (W2)。由 [Fujino, Theorem 1.1](https://www.math.kyoto-u.ac.jp/~fujino/effective-final.pdf#page=1) 取固定 $m_0=m(3,1)$ 使 $M_0=m_0J$ 自由。令 $f:X'\to\mathbf P^n$ 为其态射。所有 $R^jf_*\mathcal O_{X'}$ 在 $j>0$ 时为零，因为对任意充分大的 $l$，$H^j(X',lM_0)=0$，再用 Leray、Serre 消没和大扭转的全局生成性。于是 $f_*\mathcal O_{X'}(4)$ 为 $0$-正则，所需的消没分别是 $H^j(X',(4-j)M_0)=0$，$1\le j\le3$，均由 Kawamata–Viehweg 得到。

从而 $|4M_0|$ 在 $f$ 的有限 Stein 因子上给闭嵌入。具体地，在每个超平面坐标不为零的仿射图中，四次单项式比值给出原底坐标；其余截面除以该坐标四次幂后生成有限代数的底模，故也生成其代数。$X'$ 到这个 Stein 因子的态射至多收缩小收缩的例外曲线，因此 $|4M_0|$ 在余维一为浸入。由射影空间上 $\Omega^2(3)$ 的全局生成性并取拉回，$T_{X'}(12M_0)\simeq\Omega_{X'}^2(12M_0)$ 在余维一全局生成。另由消没得 (W2) 的第一项，故可取 $m_*=12m_0$。

## 全局坐标与归一化

取 $X_0$ 上的 ample 整类 $H$，取整格的行列式定向使 $h_i=\det(H,w_i)>0$ 对 $i\ge1$ 成立。令 $\alpha$ 为前端极限射线的代表，$\det(H,\alpha)=1$。用全局坐标 $E=h\alpha+gH$，写

$$
 w_i=h_i\alpha+g_iH,\qquad u_i=g_i/h_i\downarrow0 .
$$

这里 $h_i\to\infty$，因为 $w_i$ 是不同的原始整向量且 $w_i/h_i\to\alpha$。沿用[原稿的 flop 跳变](birational.md#bounded-chern-degree-on-an-infinite-rank-two-tail)，写

$$
 \beta_j(E)=\det(E,w_{j+1})=h_{j+1}g-g_{j+1}h,\qquad
 F_{j+1}=F_j-a_j\beta_j^3,\qquad c_{j+1}=c_j+2b_j\beta_j,
 \quad 1\le a_j\le b_j^3.
$$

每个 $c_i$ 在 $H$ 与 $\alpha$ 张成的锥上非负，这是每个 nef 室的 Chern 非负性和跳变符号的直接结果。写 $p_i=c_i(H)$、$q_i=c_i(\alpha)$，故

$$
 p_i=p_0+2\sum_{j<i}b_j h_{j+1},\qquad
 q_i=q_0-2\sum_{j<i}b_j g_{j+1}\ge0 .                          \tag{W3}
$$

特别是 $g_i\to0$，且 $\alpha$ 无理，否则 $g_i=-\det(\alpha,w_i)$ 属于一个固定离散格，无法一直正且趋零。记 $t_i=c_i(w_i)$，对 $i\ge1$ 它是正整数。

在第 $i$ 面墙处取变换

$$
 S_i=\sqrt{h_i/g_i},\qquad l_i=\sqrt{h_i g_i},\qquad
 (x,y)=(h/S_i,S_i g),\qquad
 w_i=(l_i,l_i),\qquad T_i=t_i/l_i=p_i/S_i+S_i q_i .
$$

新坐标下格随 $i$ 变化，范数均用欧氏范数。此时 $T_i\ge\max(1/l_i,2l_i)$，因为 $t_i\ge1$ 且 $p_i\ge 2 b_{i-1}h_i$。$c_i$ 的两系数非负且和为 $T_i$。在刚经过的墙上选一条 $X_i$ 的收缩分量 $C_i$。按[原稿对局部 GV 重数的应用](birational.md#application-to-the-formal-fan)，它是光滑有理曲线，其交数泛函为 $-m_i\beta_{i-1}$，$m_i\le b_{i-1}$。在新坐标该泛函即 $m_i l_i(x-y)$，其系数绝对值至多 $T_i/2$。

## 两个方向的三次型估计

写 $F_i$ 也表示极化后的三线性型，置

$$
 A_i^0=F_i(H,H,H),\quad B_i^0=F_i(H,H,\alpha),\quad
 C_i^0=F_i(H,\alpha,\alpha),\quad D_i^0=F_i(\alpha,\alpha,\alpha).
$$

由 (W3) 及跳变

$$
 |A_i^0|\le|A_0^0|+(p_i/2)^3,\qquad
 B_i^0=B_0^0+\sum_{j<i}a_j h_{j+1}^2g_{j+1}\ge B_0^0>0.
$$

这里 $H^2\alpha>0$，因为 $H$ ample，$\alpha$ 非零伪有效。对 $j>i$，$H$ 在 $X_j$ 上的严格变换仍伪有效，因而

$$
 0\le F_j(H,\alpha+u_jH,\alpha+u_jH)
 = F_i(H,\alpha+u_jH,\alpha+u_jH)
   -\sum_{k=i}^{j-1}a_k h_{k+1}(g_{k+1}-u_j h_{k+1})^2 .
$$

取极限得 $C_i^0\ge0$，也给出 $\sum_{k\ge0}a_k h_{k+1}g_{k+1}^2<\infty$。按[原稿前端体积计算](birational.md#bounded-chern-degree-on-an-infinite-rank-two-tail)，可动边界 $\alpha$ 的体积为零，故

$$
 0\le-D_i^0=\sum_{j\ge i}a_jg_{j+1}^3\le(q_i/2)^3 .
$$

这里的等式也可沿 $\alpha+u_jH$ 取墙体积的极限，逐项单调收敛即可。于是新坐标下

$$
 F_i(x,y)=S_i^3D_i^0 x^3+3S_i C_i^0x^2y
       +3B_i^0 xy^2/S_i+A_i^0 y^3/S_i^3,                       \tag{W4}
$$

两个纯立方系数的绝对值均为 $O(T_i^3)$，两个混合系数均非负。这一步不要求 $C_i^0$ 的极限为正。

反设 (W1) 失败，取子列使 $V_i=F_i(1,1)=F_i(w_i)/l_i^3$ 满足 $V_i/T_i^3\to\infty$。由 (W4) 再取子列，

$$
 F_i/V_i\longrightarrow F_\infty=xy(c x+d y),\qquad
 c,d\ge0,\quad c+d=1.                                        \tag{W5}
$$

有两种可用方向。

* 若 $c>0$，取 $v_i=(1,0)$，即 $S_i\alpha$。有 $F_i(v_i)=O(T_i^3)$。按[原稿的对数导数论证](birational.md#bounded-chern-degree-on-an-infinite-rank-two-tail)，来自前端模型的 ample 平方测试可任意接近正向 $y$ 泛函，因而有任意靠近 $v_i$ 的点能被某测试严格取负。
* 若 $c=0$，则 $d=1$。固定足够大的 $k>0$，使 $F_0(H,H,H-k\alpha)<0$，令 $v_i=(-k/S_i^2,1)$，即 $(H-k\alpha)/S_i$。初始 ample 平方测试在其上为负。由于 $|\beta_j(H-k\alpha)|\le (1+k u_1)h_{j+1}$，由过往跳变及 (W3) 有 $|F_i(v_i)|\le S_i^{-3}(|F_0(H-k\alpha)|+(1+k u_1)^3(p_i/2)^3)=O(T_i^3)$。

两种情形均有 $v_i\to v$，且对 $a=(1,1)$，$F_\infty(a,a,v)>0$、$F_\infty(a,v,v)>0$，$F_\infty(a,v,-)$ 的两系数严格为正。

## 取最短测试锥格点

在归一化坐标取初始测试 $F_0(H,H,-)$ 与一个充分靠前端的 ample 平方测试，分别规范化至趋于 $x,y$，它们的非负半空间交记为 $K_i$。第一测试可写成 $x+\kappa y/S_i^2$，其中 $\kappa=F_0(H,H,H)/F_0(H,H,\alpha)>0$。第二测试写成 $y+\epsilon_i x$，其中 $\epsilon_i\to0$ 可任意小且非负。两者都不排除 $w_i$，因为可动类在所有模型上都伪有效。

我们可以使 $K_i$ 内的任意最短非零格点 $J_i$ 满足 $h,g>0$。事实上，最短长度 $L_i$ 至多为 $\sqrt2 l_i$，因为可与 $w_i$ 比较。该球中的点满足 $|g|\le\sqrt2 g_i\to0$。$h=\det(H,E)$ 为整数，所以负 $h$ 被初始测试排除，$h=0$ 在该范围内仅有零格点。球中剩余格点有限，可把 $\epsilon_i$ 再取小以排除其中 $g<0$ 的全部格点，且 $g=0$ 已由 $\alpha$ 的无理性排除。此论证不要求 $K_i$ 的最短向量是全格的最短向量。

于是 $J_i$ 在 $H$ 至 $\alpha$ 的开区间内，在某个尾部模型上为 ample 或小收缩的 nef-big 整类。因此可取 $R_i=m_*J_i$，用 (W2) 的版本。还有 $c_i(J_i)=p_i g+q_i h$ 是正整数，故

$$
 \|R_i\|=m_* L_i,\qquad T_i L_i\ge1 .                       \tag{W6}
$$

## 判据闭合

在 $X_i$ 上选很 ample 整类 $A_i$ 并取实数 $n_i\ge1$，使 $A_i/n_i\to a=(1,1)$。这是从室内逼近墙射线，再用足够大倍数得到的，不预设 $n_i$ 有界。由归一化后的 Chern 与曲线系数界，

$$
 M_i=1+c_i(A_i)+A_iC_i=O(n_iT_i).
$$

取充分小的固定 $\delta>0$。在第二种方向直接用 $D_i=\delta v_i/T_i$；在第一种方向取任意充分接近 $\delta v_i/T_i$ 且可被严格取负测试的 $D_i$。由连续性可令微扰在 $T_iD_i$ 上为 $o(1)$，在 $F_i(D_i)$、$c_i(D_i)$、$D_iC_i$ 上各为 $o(1)$。因此

$$
 D_iC_i<1/4,\qquad c_i(D_i)-F_i(D_i)/2
 \le O(\delta)+O(\delta^3)+o(1)<1/64 .                        \tag{W7}
$$

令 $\theta_i=\varepsilon/(T_i L_i)$，其中 $0<\varepsilon<1/4$ 是只需选一次的常数。由 (W6) 有 $\theta_i<1/4$，且对 $0\le t\le\theta_i$，

$$
 \big\|T_i(D_i-tR_i)-\delta v_i\big\|
 \le m_*\varepsilon+o(1).
$$

由 (W5) 的严格正性与紧性，固定 $\delta$ 后取充分小的 $\varepsilon$，对整个 $t$ 区间同时有

$$
 A_i^2 P_t>0,\qquad A_i P_t^2\ \gtrsim\ n_i V_i/T_i^2\gg M_i,\qquad
 \ell_t(E)=F_i(A_i,P_t,E)\ \gtrsim\ n_iV_i\|E\|/T_i\quad(E\in K_i),
 \quad P_t=D_i-tR_i .
$$

此处中间的 $\gg M_i$ 表示比值趋于无穷。最后一项来自两个测试趋于 $x,y$，所以 $K_i$ 的单位截面的聚点在闭正象限，而 $F_\infty(a,v,-)$ 两系数严格为正。将 $\varepsilon$ 再取小，可使所有规范化泛函在单位截面上的变动小于极限正下界的四分之一，故任意两者之比至多二。对 $K_i$ 中非零格点，

$$
 \frac{\ell_t(E)}{M_i/\theta_i}
 \ \gtrsim\ \frac{n_i V_i L_i/T_i}{n_i T_i^2 L_i/\varepsilon}
 =\frac{\varepsilon V_i}{T_i^3}\longrightarrow\infty .
$$

从而 [判据 (1)](birational.md#criterion) 中所有条件成立，与 (W7) 矛盾。这里对每个固定的 $i$ 先取降模素数趋于无穷，判据中关于 $p$ 的阈值无须对 $i$ 一致。证毕。

## 适用范围

这一结论控制每个原始墙上的 $F_i(w_i)/c_i(w_i)^3$，没有给出 $c_i(w_i)$ 的统一界。不能仅由该比值有上界推出无条件的模型有限性。方向 $xy^2$ 时使用远端的负测试是必要的，因为 $F_\infty(a,(1,0),(1,0))$ 在该情形等于零。

## 可动区间内部

对 $H$ 到 $\alpha$ 之间的射线，记 $c(E)=c_i(E)$，其中 $X_i$ 是使 $E$ nef 的尾部模型。墙上该值与侧无关，且整个开区间内为正。以下两个条件各自推出

$$
 \operatorname{vol}(E)=O\big(c(E)^3\big)                       \tag{W8}
$$

在趋于 $\alpha$ 时一致成立。

1. $\chi_{\rm top}(X_0)\ne0$。
2. 相邻尺度比 $S_{i+1}/S_i$ 有界。

**第一种条件。** 在判据 (1) 中删去曲线，改用 $M=1+c_i(A)$，右边改为零。事实上仅在 $X_i$ 上证明 $H^1(X_i,G_0)=0$ 时，扩张商为 $\mathcal O$，曲线项始终为零。微分算子作用于全空间上同调，不必使用局部阶数条件。仍有 $H^0=H^3=0$，故 Riemann–Roch 的极限非负。于是保留了

$$
 c_i(D)-F_i(D)/2\ \ge\ |c_3(X_i)|/2 .
$$

右侧有一致正下界，因为光滑 flop 保持 Betti 数，可用 [Batyrev, Theorem 1.1](https://arxiv.org/abs/alg-geom/9710020)。

任取趋于 $\alpha$ 的尾部内点 $E=h\alpha+gH$，所在室为 $X_i$。在上面的证明中用 $S=\sqrt{h/g}\in[S_i,S_{i+1}]$ 取代 $S_i$，$T=p_i/S+q_i S$ 取代 $T_i$，$V=F_i(S\alpha+H/S)$ 取代 $V_i$。恰有 $V/T^3=\operatorname{vol}(E)/c(E)^3$。即使 $T$ 趋零也有 $ST\ge p_i\to\infty$，因此 (W4) 的纯立方系数仍为 $O(T^3)$，后向取负方向的估计同样成立。按新坐标，$w_i$ 范数除以 $S$ 至多为 $h_i/S^2+g_i\le2g_i\to0$。故最短测试锥格点仍可选到 $h,g>0$，其长度 $L$ 满足 $TL\ge1$。从当前室内取很 ample 的 $A$ 使 $A/n$ 逼近新坐标的 $(1,1)$，且令 $nT\ge1$。则 $M=O(nT)$。若 $V/T^3$ 无界，取趋无穷的子列，完全同上选方向和 $\theta=\varepsilon/(TL)$。由 (W7) 对 $D$ 的前两项的估计可使 $c_i(D)-F_i(D)/2<1/64$，矛盾。这证明 (W8)。

**第二种条件。** 无须假设 Euler 数。对相邻墙之间的 $S$，在室的左端归一化坐标中 $S\alpha+H/S=(S/S_i,S_i/S)$。由 (W1)、(W4) 及两个混合系数同号，每个归一化三次型系数都是 $O(T_i^3)$。当 $S/S_i$ 一致有界时，代入得 $V=O(T_i^3)$。又 $p_i/S+q_iS$ 与 $T_i$ 一致可比，故得 (W8)。

同理，在没有这两个条件时，若 (W8) 沿一列趋于该端的内点失效且比值趋于无穷，则 Euler 数为零，并且这些点距左右两墙的两个乘法尺度比 $S/S_i$、$S_{i+1}/S$ 必须同时趋于无穷。右墙端点本身的 $c$ 与 $F$ 在两侧完全相同，故可对 $X_i$ 直接用 (W4) 和右墙归一化。

## 一个不依赖 Euler 数的逐室界

仍用 (W3) 的 $p_i,q_i$，均严格为正。对足够靠后的整个第 $i$ 室，另有

$$
 \boxed{\quad\sup_{E\in X_i\text{ 的 ample 室}}
 \frac{F_i(E)}{c_i(E)^3}
 =O\left(1+\frac{m_i^+h_{i+1}}{p_i}
              +\frac{m_i^-g_i}{q_i}\right).\quad}              \tag{W9}
$$

其中 $m_i^+,m_i^-$ 分别是该室前、后两侧任选的收缩分量的正整数系数，交数泛函为 $m_i^+\beta_i$ 和 $-m_i^-\beta_{i-1}$。由 $m_i^+\le b_i$、$m_i^-\le b_{i-1}$，(W9) 右端至多为 $O(p_{i+1}/p_i+q_{i-1}/q_i)$。因而这两个相邻比有界是 (W8) 的第三个充分条件。它直接控制 Chern 跳变，未要求相邻墙的行列式或几何尺度比有界。

**证明。** 若 (W9) 不成立，取左侧与括号内数量之比趋于无穷的子列。在室内写 $\lambda=p_i g/c_i(E)$，$1-\lambda=q_i h/c_i(E)$，再令

$$
 U_i=\frac{C_i^0}{p_iq_i^2},\qquad
 W_i=\frac{B_i^0}{p_i^2q_i}.
$$

由 (W4) 及其纯立方估计，整个室上

$$
 \frac{F_i(E)}{c_i(E)^3}
 =3U_i\lambda(1-\lambda)^2+3W_i\lambda^2(1-\lambda)+O(1).
$$

两个系数非负。按 (W1)，区间两端的值均有界，故 $U_i+W_i\to\infty$，且两端的 $\lambda$ 值只能趋于零或一。更精确地，若整段在 $[0,1/2]$，两单项式在整段上的值均至多为右端对应值的四倍；若整段在 $[1/2,1]$ 则用左端。故取子列后必有内点 $\lambda=1/2$，该点的比值为 $3(U_i+W_i)/8+O(1)$，与室内上确界同阶。

在这个内点取 $S=\sqrt{p_i/q_i}$，$T=2\sqrt{p_iq_i}$，$V=F_i(S\alpha+H/S)$，按 (W8) 的证明选取 $K,L,R,A,n$。取子列使 $U_i\ge W_i$ 恒成立或 $U_i<W_i$ 恒成立。前者在极限 (W5) 中有 $c\ge1/2$，用前向 $v_i=(1,0)$；后者有 $d\ge1/2$，用后向 $v_i=(-k/S^2,1)$。此处当 $c,d$ 同时为正时两种方向都可使用。

前者选前向曲线，它的泛函为 $m_i^+(-Sg_{i+1}x+h_{i+1}y/S)$，后者选后向曲线，它的泛函为 $m_i^-(Sg_i x-h_i y/S)$。两种情形在各自所选 $v_i$ 上的交数均为负。因 $S_i\le S\le S_{i+1}$，前一种泛函的范数为 $O(m_i^+h_{i+1}/S)$，后一种为 $O(m_i^-g_i S)$，分别等于 $O(Tm_i^+h_{i+1}/p_i)$ 与 $O(Tm_i^-g_i/q_i)$。

记 (W9) 右端大 $O$ 中的括号为 $G_i$，于是 $M=O(nTG_i)$，而此时 $V/(T^3G_i)\to\infty$。保持选择 $D$ 时的曲线交数为负，用 $\theta=\varepsilon/(TL)$，同 (W7) 得 $A P_t^2/M\to\infty$ 且非零测试锥格点上的 $\ell_t(E)/(M/\theta)\to\infty$，两式均一致。判据 (1) 再次推出矛盾。证毕。

另外，若 $q_\infty=\lim_i q_i>0$，则 (W8) 直接由体积连续性和 $c_i(\alpha+uH)\ge q_\infty$ 得到。因此仍须排除的 (W8) 失效情形还要求 $q_\infty=0$。

若仅希望判定一条具体的逃逸子列，同一证明还给出方向信息。在 $U_i\ge W_i$ 的室中，(W9) 可删去 $m_i^-g_i/q_i$ 项；在 $U_i<W_i$ 的室中可删去 $m_i^+h_{i+1}/p_i$ 项。此结论未排除单侧跳变很大的情形。
