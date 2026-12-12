# 实位置空间的秩一移位和矩阵指数

本节用实变量代替[全纯矩阵字](holomorphic-word.md)，把同秩消荷的适用范围从 $b^{3/4}\log^3 n\ll n$ 推进到 $b^{1/2}\log n\ll n^{3/4}$。这里 $b$ 是待处理的半最高权一范数。新的关键点是只移动一个实秩一方向，并用频带有限的矩阵函数检出这次移动。压低失范数和控制高能尾部需要使用同一个哈密顿量的估计。

## 辅助算符和字

固定 $m>0,E_*>0$，沿用[谱带估计](spectral-band.md)的环境算符 $\mathcal H$、附加九个迹振子、$X_i,\Pi_i,\Psi_\alpha$ 和投影 $P_E$，$E\le E_*n^2$。下文用 $C$ 表示可依赖 $m,E_*$ 的常数，$L=\log(en)$。

除 $X,\Pi,\Psi$ 外，加入 $B_{ij}=[X_i,X_j]$。四种字母的权均改为一。再允许任意实时间的 $U(t)=\exp(itX_1)$ 作为权零的字母，令一条链的总时间为其中 $|t|$ 之和。链上仍可任意插入常数收缩矩阵。若 $l$ 是权数上界，$s$ 是总时间上界，记链右乘 $P_E$ 后的算符范数上确界为 $M_l(s)$。有

$$
 M_l(s)\le (C\sqrt n)^l\qquad (l+s\le n^{3/2}).
\tag{1}
$$

证明如下。$\mathcal D=i[\mathcal H,\cdot]$ 对 $X,\Pi,\Psi$ 仍服从[原对易子式 (2)](spectral-band.md)，但保留 $\mathcal D\Pi$ 中的 $[X_j,B_{ij}]$。新增规则为
$$
\mathcal D B_{ij}=[\Pi_i,X_j]+[X_i,\Pi_j],\qquad
\mathcal D U(t)=it\int_0^1 U((1-u)t)\Pi_1 U(ut)\,du .
\tag{2}
$$
后一式可在 Schwartz 核上用矩阵指数的常微分方程微分验证。乘子各阶空间导数有界，积分中以有限阶 Schwartz 半范数控制，故反复使用乘法法则合法。一次 $\mathcal D$ 最多增加一权，总时间不增加，展开的系数总变差至多 $C(l+s)$。

