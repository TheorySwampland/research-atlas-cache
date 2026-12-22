# 九阶格作用的单素数比较

本次推导。设 $L$ 为秩 $24n$ 的正定偶幺模格，$g$ 为格 VOA $V_L$ 的型零九阶自同构，保持 Heisenberg 空间并在其上诱导九阶格等距 $\nu$。允许固定方向上的任意相位。记
\[
 F=L^{\nu^3},\qquad C=L\cap F_\mathbb Q^\perp,\qquad
 \chi_\nu=\Phi_1^r\Phi_3^s\Phi_9^t,\quad
 W=V_L^{\operatorname{orb}(g)}.
\]
这里 $W$ 用横截于电荷轴的规范支撑。$C$ 是秩 $6t$ 的纯九阶格。写 $P_L(j)=Z_{V_L}$。

**比较定理。** 设能在同一有理空间内找到 $\nu$ 稳定正定偶幺模格 $K$，满足
\[
 K_p=L_p\quad(p\ne7),\qquad
 K_7=F_7\perp C'_7,\quad C'_7\subset C\otimes\mathbb Q_7 ,
\]
下标指当地整格。若 $\nu^3$ 在 $K$ 上属于根系的 Weyl 群，则
\[
 \boxed{3\mid nD(W).}\tag{1}
\]
同样的结论对 $K$ 含有一份 $\nu$ 稳定 $E_6$ 根格时也成立。后文用该条件解决[前一单元的平衡情形](https://github.com/TheorySwampland/lin-pei-divisibility/blob/1cc20464ae1164c80eff1633dee8b6ab90a1737b/research/lin-pei-divisibility/work/order-nine-balanced-quadratic.md)在 $3\nmid n$ 时缺少的
\[
 \boxed{27\mid P_L(0).}\tag{2}
\]

## 为什么只改变七处

因为三在七处可逆，原格在七处也有上述分解，使用 $C_7$。写 $T=L\cap K$，则 $K/T$ 为有限七群，且 $\Phi_9(\nu)$ 在它上面为零。由[奇指数比较](odd-comparison.md#共同底代数)同一论证，取相容群提升，$W$ 是 $V_K^{B\rtimes\langle g'\rangle}$ 的横截全纯扩张，其中
\[
 B=\operatorname{Hom}(K/T,\mathbb C^\times),\qquad |g'|=9 ,
\]
且 $g'$ 诱导 $\nu$。从四群改为九阶群时，匹配提升之间仍只差相位群，取 Sylow 三群给出相容同态。两边的格 VOA 的电模交集只来自 $V_T$，因为 $L/T,K/T$ 在判别群中互不相交，且 $V_T$ 在共同底代数上仍是沿阿贝尔群的特征做的简单流扩张。原横截扩张在扭双模型中的非单位次数都支撑在九阶子群的共轭中，与正规七群不交，其单位次数在商群表示里只有一份真空。这就是[换格后的横截性](odd-comparison.md#换到另一格以后仍横截)所需的全部论证。

对这个半直积用[按像子群归纳](orbifold-induction.md)，取 $p=3$。若检验子群的阶不被九整除，已由[三阶 Sylow 定理](three-group.md)得到所需结果。若其阶被九整除，则经共轭后它含给定九阶子群，正规 $3'$ 子群若存在必在 $B$ 内且由 $\nu$ 稳定。但 $B[7]$ 中每个非零稳定子空间的维数至少三。因为 $\Phi_9$ 是自身的倒数多项式，而七模九的乘法阶是三，故模七的每个不可约因子均三次。一个非平凡且至多二生成的七群不可能满足这个条件。因此只有纯九阶子群要检验。

## 两类可用格

对纯九阶子群，需考察 $V_K$ 的实际型零循环 orbifold。若 $\nu^3$ 是 Weyl 元，则 $(g')^3$ 为内自同构，因为 Weyl 元可由一级根电流的零模实现，两种提升之差为格特征。因此 $(g')^3$ 共轭到环面中的特征。对它作的三阶 orbifold $Y$ 仍是格 VOA，理由和[对合邻格](klein.md#格作用和横截条件)相同。即不动代数是指数三子格的格 VOA，全奇异陪集扩张由对应叠格实现。

在 $V_K^{\langle g'\rangle}$ 的双曲循环标号中，$Y$ 的支撑为
\[
 3\mathbb Z/9\ \oplus\ 3\mathbb Z/9 .
\]
这由[子群限制公式](orbifold-character.md#同时构造子群扩张)可知。九阶磁荷轴与它相交于阶三子群 $3\mathbb Z/9\oplus0$。相应子代数是 $Y$ 的某个三阶不动代数，给定九阶磁性扩张就是其另一个全纯扩张。故由[三阶 Sylow 定理](three-group.md)得 (1)。同一个论证也处理原始九阶自同构在格上阶小于九的情形。

若 $\nu$ 保持 $E_6$ 根子格，则提升在一级 $E_6$ 电流上为内自同构，因为图自同构群阶二。共轭到环面后，根格中的格态按阶至多九的特征变换。相应核格的行列式整除 $3\cdot9^2$，故不可能所有配对都被三整除，因为秩为六。核格 VOA 在不动代数内，给出整电荷电流。由[电流迹公式](index.md)，选择三进单位配对就给出 $3\mid D$。这证明第二个充分条件。

## 用一条 $E_6$ 线的另一种证明

先给出平衡族的单独解法，它不需要圆分域的类数。设 $C_3$ 含一个非零的 $\nu$ 稳定幺模正交直和项。置 $E=\mathbb Q(\zeta)$，$\zeta=\mathrm e(1/9)$，$E^+=\mathbb Q(\zeta+\bar\zeta)$。让 $\zeta$ 经 $\nu$ 作用，故 $C$ 是整数环 $\mathcal O_E$ 的模。在 $C_\mathbb Q$ 上取唯一 Hermitian 型 $H$ 满足
\[
 \operatorname{Tr}_{E/\mathbb Q}(aH(x,y))=(ax,y)\qquad(a\in E).
\]
存在唯一性来自迹配对非退化，Hermitian 性质来自 $\nu$ 是等距。每个无穷处正定，因为有理迹型正定。取 $B=E_6$ 格的一种纯九阶作用。具体地，取三份 $A_2$，用基本权的对角陪集作指数三扩张，令 $\nu_B(x,y,z)=(cz,x,y)$，$c$ 为 $A_2$ 的三阶 Coxeter 元。若 $\lambda=(2,-1,-1)/3$，则 $\gamma=(\lambda,\lambda,\lambda)$ 是平方长二的向量，且 $\nu_B\gamma-\gamma$ 是第一份中的根。这一向量的轨道生成三份 $A_2$，所以 $\gamma$ 的轨道生成整个扩张。它是由根生成、连通且行列式三的秩六偶格，即 $E_6$。又 $\nu_B^3$ 的两个非平凡三次本征值各三次，$\nu_B$ 是纯九阶。故 $B=\mathcal O_E\gamma$。记 $\beta=H_B(\gamma,\gamma)$。

三处为全分歧，令 $\pi=\zeta-\bar\zeta$，它是素元且 $\bar\pi=-\pi$。迹对偶理想为 $\pi^{-9}\mathcal O_{E,3}$，由单生成整环的不同理想公式或 $\Phi_9'(\zeta)=9\zeta^8/(\zeta^3-1)$ 即得。令 $A=\pi^9 H$。于是 $A$ 在 $C_3$ 上整且斜 Hermitian。一个格在普通配对下的对偶就是它对 $A$ 的整对偶，因格保持所有整数环作用。故在指定的幺模项上有 $y,z$ 使 $A(y,z)$ 为单位，且 $t\ge2$，因为模 $\pi$ 的配对交替。另有 $v_\pi(\pi^9\beta)=1$，由 $B$ 判别式为三及剩余域阶为三可知。

可取三进整数环 $\mathcal O_{E^+,3}$ 中的 $a$ 满足
\[
 A(y+a\pi z,y+a\pi z)/\pi=\pi^8\beta.
\]
确实左边为整二次式，一次系数为 $-A(y,z)-\overline{A(y,z)}$，是单位，二次系数在极大理想中。这里斜自配对总可被 $\pi$ 整除。用 Hensel 引理即得解。因此在三处有等变的 $B$ 嵌入。

在每个异于三的有限处，两格的普通配对都幺模。对 $C$ 这是因为 $\nu^3$ 的三阶投影在这些素数处整。二次扩张 $E/E^+$ 在这些地方不分歧或分裂，$H$ 幺模且 $\beta$ 为单位。当地可表示每个单位。在不分歧非分裂处，先在剩余域取非零自配对，再用单位范数的满射性调整。此满射由有限域范数及逐次提升时的剩余域迹满射得到，含二处。分裂时直接配对两份对偶格。各实处显然可表示 $\beta$。

应用[数域上的 Hasse–Minkowski 原理](https://backoffice.biblio.ugent.be/download/3824342/4336570#page=46)于 $E^+$ 上二次型 $H(x,x)-\beta z^2$，得 $H(x,x)=\beta$ 的有理解，因为正定性排除非零解的 $z$ 为零。特殊酉群在每个当地的这一非零范数集合上传递。由 Witt 延拓先取酉变换，再在目标向量的非退化正交补中取一条非各向同性线，用范数一的标量调整行列式。分裂处就是 $\operatorname{SL}_t$ 作用在配对固定非零的一对向量和余向量上，也传递。

由于七在 $E$ 中的剩余次数为三，在 $E/E^+$ 中分裂，七处的特殊酉群为非紧的 $\operatorname{SL}_t$。该群在 $E^+$ 上绝对概单且单连通，$t\ge2$。由[强逼近定理，Rapinchuk 定理 2.3](https://arxiv.org/pdf/1207.4425#page=12)，群的有理点在去掉无穷与七处的有限阿代尔群中稠密。将原有理解送入各地 $C$ 的条件是开条件，在几乎所有地方直接取整格稳定子，故可做到 $x\in C[1/7]$。在七处选一份与原来等距的整格 $C'_7$ 包含 $x$，由上述局部传递性即可。它仍由 $\nu$ 保持。与其余各处的旧格拼接就得到所需 $K$，$\mathcal O_E x$ 给出其中所需的 $E_6$，证明 (1)。

## 平衡族的整除

在前一单元的记号中，平衡族满足 $r=s=8a$、$t=r+4c$、$n=3a+c$、$c>0$，固定格为 $J(9)$，$J$ 偶幺模。由[正则部分的分裂](https://github.com/TheorySwampland/lin-pei-divisibility/blob/1cc20464ae1164c80eff1633dee8b6ab90a1737b/research/lin-pei-divisibility/work/order-nine-balanced-quadratic.md#local-splitting-and-shift)，$L_3$ 是秩 $r$ 的自由 $\mathbb Z_3[C_9]$ 部分和纯 $\Phi_9$ 部分的幺模正交直和，后者的圆分秩为 $4c$，必包含于 $C_3$。故上节适用。对 $3\nmid n$，由同一旧稿的 $9D(W)\equiv P_L(0)\bmod27$ 得到 (2)。因此原来只知模九的陪伴格比较在这里也给出所缺的模二十七消失。
