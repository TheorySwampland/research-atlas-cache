# 交替长度的精确扩散判据

2026-12-12 UTC。把实际链的联合极限化为一个从有限阶对易子得到的非负量趋零。正向误差界用一维 Riccati 方程直接证明，逆向引用 de Branges 唯一性。还给出把 Lanczos 乘积极限传递到 Abel 响应的充分条件，不预设零频极限与近似阶数可以交换。最后的长度平衡尚未在本链证明。

## 量与定理

使用 [对称电流与压缩生成元](source.md)。在动量 $k$ 处以 $v_0=j/\sqrt{2g^2}$ 为单位种子，对 $K_k=Q L_k Q|_{e^\perp}$ 作 Lanczos 递推，
$$
K_k v_n=b_{n+1} v_{n+1}+b_n v_{n-1},\qquad b_0=0 .
$$
各 $b_n=b_n(k)>0$（$n\ge1$），对角元为零。定义交替长度
$$
c_0=1,\qquad c_n=\frac{1}{b_n^2 c_{n-1}},\qquad
T_n=\sum_{j<n}c_j .
\tag{1}
$$
在 $[T_n,T_{n+1})$ 上令 $a_k=0$（$n$ 偶）或 $a_k=1$（$n$ 奇），置
$$
A_k(s)=\int_0^s a_k(r)\,dr.
$$
这是一个由停顿段和斜率一的上升段交替拼成的折线。$T_n\to\infty$。对 $0<p<1$ 令
$$
\mathcal B_p(k)=\int_0^\infty e^{-x}
\left| k^2 A_k(x/k^2)-p x\right|\,dx,\qquad k\ne0 .
\tag{2}
$$

**定理。** 原题等价于存在 $p\in(0,1)$ 使 $\mathcal B_p(k)\to0$，且
$$
D=\frac{2g^2}{\chi}\sqrt{\frac{p}{1-p}} .
\tag{3}
$$
(2) 只在 $k$ 上取一个极限，不再要求对一族频率假设预解式收敛。它检查的是从零点开始的累计长度在每一有限重标区间上是否渐近成为直线。正向不需要任何尾部可积性或低频谱光滑性假设。$p$ 不能随 $k$ 变化。

## 实际链的递推与可截长度

$K_k$ 切换 $Y$ 宇称，故对角元为零。若递推终止，便有含 $j$ 的非零有限维不变空间，所有向量为有限跨度。加入 $e$ 后它也是 $L_k$ 的不变空间，因为压缩删去的输出正比于 $e$，而 $L_ke$ 正比于 $j$。这与 [有限跨度引理](packet.md) 对 $S=e^{ik}, W=i\omega/2$ 的结论矛盾。该引理只容许零动量的单一能量方向。因而递推对所有实 $k$ 永不终止。每个固定 $b_n^2$ 都可用实际 Pauli 字内积作有限步计算，并且关于 $k$ 连续。

有与 $k$ 无关的常数 $C,c>0$，对 $n\ge2$，
$$
b_n\le C(n+1),\qquad
\prod_{i=1}^n b_i\le\left(\frac{C n}{\log(n+1)}\right)^n,
\qquad
T_{n+1}\ge c \log^2(n+1).
\tag{4}
$$
第一项由每次对易至多加一格，跨度 $\le R$ 上的作用范数为 $O(R+1)$ 得到。解析向量定理或 Jacobi 的 Carleman 判据都保证有限序列上的递推唯一确定自伴闭包及种子谱。

第二项先用 $\prod_{i=1}^n b_i\le\|K_k^n v_0\|$。展开 $(Q L_k)^n v_0$，把跨度增长的步单列为一类，绝对列和为 $O(1)$，因为只有两端键可增长。$Q$ 修正只在短输出上发生，$\|e(k)\|^2\ge1$，且其绝对列和一致有界。跨度为一的字若投影后出现跨度二，也计一次增长。若全程共 $r$ 个增长步，则跨度始终 $\le r+2$，其它每步列和至多 $C(r+2)$。故绝对路径和至多
$$
C^n\sum_{r=0}^n {n\choose r}(r+2)^{n-r}.
$$
当 $r\le\sqrt n$ 时 $(r+2)^{1-r/n}$ 满足所需上界。否则它至多 $(r+2)\exp(-r\log n/(2n))$，最大值为 $O(n/\log n)$。这证明乘积界。

