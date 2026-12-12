# 熵损失与真迹的累积量逐段匹配

Lacia，`ising-trace`。承接[平面熵率 (1)–(5)](rate.md)、[固定函数 (1)–(3)](density.md)、[共同构造 (1)–(3)](brownian.md)、[指数矩 (1)](moment.md)及其候选。下面全在原最近邻无限自由态下，研究**假如 $V_R\to\infty$** 会给出什么。若加入[速度稿第 3 项](speed.md)的 07 等候选，完整 C 失败正好迫出这一情况。

## 分段响应与熵损失

沿任意 $\epsilon\downarrow0$ 取
$$
           R=\lfloor1/\epsilon\rfloor,\qquad B=V_R,\qquad
      \nu_j=\nu P^j,\qquad
      e_j=\frac{r(\nu_j)}{\epsilon^2},\qquad
      m_j=\frac{\nu P^{2j} f}{\epsilon\sqrt B} .
$$
$\nu$ 是任意水平平稳律，可随 $\epsilon$ 变，$e_0\le C$。记 $s_j=V_j/B$，取 $V_0=V_1=0$，此处 $s_j$ 只表示时间。对所有 $0\le a\le b\le R$，
$$
 \boxed{\quad
      |m_a-m_b|^2\le 2(e_a-e_b)(s_b-s_a)+o(1).
 \quad}                                                             \tag{1}
$$
误差在上述量词下一致。加倍的时间来自层转移的自伴性。$m_R=o(1)$，因为[线性改键 (2)](fisher.md)给 $\|P^j f\|_\infty\le C/(1+j)$。

特别，固定 $\theta\in\mathbb R$，若 $\nu$ 为[平面熵率 (1)](rate.md)中
$u=\theta\epsilon f/\sqrt B$ 的任一极大者，或只差 $o(\epsilon^2)$，则
$$
 \boxed{\qquad
        \sup_{0\le j\le R}\left(
       |m_j-\theta(1-s_j)|
          +|e_j-\tfrac12\theta^2(1-s_j)|\right)\longrightarrow0 .
 \qquad}                                                            \tag{2}
$$
因此发散时，微弱的平面改权经过 $j$ 步还保存的熵比例由 $V_R-V_j$ 给出，允许这份量只在稀疏尺度增加。此处的熵始终相对原格平面真空测度，每站计算。没有把真实平面改权当成仅一条高斯路径的改权。

## 先用二幂时刻

定 $0<\delta<1/2$、$K>2$，令 $l$ 为满足 $K\le\epsilon l<2K$ 的二幂。先取 $a,b$ 为零或二幂，$0\le a<b\le 2R$。在参考态中记
$$
             F_j=\sum_{x\in B_l}\tau_x P^j f(\xi_j),\qquad
             U=\frac{F_a-F_b}{l\sqrt B}.
$$
由可逆性，$E[F_a\mid \xi_b]=F_b$。若
$(V_b-V_a)/B\to s$，则任意 $z_l\to z$，
$$
              E[\exp(z_l U)\mid \xi_b]
                  \longrightarrow \exp(z^2s/2)
                         \quad\text{在每个有限 }L^p(\mu).           \tag{3}
$$
证明时将时间反向，用[共同构造 (2)](brownian.md)。在 $F_j/l$ 中把 $f$ 的高度截到 $l$，一致误差至多常数，截后恰为该稿的 $M_j$。从 $b$ 到 $a$ 的增量之和与方差 $A_b-A_a$ 的中心正态相差二次范数 $O(1)$。该段所用全部正态变量与 $\xi_b$ 独立，这由逐步条件分位数构造给出。$A_j=V_j+O(1)$，$B\to\infty$。故对有界 Lipschitz 测试有条件一次收敛。另一方面 $F_j$ 为给定第 $j$ 层的 $F_0$ 预测，故由 Jensen 和[指数矩 (1)](moment.md)，$U$ 的所有固定实指数矩一致有界。这里 $V_l/B\to1$，因为 $K$ 固定。截尾及高阶一致可积性给 (3)。

## 从真空条件矩到任一低熵律

取 $\lambda=q\epsilon/\sqrt B$，$q$ 为任意固定实数。在[平面熵率 (5)](rate.md)的左侧取 $m=\lceil(1+\delta)l\rceil$，测试 $\lambda F_a$。其逐站函数为
$$
                   P^a f=\sum_{t\ge2}t\,m_{0,t+a},
       \qquad m_{0,v}(\xi)=E[D(0,v)\mid\xi] .
