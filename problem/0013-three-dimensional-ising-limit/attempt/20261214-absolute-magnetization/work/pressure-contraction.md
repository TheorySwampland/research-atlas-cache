# 固定熵的协方差收缩与长区间的相对振幅

采用[题定模型](../../../problem.md)、[熵稿 (1)、(7)](pressure-entropy.md)及[双副本 (1)](pressure-entropy-feedback.md)。取一个固定 $0<c<c_\diamond$，即 $p_c<1/2$。本篇只在两端的正源表上运算，不沿 $\log R$ 累计局部误差。所需的空间输入取自[同题尺度稿的 Fourier estimates 与 Growth from a separating plane](../../20261211-critical-magnetic-path/paper/scale.tex)，沿用该稿的核验状态。具体所用只有以下形式。记 $q_R=G(R e_1)$，则对某个 $p<2$，
$$
       c_0 q_R\le G(z)\le C_0 q_R
                         \left(\frac R{1+|z|_\infty}\right)^p
                   \qquad (|z|_\infty\le R).                       \tag{1}
$$
下盖用 $q(3R)\lesssim G(z)$ 及 $q(r)\asymp\chi_r/r^3$，上盖用 $G(z)\le q(|z|_\infty)$ 及 $\chi_r/\chi_R\lesssim(r/R)^{1+\eta}$。不需有场混合或三点融合输入。以下主估计其实只用 $p<3$，另一个正向迭代的三步估计用 $p<2$。

## 两端各作有限步更新

取 $Q=[0,1)^3$，$n\ge1$，$N=n^3$，按边长 $1/n$ 的半开立方体 $Q_i$ 分割 $Q$，$i\in\{0,\ldots,n-1\}^3$。半径 $R$ 取 $n$ 的正整数倍。各块及任一非负概率表 $h$ 的平均磁化为
$$
   V_{R,i}=(n/R)^3\sum_{z/R\in Q_i}\sigma_z,\qquad
   V_R(h)=\sum_i h_i V_{R,i}.
$$
记 $\Gamma_R(h)$ 为在 $t_c(V_R(h))V_R(h)$ 倾斜下各块平均的协方差矩阵。若把 $h$ 乘任意正常数，此矩阵不变。记 $d(u,v)=\operatorname{osc}_i\log(u_i/v_i)$，其中 $\operatorname{osc}$ 是最大值减最小值。用 $[u]=u/\sum_i u_i$ 记归到总质量一。

给定目标比例 $\rho$，$\sum_i\rho_i=1$，$a/N\le\rho_i\le b/N$，$0<a<1<b$。这类表记为 $\mathcal P_n(a,b)$。由 $h^{(0)}=\rho$ 起作迭代。完整更新为
$$
             T^-_{R,\rho}(h)=
                    \left[\frac{\rho}{\Gamma_R(h)h}\right].         \tag{2}
$$
逐项相除。实际还可以只读与正源分离的观察块。令 $B_i=\{l:|l-i|_\infty\le1\}$，$h^{ij}$ 为把 $B_i\cup B_j$ 的权重全部置零的表。只对 $|i-j|_\infty\ge3$ 读协方差，且**在删去两处源后重新取固定熵**。写
$$
 \begin{aligned}
         \widetilde F_{R,i}(h)
          &=\sum_{|i-j|_\infty\ge3} h_j \Gamma_R(h^{ij})_{ij},\\
         \widetilde T^-_{R,\rho}(h)
          &=\left[\rho/\widetilde F_R(h)\right],\qquad
         \widetilde h_{R,k}(\rho)
           =(\widetilde T^-_{R,\rho})^k(\rho).                       \tag{3}
 \end{aligned}
$$
每次两枚观察块互相分离，且各与实场支撑之间至少有 $1/n$ 的物理间隔。$n$ 充分大时下列迭代所有 $h^{ij}$ 都非零。

## 长区间上界

令 $f,g$ 是 $Q$ 上 Lipschitz 概率密度，均有严格正下界，在 $Q$ 外取零。用
$$
 \begin{aligned}
      U_R(f)&=R^{-3}\sum_{z/R\in Q} f(z/R)\sigma_z,\\
      D_{R,S}(f,g)&=
       \log\frac{L_c(U_R(f))/L_c(U_R(g))}
                       {L_c(U_S(f))/L_c(U_S(g))}.
 \end{aligned}
