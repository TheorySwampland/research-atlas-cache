# Gibbs 曲率对局域谱的限制

2026-12-12 UTC，atlas-64。纸面推导，未作 Lean 核验。使用[出处与查重](source.md)里的零动量涨落空间和[固定权重稿](weight.md)的 Gibbs 系数约定。以下估计针对原链的无穷体积动力学，取 $g=7/5$，$h=1809/2000$。

## 结论

用 $L=[H,\cdot]$ 表示零动量自伴生成元，$\delta=iL$，$q=ZZ+gX+hZ$，$\chi=\|q\|^2$，$j=g(YZ-ZY)$。设

$$
P=\mathbf1_{\{0\}}(L),\qquad w=\|Pj\|^2,\qquad
m_F(\eta)=\left\langle F,\frac{\eta}{\eta^2+L^2}F\right\rangle ,
\qquad \eta>0 .
$$

$w$ 未除以 $\|j\|^2=2g^2$。记 $\Gamma_n(F)$ 为局域源 $F^\dagger$ 的 Gibbs 期望中 $u^n$ 的系数，指数约定为 $e^{uH}$，详见下文。若需从谱中删去能量，先把 $F$ 换成 $QF=F-q\langle q,F\rangle/\chi$，再计算 $\Gamma_n$。$Q$ 约化 $L$，不必假设 $P=1-Q$。

* **无条件。** 对 $\Gamma_2(F)\ne0$ 的任一固定局域源，
    $$
    \boxed{\displaystyle
    \liminf_{\eta\downarrow0}m_F(\eta)
    \ \ge\ \frac{|\Gamma_2(F)|^2}{\chi^{3/2}\sqrt{2w}} .}
    \tag{1}
    $$
    $w=0$ 时右侧取 $+\infty$。例如 $F=XX$ 时，分子为 $g^4$。对 $\Gamma_3(F)\ne0$，无条件有 $m_F(\eta)\gtrsim_F\eta\log(1/\eta)$。这两类源即使允许任意跨度和权重，也不在 $\operatorname{ran}L$ 内。
