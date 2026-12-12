# 循环自同构的型与临界表示的二次矩

本次推导。设 $V$ 满足[原题](../../../problem.md)。置
\[
 Z=Z_V=P(j),\quad D=\dim V_n,\qquad
 C=\operatorname{CT}(E_2 Z)
   =D-24\sum_{a=1}^{n}\sigma_1(a)\dim V_{n-a}.
\]
若 $g$ 是任意阶数 $N$ 的自同构，令 $m_j$ 是 $g$ 在 $V_n$ 上本征值 $\mathrm e(j/N)$ 的重数，$\mathrm e(x)=\exp(2\pi i x)$。其型 $t\bmod N$ 定义为 $N^2\rho_g\bmod N$，$\rho_g$ 为唯一不可约 $g$ 扭模最低权。则
\[
 \boxed{\displaystyle t C\equiv 6\sum_{j=0}^{N-1} j^2m_j\pmod N.}\tag{1}
\]
只需原题的假设，无需正的扭模最低权或连续对称性。作为对照，若 $g=\exp(2\pi i h_0/N)$ 来自真正的余特征，则右边模 $N$ 就是 $6\operatorname{Tr}_{V_n}h_0^2$，对应[电流迹公式](index.md)。这里证明的是没有指定电流时的同余。

## 直接应用

不变对称型给 $m_j=m_{N-j}$。因此对于偶数 $N$，$j=N/2$ 项乘六后也被 $N$ 整除。用 $C\equiv D\bmod24$，得到如下必要条件。

