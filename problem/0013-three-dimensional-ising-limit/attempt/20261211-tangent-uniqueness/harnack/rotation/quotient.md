# 二次位置速率的梯度商

沿用[椭圆变速 (1)–(4)](elliptic.md)、[联合入域](domain.md)、[通量 (1)、(5)](flux.md)及各自候选输入。问题来自 c4-07 [单重 (1)–(5)](../../../20261211-ising-c4-07-radial-comparison/review-heat/simple.md)与[核验末节](../../../20261211-ising-c4-07-radial-comparison/review-heat/README.md)。本页在真面上的**有界**速度中保留纯记录导数的上盖，随后让上截断随切线改变。无需预设无界速度下整份标记闭型的型核。

## 纯记录和位置跳项

设 $H$ 是固定正磁参考窗，$h=u_H$，$D h=1$，$\mu=\pi(d\xi)M(dy)$，$M=M^H$。取
$$
        \rho(y)=1+|y|^2,\qquad f(y)=1+\min(N,|y|)^2,
                  \qquad 1\le N<\infty .
$$
记 $B_f=D^* f D$，$K_f$ 为[椭圆变速](elliptic.md)中作用于 $\mathscr H_f=L^2(f\mu)$ 的保正标记生成元，$\mathfrak h_f$ 为其型，$\mathscr V$ 为与不变速时相同的型域。下文 $\|\cdot\|_f$ 指 $\mathscr H_f$ 范数。记
$$
  \mathcal G_f(v)=E\iint f_y f_z
              \left[|D_z v_y|^2+k(y,z)|v_y-v_z|^2\right]M_y M_z .
$$
所有双积分均用同一面记录。本页标记向量均取实值。对每个固定 $f$，$\mathcal G_f$ 与不变速时的无势部分等价，等价常数不要求一致。对 $v\in\mathscr V$ 有界，
$$
     \boxed{\quad
       \mathfrak h_f(v)=\mathcal G_f(v)+\mathfrak h_f(1,v^2),
               \qquad
       \mathfrak h_f(1)=\|B_f h\|_2^2\le C .
         \quad}                                                        \tag{1}
$$
最后常数**一致于 $N$ 和实际切线**。由[通量远环 (4)](flux.md)对 $f$ 作二幂分割，大半径 $R$ 环上的算子代价 $O(R^{-1/2})$，截断边也有相同的尺度 Lipschitz 界。固定紧区用同稿输入的局部通量上盖。这里并未假定 $B_f h$ 还属于物理型域。

为证首式，将[椭圆标记型 (1)](elliptic.md)用原无权联合型的分解展开，
$$
   \mathfrak h_f(v)=\mathfrak h(f v)
        +\tfrac12 E\iint [f_y f_z |d v|^2-|d(f v)|^2] M_y M_z,
     \qquad
   \mathfrak h_f(1,v^2)=\mathfrak h(f,f v^2)
             -\tfrac12 E\iint d f\,d(f v^2) M_y M_z .
$$
相减，记录导数部分与反对称两项按[有号局部型 (3)](boost.md)同一代数合并，位置跳差用
$$
 (f_y v_y-f_z v_z)^2-(f_y-f_z)(f_y v_y^2-f_z v_z^2)
                         = f_y f_z(v_y-v_z)^2.
$$
得到 (1)。只需把离对角代数合并，再对可积的原型和最终两项去截断。$v^2$ 的乘法与型域中的 Lipschitz 演算按椭圆变速稿。极化给对应双线性式。

对 $|v|\le1$ 还有
$$
               \mathfrak h_f(v)\le C(1+\mathcal G_f(v)).             \tag{2}
$$
确实令 $X_j=\mathfrak h_f(v^{2^j})^{1/2}$。由 (1) 及无势部分的链式、差分上盖，
$$
                   X_j^2\le 4^j\mathcal G_f(v)+C X_{j+1}.
$$
对固定 $f,v$ 有 $X_j\le C_{f,v} 2^j$，由不变速型范数等价和无势部分的同一估计即可。故将 $X_j$ 除以 $1+2^j\sqrt{\mathcal G_f(v)}$，所得若有一项过大，往后下盖按平方增长，矛盾。这就给一致的 (2)。

## 对数截断

考虑任意一列实际切线，各取上述有界截速 $f_n$，$N_n$ 可增至无穷。略去下标 $n$。设 $G\in\operatorname{Dom} K_f$，$G\ge0$，
$$
         \|G\|_f\le C,\qquad \|(K_f-\lambda) G\|_f=\eta\to0,
                          \qquad 0\le\lambda\le C .
