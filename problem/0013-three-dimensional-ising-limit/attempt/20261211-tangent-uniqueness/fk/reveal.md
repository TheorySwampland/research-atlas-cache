# 带噪揭示一层自旋时，两个边界条件的剩余差按幂下降

采用[接线臂稿](arm.md)及[预定路径稿](wire.md)的尺度记号。用两项原格输入

$$
   q_R\le C R^{-1-\rho},\qquad w_R\le C R^{-b_0},
   \qquad \rho,b_0>0.                                           \tag{1}
$$

第一项见[磁化率严格上指数](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-uniqueness-source-flow/work/susceptibility-power-bound.md)，第二项可取[接线臂稿 (2)](arm.md) 的 $b_0=1/4$，也可用 [Pei 定理 1.2](https://arxiv.org/pdf/2612.12311#page=2)。下文只在最末一步提升 $b_0$，不需要把提升的结论作为输入。

**结论。** 在 $\Lambda_{2R}$ 的外邻层分别固定全正和全负，得 $P_+$ 和 $P_-$。$T=\partial\Lambda_R$ 为内顶点边界，$W=2w_{R-1}$。存在 $\zeta>0$，使

$$
 D(P_+|_{\Lambda_R}\Vert P_-|_{\Lambda_R})
    =D(P_+|_T\Vert P_-|_T)\le C |T| W^2 R^{-\zeta}.             \tag{2}
$$

若 $m(h)\le C h^\alpha$ 于 $0<h\le1$，$0<\alpha<1$，则

$$
 w_R\le C R^{-(1+\zeta)\alpha/(1-\alpha)}.                       \tag{3}
$$

相对[按站揭示的平方费用](arm.md)，(2) 从同一个单点极值 $W$ 里省出一个固定幂。这还不足以把接线臂压到 $\sqrt{q_R}$。证明的核心是在揭示精度从小到大增加时，采用剩余差的**分数次幂**，使低协方差事件的条件概率可以与剩余差同时计价。

## 任意背景下协方差的方向导数

在任一有限零场自由铁磁图施加任意实场 $h$。用 $G$ 表原零场二点矩阵。设 $u,v\ge0$，$z$ 为实向量，记 $Y_u=\sum u_i\sigma_i$，$K=u^\top Gv$，$V=|z|^\top G|z|$。则

$$
 |\kappa_{3,h}(Y_u,Y_v,Y_z)|\le C K\sqrt V.                     \tag{4}
$$

取 $c(t)=\operatorname{Cov}_{h+tz}(Y_u,Y_v)$，真实配分为 $Z(t)$。两份独立自旋 $\sigma,\tau$ 上，$2c(t)$ 是 $(Y_u(\sigma)-Y_u(\tau))(Y_v(\sigma)-Y_v(\tau))$ 的均值。给定每站的 $\sigma_i\tau_i$，再固定两者相等处的自旋值。两者相反处由无场双倍耦合 Ising 着色，和其余各站之间的相互作用抵消。两个差的乘积条件均值因 GKS 非负。故 $c(t)Z(t)^2$ 是正测度的双边 Laplace 变换，或恒为零。非零情形 $(\log c)''\ge-2\operatorname{Var}_{h+tz}Y_z\ge-2V$，且 $0<c(t)\le K$，两项后界均用 [Ding–Song–Sun 推论 1.3](https://arxiv.org/pdf/2107.09243#page=2)。于是

$$
 \log K\ge \log c(0)+t(\log c)'(0)-Vt^2.
$$

对 $t$ 优化得 $|c'(0)|\le2c(0)\sqrt{V\log(K/c(0))}\le C K\sqrt V$，证明 (4)。$V=0$ 情形按常数函数处理。

## 所选观测宽度

用 (1) 取 $0<\rho'<\rho$。称二幂 $s$ 合适，若一切二幂 $l\ge s$ 均有

$$
 q_l\le q_s (s/l)^{1+\rho'}.                                       \tag{5}
$$

在 $[s_0,R^{b}]$ 中有至少 $c\log R$ 个合适宽度，其中 $s_0$ 固定足够大，$0<b<\min(b_0/3,1/3)$ 固定。具体地，取 $d_n=2^{(1+\rho')n}q_{2^n}$ 和 $e_n=\max_{m\ge n}d_m$。$e_n\le C2^{-(\rho-\rho')n}$，且 $e_n/e_{n+1}$ 一致有界，因为相邻 $d_n$ 比有界。每次严格下降都给一个合适宽度。由 (1) 的磁化率比较（见[路径稿 (1)](wire.md)），$A_s=s^2 q_s$ 满足 $A_s/A_l\le C(s/l)^{2\gamma}$，$q_s\ge c s^{-2+2\gamma}$。故上述区间上一致有 $W=o(q_s)$。把合适宽度从大到小排列并取每隔固定个数的一项，得到 $s_1>\dots>s_n$，$n\ge c'\log R$，使

$$
 t_0=0,\qquad t_j=\epsilon/A_{s_j},\quad t_{j-1}\le t_j/2,
 \qquad t_n\le C\epsilon.                                        \tag{6}
$$

$\epsilon>0$ 的选择推迟到各估计的常数固定以后。

## 观测过程与分数矩

只在 $T$ 上观测 $Y_i(t)=t\sigma_i+B_i(t)$，$B$ 为独立标准布朗运动，真实采样律为 $P_+$。$m_i^\pm(t)$、$C^\pm_{ij}(t)$ 表对同一观测采用 $P_\pm$ 先验时的后验均值和协方差。每个固定 $t$，后验就是在 $T$ 施加真实有号场 $Y(t)$，因为每个自旋平方为一。记 $a_i=m_i^+-m_i^-$。由铁磁性及任意实场下的边界比较有 $0\le a_i\le W$。

在观测生成的过滤下，$dI=dY-m^+dt$ 为创新布朗增量，因其是连续鞅增量且括号为单位阵乘 $dt$。有

$$
 da_i=\sum_{j\in T}(C^+_{ij}-C^-_{ij})\,dI_j
                -\sum_{j\in T}C^-_{ij}a_j\,dt,\qquad
 dC^+_{ij}=\sum_{k\in T}\kappa^+_{ijk}\,dI_k
                -\sum_{k\in T} C^+_{ik}C^+_{kj}\,dt .               \tag{7}
$$

$\kappa^+$ 为后验三阶累积量。这些是有限维 Itô 公式。任一后验统计量的均值对场坐标的导数为其与该自旋的协方差，二阶同坐标导数为该协方差乘 $-2m_i^\pm$。因此均值过程的驱动为 $dY-m^\pm dt$，再对二点均值减去两个一次均值的积即得第二式。

固定 $0<p<1$，例如 $p=1/2$，记 $J(t)=\sum_{i\in T}E a_i(t)^p$，以下期望采用真实观测律。各 $a_i$ 是非负超鞅，故各自 $p$ 次幂也是。对任意 $t'\ge t$，

$$
 J(t')-J(t)\le -p\int_t^{t'}\sum_{i\in T}E\left[a_i(v)^p
           \sum_{j\in T} C^-_{ij}(v)\right]dv.                         \tag{8}
$$

确实，先对 $(a_i+\delta)^p$ 用 Itô，二阶项非正。一对 $a_i,a_j$ 的漂移可把 $a_i,a_j$ 交叉互换以得到下降量的下界，因为 $x\mapsto(x+\delta)^{p-1}$ 递减。逐项令 $\delta\downarrow0$ 即得 (8)。换位只用协方差对称且各项非负。

## 每个站的一行后验协方差

固定 $i\in T$ 及一枚合适 $s=s_j$，令 $F$ 为 $T\cap(i+\Lambda_s)$ 上的等权概率向量，$H(t)=C^+(t)(i,F)$。本节 $G$ 用全格原二点作共同上盖。初值 $H(0)\ge c_0 q_s$，因为全正外边界的未截断二点由 GKS 下盖于全格二点，扣去的磁化乘积至多 $W^2$。此比较也可从全格有限盒先把外邻层的外场加到无穷得到。由 (7) 写 $dH=dN-L\,dt$。逐份历史有

$$
 0\le L\le C q_s A_s,\qquad d[N]_t\le C q_s^2 A_s\,dt .             \tag{9}
$$

以下给出在边角处仍统一的估计。$T$ 在任意半宽 $l$ 立方内点数至多 $C l^2$，$|\operatorname{supp}F|\asymp s^2$。由 $A_r/A_s\le C(r/s)^{2\gamma}$ 在二幂环求和，尺度 $s$ 的局部表面行和至多 $C A_s$，故 $\|GF\|_\infty\le C q_s$。$L$ 的近部 $|k-i|_\infty\le4s$ 用 $\sum_k G(i,k)(GF)_k\le C A_s q_s$。远部在 $l\le |k-i|_\infty<2l$，$l\ge4s$，代价至多 $C l^2 q_l^2$。由 (5) 远部合计至多 $C s^2 q_s^2$。

对 $N$ 的噪声系数向量，近部与任意支在该处的单位 $\ell^2$ 向量 $z$ 配对。由 (4) 及近部矩阵行和界，该配对绝对值至多 $C q_s\sqrt{A_s}$。在远环改为对 $C^+(i,|z|)$ 沿 $F$ 作方向导数，$z$ 的正部、负部分别应用 (4)。远环 $G(i,|z|)\le C l q_l$，$F^\top GF\le C q_s$。因而该环系数的欧氏范数至多 $C l q_l\sqrt{q_s}$。将各片平方求和即得 (9)。关键在于远环把 $F$ 放在导数方向。

定义低行和事件

$$
 E_{ij}(t)=\left\{\sum_{k\in T} C^-_{ik}(t)<c_1 A_{s_j}\right\},
       \qquad t_{j-1}\le t\le t_j .
$$

两份后验可单调耦合，故任一自旋积的均值相差至多 $a_i+a_k$，均值乘积差也有这个上界。因此 $|C^-_{ik}-C^+_{ik}|\le4W=o(q_s)$。取 $c_1$ 充分小，由初值及 (9) 在 $\epsilon$ 足够小时，$E_{ij}(t)$ 要求 $|N(t)-N(0)|\ge c_2 q_s$。

## 早先的观测也按其当时的信号付费

将 $[0,t]$ 在 $t_1,\dots,t_{j-1}$ 处分段，最后一段到 $t$ 为止。若低行和发生，第 $k$ 段（$1\le k\le j$）中至少有一段 $N$ 的绝对增量达到 $c_3 q_s 2^{-(j-k)/4}$，这里 $c_3\sum_{l\ge0}2^{-l/4}<c_2$。由 (6)、(9)，该段的条件括号上界是 $C\epsilon q_s^2 2^{-(j-k)}$。给定 $t_{k-1}$ 的观测，鞅指数不等式使对应增量事件 $B_k$ 的条件概率至多

$$
                 2\exp[-c_4\,2^{(j-k)/2}/\epsilon].
$$

由于 $B_k$ 在 $t$ 时已知，条件 Hölder 和非负超鞅性质给

$$
 E[a_i(t)^p\mathbf1_{B_k}\mid\mathcal F_{t_{k-1}}]
 \le a_i(t_{k-1})^p\Pr(B_k\mid\mathcal F_{t_{k-1}})^{1-p}.
$$

这一步不需要把所选站点的信号和协方差假为独立。相加得

$$
 \sum_i E[a_i(t)^p\mathbf1_{E_{ij}(t)}]
   \le \sum_{l=0}^{j-1} b_l J(t_{j-l-1}),\qquad
 b_l=2\exp[-(1-p)c_4\,2^{l/2}/\epsilon].                           \tag{10}
$$

写 $J_j=J(t_j)$。在 (8) 只保留高行和，利用 $J(t)\ge J_j$ 和 $\epsilon/2\le A_{s_j}(t_j-t_{j-1})\le\epsilon$，得到

$$
 (1+c_5\epsilon)J_j\le J_{j-1}
     + C_5\epsilon\sum_{l=0}^{j-1} b_l J_{j-l-1}.                    \tag{11}
$$

现在一次固定 $\epsilon$，使上述条件及 $C_5\sum 2^l b_l\le c_5/4$ 均成立。对 $\theta=(1+c_5\epsilon/2)^{-1}\ge1/2$，直接归纳得 $J_j\le \theta^j J_0$。同理在观测全过程中每一时刻都有前一节点的上界。

## 从剩余差回到真熵

时间 $t_n$ 前观测路径的相对熵为 $\tfrac12\int_0^{t_n}\sum_i E a_i(t)^2dt$。例如，两先验下观测相对布朗运动的似然为 $E_{P_\pm}\exp(Y(t)\cdot\sigma_T-t|T|/2)$，对两对数之差用 (7) 的创新即得。给定同一观测，两份 $T$ 后验的对数密度比仍是先验对数密度比加常数。该比逐坐标递增，单点翻转的增量至多 $C W$，因为给定其它 $T$ 站后条件正概率差由 DSS 上盖于 $W/2$，其先验单点概率有统一有限能量界。将后验相对熵上盖为双向之和，并对两份后验作单调耦合，得到剩余费用的均值至多 $C W\sum_i E a_i(t_n)$。

联合观测与自旋的相对熵等于原 $T$ 相对熵。链式法则、$J_0\le |T|W^p$ 和 $a_i\le W$ 给

$$
 D(P_+|_T\Vert P_-|_T)
 \le C W^{2-p}\left(J_n+\sum_{j=1}^n t_j J_{j-1}\right)
 \le C |T| W^2 e^{-c_6 n}.
$$

最后用 $t_j\le C2^{-(n-j)}$。这证明 (2)。由 Markov 性，给定 $T$ 后内区的两律相同。以 $P_-$ 代替 [接线臂稿 (3)](arm.md) 中的无限自由参照，正测试的对数矩母函数只减不增。重复该处的归纳，幂次满足 $b(1+1/\alpha)=1+\zeta+2b$，即得 (3)。
