# 同一条删量路径的剩余角损失，及一棵树上的平方和

ising-max-04（t180），Lacia。候选。用 09 [宿主内对数损失 (1)](../../20261211-ising-c4-09/projection/terminal.md)、[截顶删量 (2)–(3)](../../20261211-ising-c4-09/projection/capped.md)（729e0733）、[平均 (3)](../../20261211-ising-c4-09/projection/average.md)（fa576d9b），本端[局部权 (2)–(3)](harnack.md)（6fa2cc58）及[局部增量 (1)](load.md)（f2c24132）。只在单场上工作。下面在去量参数 $t$ 上使用 $t$ 到一的**剩余部分**，与从零累计到 $t$ 的版本分开。

## 设定

题定实际磁切线任一正单位，有界紧支体窗 $0\le u\le f$，$F(f)\le1$，$F(u)<1$。记
$$
     a=f-u,\qquad v_t=f-t a,\qquad h_t(y)=D_y J(v_t)
                                    \quad(0<t\le1).
$$
非零去量时 $F(v_t)<1$，可由凸性。$a=0$ 时下列去量读数全为零。任一立方 $P$ 边长 $s=s_P$，记
$$
 \begin{aligned}
    \theta_P(t)&=\arctan(g_s J(v_t|_P)),\quad
        \tau_P(t)=\min(1,g_s J(v_t|_P))\asymp\theta_P(t),\\
    d_P(t)&=\theta_P(t)-\theta_P(1),\quad
        U_P(t)=\tau_P(t)d_P(t),\\
    \ell_P(t)&=g_s\sup_{y\in P}h_t(y)^{-1},\qquad
    m_P(t)=\int_P h_t\,da,\\
    e_P(t)&=\int_t^1\ell_P(b)m_P(b)\,db,\qquad
    W_P=\frac{e_P(0)}{\ell_P(1)},\quad
    \lambda_P=\tau_P(0)\ell_P(1).
 \end{aligned}
$$
$W_P$ 是与此树无关的一枚盒量，与预算稿的函数 $W$ 不同。$f$ 恰根时不单独读取 $\ell_P(0)$ 或 $m_P(0)$。$g_s$ 用边长或半宽只差固定倍。$t=0$ 的 $\theta$ 取连续延拓。

在任意一张二进网上，每个顶胞 $Q$ 有
$$
                \boxed{\qquad
                     \sum_{P\subseteq Q}\lambda_P W_P^2
                                     \lesssim W_Q .
                  \qquad}                                         \tag{1}
$$
这里 $Q$ 没有放大。无需 $W_P$ 来自某份可加测度。

## 每一盒及其邻域

对 $0\le t\le1$，
$$
  \boxed{\quad
      d_P(t)\lesssim e_P(t)\lesssim d_{4P}(t),\qquad
             0\le e_P(t)\lesssim 1 .
       \quad}                                                       \tag{2}
$$
由平均 (3) 或局部增量 (1)，$y\in P$ 时
$$
          \ell_P(t) h_t(y)\asymp g_s L_s(y;v_t)
                                      \quad(0<t\le1).
$$
在 $P$ 上的归一导数由右侧上盖，而扩大到 $4P$ 后由右侧下盖，按包含单调权及同倍夹层。沿 $a$ 积分得 (2)，只在最后让起点趋零。若 $P\subseteq P'$ 且边长在固定倍内，则 $e_P(t)\lesssim e_{P'}(t)$、$\ell_P(t)\asymp\ell_{P'}(t)$、$W_P\lesssim W_{P'}$、$\lambda_P\lesssim\lambda_{P'}$。$\ell$ 的比较按前一式在 $P$ 中选同一点、换同倍 $L_s$；$e$ 用 $m$ 及 $\ell$ 的比较。$d_P(t)\lesssim d_{P'}(t)$ 则沿减量用包含单调权。以上不要求放大盒的去量由小盒支付。

## 从底到顶的衰减

对 $P\subseteq Q$，$0<t\le1$，有
$$
 \boxed{\qquad
      \frac{\ell_P(t)}{\ell_P(1)}
          \lesssim\frac{\ell_Q(t)}{\ell_Q(1)}
                  \exp\!\left(-c\sum_{P\subseteq B\subseteq Q}
                                   U_{4B}(t)\right).
       \qquad}                                                      \tag{3}
$$
和只取本网祖先链。取 $y\in P$ 使 $L_{s_P}(y;v_t)\lesssim1$，由平均稿的体积矩。同时 $L_{s_P}(y;u)\gtrsim1$。写出 $P,Q$ 两处 $\ell h$ 的式子，左边除以右边指数前的比值，至多为
$$
                    C\, L_{s_Q}(y;u)/L_{s_Q}(y;v_t).
$$
用 09 宿主内对数损失 (1) 在从 $v_t$ 退至 $u$ 的区间、以 $y$ 为心、上端半宽 $8s_Q$。各 $4B$ 都包含在半宽 $8s_B$ 的对应盒中，故 $U_{4B}(t)$ 由相应一项的常数倍支付。顶端改到八倍只在左侧对数中多出有界量。这证明 (3)，并解释了为何使用**剩余**角损失。$P$ 的选择点只用来读比值，不需要它带 $da$ 质量。

## 平方和的系数

因 $e=e_P(t)$ 非增，$-e'_P(t)=\ell_P(t)m_P(t)$，且 $\tau_P(0)\lesssim\tau_P(1)+e_P(0)$，有
$$
 \begin{aligned}
     \lambda_P W_P^2
       &=\frac{\tau_P(0)e_P(0)^2}{\ell_P(1)}\\
       &\lesssim\int_0^1
          [\tau_P(1)e_P(t)+e_P(t)^2]\,
                     \frac{\ell_P(t)}{\ell_P(1)}m_P(t)\,dt\\
       &\lesssim\int_0^1 U_{4P}(t)
                     \frac{\ell_P(t)}{\ell_P(1)}m_P(t)\,dt .
 \end{aligned}                                                      \tag{4}
$$
第一次不等式分别由平方和立方的原函数，第二次由 (2) 及 $\tau_{4P}(t)\gtrsim\tau_P(1)+d_{4P}(t)$。特别若 $P$ 内外去量在完全不同的 $t$ 档出现，不能把 $U_{4P}(t)$ 直接换为 $U_{4P}(0)$ 后仍沿用下面的求和。

代入 (3)，对所有 $P\subseteq Q$ 相加。在每个固定 $t>0$ 可先对 $h_t\,da$ 中的点求和，一点只在一条链上。任意非负数列 $u_i$ 满足
$$
                 \sum_i u_i\exp(-c\textstyle\sum_{j\le i}u_j)
                                      \le 1/c ,
$$
用指数函数的积分。故总和至多
$C\int_0^1[\ell_Q(t)/\ell_Q(1)] m_Q(t)\,dt=C W_Q$。这证明 (1)，含无穷多层时用正项递增极限。
