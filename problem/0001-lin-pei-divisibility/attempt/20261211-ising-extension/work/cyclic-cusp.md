# 半平移的尖点比较

本次推导。设 $V$ 是满足原题的任意 VOA，$g$ 为阶 $M=2^b$ 的型零自同构，非平凡扭模最低权正。$X$ 与 $Y$ 分别来自 $\langle g\rangle$ 与 $\langle g^2\rangle$ 的规范 orbifold。写
\[
 F(a,c)=F(g^a,g^c),\qquad
 O=\sum_{a\bmod M,\ a\ \mathrm{odd}}\dim V(g^a)_n.
\]
假设 $4\mid M$，并且对所有奇数 $c$ 都有
\[
 F(0,c;\tau+1/2)=-F(0,c;\tau).\tag{1}
\]
则
\[
 \boxed{D(X)=D(Y)/2+3O/4,\qquad 16\mid O.}\tag{2}
\]
这里只用到了插入迹的支撑，无须格实现。若再有 $F(0,c;\tau+1/4)$ 均为同一常数倍的 $F(0,c;\tau)$，可进一步核出其余尖点的关系，但 (2) 不需要四分之一平移。

## 原始对

在[交换对公式](orbifold-character.md)中，$a,c$ 全偶的部分恰为 $Z_Y/2$。其余部分按 $a$ 的二进赋值划分。若 $a$ 奇，在临界分次上只有平凡电荷标号，故对 $c$ 全求和再取常数项为 $MO$。

设 $a$ 偶、$c$ 奇，取 $a$ 为 $0,\ldots,M-1$ 内偶代表。可先把 $c$ 取成与 $a$ 互素的整数，例如用中国剩余定理避开 $a$ 的奇素因子。对 $a=0$ 直接用 (1)，常数项为零。对非零 $a$ 取矩阵
\[
 \gamma=\begin{pmatrix}l&m\\a&c\end{pmatrix}\in\mathrm{SL}_2(\mathbb Z),
 \qquad F(a,c)=F(0,1)|\gamma .
\]
用 (1) 把左侧的基变换矩阵换为
\[
 \begin{pmatrix}1&1/2\\0&1\end{pmatrix}\gamma
 =\begin{pmatrix}l+a/2&m+c/2\\a&c\end{pmatrix}
\]
须添负号。新第一列两项的最大公因子为 $e=1$ 或 $2$，依 $4\mid a$ 或 $a\equiv2\bmod4$ 而定。把第一列除以 $e$ 后补成整矩阵 $\gamma'$，行列式为一。原有理矩阵即 $\gamma'$ 右乘对角元为 $e,e^{-1}$ 的一个上三角矩阵。右乘只将 Fourier 展开中的 $\tau$ 换成 $e^2\tau$ 加一常数，不改常数项。因此
\[
 \operatorname{CT}F(a,c)=-\operatorname{CT}F(a/e,c')
\]
其中 $c'$ 为 $\gamma'$ 的右下元。

若 $4\mid a$，则 $c'\equiv c+a/2\bmod a$，由求 $l+a/2$ 的模 $a$ 逆即得。$c'$ 只在模 $\gcd(a,M)$ 下影响常数项，因为右乘整平移不改常数项。故对所有奇数 $c$ 求和恰为零。这里无需要求同一个整数 $a$ 与每个原始代表 $c$ 互素，平移 $a/2$ 模 $\gcd(a,M)$ 是原来全体奇数余类上的置换。

若 $a\equiv2\bmod4$，则 $a/2$ 为奇数，右侧常数项与 $c'$ 的选择无关，恰为 $-\dim V(g^{a/2})_n$。现在有一处代表的歧义。可以把 $a$ 换成 $a+M$，仍有同一左侧及同一论证，所以相差 $M/2$ 的两个奇扭幂的临界维数相同。故对这类 $a$ 求和时，每个 $a/2$ 对应的一对只取一次，所得为 $-O/2$。再对 $M/2$ 个奇数 $c$ 求和，共得 $-MO/4$。与 $MO$ 合并即得 (2) 中的等式。

## 对合留下的因子

按[八阶塔中同一支撑计算](https://github.com/TheorySwampland/lin-pei-divisibility/blob/1cc20464ae1164c80eff1633dee8b6ab90a1737b/research/lin-pei-divisibility/work/lattice-order-eight.md#canonical-sector-and-intermediate-involution)，$Y$ 对应标号为 $(2a,0)$ 和 $(2a,M/2)$。以后一列为负号给一个型零对合，整权扭模是所有 $(2a+1,0)$ 的和，临界维数恰为 $O$，其 orbifold 为 $X$。这由两条支撑的交取正交商直接得到。故[对合插入与扭迹](critical-sign.md)给
\[
 2D(X)\equiv D(Y)+3O\pmod{24}.
\]
代入已经证明的等式有 $3O/2\equiv0\bmod24$，即 $16\mid O$。

## 奇参数极值格的准确缺口

对[全为偶幺模正则轮换](cyclic-shape.md#四阶余部)的情形，$n$ 奇。取 $M=N=2^a$，$a\ge4$。写 $X_i$ 为 $g^{2^i}$ 的循环 orbifold，$O_i$ 为对它的奇扭幂取全体临界维数之和。未扭插入 $g^c$，$c$ 奇，动量只在 $K=L^\nu$ 中。其半范数被四整除，因 $K_2$ 是不小于四倍的偶幺模型的正交和。振子分母的每个周期亦被四整除。对 $g^{2c}$，不动格为 $L^{\nu^2}$，每个轮换变成两个半长轮换。配对因此仍为至少两倍的偶幺模型，半范数为偶，振子的每个周期亦为偶。移位只改变各固定动量的相位。故这两个生成元的插入迹分别只在指数 $-n\bmod4$ 和 $-n\bmod2$ 有支撑，均满足 (1)。得到
\[
 \begin{aligned}
 16\mid O_0,\quad 16\mid O_1,\qquad
 D(X_0)&=\tfrac12D(X_1)+\tfrac34O_0\\
       &=\tfrac14D(X_2)+\tfrac38O_1+\tfrac34O_0 .
 \end{aligned}
\]
特别地因[循环临界偶性](cyclic-parity.md)有
\[
 4\mid D(X_1),\quad 8\mid D(X_2),\qquad
 \boxed{\ 4\mid D(X_0)\quad\Longleftrightarrow\quad
     \frac{D(X_2)}8\equiv\frac{O_1}{16}\pmod2.\ }\tag{3}
\]
这里不把 $O_1$ 为十六的倍数当作它为三十二的倍数。右侧是未消去的下一位。该归约不对 $w=1$ 的另一类假设两次半平移。
