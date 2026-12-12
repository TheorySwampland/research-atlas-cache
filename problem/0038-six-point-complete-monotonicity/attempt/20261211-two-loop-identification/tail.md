# 四至八圈的高阶导数和完整振幅的边界邻域

**定理 6（有限圈，全部高阶）**　以 [留数核对](residue.md) 所列有限圈六边形函数解及其解析欧氏支为物理输入。取 Atlas 的 $F_L=(-1)^L\mathcal E^{(L)}$，$Q=(0,1)^3$，$\mathcal D_n=(-1)^{|n|}\partial_u^{n_1}\partial_v^{n_2}\partial_w^{n_3}$。对每个 $3\le L\le8$，存在 $N_L<\infty$ 和 $\epsilon_L>0$，使得

$$
\boxed{\mathcal D_n F_L(u,v,w)>0
\quad\text{若}\quad (u,v,w)\in Q,\qquad
\max_i n_i\ge N_L\ \ \text{或}\ \ \min(u,v,w)<\epsilon_L .}
\tag{21}
$$

特别地，前一项在整个 $P$ 对所有足够高的总阶统一成立，后一项覆盖完整振幅在任一零面附近的所有独立导数，含函数值。这里的小邻域宽度与其它坐标以及三个导数阶数都无关。三圈原稿已有更强的全域候选，本篇的主要增量是四至八圈。

本篇还给出系数和导数的**一致相对渐近式**。记 $P_1=Y/2$，$H=E_\star-Y^2/8$，$H_c=H(1,1,1)=-5\zeta_4/2$。定义显式比较函数

$$
K_L=\frac{P_1^L}{L!}+\frac{P_1^{L-2}}{(L-2)!}(H-H_c).
\tag{22}
$$

令 $U=1+\max\{\log(1+\max n_i),-\log\min(u,v,w)\}$，则

$$
\frac{\mathcal D_n F_L}{\mathcal D_n K_L}
=1+O_L\!\left(\frac{1+\log U}{U}\right)\quad(U\to\infty)
\tag{22a}
$$

在 $Q$ 的全部点和全部指标上一致。$H_c$ 的平移只用于比较函数，振幅没有平移。剩下的风险限于有限阶、远离三张零面的区域。本篇不提供 $N_L,\epsilon_L$ 的数值，不声称已经核完剩下的有限部分或全圈主问题。

[定理 16](higher/origin.md) 另从共线与三变量原点条件推出所需的联合留数次数。[定理 18](higher/correction.md) 给出误差的首项和三至八圈的最优性。[九圈延伸](higher/ninth.md) 另列公开符号与函数候选的假设和核对。

## 1　两个正因子

用 $x=1-u,y=1-v,z=1-w$，记 $[x^iy^jz^k]$ 为在 $(1,1,1)$ 取这些坐标的 Taylor 系数。由 [解析引理 A](transfer.md)，涉及的振幅在单位多圆盘绝对收敛。$E_\star$ 在这里是二圈物理解，亦可直接用其显式根式作一般点的迭代积分输入和 [解析延拓](identification.md) 验证引理 A。具体地，$x_i^\pm=u_i/z_\mp$，由 $\prod_i(u_i-z_\pm)=-z_\pm\prod_i(1-u_i)$ 得 $x_i^+/x_i^-=\prod_j y_j$ 及 $(1-x_i^+)/(1-x_i^-)=\prod_{j\ne i}y_j$。再用 $x_i^+x_i^-=u_i/(u_j u_k)$、$(1-x_i^+)(1-x_i^-)=(1-u_j)(1-u_k)/(u_j u_k)$，就能把所需 $d\log$ 写成九字母的常系数组合。$P_1$ 是三个正级数之和。具体地，写 $g(x)=f(1-x)/2$，

$$
g(x)=\sum_{i\ge1}\frac{H_i}{2i}x^i,\quad H_i=\sum_{m=1}^i\frac1m,\qquad
i[x^i]g(x)^a\sim \frac{2a}{4^a}(\log i)^{2a-1}\quad(a\ge1).
\tag{23}
$$

级数由 $g'$ 得，渐近由 $g=T_u^2/4+\zeta_2/2+O(u(1+T_u))$ 和 [引理 B 的一元系数估计](transfer.md) 得。$H-H_c$ 的 Taylor 系数全部非负，因为 [式 (17)–(18)](identification.md) 已证 $H$ 的正阶带符号导数在 $Q$ 为正且在角点连续。因此 $K_L$ 的系数全部非负。

**所有正指标的二圈下界**　设 $A(v,w)=\int da\,db/N$，$N$ 同 [直接证明 (2)](two-loop.md)。对 $0<B=ab<1$ 和 $r\ge1$，将 (2) 中的 $c$ 积分作 $q=cB/[1-c+cB]$ 代换，