* **原题的必要条件。** 扩散推出 $w=0$。因此所有非零二阶曲率源都必须有 $m_F(\eta)\to\infty$，包括 $XX$、$QCj$ 和 $QVj$。这里 $C$ 和 $V$ 分别是平衡规范和左锚规范的一阶动量顶点，定义见下文。若任何一个这样的源的 Abel 响应沿某个趋零序列有界，便能否证扩散。未取得这样的上界。
* **非零动量。** 记 $m_F^\perp(k,\eta)$ 为压去题定能量后的响应，定义见[非零动量的投影浴](#非零动量的投影浴)。若 $\Gamma_2(QF)\ne0$，仅 $w=0$ 即给出 $m_F^\perp(k,k^2z)/|k|\to\infty$。若进一步假设 $m_j(\nu)=O(1)$，则 $\liminf_{k\to0}m_F^\perp(k,k^2z)\ge c_F z$，其中 $c_F>0$ 与 $z$ 无关。
* **条件定量结果。** 若 $m_j(\nu)=O(1)$，则对 $\Gamma_2(F)\ne0$ 有 $m_F(\eta)\gtrsim_F\eta^{-1/3}$，对 $\Gamma_3(F)\ne0$ 有 $m_F(\eta)\gtrsim_F\eta^{1/3}(\log(1/\eta))^{-2/3}$，对 $\Gamma_4(F)\ne0$ 有 $m_F(\eta)\gtrsim_F\eta\log\log(1/\eta)$。最后一个界在此假设下也排除 Hilbert 空间中的精确原像。一般流响应的比较见 (6)、(11)。未证明 $m_j(\nu)=O(1)$，也未由原题的双标度断言推出这个零动量上界。

各阶条件可以同时适用。对 $n\ge2$，相邻 $n$ 个 $X$ 的乘积是 $\Gamma_n=g^n$、更低阶系数全零且正交于能量的例子，因为要在每个所列位置产生 $X$，至少需要在该处用一次横场。

## 记号与对偶

使用内积对第二变量线性的约定。取

$$
q_x=Z_xZ_{x+1}+gX_x+hZ_x,\qquad b_x=-2gZ_xY_{x+1},
\qquad \delta q_x=b_{x-1}-b_x .
$$

方括号表示无迹局域算子的零动量平移类。下文有时省去方括号。$q=[e_0]=[q_0]$。令 $s=(gX+hZ)/2$，则 $j=b-\delta s$，故 $Pb=Pj$，并且

$$
|\sqrt{m_b(\eta)}-\sqrt{m_j(\eta)}|\le\sqrt\eta\,\|s\|.
\tag{2}
$$

这是因为 $m_{\delta s}(\eta)\le\eta\|s\|^2$。对所有 $A\in D(L)$，谱定理及 Cauchy–Schwarz 不等式给出

$$
m_F(\eta)\ \ge\
\frac{|\langle F,A\rangle|^2}
{\eta\|A\|^2+\eta^{-1}\|\delta A\|^2}
\quad (A\ne0).
\tag{3}
$$

若 $F=Lx$ 且 $x\in D(L)$，则 $m_F(\eta)\le\eta\|x\|^2$，故 $m_F(\eta)/\eta\to\infty$ 足以排除任何这样的原像。

对无迹局域代表元 $F$，定义

$$
\Gamma_n(F)=[u^n]\frac{\tau_\Lambda(F^\dagger e^{uH_\Lambda})}
                                {\tau_\Lambda(e^{uH_\Lambda})}
$$

在开盒 $\Lambda$ 足够大时的稳定值。固定阶数只涉及有限项，见[固定权重稿](weight.md#gibbs-系数)。它对代表元的平移不变，因而在局域涨落向量上良定义。$\Gamma_n$ 对 $F$ 是共轭线性的。这里只用形式幂级数，不假定它在整个涨落 Hilbert 空间连续。

## 二阶截断和精确常数

取 $A\circ B=(AB+BA)/2$，$P_r=[q_0\circ q_r-\tau(q_0q_r)I]$。这里带下标的 $P_r$ 是向量。$P_{-r}=P_r$，并且对局域 $F$，

$$
\Gamma_2(F)=\left\langle F,\frac12P_0+\sum_{r\ge1}P_r\right\rangle .
$$

右侧只按系数配对，实际只有有限项。与[旧稿的相对电流接触恒等式](https://github.com/TheorySwampland/ising-chain-transport/blob/a55185ac4a52e76b376d4037093f0e37788c8a4c/research/ising-energy-diffusion/work/relative-current-contact.md)相同，保留 $P_0/2$ 至关重要。这里换用 $q$ 和 $b$ 以简化远隔区的正交性。

取实函数 $\phi\in C_c^\infty([0,\infty))$，近零为 $1$。设 $a_r=\phi(r/R)$，$D_-a_r=a_{r-1}-a_r$，$D_+a_r=a_{r+1}-a_r$。令

$$
B_R=\tfrac12 P_0+\sum_{r\ge1}a_rP_r .
$$

把 $B_R$ 写成所有整数 $r$ 上偶延拓系数的半和，使用 Leibniz 公式、连续性方程和平移等价，得

$$
\delta B_R=\sum_{r\ge1}
\big((D_- a_r)[b_0 q_r]+(D_+ a_r)[q_0 b_r]\big).
\tag{4}
$$

这里 $R$ 取充分大，差分已远离接触区，所以右侧用普通乘法。具体地，左因子的 $b_{-1}$ 平移到 $b_0$ 后，第二簇从 $r$ 变到 $r+1$。右因子的 $b_{r-1}$ 给相反的移位。负间距项按 Jordan 对称性与正间距项合并。

设 $d$ 是有限跨度、偶 $Y$ 宇称的锚定向量，以首个非恒等字位于零点为代表元。令 $E_R(d)$ 为 (4) 右侧把 $b$ 换成 $d$ 后的向量，$A_R=B_R-E_R(d)$。先令 $d$ 固定。分离簇的锚定 Pauli 字给出

$$
\begin{aligned}
\langle F,A_R\rangle&=\Gamma_2(F) \quad(R\text{ 足够大}),\\
R^{-1}\|A_R\|^2&\longrightarrow \chi^2\int_0^\infty\phi(x)^2\,dx,\\
R\|\delta A_R\|^2&\longrightarrow
2\chi\,\|b-\delta d\|^2\int_0^\infty\phi'(x)^2\,dx .
\end{aligned}
\tag{5}
$$

以下给出相关的范数细节，亦用于增长跨度的 $d$。当两个簇的宽度不超过最小首点间距的四分之一时，由唯一的大空隙可恢复两个簇及首点间距。故将间距的 $\ell^2$ 系数和两个锚定簇的 Hilbert 向量取张量积再合并，是等距映射。$\|E_R(d)\|\le C_\phi\|d\|/\sqrt R$，近距离 $P_r$ 有限项的范数为 $O(1)$，远距离 $P_r$ 每项范数为 $\chi$，彼此正交。求导时，若将各簇的输出重锚且暂不移动首点，则 $\delta E_R(d)$ 中作用于 $d$ 的部分恰为 $E_R(\delta d)$，作用于 $q$ 的部分为零。首点相对原位置只能改动一格，改变首点的操作只来自最左键，算子范数有统一上界。真正移位与此计算之差由 $D_\pm a$ 的一次差分控制，不超过 $C_\phi R^{-3/2}\|d\|$。最后 $b-\delta d$ 为奇 $Y$ 宇称，正交于 $q$，故两项主误差按平方相加。这给出 (5)，且误差估计对满足上述分离条件的 $d$ 一致。

取 $R=t/\eta$，$t>0$。由 (3)、(5) 可把下界分母取为

$$
t\chi^2\int\phi^2+\frac{2\chi}{t}\|b-\delta d\|^2\int(\phi')^2 .
$$

在固定 $t,\phi$ 下对局域 $d$ 取下确界，残差平方的下确界为 $w$。这由 $\overline{\operatorname{ran}\delta}=(\ker L)^\perp$ 及局域核性质得到，也可由下一节的显式截断得到。再在 $H^1(0,\infty)$ 中以此类 $\phi$ 逼近 $e^{-x}$，两积分都趋于 $1/2$。例如在 $[0,\epsilon]$ 上取 $1$，在 $[\epsilon,2\epsilon]$ 内光滑过渡，远处另作光滑截断。最后对 $t>0$ 优化即得 (1)。当 $w=0$，先对任意固定 $t$ 得到分母 $t\chi^2/2$，再令 $t$ 趋零。

特别地 $\Gamma_2(XX)=g^2$，$\Gamma_2(ZZ)=h^2$，$\Gamma_2(Z)=2h$，$\Gamma_2(X)=\Gamma_2(YY)=\Gamma_2(ZXZ)=0$，$\Gamma_2(q)=3h^2$。由 [旧稿的平衡端点规范](https://github.com/TheorySwampland/ising-chain-transport/blob/a55185ac4a52e76b376d4037093f0e37788c8a4c/research/ising-energy-diffusion/work/balanced-descendant.md)，在至少两字的串上，$C$ 是左端与右端 $Y\leftrightarrow Z$ 交换之差乘 $-g$，交换对 $X$ 取零。单字上 $C=0$。由[左锚规范](https://github.com/TheorySwampland/ising-chain-transport/blob/a55185ac4a52e76b376d4037093f0e37788c8a4c/research/ising-energy-diffusion/work/memory-kernel.md)，$V=i(B^\dagger-B)$，$BXu=2iZYu$，$BYu=-2iZXu$，$BZu=0$。逐字代入得

$$
\begin{array}{ll}
Cj=-2g^2(ZZ-YY), &\Gamma_2(QCj)=-2g^2h^2(1-3/\chi),\\
Vj=-2g(X+ZXZ), &\Gamma_2(QVj)=6g^2h^2/\chi .
\end{array}
$$

两数对题定参数均非零。$Cj$ 和作用在当前频率校正向量上的 $C(-\delta)(\eta^2+L^2)^{-1}j$ 是不同的测试对象。

## 用流的 Abel 响应控制二阶速率

存在 $c>0$，对固定局域 $F$、充分大的 $R$ 和任意 $\eta>0$，有

$$
\boxed{\displaystyle
m_F(\eta)\ \ge\
\frac{c\,|\Gamma_2(F)|^2}
{\eta R+\eta^{-1} R^{-2} m_b(1/R)} .}
\tag{6}
$$

这里固定一个 $\phi$，使差分仅在 $R-O(1)\le r\le2R+O(1)$ 出现。以下截断可在任意充分大的尺度 $\ell$ 使用。记 $N$ 为锚定字跨度的对角算子，取实 Lipschitz 函数 $\theta$ 在 $[0,1/128]$ 等于 $1$、在 $[1/64,\infty)$ 等于 $0$，且 $0\le\theta\le1$。令

$$
d_\ell^*=-\delta(\ell^{-2}+L^2)^{-1} b,\qquad
d_\ell=\theta(N/\ell)d_\ell^* .
$$

$d_\ell$ 为偶 $Y$ 宇称，因为 $\delta$ 切换该宇称。按跨度分层，$\delta$ 只连接本层和左右相邻层。向外延伸仅在两端发生，每个端点映射都是有界的局部替换，向内收缩为相应的负伴随。因此 $\|[\delta,\theta(N/\ell)]\|\le C/\ell$。该估计先在有限支撑上成立。对一般定义域向量，可逐行与有限字配对，得到相同交换公式，因为 $\theta(N/\ell)$ 有限秩，且右侧仅涉及有限多个跨度。特别地，该截断在图范数中趋于恒等。由谱演算，

$$
\|d_\ell^*\|^2\le\ell m_b(1/\ell),\qquad
\|b-\delta d_\ell^*\|^2\le \ell^{-1}m_b(1/\ell).
$$

$\theta(N/\ell)b=b$ 对充分大的 $\ell$ 成立，因此

$$
\boxed{\displaystyle
\|d_\ell\|^2\le\ell m_b(1/\ell),\qquad
\|b-\delta d_\ell\|^2\le C\ell^{-1}m_b(1/\ell).}
\tag{7}
$$

此外 $b-\delta d_\ell^*\to Pb$，且 $\|d_\ell^*\|/\ell\to0$，后一结论在包含零原子的情况下仍由谱支配收敛成立。因此 $b-\delta d_\ell\to Pb$，验证 (5) 后的下确界。

在 (5) 的构造中用 $d_R$。由分离簇估计及 $m_b(1/R)\le R\|b\|^2$，

$$
\|A_R\|^2\le C R,\qquad
\|\delta A_R\|^2
\le C\big(R^{-1}\|b-\delta d_R\|^2+R^{-3}\|d_R\|^2\big)
\le C R^{-2}m_b(1/R).
$$

校正项始终在远隔区，故局域配对仍为 $\Gamma_2(F)$。由 (3) 得 (6)。例如 $m_j(\nu)=O(\nu^{-a})$，$0\le a<1$ 时，(2) 允许同样估计 $m_b$。取 $R\asymp\eta^{-2/(3-a)}$，则

$$
m_F(\eta)\ \gtrsim_F\
\eta^{-(1-a)/(3-a)}
\qquad (\Gamma_2(F)\ne0).
\tag{8}
$$

只假设 $w=0$ 时，谱定理给 $m_b(1/R)=o(R)$，没有在此使用任何幂次速率。

## 高阶 Gibbs 系数的远隔近似

对于 $n\ge3$，用多重导数同时处理重合、相邻和分离的位置。对任意局域输入 $a_1,\ldots,a_n$，定义

$$
W(a_1,\ldots,a_n)=
\left.\partial_{t_1}\cdots\partial_{t_n}
\frac{\exp(\sum_i t_i a_i)}
     {\tau(\exp(\sum_i t_i a_i))}
\right|_{t_1=\cdots=t_n=0}.
$$

它对输入对称、多线性、无迹，且两组输入支撑互不相交时按组分解成乘积。由迹的平稳性与演化的自同构性质，$\delta W=\sum_i W(\ldots,\delta a_i,\ldots)$。这些结论均可在有限盒中按导数直接验证。

令 $\mathbf x=(x_1,\ldots,x_n)$ 按共同整数平移取商，求和时取 $x_1=0$ 代表元。定义

$$
W_{\mathbf x}=[W(q_{x_1},\ldots,q_{x_n})],\qquad
B_{n,R}=\frac1{n!}\sum_{\mathbf x}\Phi_R(\mathbf x)W_{\mathbf x} .
$$

其中 $\Phi_R$ 为对称光滑截断，例如对 $\sum_{i<j}(x_i-x_j)^2/R^2$ 取固定光滑函数，近零等于 $1$，足够大时为 $0$。记 $\Delta_i\Phi_R(\mathbf x)=\Phi_R(\mathbf x+\mathbf e_i)-\Phi_R(\mathbf x)$，在取商前作移位，再选代表元。每个一阶差分为 $O_n(R^{-1})$，二阶差分为 $O_n(R^{-2})$，非零时直径 $\max x_i-\min x_i\asymp_n R$。连续性方程给出

$$
\delta B_{n,R}
=\frac1{n!}\sum_{\mathbf x,i}
(\Delta_i\Phi_R)(\mathbf x)
[W(q_{x_1},\ldots,b_{x_i},\ldots,q_{x_n})] .
\tag{9}
$$

全空间的平移求和已包含在涨落内积里，故展开 Gibbs 多重导数得到 $\langle F,B_{n,R}\rangle=\Gamma_n(F)$，对固定局域 $F$ 和充分大 $R$ 是精确等式。具体地，令所有 $q_x$ 的参数相同，收集 $n$ 次项给出有序 $n$ 元组和除以 $n!$。按共同平移分组即为这里的内积，远离 $F$ 的独立连通分支由分母消去。开盒端点与 $\sum_x q_x$ 的边界差异在此固定阶局部配对中消失。

使用如下两个几何事实。

* 给 $\mathbf x$ 任意平方可和系数，用 $W_{\mathbf x}$ 合成涨落向量的算子有界，范数只依赖 $n$ 和耦合。把一个 $q$ 换成 $b$ 也如此。证明时按输入支撑相交的连通分支分组。每个分支宽度至多 $2n$，在产生的每个非零输出 Pauli 字上至少有一个非恒等因子，因为该分支的多重导数无迹。每个输出最多有 $2n$ 个非恒等因子。由此每个输入位置必须在某个输出占据点的 $2n$ 邻域内。输出锚定后，可行输入元组数有只依赖 $n$ 的上界。每列的输出数及系数也有统一上界，故行列和估计给出断言。输出跨度和输入直径只差 $O_n(1)$。
* 在全部首点两两远隔的区域，按首点先后排序后可直接用簇张量积的等距性。若最小首点间距为 $d$，各簇宽度均小于 $d/4$，切开输出中的 $n-1$ 个最大间隙即可恢复各簇及首点。允许一个簇为多字叠加，结论仍成立。输入位置标签的排列最多引入 $n!$ 个这样的算子。

第一条即给出 $\|B_{n,R}\|^2\lesssim_n R^{n-1}$，$\|\delta B_{n,R}\|^2\lesssim_n R^{n-3}$。多尺度相加时导数的输出局限在跨度 $\asymp_n R$ 的环带中。这已经足以处理三阶的无条件对数下界，下一步用 (7) 改善导数代价。

## 按最小间距校正

令 $R$ 为二的幂。取充分大的固定二进尺度 $\ell_0$，设

$$
D(R)=1+\sum_{\ell_0\le\ell\le C_n R\,,\ \ell=2^j}m_b(1/\ell).
$$

以下常数 $C_n$ 可取足以覆盖 (9) 的差分直径及其固定倍数。存在局域 $A_{n,R}$，对充分大 $R$ 满足

$$
\begin{aligned}
\langle F,A_{n,R}\rangle&=\Gamma_n(F),\\
\|A_{n,R}\|^2&\lesssim_n R^{n-1},\\
\|\delta A_{n,R}\|^2&\lesssim_n R^{n-4}D(R).
\end{aligned}
\tag{10}
$$

校正 $A_{n,R}-B_{n,R}$ 和导数 $\delta A_{n,R}$ 均仅有跨度 $\asymp_n R$ 的字。

证明时令 $d(\mathbf x)=\min_{i\ne j}|x_i-x_j|$，对最小间距做二进光滑分解。具体可取递增光滑 $\zeta$，在 $[0,1/2]$ 上为 $0$、在 $[1,\infty)$ 上为 $1$，取 $\rho_\ell(d)=\zeta(d/\ell)-\zeta(d/(2\ell))$。对 $\ell\ge\ell_0$ 在二进尺度求和得 $\zeta(d/\ell_0)$。每块在 $d\in[\ell/2,2\ell]$，单步差分 $O(1/\ell)$，因为最小间距是 Lipschitz 函数。$d<\ell_0$ 的余项不校正。该区元组只有 $O_n(R^{n-2})$ 个，故 (9) 在此的范数平方为 $O_n(R^{n-4})$。

固定 $i,\ell$，将 (9) 中的系数乘上 $\rho_\ell(d)$，记为 $c_{\ell,i}$，包含 $1/n!$。在该区域 $W$ 是普通乘积。构造校正 $E_{\ell,i}$，使用相同系数，以 (7) 的 $d_\ell$ 替换第 $i$ 个位置的 $b$，每个簇按其首点放置。令 $A_{n,R}=B_{n,R}-\sum_{\ell,i}E_{\ell,i}$。支撑上的元组数不超过 $C_n\ell R^{n-2}$，因为有一对首点间距至多 $2\ell$。故

$$
\|c_{\ell,i}\|_2^2\lesssim_n \ell R^{n-4},\qquad
\|\Delta_j c_{\ell,i}\|_2^2\lesssim_n \ell^{-1} R^{n-4}
$$

对所有 $j$ 成立，后式用了 $\ell\le C_n R$。$\ell_0$ 取得足够大，确保单步操作并重锚后，簇宽仍不超过最小首点间距的四分之一。

由几何等距性，$\|E_{\ell,i}\|^2\lesssim_n\ell^2 R^{n-4}m_b(1/\ell)$。像 (5) 中那样逐簇作用 $\delta$，重锚的首点位移以 $\Delta_j c_{\ell,i}$ 估计，固定首点部分只把第 $i$ 簇变为 $\delta d_\ell$。因此对该块，(9) 减去 $\delta E_{\ell,i}$ 的范数平方不超过

$$
C_n\left(
\|c_{\ell,i}\|_2^2\|b-\delta d_\ell\|^2+
\sum_j\|\Delta_j c_{\ell,i}\|_2^2\|d_\ell\|^2
\right)
\ \le\ C_n R^{n-4}m_b(1/\ell).
$$

不同 $\ell$ 的这些输出只有限次交叠。确实，由 $n-1$ 个最大间隙重建各簇后，其最小首点间距仍在 $\ell$ 的固定倍数范围内。因此可用有限交叠按平方求和。由 $m_b(1/\ell)\le \ell\|b\|^2$，校正范数平方总和为 $O_n(R^{n-1})$。导数范数平方总和给出 (10)。所有校正都位于原差分直径 $\asymp_n R$ 的区域，不能影响固定局域配对。

## 多尺度下界

对固定 $n\ge3$、$\Gamma_n(F)\ne0$，取 $R_0(F,n)$ 足够大。有

$$
\boxed{\displaystyle
m_F(\eta)\ \gtrsim_n\
|\Gamma_n(F)|^2\,\eta
\sum_{R\ge R_0,\ R=2^j}
\frac{1}{\eta^2R^{n-1}+R^{n-4}D(R)} .}
\tag{11}
$$

由跨度环带，导数 $\delta A_{n,R}$ 仅有限次交叠。对 $S\ge R$，$A_{n,S}$ 限制到跨度至多 $C_n R$ 后，范数为 $O_n(R^{(n-1)/2})$。当 $S$ 远大于 $R$ 时校正不贡献，$B_{n,S}$ 由第一条几何事实只需直径 $O_n(R)$ 的输入。当 $S$ 与 $R$ 相当时直接用 (10)。故 $R^{-(n-1)/2}A_{n,R}$ 的 Gram 元在 $S\ge R$ 时为 $O_n((R/S)^{(n-1)/2})$，对二进尺度可和。对任意有限系数组合，在 (3) 分母中用这两个界，再取各尺度系数为 (11) 分母的倒数，令有限上限增加即得。

* 无条件 $D(R)=O_n(R)$。当 $n=3$，取 $R_0\le R\le1/\eta$，各项分母一致有界，故得 $\eta\log(1/\eta)$ 下界。若 $w=0$，则 $D(R)=o(R)$，在 $R\le\eta^{-1/2}$ 的增长尺度上分母趋零，故 $m_F(\eta)/(\eta\log(1/\eta))\to\infty$。
* 若 $m_j(\nu)=O(\nu^{-a})$，$0<a<1$，则 $D(R)=O(R^a)$。当 $n=3$，单取 $R\asymp\eta^{-2/(3-a)}$ 得 $m_F(\eta)\gtrsim_F\eta^{(1+a)/(3-a)}$。
* 若 $m_j(\nu)=O(1)$，则 $D(R)=O(\log R)$。当 $n=3$，单取 $R\asymp(\eta^{-2}\log(1/\eta))^{1/3}$ 得开头所列的下界。当 $n=4$，取 $R\le\eta^{-2/3}$，对二进尺度累加 $1/(1+\log R)$ 得 $\log\log(1/\eta)$ 增益。
* 若 $\sum_{j\ge1}m_j(2^{-j})<\infty$，则 (2) 给 $D(R)=O(1)$。三阶界加强到 $\eta^{1/3}$，四阶界加强到 $\eta\log(1/\eta)$。

## 非零动量的投影浴

下面的条件下界保留题定密度和移动投影。写 $e=e_0$，$Q_k=1-|e\rangle\langle e|/s(k)$，$K_k=Q_k L_k Q_k|_{e^\perp}$，并设

$$
m_F^\perp(k,\eta)
=\left\langle Q_k F,\frac{\eta}{\eta^2+K_k^2}Q_k F\right\rangle_k .
$$

假设零动量 $m_j(\nu)=O(1)$。若 $\Gamma_2(QF)\ne0$，则对所有充分小的 $|k|,\eta>0$，有

$$
\boxed{\displaystyle
m_F^\perp(k,\eta)
\ \gtrsim_F\ \frac{1}{\eta^{1/3}+k^2/\eta}.}
\tag{12}
$$

隐常数也依赖流上界。因而对每个固定 $z>0$，$\liminf_{k\to0}m_F^\perp(k,k^2 z)\ge c_F z$，其中同一 $c_F>0$ 可用于所有 $z$。在 $\eta=|k|^{3/2}$ 时下界为 $c'_F|k|^{-1/2}$。源 $F$ 可为 $XX$、$Cj$ 或 $Vj$。这并不估计 $m_j^\perp(k,k^2z)$。

证明使用有界函数处理可能重叠的校正项。以 $\|\cdot\|_{\tau,2}$ 表示普通乘积迹的二范数，区别于动量涨落范数 $\|\cdot\|_k$。固定非零实光滑紧支函数 $f$，$f_x=f(x/R)$，$a_x=f_{x+1}-f_x$。取待定参数 $0<\theta_0\le1$，$\ell=\theta_0 R$，取 (7) 的 Hermitian 锚定代表元 $d_\ell$。这是可行的，因为 $\delta$ 在 Hermitian Pauli 基上为实矩阵。定义局域自伴算子

$$
Z_0=R^{-1/2}\sum_x f_x q_x,\qquad
Z=Z_0-R^{-1/2}\sum_x a_x T^x d_\ell .
$$

这里 $Z_0$ 只在本节表示未校正能量和。对任意首点锚定在零的局域无迹代表元 $u$，不同 $T^x u$ 在普通迹内积下正交，因此 $\|\sum_x c_x T^x u\|_{\tau,2}=\|c\|_2\|[u]\|$。由 $\|a\|_2=O(R^{-1/2})$、$\|\Delta a\|_2=O(R^{-3/2})$、(7) 及 $m_b(1/\ell)=O(1)$，得

$$
\begin{aligned}
\|Z-Z_0\|_{\tau,2}&\le C\frac{\sqrt\ell}{R},\\
\|\delta Z\|_{\tau,2}
&\le C\left(\frac1{R\sqrt\ell}+\frac{\sqrt\ell}{R^2}\right).
\end{aligned}
\tag{13}
$$

第二行先用 $\delta Z_0=R^{-1/2}\sum a_x b_x$。如 (5) 中的重锚计算，将 $\delta T^x d_\ell$ 按首点为 $x-1,x,x+1$ 分开，重锚后主项抵消到 $b-\delta d_\ell$，两种移位误差由 $\|\Delta a\|_2\|d_\ell\|$ 控制。并不要求不同平移的物理区间互不相交。

记 $A(X)=\cos(tX)-\tau(\cos(tX))I$，$t>0$ 为小的固定常数。对长度 $O(R)$ 的无迹支撑向量 $u$，有 $\|u\|_k\le C\sqrt R\|u\|_{\tau,2}$，因为仅 $O(R)$ 个平移有重叠。用 Duhamel 公式对酉指数取差和导数，由 (13) 得

$$
\|A(Z)\|_k\le C\sqrt R,\quad
\|A(Z)-A(Z_0)\|_k\le Ct\sqrt{\theta_0},\quad
\|\delta A(Z)\|_k\le C_{\theta_0} t/R .
\tag{14}
$$

还需要对未校正向量的局域配对做一致估计。对支撑固定的无迹 $G$、足够小的 $|t|$ 以及 $|k|R\le c_0$，有

$$
\langle G,A(Z_0)\rangle_k
=-t^2\Gamma_2(G)\int_{\mathbb R}e^{ikRu} f(u)^2\,du
+O_G(t^2/R+t^4).
\tag{15}
$$

二阶项中，$\tau((T^xG)^\dagger q_y q_z)$ 要求两个 $q$ 的位置都在 $T^x G$ 的固定邻域内，否则存在一个孤立的无迹因子。故可将 $f_y f_z$ 换为 $f_x^2$，总误差 $O_G(1/R)$。对 $y,z$ 求和即得 $2\Gamma_2(G)$。再对 $x$ 取带相位的 Riemann 和。

高阶余项可直接计数。对 $N=2m$ 个带标签的输入 $q$，把它们和 $T^xG$ 按支撑相交连边。可能非零的每个分支至少有两个顶点，包含 $G$ 的分支至少用掉一个 $q$。其余分支最多 $m-1$ 个。每个分支取一棵有根树，含 $G$ 的以 $G$ 为根。父节点的选择至多 $(N+2)^N$ 种，自由根位置各有 $O(R)$ 种，其余节点相对父节点只有 $O_G(1)$ 种。固定 $x$ 时，利用 $R^{-m}$ 的归一化和输入范数有界，得到 $|\tau((T^xG)^\dagger Z_0^{2m})|\le C_G^{2m}(2m)!/R$。只有 $O_G(R)$ 个 $x$ 贡献，故余项对小 $t$ 一致为 $O_G(t^4)$。该估计对固定有限个局域字的有界系数组合同样成立。

把 $G$ 取为局域代表元 $F-e\langle e,F\rangle_k/s(k)$。其系数随 $k$ 连续，零动量处为 $QF$。先取 $c_0$ 充分小使 (15) 中的积分模长一致有正下界，再取 $t$ 充分小、$\theta_0$ 更小。由 (14)、(15) 对充分大 $R$ 有 $|\langle Q_k F,A(Z)\rangle_k|\ge c_{F,t}>0$。取 $G=e$ 还给出 $|\langle e,A(Z)\rangle_k|=O(1)$。因此投影试向量 $U=Q_k A(Z)$ 满足

$$
\|U\|_k^2\le C R,\qquad
\|K_k U\|_k\le C(1/R+|k|),
$$

第二式用了 $\|\delta e\|_k=|1-e^{ik}|\|j\|_k$，保留了减去能量分量所付的代价。对 $K_k$ 使用 (3)，取 $R=\min(\eta^{-2/3},c_0/|k|)$，即得 (12)。

若只知 $w=0$，不用 (13) 的流上界也能得到较弱的必要条件。对零动量试向量 $u\perp q$ 设 $u_k=Q_k u$，在共同的左锚空间中比较。因 $\|L_k-L_0\|=O(|k|)$、$\|L_ke\|_k=O(|k|)$，有 $\|K_k u_k\|\le\|L_0 u\|+C|k|\|u\|$。局域源向量在共同空间内只随 $k$ 改变 $O_F(|k|)$。对 $u$ 取 (3) 的最优向量或直接对偶取范数，以 $\nu=\eta+|k|$ 得

$$
\sqrt{m_F^\perp(k,\eta)}
\ \ge\ c\sqrt{\eta/\nu}
\left(\sqrt{m_{QF}(\nu)}-C_F|k|/\sqrt\nu\right)_+ .
\tag{16}
$$

确实，$u_k$ 在 (3) 分母所定义的范数至多为 $C\sqrt{\nu/\eta}$ 倍 $u$ 的相应 $\nu$ 范数，源的配对差至多为 $C_F|k|\|u\|$。由 (1)，$w=0$ 且 $\Gamma_2(QF)\ne0$ 时，对每个固定 $z>0$ 有 $m_F^\perp(k,k^2z)/|k|\to\infty$。这允许 $m_F^\perp$ 本身趋零。

## 任意流响应的动量界

对 $\Gamma_2(QF)\ne0$，还可在 $R$ 足够大、$|k|R\le1$ 的区域取得

$$
\boxed{\displaystyle
m_F^\perp(k,\eta)\ \gtrsim_F\
\frac{1}{\eta R+\eta^{-1}\big[R^{-2}m_b(1/R)+k^2D(R)\big]} ,}
\quad
D(R)=1+\sum_{\ell_0\le\ell\le C R,\ \ell=2^j}m_b(1/\ell).
\tag{17}
$$

证明取所有整数间距上的向量 $\frac12\sum_r a_r P_r$，其中 $a_r=\phi(|r|/R)$，每个 $P_r$ 按其原始位置的局域算子取动量 $k$ 的像。$|r|\le R$ 时 $\phi(|r|/R)=1$，$|r|\ge2R$ 时为零。非零动量下保留 $P_{-r}=e^{-ikr}P_r$ 的相位。按 (4) 的平移计算，仍保持所有正负间距与 Jordan 乘积。导数两个输入的系数分别为

$$
\tfrac12(e^{-ik}a_{r-1}-a_r),\qquad
\tfrac12(a_{r+1}-a_r).
$$

其中普通差分在 $|r|\asymp R$，如 (6) 以 $d_R$ 校正，导数误差的范数平方为 $O(R^{-2}m_b(1/R))$。与零动量相比，整体首点重锚还可能带来相位 $e^{\pm ik}$，附加误差的范数不超过 $C|k|R^{-1/2}\|d_R\|$，由 $|k|R\le1$ 已包含在该估计内。这里及下文，处理负间距时可直接保留第一个标签为参考原点。改到实际首点只给每个有序间距乘单位相位，仍是等距的。

剩余系数 $(e^{-ik}-1)a_{r-1}/2$ 如 (10) 按 $|r|$ 的二进尺度 $\ell$ 分开。固定近距离部分不校正，导数误差为 $O_F(|k|)$。第 $\ell$ 块的系数 $c_\ell$ 满足 $\|c_\ell\|_2^2\lesssim k^2\ell$，$\|\Delta c_\ell\|_2^2\lesssim k^2/\ell$，因 $\ell\le C R$。用 $d_\ell$ 替换 $b$ 后，从试向量中减去此块。由 (7) 和分离估计，校正范数平方为 $O(k^2\ell^2 m_b(1/\ell))$，导数误差范数平方为

$$
O\!\left(\|c_\ell\|_2^2\|b-\delta d_\ell\|^2+
  (\|\Delta c_\ell\|_2^2+k^2\|c_\ell\|_2^2)\|d_\ell\|^2\right)
=O(k^2 m_b(1/\ell)).
$$

按输出跨度有限交叠求和，得整个试向量范数平方 $O(R)$，导数范数平方为 (17) 方括号内量的常数倍上界。令固定 $\ell_0$ 大于 $F,e$ 的支撑跨度的十倍并满足 (7) 所需下限，校正不会改变与这两个源的局域配对。两个配对都只含有限个间距，故随 $k\to0$ 趋于 $\Gamma_2(F)$、$\Gamma_2(e)$。投影后与 $Q_k F$ 的配对趋于 $\Gamma_2(QF)$，导数增加的 $O_F(|k|)$ 也已计入。这就由 (3) 得到 (17)。

若 $m_j(\nu)=O(\nu^{-a})$，$0<a<1$，取 $R=\min(\eta^{-2/(3-a)},|k|^{-1})$，得

$$
m_F^\perp(k,\eta)\ \gtrsim_F\
\frac{1}{\eta^{(1-a)/(3-a)}+|k|^{2-a}/\eta}.
\tag{18}
$$

因而 $m_F^\perp(k,k^2z)\gtrsim_{F,z}|k|^a$。在 $a=0$ 时直接使用 (17) 可能损失一个对数，(12) 的有界函数构造消除了这一损失。

## 时间与频带

设 $m_j(\nu)=O(1)$、$\Gamma_2(QF)\ne0$，$\mu_k$ 为 $Q_k F$ 关于 $K_k$ 的未归一化谱测度。若在某组趋零的非零动量上还有 $m_F^\perp(k,k^2)\le B<\infty$，则存在 $a_0,b_0,c>0$ 使沿该组动量有

$$
\mu_k\{a_0|k|^{3/2}\le|\omega|\le b_0|k|\}\ \ge\ c|k|.
\tag{19}
$$

事实上令 $r=|k|$，由 (12) 有 $m_F^\perp(k,r^{3/2})\gtrsim_F r^{-1/2}$。在 $|\omega|\le a_0r^{3/2}$ 内的谱质量至多为 $B(r^2+a_0^2r)$，对这个响应的贡献至多为 $B(r^{1/2}+a_0^2r^{-1/2})$。在 $|\omega|\ge b_0r$ 的贡献至多为 $\|Q_k F\|_k^2b_0^{-2}r^{-1/2}$。令 $a_0$ 足够小、$b_0$ 足够大，中间频带仍须贡献至少 $c r^{-1/2}$。核不超过 $r^{-3/2}$，故得 (19)。这里仅假设该源在所选序列上的有限上界，不把它当作扩散的推论。

在零动量有直接的时间形式。若 $\mu$ 是 $F$ 关于 $L$ 的谱测度，则

$$
\frac1T\int_0^T\left\|\int_0^t e^{isL}F\,ds\right\|^2dt
=\int\frac{2(1-\sin(\omega T)/(\omega T))}{\omega^2}\,d\mu(\omega)
\asymp T m_F(1/T).
$$

在零点取连续延拓，比较常数为绝对常数，因为 $1-\sin x/x$ 与 $x^2/(1+x^2)$ 在整条实轴上可比。故当 $\Gamma_2(F)\ne0$ 且 $w=0$ 时，左侧除以 $T$ 后仍趋于无穷大。此时时间自相关绝对不可积，因为绝对可积将给出统一的 Abel 上界。有界零动量流响应假设下，左侧至少为 $c_F T^{4/3}$。

## 与原题的距离

[原题的谱归约](source.md)要求同一个有限正极限 $M(k,k^2z)\to D$ 对所有 $z>0$ 成立。上述估计给出了原链局域源的低频下界，并在非零动量处理了投影带来的额外项。即使 $w=0$ 时二阶源的响应趋于无穷大，仍允许该响应以慢于 $\eta^{-1}$ 的速度增长，也允许删去能量后存在别的不变量。不能据此断言有额外原子。电流 $j$ 的各阶 $\Gamma_n$ 均因转置奇性为零，故不能把 (1) 的 $F$ 直接换成 $j$。顶点插入的低频发散也须经过完整的预解式和守恒抵消，才会影响 $M(k,k^2z)$。尚缺联合尺度上的定量控制。
