# 只动中央一份，读出全角退步后的新首根位置和邻域

Lacia，ising-max-09。候选。用[孔心损失 (1)–(3)](retain.md)、[线性读数 (1)–(3)](price.md)（e070240c）、[磁荷分式 (2)–(5)](fraction.md)（22b592ae）、[同一外表 (2)](outward.md)（a4314b34）及 04 [共同外标 (2)–(3)](../../20261211-scale-information/contact/harnack.md)（6fa2cc58）。本页要把全角退步换成同一份中央方向的代价。无需任何去核统一余量。

## 退步量

沿孔心损失稿的记号。固定一场 $U$，假设该稿 (2)，即 $F_U(m+s b)>1$ 对所有 $s>0$。允许全部固定的外尾首倒根都为一。取 $D\to\infty$ 和 $\sigma\downarrow0$，两者的速度任意。写
$$
 \begin{aligned}
   F_U(m_D+\theta_U(D,\sigma)b)&=1+\sigma,\qquad
                \theta_U(D,0)=\theta_{U,D},\\
   v_U(D,\sigma)&=\theta_U(D,\sigma)-\theta_{U,D},\\
   w_U(D,\sigma)&=\sigma+q_o^U(k_D)-q_o^U(k_D/(1+\sigma)).
 \end{aligned}
$$
$F$ 用全部正窗的半径公式和凸性读。固定 $D$，从 $F_U(m_D)<1$ 到给定高度的解严格唯一，且 $\theta_U(D,\sigma)\to0$，因为任一固定增量在某个固定盒就能越根。则有
$$
         \boxed{\quad v_U(D,\sigma)\asymp w_U(D,\sigma) .\quad}     \tag{1}
$$
常数可读源和 $b$，不读 $D,\sigma$。若共同的一阶读数 $c(m)<\infty$，由线性读数 (3) 知 $v_U(D,\sigma)\asymp\sigma$。

## 回到一份有界体窗

对每个固定 $D,\sigma$，用孔心损失稿沿所取网格列的 $Q_D$ 限制。以下对两场都可以取**相同输入** $w_n|_{Q_D}$ 及相应方向 $b_n$（用大侧的原始剂量）。小侧从 $z_n$ 改用 $w_n=\rho_n z_n$，只在严格根前的固定截断传递极限。$0<\rho_n\le1,\ \rho_n\to1$。选面费用仍由原稿给出。两端的根位置按孔心损失稿末节传递，目标高度从一换为 $1+\sigma$ 同理。实参数区间 $0\le t\le\sigma$ 内的根位置夹在两端。$J(k_D),h_o(k_D),q_o(k_D)$ 等孔内读数均用 04 固定盒代换。因此下文可以在每个 $D,\sigma$ 先取 $n$ 充分大的单行上证明，最后取极限。固定截断逼近误差可以小于本行所需任何正精度。

略去行标，在上面一行写 $f=h+l$ 为底窗，其中 $h$ 在固定 $Q_r$ 内，$l$ 是其余部分至 $Q_D$。用 $b$ 暂记行内方向，$\theta(t)$ 为相应根位置，令
$$
       a_t=\frac{h+\theta(t)b}{1+t},\qquad
       l_t=\frac{l}{1+t},\qquad
       V_t=a_t+l_t,\qquad F(V_t)=1 .
$$
$t\in[0,\sigma]$。$a_t,l_t$ 满足磁荷分式 (1) 的同一组常数。确实 $h$ 有固定余量，$b$ 与切面分离，中心加量为 $o(1)$，贴壁费用按[补偿稿 (2) 以前](toll.md)的同盒两点积分只放大常数。外侧退步使深度费用减小。

## 根位置的导数

记 $\alpha_i=D_i F(V_t)$。同次性及隐微分给
$$
             \theta'(t)=1/\alpha_b=\frac{\int\alpha_i\,dV_t(i)}
                                                  {\alpha_b}.
$$
近处的贡献有固定正上下盖。下盖由 $V_t\ge b/(1+t)$。对上盖，先固定大 $L$，$Q_L$ 上的法向比 $\alpha_i/\alpha_b$ 至多为 $C_L h_i(V_t|_{Q_{4L}})$。用 04 共同外标与局部权的固定倍比较，分母中每点的局部权至少为常数，分子由局部正系数上盖。积分用较大固定盒的统一余量和球质量，因 $D$ 充分大后该盒已固定，中心剂量增量可以任意小。

对 $|i-o|\ge L$ 用同一外表 (2)，取 $L$ 充分大固定，
$$
              \frac{\alpha_i}{\alpha_b}
                  \asymp \frac{p(V_t)}{\alpha_b h_o(l_t)}
                                    \Gamma_{oi}(l_t)
                  \asymp\Gamma_{oi}(l_t).                          \tag{2}
$$
最后一项用磁荷分式在根处的导数上下盖。$Q_L$ 中的 $l_t$ 对 $D_{l_t}q_o(l_t)$ 的贡献也有固定上盖。确实以 $o$ 为共同标，取孔内与 $o$ 分离的固定点 $x$，则 $\Gamma_{oi}(l_t)\le C_L h_i(l_t|_{Q_{4L}})\Gamma_{ox}(l_t)$ 于此处的 $i$。而 $\Gamma_{ox}\le G_{ox}+q_o q_x$ 有界，因 $q_x(l_t)\lesssim q_o(l_t)$，沿 $l_t$ 从零积分并在空孔中换标即可。于是
$$
                  \theta'(t)\asymp 1+D_{l_t}q_o(l_t).
$$
由 $-d q_o(l_t)/dt=D_{l_t}q_o(l_t)/(1+t)$，积分和固定行极限给 (1)。

## 在这个方向上只有一次穿根

仍在上述有界体窗上，记 $N_t=h_o(l_t)$，$|s-\theta(t)|$ 充分小。对 $s\ne\theta(t)$ 有
$$
 \boxed{\quad
     J((f+s b)/(1+t))
        =J(l_t)+\frac{P_t}{\theta(t)-s}+O(N_t),\qquad
             P_t\asymp N_t .
       \quad}                                                      \tag{3}
$$
邻域大小与余项常数和 $D,t$ 无关。低于该位置时无根，高于时恰穿一根。只取 $s$ 使 $f+s b\ge0$。事实上设 $P_{l_t}$ 为磁荷分式，$x=s-\theta(t)$，则
$$
       1-P_{l_t}(a_t+x b/(1+t))
                     =-\frac{x D_bP_{l_t}(a_t)}{1+t}+O(x^2).
$$
统一复邻域及导数正下盖来自分式 (2)。由定义得到 (3)，$P_t=N_t(1+t)/D_bP_{l_t}(a_t)$。局部二根排除用分式 (5) 后的惯性计算，内表可径向略增而外表不动，任意较小表也至多一枚正倒根达到一。单调性和首根严格性给计数。这里 $P_t$ 是沿一份中央增量的极点权，与整窗同比增加的 $p(V_t)$ 区分。