第三项使用 $\sqrt{c_{j-1}c_j}=1/b_j$，故 $T_{n+1}\ge\sum_{j=1}^n 1/b_j$。令 $U_n=\sum_{j\le n}\log(j/b_j)$。由乘积界和 $\log n!\ge n\log n-n$ 有
$$
U_n\ge n(\log\log(n+1)-C).
$$
分部求和给
$$
\sum_{j=1}^n j^{-1}\log(j/b_j)
=\frac{U_n}n+\sum_{r=1}^{n-1}\frac{U_r}{r(r+1)}
\ge\log n\log\log n-C\log(n+1).
$$
最后按 $1/j$ 加权用 Jensen 不等式于指数函数，即得 $\sum_{j=1}^n b_j^{-1}\ge c\log^2(n+1)$，调整常数处理小 $n$。

因此把 (2) 截在 $x=R$ 后尾部误差至多 $(1+R)e^{-R}$，前段至多用 $\lceil\exp(C\sqrt R/|k|)\rceil$ 级递推（取 $R\ge1$，$|k|\le1$）。这是可截的数学上界，不表示这样的阶数可以实际计算。

## 折线与预解式

记去掉 $2g^2/s(k)$ 的标量响应为
$$
r_k(\eta)=\langle v_0,(\eta-iK_k)^{-1}v_0\rangle,\qquad \eta>0 .
$$
对递推从第 $n$ 项开始的尾矩阵，记首点响应为 $r_{k,n}$。逐点 Schur 补给
$$
r_{k,n}=\frac1{\eta+b_{n+1}^2 r_{k,n+1}} .
$$
因此 $r_k(\eta)$ 可按
$$
\frac1{\eta c_0+\dfrac1{\eta c_1+\dfrac1{\eta c_2+\cdots}}}
\tag{5}
$$
计算。每段的传递可写为在正实尾值 $y$ 上作两类映射。偶段长度 $m$ 作 $y\mapsto y/(1+\eta my)$，奇段长度 $l$ 作 $y\mapsto y+\eta l$。从右向左复合，段首的值分别为 $r_{k,n}/c_n$（偶段）和 $c_n/r_{k,n}$（奇段）。直接代入 (1) 验证。实轴上的这些值严格正且有限。

