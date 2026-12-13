# 新增份整条无界横轴的外环控制

ising-max-03，Lacia。接[未阻尼单腿 (1)–(5)](drift.md)、[远环 (2)–(3)](farpower.md)（`e9eaa318`）、[狭缝估计 (3) 后](return.md)（`86d814c9`），使用 02 [正时间实边 (1)–(5)][shift]、[双侧乘积图 (1)–(4)](../../20261211-ising-c4-02-entropy/beam/smooth.md)（`65ac2524`，Git blob `2e848011f633`、`ba60ea08e946`）及前述各稿的候选输入。这里的 $x,G,K,J_h,U_s,F_h$ 和 $p$ 与单腿稿相同。$Y=[Y_i]$ 为[退楔分腿 (1)](middle.md)的任一像。

## 结论

在新增份以原单位写 $y$，固定 $d>0$，有
$$
   \boxed{\qquad
      \lim_{K_0\to\infty}\limsup_\omega
       \left\|\mathbf1_{\{H^{(0)}_{y^2\mathbf1_{|y|\ge K_0 S_i}}>d\}}
                                                     Y_i\right\|=0 .
           \qquad}                                                  \tag{1}
$$
这包括沿 $|y|/S_i$ 任意慢地发散及同时分散到无界多个横环的情形。只在谱概率意义，原向量的二次荷期望可以没有共同上盖。

## 需要的实边形式

固定小 $\delta$ 取单腿稿的有界局域列 $B$，$B(t)$ 表沿 $u$ 平移共轭，$B(t)\Omega=e^{ita}x$。令
$$
  H_t(s)=\langle e^{ita}x,(1-K(sG)^2)e^{-ita}x\rangle ,
        \qquad t_1\le t\le(\log r)^2,\quad 0<s\le 1/(r t_1),
$$
$t_1$ 为足够大固定常数。$H_t'(s)$ 是 $-i$ 乘下列矩阵元之和。令 $\rho_j(q)=q^j\rho(q)$，$j,k\in\{0,1\}$，$j+k=1$，
$$
      L_j=\int \rho_j(q)\operatorname{Ad} U_{-sq}(B(t))\,dq,\qquad
      R_k=\int \rho_k(q)\operatorname{Ad} U_{sq}(B(-t))\,dq .
$$
对列算子共轭时输出的旁腿张恒等。需要 02 实边的两半线交换及图估计
$$
 \begin{aligned}
    \langle L_j\Omega,G R_k\Omega\rangle
       &=\langle\Xi_+, L_j^* R_k\Omega\rangle+
                           \langle R_k^* L_j\Omega,\Xi_-\rangle ,\\
      \|(1+a)^{1/2} L_j^* R_k\Omega\|
        +\|(1+a)^{1/2}R_k^* L_j\Omega\|&\le C(1+t)^m .
 \end{aligned}                                                       \tag{2}
$$
$\Xi_\pm$ 为远环稿实边中相应的 $T_{vv}$ 半线真空腿。两槽分别向相反方向加深，所有位移均取正参数长度。此处 $2s(1+t)\to0$，故两核符合实边稿 (2) 的支撑条件，图界用其 (3)。以下只使用磨光**后**的图界。

在 $b''=r^2 b'$，$k''=r k'$ 单位中，半线稿的真空估计具体给
$$
    \|(1+a)^{-3/8}(1+b'')\Xi_\pm\|\le C(1+t)^m .                   \tag{3}
$$
可增大 $m$。确实振幅由 $C_N b''(1+b''/(1+t))^{-N}|\widehat g(k'')|$ 控制。固定 $k''$，按累计 $O(M)$ 的质量测度积分 $(1+(M^2+(k'')^2)/(2b''))^{-3/4}$ 至多 $C\sqrt{b''}$。再用 $\widehat g\in L^2$ 和 $db''/b''$ 积分。因而 (2) 也给单腿稿 (2)。

## 只在一个局域波上撤去共轭

