# 任意循环格作用的临界偶性

本次推导。轨道符号、二次矩及分圆域换格已由另一位研究智能体复核。**定理。** 设 $V_L$ 是秩 $24n$ 的正定偶幺模格 VOA，有限群 $\Gamma\le\operatorname{Aut}(V_L)$ 的 Sylow 二子群为循环群。则每个 $V_L^\Gamma$ 的同共形强有理全纯扩张 $X$ 均满足
\[
 \boxed{2\mid D(X).}\tag{1}
\]
此类群[总是可解](cyclic-sylow.md)。特别地，当 $n$ 偶且 $\Gamma$ 循环时，由[三处证明](cyclic-three.md)同时得到原题。这里的偶性在 $4\mid n$ 时也成立。

## 一般全纯种子的公式

先设 $V$ 为原题的任意全纯 VOA，$g$ 为型零自同构，阶 $N=2^a$，$a\ge1$，非平凡扭模均有正最低权。置 $z=g^{N/2}$，写 $m_j$ 为 $V_n$ 上特征值 $\mathrm e(j/N)$ 的重数。对规范循环 orbifold $X$ 有
\[
 \boxed{\quad D(X)\equiv \frac6N\sum_{j\bmod N}j^2m_j\pmod2 .\quad}\tag{2}
\]
确实，记双曲标号 $(i,j)$ 所在模的临界维数为 $x_{ij}$。反变对偶给 $x_{ij}=x_{-i,-j}$。磁荷轴上只剩 $x_{00}+x_{N/2,0}$ 模二。另一方面
\[
 D(V)+\dim V(z)_n\equiv x_{00}+x_{N/2,0}+x_{0,N/2}+x_{N/2,N/2}\pmod2
\]
为零模二，由[对合临界迹](critical-sign.md)即得。再用[二次矩的下一位](kummer.md)式 (1) 得 (2)。特别地分式是整数，且求平方时可任选整代表。

## 所需的本原分量