权零的链是收缩。去掉最左端的权零因子直到首个正权字母。对 $\Psi$ 用 CAR 界 $\|\Psi\|\le\sqrt n$。对 $X,\Pi,B$，其作用的范数平方均由 $C n^{-1}(\mathcal H+C'n^2)$ 的形式控制，其中 $B$ 用 $V=n\sum_{i<j}\|[X_i,X_j]\|_{\rm HS}^2/2$。将 $\mathcal H$ 移过剩余链的代价，按 (2) 至多为 $C(l+s) M_l(s)$。从而
$$
M_l(s)^2\le C n M_{l-1}(s)^2 + C(l+s)n^{-1}M_{l-1}(s)M_l(s).
$$
取上确界前也可先固定权零因子的最大个数，逐个对易会增加该个数。为避免循环假设 $M_l(s)$ 有限，注意固定 $n,l,s$ 时任意长的权零乘积，其空间 $k$ 阶导数按多项式乘法规则由 $C_{n,k}(1+s)^k$ 控制。各因子导数按次数贡献 $|t|$ 的相应幂，求和即为多项式展开。把有限个动量移至右侧，使用谱子空间的 Schwartz 性，即有与权零因子个数无关的有限界。解上述二次不等式得 (1)。

令 $R_\Delta=\mathbf1_{(E+\Delta,\infty)}(\mathcal H)$。对单一链 $A$ 或其指定入口，$l+k+s\le n^{3/2}$ 时，由上述代数和[谱带分离不等式 (5)](spectral-band.md)，
$$
\|R_\Delta A P_E\|\le (C\sqrt n)^l
       \left(\frac{C(l+s+k)\sqrt n}{\Delta}\right)^k .
\tag{3}
$$
特别地，矩阵指数的总时间进入括号，前面只按正权字母付费。

## 典型向量展开

令 $f(X)$ 为任意单位向量，取值可含额外不受 $\mathcal H$ 作用的有限维因子，要求 $P_E f=f$。向量空间可取为 $(M_n(\mathbb C)^{\otimes b})^*$ 与原费米空间的张量积。实位置测度为 $d\nu=\|f(X)\|^2dX$，$X$ 为九个完整 Hermitian 矩阵。由形式界
$$
\int |X|^2d\nu\le C n,\qquad \|\nabla f\|_2^2\le C n^3.
$$
故可取固定 $R_0$，使 $|X|\le R_0\sqrt n$ 的概率至少 $9/10$。与[全纯引理](holomorphic-word.md)同样，向所有实正交坐标加独立方差 $n^{-12}$ 的实高斯后，测度的 $L^1$ 变化为 $O(n^{-7/2})$。

设 $Y=(X_2,\ldots,X_9)$。对每个 $r\le n/2$、$r\ge1$，置 $q=r+\lfloor r/8\rfloor$。以 $1-o(1)$ 的概率在该球内不存在一对相嵌子空间 $S\subset T$，$\dim S=r,\ \dim T=q$，同时有
$$
\|(1-P_T)Y_i P_S\|_{\rm op}<n^{-100}\qquad(1\le i\le8).
\tag{4}
$$
事实上只需对相嵌标架对取网格 $n^{-103}$ 的极大分离集。网点数上界 $(Cn^{104})^{2n(r+q)}$ 仍成立。固定网点，因 $S\perp T^\perp$，Hermitian 高斯在从 $S$ 到 $T^\perp$ 的矩形块上正是独立圆复高斯，方差 $n^{-12}$，对不同 $i$ 独立。每一坐标模至多 $2n^{-100}$ 的概率至多 $4n^{-188}$，即使加任意固定均值也如此。因 $8(n-q)r\ge7nr/2$，并集上界趋零。转回 $\nu$ 即得。

这给出了[全纯引理式 (4)](holomorphic-word.md)的实矩阵版本。为说明相嵌条件足够，若对任意 $S,T$，$[I,Y_1,\ldots,Y_8]$ 的 $S$ 列在 $T^\perp$ 上投影范数 $\le n^{-105}$，则 $\|(1-P_T)P_S\|\le n^{-105}$。按两空间的主角逐个旋转，可把 $T$ 移成包含 $S$ 的 $T'$，投影改变至多 $2n^{-105}$。乘 $\|Y_i\|\le R_0\sqrt n$ 后仍与 (4) 矛盾。故 $[I,Y_1,\ldots,Y_8]$ 从 $S^{\oplus9}$ 出发的第 $q+1$ 大奇异值至少 $n^{-105}$。维数超过一半时，在小奇异值对应的左空间上用同一论证，其中 $I$ 项也给出与目标 $S^\perp$ 的小角度。如此正向增长到半维，再按余维比例收缩，正如全纯引理的证明。总结为存在 $C_1,C_2$ 使
$$
\sum_{|w|\le C_1 L} w(Y)vv^*w(Y)^*\ \ge\ e^{-C_2L^2}I_n
\quad\text{对所有单位向量 }v.
\tag{5}
$$
由于 $Y$ 自伴，取所有逆序字得到行向量的同一结论。称满足球约束和 (5) 的起点为好点，其 $\nu$ 概率至少 $3/4$。

## 秩一移位

选 $n^{-1}\le\delta\le\delta_0$，$\delta_0$ 为稍后固定的足够小常数。记 $\mathcal G_\delta$ 为满足 (5)、$|X|\le (R_0+2)\sqrt n$ 且 $X_1$ 最大与次大特征值之差至少 $\delta/2$ 的集合。以下给出与 $f$ 无关的定量下界
$$
\nu(\mathcal G_\delta)\ \ge\ \exp\{-C_3(n+n^{3/2}\delta)\}.
\tag{6}
$$
取单位球面的固定精度网，基数至多 $C^n$，使每个最大特征向量均有与之内积模平方至少 $1/2$ 的网点。选择一个网点 $v$，使满足该条件的好点集合 $S_v$ 有 $\nu(S_v)\ge e^{-C_4 n}$。最大特征值有重数时取最大特征子空间上投影长度判断即可。沿识别为实单位向量的 $D=(vv^*,0,\ldots,0)$ 平移。对每个 $X\in S_v$ 与 $t\in[\delta,2\delta]$，Rayleigh 商给最大特征值至少升高 $t/2$，秩一交错给新次大值不超过原最大值。故 $X+tD\in\mathcal G_\delta$。迹方向暂时存在于空间中在此有用。

取 Hilbert 空间值函数 $g(t)=\mathbf1_{S_v}(X) f(X+tD)$。则 $\|g(0)\|_2\ge e^{-C_4 n/2}$，且 $\sup_{[\delta,2\delta]}\|g(t)\|_2\le\sqrt{\nu(\mathcal G_\delta)}$。每阶 $j\le n^{3/2}$ 用平移酉性及 (1) 可得
$$
\|g^{(j)}(t)\|_2\le n^j\|(v^*\Pi_1 v)^j f\|_2\le (C_5 n^{3/2})^j.
$$
矩阵元乘积的插入矩阵为 $vv^*$。取 $k=\lceil C_6(n+n^{3/2}\delta)\rceil$，先定 $C_6$ 大，再定 $\delta_0$ 小，使充分大 $n$ 时 $k\le n^{3/2}$。零点的 $k-1$ 次 Taylor 多项式 $p$ 在 $[0,2\delta]$ 上的误差至多 $(2e C_5 n^{3/2}\delta/k)^k$。在 $[\delta,2\delta]$ 的 $k$ 个等距节点作 Lagrange 插值，节点权重在零点的绝对和至多 $(4e)^k$，由分母中的 $j!(k-1-j)!$ 和二项式求和即得。于是
$$
e^{-C_4 n/2}\le\|p(0)\|_2
\le (4e)^k\left(\sqrt{\nu(\mathcal G_\delta)}
       +(2e C_5 n^{3/2}\delta/k)^k\right).
$$
按所述次序选择常数，使误差项的整个贡献至多左侧一半，即得 (6)。此论证只用实谱带向量的有限阶导数，未对真实位置密度假设高斯下界。

## 检出该方向

取 $R=(R_0+2)\sqrt n$、$u=1/(2R)$、$J=\lceil8\pi/(u\delta)\rceil$、$p=\lceil C_7 L^2\rceil$。对 $|x|,|y|\le R$ 构造
$$
q_y(x)=\left(\frac1J\sum_{j=0}^{J-1} e^{iju(x-y)}\right)^p.
$$
有 $q_y(y)=1$。若 $|x-y|\ge\delta/2$，则括号的模至多 $\pi/(Ju|x-y|)\le1/4$，由几何和得到。展开为 $e^{iju x}$ 的线性组合后，$0\le j\le p(J-1)$，系数绝对和至多一。对 $\mathcal G_\delta$ 内的每一点，取 $y$ 为首特征值，就得到它的秩一正交谱投影的逼近，算符误差至多 $4^{-p}$。

用下述固定列表 $\mathcal A_\delta$ 作检验，列表允许重复
$$
 A=w(Y)e^{iju X_1} w'(Y),\qquad |w|,|w'|\le C_1 L,\qquad 0\le j\le p(J-1).
\tag{7}
$$
列表长度至多 $n^{C_8}$，每个元素权至多 $2C_1L$，总时间至多 $C_8 L^2/\delta$。在 $\mathcal G_\delta$ 上，取 (5) 的向量为顶特征向量，左右张量给出 $w(Y)P_{\rm top} w'(Y)$ 的最小行奇异值下界 $e^{-C_2L^2}$。字的算符范数至多 $(1+R)^{C_1L}$，字的对数个数为 $O(L)$。先把 $C_7$ 取足够大，按 HS 范数把列中投影换成 $q_y(X_1)$，总扰动范数至多该下界的一半。最后用系数绝对和上界，对每对 $w,w'$ 用 Cauchy–Schwarz，得到
$$
 \sum_{A\in\mathcal A_\delta} |A(X)\rangle\langle A(X)|\ge e^{-C_9 L^2} I_{M_n(\mathbb C)}.
\tag{8}
$$
取 $b$ 次张量积、作用于单位向量值的线性对偶张量函数 $f$ 并积分，结合 (6)，有
$$
\sum_{A_1,\ldots,A_b\in\mathcal A_\delta}
\int\|f(X)[A_1(X)\otimes\cdots\otimes A_b(X)]\|^2dX
\ \ge\ e^{-C_{10}(n+n^{3/2}\delta+bL^2)}.
\tag{9}
$$
这里「单位」指整个函数的 $L^2$ 范数。点态不作归一化。

## 同秩计数

记号按[同秩比较](same-rank.md)。存在 $c_*,C>0$，使
$$
\begin{gathered}
1\le b=b(\lambda),\quad \sqrt b\,L\le c_* n^{3/4},\quad
B_*=n+n^{3/4}\sqrt b\,L,\qquad E\le E_* n^2
\\
\Longrightarrow\quad
\mathscr N_\lambda(E)
\le e^{C b L}\mathscr N_n^s(E+C\sqrt n B_*) .
\tag{10}
\end{gathered}
$$

证明时附加频率 $m$ 的迹态基态，同文取 $e_c=9m/2$。仍取从 $V_\lambda$ 到相对环境谱子空间的交织算符 $T$，但向量函数直接用实位置表示。取 $f(X)=T(X)\iota^*$，其中 $T$ 已附上迹态，$\iota$ 为进入 $M^{\otimes b}$ 的等距交织。每个 HS 单位 $T$ 给单位 $f$，且 $\mathcal H$ 的谱支撑在 $\le E+e_c$，相应放大固定 $E_*$。每个 (9) 的收缩结果都是全 singlet，因 (7) 的矩阵函数在共轭下协变。所有列表收缩合并记作 $J_*$。

取 $\delta=n^{-3/4}\sqrt b\,L$，则 $n^{-1}\le\delta\le\delta_0$ 只需 $c_*\le\delta_0$。有
$$
n+n^{3/2}\delta+bL^2\le C B_* ,\quad
l\le 2C_1 b L,\quad s\le C_8 b L^2/\delta\le C_8 B_* .
$$
这里 $l,s$ 为任一张量积矩阵元乘积的权、时间。系数总开销及输出个数的对数至多 $C b L$，因为同秩证明中 $\iota^*$ 的分量开销仍至多 $n^{4b}$，而列表基数每个位置只为多项式。

取 $k=\lceil C_{11}B_*\rceil$、$\Delta=C_{12}\sqrt n B_*$。由 (3)，投影到能量 $>E+e_c+\Delta$ 的 $J_*T$ 的范数至多
$$
 e^{C_{13} b L^2}
 \left(C_{14}(l+s+k)\sqrt n/\Delta\right)^k\|T\|_{\rm HS}.
$$
先取 $C_{11}$ 大，再取 $C_{12}$ 大，最后把 $c_*$ 取得足够小使 $l+s+k\le n^{3/2}$。于是该式小于 (9) 给出的范数下界的一半。因此低能投影在整个交织空间上单射，计及 $\dim V_\lambda$、字列表副本数和至多多项式个迹振子态，得 (10)。输出数的估计只用各标签的基数，未把矩阵函数展开成无穷级数。

## 压力和双向应用

记 $Z_n^s$ 为原配分函数。对 $\beta$ 在正紧区间 $I$ 内，定义
$$
\Phi_n(b)=K\,\mathbf1_{\{b>0\}}\big(n^{3/2}+n^{5/4}\sqrt b\,L\big).
$$
存在 $K,c>0$ 使
$$
1\le\frac{\operatorname{Tr}_{\rm amb}e^{-\beta(H+\Phi_n(\mathsf b))}}{Z_n^s}
\le1+e^{-cn}.
\tag{11}
$$
证明沿用[同秩热迹积分](same-rank.md)的分解。先以半逆温振子界确定 $E_*$。若 $\sqrt bL>c_* n^{3/4}$，则 $\Phi_n(b)\ge Kc_*n^2$，可支付整个环境热迹。其余用 (10) 积分。阈值偏移至多 $C\Phi_n(b)/K$，计数因子和最高权数的对数合计至多 $C b L$，在该范围被 $C\sqrt n B_*$ 吸收。选 $K$ 足够大后求和，$b=0$ 部分恰好为 $Z_n^s$。

由 $\mathcal C_n\ge n\mathsf b$ 和平方配方，
$$
 K n^{5/4}L\sqrt b-c_0 n^{1-a}b
 \le (K^2/4c_0)n^{3/2+a} L^2.
$$
因此对 $0\le a<1/2,c_0>0$，
$$
\boxed{\quad
0\le n^{-2}\log
\frac{\operatorname{Tr}_{\rm amb}e^{-\beta(H+c_0 n^{-a}\mathcal C_n)}}{Z_n^s}
\le C n^{-1/2+a}L^2 .
\quad}
\tag{12}
$$
在 $a<1/4$ 时[全纯路线式 (4)](same-rank.md)的幂更好，两者可择优。

[双向秩比较](two-way-rank.md)中两种输出态都满足 $\langle\mathsf b\rangle\le CNr$，$N=n+r$。在 Gibbs 变分式中代入 (11)，用 $\langle\sqrt{\mathsf b}\rangle\le\sqrt{\langle\mathsf b\rangle}$，并计入原来的 $C Nr$ 能量误差，得到
$$
\boxed{\qquad
\sup_{\beta\in I}|p_N-p_n|\ \le\ C N^{-1/4}\sqrt r\log(eN)
\qquad(1\le r\le n).
\qquad}
\tag{13}
$$
只需在 $r\le\sqrt N$ 验证代入式，较大 $r$ 直接用热压绝对界。特别是 $r=o(\sqrt N/\log^2 N)$ 时两者之差趋零。

同样令 $\zeta=N^{-1/4}\sqrt r\log(eN)$。在 $\zeta$ 小于一固定阈值时，[双向谱比较式 (10)](two-way-rank.md)可把密度缓冲换为 $C\zeta$，对数计数代价还可取 $C N^{3/2}/\log(eN)$。具体地，先定输出窗口再定 $K$，使 (10) 的偏移被 $\Phi$ 覆盖。窗口内 $\sqrt b\,L\le c_*n^{3/4}$，故 $bL\le C n^{3/2}/L$，环境计数与物理计数的因子至多 $e^{C N^{3/2}/\log(eN)}$。输出软约束能量的超额至多 $C N^2\zeta$，在相应投影上质量至少 $c\zeta$。删去侧的有限振子维数对数 $O(Nr\log(eN))$ 为 $O(N^{3/2}/\log(eN))$，因为 $r\le C\sqrt N/\log^2(eN)$。其余步骤相同。

上述比较对象是完整物理压力、基态及带阈值缓冲的谱，均保留原质量能。能量密度的 Gibbs 均值只有在温度导数受控时才能由此比较。
