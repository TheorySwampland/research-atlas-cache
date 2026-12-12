# 直接限制极点与小收缩的统一拓扑界

本次推导，atlas-56。已作同端独立纸面复核，未外部审定。采用[面积估计](area.md)的 $X,Z,\pi,D,H,d,k,l,\Lambda$。本节另假设 $\pi$ 为小收缩或同构。仍假设 $Z$ 无纤维化，$\Lambda\ge\Lambda_0$，$\Lambda_0$ 是可放大的绝对常数。置 $c=c_2(X)H$。

## 结论

有绝对常数 $C$ 使
$$
       |e_{\rm top}(X)|\le C c/k,\qquad
       \#\{\pi\text{ 收缩的整曲线}\}\le C c/k .                 \tag{1}
$$
特别地，若 $Z$ 是收缩终点，则这类 $X$ 的全体 Betti 数一致有界。事实上由[终点分类](terminal.md)知 $\rho(Z)\le3$，而相对数值曲线空间由收缩的曲线类张成，故 $\rho(X)$ 至多为 $\rho(Z)$ 加上 (1) 的第二项。这里用到与全部收缩曲线交零的有理 Cartier 数值类确实下降。因 $K_X\sim0$ 且 $\pi$ 双有理，此类相对 nef-big，按相对无基点定理某倍数相对自由，度零使对应映射在每个连通纤维上恒定，故经 $Z$ 分解。由[第二 Chern 数界](area.md)右端有界，且 $b_3=2+2\rho-e_{\rm top}$。在 $\pi$ 有实际的普通节点分裂时，[分裂条数](virtual.md#虚曲线数)也满足同一界。

此外，对任意约化纯一维闭子概形 $T\subset X$，$q=H[T]$，有
$$
      p_a(T)-1\le C q\max\{\sqrt{q/d},q/l\}.                   \tag{2}
$$
这里不要求曲线移动。若取 $N$ 条不同的有理曲线或法丛不半稳定的光滑椭圆曲线，总次数为 $q$，则
$$
            N\le C (2c+q)\big(1/k+\sqrt{q/d}+q/l\big) .       \tag{3}
$$
所得界对 $H$ 缩放齐次。用 $l\ge\Lambda_0 k^2$，在 $q\lesssim k$ 时 (2)–(3) 均为绝对尺度的估计。由 (2) 及 (3) 的分批取子集，还可得归一化次数足够小的有理曲线条数一致有界。

与[原支撑论证](support.md)不同，下文使用极点除子上的首项，把允许极点化为正规化上的次数代价，不作反复求导。若支撑曲线约化，一维局部环的导子恰可支付沿这些曲线的额外代价。对任意非约化的曲线这里只用 $q=0$ 的情形。

## 曲线斜率在大特征中的保持

清分母使 $D$ 整。设 $B$ 为 $\mathcal O_X,T_X,\Omega_X^1$ 或 $T_X\oplus\Omega_X^1$。由[一般点局部正性](area.md#只排除纤维化即可)，可在光滑 $X$ 上对 $H$ 用[两点 jet 与结式](resultant.md)，取 $s\asymp k$。因 $H$ 为 nef-big 且为小收缩的拉回，一般点 jet 分离只需在该点的吹起上用 nef-big 消没。证明与 ample 情形相同。每个素除子的 $H^2$ 次数至少为 $l$，所以 $\Lambda_0$ 充分大时，该文的闭集 $W$ 至多一维。

固定给出这一论证的一份高次对称幂截面系统和它的绝对 jet，随 $X,H$ 展布至大特征。缩底可保持 $W$ 至多一维，因为总消失阶闭条件由有限阶的 jet 给出，且投影真。在所有这些几何纤维上，对任一光滑射影曲线映射 $f:C\to X$，只要像不在 $W$ 中，即有
$$
        \mu_{\max}(f^* B)\le C_0\deg(f^* H)/k,\qquad
        \mu_{\max}(f^* F_X^*B)\le p C_0\deg(f^* H)/k .          \tag{4}
$$
此处 $p$ 是特征，$F_X$ 是绝对 Frobenius，$C_0$ 绝对。为核对，按 [Langer，Theorem 2.7](https://annals.math.princeton.edu/wp-content/uploads/annals-v159-n1-p04.pdf) 先在 $C$ 上作足够高次 Frobenius 拉回，使 $f^*T_X$ 的 HN 分次强半稳定。强半稳定丛的张量和对称幂保半稳定，亦见 [Benoist，§2](https://www.math.ens.psl.eu/~benoist/articles/Complete.pdf#page=2)。将原有的绝对 jet 向量丛及其截面按此复合映射拉回，重复[总阶消失](resultant.md#斜率过大强迫总消失阶)的相对余切列和负斜率论证即可。只拉回已存在的绝对 jet，不对复合映射求导。若用绝对 Frobenius，所有丛及截面按同一常数域自同构扭转即可。拉回次数为 $p^e$，原向量丛的最大斜率乘 $p^e$ 不超过拉回后的最大斜率，故除回即得。对偶的最大斜率至多为原者的两倍，已计入 $C_0$。

## 素除子的导子费用

在上述任一几何纤维上，取任意素除子 $P$，写 $L_P=H^2P\ge l$，该下界按[非例外最小次数的展布](pullback.md#展布与一阶算子)保留。取 $P$ 的正规化 $\nu:\bar P\to P$。对 $P$ 中的一条整曲线 $C_i$ 记 $m_i=\operatorname{mult}_{C_i}P$，$q_i=HC_i$。对不在 $P$ 上的曲线约定 $m_i=0$。则对任意有限组互异整曲线，
$$
              \sum_i m_i(m_i-1)q_i
                 \le HP^2+C_1 L_P/k
                 \le C_2 L_P^2/d .                           \tag{5}
$$
确实，$\nu^*K_P=K_{\bar P}+\Delta$ 在余维一成立，$\Delta$ 为导子，见[有限对偶计算](weil.md#一零交数与曲面伴随)。在 $\bar P$ 的一般高倍 $H$ 截面上用 (4) 检验外微分 $\det T_{\bar P}\to\bigwedge^2 T_X$。该截面可避开 $\bar P$ 有限个奇点，取各分支的正规化即可。微分在一般点非零，因为正规化双有理且 $P$ 在一般点光滑。截面的分支均不落在这个微分的退化集或 $W$ 内，可选截面避免包含它们的每条固定曲线。$\bigwedge^2 T_X\simeq\Omega_X^1$，故
$$
                      -K_{\bar P}\cdot\nu^*H\le C_1 L_P/k .
$$
又 $K_P=P|_P$，所以 $\Delta\cdot\nu^*H\le HP^2+C_1 L_P/k$。最后一步由 Hodge 指标和 $L_P\ge\Lambda_0 k^2$ 得到。

说明导子给出的下界。沿 $C_i$ 泛点，$P$ 的一维局部环 $A$ 是二维正则局部环内重数 $m_i$ 的整平面曲线局部环。设其正规化为 $\bar A$，$\delta=\operatorname{length}_A(\bar A/A)$。因 $A$ 为 Gorenstein，有限对偶及有限长模的局部对偶给 $\operatorname{length}_A(A/\mathfrak c)=\delta$，其中 $\mathfrak c$ 为导子，故 $\operatorname{length}_A(\bar A/\mathfrak c)=2\delta$。这就是 $\nu_*\Delta$ 沿 $C_i$ 的系数，包含剩余域次数。还有 $2\delta\ge m_i(m_i-1)$。一个直接证明是以 $\mathfrak m$ 表示 $A$ 的极大理想，在 $\bar A$ 中 $\mathfrak m^n$ 的商长为 $nm_i$，因为正规化是半局部 Dedekind 环，且 $\mathfrak m$ 的重数在有限双有理换环后不变。在 $n=m_i$ 时 $A/\mathfrak m^n$ 长度为 $\binom{m_i+1}2$，低于 $m_i$ 阶还无初始关系。比较映射 $A/\mathfrak m^n\to\bar A/\mathfrak m^n\bar A$ 的余核即得。无需假定剩余域完美。由此证明 (5)。

若 $T$ 是上述有限组曲线的约化并，总次数 $q$，则 (5) 和 Cauchy–Schwarz 给
$$
             \sum_i m_i q_i\le q+C_3 L_P\sqrt{q/d}.            \tag{6}
$$
因为 $(m_i-1)_+^2\le m_i(m_i-1)$。也可在总次数零的分支上另带任意固定的概形结构。它们对用 $H$ 配对的各项都无贡献。

## 饱和子层沿极点的首项

固定特征零中的 $T$ 并展布，允许 $T$ 为空，或纯一维且仅在零次数的分支上非约化。记 $U=X\setminus T$，$q=H[T]$，$b=c_2(B)H$，$z=\int_X\operatorname{ch}_3(B)$。在大特征中置 $J=I_T^{[p]}$、$n=\lfloor pt\rfloor$、$G=F_X^*B(-nH)$。若 $T$ 空则无支撑条件。取
$$
       t>C_4\left(\sqrt{(b+q)/d}+q/l+\epsilon_B/k\right),
       \qquad
       \epsilon_{\mathcal O}=0,\quad\epsilon_B=1\ (B\ne\mathcal O),  \tag{7}
$$
其中 $C_4$ 绝对且充分大。断言
$$
      u\in H^1(U,G),\quad J\,\operatorname{loc}(u)=0
                          \quad\Longrightarrow\quad u=0 .       \tag{8}
$$

由[一维支撑的自反扩张](support.md#用相同的理想控制全部导数)，
$$
 0\longrightarrow G\longrightarrow\mathcal V
       \longrightarrow I_Y\longrightarrow0,\qquad I_Y\supset J,
                   \qquad H[Y]_1\le p^2 q .
$$
用 [HN 估计](chern.md#消没)可得一个饱和子层 $\mathcal O_X(-E)\subset\mathcal V$，向 $\mathcal O_X$ 的映射为有效除子 $E$ 的典范截面，且
$$
                          H^2E<nd/3 .                         \tag{9}
$$
为明确阈值，这里只需要小于 $1/3$ 的相对斜率。用 $A=H+\varepsilon P_0$、$P_0$ 固定 ample、$\varepsilon$ 充分小的正有理数，先固定再展布。$G$ 对 $A$ 半稳定，使用 [Langer 的输入](chern.md#大特征上的准备)。将 $\mathcal V$ 的 HN 斜率除以 $-n A^2H$，按秩计为 $u_i\in[0,1]$，有 $\sum_i(1-u_i)=1$。由判别式和 Hodge 指标，
$$
    \sum_i u_i(1-u_i)
       \le \frac{2p^2 A^3(c_2(B)A+A[T])}{n^2(A^2H)^2}
            +\operatorname{rk}(B)\left(1-\frac{A^3 AH^2}{(A^2H)^2}\right).
$$
这是[小收缩版本的计算](mass.md#计数)。右边先令 $p\to\infty$、再令 $\varepsilon\to0$ 得 $2(b+q)/(dt^2)$，可取严格小于 $1/8$。故最小 $u_i<1/4$，且只出现一次。此秩一子层饱和自反，映入 $I_Y$ 后非零，$A^2E<n A^2H/4$，从而有 (9)。

若 $E=0$，原扩张在 $U$ 上分裂。反之，对任一素分量 $P\subset E$，沿其一般点把该子层取模 $P$，得到一个泛非零映射
$$
                        I_Y\longrightarrow G(E)|_P .          \tag{10}
$$
具体地，用 $w\in\mathcal V$ 局部表示上述包含，$f$ 为它向 $\mathcal O_X$ 的像。对 $g\in I_Y$ 任取提升 $\widetilde g\in\mathcal V$，则 $g w-f\widetilde g\in G$，模 $P$ 后与提升无关，并按 (10) 换标架。在 $P$ 泛点，$I_Y$ 为单位理想，$w$ 因饱和性不被 $P$ 的方程整除，故所得映射泛非零。此构造允许 $P$ 在 $E$ 中有高重数。

到 $\bar P$ 上取 (10) 并用包含 $J\subset I_Y$。$J\otimes\mathcal O_{\bar P}\to\mathcal O_{\bar P}$ 的核为挠，故到局部自由目标的映射经像理想因子化。$\bar P$ 的余维一点处该像为一个可逆理想，故得到 $G(E)$ 的有理截面，极点至多为该理想在正规化上的除子。对支撑在正次数 $C_i$ 上的分支，$T$ 泛约化，故此除子推回 $P$ 的 $C_i$ 系数恰为 $p m_i$。这由 $\mathfrak m\bar A$ 的各离散赋值阶乘剩余域次数之和为 $m_i$ 以及取 Frobenius 幂得到。零次数的支撑部分及余维二的有限点不影响与 $\nu^*H$ 的配对。按 (5) 所用的一般截面，避开有限点并以 (4) 估计极点后的次数，得到
$$
                  n L_P\le HEP+p C_0\epsilon_B L_P/k
                                     +p\sum_i m_iq_i .
$$
当 $B=\mathcal O$ 时确实不需要斜率项。用 (6)、$L_P\ge l$，再按 $E$ 中的重数求和，
$$
   nH^2E\le HE^2+
       p\left(C_0\epsilon_B/k+q/l+C_3\sqrt{q/d}\right)H^2E .
$$
由 (9) 及 Hodge 指标 $HE^2\le (H^2E)^2/d<nH^2E/3$。因 $H^2E>0$，这与 (7) 矛盾。故 (8) 成立。

## 取数值

[支撑消没到 Euler 特征的推导](support.md#欧拉数下界)及[小收缩下的顶次系数](mass.md#计数)给出
$$
 \limsup_{p\to\infty}p^{-3}
           h^0\big(F_X^*(\omega_T\otimes B)(-nH)\big)\le z+t b .\tag{11}
$$
其中先对每个充分小的固定 $\varepsilon$ 作所需展布，在上界中让 $\varepsilon\to0$。更准确地说，对固定的 $\varepsilon$，右端还应加上 $\operatorname{rk}(B)t^3(A^3-H^3)/6$，式 (11) 可取逐个 $\varepsilon_j\to0$ 后选足够大 $p_j$ 的对角序列。右端非负在 $T$ 空时同样成立，这时用 $H^1(X,G)=0$ 和 $h^2(X,G)\ge0$。不要求不同 $\varepsilon$ 选到相同特征，所需下界均为每个允许展布上的固定数值 Euler 特征。

* 取 $T$ 空，分别用 $T_X,\Omega_X^1$ 得 $|e_{\rm top}|/2\le tc$。由 $c\lesssim k$，让 $t$ 降到 (7) 的右端，得 (1) 第一式。
* 用 $B=\mathcal O_X$，左端至少为 $p_a(T)-1-tq$，得 (2)。
* 用 $B=T_X\oplus\Omega_X^1$，$z=0$、$b=2c$，在 $N$ 条曲线的正规化上用[逐支线丛](mass.md#计数)，得 $N-tq\le 2tc$，即 (3)。小收缩的约化例外曲线都是光滑有理曲线，$q=0$ 时即得 (1) 第二式。
* [虚计重](virtual.md#原模型上的一维层)中若有纯一维商 $\Omega_X^1\twoheadrightarrow\mathcal R$ 支撑于收缩曲线上，取其零化子概形为 $T$。因为 $q=0$，无须在这些分支上假定约化。由 (11) 和该文 (V3) 得 $-\chi(\mathcal R)\le 2tc$，故普通节点分裂总数也有 (1) 的上界。此处只需一次分裂，不需要有限 flop 链的同时变形。

最后，在 (3) 中若要只按单条次数限制条数，可先取大于右端在 $q\le k$ 时的一致上界的整数 $N_0$。若有 $N_0$ 条次数至多 $k/N_0$ 的所述曲线，合计仍有 $q\le k$，矛盾。这些计算没有给 $k$ 本身的上界。