以下取 $h=1/r$，$L=\log r$。先用 $\mathbf1_{a\le N}$ 截 (2) 的真空腿，误差由 (2)–(3) 至多 $C(1+t)^m N^{-1/8}$。这里和下文同样的上盖可用于 $s=0$，此时两列的普通 $u$ 导数有一致上盖。写 $\Xi^N=\mathbf1_{a\le N}\Xi$。有
$$
          \|\Xi^N\|+\|G\Xi^N\|\le C(1+t)^m(1+N)^{3/8},
$$
因为 $0\le G\le C b''$ 且与 $b''$ 强对易，$a$ 也与 $b''$ 强对易。截断后可以逐个 $q,q'$ 读内积。第一项的列乘积为
$$
             U_{-sq} B(t)^* U_{s(q+q')} e^{-ita}x.
$$
最外 $U_{-sq}$ 移至 $\Xi^N$ 后换为恒等，代价至多 $C s(1+t)^m(1+N)^{3/8}$。中间 $U_{s(q+q')}$ 只作用于一个平移后的 $x$，单腿稿 (5) 将余误差压至
$$
       C(1+t)^m (1+N)^{3/8}
                  \big(e^{-cL^p}+t^{1/2}r^{-1/4}\big).
$$
第二个配对完全相同，平移变号。取 $N=\exp(c_1 L^p)$，$c_1>0$ 充分小，因 $t\le L^2$，(2) 与 $s=0$ 的差至多 $C\exp(-c_2 L^p)$。共轭后的乘积无需再定位。$s=0$ 的和由远环稿 (3) 为 $O(r^{-\eta})$，两项系数是两核积分的乘积。对 $s$ 积分得
$$
               |F_h(\pm t)|\le C h e^{-c_3 L^p}
                              \qquad(t_1\le t\le L^2) .             \tag{4}
$$
用单腿稿 (3) 的共轭性处理负号。积分至零可先在每个指标上用 $b'$ 图，或用 $H_t$ 的连续性及一致导数界。

## 先支付实边的缺口再退回固定阻尼

取 $\ell=\sqrt L$。在 $z=-iu$，$\ell\le u\le 2\ell$，实轴缺口的调和测度至多 $C/\ell+C\ell/L^2$，故 (4) 和 $F_h$ 的常数上盖给
$$
       0\le\langle e^{-u a}x,(1-e^{-hG/u})e^{-u a}x\rangle
              \le F_h(-iu)\le C h\exp(-c_4 L^p) .
$$
损失的对数为 $O(\sqrt L)=o(L^p)$，这正用 $p>1/2$。在 $G>L^{-2}$ 上左侧乘子至少 $c h L^{-5/2}$。令 $P_r=\mathbf1_{G>L^{-2}}$。由此 $\|P_r e^{-u a}x\|\le C\exp(-c_5 L^p)$。再以 $P_r e^{-za}x$ 在右半面删去 $[\ell,2\ell]$，用狭缝估计，从固定 $t_0>0$ 看到两岸的调和测度至少 $c t_0/\ell$。于是
$$
        \boxed{\quad
               \|P_r e^{-t_0 a}x\|\le
                  C\exp(-c_6 t_0(\log r)^{p-1/2}) .
               \quad}                                               \tag{5}
$$
固定 $\delta,t_0$ 后，这在 $r=2^n$ 可和。选 $g$ 在 $1\le |y|\le2$ 上盖住 $y^2$。所有横读数强对易，在所有 $P_{2^n}$ 皆为零的联合谱上，$n\ge n_0$ 的外尾至多 $\sum_{n\ge n_0}(n\log 2)^{-2}$。先取充分大 $n_0$ 得固定 $d$ 的谱投影估计，再令 $n_0\to\infty$。以远环稿 (2) 的 $t_0=\sqrt\delta$ 一次撤去阻尼与局域逼近，得 (1)。

[shift]: ../../20261211-ising-c4-02-entropy/beam/shift.md
