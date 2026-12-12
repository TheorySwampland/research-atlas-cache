# 磁荷谱全正阶与逐点三次势

采用[一次矩右极限稿 (2)–(4)](right.md)的逐点势、[指数变量稿 (1)–(4)](ordered.md)的全部序，及前者的[有限图指数势 (7)](../radius.md)输入。$h$ 一律为非负有界紧支体窗。在同一份 $Z$ 上略去下标，$m(h)=\int h$，
$$
       P_h(x)=\sum_{j\in\mathbb Z} K(2^j) h(B_{2^j}(x))^2,\qquad
                   P_h^*=\sup_x P_h(x).
$$
本稿是远端磁荷谱 $\mu_h$ 的估计。它与[普通磁窗全部倒根幂和](../coefficient/tree.md)使用的谱权不同，直径三点核在首标处的势包含全部半径层之和。

## 全部正阶

对每个固定 $p>0$，有
$$
     \boxed{\quad
          c_p\int h P_h^p\le M_p(h)\le C_p\int h P_h^p .
        \quad}                                                       \tag{1}
$$
特别地，若两份二点核满足 $K_Y\le A K_X$，则所有这样的窗都有
$M_{p,Y}(h)\le C'_p A^p M_{p,X}(h)$。此式仅给有限常数。下文还给一份在逐点势有界的窗上加入任意强窗的混合余项。

## 逐点高阶与分层

若 $k$ 为非负整数，$u\ge0$，则
$$
               DM_k(h)[u]\le C_0 C_1^k (P_h^*)^k m(u),              \tag{2}
$$
其中 $M_0=m$。按[一次矩右极限稿 (4)](right.md)的证明，取磁荷梯度在 $i t h$ 上的 $2k$ 次系数，用[有限图指数势 (7)](../radius.md)的至 $2k$ 阶截断即可。确实，$Q(t h)/t$ 的 $2k$ 次系数是 $(-1)^k M_k(h)$，按窗沿 $u$ 求导再取虚场，即得 $DM_k(h)[u]$。估计中 $h$ 先乘固定小常数除以 $\sqrt{P_h^*}$，截断的全部系数非负，恢复量级即得 (2)。每个 $DM_k(h)[u]$ 展开为非负窗的混合多项式时，各项非负，原因同[有限图稿 (3)](../radius.md)。由[指数变量稿 (3)](ordered.md)和正测度矩插值，(2) 以依赖 $p$ 的常数对任意实 $p>0$ 成立。另有
$$
     DM_1(h)[u]\asymp\int u P_h,\qquad
     DM_p(h)[h]=(1+2p) M_p(h).                                    \tag{3}
$$

分层 $h_n=h\mathbf1_{\{2^n\le P_h<2^{n+1}\}}$，$h_{\le n}=\sum_{j\le n}h_j$。由[一次矩右极限稿 (3) 的支撑论证](right.md)，
$$
                          P_{h_{\le n}}^*\le C 2^n .               \tag{4}
$$
因在被保留的支撑内已有上盖，支撑外任一球可移到最近支撑点并放大固定倍数。单个有界紧支非零窗只需有限个非空层，原因是 $P_h$ 有有限上盖且在支撑上由某个大球给出正下盖。沿 $h_{<n}+\theta h_n$ 使用 (2) 再相加，
$$
             M_p(h)\le C_p\sum_n 2^{np}m(h_n) .
$$
这就是 (1) 上盖。

## 下盖

当 $p\ge1$，对 $\rho_{h,h_n}$ 用 Jensen、(3) 和总质量 $m(h_n)$ 给 $DM_p(h)[h_n]\gtrsim_p 2^{np} m(h_n)$，用 (3) 求和即可。取 $0<p<1$。在每个第 $n$ 层，令 $g_n$ 为保留其中满足
$$
           P_{h_{\le n+L}}(x)\ge P_h(x)/4
