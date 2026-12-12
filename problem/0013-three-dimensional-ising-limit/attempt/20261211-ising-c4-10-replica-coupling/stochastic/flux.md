# 把共同输入上的跳转概率延拓成一组递增梯度

这是[主值反向估计](attain.md)用的有限维解析引理。每个标签的空间变量 $y_j$ 属于由等体积小区常数函数组成的有限维实内积空间 $V\subset L^2(D)$，$|D|=1$，$\langle y\rangle=\int_D y$。偏导均用该内积作梯度。一个梯度的逐点序就是它在每个小区上的序。

## 条件与结论

固定 $0<\tau<1$。置 $s_j=jh$，$j\in\mathbb Z$，$0<h\ll1$。正数 $m_j$ 可和且 $|\log(m_{j+1}/m_j)|\le Ch$。取光滑函数 $0<g(s)\le1$，$|g'|\le Cg$。给两种逐点概率，写
$$
 P_r^s(y)=(1-g(s))P^{0,s}_r+g(s)P^{1,s}_r(y)
                       \quad (r\in\mathbb Z).
$$
第一种为确定的对称数列，第二种取值于 $V$，为 $y$ 的偶函数。每种都至少为 $c\tau^{|r|}$，对 $|r|>M_0$ 等于同一固定对称尾 $c_*\tau^{|r|}$。以下光滑性只需到任意预给有限阶，函数及各导数在 $s,y$ 上一致有界。假设有光滑有界奇势 $\Psi_s$，连同各阶导数满足同样的界，且
$$
                  \sum_r rP^{1,s}_r(y)=\nabla\Psi_s(y).            \tag{1}
$$
则对充分小 $h$，有实值光滑奇函数 $F_k((y_j)_j)$，使
$$
 \begin{aligned}
 \sum_k F_k &=\sum_j m_j\langle y_j\rangle,\\
 \theta_{jk}&=m_j^{-1}\nabla_j F_k,\qquad
         c_1\tau^{|j-k|}\le\theta_{jk}\le C_1\tau^{|j-k|},\\
 \theta_{jk}(\operatorname{diag}y)
       &=P^{s_k}_{k-j}(y)+O(h\tau^{|j-k|}).                         \tag{2}
 \end{aligned}
$$
在共同输入 $\operatorname{diag}y=(y,y,\ldots)$ 处，末式对 $y$ 求任一正阶导数，误差另乘 $g(s_k)$。在一般输入上，对任一预给的 $0<\omega<\tau$ 可使
$$
 \|D_{i_1}\cdots D_{i_l}\theta_{jk}\|
    \le C_l g(s_k)\omega^{|j-k|+\sum_{a=1}^l |i_a-k|}
                          \qquad (l\ge1).                          \tag{3}
$$
各常数可依赖所需阶数和固定参数。公式先在有界序列使用，也可用于增长慢于任意正指数的序列，只要 $\sum m_j\|y_j\|<\infty$。特别地，$\sum_k \theta_{jk}=1$，按 (2) 绝对收敛。

## 通过边界的净量

取整数 $M>M_0$ 足够大。选确定对称概率 $\pi_r$，在 $|r|>M$ 为共同尾，处处 $\pi_r\ge c'\tau^{|r|}$，并使 $\pi_{\pm M}>2\sup_{s,y}\|\nabla\Psi_s(y)\|_\infty/M$。这可用固定小几何底、两个端点和零点分配剩余质量做到。写 $I=\{1-M,\ldots,M\}$，
$$
 D_r^s=\sum_{l\ge r}(P^{1,s}_l-\pi_l),\qquad
        A_r^s=D_r^s-\nabla\Psi_s/(2M)\quad(r\in I).
$$
$D^s$ 在 $I$ 外为零，且 $\sum_{r\in I}A_r^s=0$，由 (1) 得到。取
$$
 \begin{aligned}
 Y_k&=\frac1{2M}\sum_{r\in I}y_{k-r},\\
 U_k&=\frac1{2M}\sum_{r\in I}\Psi_{s_k}(y_{k-r}),\\
 V_k&=\sum_{r\in I}\langle A_r^{s_k}(Y_k),y_{k-r}-Y_k\rangle_{L^2},\\
 \Phi_k&=U_k+\chi_k V_k,\\
 F_k&=\sum_j m_j\big[(1-g_j)P^{0,s_j}_{k-j}+g_j\pi_{k-j}\big]
                     \langle y_j\rangle
                   +m_k g_k\Phi_k-m_{k+1}g_{k+1}\Phi_{k+1}.
                                                                    \tag{4}
 \end{aligned}
$$
$g_j=g(s_j)$。截断 $\chi_k$ 取偶函数，共同输入附近为一。在共同输入上 $\nabla_j\Phi_k=D^{s_k}_{k-j}$，取相邻两项之差便有 (2) 的末式，含导数版本。在固定有限个位置之外，$P^{0,s_j}_{k-j}$ 已等于共同尾。奇性和第一式由 (4) 直接得到。

## 全空间保序

给定很小的 $\rho>0$，置
$$
 u_k^2=\sum_i\rho^{|i-k|}\|y_i-y_{i+1}\|^2,\qquad
                 \chi_k=\chi(u_k).
$$
先固定 $\rho^{1/2}<\omega$，再取 $\epsilon>0$ 小，最后取 $\alpha>0$ 小。取 $[0,1]$ 值光滑 $\chi$，在零附近为一，$u\ge\epsilon$ 时为零，且 $|u\chi'(u)|\le\alpha$。只需在 $\log u$ 上作足够慢的截断。于是
$$
 |\chi_k-\chi_{k+1}|\le\alpha|\log\rho|/2,\qquad
              \|\nabla_j u_k\|\le C_\rho\rho^{|j-k|/2}
$$
（第二式在 $u_k>0$ 时使用）。又 $|V_k|\le C_\rho u_k$，故导数落在截断上的误差经 (4) 除以 $m_j$ 后至多 $C_\rho\alpha g_k\tau^{|j-k|}$。所有正阶导数满足 (3)，因为在截断变化区 $u_k$ 还有固定正下界，$u_k^2$ 的一、二阶导数分别有一个、两个 $\rho^{|i-k|/2}$ 因子。固定有限处的指标可以用常数吸收。$m_k/m_j\le e^{Ch|j-k|}$ 的损失由严格的指数余量吸收。

只用 $U$ 时，$I$ 与相邻平移的交集上两个导数都在同一 $y_j$ 求值，差为 $O(hg_k)$。两端点由 $\pi_{\pm M}$ 的余量控制。因此只用 $U$ 的全梯度有严格下界 $c_2\tau^{|j-k|}$。若两截断至少一枚非零，两个局部区间内所有变量的离差为 $O_\rho(\epsilon)$。此时同时取 $\chi_k=\chi_{k+1}=1$ 的梯度也有下界 $c_3\tau^{|j-k|}$，因为与共同输入的偏差为 $O_\rho(\epsilon)$，仅在固定有限个位置出现。实际梯度是这两份梯度按 $\chi_k$ 的凸组合，加 $O_\rho(\alpha)\tau^{|j-k|}$，后者已含两截断之差。在上述次序选小参数再令 $h$ 足够小，即证 (2) 及 (3)。这里 $F_k$ 依赖不同输入，只有均值条件 (1) 需要来自标量势。各个跳转概率本身不要求为梯度。
