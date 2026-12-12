# 径向方向得分的协方差

采用[双向选择 (1)–(6)](split.md)的前提。$\phi(t)=\Phi(e^t)$。以下读数在实际律 $P$ 中取，$b(r)=b_X(r)$，$m=\int_{\mathbb R^3} b(|z|)\,dz$。对任一 $h\in C_c^1(\mathbb R)$，写 $h_x=h(\log |x|)$。有
$$
 \boxed{\quad
    \frac12\iint b(|x-y|)(h_x-h_y)^2\,dx\,dy
                  \le\int \phi'(t)h'(t)^2\,dt .
 \quad}                                                           \tag{1}
$$
任意有界紧支实测试 $k$ 还给出
$$
 \boxed{\quad
    \left(m\int h_x k(x)\,dx\right)^2
          \le \left(m\int h_x^2\,dx+\int\phi'(t)h'(t)^2\,dt\right)
                    \iint b(|x-y|)k(x)k(y)\,dx\,dy .
 \quad}                                                           \tag{2}
$$
(1) 也适用于 $h$ 在有限区间外各取常值，允许两端的值不同。$h$ 的斜率没有符号限制。证明中只用 $P$ 的真实条件律，没有将有限反演所得的熵直接替换为 Fisher 信息。

## 两个端面的条件均值

令
$$
       A_t=(\partial_t\log h_t)(\xi_t),\qquad
       B_t=(\partial_t\log g_t)(\xi_t)
