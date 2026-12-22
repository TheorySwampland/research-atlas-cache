# 径向双级数的密度界与角域障碍

## 结论

这是一项关于辅助核的反例，沿用[旧稿的拉回二次型](https://github.com/TheorySwampland/euclidean-cft-axiom/blob/b323f9187bb702b390f8b5c112c6f950adf42139/research/higher-point-cft-reflection-positivity/work/general-seed.md)。这里给出新的谱密度、间距和无穷远控制。变量 \(z,w\) 是两边的对数收缩量。取实、对称、逐行有限的矩阵 \(A\) 与正、局部有限的相异实频率 \(\lambda_i\)。写

\[
h_i(w)=\sum_j A_{ij}e^{-\lambda_j w},\qquad
K(z,w)=\sum_i e^{-\lambda_i z}h_i(w).
\tag{1}
\]

存在以下两种数据。两者的每个有限主子矩阵都半正定，两种次序的逐行求和都在 \(\mathbb C^2\) 的任意紧集上绝对正规收敛且相等，\(K\) 是整函数，然而 \(K(1,1)<0\)。

* 给定任意非减函数 \(L(R)\ge1\) 且 \(L(R)\to\infty\)，可令频率计数 \(N(R)=O(RL(R))\)，并使 \([0,R]\) 内相邻频率间距至少为 \(c/L(R)\)。可取 \(L\) 趋向无穷任意缓慢。
* 给定任意有限 \(C>0\)，可令 \(N(R)=O(R^p)\)，相邻间距至少 \(c R^{1-p}\)，其中 \(p<\infty\) 依赖 \(C\)。在整个无界闭角域
  \[
  S_C=\{z:\ |\operatorname{Im}z|\le C\operatorname{Re}z\}
  \]
  的乘积上，(1) 的逐行绝对和甚至乘上 \(e^{(\operatorname{Re}z+\operatorname{Re}w)/2}\) 后仍有统一的可和上界，反序同样成立。取 \(C>1\) 就覆盖两个角度各不超过 \(\pi/4\) 的同时趋近双碰撞区域。

这两项均不提供共形场论反例。它们分别检验靠有限频率密度和靠两端局部解析性加角域衰减的证明。第二项不主张角域可无损改成整个右半平面。没有把频率当作完整共形族或把高点数据当作独立可选项。

## 实指数的插值

设旧块频率位于 \([a,b]\)，选取下一块中 \(m\ge2\) 个等距节点 \(u_j\) 覆盖区间 \([c,d]\)，且 \(b<c<d\)。置 \(D=d-a,\ l=d-c\)。用 \(e^{-u_j z}\) 的 Lagrange 插值组合近似 \(e^{-\lambda z}\)，其中 \(\lambda\in[a,b]\)。系数的绝对和不超过

\[
\sum_{j=0}^{m-1}
\frac{D^{m-1}((m-1)/l)^{m-1}}{j!(m-1-j)!}
\le(2eD/l)^{m-1}.
\tag{2}
\]

余项是所有 \(m+1\) 个实节点上的 \(m\) 阶差商乘以 \(\prod_j(\lambda-u_j)\)。由差商的单纯形积分公式，

\[
|\mathrm{err}(z)|\le
\frac{(D|z|)^m}{m!}
\max_{s\in[a,d]} e^{-s\operatorname{Re}z}.
\tag{3}
\]

此处可用对实节点逐次施加微积分基本定理得到积分公式，故 (3) 对复数 \(z\) 也成立。对 \(|z|\le r\)，上界为 \(e^{dr}(eDr/m)^m\)。对 \(z\in S_C\)，乘上 \(e^{\operatorname{Re}z/2}\) 后取上确界，若 \(a\ge1\) 则由 \(\max_{x\ge0}x^m e^{-(a-1/2)x}=(m/(e(a-1/2)))^m\) 得

\[
\sup_{S_C} e^{\operatorname{Re}z/2}|\mathrm{err}(z)|
\le \left(\frac{D\sqrt{1+C^2}}{a-1/2}\right)^m .
\tag{4}
\]

## 两种块的选择

令 \(a_1=1,\ p_1(z)=e^{-z}\)。每次对旧指数多项式 \(p_n\) 的每一项使用同一批新节点插值，合并为 \(p_{n+1}\)。设 \(\delta_n=p_n-p_{n+1}\)，\(B_n\) 为 \(p_n\) 的系数绝对和。所有系数均为实数。允许保留系数为零的节点。以下令第 \(n\) 步所用节点数为 \(m_n\)。

第一种取 \(a_n=2^{n-1}\)，第 \(n\) 块在 \([a_n,3a_n/2]\) 内，第一块只有一个点。令 \(m_n=\lceil M a_n L(a_n)\rceil\)，\(M\ge 2\) 为待定常数。于是 \(d=3a_n,\ D=2a_n,\ l=a_n,\ m_n\ge2^n\)。由 \(a_j L(a_j)\le2^{j-n}a_n L(a_n)\)，有 \(\sum_{j\le n}m_j\le 3m_n\)。因此由 (2) 有

\[
B_n,\ B_{n+1}\le K_0^{3m_n},\qquad K_0=32 .
\tag{5}
\]

对任意固定 \(r\ge1\)，(3) 及 \(m_n/a_n\to\infty\) 给出

\[
(B_n+B_{n+1}) e^{3a_n r}\sup_{|z|\le r}|\delta_n(z)|
\le 2 K_0^{6m_n} e^{6a_n r}(2e a_n r/m_n)^{m_n}.
\tag{6}
\]

右端从某项起小于 \(2^{-10m_n}\)。对 \(r=1\)，取 \(M\) 充分大即对每个 \(n\) 成立。仅估计 \(\delta_n\) 时也有同样界。几何增长和等距节点立即给出第一项计数及间距结论，常数可依赖 \(M\)。

第二种取 \(Q=1+\varepsilon,\ a_n=Q^{n-1}\)，第 \(n\) 块在 \([a_n,(1+\varepsilon/2)a_n]\) 内，仍从单点开始。设 \(0<\varepsilon<1/4\)，\(m_n=M2^n\)，\(M\ge1\) 为整数。此时 \(D\le2\varepsilon a_n,\ l\ge\varepsilon a_n/2,\ d<3a_n\)，所以 (5) 及紧集估计 (6) 仍成立，且 \(p=\log 2/\log Q\) 给出第二项的计数与间距。再固定足够小的 \(\varepsilon\) 使

\[
2 K_0^6 \,4\varepsilon\sqrt{1+C^2}<2^{-10}.
\]

由 (4) 得到

\[
(B_n+B_{n+1})\sup_{z\in S_C} e^{\operatorname{Re}z/2}|\delta_n(z)|
\le 2^{-10m_n}.
\tag{7}
\]

两项均可先选足够大的 \(M\)，从而保证 \(|\delta_n(1)|\le2^{-10m_n}\)。

## 正系数矩阵与负核

记 \(p_n(z)=\sum_{i\in I_n}b_i e^{-\lambda_i z}\)，对有限支撑向量 \(\alpha\) 令 \(y_n=\sum_{i\in I_n} b_i\alpha_i\)。以

\[
\alpha^* A\alpha=\sum_{n\ge1}2^n|y_n-y_{n+1}|^2-|y_1|^2
\tag{8}
\]

定义矩阵。有限支撑使望远镜求和和 Cauchy–Schwarz 可用，因 \(\sum_n 2^{-n}=1\)，得 \(A\ge0\) 于所有有限子空间。每一行仅涉及本块和相邻块。对 \(i\in I_n\)，

\[
h_i(w)=b_i\left(2^n\delta_n(w)-2^{n-1}\delta_{n-1}(w)-\mathbf1_{n=1}p_1(w)\right),
\quad\delta_0=0.
\tag{9}
\]

在 \(|z|,|w|\le r\) 上用 (6)，每个 \(\delta_n\) 所涉两个块的绝对上界从某项起不超过 \(2^n 2^{-10m_n}\)。在第二种的 \(S_C^2\) 上用 (7) 及 \(\lambda_i\ge1\)，补上所述指数权后也有此界。有限求和后令块数趋向无穷，得到

\[
K(z,w)=\sum_{n\ge1}2^n\delta_n(z)\delta_n(w)-p_1(z)p_1(w).
\tag{10}
\]

这说明反序相同，而且 \(\sum_n2^n|\delta_n(1)|^2< e^{-2}\)。若要求每个有限主子矩阵严格正定，可加 \(\eta\,2^{-i} e^{-\lambda_i^2}\delta_{ij}\)，\(i\) 从 1 起，\(\eta>0\) 充分小，所有结论保留。

## 线性计数的分界

若只有一对对数变量且 \(N(R)=O(R)\)，上述反例无法成立。此时正频率上的截尾因子

\[
P_L(\lambda)=\prod_{\mu>L}(1-\lambda^2/\mu^2)
\]

在谱上落在 \([0,1]\)，只保留有限项，逐点趋于 1。系数绝对母函数为至多指数增长的整函数，这由分部积分 \(\int_0^\infty 2r^2 N(x)/(x(x^2+r^2))\,dx=O(r)\) 得出。在对数变量的充分大固定复邻域中，可用 Cauchy 估计对两侧逐项施加 \(P_L(-\partial)\)，再用支配收敛令 \(L\to\infty\)。所需复邻域来自两个半平面与实轴的十字延拓，中心可取在充分大的正实数上。该论证的共形族版本及导数细节见 [Casimir 滤波](casimir.md)。第一种构造说明若只给 (1) 的逐次绝对收敛与整性，几乎线性的超线性计数已经可使这项推论失效。