$$
的部分，$L$ 为待选大整数。对被去除的点，由逐层三角不等式，存在某个半径 $r$ 使 $h_{>n+L}(B_r(x))>h(B_r(x))/2$。以 $h\,dx$ 为底测度，对 $\mathbf1_{\{P_h\ge 2^{n+L+1}\}}$ 用中心极大函数弱一型估计，得到
$$
              m(h_n-g_n)\le C m(h_{>n+L}) .
$$
所需弱一型只用有限维中心盒的 Besicovitch 覆盖，所取见证盒可限于一段有界半径，不要求底测度倍增。加权求和给
$$
        \sum_n 2^{np}m(h_n-g_n)
              \le \frac{C\,2^{-Lp}}{2^p-1}
                                    \sum_n 2^{np}m(h_n).
$$
取固定大 $L=L(p)$ 使系数小于 $1/2$。

现将 $DM_p(h)[g_n]$ 下盖为 $DM_p(h_{\le n+L})[g_n]$，这是[指数变量稿 (1)、(3)](ordered.md)的上尾序。用 $\rho=\rho_{h_{\le n+L},g_n}$，由 (2)–(4) 得
$$
      \int v\,d\rho\gtrsim 2^n m(g_n),\qquad
      \int v^2\,d\rho\lesssim 2^{2(n+L)} m(g_n).
$$
对一阶矩在 $p$ 和二之间作 Hölder 插值，得 $\int v^p d\rho\gtrsim_p 2^{np}m(g_n)$。由保留的总权和 (3) 得 (1)。

## 弱窗与任意窗的交叉项

若 $P_g^*\le A$，则对任意非负有界紧支 $w$，
$$
 \boxed{\begin{aligned}
  0&\le M_p(g+w)-M_p(g)-M_p(w)\\
   &\le C_{p,A}\Big[m(w)+
                  m(w)^{\theta_p} M_p(w)^{1-\theta_p}\Big],
      \qquad
       \theta_p=\min\{1/2,1/(2p)\}.
 \end{aligned}}                                                     \tag{5}
$$
下盖由 $DM_p$ 沿正方向非减。上盖对 $w$ 依其自己的势分层，仍写 $w_n$。令 $v=w_{<n}+\theta w_n$，$u=w_n$，$0\le\theta\le1$，要估
$$
              \Delta_p=DM_p(v+g)[u]-DM_p(v)[u]\ge0 .
$$
$n<0$ 用 (2)、(4) 及 $P_{a+b}\le 2(P_a+P_b)$ 得 $\Delta_p\le C_{p,A}m(u)$。在 $n\ge0$ 且 $p=k$ 为正整数时，保留混合多项式中至少有一枚 $g$ 的项，得到
$$
         \Delta_k\le 2^{-n/2}DM_k(v+2^{n/2}g)[u]
                     \le C_{k,A}2^{n(k-1/2)} m(u).                 \tag{6}
$$
当 $p>1$ 非整数时，$\Delta_p$ 是非负上尾差
$$
            \rho_{v+g,u}((t,\infty))-\rho_{v,u}((t,\infty))
$$
对 $t^{p-1}dt/\Gamma(p)$ 的积分。在两相邻整数之间作 Hölder，得 (6) 的实数版本。当 $0<p<1$，以同一分位数作有序耦合 $T_+\ge T_-$，两份 $\rho$ 先除以共同的 $m(u)>0$。用
$T_+^p-T_-^p\le (T_+-T_-)^p$ 和 Jensen，按 (6) 的一次式得到
$$
                        \Delta_p\le C_{p,A}2^{np/2}m(u).
$$
零质量层可略。对 $\theta$ 积分后相加，用 (1) 下盖和
$$
      \sum_n 2^{np(1-\theta_p)} m(w_n)
           \le m(w)^{\theta_p}
                   \left(\sum_n 2^{np}m(w_n)\right)^{1-\theta_p}
$$
得到 (5)。这个混合界在高势部分占少量质量时保留纯强窗的系数一。由此得到[全正阶最佳比的连续性](continuity.md)。