* 若 $N$ 偶且 $D$ 奇，则 $2\mid t$。若 $4\mid N$ 且 $D$ 奇，则 $4\mid t$。
* 若 $8\mid N$ 且 $4\mid t$，则
\[
 (t/4)D\equiv \tfrac12\dim(V_n)^{g^{N/2}=-1}\pmod2 .
\]
这里除以二的整数由相反本征值成对给出。
* 若 $3\mid N$ 且 $3\nmid D$，则 $3\mid t$。若 $9\mid N$ 且 $3\mid t$，则
\[
 (t/3)D\equiv \tfrac12\dim(V_n/V_n^{g^{N/3}})\pmod3 .
\]
* 当 $N\mid720$ 时，由[多项式常数项计算](index.md#从物理迹到多项式常数项)，(1) 中可把 $C$ 换成 $P(0)$。对更大的 $N$ 保留 $C$。

还可利用复核中提出的有理性推论。若 $V_n|_{\langle g\rangle}$ 的特征标有理，即所有幂在此级的迹都是有理数，则 $N\mid t C$。事实上每个本原 $d$ 次根的 Galois 轨道给出 $j=(N/d)r$，其中 $r$ 跑过模 $d$ 的单位。对所有 $r$ 的平方求和再按公因数容斥，由 $6\sum_{r=1}^m r^2=m(m+1)(2m+1)$ 知 $d\mid6\sum_{r\in(\mathbb Z/d)^\times}r^2$。因此该轨道对 (1) 右边的贡献为零。特别地，若 $N$ 是二的幂且 $D$ 奇，或 $N$ 是三的幂且 $3\nmid D$，在此有理性条件下只能是型零。

例如同时有阶四且型为奇数的自同构和阶三且型非零的自同构时，$12\mid D$。它们无须交换。另见[低阶的尖点方法](regular.md#an-obstruction-from-cyclic-type)，对一些阶数还给出临界扭迹本身的更强整除。这里的循环方法需要实际对称性，仍不涵盖原题全体。

## 有限模上的模变换

取代表 $0\le t<N$。用 [van Ekeren–Möller–Scheithauer，定理 5.13](https://arxiv.org/html/1507.08142v3#S5) 的规范写 $\chi_{i,j}$ 为 $V^{\langle g\rangle}$ 模的普通特征标。特别地 $\chi_{0,j}$ 计 $V$ 的 $g$ 本征空间。采用相反生成元约定也不改变 (1)。将第一下标从 $0,\dots,N-1$ 延拓到整数，按进位公式置
\[
 \chi_{i+N,j}=\chi_{i,j+2t},\qquad
 F(i,b)=\sum_{j\bmod N}\mathrm e(jb/N)\chi_{i,j}.
\]
则 $F(i,b+N)=F(i,b)$，$F(i+N,b)=\mathrm e(-2tb/N)F(i,b)$。由定理中的 $q_\Delta$ 和 $S$ 矩阵直接求和得
\[
 \begin{aligned}
 F(i,b)(\tau+1)&=\mathrm e(ti^2/N^2)F(i,b+i)(\tau),\\
 F(i,b)(-1/\tau)&=\mathrm e(-2tib/N^2)F(b,-i)(\tau).
 \end{aligned}\tag{2}
\]
先用标准代表，进位关系再给出任意整数的式子。$c(V)=24n$ 使真空平移在第一式中无附加相位。所有 $\chi_{i,j}$ 在 $q^{1/N^2}$ 的展开均为整系数，极部有限。

## 有限平坦挠点上的 Jacobi 截面

写 $q=\mathrm e(\tau)$，$w=\mathrm e(z)$，$z_{i,b}=(i\tau+b)/N$。只在这些挠点上定义 Jacobi 形式的取值
\[
 \Phi(\tau,z_{i,b})=q^{-ti^2/N^2}F(i,b)(\tau).
\]
进位关系正给出指数 $t$ 的椭圆律，平移一不变，平移 $\tau$ 乘以 $q^{-t}w^{-2t}$。式 (2) 给权零、指数 $t$ 的模变换。例如 $S$ 变换中合并的指数是 $t(b\tau-i)^2/(N^2\tau)$。这里并未假设 $\Phi$ 在整条椭圆曲线上有整延拓。

用标准 Jacobi 形式
\[
 \varphi(\tau,z)=(w+w^{-1}-2)
 \prod_{l\ge1}\frac{(1-q^lw)^2(1-q^lw^{-1})^2}{(1-q^l)^4}.
\]
它的权为 $-2$、指数为一，零除子为两倍零截面，由奇 theta 函数和 $\eta$ 的变换公式即得，参见 [Gritsenko–Wang，§2](https://arxiv.org/pdf/1810.09392#page=5)。若 $\omega$ 记 Hodge 线，$O$ 为零截面，就得到光滑椭圆曲线上有限平坦群 $E[N]$ 的截面
\[
 s=\Phi/\varphi^t\ \in\
 \Gamma\big(E[N],\,(\mathcal O_E(2tO)\otimes\omega^{2t})|_{E[N]}\big) \tag{3}
\]
先在特征零理解。即在非零挠点用商，在 $O$ 用容许的极点系数 $Z$。后者因为 $\varphi=(2\pi i z)^2+\cdots$。此处截面在模空间底上只要求尖点外正则。

下面验证最关键的**整性**，尤其是当 $p\mid N$ 时。对每个这样的素数取辅助全水平 $M$，$p\ne3$ 时 $M=3$，$p=3$ 时 $M=4$。在合适数域的 $p$ 上方局部化，令 $R$ 包含所需单位根，选择固定本原 Weil 配对的连通分支。用 [Katz–Mazur，关于全水平和 Tate 曲线，特别是 §8.8](https://math.bu.edu/people/jsweinst/AWS/Files/KatzMazurArithmeticModuli.pdf#page=135)。辅助水平可逆，光滑模曲线 $Y(M)$ 正规，特殊纤维几何整。特征零的 (3) 可先加全水平 $MN$ 分点后逐点看成经典的亚纯模形式，再下降。有限极部和有理数域内的 Fourier 系数保证代数性及数域定义，理由与[配对判据](stabilizer.md#整性与取值)相同。没有要求全水平 $MN$ 在 $R$ 上可逆。

沿 $E[N]\to Y(M)$ 把 (3) 的线丛推下，得到**局部自由**层，因为该映射有限平坦。故只需在特殊纤维的泛点排除垂直分母。可在 Tate 曲线作此检验，把 $R((q^{1/(MN)}))$ 在底环一致化元所生成的素理想处局部化。其剩余域中 $j(q)$ 超越于常数域，故落在特殊纤维的泛点，局部环间为忠实平坦的 DVR 扩张。加根后 Tate 曲线的整个 $N$ 挠群按 $0\le i<N$ 分成
\[
 w=q^{i/N}v,\qquad v^N=1 .
\]
这里每一支都保留**群概形** $\mu_N$。在这支上，$\Phi$ 的表达式是
\[
 \sum_{j=0}^{N-1}v^j q^{-ti^2/N^2}\chi_{i,j}(\tau)
 \in R((q^{1/N}))[v]/(v^N-1). \tag{4}
\]
指数属于 $\frac1N\mathbb Z$ 正是由扭模权公式得出。当 $i\ne0$ 时，$\varphi$ 在该支上是单位，因 $1-w$ 及所有乘积因子都是单位。在 $i=0$ 支上，可把检验用的 DVR 完备化，依 $N=p^aN'$ 将 $\mu_N$ 分解成 $\zeta\mu_{p^a}$，$\zeta\in\mu_{N'}$。只有 $\zeta=1$ 的部分遇到 $O$。由 Tate 曲线的形式群同构，$w-1$ 是该处的圆盘参数。先用 $(w-1)^{-2t}$ 作为线丛的标架，再限制到挠子群，截面系数就是 (4) 乘以单位 $((w-1)^2/\varphi)^t$，包括 $w=1$ 的指定值。这里商在圆盘上先作消去，避免在有零因子的环里做不合法的除法。有限平坦性保证在特征零逐点验证的等式不会丢失分歧信息。因此 (4) 给出整截面。逐个复挠点有整值这件事本身不足以替代 (4)。这就完成整性证明。

## 从有限挠点取二阶系数

在 $Y(M)$ 上局部选择不变微分 $\eta$，在 $O$ 处选参数 $x$，使 $dx|_O=\eta|_O$。在特征零的形式群中用 $du=\eta$ 且 $u(O)=0$ 的对数参数。写
\[
 u=x+\frac{a}{2}x^2+\frac{b}{3}x^3+\cdots,\qquad
 x=u-\tfrac a2 u^2+\big(\tfrac{a^2}2-\tfrac b3\big)u^3+\cdots,
 \qquad a,b\text{ 整}.
\]
在 $O$ 附近取 (3) 的任一整提升 $\widetilde s=x^{-2t}A(x)$，已用 $\eta$ 平凡化 Hodge 因子。定义
\[
 J=12[u^2]\ u^{2t}\widetilde s\pmod {12NR}. \tag{5}
\]
上式整，因为 $(u/x)^{2t}$ 的前两阶系数分母被十二消去。若换提升，$A$ 的变化是 $[N](x)B(x)$，$B$ 整。由
\[
 [N](x(u))=x(Nu)=Nu-\tfrac a2 N^2u^2+\cdots
\]
和 $[u](u/x)^{2t}=ta$ 可知，取二阶系数的变化在 $NR$ 内。这里二不可逆时 $N$ 必为偶数。这解释了 (5) 的模数为何仍含整个 $N$。没有将一个除以二的对称提升假作整提升。

对数参数与最初选取的 $x$ 无关，把微分换为 $c\eta$ 则 $u$ 换为 $cu$，而 $\widetilde s$ 的系数乘以 $c^{-2t}$。故 (5) 粘合成模 $12NR$ 的权二截面，且在变换辅助水平基下不变。所有这些性质先在局部取整提升验证，最后在给定模数下粘合。

在 Tate 零支上 $u=\log w$。由乘积直接展开有
\[
 \varphi=u^2\big(1+\tfrac1{12} E_2\,u^2+\cdots\big).
\]
在形式圆盘上把 $\varphi^{-t}\sum_{j=0}^{N-1}w^j\chi_{0,j}$ 作为提升，即得
\[
 J(q)\equiv 6\sum_{j=0}^{N-1}j^2\chi_{0,j}(q)-t E_2(q)Z(q)\pmod{12NR}. \tag{6}
\]
每个尖点的展开在相应 Tate 参数下相同且仅有有限极部。完备化检验不改变逐系数同余，因为有限尾 Laurent 级数的底环一致化元赋值就是系数赋值的最小值。这里不要求 (6) 本身在特征零模变换。

## 保留模数的迹计算

取辅助水平 $M$ 的仿射模曲线 $Y(M)$。仿射性也可由模曲线到 $j$ 直线的有限性看出。由仿射性，模 $12NR$ 的权二截面 $J$ 可以提升到一个整权二截面 $\widehat J$。此提升无须在改变水平基下不变。它在特征零是全水平 $M$ 的弱全纯模形式，尖点上有整 Laurent 展开，因为 Tate 曲线和基均在加相应根的 Laurent 级数环上定义。按改变全水平基求和，每个共轭模 $12NR$ 都还原为同一 $J$。权二允许商去 $-I$。所得迹在特征零是一级弱全纯权二模形式，常数项由留数定理为零。因此
\[
 [\mathrm{PSL}_2(\mathbb Z):\overline{\Gamma(M)}]\,
 \operatorname{CT}J\in12NR .
\]
$M=3,4$ 时前面的指数分别为 $12,24$，按 $p$ 的选择其 $p$ 进赋值恰是 $12$ 的赋值。由 (6) 得 $6\sum j^2m_j-tC\in NR$。逐个 $p\mid N$ 合并即为 (1)。
