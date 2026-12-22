# 小秩位置扰动与剩余动能条件

令 $0<a<1/400$，$K=\lceil n^{1-a}\rceil$，$L=\log(en)$，$t=n^{-82a}$。本文的 $t$ 是扰动幅度，物理温度仍写为 $1/\beta$。记九矩阵的位置为 $(X,Y)$，前三个为 $X$，后六个为 $Y$，$B=B(X)$ 为[检测矩阵](defect-detector.md)中带全局截断的版本。对于六个独立 $n\times n$ 圆复高斯 $Z_i$，元素方差 $1/n$，考虑
$$
 Y_i'=Y_i+t\,\operatorname{pr}_0(Z_i B+B Z_i^*).
\tag{1}
$$
选取 $Z$ 只用于存在论和正平均，不需要模拟。下文首先对固定的 $(X,Y)$ 证明高概率的谱隙结论，再估算该变换的物理代价。

## 随机扰动后的谱隙

前三个和后六个矩阵分别按[检测矩阵式 (1)](defect-detector.md)作竖排有界化。由两组分别产生的平均酉共轭各占一半，记合成的隙为 $g$。存在绝对常数 $c>0$，对每个满足前文大维数切口 (2) 且 $|Y|\le L\sqrt n$ 的起点，都有
$$
 \Pr_Z\{g(X,Y')< t^2/L^6\}\le e^{-c n}.
\tag{2}
$$
可先估计坏事件与 $\max_i\|Z_i\|_{\rm op}\le C_Z$ 的交集，投影小球估计仍用无条件高斯分布。取足够大的常数 $C_Z$，由左右单位球的固定精度网和标量高斯尾即可把补集概率界为 $e^{-c n}$。以下常数允许依赖该固定选择。

### 弱向量的位置

若 (2) 的坏事件发生，存在无迹 Hermitian 矩阵 $H$，$\|H\|_2=1$，在两组的能量和至多 $2t^2/L^6$。把本征值按模递减写成 $|h_1|,\ldots,|h_n|$。取 $k$ 最大化 $k|h_k|^2$，则 $k|h_k|^2\ge1/(1+\log n)$，且 $k\le4K$。

为证后者，对 $H$ 减去本征值中位数 $m_*$，正负两部分按层积分。由大维数切口和前文层集估计，分别去掉最大的 $K$ 个正、负分量后，其余平方和至多 $C t/(h L^3)$，其中 $h=n^{-16a}$。因 $\operatorname{Tr}H=0$ 且 $\|H-m_*I\|_2^2\le3$，
$n|m_*|^2\le C K/n+C t/(h L^3)$。所以在原 $|h_j|$ 中去掉前 $2K$ 项后，余下平方和为 $o(1/L)$。若 $k>4K$，至少 $k/2$ 个余项不小于 $|h_k|^2$，矛盾。

令 $s=\lfloor1.01 k\rfloor$，$V$ 是前 $k$ 个本征向量的 $n\times k$ 等距标架，$V_s$ 是前 $s$ 个的标架。由最大性，
$$
 |h_{s+1}|\le(1.01)^{-1/2}|h_k|.
$$
令 $T$ 为 $|H|/|h_k|$ 的谱函数，在 $[1,\infty)$ 取一，在 $[0,(1.01)^{-1/2}]$ 取零，中间线性。其秩至多 $s$，$\operatorname{Tr}T^2\ge k$。用 $H$ 本征基逐项比较对易子，
$$
 \mathcal E_X(T)\le C |h_k|^{-2}\mathcal E_X(H)\le C k t^2/L^5=o(k\tau),
 \qquad \tau=n^{-72a}.
$$
因此前文 (10) 适用。由于 $0\le T^2-VV^*\le V_sV_s^*-VV^*$，$\|Y_{\rm det}\|_{\rm op}\le2$（此处 $Y_{\rm det}$ 是前文极小点），得
$$
 \operatorname{Tr}(V^*Y_{\rm det}V)\ge0.90 k,\qquad
 \|B V\|_2^2\ge (0.90-0.20)k/(2-0.20).
$$
$B$ 是收缩，故 $BV$ 至少有 $0.37k$ 个奇异值不小于 $1/10$。这里允许整数个数向上取整。

### 消去大维数未知量

取固定子空间 $G\subset\ker B$，同时在 $C_Y^* C_Y$ 不超过 $L^4$ 的低谱子空间中，取二者交即可。于是 $g_0=\dim G\ge n-C K-n/L^2$，$\|C_Y P_G\|\le L^2$。用 $P_G$ 表示向 $G$ 的投影，输出按正交基识别为 $g_0$ 行。令
$$
 D'=(I+C_{Y'}^* C_{Y'})^{-1/2},\qquad F_i'=Y_i' D'.
$$
由 $C_{Y'}-C_Y$ 的算符范数至多 $Ct$，有 $\|P_G (D')^{-1}\|\le C L^2$。这只需要原六个矩阵在 $G$ 上的界。由后六矩阵的微小能量和 $h_k$ 处的相对间隔，
$$
 \|(I-V_s V_s^*) (F_i')^* V\|_2\le C\sqrt k\, t L^{-5/2}.
$$
记 $A_i=V_s^*(F_i')^*V$，$\|A_i\|\le1$。因 $Y_i'$ 自伴有 $(F_i')^*=D'Y_i'$，故
$$
 P_G Y_i V-\xi_i P_G V+tP_G Z_i BV=W A_i+E_i,\qquad
 \|E_i\|_2\le C\sqrt k\,t L^{-1/2}.
\tag{3}
$$
其中 $W=P_G(D')^{-1}V_s$，$\|W\|\le C L^2$，$\xi_i$ 是去迹时减去的实常数，$|\xi_i|\le C t$。关键是 $P_G B=0$，噪声只剩一个圆复矩阵的线性项。

对给定 $k$，只需对以下小对象取网。对 $R=BV$ 在 $\operatorname{ran}B$ 中按 HS 网格 $\sqrt k\,L^{-1}$ 取网，网点保留收缩条件及上述 $0.37k$ 个奇异值条件。对 $A_i$ 在算符范数以网格 $t L^{-3}$ 取网，对 $\xi_i$ 以网格 $t L^{-1}$ 取网。可在原约束集内取极大分离集。因 $k\le4K$，总对数基数为 $O(K k\log n)=o(nk)$。用网点取代这些参数只在 (3) 中增加 $C\sqrt k\,t/L$ 的误差。

记对应网点为 $R_0,A_{i0},\xi_{i0}$。把 $V,W$ 当作完全任意的复矩阵变量。式 (3) 要求六元组 $(P_G Z_i R_0)_i$ 至少在距离 $C\sqrt k/\sqrt L$ 内逼近复线性空间
$$
 \left\{\big(P_G(Y_i-\xi_{i0} I)V_0-W_0 A_{i0}\big)_{i=1}^6:
        V_0\in\mathbb C^{n\times k},\ W_0\in\mathbb C^{g_0\times s}\right\}.
\tag{4}
$$
缩放 $1/t$ 不改变此空间。它只依赖起点及网点，与 $Z$ 无关，复维至多 $nk+g_0 s$。不对 $V,W$ 本身取网，故小扰动幅度没有造成 $nk\log(1/t)$ 的额外损失。

圆复高斯向量 $(P_G Z_i R_0)_i$ 在至少 $6g_0(0.37 k)$ 个正交复方向上协方差本征值至少 $1/(100n)$。把这些方向的空间与 (4) 的正交补相交，仍有至少 $0.1nk$ 维，因为 $g_0/n\to1$ 且 $s/k\le1.01$。投影后协方差的下界保持。固定网点的球概率用最大密度乘球体积至多 $(C/L)^{0.1nk}$。对所有网点及 $k$ 作并集，再加噪声范数超标的概率，即得 (2)。

## 物理态的变分代价

令全环境输入 $\rho$ 满足
$$
\langle H^{\rm amb}_{n,m}\rangle_\rho\le C n^2,\qquad
\langle\mathcal C_n\rangle_\rho\le C n^2 r
$$
其中 $m$ 固定正，$1\le r\le n$。令 $p_i$ 是 $Y_i$ 的无迹 Hermitian 矩阵动量，定义
$$
 M(\rho)=\frac1{n^3}\sum_{i=1}^6
 \operatorname{Tr}_{\mathscr H}\rho\,\operatorname{Tr}_{\rm color}(p_i B^2 p_i).
\tag{5}
$$
$p_i$ 与 $B$ 作用在不同变量上，此式是非负二次型。由动能界 $0\le M(\rho)\le C$。下述推论只缺它的衰减估计。

对每个 $Z$ 用 (1) 的推前酉变换 $\mathcal U_Z$，即在波函数的 $Y_i$ 自变量中减去 (1) 的位移。其 Jacobian 恰为一。将所得态对 $Z$ 作概率平均，记 $\rho'$。紧支光滑函数可先按每个固定 $Z$ 运算，以下二次型估计通过形式逼近和下半连续性传递。由熵凹性 $S(\rho')\ge S(\rho)$，并有
$$
\begin{aligned}
 \operatorname{Tr}\rho' H^{\rm amb}
 &\le \operatorname{Tr}\rho H^{\rm amb}
   + C n^2\big(t+t n^{a/2}\sqrt L/\tau+t^2 n^a L/\tau^2\big),\\
 \operatorname{Tr}\rho'\mathcal C_n
 &\le 2\operatorname{Tr}\rho\mathcal C_n+C t^2 n^3 M(\rho).
\end{aligned}
\tag{6}
$$

第一式中，$Y$ 导数不变，$X$ 导数的改变按[检测矩阵式 (9)](defect-detector.md)在每点至多 $C t\max_i\|Z_i\|_{\rm op}\,n^{a/2}\sqrt L/\tau$ 乘 $Y$ 梯度范数。这里用导数映射的伴随，不按每个输入方向重复付费。噪声算符范数的任意固定阶矩一致有界。九个矩阵的位移算符范数至多 $C t\max_i\|Z_i\|_{\rm op}$，HS 范数至多再乘 $C\sqrt n$。展开对易子并用 $\langle|X|^2+|Y|^2\rangle=O(n)$ 及 $\langle V\rangle=O(n^2)$，所有新对易子的平方和均值为 $O(nt^2)$，四次能交叉按 Cauchy–Schwarz。线性费米势及质量项同样只花 $O(n^2t)$。

第二式利用检测矩阵的共轭协变性。若 $U_g$ 表示整体彩色作用，$U_g\mathcal U_Z U_g^{-1}=\mathcal U_{g Z g^*}$。故 Gauss 导数的增量只需微分噪声标签，不再付 $dB$ 的代价。对生成元 $t^j$ 以 $\mathrm i[t^j,Z_i]$ 替代 $Z_i$。在后六个变量的 Fourier 表象中 $p_i$ 是固定无迹矩阵，去迹项不贡献。对每个 $i$，
$$
 \sum_j\mathbb E\left|\operatorname{Tr}\big(p_i[t^j,Z_i]B\big)\right|^2
 =n^{-1}\sum_j\|[B p_i,t^j]\|_2^2
 \le 2\|B p_i\|_2^2 .
$$
伴随项是同一实位移中的共轭贡献。平方求和、应用 $(x+y)^2\le2x^2+2y^2$ 即得第二式。若直接对 $B$ 的位置导数估算电荷，则在此步会损失主要小参数。

## 条件性热压比较

在 (2) 的起点假设中，前三矩阵的切口条件由[检测矩阵式 (2)](defect-detector.md)以 $1-O(n^{-a/10})$ 概率保证，后六矩阵的球条件失概率至多 $C/L^2$。所以在 $\rho'$ 的真实位置分布下，隙小于 $t^2/L^6$ 的概率趋零。可将[共轭平均的估计 (1)](mixing-frame.md)应用于此处的两组有界化字母。映射到两组实、虚部字母的微分是 HS 收缩，故其中平方和界由正算符比较保持。每个生成元的导数可能有迹，但逆元配对仍令 $B_a$（微分均值）无迹。恒等概率仍是一半。这里两组共有 18 个 Hermitian 字母，输出副本数上界由 $19^{db}$ 改为 $37^{db}$，不影响数量级。因而取 $\gamma=t^2/(2L^6)$ 和 $d=O(L^7/t^2)$ 后，由 (6) 得下列推论。

若
$$
 \frac{r}{n} n^{164a}L^7\to0,\qquad L^7 M(\rho)\to0 ,
\tag{7}
$$
则对正紧逆温区间内的任意相应参数序列，
$$
 S(\rho)-\beta\langle H^{\rm amb}\rangle_\rho
 \le\log Z_{n,m}^s(\beta)+o(n^2).
\tag{8}
$$
确实 (6) 的第一式误差为 $o(n^2)$，第二式除以 $n^3$ 再乘 $d$ 趋零。在共轭平均估计中如有需要将有效 $r$ 向上取整到至少一，$d/n\to0$。这是一条单态变分结论，无需先知道大秩热压极限。

例如取 $r\le n^{1-\delta}$、$\delta>0$ 固定，只需选 $0<a<\min(1/400,\delta/164)$。若第二项对降秩的真实边缘态成立，则由[双向角块比较](two-way-rank.md)及[已记录的前向恢复](https://github.com/TheorySwampland/bfss-matrix-model/blob/e183d93f5b60f477ef7af815b2f73da62a4ea64a/research/bfss-low-temperature-energy/work/singlet-rank-continuity.md)得对应秩差上的双向压力连续性。

一个更易检验、但也未证明的充分输入是后六矩阵中各 $i$ 有
$$
 \langle\operatorname{Tr}_{\rm color}(p_i/n)^4\rangle_\rho
 \le C n^{1+\epsilon'},\qquad 0\le\epsilon'<a .
$$
这是因为共谱表象中 $\operatorname{Tr}B^2 p_i^2\le\sqrt{\operatorname{rank} B}\,(\operatorname{Tr}p_i^4)^{1/2}$，(5) 随之为 $O(n^{(\epsilon'-a)/2})$。对实际角块，完整上秩 Gibbs 态的相同四阶界即可由 Schatten 压缩和去迹传入。总动能界单独不足以给出这一结论，本文没有把动量方向与检测矩阵当成独立变量。

## 复核改进　只损失一个对数

内部复核时 `check_detector` 提出的层集选择可把 (7) 降为
$$
 (r/n)n^{164a} L\to0,\qquad L M(\rho)\to0 .
\tag{9}
$$
替换 (2) 为对每个固定 $A\ge1$、$|Y|\le A\sqrt n$，
$$
 \Pr_Z\{g(X,Y')< c_A t^2\}\le e^{-c n}.
\tag{10}
$$
常数 $c_A>0$ 允许很小。下面给这处改进的证明。

沿用 (2) 的弱矩阵 $H$，改为假设能量和至多 $2c_A t^2$。去掉最大的 $2K$ 个绝对特征值后，平方和仍为 $o(1)$。取 $q=999/1000$，$u_j=q^j,\ j\ge0$，
$$
 k_j=\#\{|h_i|\ge u_j\},\qquad s_j=k_{j+1},\qquad
 T_j=\min\left(I,\frac{(|H|-u_{j+1}I)_+}{(1-q)u_j}\right)
$$
（最后一式为实谱函数）。$\sum_j u_j^2 k_j$ 在 $q^2/(1-q^2)$ 与 $1/(1-q^2)$ 之间。满足 $s_j>1.01 k_j$ 的部分至多占总和的 $q^{-2}/1.01<1$，由移位求和得到。$k_j>4K$ 的部分至多是去掉前 $2K$ 项后同类和的两倍，趋零。因此 $1\le k_j\le4K,\ s_j\le1.01 k_j$ 的部分占固定正比例。

对任意实数 $x,y$，$u_j|T_j(x)-T_j(y)|$ 等于 $|x|,|y|$ 间与 $[u_{j+1},u_j]$ 相交的长度除以 $1-q$。这些区间内部不交，故平方后求和至多 $(x-y)^2/(1-q)^2$。在 $H$ 本征基下据此对两个能量求和，得
$$
 \sum_j u_j^2(\mathcal E_X(T_j)+\mathcal E_{Y'}(T_j))\le C c_A t^2.
$$
存在上述好指标满足 $\mathcal E_X(T_j)+\mathcal E_{Y'}(T_j)\le C c_A k_j t^2$。取 $k=k_j,s=s_j,T=T_j$。在前 $k$ 个方向 $T=1$，在 $s$ 以后 $T=0$。这一直接的单位间隔足以给相同的检测重叠，并给
$\|(I-V_s V_s^*)(F_i')^*V\|_2\le C\sqrt{c_A k}\, t$。

现取 $G$ 为 $\ker B$ 与 $C_Y^* C_Y\le(20A)^2$ 的交，故 $g_0\ge0.99n$ 对充分大 $n$ 成立。式 (3) 的 $W$ 范数至多 $C A$，误差至多 $C A\sqrt{c_A k}\, t$。使用原网格后，(4) 的容差变成 $C A(\sqrt{c_A}+1/L)\sqrt k$。投影高斯仍有至少 $0.1nk$ 个好方向。先取足够小的 $c_A$，再取充分大的 $n$，无条件小球概率至多 $e^{-c' nk}$。网点对数为 $o(nk)$，故 (10) 成立。此时用 $\gamma=c_A t^2/2$，$d=O_A(L/t^2)$。在 (8) 的归一化上界中先令 $n\to\infty$，(9) 使该 $d$ 涉及的误差消失。剩余坏支概率至多 $C/A^2+o(1)$，其变分代价系数与 $A$ 无关。最后令 $A\to\infty$ 即证。