由[模二轨道定理](orbifold-local.md)，当 Sylow 二子群循环时所有混合标签的模二贡献消失。对纯二子群按阶数归纳。种子及阶二、四的偶性已经由[格对合定理](klein-residue.md)及[先前四阶定理](https://github.com/TheorySwampland/lin-pei-divisibility/blob/1cc20464ae1164c80eff1633dee8b6ab90a1737b/research/lin-pei-divisibility/work/even-charge-orbit.md#completion-of-the-order-four-lattice-case)给出。

设 $N\ge8$，内共轭使 $g$ 保持 Heisenberg 空间，诱导 $\nu$。若 $g^{N/2}$ 是内自同构，先作此对合的 orbifold 得新格。相对于原不动代数该格的支撑是 $(N/2)\mathbb Z/N\oplus 2\mathbb Z/N$，与原磁荷轴的交给出新格的循环 $N/2$ 阶不动代数，所以由归纳完成。特别处理了格作用阶小于 $N$ 的情形。

否则对 $C=L\cap\ker(1+\nu^{N/2})$ 用[本原分圆格定理](dyadic-cyclotomic.md)。模二下任意等变奇指数比较都能回传结论。确切地说，按[共同底的横截性论证](odd-comparison.md#共同底代数)，换格后有奇阶相位群与循环 $N$ 阶群的半直积，仍有横截扩张。所有二子群共轭于循环子群，真子群由归纳，完整子群就是匹配的循环提升。只用[模二轨道定理](orbifold-local.md)即可，无须模四的混合项分析。于是第一种情形可先换格再按内自同构降阶，第二种只需处理
\[
 C\simeq\sqrt2 E_8^{\perp Nt/16},\qquad
 t=\operatorname{rk}C/(N/2)\ \text{为正偶数}.\tag{3}
\]
以下重新用 $L,g$ 表示已换格的对象。

## 轨道平方和

因 $(x,\nu^{N/2}x)$ 总为偶数，标准提升的 $N$ 次方为一，故可写
\[
 g=\hat\nu\,\exp(2\pi i v_0/N),\qquad v\in L^\nu .
\]
这里先作环面共轭消去非固定方向。设 $x\in L$ 的 $\nu$ 轨道长度为 $d$。标准提升的 $d$ 次方在 $e^x$ 上给符号 $(-1)^{\delta_x}$，其中
\[
 \delta_x\equiv (x,\nu^{d/2}x)\pmod2\quad(d\text{ 偶}),\qquad
 \delta_x=0\quad(d=1).
\]
这是因为将轨道格态按顺序相乘，所得向量为固定动量的格态，标准提升固定它。循环换位产生的交换符号只有中间项留存。特别 $d=N$ 时 $\delta_x=0$。

取振子空间的一条齐次本征线，指数代表为 $b$。则此线与轨道动量的张量积给 $d$ 个本征指数，代表可取
\[
 c+\ell N/d,\quad 0\le\ell<d,\qquad
 c=b+(v,x)+\delta_x N/(2d).
\]
写 $u=b+(v,x)$。直接求和得
\[
 \frac6N\sum_{\ell=0}^{d-1}(c+\ell N/d)^2
   \equiv\frac{6d}N u^2+\mathbf1_{d=N}
        +\delta_x\mathbf1_{d=N/2}\pmod{2\mathbb Z}.\tag{4}
\]
确切地说，除 $6dc^2/N$ 外有 $6c(d-1)$ 和 $(N/d)(d-1)(2d-1)$，前者偶，后者只有满长轨道时奇。$c^2-u^2$ 的贡献为 $6\delta_x u+3\delta_x N/(2d)$。各轨道中的分数项是在全部求和后才证整。

看后两个指示项。反号动量轨道保持长度及符号。如 $-x$ 在同一个非零轨道里，则必有 $\nu^{d/2}x=-x$，故符号为正。于是符号修正的总数为偶。满长轨道的奇性只来自 $C$ 中非零向量，每个这样的向量都有满长轨道。按半范数的计数级数为
\[
 \frac{\Theta_C-1}{N}
 =\frac{E_4(2\tau)^{Nt/16}-1}{N}\equiv0\pmod2.
\]
因为 $E_4\equiv1\bmod16$，且 $v_2(16\cdot Nt/16)\ge a+1$，逐次平方即可。故 (4) 的两个指示项在乘振子维数后仍然不给贡献。

## 振子与位移

(4) 首项等于每条动量与振子本征线逐一计算 $6(b+(v,x))^2/N$。交叉项因动量反号为零。记 $\nu$ 在 $L_\mathbb C$ 上的所有指数为 $a_i$，含重数，置 $A_j=\sum_i a_i^j$。对振子单项式取加法的指数代表 $b$，将振子空间中 $b^2$ 的迹除以未加权的振子维数级数，得到
\[
 A_2\sum_{\ell>0}\frac{q^\ell}{(1-q^\ell)^2}
   +A_1^2\left(\sum_{\ell>0}\frac{q^\ell}{1-q^\ell}\right)^2 .
\]
可对每个因子 $(1-e^{a_i x}q^\ell)^{-1}$ 作对数求导两次，再加上一阶导数的平方得到。$A_1$ 被 $N/2$ 整除。$A_2$ 被 $N$ 整除，因为每个本原 $2^j$ 阶轨道内，奇数剩余类的平方和被 $2^{j-1}$ 整除，由全部平方和减去偶数项即得。还须乘 $(N/2^j)^2$，而最高的 $j=a$ 有偶数份。故振子项乘 $6/N$ 后系数均为偶数。

各动量的平方电荷连同振子重数给出的临界项为
\[
 \frac6N\operatorname{Tr}_{(V_L)_n}v_0^2
    =\frac{(v,v)}{2N}\operatorname{CT}(E_2 Z_{V_L}) .
\]
右侧常数项是二十四的倍数，用[电流迹公式](index.md)取任意配对为一的整电流对，利用相反电荷等重即可。又
\[
 N/4\mid(v,v)/2.
\]
事实上由型零，该半范数与振子真空能量乘 $N^2$ 之和为零模 $N$。一份本原 $m=2^j$ 分量的振子真空能量为
\[
 \frac14\sum_{\substack{1\le l<m\\l\ \mathrm{odd}}}
       \frac lm\Big(1-\frac lm\Big)=\frac{m^2+2}{48m}.
\]
这是[格扭模振子公式](https://arxiv.org/pdf/1803.03702#page=8)和等差数列求和。乘 $N^2$ 后二进赋值为 $2a-j-3$，$j=a$ 时份数还是偶数，故总和在 $(N/4)\mathbb Z_2$ 中。这就证明位移项为偶整数。代回 (4)、(2) 得到 (1)。