$$
对 $0<\delta<1/2$，
$$
     \boxed{\quad
       \mathcal G_f(\log(G+\delta))\le C(1+\eta/\delta) .
            \quad}                                                    \tag{3}
$$
用正函数 $G+\delta$ 和倒数在 (1) 的双线性式配对。对数的记录部分给精确负的导数平方；跳部分用 $s/s'+s'/s-2\ge |\log(s/s')|^2$。得到
$$
  \mathcal G_f(\log(G+\delta))
     \le \mathfrak h_f(1)-\mathfrak h_f(G+\delta,(G+\delta)^{-1}) .
$$
一般 $G$ 先在高度 $m$ 截顶，倒数和对数在固定 $\delta$ 下为 Lipschitz，截顶在型范数收敛，乘积恒为一。故无需使用未有界的势密度。右侧中 $G$ 配对的主项 $\lambda\int G/(G+\delta) f d\mu$ 非负，余项至多 $C\eta/\delta$，因 $\|1\|_f^2\le E M(\rho)\le C$。对于剩余的 $\mathfrak h_f(1,\delta/(G+\delta))$，由 (1)、(2) 及 $\delta/(G+\delta)$ 作为 $\log(G+\delta)$ 的一阶 Lipschitz 函数，其绝对值至多
$$
                    C\big(1+\sqrt{\mathcal G_f(\log(G+\delta))}\big).
$$
吸收得 (3)。

令
$$
             l_\delta(s)=\min\left(1,
                   \frac{\log(1+s/\delta)}{\log(1/\delta)}\right),
                       \qquad s\ge0.
$$
于是对固定 $\delta$ 先沿序列取上极限，再令 $\delta\downarrow0$，
$$
           \lim_{\delta\downarrow0}\limsup_n
                     \mathcal G_{f_n}(l_\delta(G_n))=0 .             \tag{4}
$$
这同时包括位置跳项和对每一标记位置的记录导数。

## 两枚近本征梯度的比

再设 $V\in\operatorname{Dom}K_f$，$|V|\le G$，$\|(K_f-\lambda)V\|_f\le\eta$。记 $r=V/G$，在 $G=0$ 处取零。则
$$
  E\iint f_y f_z\left[
       \mathbf1_{\{G_y>0\}}|D_z V_y-r_y D_z G_y|^2
            +k(y,z)G_y G_z|r_y-r_z|^2\right]M_y M_z
                            \le C\eta .                              \tag{5}
$$
事实上取 $\mathfrak h_f(V)-\mathfrak h_f(G,V^2/G)$。两项用 (1) 极化，势完全抵消。记录部分为商法则的平方，跳部分用
$$
        (V_y-V_z)^2-(G_y-G_z)(V_y^2/G_y-V_z^2/G_z)
                                      = G_y G_z(r_y-r_z)^2 .
$$
零点约定 $V^2/G=0$。右侧上盖由两份本征余项、$|V^2/G|\le G$ 和精确的 $\lambda$ 消去。

说明型演算。$V^2/G$ 在 $0\le |V|\le G$ 上是一阶 Lipschitz、一次齐次。先将 $(G,V)$ 同时乘 $\min(1,m/G)$，再把商的分母加 $\epsilon$。对固定 $m$ 令 $\epsilon$ 趋零时，(1) 极化中的势乘积从 $GV^2/(G+\epsilon)$ 趋于 $V^2$，在型范数成立，因值域有界、导数一致有界且在锥顶两份原始导数都为零。跳项由 Lipschitz 差上盖传递。送 $m\to\infty$，上述截顶向量、商均在型范数收敛，仍用统一 Lipschitz 上盖和导数的支配收敛。于是左边可按 Fatou 传递，未断言裸商 $r$ 入域。

最后 $l_\delta(G)r$ 在该锥上是 Lipschitz 函数，常数可依赖 $\delta$。因为 $l_\delta(s)\le C_\delta s$，记录导数中打到比值的项由 (5) 支付，跳差则用
$$
          |l_\delta(G_y)r_y-l_\delta(G_z)r_z|
             \le |l_\delta(G_y)-l_\delta(G_z)|
                +\min(l_\delta(G_y),l_\delta(G_z)) |r_y-r_z|.
$$
故有
$$
          \lim_{\delta\downarrow0}\limsup_n
                    \mathcal G_{f_n}(l_\delta(G_n)r_n)=0 .           \tag{6}
$$
沿序列可选同一 $\delta_n\downarrow0$ 使 (4)、(6) 同时成立。[记录平均](record.md)将这两个纯型上盖转为联合测度上的常数逼近。