$$
$L_c$ 为固定倾斜相对熵的逆剂量。存在 $a,b,C$、$0<\theta<1$ 和 $n_0$，依赖 $c$、(1)、两密度的上下界和 Lipschitz 常数，使得任意 $n\ge n_0$、$n\mid R,S$、$k\ge0$ 有
$$
 \boxed{\quad
 |D_{R,S}(f,g)|\ \le\
      C(n^{-1}+n^{p-3}+\theta^k)
     +\sup_{\rho\in\mathcal P_n(a,b)}
                   d\big(\widetilde h_{R,k}(\rho),
                         \widetilde h_{S,k}(\rho)\big).
       \quad}                                                       \tag{4}
$$
系数与 $S/R$ 无关，即使两个端点相差任意多级尺度，误差也不乘 $\log(S/R)$。对固定的 $n,k$，给定任意正精度，右端的上确界可换成对同一张有限有理表的最大值，加上该精度。下文 (12) 还给出保留符号和端点权的积分形式。

## 投影收缩

先固定 $R$ 并省略下标。记 $F(h)=\Gamma(h)h$。对数坐标 $u=\log h$ 上，完整更新的非扩张性不需 (1)。令 $\widehat h=t_c(V(h))h$，$H=V(\widehat h)$，$J(\widehat h)=c$，$P=E_H H$，写
$$
 \begin{aligned}
     \pi_i&=\frac{h_i F_i(h)}{h^\top\Gamma(h) h},\\
     A_{ij}&=\frac{\partial_i\partial_j J(\widehat h)\,\widehat h_j}
                        {(\Gamma(h)\widehat h)_i},\qquad
     K_{ij}=\frac{\Gamma(h)_{ij}h_j}{F_i(h)} .
 \end{aligned}
$$
这里 $J(x)$ 是以 $V(x)$ 施场时的相对熵，按行坐标求导。$K$ 为 Markov 核。由[双副本下盖](pressure-entropy-feedback.md#两份零场自旋的分歧集)及 GHS，
$$
          (1-2p_c)K_{ij}\le A_{ij}\le K_{ij}.
$$
[熵单位的导数 (7)](pressure-entropy.md)给 $\delta\log\widehat h=\delta u-\mathbf1\pi^\top\delta u$。由 $\nabla J(\widehat h)=\Gamma(h)\widehat h$ 及 $F(h)=\nabla J(\widehat h)/t_c(V(h))$，
$$
       \delta\log F(h)=Q_h\,\delta u,\qquad
       Q_h=A+(\mathbf1-A\mathbf1)\pi^\top .                          \tag{5}
$$
$Q_h$ 逐项非负且行和为一。两种更新 $[\rho F(h)]$ 和 $[\rho/F(h)]$ 在模去公共常数后的对数微分恰为 $Q_h$ 和 $-Q_h$。故两者均不增大 $d$。

记 $G_{ij}=E_0 V_i V_j$。由 (1) 分壳求和及[双副本 (1)](pressure-entropy-feedback.md)，
$$
   c_1 q_R\le G_{ij}\le C_1 q_R
                  \left(\frac{n}{1+|i-j|_\infty}\right)^p,\qquad
        \frac{G_{ij}}{\cosh^2\lambda_c}
                 \le\Gamma(h)_{ij}\le G_{ij}.                      \tag{6}
$$
对相邻或相同块，固定第一站后，对第二站求和使用半径 $O(R/n)$ 内的 $|z|^{-p}$ 可积性，仍得 (6)。从而每行的算术平均为 $O(q_R)$。若 $h$ 为概率且 $\max h_i\le b'/N$，则 $F_i(h)\asymp_{b'}q_R$，故 $Q_h(i,j)\ge\delta h_j$，$\delta>0$ 与 $n,R$ 无关。每行减去同一概率的 $\delta$ 倍，有
$$
                  \operatorname{osc}(Q_h v)
                            \le(1-\delta)\operatorname{osc}(v).      \tag{7}
$$
若 $h,g$ 的每一项都在 $[a'/N,b'/N]$，将 $h^{1-s}g^s$ 归到总质量一后仍在另一固定的上下界内。沿这条路积分 (7)，便得两种更新在此区间内对 $d$ 的一致严格收缩。

对于任意起点概率 $h$，有 $F_i\gtrsim q_R$ 且 $\sum_i \rho_i F_i\lesssim_b q_R$。由 $\sum_i\rho_i/F_i\ge1/\sum_i\rho_i F_i$，(2) 一步后每项至多 $C_b\rho_i$。再作一步，因 $F_i\asymp q_R$，每项都在固定正倍数的 $\rho_i$ 之间。这是对任意起点的两步界，故以后每步同样满足。由 (7)，有唯一正不动点 $h_R^-(\rho)$，从 $\rho$ 出发的收敛误差至多 $C\theta^k$。具体可将相邻迭代的 $d$ 距离按几何级数求和，极限仍在正锥内部。任一不动点由两步界都落在同一收缩区间。该不动点等价于
$$
                      \pi(h_R^-(\rho))=\rho .                       \tag{8}