$$
[x^r]L((1-x)B)=\int_0^1\frac{q^r\,dq}{B+(1-B)q}\in\left[\frac1{r+1},\frac1r\right].
$$

在 [式 (18)](identification.md) 的轮换式中，$-\Phi_v-\Phi_w$ 对 $y,z$ 的展开有正权，$\int_u^1\Phi_{vw}(t,v,w)\,dt=\int_0^x\Phi_{vw}(1-s,v,w)\,ds$ 也有非负系数。对 $j,k\ge1$ 有

$$
4jk[x^ry^jz^k]H\ \ge\
\frac{[y^{j-1}z^{k-1}](-A_v-A_w)}{r+1}
=\frac{j A_{j,k-1}+k A_{j-1,k}}{r+1},
$$

其中 $A_{mn}=[y^mz^n]A$。由 [式 (20)](wilson.md) 的参数代换，

$$
A_{mn}=\int_{(0,1)^2}\frac{(1-\alpha)^m(1-\beta)^n}{1-\alpha\beta}\,d\alpha\,d\beta\ge\frac1{(m+1)(n+1)}.
$$

这些操作可由非负级数换序或在小多圆盘上一致收敛得到。因此

$$
\boxed{rjk[x^ry^jz^k]H\ge\frac1{16}\left(\frac1j+\frac1k\right)\quad(r,j,k\ge1).}
\tag{24}
$$

本机 `work/four-loop-bulk/density-threshold.md` 用了同一个标量面矩来证明固定两指标的渐近。这里的下界对三个正指标同时有效。

## 2　任意失衡的指标

令 $b=2L-5\ge1$，$m^+=\max(1,m)$，$h_m=1+\log m^+$，$q_n(F)=\prod_{\nu=1}^3 n_\nu^+\,[x^{n_1}y^{n_2}z^{n_3}]F$，$s$ 为非零指标数。由对称性设 $i\ge j\ge k$ 为排序后的指标。设 $R=F_L-K_L$。

**余量上界**　[精确留数式 (B)](residue.md) 对 $R$ 也成立，因为 $K_L-M_L$ 的投影次数至多 $2L-4$。[传递引理 B](transfer.md) 先给 $|q_n(R)|=O_L(h_i^b)$。下面利用三变量次数少一阶的加强，证明对所有指标

$$
|q_n(R)|\le C_L h_i^{b-1}\left(1+\frac{h_i h_k}{k^+}\right).
\tag{25}
$$

$s\le2$ 时 $k=0$ 已得。设 $s=3$，按引理 B 证明中的子集 $I$ 展开。

