# 临界表示的 Dynkin 指数

本次推导。沿用[原题](../../../problem.md)的假设。写 $Z_V=P(j)$，$a=P(0)$，$D=\dim V_n$。临界迹不仅给出单因子级别 $k$ 的旧约束 $24\mid kD$，还给出按李代数类型变化的同余。下表给出一组无需知道临界表示分解的除数。

| 简单李代数 $\mathfrak g\subseteq V_1$ | $b$ | 必要条件 $12b\mid ka$ |
| --- | ---: | --- |
| $F_4$ | 6 | $72\mid ka$ |
| $E_6,E_7$ | 12 | $144\mid ka$ |
| $E_8$ | 60 | $720\mid ka$ |
| 其他类型 | 2 | $24\mid ka$ |

这里 $k$ 是限制到 $\mathfrak g$ 的级别，长根平方长为 2。允许任意简单子代数，包含对角嵌入。特别地，$E_6,E_7,E_8$ 在 $k\mid12$ 时各自已给出 $12\mid D$。多个子代数所得除数 $12b/\gcd(12b,k)$ 可取最小公倍数，再与 24 取最大公约数得到 $D$ 的除数。没有断言这些同余对所有条件都是最优的。

## 从物理迹到多项式常数项

对 $\mathfrak g$ 的有限维模 $M$ 记 $I(M)$ 为二次 Dynkin 指数，即迹形式相对于上述规范形式的倍数。记 $H$ 为长根的余根，则 $I(M)=\operatorname{Tr}_M H^2/2$。从 [Dong–Mason 的 Zhu 递推式与模性](https://arxiv.org/html/math/0201318) 或[旧单元已复核的式 (1)](https://github.com/TheorySwampland/lin-pei-divisibility/blob/1cc20464ae1164c80eff1633dee8b6ab90a1737b/research/lin-pei-divisibility/work/voa-route.md) 有
\[
12 I(V_n)=k\,\mathrm{CT}(E_2 P(j)),\qquad
E_2=1-24\sum_{r\ge1}\sigma_1(r)q^r .\tag{1}
\]
具体地，$H_1H=2k\mathbf1$，$H[-1]H$ 的迹为全水平弱全纯权二模形式，常数项为零。递推中 $-E_2^{\rm Zhu}=E_2/12$，这就给出上式。这里使用的是权一态的一阶乘积所定形式。$V_n$ 上不变对称型的作用使所有这些零模斜自伴。级别为正整数见 [Dong–Mason 的可积性定理](https://arxiv.org/abs/math/0601569)。

对 $\theta=q\,d/dq$，Ramanujan 恒等式给出
\[
E_2-\frac {E_6}{E_4}=3\frac{\theta E_4}{E_4}\in720q\mathbb Z[[q]].
\]
又 $\theta j^r=-r j^r E_6/E_4$，故对 $r>0$，$\mathrm{CT}(j^r E_6/E_4)=0$。因此
\[
\mathrm{CT}(E_2 P(j))\equiv a\pmod {720},\qquad
\boxed{\,ka\equiv 12 I(V_n)\pmod {720k}\,}.\tag{2}
\]
只要 $b\mid I(V_n)$ 且 $b\mid60$ 即得表中必要条件。将上式中的 $a$ 换为 $D$ 时，只能使用 $D\equiv a\bmod24$ 或另行控制低权贡献。比如 $72\mid ka$ 一般不能推出 $72\mid kD$。

## 迹形式的除数

对所有类型，将正交表示限制到长根的 $\mathfrak{sl}_2$，最高权 $l$ 的不可约表示指数为 $\binom{l+2}3$。偶 $l$ 时此数为偶数，奇 $l$ 时不变型交替，故其重数为偶数。因此 $2\mid I(V_n)$。一般表示的 Dynkin 指数公因子见[指数表，§4，第 8 页](https://ems.press/content/serial-article-files/26143#page=8)。在 $F_4,E_7,E_8$ 三种类型下分别为 $6,12,60$，与长余根迹除以二的规范一致。以下补出 $E_6$ 的自对偶改进，普通表示的公因子仅为 6。

在 $E_6$ 中，用链 $1,3,4,5,6$ 且 $2$ 接 $4$ 的编号，令 $\omega_i$ 为基本权，$W$ 为 Weyl 群。每个非零权的轨道以支配权 $\lambda=\sum m_i\omega_i$ 表示，支撑记为 $J=\{i:m_i>0\}$。该轨道对指数的贡献为
\[
I_\lambda=\frac{|W\lambda|\,(\lambda,\lambda)}6.
\]
这是对轨道上的秩一二次型求和，由反射表示的不可约性取迹得到。每个轨道重数在轨道上恒定。自对偶性又使相反轨道的重数相同。

下面列出所需的全部算术。轨道长度为 $51840/|W_{J^c}|$，随 $J$ 扩大按整倍数增长。由 $E_6$ Cartan 矩阵的逆，权的平方长属于 $\frac23\mathbb Z$。$\omega_2,\omega_4$ 属于偶根格，$\omega_1^2=\omega_6^2=4/3$，$(\omega_1,\omega_6)=2/3$。

* $J$ 含 $3$ 或 $5$ 时，轨道长度为 $216$ 的倍数，因删去该节点留下 $A_1+A_4$。于是 $12\mid I_\lambda$。
* $J\subseteq\{2,4\}$ 时，删去单点 $2,4$ 分别剩 $A_5$ 和 $A_2+A_1+A_2$，轨道长度分别为 $72,720$。平方长为偶数，结论成立。
* $J$ 同时含 $\{1,6\}$ 中一点与 $\{2,4\}$ 中一点时，按对称性只需检查删去 $1,2$ 和删去 $1,4$。剩下 $A_4$ 和 $A_1+A_1+A_2$，给出 $432,2160$，二者均被 108 整除。
* $J=\{1,6\}$ 时，轨道长度 $270$，平方长为 $\frac43(m_1^2+m_1m_6+m_6^2)$，乘积被 72 整除。
* 单点 $1$ 或 $6$ 留下 $D_5$，轨道长度为 27，指数为 $6m_i^2$。最长元的负号对换这两个节点，故这两个轨道成对出现，合计被 12 整除。

因此每个自对偶 $E_6$ 表示的指数均被 12 整除。对 $V_n$ 应用 (2) 即证。

## 剩余情况

若[归约](reduction.md)中的参数 $N\equiv2,10\bmod12$ 发生失败，则相应素数 $p=2$ 或 $3$ 不整除 $a$。上表迫使每个出现的例外子代数满足
\[
\begin{array}{c|cc}
 &p=2 &p=3\\ \hline
F_4 &8\mid k&9\mid k\\
E_6,E_7,E_8&16\mid k&9\mid k
\end{array}
\]
普通级别约束只给 $8\mid k$ 或 $3\mid k$。对无可用简单子代数的对象，本节没有产生额外整除。