$$
用[径向熵 (3)](radial.md#球面两侧的因子)的两份正因子，下标 $h_t$ 与测试 $h$ 无关。给出 $\xi_t$ 后，$A_t$ 恰是 $B_{e^t}$ 内点迹积分的条件均值，$B_t$ 恰是球外点迹积分的条件均值。外部按[体场 (5)](volume.md)求和。第一式由微分 $h_t$ 和 Gibbs 条件律，第二式再用[双向选择 (2)](split.md)及 $n_t=h_t g_t$。二者亦各为给出**另一整侧**后的条件均值，由 Markov 性。

记
$$
       C(s,t)=\iint_{|x|<e^s,\ |y|>e^t}b(|x-y|)\,dx\,dy
                        \qquad(s\le t).
$$
该函数连续且在紧段有界，由[压强 (2)](pressure.md)即得。于是
$$
                     E_P A_s B_t=C(s,t),\qquad s\le t .             \tag{3}
$$
先把内球积分对 $s$ 时刻球面以外资料条件化，再将外部积分对 $t$ 时刻球面以内资料条件化，或反向撤去两次条件化。二点公式采用[体场 (2)](volume.md)，远端用前述上盖。

## 离散方向得分

在固定紧段上取等距分割 $t_i$，步长 $\delta$，略记 $u=t_i,v=t_{i+1}$。以实际的正向环读数计算[双向选择](split.md)的对数似然 $\ell_i=\log(dP^+_{u,\delta}/dP^-_{u,\delta})$，置
$$
         J_i=\tfrac12(1-e^{-\ell_i}),\qquad K_i=J_i-\delta B_u .
$$
它们只读该环。若 $\mathcal F_u^-$ 为包含球面的球内资料，$\mathcal F_v^+$ 为含球面的球外资料，则
$$
 \begin{aligned}
     E_P[J_i\mid\mathcal F_u^-]&=0,\\
     E_P[J_i\mid\mathcal F_v^+]&=\tfrac12\left(
                      1-\frac{n_{u-\delta}}{n_v}(\xi_v)\right)
                =\delta(A_v+B_v)+o_{L^2(P)}(\delta).
 \end{aligned}                                                      \tag{4}
$$
这是因为两向的起始边际相同，终端边际分别为 $n_v,n_{u-\delta}$，两侧再由 Markov 性延伸。末式的余项在紧段一致，由 $n_t$ 在每个有限阶空间连续可微及逆矩。$B_t$ 作为同一场上的读数在 $L^2(P)$ 连续，先在 $Q$ 下用球面伸缩的强连续性和 $\partial_t\log g_t$ 的连续性，再用大球密度矩。于是也有
$$
 \begin{aligned}
     E_P[K_i\mid\mathcal F_u^-]&=-\delta B_u,\\
     E_P[K_i\mid\mathcal F_v^+]&=\delta A_v+o_{L^2(P)}(\delta).
 \end{aligned}                                                      \tag{5}
$$
对 $i<j$，需在第 $j$ 段先用第一式，再在第 $i$ 段用第二式。由 (3)，
$$
         E_P K_i K_j=-\delta^2 C(t_{i+1},t_j)+o(\delta^2).
                                                                    \tag{6}
$$

## 对角方差

有
$$
      \sum_i\left|E_P K_i^2-\delta\phi'(t_i)\right|\to0 .           \tag{7}
$$
为从相对熵转到平方似然，先补充[大跳估计 (6)](split.md#排除大跳的贡献)的权。在 $Q$ 下，沿这些分割有某个 $\eta>0$ 使
$$
    \sup_\delta \left\|\sum_i\ell_i^2\right\|_{1+\eta}<\infty,\qquad
    \sup_\delta E_Q e^{c\max_i|\ell_i|}<\infty
                             \quad\text{对每个固定 }c>0,\qquad
    \max_i|\ell_i|\longrightarrow0\quad\text{依概率}.              \tag{8}
$$
第一和第三项按双向选择稿的两鞅对数分解。具体地，紧段上的 $L(t)=L_0(B_{e^t})$ 的增量在略高于二阶的空间有严格高于半次的幂。两鞅对数有连续版本，增量平方和具有任意固定阶的一致矩界。其余误差在任一有限阶空间为 $O(\delta)$，故这些平方和在略高于一阶空间趋零。

核对中间一项。两鞅及其逆的上确界有任意固定阶矩。对 $L$，$e^{\pm cL}$ 的增量在二次空间也有严格高于半次的幂，用上述增量界和指数矩。故它们在紧段上的上确界有二次矩，由二幂网格上取最大增量再求和，或 Kolmogorov 判据的矩界。端点余项是 $\log h_{u+\delta}-\log h_{u-\delta}$ 在同一球面记录上的值。每项有任意固定阶的一致指数矩，且是 $O_{L^p}(\delta)$，所以其指数与一之差在二次空间为 $O(\delta)$，最大值仍有界。环势误差同理。由此得 (8)。

取稍大球的局部密度矩及 Hölder，(8) 给出对每个 $\epsilon>0$，
$$
       \sum_i E_P[\ell_i^2 e^{2|\ell_i|}
                            \mathbf1_{|\ell_i|>\epsilon}]\to0 .
$$
因此 $(1-e^{-\ell_i})^2$ 和 $\ell_i(1-e^{-\ell_i})$ 的期望之差按绝对值求和趋零，小量区用 Taylor 余项。后者期望恰是两向相对熵之和，按[双向选择 (5)](split.md#比较两种方向)为 $4\delta\phi'(u)+o(\delta)$。这证明 (7) 在 $J_i$ 上成立，扣去 $\delta B_u$ 的代价用 Cauchy 及紧段上二次范数有界即可消去。

## 双线性配对

对固定紧支连续 $a$，取分割覆盖其支撑，记 $K_\delta(a)=\sum_i a(t_i) K_i$。由 (6)、(7) 和 Fubini，
$$
 \begin{aligned}
   \lim E_P K_\delta(a)^2
        &= \int \phi' a^2-2\int_{s<t} a(s)a(t)C(s,t)\,ds\,dt\\
        &= \int\phi' a^2
              -\tfrac12\iint b(|x-y|)
                        \left(\int_{\log|x|}^{\log|y|} a\right)^2 dx\,dy .
 \end{aligned}                                                       \tag{9}
$$
取 $a=h'$ 得 (1)。绝对可积由 $m<\infty$ 及 $a$ 的紧支保证，至少一端在固定球内。

对于 $\Theta(k)$，把积分分成第 $i$ 段以前、以后及该段本身。前两项用 (5)，第三项在总和中趋于零，由增量平方和 (7) 及
$\sum_i\|\Theta(k\mathbf1_{t_i<\log|x|<t_{i+1}})\|_2^2\to0$。后者用二点积分的支配收敛，落在同一带的两点须在同一半径的极限零集内。故
$$
 \lim E_P K_\delta(h')\Theta(k)
       =\iint_{|x|<|y|} b(|x-y|)(h_y-h_x)(k(y)-k(x))\,dx\,dy .
$$
于是 $Z_\delta=\Theta(h_\cdot)+K_\delta(h')$ 与 $\Theta(k)$ 的二次配对趋于 $m\int h_x k(x)dx$。由 (9) 和最后的配对公式取 $k(x)=h_x$，得
$$
        \lim E_P Z_\delta^2=m\int h_x^2 dx+\int\phi' h'^2 .
$$
用 Cauchy 即证 (2)。本节只求了二阶配对，没有声称 $K_\delta$ 本身强收敛。