* $|I|=0$ 的项有界，$|I|=3$ 时对数总次数至多 $b+2$，取系数后至多 $b-1$。
* $|I|=1$ 时对数次数至多 $b+1$，其余两维各给 $O((1+\log m)^M/m)=O(m^{-1/2})$ 的归一化因子，两者相乘至多 $O(1/k)$。
* $|I|=2$ 时对数总次数至多 $b+2$，其中不高于 $b+1$ 次的项已满足要求。恰为 $b+2=2L-3$ 次的项在余下坐标 $u'$ 的零幂已被减去，首次幂为 $u'$ 乘至多二次的 $T'=-\log u'$ 多项式。因为权不超过 $2L$，含正幂的项总对数次数至多 $2L-1$，见 [联合展开](transfer.md)。更高幂给 $O(|u'|^2(1+|T'|)^M)$。对 $m\ge1$，$m[(1-u')^m]$ 所表示的归一化提取在首次幂部分上为 $O(h_m/m)$。这是 (A6) 中 $p=1,2$ 的系数 $1/m,2H_{m-1}/m$ 作一次差分后乘 $m$，有限初项可调大常数。更高幂用同一轮廓得到 $O(h_m^M/m^2)=O(h_m/m)$。因 $m\ge k$，$h_m/m\le h_k/k$。另外两维至多剩 $b$ 次，对应 (25) 右端第二项。

**比较函数的下界**　对充分大的 $i$，有与 $j,k$ 无关的 $c_L>0$，使

$$
q_n(K_L)\ge c_L h_i^b\left(h_j h_k+\frac{h_i}{k^+}\right).
\tag{26}
$$

从 $P_1^L/L!$ 中只留 $L-s+1$ 份 $g(x)$，对其余每个非零指标留一份对应的 $g$。由 (23) 得下界为常数乘 $h_i^{2L-2s+1}h_jh_k$。$s\le2$ 时已足够。对 $s=3$，还在 (22) 第二项中只取 $g(x)^{L-2}$ 与 $[y^jz^k]H$ 的卷积。在 $H$ 上分配 $x$ 次数 $1\le r\le i/2$，在 $g^{L-2}$ 上分配 $i-r$。由 (23)–(24)，该和至少是正的常数乘

$$
h_i^b\left(\frac1j+\frac1k\right)\sum_{1\le r\le i/2}\frac1r
\ge c\,\frac{h_i^{b+1}}k .
\tag{27}
$$

这一步在只剩一个指标很大时特别重要。单用 $P_1^L$ 会少一个决定性的对数。

合并 (25)–(26)，利用 $k^+\le h_i$ 时 $h_k\le1+\log h_i$，$k^+>h_i$ 时分母第一项有 $h_j h_k$，可得

$$
\boxed{\left|\frac{q_n(F_L)}{q_n(K_L)}-1\right|
\le C'_L\frac{1+\log h_i}{h_i}\qquad (i\text{ 充分大}).}
\tag{28}
$$

这给出全部充分大指标的严格正系数，允许任意不平衡的增长方式。

## 3　从角点到所有点及全部导数

在 $Q$ 上，$\mathcal D_n$ 对应 $x,y,z$ 的普通正向偏导。其作用于幂级数时只使用逐坐标不小于 $n$ 的系数，权重非负。因而 (28) 直接给出大阶导数的一致相对误差 $O_L((1+\log h_N)/h_N)$，其中 $N=\max n_i$。分母 $\mathcal D_nK_L$ 在 $Q$ 内总为正，由 (23) 与 $L\ge3$ 即知。

当 $T=-\log\min(u,v,w)$ 很大时，另证全体阶数上 $O_L((1+\log T)/T)$ 的相对误差。若只要求趋于零，可直接截去 (28) 未控制的有限个系数。它们及全部导数一致有界，而对每个固定 $n$，$\mathcal D_n P_1^L$ 在任一坐标趋零时一致发散。后一点只需给其它每个被求导的坐标各分配一份 $g$，其余至少一份全部给趋零坐标。

为保留速率，设 $u=e^{-T}$，$x=1-u$。固定另外两维求和指标 $a,d\ge0$，逐行比较。第一维为 $m$ 的归一化系数 $q_{(m,a,d)}$ 在求 $p=n_1$ 阶导数时乘的权是

$$
\omega_m\theta_m=\frac{x^m}{m^+}\cdot x^{-p}m^{\underline p}
$$

（$m<p$ 时为零）。$\theta_m$ 非负不减。$M=\lceil e^{T/2}\rceil$。若 $\max(m,a,d)\ge M$，由 (28) 已有目标相对界。余下只需对 $a,d<M$ 的行估计 $m<M$ 部分的绝对误差。

记 $l=\min(a^+,d^+)$。在低段有 $h_i=O(T)$，且 $h_k/k^+\le h_l/l+h_m/m^+$。用 $\sum_{m<M}\omega_m=O(T)$ 与 $\sum_m\omega_m h_m/m^+=O(1)$，(25) 给出低段加权误差至多

$$
C_L\theta_M T^b(1+T h_l/l).
$$

若 $\theta_M=0$，低段没有贡献。否则在 $M\le m\le e^T$ 上 $k^+=l,\ h_i\ge T/2$，且 $\sum_{M\le m\le e^T}\omega_m\ge cT$，因为此段 $x^m$ 一致远离零。仅这一段的比较函数加权和由 (26) 至少为

$$
c_L\theta_M T^{b+1}(1+T/l).
$$

两式之比为 $O_L((1+\log T)/T)$，分 $l\le T$ 和 $l>T$ 即知。对其它两维按非负导数权求和，得到不依赖阶数和其余坐标的相对估计。与高阶估计择强者即得 (22a)，故 (21) 成立。

## 4　对原题的含义

* 在四至八圈，若出现负号，它只能出现在有限多个导数阶数组合，且三坐标都有共同的正下界。在 $P$ 中还要满足 $u+v+w+2\sqrt{uvw}<1$，因此候选反例落在 $Q$ 内一个紧集。有限是存在性结论，这里还没有得到可枚举的显式规模。
* (28) 还给出更强的代数事实。以 $1-u,1-v,1-w$ 展开的每个完整 $F_L$ 至多有有限个非正系数。四圈原稿 `work/four-loop-simplex.md` 已处理的纯线负项与此相容。未定的三指标符号现在只可能有有限多个例外。即使在角点发现负 Taylor 系数，仍须检验它在 $P$ 上是否被更高项补偿。
* 对任意给定的更高 $L$，只要其欧氏函数满足 [引理 A 的物理输入](transfer.md) 及 (B)，同一证明有效。这里未假定八圈后的振幅自动满足这些条件，也没有把对数振幅的逐圈正性当作归纳前提。
