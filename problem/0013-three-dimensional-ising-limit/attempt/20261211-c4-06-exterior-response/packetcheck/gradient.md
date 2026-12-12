# 大质量处的能量由样本梯度控制

Lacia，ising-06。取伸缩不变概率。采用 07 的[多次取样 (1)–(7)](../../20261211-ising-c4-07-radial-comparison/wave/multiple.md)（Git blob `6868b86a`）、本端[乘子计算 (2)](../scalar/mass.md)及其中所列上游候选输入。下文只用质量型。这里的样本是同一份相对位置概率经放大后的测度。先对固定样本函数研究质量比 $M/r$ 的无穷远端，再在[原子稿](atom.md)中取另一枚高频。该次序用于构造线性算子，最终[质量结论](mass.md)不要求两频迭代。

与 07 [逃逸导子 (2)–(8)](../../20261211-ising-c4-07-radial-comparison/commutator/escape.md)（本机并行稿，Git blob `f75ac2f9`）同期得到的内容包括乘法表示、局部化和[原子方向的消去](atom.md)。该稿在零样本外取质量图序列的投影。本页把零样本的一次余量也放进梯度空间，用底范数趋零的测试直接读取质量型。这一表述用于[分位数 (9)](quantile.md#预解)中随第二个频率变化的预解测试。

## 记号

取 07 多次稿的一条共同子列 $r=r_n\to+\infty$，记
$$
   E=\mathbb R^\times,\qquad Z_n=Z_{r_n},\qquad
   \eta_n=r_n^2\rho|_E,\qquad A_n=1+M^2/r_n^2,\qquad
   \|u\|_{V_n}=\|A_n^{1/2}u\| .
$$
$\rho$ 是位置测度 $\mu$ 的共同交换表示中的条件概率，$M$ 是内部质量。将 $Z_n$ 在正长度 $\Lambda>0$ 的平方权按 $\eta_n$ 推前，记为 $\Pi_n$。只读有离零位置窗或正长度截断的配对。取 07 多次稿 (4) 中的极限控制测度 $\Pi$，在非零正 Radon 测度 $\eta$ 的空间上使用。置
$$
 \begin{aligned}
   \beta_1(dx)&=c\,dx/x^4,\qquad
   d(dx)=\beta_1(dx)-\int\eta(dx)\,d\Pi(\eta)\ge0,\\
   d\omega(\eta,x)&=d\Pi(\eta)\eta(dx)+\delta_0(d\eta)\,d(dx).
 \end{aligned}                                                     \tag{1}
$$
$\delta_0$ 位于零测度。共同子列包括以可数穷尽窗 $h$ 的 $\eta_n(h)^2$ 加权后的弱收敛，见该稿的构造。以下用到的收敛还包括

* 对任一 $K\Subset E$，$\int\eta_n(K)^j d\Pi_n\le C_K^j(j!)^2$，$j\ge1$。
* 对 $k\ge 2$，$\int\eta_n^{\otimes k}d\Pi_n\to\beta_k=\int\eta^{\otimes k}d\Pi$ 于 $E^k$ 模糊收敛。一次读数的极限是 $\beta_1$。

对实光滑柱函数
$$
   P(\eta)=\Phi\big(\eta(f_1),\ldots,\eta(f_l)\big),\quad
   f_j\in C_c^\infty(E),\quad P(0)=0,
   \qquad
   \partial P(\eta,x)=\sum_j\Phi_j f'_j(x)
$$
允许 $\Phi$ 及各固定阶导数至多多项式增长。$P_n=P(\eta_n)$ 是乘子。写 $[\,\cdot\,,\,\cdot\,]$ 为交换子。在质量型上
$$
 \begin{aligned}
   \Gamma_n(P,Q)
     &=\tfrac12[P_n,[A_n,Q_n]]\\
     &=\eta_n(\partial P\,\partial Q)
               -r_n^{-2}\eta_n(\partial P)\eta_n(\partial Q),\\
   \|P_n Z_n\|_{V_n}^2
     &=\int \Gamma_n(P,P)\,d\Pi_n
                 \longrightarrow \|\partial P\|_{L^2(\omega)}^2 .
 \end{aligned}                                                      \tag{2}
$$
首式按型的乘法法则，次式是多次稿 (3)。在每个固定 $n$，可先在有界谱盒用多项式连同两阶导数一致逼近，再用调和近似。极限中先拆出 $\Phi$ 在原点的线性项，其余导数在小读数上至多一次小，故只在线性项同自身相乘时需要 (1) 的 $d$。其余项用大窗平方加权弱收敛和矩上盖。在读数趋零处，可先删去 $\eta(h)\le\epsilon$，其二次矩由 $\epsilon\int\eta(h)d\Pi_n$ 控制。式 (2) 的精确能量只对实函数使用。

## 高质量测试

固定自然数上的自由超滤 $\mathcal U$。将 $V_n$ 按实 Hilbert 空间取超积，内积取复内积实部的超极限。以 $\mathcal H_\infty$ 记其中的闭子空间
$$
  \big\{[w_n]:\ \sup_n\|w_n\|_{V_n}<\infty,\quad
                        \lim_{\mathcal U}\|w_n\|=0\big\}.
$$
等价地，可取这些有界列，按图内积的超极限除去零范数再完备化。以下只在这样的列上核对等式。取 $h(P)$ 为 $[P_n Z_n]$ 到此空间的正交投影。因而
$$
  \langle w,h(P)\rangle_{\mathbb R}
      =\lim_{\mathcal U}\Re\langle w_n,A_n P_n Z_n\rangle,qquad
  \|h(P)\|\le\|\partial P\|_{L^2(\omega)} .                         \tag{3}
$$
第一项的右边使用 $V_n,V_n^*$ 对偶。任意固定 $D$ 的谱截断 $\mathbf1_{A_n\le D}[P_n Z_n]$ 与 $\mathcal H_\infty$ 正交，因为 $A_n$ 在该段有界。特别地，若 $0\le b_n(A_n)\le A_n$ 且支在一个固定有界段，
$$
   \|h(P)\|^2\le \|\partial P\|_{L^2(\omega)}^2
                -\lim_{\mathcal U}\langle P_n Z_n,b_n(A_n)P_n Z_n\rangle .
                                                                    \tag{4}
$$
固定有界段可依赖 $P$。初始列若未满足其他有界性要求，可在超滤之外修改，或直接用 (2) 的一致图上盖。

称实光滑柱乘子 $F$ 可用，若函数在全部正测度上有界且 $\sup_n\|\Gamma_n(F,F)\|_\infty<\infty$。此处允许 $F(0)\ne0$。这些乘子构成代数并允许有界盒上的光滑函数演算。足以采用常数和以下类型的乘子。把有限组窗读数的光滑函数乘以 $\chi(\eta(h)/L)$，其中 $h$ 是非负离零紧支光滑窗，在原各窗支撑上为一且 $|h'|^2\le C h$，$\chi$ 光滑紧支。由 (2) 第一行得到一致上盖。

每个可用 $F$ 在 $\mathcal H_\infty$ 上按 $w_n\mapsto F_n w_n$ 定义一个自伴算子 $\pi(F)$，且 $\|\pi(F)\|\le\|F\|_\infty$，其中上确界取遍所有样本。确实对 $K>\|F\|_\infty$ 以 $F$ 和 $\sqrt{K^2-F^2}$ 的能量乘法式相加，得
$$
                \|F_n w_n\|_{V_n}^2
                     \le K^2\|w_n\|_{V_n}^2+C_{K,F}\|w_n\|^2 .
$$
自伴性可由
$$
   |\langle w_n,i[A_n,F_n]w_n\rangle|
              \le 2\|w_n\|_{V_n}\|\Gamma_n(F,F)^{1/2}w_n\|
$$
极化得到。此式对各个 $n$ 由 $e^{itF_n}$ 的二次共轭及 $A_n\ge0$ 得出。在高质量测试上，交换子按型配对的超极限为零。代数乘法保持，故给出实乘子表示。

## 导数的乘法法则

若 $P,Q$ 均可用且在零样本上消失，则
$$
                 h(PQ)=\pi(P)h(Q)+\pi(Q)h(P).                       \tag{5}
$$
具体地，在 $V_n^*$ 上
$$
    A_n P_n Q_n Z_n
         =P_n A_n Q_n Z_n+Q_n A_n P_n Z_n
                              -2\Gamma_n(P,Q) Z_n .
$$
对每个固定 $n$ 先用调和近似 $Z_{n,\epsilon}$ 核对。此时还要减 $P_n Q_n A_n Z_{n,\epsilon}$。短长度源支在 $\Lambda\le C\epsilon$，范数 $O_n(\epsilon^{-5/2})$，两乘子各为 $O_n(\Lambda^2)$，故该项以普通范数趋零。其余按 (2) 的图逼近得到所写等式。末项普通范数对 $n$ 一致有界，由固定紧窗矩上盖即可。与高质量测试配对给 (5)。

对一般可用 $P$ 以 $h(P-P(0))$ 定义 $h(P)$，则 (5) 包含常数。故任意可用 $P_1,\ldots,P_l$ 及光滑 $\Phi$ 都有
$$
              h(\Phi(P))=\sum_i\pi(\Phi_i(P))h(P_i).
$$
多项式情形由 (5)，极限用 (3) 及谱盒上一阶导数的一致逼近。若 $P$ 非有界，按上一节方法作大窗截断 $P^{(L)}$。有 $\partial P^{(L)}\to\partial P$ 于 $L^2(\omega)$，因截断的梯度只多付 $C_L|h'|$ 乘多项式，$C_L=O(1/L)$，矩上盖任意阶可用。因此 $h(P^{(L)})\to h(P)$。以下始终先在可用者上使用乘法算子，再按梯度逼近。

## 局部化

有一个实线性压缩 $\mathcal D:L^2(\omega;\mathbb R)\to\mathcal H_\infty$，使
$$
 \boxed{\qquad
     h(P)=\mathcal D(\partial P),\qquad
     \mathcal D(FV)=\pi(F)\mathcal D(V),\qquad
     \|\mathcal D(a V)\|\le\|a\|_\infty\|\mathcal D(V)\| .
       \qquad}                                                     \tag{6}
$$
中式对可用 $F$，末式对任何有界可测样本函数 $a(\eta)$ 成立。$a$ 只依赖样本，不能任意依赖单次位置 $x$。

先对可用 $F,P$ 在 (3) 中代入 $F\cos(kP),F\sin(kP)$，按需减去零样本值。用 (5) 的链式法则及 $\pi$ 的自伴性，两份左端平方之和恰为
$$
                \|h(F)\|^2+k^2\|\pi(F)h(P)\|^2 .
$$
右端同样给 $\|\partial F\|_\omega^2+k^2\|F\partial P\|_\omega^2$。令 $k\to\infty$，于是 $\|\pi(F)h(P)\|\le\|F\partial P\|_\omega$。

进而对任一有限表 $F_i,P_i$，
$$
     \left\|\sum_i\pi(F_i)h(P_i)\right\|^2
                  \le \int\left|\sum_i F_i\partial P_i\right|^2d\omega .
                                                                    \tag{7}
$$
在 $F_i$ 值域的固定有界盒上取光滑平方分割 $\sum_a\chi_a^2=1$，各小片直径至多 $\delta$，在相应片以常数 $c_{ai}$ 代替 $F_i$。左边向量平方和由 $\pi(\chi_a)$ 分割。各片常系数组合用刚证的单个函数估计，取 $P=\sum_i c_{ai} P_i$。误差的平方和开根至多 $\delta\sum_i\|h(P_i)\|$，由 $\sum_a\chi_a^2(F_i-c_{ai})^2\le\delta^2$ 及乘法表示给出。右边也只付 $\delta\sum_i\|\partial P_i\|_\omega$。送 $\delta\to0$ 即得 (7)。

这些 $F\partial P$ 的线性张成稠密。确实先由大窗截断取得 $P=\eta(g)$ 的 $g'(x)$。这类导数在 $L^2(\beta_1)$ 稠密，一个正交向量除以 $x^4$ 后在两个开半轴分别为常数，而无穷端平方可积迫使两者为零。可用的柱函数生成样本空间的 Borel 代数，结合 $x$ 的紧窗穷尽和有界逼近即得稠密。于是 (7) 定义所需压缩并有 (6) 前两式。最后对有限测度 $|V|^2d\omega$ 的样本边际，用同上盖的光滑柱乘子逼近 $a$ 于二次范数，末式即由 $\|\pi(F)\|\le\|F\|_\infty$ 得到。

可以对 (6) 作 Hilbert 空间的复化。复化后范数平方为实部和虚部的两份实空间平方范数之和，对依赖样本的复系数仍有 (6)，因 $\pi$ 为自伴乘法表示。此处的复化与原来内部空间的复结构分开使用。下文只从复化得到两份实部、虚部同时的小量。

**边界。** (6) 没有断言 $\mathcal D$ 为零，也没有对 $x$ 上任意有界乘子作交换。下一步只在极限样本的原子位置上消去它。