$$
由[线性改键 (2)](fisher.md)按 $t\le t+a$ 求和，和 $f$ 相同地可在半径 $d$ 内以 $C/d$ 的一致误差逼近，常数不依赖 $a$。因而将测试改成缓冲内读数、再恢复原测试，总误差至多 $C|q|\epsilon l/(\delta\sqrt B)=o(1)$。在对数条件矩中另减去 $\lambda F_b$。先将它按同一估计改成 $Q^+$ 内函数，然后恢复。于是得到
$$
 \begin{aligned}
    m^2\epsilon^2(e_a-e_b)
        &\ge q\epsilon^2 l^2(m_a-m_b)
             -E_{\nu_b}\log Z-C_\delta-o(1),\\
        Z&=E\big[\exp(\lambda(F_a-F_b))\mid\xi_{b,Q^+}\big].
 \end{aligned}                                                       \tag{4}
$$
读取 $Z$ 时用参考联合律。因此 $E_{\nu_a}F_a=l^2\nu P^{2a}f$ 的两次传播都保留了。$Z$ 的期望要在变化后的 $\nu_b$ 下控制，单用 (3) 的无条件均值不足够。

沿子列 $\epsilon l\to k\in[K,2K]$，$(V_b-V_a)/B\to s$。按[局部熵上盖 (4)](rate.md)，在 $Q^+$ 内的相对熵至多 $C(1+k^2)$，常数允许依赖 $e_0$ 的上盖。对任意固定 $p\ge1$，
$$
       E_{\nu_b}\log Z
         \le \frac{C(1+k^2)}{p}+\frac1p\log E_\mu Z^p+o(1) .
$$
后项按 (3) 及投影收缩趋于 $\tfrac12 q^2 k^2 s$。先送 $\epsilon$ 再送 $p$，得所需上界。因而除以 $\epsilon^2 l^2$ 后，(4) 对所有固定 $q$ 给
$$
          q(m_a-m_b)\le (1+\delta)^2(e_a-e_b)
                       +\tfrac12 q^2(s_b-s_a)+C_\delta/K^2+o(1).
$$
先令 $K\to\infty$ 再令 $\delta\downarrow0$。由 $q=\pm1$ 两值先有差的有界性，沿收敛子列对所有有理 $q$ 优化，得二幂时刻的 (1)，含 $s_b-s_a\to0$ 的情况。

## 任意整数时刻

若 $1\le i\le j\le4i$，令 $h=P^{2i} f-P^{2j} f$。直接有
$$
       \sum_y|E_\mu h\,\tau_y h|\le C,\qquad
                    |\nu h|\le C\sqrt{r(\nu)}.                     \tag{5}
$$
事实上 $h$ 是从高度 $2i+2$ 起的 $m_{0,t}$ 线性组合，系数绝对值不超过 $C i$。由[面函数 (3)](density.md)的反射配对及 $H_D$ 的六次上盖，第一式左边至多
$C i^2\sum_{s,t\ge 2i}(s+t)^{-4}\le C$。前节给出所有这些 $h$ 一致的局部逼近误差 $C/d$，且函数一致有界。故[指数矩 (1)](moment.md)可取共同常数 $H_R=C$，给 $p(\lambda h)\le C\lambda^2$。再按[平面熵率 (6)](rate.md)的同一优化得第二项。因此上述倍率内 $m_i-m_j=o(1)$，且 $V_i-V_j=O(1)$。对任意区间将端点向内改为零或二幂，$e$ 的总降幅只能减小。若没有这样的子区间，直接用 (5)。这证明 (1)。

## 极大者

由[面压强 (1)](surface.md)，$p(\theta\epsilon f/\sqrt B)/\epsilon^2\to\theta^2/2$。确实 $\theta\ne0$ 时所用时间与 $B$ 相差 $O_\theta(1+\log B)$。对达到 $o(\epsilon^2)$ 精度的律，用 $\theta\pm h$ 两次割线夹住 $m_0$，再令 $h\downarrow0$，得到
$$
                m_0\to \theta,\qquad
                e_0=\theta m_0-\theta^2/2+o(1)\to\theta^2/2 .
$$
任取 $j$，按 (1) 于 $[0,j],[j,R]$，
$$
 \begin{aligned}
   \theta(m_0-m_j)&\le e_0-e_j+\theta^2 s_j/2+o(1),\\
   \theta(m_j-m_R)&\le e_j-e_R+\theta^2(1-s_j)/2+o(1).
 \end{aligned}
$$
相加迫 $e_R\to0$，两行同时渐近取等。对任一子列令 $s_j\to s$，在 (1) 的二次不等式中取等使
$m_j\to\theta(1-s)$、$e_j\to\theta^2(1-s)/2$，端点 $s=0,1$ 也直接成立。这即 (2)。

同样，若 $j=j(\epsilon)\to\infty$ 但 $V_j=o(B)$，这些律通过 $j$ 步只损失 $o(\epsilon^2)$ 的熵。若 $V_j/B$ 有正下界且 $\theta\ne0$，所损失的熵必为 $\epsilon^2$ 阶。$j$ 不能由一个固定比率的宏观或微观判定替代。整段比较仍适用于[水平剪切](normal.md)，因此还需只对法向 $D$ 成立的约束。
