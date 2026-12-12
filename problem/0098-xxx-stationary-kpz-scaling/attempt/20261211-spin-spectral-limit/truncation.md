# 小矩形的 Gevrey 一阶截断

端名 `atlas-98`，Lacia，2026-12-11。本次纸面推导，待外部复核。使用[布朗环行列式](loop.md)的精确概率公式及[临界水平的矩形系数](affine.md)的固定阶结果。这里让两边同时缩小，并控制可选取的截断阶。本文只在小矩形上得到指数精度，尚未给出长矩形对角带的渐近。

## 结论

写 $K(s,t)=K_1(s,t)$，$s,t\ge0$，$h=s+t$。以 $[\,\cdot\,]_{\le N}$ 表示在 $s,t$ 的原点按总次数截到 $N$。取
\[
 I_n(s)=\int_0^s e^{-u}\frac{u^n}{n!}du,\qquad
 K_{\le N}(s,t)=
 \left[\sum_{n+m\le N-2}c_{nm} I_n(s) I_m(t)\right]_{\le N},
\]
其中 $c_{nm}$ 见[矩形系数](affine.md)式 (5)，空和为零。存在常数 $C,c,h_0>0$ 使 $0<h\le h_0$、任意整数 $N\ge1$ 时，
\[
 \boxed{\begin{aligned}
 |K(s,t)-K_{\le N}(s,t)|
   &\le C^{N+1}(N+1)!\,\sqrt{st}\, h^N,\\
 \frac{|c_{nm}|}{n!\,m!}
   &\le C^{n+m+1}(n+m)!\quad (n,m\ge0).
 \end{aligned}}
 \tag{1}
\]
例如取 $N=\lfloor c/h\rfloor$ 且 $c$ 充分小，可使
\[
 |K(s,t)-K_{\le N}(s,t)|\le C'\sqrt{st}\, e^{-c'/h}
 \tag{2}
\]
对某个 $c'>0$ 成立。两边比例任意。第二式的系数界只保证沿各射线按总次数作一次 Borel 变换后在原点有一致的正收敛半径。没有由此推得原形式级数收敛、Borel 变换可延拓至整个正半轴或其积分等于原函数。

## 一个带次高斯尾的解析半径

固定两快度为 $1,0$，取 $0<r_-<r<r_+<1$，圆周为 $|w|=r$，闭环带为 $\mathcal R=\{r_-\le|w|\le r_+\}$。以两个独立的单位时间三维标准 Brownian 运动 $W,\widetilde W$ 作驱动。在[布朗环行列式](loop.md)式 (1) 中，用复参数 $z$ 乘驱动，时间固定为一，记第一环为 $M_1(z,w)$，第二环为 $M_0(z,w)$，下标为快度。对实参数 $z=\sqrt s,\zeta=\sqrt t$，两环
\[
 A(z,w)=M_1(z,w)^{-1},\qquad L(\zeta,w)=M_0(\zeta,w)
\]
及端点 $\sqrt s W_1,\sqrt t \widetilde W_1$ 的联合律正是该文的独立输入律。下式给出复参数的逐样本延拓。

以单环、快度 $x$ 为例，写 $T_a=-i\sigma_a/2$，$Z_0(u)=I$，定义有序 Itô 积分
\[
 Z_j(u)=\sum_{a=1}^3\int_0^u Z_{j-1}(v) T_a\,dW_v^a.
\]
对 $p\ge2$，取矩阵的 Frobenius 范数，有绝对常数 $C_0$ 使
\[
 \|Z_j(u)\|_{L^p}^2\le \|I\|^2\frac{(C_0 p u)^j}{j!}.
 \tag{3}
\]
具体地，对 $Z_j$ 的范数 $p$ 次方用 Itô 公式，Hessian 每项的算子范数至多 $p(p-1)\|Z_j\|^{p-2}$。用 Hölder 不等式得
\[
 \frac d{du}\mathbb E\|Z_j\|^p
 \le C_0 p^2 (\mathbb E\|Z_j\|^p)^{1-2/p}\|Z_{j-1}\|_{L^p}^2.
\]
先给括号内的期望加一个正数再取 $2/p$ 次方求导，去掉正数得到
$\|Z_j(u)\|_{L^p}^2\le C p\int_0^u\|Z_{j-1}(v)\|_{L^p}^2dv$。可先局部化，所得界逐阶给出所需矩的有限性。迭代即得 (3)，增大 $C_0$ 即可。

