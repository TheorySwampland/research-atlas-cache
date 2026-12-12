# 增长子系统内全部二次测试

**结论**　沿用 [bootstrap.md](bootstrap.md) 的 $Q(B)=i\sum_{i<j} B_{ij}\gamma_i\gamma_j$ 和 $|B|^2=\sum_{i<j}B_{ij}^2$。对 [#63](../../problem.md) 原样本 $H$，令 $P_I=\mathbf1_I(H)$ 在正宇称块上。取固定 $0<\delta\le1$，定义半范数

$$
 f_H(B)=\sup_{|I|\le N^{-2}e^{-\delta N}}\|Q(B)P_I\| .
$$

对任意预先指定的 $d$ 维实反对称矩阵子空间 $\mathcal B$、任意固定 $b>0$，以至少 $1-e^{-bN}$ 的概率有

$$
 \boxed{\quad
 \sup_{B\in\mathcal B,\ |B|\le1} f_H(B)
 \le C_{b,\delta}\big(1+\sqrt{d/N}\big).
 \quad}
 \tag{1}
$$

这把 [bootstrap.md (1)](bootstrap.md) 推广至高维子空间。证明先对一个固定标准形子空间取所有测试，从而控制每个正交轨道上的条件均值，再在轨道上作集中。此处不要求预选子空间的矩阵相互对易。

令 $U\subset\mathbb R^N$ 是一个预选的 $k$ 维子空间，写

$$
 K_H(U)=\sup_{B\in\Lambda^2 U,\ |B|\le1} f_H(B).
$$

结合 [macroscopic.md (1)](macroscopic.md)，有常数 $C_\delta,c>0$，以至少 $1-Ce^{-cN}$ 的概率，

$$
 \boxed{\quad
 K_H(U)\le C_\delta\min\left\{1+\frac k{\sqrt N},
                    \frac{\sqrt N}{(\log\log N)^{1/8}}\right\}.
 \quad}
 \tag{2}
$$

尤其对**每个 $k=k_N\to\infty$**，$K_H(U)/\sqrt k\to0$ 依概率成立。无须规定增长的最低速度。第一项可以对 $\exp(O(N))$ 个预选子空间同时成立，只需调整常数，例如可对全部坐标子集同时成立。第二项不依赖子空间，可在看到样本后优化整个正交基。

对任意支撑在上述窗中的态 $\omega$，在 $U$ 的任意正交基中写 $S_{ij}=\omega(i\gamma_i\gamma_j)$，$i\ne j$，$S_{ii}=0$。此处 $\gamma_i$ 指对应基中的 Majorana。则在同一事件上

$$
 \|S\|_{\rm F}\le\sqrt2 K_H(U),\qquad
 \frac{\|S\|_{\rm tr}}k\le \frac{\sqrt2 K_H(U)}{\sqrt k}.
 \tag{3}
$$

这源于 $\sum_{i<j}B_{ij}S_{ij}=\omega(Q(B))$ 及 Frobenius 范数对偶。它允许根据态选择 $U$ 内的任意正交基，包括斜对称标准形的基。对固定个局部方向的偏差仍只给常数控制。

## 全部轨道的条件均值

令 $\mathcal D$ 是由固定的 $N/2$ 个互不相交坐标对张成的标准反对称块子空间。在下文取 $O$ 为 Haar 正交矩阵。由实反对称标准形，任一 $|B|\le1$ 均可写成 $O' D (O')^{\mathsf T}$，其中 $D\in\mathcal D$，$|D|\le1$，$O'\in SO(N)$。若需要更改行列式，可用一个标准形参数的符号吸收。

设 $A>0$ 为固定的大常数。由 [bootstrap.md (1)](bootstrap.md) 用于 $\mathcal D$ 以及系综的 $SO(N)$ 旋转不变性，

$$
 \Pr_{H,O}\left\{\sup_{D\in\mathcal D,\ |D|\le1}
 f_H(ODO^{\mathsf T})>C_{A,\delta}\right\}\le e^{-AN}.
$$

