# 短子概形的分离与有理树上的截面

本次尝试，atlas-56，纸面推导。沿用[一维支撑定理](support.md#定理-1)的记号。$X$ 为[题定三维簇](../../../problem.md)，$H$ 为 ample 整线丛，设
$$
 d=H^3,\qquad l=\min_{P\ \text{素除子}} H^2P,\qquad
 l>d/2,\qquad K=2\sqrt{13},\qquad L=(l/K^2)^{1/3}.
$$
若已知 $H$ 自由，可改取 $K=4$。秩一原始极化满足 $l=d$。本节不限制 $c_2(X)H$。写 $q_D=H[D]$ 和 $\chi_D=\chi(\mathcal O_D)$，一维循环带泛重数。纯曲线可以非约化。用到的属界为
$$
 -\chi_D\le K q_D\sqrt{q_D/l}\quad (q_D\le l),\qquad
 \chi_D\ge0\quad(q_D<L).                                      \tag{1}
$$

## 分离判据

取整数 $a,m\ge1$、$k\ge2$，记
$$
 b=K\sqrt{d/l}/k,\qquad
 M(k,m)=\min\left\{27 k^3m,\binom{3km+2}{3}\right\}.
$$
假设
$$
 d\ge 6M(k,m)+12,\qquad 2b<a,\qquad m<(a-2b)L.                 \tag{2}
$$
则 $|aH|$ 对所有长度 $m$ 的零维闭子概形满射限制截面，当且仅当以下两类曲线都不存在。

* 光滑有理曲线 $R$ 满足 $a q_R+2\le m$。
* 非空纯曲线 $E$ 满足 $\chi_E=0$、$a q_E\le m$。只须测试其中按包含关系极小者。这样的 $E$ 连通、局部完全交且 $\omega_E\simeq\mathcal O_E$。

第二项保留所有概形结构，包括算术属一的奇异整曲线、可约曲线和有理曲线的非约化增厚。有理树的约化结构本身没有另添一类障碍。

若长度 $m-1$ 全能分离而长度 $m$ 首次失效，则给定长度 $m$ 的 $A$ 失效，恰好是下列两种情形之一。

* $A\subset R$，其中 $R$ 光滑有理，$a q_R+2=m$。
* $A$ 为上述极小 $E$ 上的有效 Cartier 除子，$\mathcal O_E(A)\simeq\mathcal O_E(aH)$ 且 $a q_E=m$。

条件 (2) 例如可用 $k=22$、$d>(69m)^3$ 对全部 $a\ge1$ 同时保证。此时 $2b<13/14$、$L>14m$。固定 $a$ 与 $0<\eta<1$，先取 $k$ 使 $2K\sqrt2/k<\eta a$，则 $d$ 充分大时全段 $1\le m\le(1-\eta)a L$ 都适用，因为 $l\le d$。

特别地在 $d>138^3$ 时，$|2H|$ 自由，$|3H|$ 很 ample，$|2H|$ 很 ample 当且仅当没有次数一的算术属一整曲线。$|H|$ 的基点集由每条次数一算术属一整曲线上的唯一截面零点给出。此点在曲线上光滑，因为长度一的 Cartier 除子使局部极大理想主生成。若 $H$ 自由，$|H|$ 未分离的长度二子概形恰是次数二极小 $E$ 上的上述 Cartier 除子。

## 乘子理想产生小次数的支撑

对任一长度 $m$ 的 $A$，取
$$
 V=H^0(X,I_A^{3k}(H)).
$$
有 $\operatorname{length}(\mathcal O_X/I_A^{3k})\le M(k,m)$。第一项上界来自光滑三维局部环中有限余长理想 $J$ 的不等式
$$
 \operatorname{length}(\mathcal O/J^n)\le n^3\operatorname{length}(\mathcal O/J).
$$
在完备局部环取先比总次数的局部单项式序。初始理想满足 $\operatorname{in}(J^n)\supset \operatorname{in}(J)^n$，初始理想保持余长，可以模充分高的极大理想幂后作消元。若 $x^\alpha$ 不在右侧，则 $x^{\lfloor\alpha/n\rfloor}$ 不在 $\operatorname{in}(J)$，每个向下取整的指数至多对应 $n^3$ 个指数。第二项则由局部长 $s$ 的理想含 $\mathfrak m^s$，再用 $\sum_s\binom{3ks+2}{3}\le\binom{3km+2}{3}$ 得到，求和逐支撑点进行。

由 Riemann–Roch、Kodaira 消没及 $c_2(X)H\ge0$，
$$
 \dim V\ge d/6-M(k,m)\ge2 .
$$
每个 $H$ 除子均整，否则 $d\ge2l$。故 $V$ 的基理想 $\mathfrak b$ 无除子部分。令 $I=\mathcal J(\mathfrak b^{1/k})$ 为乘子理想，$Z=V(I)$。由 [Skoda 定理及乘子理想的次可加性](https://arxiv.org/pdf/0901.0651#page=20)，即 Lazarsfeld 的定理 3.13、3.11，
$$
 I\subset\mathcal J(I_A^3)\subset I_A,\qquad
 \mathfrak b\subset\mathcal J(\mathfrak b)\subset I^k .
$$
故 $A\subset Z$ 且 $\dim Z\le1$。又
$$
 H^1(X,I(aH))=0.                                                \tag{3}
$$
事实上，取对数解消 $\mu$，使 $\mathfrak b\mathcal O_Y=\mathcal O_Y(-F)$。因 $\mu^*H-F$ 自由，
$$
 \mu^*(aH)-F/k=(a-1/k)\mu^*H+(\mu^*H-F)/k
$$
为 nef-big。用 [Kawamata–Viehweg 消没](https://www.math.kyoto-u.ac.jp/~fujino/kawamata--viehweg2.pdf#page=1) 及 Leray 低次单射即得 (3)，这里 $K_X$ 平凡。

任选 $V$ 中线性独立的两个截面，其交为完全交曲线。沿 $Z$ 的一维分量泛点，在二维正则局部环内写这两个方程为 $f,g$。由 $(f,g)\subset I^k$，该点的长度满足
$$
 \operatorname{length}(\mathcal O/I)
 \le e(I)=e(I^k)/k^2\le e((f,g))/k^2
 =\operatorname{length}(\mathcal O/(f,g))/k^2 .
$$
这里 $e$ 是 Hilbert–Samuel 重数。第一步可在无限剩余域上取 $I$ 的二元参数约化 $J$，则 $J\subset I$ 且 $e(J)=e(I)$。具体可在 $\operatorname{gr}_I\mathcal O$ 模去底环的极大理想后取两个一次齐次参数，提升并用 Nakayama 得 $I^{n+1}=JI^n$ 对大 $n$ 成立，比较幂的夹逼即得重数相同。参数理想的余长等于其重数。按 $H$ 次数求和得
$$
 q_Z\le d/k^2.                                                  \tag{4}
$$
以上 (3)–(4) 对任意维数至少二的 $V\subset H^0(X,H)$ 都成立，包含 $A$ 的论证才用到 $V$ 的消失条件。

## 对偶与失效曲线

令 $Z'$ 为 $Z$ 去掉结构层中最大有限长子模后的纯曲线。若 $A$ 上的限制不满，则由 (3) 有 $H^1(Z,I_{A/Z}(aH))\ne0$。把理想推到 $Z'$ 后只除去有限长核，故
$$
 H^1(Z',I_{A\cap Z'/Z'}(aH))\ne0.
$$
这也说明此时 $Z'$ 非空。

在任意纯曲线 $B$ 上，对有限子概形 $A\cap B$，包括空集，若上述一阶上同调非零，Serre 对偶给到 $\omega_B$ 的非零同态。取像的零化子定义 $T\subset B$。则有单射
$$
 I_{A\cap T/T}(aH)\hookrightarrow\omega_T                       \tag{5}
$$
且余核有限长。这里使用[自动伴随引理](https://arxiv.org/pdf/alg-geom/9607021#page=7)，也可直接验证。$\mathcal O_T$ 局部嵌入若干份 $\omega_B$，故 $T$ 纯。像落在 $\mathcal H om_B(\mathcal O_T,\omega_B)=\omega_T$ 中。源理想到 $T$ 上理想的限制之核在泛点被杀掉，因此在纯目标上像为零。所得映射在泛点由零化子的定义单射，因源纯故处处单射。余核有限长来自泛点处对偶模与环等长。可以只取 $T$ 的任一连通分量。

写 $u=q_T$，$s=\operatorname{length}(A\cap T)$。对 $B=Z'$，由 (1)、(4)、(5) 有
$$
 au-s\le -2\chi_T\le 2b u,\qquad u\le m/(a-2b)< L.
$$
其中 $d/k^2<l$。再用 (1) 得
$$
 \chi_T\ge0,\qquad au+2\chi_T\le s\le m.                         \tag{6}
$$
反过来，对任意非空纯曲线 $T$ 满足 $q_T<L$，都有
$$
 H^1(T,\mathcal O_T(aH))=0.                                    \tag{7}
$$
否则上述论证以 $A=\varnothing$ 给出某个非空子曲线 $T_0$ 满足 $a q_{T_0}\le-2\chi_{T_0}\le0$。故任一如 (5) 的非零映射在 $q_T<L$ 时也足以证明限制不满，先用对偶在 $T$ 上证明，再由 $A$ 到 $A\cap T$ 限制满射得到。更一般地，(7) 在 $q_T\le l$、$2K\sqrt{q_T/l}<a$ 时同样成立。

## 两类障碍

若 (6) 中 $\chi_T\ge1$，则每个约化整分量 $R$ 都有 $a q_R+2\le m$。由 (1) 此分量为光滑有理曲线或算术属一整曲线。若 $\chi_T=0$ 就直接得到第二类。这给出必要的障碍列表。$\chi=0$ 的纯子曲线中选次数最小者，它必连通。由[对偶化论证](seshadri.md#对偶化与无尾性)，任一非零典范截面给出某个非空子曲线 $E'$ 上的 $\mathcal O_{E'}\hookrightarrow\omega_{E'}$，由 (1) 两侧相等且 $\chi_{E'}=0$。故极小性使 $E'=E$，得到所述 Gorenstein 与余维二局部完全交性。此处只用 $q_E<L$。

反向，光滑有理曲线只能给出 $a q_R+1$ 维截面。对 $\chi_E=0$ 的曲线则由 (7) 有 $h^0(E,aH)=a q_E$。取非零截面，若它在某个约化分量上恒零，就在该分量取 $a q_E$ 个不同点，否则它为非零因子且零概形长 $a q_E$。两种情形均给长 $a q_E$ 的失效概形。失效在添入互异新点后仍成立。

在首次失效的情形，若 $\chi_T\ge1$，则不可能有算术属一整分量，且每个光滑有理分量均须满足 $a q_R+2\ge m$。故由 (6) 只剩一条重数一的光滑有理曲线，纯性排除嵌入部分，且 $s=m$。若 $\chi_T=0$，则必有 $au=m=s$ 且 $T$ 极小。这时 (5) 两侧欧拉数相同，故 $I_{A/T}(aH)\simeq\omega_T\simeq\mathcal O_T$，给出所述有效 Cartier 除子。反向均由相应曲线上的截面维数或 (5) 得到。

## 低次有理树上的全部截面

以下结论同时给出任意连通约化低次曲线上的延拓。令 $D$ 为非空连通约化曲线，允许多分支交点。取整数 $k\ge2$ 使
$$
 b<1/4,\qquad L\ge12,\qquad q_D<L/3,\qquad
 d\ge 6\binom{3k+2}{3}(a q_D+1)+12.                            \tag{8}
$$
则
$$
 H^0(X,aH)\twoheadrightarrow H^0(D,\mathcal O_D(aH)).           \tag{9}
$$
这里可统一取 $k=41$。若 (8) 对 $a=4$ 成立，(9) 对一切 $a\ge1$ 同时成立。因此 $d$ 充分大时，对所有 $q_D<L/3$ 的连通约化曲线和所有 $a\ge1$ 同时成立。

先证一个适用于非约化曲线的消没断言。设 $D$ 与 $W$ 都纯一维，$D\subset W$，且
$$
 b<1/4,\qquad L\ge12,\qquad q_D<L/3,\qquad q_W-q_D\le d/k^2.
$$
假设 $\chi_D=0$，或者 $\chi_D=1$ 且 $D$ 连通约化。则
$$
 H^1(W,I_{D/W}(aH))=0.                                        \tag{10}
$$

若不然，取 $I_{D/W}(aH)$ 到 $\omega_W$ 的非零同态，像记为 $Q$。由核去扭转后得到 $\mathcal O_W$ 的理想，定义 $D\subset Y\subset W$，从而
$$
 0\longrightarrow Q(-aH)\longrightarrow\mathcal O_Y
               \longrightarrow\mathcal O_D\longrightarrow0 .
$$
$Q$ 纯，故 $Y$ 纯。令 $Q^\dagger=\mathcal H om_W(Q,\omega_W)$。由 Cohen–Macaulay 曲线对偶，$\chi(Q^\dagger)=-\chi(Q)$，两者循环相同。事实上纯层在每个闭点为极大 Cohen–Macaulay 模，故到典范模的高阶局部 Ext 消失，可直接用 Serre 对偶。对 $Q\hookrightarrow\omega_W$ 取对偶，得到
$$
 \mathcal O_W\longrightarrow Q^\dagger ,
$$
在一维分量泛点满射，因为零维局部环上的典范对偶正合。其像是某个纯曲线 $T$ 的结构层，余核有限长。于是 $[Y]=[D]+[T]$ 且
$$
 0<u=q_T\le d/k^2,\qquad
 au\le\chi_D-\chi_Y-\chi_T.                                    \tag{11}
$$
这里没有把 $I_{D/W}$ 假作泛秩一。

若 $q_D+u\ge L$，则 $u>2L/3\ge8$ 且 $q_Y<3u/2<l$。最后一步由 $k\ge2$、$l>d/2$ 得到。由 (1)、(11)，
$$
 au\le 1+b\left(1+(3/2)^{3/2}\right)u<1+3u/4<u,
$$
矛盾。若 $q_D+u<L$，由 (1) 只剩 $a=u=1$、$\chi_D=1$、$\chi_Y=\chi_T=0$。此时 $T$ 是次数一的算术属一整曲线，而 $D$ 是算术属零的连通约化曲线。$D$ 上每个整分量的 $H^1(\mathcal O)$ 都是 $H^1(\mathcal O_D)=0$ 的商，故均为光滑有理曲线。于是 $D$ 与 $T$ 无公共分量。$Y$ 纯且泛约化，故约化，必为 $D\cup T$。由 $\chi_Y=0$ 知 $D$ 与 $T$ 相交。$T$ 为局部完全交且 $\omega_T$ 平凡，由[无尾性证明](seshadri.md#对偶化与无尾性)中的增厚计算，$T_2=V(I_T^2)$ 有 $\chi_{T_2}=0$。但 $T_2\cap D$ 长度至少二，故 $\chi_{T_2\cup D}<0$，而 $q_D+3<L$。这与 (1) 矛盾，证明 (10)。

回到约化 $D$。由 (1)、连通性和 (7)，$\chi_D\in\{0,1\}$ 且 $h^0(D,aH)=a q_D+\chi_D$。取此数目的互异闭点组成 $A\subset D$，使截面在 $A$ 的值决定整个截面。可逐次取一个剩余非零截面不为零的点，这里用到约化性。照前构造 $V$ 与 $Z$，现在每点只花 $\binom{3k+2}{3}$ 个条件，故 (8) 足以得到 (3)–(4)。取 $W$ 为 $Z\cup D$ 的纯部分，它含 $D$ 且满足 (10) 的次数条件。由 (10)，任一 $D$ 上的截面可延至 $W$。再延至 $Z\cup D$，因为结构层到纯部分的核为有限长。限制到 $Z$ 后用 (3) 提升至 $X$，所获截面在 $A$ 上取指定值，故在 $D$ 上就是原截面。这证明 (9)。

若 (8) 对 $a=4$ 成立，则对 $a=1,2,3,4$ 均成立。若 $H$ 未知自由，$K=2\sqrt{13}$、$b<1/4$ 给 $k\ge29$，从而 (8) 强迫 $d>138^3$。故无论哪种情况 $|2H|$ 都自由，在其中取两个截面 $s,t$ 使其在 $D$ 上无公共零点。在 $D$ 上用此铅笔的 Koszul 列，(7) 对 $n-4\ge1$ 给出
$$
 H^0(D,nH)=s H^0(D,(n-2)H)+t H^0(D,(n-2)H).
$$
由归纳得到所有 $n\ge5$ 的延拓。

## 算术属一的增厚

设 $E$ 是上述极小 $\chi_E=0$ 的曲线，$E_j=V(I_E^j)$ 且 $v_j=\binom{j+1}{2}q_E$。对正整数 $n$，设
$$
 b<1/4,\qquad L\ge12,\qquad v_n<L/3,\qquad
 6v_{3kn}+12\le d,\qquad 4K^2 v_{3kn}<l.                        \tag{12}
$$
则对所有 $a\ge1$ 有
$$
 H^1(X,I_E^n(aH))=0.                                            \tag{13}
$$
特别地可独立指定第 $0\le j<n$ 阶的首个非零法向项，即
$$
 H^0(X,I_E^j(aH))\twoheadrightarrow
 H^0(E,\operatorname{Sym}^j N_{E/X}^{\vee}\otimes\mathcal O_E(aH)).
$$
这个结论描述全局截面的提升，未断言这些法向丛在每点生成。

事实上 $\det N_{E/X}$ 平凡。由局部完全交的理想幂过滤，各层是秩 $j+1$、行列式平凡的 $\operatorname{Sym}^j N_{E/X}^\vee$。故 $E_j$ 纯，$q_{E_j}=v_j$ 且 $\chi_{E_j}=0$。由 (7) 的推广及 (12)，$h^0(E_{3kn},H)=v_{3kn}$。取
$$
 V=H^0(X,I_E^{3kn}(H)),
$$
则 $\dim V\ge2$。如前构造的乘子理想由 Skoda 定理有
$$
 I\subset\mathcal J(I_E^{3n})\subset I_E^{3n-2}\subset I_E^n .
$$
故 $E_n\subset Z$，并包含于其纯部分。在 (10) 中取 $D=E_n$、$W$ 为 $Z$ 的纯部分。由 (3)、(10) 得到从 $X$ 向 $E_n$ 的满射限制。再由 Kodaira 消没得到 (13)。对所有更小的幂次亦成立，因此理想幂正合列给出法向项的提升。

## 长度一和二的退化概形

例如统一取 $d>300^3$，令 $m\in\{1,2\}$，$a\mid m$ 且 $a\ge1$。假设 $|aH|$ 分离全部长度 $m-1$ 的子概形，包括 $m=1$ 时的空条件。记 $q=m/a$，$B_q$ 为 $X$ 上相对 $H$ 的 Hilbert 多项式 $qt$ 的闭子概形的 Hilbert 概形，$\pi:\mathscr E\to B_q$ 为通用曲线。可用任一很 ample 的 $rH$ 和多项式 $qrt$ 定义它。令 $\Delta_{m,a}\subset\operatorname{Hilb}^m(X)$ 为全局截面评价到秩 $m$ 的限制丛的秩小于 $m$ 的退化概形，用全部最高阶子式定义。则有自然同构
$$
 \boxed{\ \Delta_{m,a}\ \simeq\
   \mathbf P_{\mathrm{lines}}\!\left(\pi_*\mathcal O_{\mathscr E}(aH)\right).\ } \tag{14}
$$
右侧取截面的一维子空间，是 $B_q$ 上的 $\mathbf P^{m-1}$ 丛。特别地 $|H|$ 的基概形就是 $B_1$。这里允许底概形正维或非约化。

确实，$B_q$ 的每个闭纤维 $E$ 纯，否则去掉有限长子模后欧拉数为负，违反 (1)。由无更短失效，$E$ 在 $\chi=0$ 的纯曲线中极小。故 $E$ 为局部完全交且 $\omega_E\simeq\mathcal O_E$。极小性还使 $h^0(\mathcal O_E)=1$，因为每个非零典范截面都是生成元。不同的 $E,E'$ 互不相交，因 $q_E+q_{E'}<L$，由 (1) 与并的正合列得 $\chi_{E\cap E'}=0$，非空交必纯且由极小性使二者相等。

写 $M=\mathcal O_E(aH)$，由 (7) 有 $h^0(M)=m$、$h^1(M)=0$，故直像局部自由且与基变换相容。每个非零截面都给出长度 $m$ 的 Cartier 除子。只须解释 $E$ 不整时的非零因子问题。此时 $a=1$、$m=q=2$，每个约化整分量 $F$ 都是次数一的光滑有理曲线。$I_{F/E}$ 纯、次数一、欧拉数 $-1$，故是余下的次数一分量上的 $\mathcal O_{\mathbf P^1}(-2)$，该分量也可以是 $F$ 自己。事实上该层在泛点长度为一，因而被支撑的约化理想消去，纯性使这一点在全曲线上成立。扭 $H$ 后此层无截面，所以非零截面不会在 $F$ 上恒零。

由相对 Cartier 除子得到从右侧到 $\Delta_{m,a}$ 的态射。零概形为有限平坦族，因为纤维上的方程均为非零因子，且曲线族平坦、射影。评价通过直像丛分解并杀掉所选截面线。由首次失效判据、$E$ 的互不相交性与 $h^0(\mathcal O_E)=1$，此态射对闭点为双射，故真且拟有限，从而有限。

最后验证完备局部环。取 $k=41$、$n=2$，则 (12) 成立，特别 $v_{3kn}\le60762$。由 (13) 有从 $X$ 到 $M$ 及从 $I_E(aH)$ 到 $N^\vee\otimes M$ 的整体截面满射，其中 $N=N_{E/X}$。再在 (10) 取 $D=E,W=E_2$，得
$$
 H^1(E,N^\vee\otimes M)=0,\qquad
 H^0(E,N(-A))=0
$$
对任一 $A\in|M|$ 成立，第二式由 $\omega_E\simeq\mathcal O_E$ 与 Serre 对偶得到。评价在 $A$ 处秩恰为 $m-1$，因为 $M(-A)\simeq\mathcal O_E$。

据此可用[相对线性系的提升证明](elliptic-jet.md#有限子概形上的评价退化)。这里写清奇异与非约化时所需的步骤。取局部 Artin 复概形的小扩张 $S\subset T$，核为 $J$，以及 $\Delta_{m,a}$ 中的提升 $A_T$。假定在 $S$ 上已有对应的曲线与截面线。局部提升曲线并要求包含 $A_T$，只须把正则序列的两个方程任意提升，再用 $J$ 系数函数修正它们在 $A_T$ 上的值。纤维上为正则序列保证所得商在底上平坦，修正可行是因 $A_T$ 平坦及仿射局部限制满射。这一步不要求 $E$ 光滑。局部提升之差属于 $N(-A)\otimes J$，给出粘合障碍 $\xi\in H^1(E,N(-A))\otimes J$。

对每个 $w\in H^0(X,I_E(aH))$，可在 $T$ 上调整它，使之在 $A_T$ 和 $S$ 上的曲线上同时为零，闭纤维仍是 $w$。事实上评价核因可逆的 $m-1$ 阶子式及退化方程而与基变换相容，故先在核内提升 $w$。再从核内提升一个在 $S$ 上曲线中给出指定截面线生成元的截面，此生成元能从 $X$ 上提升由上述满射与 Nakayama 得到。第一个提升在 $S$ 上曲线中的限制是此生成元的一个系数倍数，且系数模极大理想为零。这里用到曲线族上的整体函数就是底的函数，由 $h^0(\mathcal O_E)=1$ 沿小扩张归纳即可。相减即得调整。

把调整后的截面限制到各局部提升上，得 $M(-A)\otimes J$ 的局部截面，它们的差就是 $w$ 的法向首项与差上链的配对。因此 $\xi$ 与全部 $H^0(E,N^\vee\otimes M)$ 配对为零。因 $M(-A)\simeq\omega_E$，Serre 对偶给 $\xi=0$。上面的 $H^0(E,N(-A))=0$ 保证得到唯一提升。第二个提升的零除子包含 $A_T$，两者有限平坦且等长，故相等，截面线亦唯一。这说明有限态射在闭点诱导完备局部环同构，得到 (14)。

## 极小曲线的有限性

设 $E$ 为按包含极小的 $\chi_E=0$ 纯曲线，且 $2q_E<L$。则 $N=N_{E/X}$ 的每个非零截面都处处不消失。若所有非零有效除子均 ample，这样的 $E$ 只有有限条。以下证明允许 $E$ 奇异、可约或非约化。

确实，由非零截面得到 $N^\vee\to\mathcal O_E$，像为非零理想 $J$，记其商为 $\mathcal O_U$。用 $I_E\to N^\vee\to J$ 的核在 $E_2$ 中取增厚 $E'$，则
$$
 0\longrightarrow J\longrightarrow\mathcal O_{E'}
     \longrightarrow\mathcal O_E\longrightarrow0,\qquad
 q_{E'}\le2q_E,\qquad \chi_{E'}=-\chi_U.
$$
由 (1)，二者欧拉数均为零。若 $U$ 非空，必纯一维，与 $E$ 的极小性矛盾。故 $J=\mathcal O_E$。特别 $h^0(N)\le2$。

固定次数 $q=q_E$，在上述 $B_q$ 中所有成员均纯。同一次数的极小成员 $E$ 与任一其他成员 $D$ 不交。事实上 $\chi_{E\cap D}=0$ 仍由并的正合列及 (1) 得到，若交非空则由极小性得 $E\subset D$，次数相同和纯性使 $E=D$。极小成员构成开集，因为存在更小的非空纯 $\chi=0$ 子曲线的条件由次数 $1,\ldots,q-1$ 的旗 Hilbert 概形的真像给出。

若有无限多极小成员，就有 $B_q$ 中的整射影曲线，其一般点为极小成员。取其正规化 $T$，拉回通用族 $\mathscr D\subset X\times T$，记到 $X$ 的投影为 $f$。取一般点 $t\in T$ 和相应纤维 $E$。此时 $T\to B_q$ 在 $t$ 附近为局部闭浸入，且 $E$ 在 $T$ 中只出现一次。由前段，$f$ 在 $E$ 每点只有一个原像。下证 $f$ 在 $E$ 附近为闭浸入。

取 $t$ 的非零切向量，其 Hilbert 切向量给出 $N$ 的非零截面，已证处处不消失。具体地，局部把 $E$ 的两个方程提升为族的方程，它们沿参数的导数限制到 $E$ 给出此截面，至多差符号。因此在 $E$ 的任一点，$f$ 的相对切空间为零。即使纤维本身奇异，此计算只需把 $X$ 坐标固定，在参数方向求导。故 $f$ 在各点的概形纤维是单个约化点。由真性，缩小 $X$ 中含 $E$ 的邻域后 $f$ 有限，再由 Nakayama，$\mathcal O_X\to f_*\mathcal O_{\mathscr D}$ 在更小邻域满射，得到闭浸入。

在此邻域中，像为纯余维一的 Cohen–Macaulay 子概形，因为族平坦且纤维为纯曲线。故像是有效 Cartier 除子，允许泛重数。将相应的有效 Weil 除子取闭包得 $X$ 上的有效 Cartier 除子 $P$。在 $P$ 中 $E$ 是平坦族的纤维，故为法线丛平凡的 Cartier 除子。嵌入的法丛正合列给
$$
 \mathcal O_E(P)\simeq\det N_{E/X}\simeq\mathcal O_E,
$$
与 $P$ ample 矛盾。这证明有限性，且各极小成员的 Hilbert 局部环均为 Artin 环。

## 一般原始成员与基概形长度

保留所有非零有效除子均 ample，取 $d>300^3$。则 $|H|$ 一般成员光滑，记双有理像的闭包为 $V$，有
$$
 \operatorname{length} B_1
    =\operatorname{length}\operatorname{Bs}|H|
    =d-\deg V.                                                 \tag{15}
$$
这里双有理性可直接用[很一般点的结论](seshadri.md#一般点与原始截面)，因 $l>d/2>303264$。由有限性与 (14)，基概形零维。基点 $p$ 对应整曲线 $E$ 上的单零点。由 (13)，可取全局截面在 $E$ 上给出此单零点，故在 $p$ 处切向微分非零。基点有限，一般截面可同时满足此条件，其余处用 Bertini。

再取三个一般成员。它们在每条次数一的 $E$ 上可作线性组合，得到一个限制非零的截面及两个恒零于 $E$ 的截面，后二者的法向首项为 $H^0(E,N^\vee\otimes H|_E)$ 的基。该空间由 (10) 的消没与 Riemann–Roch 知维数为二，所需一般性由 (13) 及 $E$ 的有限性得到。于是这三个截面的公共零概形在 $p$ 的局部环仍为 $B_1$ 在 $[E]$ 的局部环。事实上对这三个截面单独重复 (14) 的小扩张证明即可，$m=1$ 时评价秩零，所需输入仅为到 $H|_E$ 及法向首项的上述两次满射。基点外，三个一般成员的交是双有理同构开集上的 $\deg V$ 个约化点，因为剩余定义域的像维数至多二。整个交为零维完全交，长度 $d$，遂得 (15)。

以上判据和延拓限制了大立方时原始模型上的短子概形。它们没有给出使 $H^3$ 有界的一致极化选择。