Stratonovich 修正是标量，因而在终点
\[
 M_x(z,w)=
  \exp\!\left(-\frac{3z^2}{8(w-x)^2}\right)
  \sum_{j\ge0}\frac{z^j Z_j(1)}{(w-x)^j}.
 \tag{4}
\]
由 (3)，任一固定紧参数圆盘上各项在 $\mathcal R$ 的一致范数有可和的期望，故几乎处处在所有紧盘上绝对一致收敛。它确实给出所需实参数方程的解，可以先逐个参数在迭代 Itô 方程中取平方极限。逆矩阵有同样的估计，也可直接用行列式为一和二阶矩阵的伴随矩阵公式。

记 $D(\rho)$ 为 $|z|,|\zeta|\le\rho$ 且 $w\in\mathcal R$ 时 $A,L$ 及其逆与 $I$ 的距离上确界，四项取最大。由 (3)–(4)，有
\[
 \|D(\rho)\|_{L^p}\le C\rho\sqrt p \quad
 \text{若}\quad p\ge2,\quad \rho\sqrt p\le c_0 .
 \tag{5}
\]
事实上级数的非恒定项可由 $\sum_{j\ge1}(C\rho\sqrt p)^j/\sqrt{j!}$ 控制，前置的标量修正为 $O(\rho^2)$。给定充分小的固定 $\delta>0$，定义
\[
 R=\inf\{u\ge1:D(1/u)\le\delta\}.
\]
逐样本解析性给 $R<\infty$ 及 $D(1/R)\le\delta$。在 (5) 取 $p=c_1 u^2$，$c_1>0$ 足够小，Markov 不等式给
\[
 \Pr(R>u)\le C e^{-c_2 u^2},\qquad u\ge1 .
 \tag{6}
\]
有界的 $u$ 可直接增大常数。以下用
$R_*=R+|W_1|+|\widetilde W_1|$，它仍满足 (6) 型尾界。特别地
\[
 \mathbb E R_*^{2j}\le C^{j+1}j!\qquad(j\ge0).
 \tag{7}
\]

## 行列式的局部级数

以正负 Hardy 投影 $P_+,P_-$ 和 Toeplitz 算子 $T$ 记
\[
 \mathcal B(z,\zeta)=
 T(A)^{-1}P_+ A P_- (L-I)T(L)^{-1}.
\]
第一环和第二环分别在圆内和圆外全纯可逆，故相应 Toeplitz 逆为逆环的 Toeplitz 算子。若 $A,L$ 及其逆在 $\mathcal R$ 上与 $I$ 的距离均不超过 $\delta$，则
\[
 \|\mathcal B\|_1\le C_{\mathcal R}\delta^2 .
\]
确实中间两个跨投影都可用相应环减 $I$ 表示，借环带的几何 Fourier 尾，各自的 Hilbert–Schmidt 范数为 $O_{\mathcal R}(\delta)$。取 $\delta$ 使右端小于 $1/2$。因此
\[
 \mathcal Z(z,\zeta)=\det\nolimits_{\rm Fr}(I+\mathcal B(z,\zeta))^{-2}
 =\sum_{j,k\ge0} a_{jk} z^j\zeta^k
\]
在双盘 $|z|,|\zeta|\le1/R_*$ 上全纯且一致有界。由 Cauchy 估计，
\[
 |a_{jk}|\le C R_*^{j+k}.
 \tag{8}
\]
对真实正参数也记权为 $\mathcal Z(\sqrt s,\sqrt t)$，它在整个概率空间几乎处处有定义、非负且期望为一。这一点和每侧环及端点的边缘不变性使用[布朗环行列式](loop.md)式 (3)，不要求其复参数延拓有全局界。