对于行列式为负的 $O$，在右边乘一个固定的坐标反射就得到 $SO(N)$ 的 Haar 元素，且该反射保持 $\mathcal D$ 的单位球，故同样成立。用 Markov 不等式，在除去概率至多 $e^{-AN/2}$ 的样本上，条件坏概率至多 $e^{-AN/2}$。因为确定地 $f_H(B)\le\|Q(B)\|\le\sqrt{N/2}\,|B|$，在这些好样本上同时有

$$
 \sup_{|B|\le1}\mathbb E_O f_H(O B O^{\mathsf T})\le C'_{A,\delta}.
 \tag{4}
$$

实际使用时，(4) 甚至可同时将标准形参数的上确界放在该期望内。这里未把所有基的上确界移入期望。

## 高斯方阵与集中

固定满足 (4) 的 $H$。取 $G=N^{-1/2}(g_{ij})_{i,j=1}^N$，$g$ 的条目独立标准实高斯。其极分解为 $G=OS$，其中 $O$ 与 $S$ 独立，$S=(G^{\mathsf T}G)^{1/2}$。由 (4) 和 $\mathbb E\|G\|_{\rm op}^2\le C$，

$$
 \sup_{|B|\le1}\mathbb E_g f_H(G B G^{\mathsf T})\le C''_{A,\delta}.
 \tag{5}
$$

矩阵范数的二阶矩可由单位球的常数网和高斯尾界得到。同样有 $\mathbb E\|G\|_{\rm op}^4\le C$，且增大 $R_A$ 可令 $\Pr(\|G\|_{\rm op}>R_A)\le e^{-AN}$。

对任意反对称矩阵 $C$，二次标准形给 $\|Q(C)\|=\|C\|_{\rm tr}/2$，取全空间算符范数。在 $\|G\|_{\rm op},\|G'\|_{\rm op}\le R_A$ 上，若 $|B|\le1$，则

$$
 \begin{aligned}
 |f_H(G B G^{\mathsf T})-f_H(G' B (G')^{\mathsf T})|
 &\le \tfrac12\|G B G^{\mathsf T}-G' B (G')^{\mathsf T}\|_{\rm tr}\\
 &\le R_A\|G-G'\|_{\rm F}\|B\|_{\rm F}\\
 &\le C_A N^{-1/2}\|g-g'\|_{\rm F}.
 \end{aligned}
 \tag{6}
$$

第二行逐次替换两个 $G$，用矩阵积的核范数至多为两个 Frobenius 范数的积。

由 (5)，对每个固定 $B$，$\|G\|\le R_A$ 且 $f_H(G B G^{\mathsf T})\le 4 C''_{A,\delta}$ 的事件有概率至少一半。用 (6) 和高斯等周不等式，得到

$$
 \Pr_g\left\{\|G\|\le R_A,\
 f_H(G B G^{\mathsf T})>4 C''_{A,\delta}+t\right\}
 \le e^{-c_A N t^2},\qquad t>0 .
$$

在 $\mathcal B$ 的 $|B|$ 单位球中取半径 $1/2$、大小至多 $5^d$ 的网，取 $t=C_A(1+\sqrt{d/N})$，常数充分大。对网取并集再吸收误差，令

$$
 M_H(G)=\sup_{B\in\mathcal B,\ |B|\le1} f_H(G B G^{\mathsf T}),
 \qquad T=C_{A,\delta}^*(1+\sqrt{d/N}),
$$

则 $\Pr_g\{M_H(G)>T\}\le 2e^{-AN}$。事件 $\|G\|>R_A$ 只支付一次。由 $M_H(G)\le\sqrt{N/2}\|G\|^2$ 及 Cauchy–Schwarz，

$$
 \mathbb E_g(M_H(G)-T)_+\le C\sqrt N e^{-AN/2}.
 \tag{7}
$$

## 从高斯方阵返回正交轨道

由 $S$ 的正交共轭不变性，对反对称 $B$ 有

$$
 \mathbb E_S S B S=c_N B,\qquad
 c_N=\binom N2^{-1}\mathbb E_S\sum_{i<j} s_i s_j\ge c>0 ,
