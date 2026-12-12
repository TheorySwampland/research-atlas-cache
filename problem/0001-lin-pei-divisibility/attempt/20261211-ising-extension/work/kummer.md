# 二次矩的下一位与半周扭迹

本次推导。用[有限挠点与二阶系数](torsion-jet.md)的记号。设 $N$ 为偶数，$g$ 为 $N$ 阶自同构，其型的标准代表为 $0\le t<N$。令
\[
 \delta_0=\chi_{0,N/2},\qquad
 \delta_1=\chi_{N/2,N/2-t},\qquad
 M_2=\sum_{j=0}^{N-1}j^2m_j .
\]
第二下标按模 $N$ 取值。第一列检测 $g$ 在各分次上的行列式符号，第二列用的是 $g^{N/2}$ 扭模中一个指定相位的扇区，指标由 [vEMS 定理 5.13](https://arxiv.org/html/1507.08142v3#S5) 的规范确定。第一列有整数指数，第二列的指数模一为 $(N-t)/4$，特别地当 $4\nmid N-t$ 时它的常数项为零。

**定理。** 有
\[
 \boxed{\displaystyle
 6 M_2-t\,\mathrm{CT}(E_2 Z)
 \equiv N\,\mathrm{CT}\big((1+t)\delta_0+\delta_1\big)\pmod{2N}.}\tag{1}
\]
此外 $\delta_0,\delta_1^4$ 模二都是 $j$ 的多项式。因而两列各自的全部奇偶性都由其非正次幂决定。右边的修正不能一般地删去，见[同一对象的两个十六阶作用](higher-jet.md#two-actions-on-the-same-odd-dimensional-example)。

系数 $6 M_2$ 对各 $j$ 的提升在模 $2N$ 下不变。若把 $t$ 换成 $t+N$，则需同时调整 $\chi_{i,j}$ 的标号。下文固定标准代表。本定理不要求所有扭模均有正最低权。例如 $N=4,t=2$ 时，式 (1) 化为 $4\mid\operatorname{Tr}_{V_n}g$。

## 二除点上的剩余量

只需在二处证明，因为[原同余](torsion-jet.md)已处理 $N$ 的奇数部分。沿用该文辅助水平三的光滑曲线，取含本原三次根的未分歧二进底，允许非分歧基变换。在带不变微分的 Weierstrass 图上写
\[
 E:\ y^2+a_1xy+a_3y=x^3+a_2x^2+a_4x+a_6,\qquad
 \eta=dx/(2y+a_1x+a_3),\qquad \iota=[-1].
\]
用 $\eta$ 平凡化 Hodge 因子，令 $A=\bar a_1$ 为模二的 Hasse 不变量。用 $u$ 表示 $O$ 处的对数参数，$du=\eta$。记
\[
 k=t-N^2/2,\quad \xi=1/x,\quad Y=y/x^2,\quad
 Y+Y^\iota=-a_1\xi-a_3\xi^2.
\]
$\xi$ 是 Kummer 直线 $E/\{\pm1\}$ 在原点像处的参数，$Y$ 在 $E$ 上是该点处的一次参数。$k$ 可以为负，且 $k\equiv t\bmod2$。

设 $\Psi_N$ 为规范化除法多项式，符号取到在 $O$ 处首项为 $Nu^{1-N^2}$。它在 $\iota$ 下变号，除子为 $E[N]-N^2[O]$。这个等式在整模型上也成立。具体地，在泛纤维上所有 $N$ 挠点之和为零，故有该主除子，首项唯一固定函数。取 $z=-x/y$ 作原点参数。整模型上可能多出的垂直素除子只能来自底空间，因为椭圆纤维几何整。在原点附近，$\Psi_N/((z\circ [N])z^{-N^2})$ 的除子恰为这些垂直项。限制到原点恒为一，故全部垂直阶数为零。相关公式见 [Stange，§9，Tate 曲线上的除法多项式](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/41542AA1CA680CB762422184B9DAE66C/S0008414X00004466a.pdf#page=21)。由除子和归一化，保持微分的 Weierstrass 坐标变换不改变 $\Psi_N$。

在 $O$ 的邻域取[整截面 $s$](torsion-jet.md#有限平坦挠点上的-jacobi-截面)的提升 $\widetilde s$，允许在 $O$ 有 $2t$ 阶极点。$s$ 在反演下不变，这是 $-I$ 的模变换。置
\[
 \beta(\xi)=x^{-k}\frac{\widetilde s-\widetilde s^\iota}{\Psi_N}
       =\beta_0+\beta_1\xi+\cdots .\tag{2}
\]
这是整幂级数。分子在有限平坦除子上为零，准确地说是乘以局部标架 $x^{-t}$ 后为零，故可除以其方程 $\Psi_N x^{-N^2/2}$。商是偶函数。整性还可从局部环以 $1,Y$ 作为 $R[[\xi]]$ 模的基直接检查，特征零中偶函数的 $Y$ 系数为零。

换提升相当于加上 $x^k\Psi_N H$，$H$ 为任一整的局部函数。此时 $\beta$ 增加 $H+H^\iota$。写 $H=H_0(\xi)+YH_1(\xi)$，则模二有
\[
 \Delta\bar\beta_0=0,\qquad \Delta\bar\beta_1=A\bar H_1(0).\tag{3}
\]
另一方面
\[
 \widetilde J=12[u^2]u^{2t}\widetilde s
\]
随之增加 $12N H_1(0)\bmod24N$。这里 $x$ 是 $u$ 的偶函数，$\Psi_N$ 为奇函数，故 $u^{2t}x^k\Psi_N$ 从 $Nu$ 起且没有二次项，$Y$ 的一次系数为 $\pm1$。

因此在普通部分上
\[
 J^\sharp=\widetilde J+12N\big(\bar\beta_1/A+k\bar a_3\bar\beta_0/A^2\big)\pmod{24N} \tag{4}
\]
不依赖提升。式中的 $12N$ 把模二截面映到模 $24N$ 截面。保持微分而把 $x$ 换为 $x+r$ 时，$\beta$ 多一个因子 $(1+r\xi)^{-k}$，新参数 $\xi/(1+r\xi)$ 的一次项不变。所以模二时 $\bar\beta_1$ 增加 $kr\bar\beta_0$，同时 $\bar a_3$ 增加 $Ar$，两项恰好抵消。按缩放权，$\beta_0,\beta_1$ 的权分别为一、三，故 (4) 为权二，且在改变辅助水平基下不变。式 (4) 在超奇异点至多有一个简单极点，极部是 $12N$ 乘以剩余特征二中的极部。

## 两条权零函数

在特征二中，考虑 $\iota$ 固定点在 Kummer 直线上的像。恒等分支位于 $\xi=0$，另一支在普通曲线上由 $x_*=a_3/A$ 给出。事实上，固定条件是 $a_1x+a_3=0$。若 $x_*=0$ 或不在所用原点邻域，用该处的整提升定义
\[
 B_*=\left.\frac{\widetilde s-\widetilde s^\iota}{\Psi_N}\right|_{x=x_*}\bmod2 .
\]
这里先作正则相除再求值，因 $2\mid N$，固定点在所用挠群中。换提升会在商中增加 $H+H^\iota$，在该点模二为零。偶函数可用 $x$ 表示，故不必选 $y$ 的平方根。权为 $2k+1$。在与 (2) 重合的区域，$B_*=x_*^k\bar\beta(1/x_*)$。置
\[
 R_0=\bar\beta_0/A,\qquad
 R_1=A^{4(k-1)}\Delta^{-k}B_*^4 .\tag{5}
\]
这是两个与水平无关的权零函数。

它们在超奇异点也正则。对第一项，模二权一截面 $\bar\beta_0$ 在 $j=0$ 被三阶自同构迫使消失，因为该自同构在微分上有非平凡三次特征。$A$ 在超奇异点单零。具体地在局部族
\[
 y^2+a x y+y=x^3,\quad A=a,\quad \Delta=1+a^3,\quad j=a^{12}/(1+a^3)
\]
中 $A$ 拉回为 $a$，故在水平三光滑曲线上有非零一阶导数，因而是局部参数。另见[一阶形变计算](queer.md#the-first-derivative-at-the-supersingular-curve)。可提升水平三基而不改变形式参数。此时 $\xi_*=a$，在超奇异点附近两支均可用同一提升，从而
\[
 R_1=\Delta^{-k}\left(\frac{\bar\beta(a)}{a}\right)^4,
 \qquad
 R_1(0)=\big(R_0(0)+\bar\beta_1(0)\big)^4. \tag{6}
\]
这给出第二项的正则性。上述模二计算可先在未分歧的二进底上做，因为[前文的截面 (3)](torsion-jet.md#有限平坦挠点上的-jacobi-截面)在 Tate 点的挠群坐标式只用整数和 $q$ 的根。更具体地，取辅助水平三及其固定 Weil 配对的非分歧底。特征零中在加单位根后构造的截面由 Tate 公式下降，所有 $\mu_N$ 上的表达式以 $v^j$ 为基且系数为有理整数的 Laurent 级数，故 Galois 共轭相同，稠密性给出下降。下降后的整性可用忠实平坦基变换检验。这样 (5) 只需在剩余域上计算。

## 在 Tate 曲线识别两条函数

取 $w=\exp(u)$ 和 $\varphi$ 如前，在乘法参数 $w$ 中记
\[
 \vartheta(w)=(w^{1/2}-w^{-1/2})
 \prod_{j\ge1}\frac{(1-q^jw)(1-q^jw^{-1})}{(1-q^j)^2}.
\]
则 $\vartheta^2=\varphi$，且
\[
 \Psi_N(w)=\frac{\vartheta(w^N)}{\vartheta(w)^{N^2}}.\tag{7}
\]
也可由准周期性、除子及 $w=1$ 处的首项直接验证。

在 $w=1$ 用提升 $\widetilde s=\varphi^{-t}\sum_j w^j\chi_{0,j}$，求 (2) 的常数项。$x\sim u^{-2}$，故
\[
 \bar\beta_0\equiv \frac2N\sum_j j\,\chi_{0,j}
 \equiv\chi_{0,N/2}\pmod2 .
\]
这里先在特征零中求导，相反标签的特征标相等，配对求和后再除以 $N/2$，没有在特征二除以 $N$。标准 Tate 微分的 Hasse 不变量为一，故 $R_0(q)=\bar\delta_0$。

在另一支取 $Q=q^{1/2}$，$w=Qv$，用
\[
 \widetilde s=\varphi(Qv)^{-t}q^{-t/4}\sum_j v^j\chi_{N/2,j}.
\]
这里 $v\mapsto1/v$ 给出反演，$v\varphi(Qv)$ 为反演不变的单位 Laurent 表达式。由 (7) 及 $\vartheta(q^l v)=(-1)^l q^{-l^2/2}v^{-l}\vartheta(v)$，
\[
 \left.\partial_{\log v}\Psi_N(Qv)\right|_{v=1}
 =\pm N q^{-N^2/8}\varphi(Q)^{-N^2/2}.
\]
取商的值，得到
\[
 B_*\equiv q^{-k/4}\varphi(Q)^{-k}
        \frac2N\sum_j (j+t)\chi_{N/2,j}
 \equiv q^{-k/4}\varphi(Q)^{-k}\delta_1\pmod2 .
\]
第二个同余用反变对偶的标号 $j\mapsto-j-2t$。成对项对 $2/N$ 倍的和贡献偶数。自反的两个标号中，只有 $j+t\equiv N/2\bmod N$ 的那一个贡献奇数。最后在特征二中
\[
 q^{1/2}\varphi(Q)=
 \frac{\prod_{l\ge1}(1-q^{l-1/2})^4}{\prod_{l\ge1}(1-q^l)^4}
 \equiv \prod_{l\ge1}(1-q^l)^{-6}.
\]
因此 $(q^{-k/4}\varphi(Q)^{-k})^4\equiv\Delta^{k}$，得到 $R_1(q)=\bar\delta_1^4$。

两条权零函数都是 $j$ 的多项式。具体地，它们在固定配对的 $X(3)$ 上是对全水平基变换不变的有理函数，故在 $j$ 直线上定义，有限点都无极。由[常数项公式](reduction.md#两个常数项恒等式)，其超奇异值是各自的常数项。常数项在四次 Frobenius 幂下也只来自常数项，两个值均在 $\mathbb F_2$ 中。代入 (6) 并由 Frobenius 单射得
\[
 \bar\beta_1(0)=\operatorname{CT}(\bar\delta_0+\bar\delta_1). \tag{8}
\]

还可把第二列的形状写得更具体。$j\bmod2$ 的指数全同余于 $-1\bmod8$，故 $\delta_1^4$ 的指数模四为 $N-t$ 时，其 $j$ 多项式中只出现次数为 $t-N\bmod4$ 的项。按模四分开后各类都有不同的初始极阶，不能跨类相消。因此若 $0\le r<4$ 且 $r\equiv t-N\bmod4$，则 $\bar\delta_1\in j^{r/4}\mathbb F_2[j]$，用形式四次根解释。

## 额外的一个留数

对 (4) 使用 [Kodaira–Spencer 同构及 Tate 归一化](https://math.bu.edu/people/jsweinst/AWS/Files/KatzMazurArithmeticModuli.pdf#page=174)。辅助水平三的曲线在特征二只有一个超奇异点。事实上固定 Weil 配对有 $24$ 组基，$j=0$ 曲线的自同构群含[前述四元数群](stabilizer.md)及三阶缩放，阶至少 $24$，且在基上自由作用。

在上述局部族中 $\eta^{\otimes2}$ 对应 $da/(1+a^3)$。为验证，只需在特征二的普通部分用
\[
 dj=-j(E_6/E_4)\,\mathrm{KS}(\eta^{\otimes2}),\quad
 \bar E_6/\bar E_4=A^2,\qquad j=a^{12}/(1+a^3).
\]
第一式在 Tate 展开上由 $q\,dj/dq$ 得到，随后用稠密性，并约去相同的非零因子。故 (4) 的微分在超奇异点给出的留数正是 $12N(\bar\beta_1(0)+kR_0(0))$ 模 $24N$。

在所有尖点，(4) 的后项有相同的常数项，乘尖点宽度之和 $12$ 后为零模 $24N$。前项用[二阶系数的 Tate 提升](torsion-jet.md#从有限挠点取二阶系数)，总留数为 $12(6 M_2-tC)$。这里可在所有尖点用完全相同的 Tate 表达式取提升，整个 (4) 与辅助水平基无关。

所用的有限精度留数和为零。确切地说，在光滑紧化上把唯一超奇异点提升为一条整截面，允许该处简单极点和各尖点处足够高的极点。(4) 的局部正则部分及 $12N$ 倍模二的极点项定义了这个微分层模 $24N$ 的截面。因 $\eta^{\otimes2}$ 在此处对应非退化微分，且式 (3) 保证相容，选取局部参数的任何提升都给相同结果。扭正有效除子的微分层在特殊纤维上 $H^1$ 为零，由对偶性即可。故可把微分提升至特征零，施行通常留数定理再约化。合并所有留数，
\[
 12(6M_2-t C)+12N\big(\bar\beta_1(0)+kR_0(0)\big)\equiv0\pmod{24N}.
\]
由 (8) 并注意符号在模二中无关，得到 (1)。这解释了下一位为何与半周扭模的指定分次有关。

## 在二阶 orbifold 后的解释

设 $4\mid N$，$t$ 偶，且 $h=g^{N/2}$ 的普通二阶 orbifold $V'$ 存在并满足标准正性条件。作为 $V^{\langle g\rangle}$ 模，它的支撑为
\[
 (0,j),\quad j\equiv0\bmod2,\qquad
 (N/2,j),\quad j\equiv -t/2\bmod2 .
\]
这是因为前者在未扭模上取 $h$ 固定部分，后者从 $h$ 扭模取整权部分。由有限二次模的双线性配对与 $(1,0)$ 配对，得到一个自同构 $g'$。它在前者的本征值是 $\mathrm e(j/N)$，在后者是 $\mathrm e((j+t)/N)$。配对是融合群特征，因而与扩张的乘法相容。它在公共不动代数上限制为 $g$ 的作用。

于是 $\delta_0+\delta_1$ 恰计 $g'$ 的负一本征空间，第二项若是非整指数则只计第一列。由相反特征成对，(1) 也就是说
\[
 \det(g'|V'_n)=(-1)^{(6M_2-t C)/N}.
\]
特别地 $N=4,t=0$ 时，右端是 $(-1)^{\dim V_n^{h=-1}/2}$。此式不预先要求 $g'$ 具有特定的行列式。若 $g'$ 是交换子群中的元素，便得到不带修正的模 $2N$ 同余。
