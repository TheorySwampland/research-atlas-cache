# 八阶循环格作用的二进比较

本次推导，待独立复核。设 $L$ 为正定偶幺模格，秩 $24n$。对 $V_L$ 的实际八阶自同构 $g$，作内共轭使其保持标准 Heisenberg 空间，格等距记作 $\nu$。置
\[
 K=L^\nu,\quad N=L\cap\ker(\nu+1),\quad F=L^{\nu^2},\quad
 Q=L^{\nu^4},\quad C=L\cap\ker(\nu^4+1),\quad t=\operatorname{rk}C/4 .
\]

**定理。** 下列条件中有任一条即可保证 $V_L^{\langle g\rangle}$ 的每个同共形强有理全纯扩张 $X$ 满足 $12\mid nD(X)$。

* $\nu$ 的阶整除四。
* 有 $x\in C$ 满足 $(x,x)\equiv2\bmod4$。
* $K$ 非零且全部配对均在 $8\mathbb Z$ 内。

第三条以整个不动格为条件，包括此前留下的双侧八倍配对高秩情形。**不**把它改写成只要求 $K$ 上的相位核有八倍配对。相位核与整个格确实可能不同，见[先前的实际例子](https://github.com/TheorySwampland/lin-pei-divisibility/blob/1cc20464ae1164c80eff1633dee8b6ab90a1737b/research/lin-pei-divisibility/work/lattice-order-eight-kernel.md)。

## 交换子群与奇指数

三处由[任意循环群证明](cyclic-three.md)。二处只须处理横截扩张，因为选出的子群若阶整除四，则由[任意格群定理](two-group.md)已经解决。若 $g^4$ 是内自同构，先对它作二阶 orbifold 得到另一个格 VOA。它相对于 $V_L^{\langle g\rangle}$ 的支撑是 $4\mathbb Z/8\oplus 2\mathbb Z/8$，与横截的磁荷轴交于 $4\mathbb Z/8\oplus0$。故所给扩张也是新格 VOA 的某个循环四阶不动代数的全纯扩张。理由同[三阶子群的降阶](three-power.md#从循环商降一层)。这就处理第一条。以下设格作用忠实。

设 $L'$ 是同一空间中 $\nu$ 稳定的另一正定偶幺模格，$T=L\cap L'$ 在两格中有奇指数。用[共同底与横截性](odd-comparison.md#共同底代数)，原扩张也是
\[
 V_{L'}^{B\rtimes S},\qquad
 B=(L'/T)^\vee,\qquad S=\langle g'\rangle\simeq C_8
\]
的横截扩张，其中 $g'$ 为匹配的提升。此处八阶群仍阿贝尔，故该文的特征分解适用，取 Sylow 二群仍使提升匹配。我们证明，若满足以下任一条件，则只需检验 $V_{L'}^S$ 的横截扩张。

1. $\nu$ 在 $L'/T$ 上的阶整除二。
2. $L'/T$ 为五群，且 $\nu^2$ 在其上是某个平方等于 $-1$ 的五进标量。

使用[按像子群的归纳](orbifold-induction.md)。凡出现的二子群均可共轭至 $S$ 内。只要检验群 $J$ 的 Sylow 二群阶至多四，就由[任意格群定理](two-group.md)得 $4\mid nD(X_J)$。对于 $J=A\rtimes S$，$A\subset B$ 非平凡且至多二生成，只须消去 $T_J(A)$ 的模四贡献。第一种条件下，没有一个共轭作用能在 $A$ 上实现四阶几何自同构，已经足够。

第二种条件下，在 $B$ 上 $\nu^2$ 仍为平方等于 $-1$ 的标量。$\nu$ 在 $A/5A$ 上不可能有一维不变子空间，因为 $\mathbb F_5^\times$ 中没有八阶元。故 $\dim A/5A=2$，$S$ 在此商上忠实，且两个四阶元在此商上的行列式都是 $-1$。但一对生成元给出 $\mathbb F_5^2\simeq A/5A$，来自几何四阶元的换基属于 $\mathrm{SL}_2(\mathbb F_5)$，不可能由共轭实现。因此[超奇异轨道的证明](orbifold-local.md#超奇异曲线的轨道)仍给 $T_J(A)(x_*)\equiv0\bmod4$。这个论证只排除几何四阶作用，不排除一般的四阶作用。由此证明两种传递条件。允许连续多步传递，因为匹配的 $S$ 仍带有实际的横截扩张。

现在应用[八阶本原分量的格定理](eighth-local.md)。若有平方长二模四的 $x$，则只须以上第二类的至多两步就得到含满秩本原根格的比较格。在该格上 $\nu^4$ 是根反射之积，故 $(g')^4$ 为内，已由降阶处理。这就证明了定理第二条。

## 只改变正负一分量

设 $K\ne0$ 且配对均被八整除。因为 $8K^*\subset K$，所有 Smith 因子均为八。只须处理 $C$ 中全部平方长为四的倍数的情形。由[正则直和项](eighth-local.md#例外情形的正则直和项)，在二处有
\[
 L_2=P[C_8]\perp J,\qquad \operatorname{rk}P=t,\quad \nu^4|_J=1 ,
\]
其中 $P$ 偶幺模，$P[C_8]$ 表示正交八份按循环置换。因 $J^\nu$ 的判别群被四消去而配对被八整除，必有 $J^\nu=0$。因此 $\operatorname{rk}K=t>0$，且 $K/\sqrt8$ 是全局正定偶幺模格，故 $8\mid t$。

$N$ 含正则项的负一分量，故非零。若 $N$ 的配对最大公因子分别为一、二、四，直接用旧单元的[奇配对结论](https://github.com/TheorySwampland/lin-pei-divisibility/blob/1cc20464ae1164c80eff1633dee8b6ab90a1737b/research/lin-pei-divisibility/work/lattice-order-eight-defect.md)、[二倍配对结论](https://github.com/TheorySwampland/lin-pei-divisibility/blob/1cc20464ae1164c80eff1633dee8b6ab90a1737b/research/lin-pei-divisibility/work/order-eight-even-minus.md)、[四倍配对结论](https://github.com/TheorySwampland/lin-pei-divisibility/blob/1cc20464ae1164c80eff1633dee8b6ab90a1737b/research/lin-pei-divisibility/work/order-eight-content-four-completion.md)。以上输入均对实际型零提升成立。

最后设 $N$ 的配对也均被八整除。同样 $J$ 无负一部分，故 $\nu^2=-1$ 在 $J$ 上成立。于是 $F$ 的二进型是 $P\perp P$ 的配对乘四，$\nu$ 交换两份。写 $M=E_8^{\perp t/8}$，由二处偶幺模格的分类 $P\simeq M_2$。只在 $F_\mathbb Q$ 上选取等变有理等距
\[
 \phi:\big(2(M\perp M)\big)_\mathbb Q\longrightarrow F_\mathbb Q
\]
使它在二处把整格恰送到 $F_2$，左侧的 $2$ 乘在向量上，作用为交换。确切地说，先在正负本征分量分别用[二进等距的逼近](odd-comparison.md#只给二进等距时)。该处的底格改成两边的 $F$，仍在奇处幺模且二进等距。两分量上的有理等距可同时任意接近指定的二进等距，故能保持整个 $F_2$，包括其两分量间的黏合。

保留 $L_2$，在每个奇素数处仅将 $F$ 替换为 $\phi(2(M\perp M))$。此处 $F$ 是正交直和项，因 $\nu^2$ 的不动投影分母整除四。这样拼成的新格与原格的相交商只在 $\nu^2=1$ 的空间中，正属第一类比较。对新格用撇号，则 $F'=2(M\perp M)$ 至等距。正负一本征格仍均为八倍配对、秩 $t$，且
\[
 |(Q')^*/Q'|=2^{4t},\qquad D_4=2^{(4t-4t)/2}=1 .
\]
前式由 $Q'$ 的本原正交补为 $\sqrt2$ 倍偶幺模格得到，后式为第四次幂扭模的标量缺陷。故旧记号的 $e=\log_2|(Q')^*/Q'|-4\operatorname{rk}K'=0$。当 $n$ 奇时，所有假设均符合[旧单元的交换 $E_8$ 因子定理](https://github.com/TheorySwampland/lin-pei-divisibility/blob/1cc20464ae1164c80eff1633dee8b6ab90a1737b/research/lin-pei-divisibility/work/order-eight-even-exceptional-factor.md)。当 $n\equiv2\bmod4$ 时用[偶参数的零黏合定理](https://github.com/TheorySwampland/lin-pei-divisibility/blob/1cc20464ae1164c80eff1633dee8b6ab90a1737b/research/lin-pei-divisibility/work/order-eight-even-zero-glue.md)。余下 $4\mid n$ 自动满足。由奇指数比较回传即得第三条。

上述第三条的关键是只替换 $F$。无需把整个八轮换因子从格中分出来，也无须在这一论证中假定本原四阶分量的任意奇指数替换都能回传模四结论。