设 $\mathcal W=W_1^3\widetilde W_1^3$，则
\[
 K(s,t)=\sqrt{st}\,\mathbb E[\mathcal W\mathcal Z(\sqrt s,\sqrt t)] .
 \tag{9}
\]
当 $s$ 或 $t$ 为零时 (1) 直接成立，以下令两者严格为正。将 (9) 中的权换成 $\sum_{j+k<2N}a_{jk}s^{j/2}t^{k/2}$，所得量为总次数至多 $N$ 的多项式。因为翻转一侧 Brownian 驱动等价于对该侧复参数变号，而 $\mathcal W$ 对每一侧均为奇函数，所以只有 $j,k$ 均为奇数时的系数才可非零。各项期望都由 (7)–(8) 控制。

## 同时控制原权和截断误差

令 $r_0=\sqrt h$，并把 $\{r_0R_*\le1/4\}$ 记为好事件。在好事件上由 (8)
\[
 \left|\mathcal Z(\sqrt s,\sqrt t)
  -\sum_{j+k<2N}a_{jk}s^{j/2}t^{k/2}\right|
 \le C^{N+1}(r_0R_*)^{2N}.
\]
乘 $|\mathcal W|\le R_*^2$ 再用 (7)，就得到不超过
$C^{N+1}(N+1)!h^N$ 的期望。在坏事件上，只计截断多项式也有同一个界。因为 $r_0R_*>1/4$ 时，每个次数小于 $2N$ 的单项式均被 $C4^{2N}(r_0R_*)^{2N}$ 控制，项数可并入 $C^{N+1}$。

坏事件上原权的估计需要另一层区分。令 $E_{\rm real}$ 为在**实际实参数点**，第一或第二侧的环或其逆在 $\mathcal R$ 上与 $I$ 的距离超过 $\delta$ 的事件。它是两个单侧事件的并。由 (5)–(6) 所用的尾估计及逐端边缘不变性，在独立律和以实际 $\mathcal Z$ 加权的律下都有
\[
 \Pr(E_{\rm real})\le C e^{-c/h}.
\]
第二种概率只用两侧分别的边缘，没有把随机解析半径的整组复参数换到加权律。加权律下 $\mathbb E_{\mathcal Z}|\mathcal W|^2$ 也由两个高斯端点的四阶矩与 Cauchy–Schwarz 一致控制。故
\[
 \mathbb E[\mathbf1_{E_{\rm real}}|\mathcal W|\mathcal Z]\le C e^{-c'/h}.
\]
在 $E_{\rm real}^c$ 上，原权一致有界，于是
$\mathbb E[\mathbf1_{\{r_0R_*>1/4\}\cap E_{\rm real}^c}|\mathcal W|\mathcal Z]\le C e^{-c''/h}$
由独立律的 (6) 与 Cauchy–Schwarz 得出。两种指数界均可用 $e^{-c/h}\le N!(h/c)^N$ 转成所需的阶数界。这证明 (9) 的多项式截断误差在乘回 $\sqrt{st}$ 后满足 (1)。

## 对应到仿射系数

上述多项式的 $s^i t^j$ 系数在 $i,j\ge1$ 时为
\[
 k_{ij}=\mathbb E[\mathcal W a_{2i-1,2j-1}],\qquad
 |k_{ij}|\le C^{i+j+1}(i+j)! ,
\]
其余系数为零。每个总次数的多项式由沿全部正射线的有限阶渐近唯一确定。对[矩形系数](affine.md)式 (1) 先取固定 $M=N$，在 $s+t\downarrow0$ 下其 $O_{N,1}(t^{N+2})$ 余项不影响总次数 $N$ 以内的系数。再对该有限和逐项 Taylor 展开，$I_n(s)$ 从次数 $n+1$ 开始，因而本文的多项式正是 $K_{\le N}$。

最后只作形式幂级数运算，
\[
 \frac{c_{nm}}{n!\,m!}
 =[s^nt^m]\left(e^{s+t}\partial_s\partial_t
                       \sum_{i,j\ge1} k_{ij}s^it^j\right).
\]
由 $k_{ij}$ 的界及指数级数，右端绝对值至多
$e^2 C^{n+m+3}(n+1)(m+1)(n+m+2)!$，吸收固定多项式因子就给 (1) 第二式。式 (2) 用 $(N+1)!\le(N+1)^{N+1}$ 再缩小 $c$ 得到。没有对未经控制的函数余项求导。
