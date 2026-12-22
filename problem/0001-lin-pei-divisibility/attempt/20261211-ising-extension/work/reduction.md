# 把普遍命题归约到平方自由的除数

本次推导。以下“合格”均指[原题](../../../problem.md)给定的类别，不加幺正性。记 $c(V)=24n$，$D(V)=\dim V_n$。取任意无界集合
\[
S\subseteq \{N>0:N\equiv2\pmod4,\ 3\nmid N\}.
\]

**定理。** 以下三个全称命题等价。

1. 对所有合格 $V$，有 $12\mid nD(V)$。
2. 对所有合格 $V$，有 $12\mid n D(V)^2$。
3. 仅在 $N\in S$，对所有参数为 $N$ 的合格 $V$，有 $6\mid D(V)$。

第二项中可将平方换成任意正次幂。第三项还可只检查下文的带指定张量因子的情形。特别可取 $N=2\cdot 7^r$，甚至只取任意稀疏的无穷子列。

这里第二项是[上一单元所选亏格二量](https://github.com/TheorySwampland/lin-pei-divisibility/blob/edd7239f8a61783a03d6cfcba003655f43e8bae1/research/lin-pei-divisibility-3/work/genus-two-selected-integrality.md) $\mathcal T_2=nD^2/12$ 的普遍整性。对固定 $V$，它在 $n$ 奇、$D\equiv2\bmod4$ 时检测不到二进缺陷。定理的关键在于换到同一类别的另一个对象上检测。尚未证明第二或第三项。

## 两个常数项恒等式

设 $f=Z_V=P(j)$。由 Zhu 模不变性，真空平移为整数且只有一个不可约模，故 $T=1$ 且 $S=1$，对 $j$ 的多项式性随之成立。由 $j=q^{-1}+744+\cdots$ 逐项减去首项得 $P\in\mathbb Z[j]$。记 $\mathrm{CT}=[q^0]$。对任意正整数 $k$，
\[
0=\mathrm{CT}\big(q\,d(j^k)/dq\big)=-k\,\mathrm{CT}\big(j^k E_6/E_4\big).
\]
先在特征零消去 $k$，再用 $E_4,E_6\equiv1\bmod24$ 得 $24\mid\mathrm{CT}(j^k)$。因而
\[
D(V)\equiv P(0)\pmod{24},\qquad
D(V\otimes W)\equiv D(V)D(W)\pmod{24}. \tag{1}
\]
张量积的参数相加。[Zhu 模性在本题的适用范围](https://arxiv.org/html/math/0201318)也见[以往的特征标论证](../../20261205-marked-isogeny-trace/work/virtual-character.md)。

对 $\ell=2,3$，令 $B_\ell(V)$ 为 $V^{\otimes\ell}$ 的循环置换 orbifold，取磁性扩张。其参数为 $\ell n$。这是实际的合格 VOA，理由如下。

* 任何非单位幂都是全长循环。按 [Barron–Dong–Mason](https://arxiv.org/html/math/9803118) 的置换扭模等价和扭能量公式，唯一扭模在 $V_r$ 上的共形权是 $r/\ell+n(\ell^2-1)/\ell$。特别其最低权为正且属于 $\ell^{-1}\mathbb Z$，故型为零。
* 非平凡未扭特征空间也有正最低权，因为真空固定。[van Ekeren–Möller–Scheithauer，定理 5.13、5.16](https://arxiv.org/html/1507.08142v3#S5) 的正性与全纯性假设在此满足。在双曲平面的标准标号中，取自正交直线 $\{(i,0)\}$。对 $i\ne0$，配对 $ij/\ell$ 表明扭模中整权部分恰为所选分量。
* 未扭不变部分的特征标是 $(f^\ell+(\ell-1)f(\ell\tau))/\ell$。每个非平凡扭模中权 $\ell n$ 的部分正是 $V_n$，全部进入扩张。合并得精确等式
\[
\ell D(B_\ell(V))=\mathrm{CT}(f^\ell)+(\ell^2-1)D(V).\tag{2}
\]

特别地，记 $D=D(V)$，由 (1) 和 (2) 得
\[
D(B_2(V))\equiv \frac{D^2+3D}{2}\pmod {12}.\tag{3}
\]
分子必为偶数，约去 2 前的同余模数为 24。

## 如何检测奇参数的第二个因子二

如果 $4\nmid nD$，存在参数 $m\equiv2\bmod4$ 且临界维数为奇数的实际对象 $X$。

| 失败类型 | $X$ | $m$ | 奇性的理由 |
| --- | --- | --- | --- |
| $n\equiv2\bmod4$ | $V$ | $n$ | $D$ 已是奇数 |
| $n$ 奇且 $D$ 奇 | $V\otimes V$ | $2n$ | (1) |
| $n$ 奇且 $D\equiv2\bmod4$ | $B_2(V)$ | $2n$ | (3) 中 $D/2$ 与 $D+3$ 都是奇数 |

所以只要普遍能证 $12\mid nD^2$，就不可能有二进失败。三进部分由 $3\mid nD^2\implies3\mid nD$ 直接得到。这已证明前两项等价，且无需下述固定因子。

## 把失败传到每个充分大的目标参数

需要两个实际对象 $U_2,U_3$，其参数分别为 4 和 3，满足 $2\nmid D(U_2)$、$3\nmid D(U_3)$。这也由[同题虚特征标结论](../../20261205-marked-isogeny-trace/work/virtual-character.md)中的常数 3 与 4 推出。这里给出固定选择，便于限制测试范围。

取 $A$ 为中心荷 24、权一代数 $A_{1,4}^{12}$ 的强有理全纯 VOA，见 [Möller–Scheithauer，附表 2 的 D1f 及实现结果](https://arxiv.org/html/2005.12248v2#A1.T2)。于是
\[
Z_A=j-708=q^{-1}+36+196884q+21493760q^2+\cdots.
\]
取 $U_2=B_2(B_2(A))$。式 (3) 先给 $D(B_2(A))\equiv 6\bmod12$，再给 $D(U_2)$ 为奇数。取 $U_3=B_3(A)$，由 (2)
\[
D(U_3)=\frac{36^3+8\cdot36}{3}+72\cdot196884+21493760\equiv 2\pmod3.
\]
这两个例子的作用仅是使不同中心荷之间的传递保持相应素数处的单位。

假设二进失败，取上表 $X$。每个 $N\in S$ 且 $N>m$ 都有实际对象
\[
X\otimes U_2^{\otimes (N-m)/4}
\]
在参数 $N$ 保持临界维数为奇数。假设三进失败，则 $3\nmid nD$。对任意 $N\in S$ 且 $N>2n$，存在 $a=1$ 或 $2$ 使 $an\equiv N\bmod3$。由 (1)，
\[
V^{\otimes a}\otimes U_3^{\otimes (N-an)/3}
\]
在参数 $N$ 的临界维数仍不被三整除。两种情况均否定第三项。反向蕴含是直接的，因为这些 $N$ 处 $12/\gcd(12,N)=6$。正次幂版本同理。

**更窄的测试范围。** 对于任意趋于无穷的函数 $b(N)$，只需分别在
\[
Y\otimes U_p^{\otimes k},\qquad c(Y)=24m,\quad
m\le b(N),\quad N=m+k\cdot c(U_p)/24,\quad k\ge1
\]
上验证 $p\mid D$，其中 $p=2,3$。反例的 $Y$ 只取上面有限个固定对象，因此不受这个渐近限制。这里的 $Y$ 仍任意，固定因子并未消除未知的整除约束。若仅有适用于某个子类的二次量整性定理，必须另外检查其适用对象是否包含所需的张量及置换扩张。