$$

作为补充，正向更新 $[\rho F(h)]$ 也有一致几何收敛。由 (6) 其一步输出逐项可比于 $D_\rho G h/q_R$，因为分母 $\sum\rho_i F_i\asymp q_R$。故三步输出逐项可比于 $\rho_i$。下盖只用 (6) 下盖，上盖用 $p<2$ 使 $k(i)=(n/(1+|i|_\infty))^p$ 截在 $|i|_\infty\le n$ 后，对测度 $n^{-3}$ 乘计数的 $L^{3/2}$ 范数一致有界。Young 卷积不等式给三份 $k$ 按该测度的卷积一致有界。由 (7) 如上得唯一方向，它就是[纯协方差反馈](pressure-entropy-order.md#纯截断协方差反馈)的正解方向。

## 两个观察块附近的源都可以删去

固定 $h$ 的上下界为 $a'/N,b'/N$。下证
$$
                \max_i\left|\frac{\widetilde F_i(h)}{F_i(h)}-1\right|
                                  \le C n^{p-3}.                   \tag{9}
$$
直接去掉 $|i-j|_\infty<3$ 的项，由 (6) 共损失 $O(q_R n^{p-3})$。其余每一对先保持共同剂量 $t=t_c(V(h))$ 不变，将 $B_i\cup B_j$ 的源降到零。沿这次改动的表 $k$，由 (6) 有 $E_0 V(k)^2\asymp q_R$，故 $t\asymp q_R^{-1/2}$，$E_{t k} V_l\le t(Gk)_l\lesssim\sqrt{q_R}$。固定其余正源时有
$$
    0\le-\kappa_3(V_i,V_j,V_l)
       \le E V_i\,\Gamma_{jl}+ E V_j\,\Gamma_{il} ,
$$
因为 GHS 和 GKS 给 $\operatorname{Cov}(V_i V_j,V_l)\ge0$。按被去掉的至多 $54$ 个块求和，并用 (6)，得这次改变 $\Gamma_{ij}$ 的绝对值至多 $C q_R n^{p-3}$。这里共同剂量下只需 (6) 中的 GHS 上盖。

最后单独重调剂量。沿相同删源路径由 (7) 号[熵导数公式](pressure-entropy.md)，每单位块权的 $\log L_c$ 导数为 $O(1)$，因为分子至多 $Cq_R$，分母至少 $c' q_R$。删去的总质量为 $O(n^{-3})$，故剂量的对数改变量为 $O(n^{-3})$。在此段上，$P\le t^2 E_0 V(k)^2$ 一致有界，这里 $t$ 可在重调前后取任意中间值。由[双副本 (1)](pressure-entropy-feedback.md)，沿剂量方向 $\log\Gamma_{ij}$ 的对数导数在 $[-2P,0]$。所以重调只给 $O(n^{-3})$ 的相对误差。合并并除以 $F_i(h)\asymp q_R$ 得 (9)。

从 $\rho$ 起作 (3)，每步仍留在某个共同的正上下界区间。确实只要 $\max h_i\le C'/N$，$n$ 充分大时被略去的近块总质量至多一半。于是 $\widetilde F_i\gtrsim q_R$，且 $\sum_i\rho_i\widetilde F_i\lesssim_b q_R$。与完整更新相同，输出至多 $C_b\rho_i$，这个常数不依赖 $C'$。预先取 $C'\ge b\max(1,C_b)$ 即得所有步的上盖，反过来 $\widetilde F_i\lesssim_{C'}q_R$ 给下盖。由 (7) 作用于完整更新，再用 (9) 控制一次更新误差，迭代几何级数得到
$$
         \sup_{\rho\in\mathcal P_n(a,b)}
             d\big(\widetilde h_{R,k}(\rho),h_R^-(\rho)\big)
                        \le C(\theta^k+n^{p-3}).                   \tag{10}
$$
重要的是 $k$ 步删源误差没有乘 $k$。

## 相对振幅的两端公式