用迹归一化的正则系统
$$
H_k(x)=\operatorname{diag}(a_k(x),1-a_k(x)),\qquad
J_*=\begin{pmatrix}0&-1\\1&0\end{pmatrix},
\qquad W'=-\zeta W H_k J_*,\quad W(0)=I .
$$
令 $W$ 以分式线性变换作用于上半平面。长 $l$ 的纯第一坐标段传递矩阵为 $\left(\begin{smallmatrix}1&\zeta l\\0&1\end{smallmatrix}\right)$，长 $m$ 的纯第二坐标段为 $\left(\begin{smallmatrix}1&0\\-\zeta m&1\end{smallmatrix}\right)$。在 $\zeta=i\eta$、尾值 $iy$ 时，去掉 $i$ 正是上段两个映射。总迹长度无穷，故 Weyl 系数 $q_{H_k}$ 满足
$$
q_{H_k}(i\eta)=i r_k(\eta).
\tag{6}
$$
具体可在每个截点代入上面对应的正虚尾值，再用 [Eichinger、Lukić、Woracek，式 (2.31)、(2.33) 和定理 2.21](https://link.springer.com/article/10.1007/s00222-026-01460-2) 的极限点与逆谱结论。这里的 $q_H$ 按该文约定，和物理能量向量无关。

## 直接误差界

固定 $d>0$，$p=d^2/(1+d^2)$，后文取 $d=\chi D/(2g^2)$。对从 $x$ 截开的剩余系统，实尾值记为 $y(x)$。由两种传递式，$y>0$，分段满足
$$
y'=\eta((1-a_k)y^2-a_k).
$$
令
$$
s(x)=\int_0^x(a_k(v)+d^2(1-a_k(v)))\,dv,\quad
B(s(x))=(1+d^2)(A_k(x)-p x),\quad
h(s)=\frac{y(x)-d}{y(x)+d}.
$$
于是 $|B'|=1$ 几乎处处，$|h|<1$，有
$$
h'=\alpha h-\tfrac{\alpha}{2}B'(1+h^2),\qquad \alpha=\eta/d.
$$
乘 $e^{-\alpha s}$ 在正半线上积分，再对 $B'$ 分部积分，利用 $B(0)=0$、$|B(s)|\le s$、$|h'|\le2\alpha$，得
$$
\boxed{\left|\frac{r_k(\eta)-d}{r_k(\eta)+d}\right|
\le 3\alpha^2\int_0^\infty e^{-\alpha s}|B(s)|\,ds .}
\tag{7}
$$
这完全是正实预解式估计。若 (2) 趋零，因 $k^2 A_k(x/k^2)-p x$ 一致 Lipschitz，重标折线在每个紧区间上一致趋于 $p x$。取 $\eta=k^2z$，(7) 右边换元 $s\mapsto k^2s$，用 $|B(s)|\le s$ 和 $s(x)$ 与 $x$ 一致可比，即得 $r_k(k^2z)\to d$，在 $z$ 的正紧区间上一致。恢复因子 $2g^2/s(k)$ 时这里的 $s(k)$ 是 [静态易感率](source.md#可复用结论)，从而给出原题。

## 必要性

反过来，若原题成立，(6) 给出 $q_{H_k}(ik^2 z)\to i d$ 对一切 $z>0$。将每段长度乘 $k^2$，即取新 Hamiltonian $\widetilde H_k(x)=H_k(x/k^2)$，其 Weyl 系数正为 $q_{H_k}(k^2\zeta)$。此处 $\operatorname{Im}\zeta>0$。重标折线在任何序列上都可取局部一致收敛子列，因为斜率在 $[0,1]$ 内。极限为某个 $A$，相应的迹一 Hamiltonian 是 $\operatorname{diag}(A',1-A')$。原函数局部一致收敛即给标准的 Hamiltonian 弱收敛。也可对连续紧支测试函数先用分段常数逼近。由上引逆谱定理的连续性，极限 Weyl 系数在正虚轴上为 $i d$，故在整个上半平面恒为 $i d$。常数 Hamiltonian $\operatorname{diag}(p,1-p)$ 的传递恰保持点 $i d$。由迹一规范下的唯一性，$A(x)=p x$。每个子列都只能得到此极限，支配收敛给 (2)。

## 零动量乘积和联合版本

若只固定 $k=0$ 并令 $\eta\downarrow0$，相同证明给出
$$
r_0(\eta)\longrightarrow d\in(0,\infty)
\quad\Longleftrightarrow\quad
A_0(T)/T\longrightarrow p=d^2/(1+d^2)\quad(T\to\infty).
\tag{8}
$$
右到左也直接由 (7) 得到。左到右取任意序列 $T\to\infty$，将各段缩短为原来的 $1/T$ 后应用必要性证明。

例如考虑 [Pinna、Lunt、von Keyserlingk，式 (20)](https://arxiv.org/html/2505.00089v1#S3.SS1) 的乘积
$$
\Pi_n=\frac1{b_n}\prod_{r=1}^{\lfloor n/2\rfloor}\frac{b_{2r}^2}{b_{2r-1}^2}
=\sqrt{\frac{c_{\mathrm{odd}}}{c_{\mathrm{even}}}},
\tag{9}
$$
根号中取相邻的 $c_{n-1},c_n$，奇下标在分子。若整个序列 $\Pi_n(0)\to d\in(0,\infty)$，则每对相邻段长度比趋于指定比率，同奇偶性相邻长度之比趋一。于是每段长度与截至该段的累计长度之比趋零（比较任意固定多个前项再增加项数）。按整对求和并控制被截断的最后一段，就得到 (8)。这一步不假定拼接近似和零频极限可交换，也不需要 $b_n$ 有特定增长形式。

在联合极限中，若 $\Pi_n(k)\to d$ 在 $n\to\infty,\ k\to0$ 的任意联合序列上成立，以上整对比较同样给出 (2)。因为有限初段关于 $k$ 一致有界，而固定多个相邻比率在尾部一致接近目标，任一可能跨越 $x/k^2$ 的单段都不占宏观比例。反之 (2) 只要求累计比例，容许逐项振荡。这里没有证明原链的 $\Pi_n$ 或 (2) 的极限。只知道 $k=0$ 的乘积收敛也不能代替联合结论。