$$

其中 $s_i$ 是 $S$ 的本征值。确实，取符号变换和置换即知平均映射在二形式上是标量，取迹得到其值。在 $\|G\|_{\rm F}^2\ge N/2$ 和 $\|G\|\le R_A$ 的事件上，$\sum_i s_i\ge N/(2R_A)$ 且 $\sum_i s_i^2\le N R_A^2$，故 $\sum_{i<j}s_i s_j\ge c_A N^2$，而该事件概率有正常数下界。也可固定一个绝对常数的上界 $R$ 来证 $c_N$ 的绝对常数下界。

对给定 $O$，用 $f_H$ 的凸性和正齐次性得 $c_N M_H(O)\le\mathbb E_S M_H(OS)$。应用 (7)，

$$
 \Pr_O\{c_N M_H(O)>T+1\}
 \le\mathbb E_O(c_N M_H(O)-T)_+
 \le C\sqrt N e^{-AN/2}.
$$

限制到 $SO(N)$ 至多多付因子二。对 $H$ 积分，加回 (4) 前的例外集，再把 $O$ 共轭到 $H$ 所在的四次系综，取 $A$ 充分大，即得 (1)。

## 与宏观估计合并

在 [macroscopic.md (1)](macroscopic.md) 的共同事件上，记 $\epsilon=(\log\log N)^{-1/4}$。该文的二次式多含因子 $1/N$。换回本文 $Q$，若 $\|B\|\le1$，则

$$
 \left\|\frac1T\int_0^T \alpha_t(Q(B)^2)\,dt\right\|
 \le C N^2\epsilon^2,\qquad
 h=\sqrt N H/4,\quad \alpha_t(X)=e^{ith}Xe^{-ith},\quad T=c_0\log N .
$$

对目标窗投影 $P_I$，取 $E$ 为窗在 $h$ 归一化下的中心，$\|(e^{-it(h-E)}-I)P_I\|\le t\sqrt N |I|/8$。故将上式两端压缩后，可把积分换成 $P_I Q(B)^2 P_I$，误差至多 $C N^2 T\sqrt N |I|=o(1)$。于是

$$
 \sup_{\|B\|\le1} f_H(B)\le C N\epsilon .
$$

若 $|B|\le1$，取其标准形的前 $r$ 个最大参数对应的部分 $B_1$ 和余项 $B_2$。有 $\|Q(B_1)\|\le\sqrt r$，$\|B_2\|\le1/\sqrt{r+1}$，因而

$$
 f_H(B)\le\sqrt r+C N\epsilon/\sqrt{r+1}
 \le C\sqrt{N\epsilon}
$$

最后取 $r=\lceil N\epsilon\rceil$，对充分大 $N$ 有 $r\le N/2$。这给出 (2) 的第二项，第一项取 (1) 中的 $d=\binom k2$。进一步

$$
 \frac{K_H(U)}{\sqrt k}
 \le C_\delta\left(\frac1{\sqrt k}
       +\min\left\{\sqrt{k/N},\sqrt{N\epsilon/k}\right\}\right)
 \le C_\delta\left(\frac1{\sqrt k}+\epsilon^{1/4}\right).
$$

故不论 $k$ 如何趋于无穷，(3) 右边都趋零。

## 局部的限制

若 $U$ 中有 $r$ 对互不相交的正交方向，所对应二次单项式的期望分别为 $b_1,\ldots,b_r$，则 $\sum |b_j|^2\le K_H(U)^2$。例如 $k\le C\sqrt N$ 时，这个平方和在全部目标窗和 $U$ 内所有配对上同时有常数界。还可把 $\omega$ 换成窗内单位向量与任意确定或依样本选择的单位向量之间的矩阵元，分实虚部后仅增加常数因子。

这允许固定一对方向上有正常数偏差。即使取 $k$ 趋于无穷，也只说明这样的方向数不能占正比例。另一个边界是 $K_H(U)$ 本身对 $k\ge2$ 总是至少一，因为单个二次坐标算符是酉的，(2) 未给出其两端压缩的趋零估计。