写 $K_R(u)=\log L_c(V_R(e^u))$，则 $\nabla K_R=\pi$。$K_R$ 凸，例如由[熵逆剂量在正锥的范数性质](pressure-entropy-order.md#同一个阈值以下的范数)及保序性，把 $L_c$ 写成非负支撑线性型的上确界，再用对数指数和的凸性。对正概率 $\rho$ 记
$$
            A_R(\rho)=\inf_u\{K_R(u)-\rho\cdot u\}.
$$
由 (8) 最小值在 $u=\log h_R^-(\rho)$ 取得，除常数外唯一。故在概率单纯形内，
$$
  D A_R(\rho)[v]=-v\cdot\log h_R^-(\rho)\quad(\textstyle\sum v_i=0),
       \qquad
  K_R(u)=\sup_\rho\{A_R(\rho)+\rho\cdot u\}.                        \tag{11}
$$
导数可将邻近的两个最小点相互代入并取极限。极小点的连续性由 (7) 和不动点方程给出，局部也可直接用一致收敛的迭代。

取 $w_i=\int_{Q_i} f$，$v_i=\int_{Q_i}g$，记 $D^0_{R,S}$ 为 $D_{R,S}$ 中用 $V_R(w),V_R(v)$ 等块近似代替 $U_R(f),U_R(g)$ 的值。由密度的严格正下界及 Lipschitz 界，格点系数相对误差为 $O(1/n)$，保序与齐性给 $|D^0_{R,S}-D_{R,S}|\le C/n$。记 $\pi_R(w)=\nabla K_R(\log w)$，其余同理。令
$$
 \begin{aligned}
   I(\mu,\nu)
     &=-\int_0^1(\mu-\nu)\cdot
          \log\frac{h_R^-((1-s)\nu+s\mu)}
                    {h_S^-((1-s)\nu+s\mu)}\,ds .
 \end{aligned}
$$
则有保留符号的两端夹逼
$$
     \boxed{\quad
     I(\pi_S(w),\pi_R(v))
                  \le D^0_{R,S}\le I(\pi_R(w),\pi_S(v)).
       \quad}                                                       \tag{12}
$$
确实在 (11) 的上确界中，把一图的最优概率拿给另一图试取，得到
$$
   (A_R-A_S)(\pi_S(w))\le K_R(\log w)-K_S(\log w)
                         \le(A_R-A_S)(\pi_R(w)).
$$
将 $w,v$ 的两行相减，再沿两端概率间的线段积分 (11) 的导数即得 (12)。

由 (6) 及 $w_i,v_i\asymp N^{-1}$，这四份概率及其间的线段都在一组 $\mathcal P_n(a,b)$ 中。两概率之差作用于任一实向量，绝对值至多向量的振荡。用 (10) 代入 (12) 即为 (4)。若保留积分符号，则替换真不动点为 (3) 时两端误差也都至多 $C(\theta^k+n^{p-3})$，不要求被积函数逐点小。

## 有限表与跨图缺口

对固定 $n,k$，(3) 的输出在 $\mathcal P_n(a,b)$ 上关于 $\rho$ 等度连续，模量与 $R$ 无关。实际可用对数坐标。若输入表沿一条路的对数速度上界为 $b_1$，删源后未删的坐标有同样上盖，重调剂量增加的对数速度至多 $b_1$，由 (7) 号[熵导数公式](pressure-entropy.md)。GHS 和双副本同上，使每个协方差的对数速度至多 $4p_c b_1$。故一行 $\widetilde F$ 的对数速度至多 $(1+4p_c)b_1$，对数归一化至多再引入同阶变化。一共只有 $k$ 步，故有统一模量。取有理概率的有限网即可得到 (4) 之后的断言。

特别地，若每个充分大的固定 $n$、每个固定 $k$ 和每个固定正有理概率表 $\rho$ 的 (3) 输出在 $n\mid R$ 下都收敛，则 C 成立。这里的 (3) 只对 $n$ 使有关删源表非空时使用。先固定 $n,k$，按有限网使 (4) 中的上确界沿任意两列趋零，再令 $k,n$ 趋于无穷。对任意两枚实际切线，每个固定 $n$ 均可改到最近的整倍数半径而不改切线；故它们在 $Q$ 内的所有 $f,g$ 有相同的熵单位比。加任意小的正底再送零，得到所有支撑在 $Q$ 内的正窗的比。对任意有限组紧支正窗，同时平移并缩放到 $Q$，利用同一尺度变换下两枚场仍各是一枚实际切线的正常数倍，可得全空间的比。由[熵稿 (12) 后的稀疏副本反演](pressure-entropy.md#从等权到任意正窗)即得 C。反向 C 也给 (3) 的固定步收敛，逐步用非退化的根和截断二点的传递即可。

这里更新的收缩发生在同一格距内。它保证能在两端各用固定步数、只读外部正场下的分离协方差，控制整个区间的相对振幅。尚未证明两张实际格距表的固定步输出差消失，也未证明 (12) 中的带号积分在全尾消失。
