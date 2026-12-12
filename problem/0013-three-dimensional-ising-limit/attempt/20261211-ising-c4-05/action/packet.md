# 同一推进中的标记热流与闭梯度投影

**ising-05，条件证明。** 采用[双色磁窗 (1)–(4)](color.md)、[图上盖 (1)–(4)](graph.md)、[推进强极限 (1)–(2)](../boost/strong.md)及其输入。沿用 $I=DA^{-1/2}$，记 $\Pi=II^*$ 为闭梯度正交投影，$P_t=e^{-tA},S_t=e^{-tK}$。本页区分在全标记空间中传递与在每次乘位置权后投至闭梯度。还给出 t16x [二阶分布 (1)–(3)](../../20261211-ising-kac-fold/mirror/boost.md)的全图版与跳跃尺度。全程固定一条实际磁切线。

记 $J_\epsilon=I B_\epsilon^*$，$\tau=\sqrt2\epsilon$，$E_\epsilon=b+\epsilon^2 a$。位置权 $f$ 的横向限制写作 $\bar f_0(y)=f(0,y)$，此处下标零表示限制，另用 $f^*$ 表复共轭。记 $G(f)=G_{\bar f_0}$。光面上交换位置概率记为 $\lambda$，即 $G(f)=\int f(0,y)\lambda(dy)$，定义在真空补空间。

## 标记空间中的有限次操作

将有限和 $\sum_i f_i\otimes\psi_i$ 赋予半内积
$$
   (f\otimes\phi,g\otimes\psi)_*
                 =\langle\phi,G(f^*g)\psi\rangle .
$$
取商完备化。可用有界 Lipschitz 位置权和去真空向量。$f\otimes\psi$ 由标记向量 $f J_\epsilon\psi$ 实现。下列有限个有界操作可按**任意固定次序**在相同 $\epsilon$ 下传极限，
$$
 \boxed{\begin{array}{ll}
      m  & f\otimes\psi\longmapsto m f\otimes\psi,\\
      \Pi& f\otimes\psi\longmapsto1\otimes G(f)\psi,\\
      q(\tau K)& f\otimes\psi\longmapsto f\otimes q(b)\psi .
 \end{array}}                                                        \tag{1}
$$
$m$ 为有界 Lipschitz 位置权，$q$ 为半轴上的有界连续函数。传极限意为对每个输入，输出同右侧相应实现的范数差趋零，故所有此类词的配对也收敛。特别对于 $t\ge0$，
$$
 \begin{aligned}
  \lim\langle f J_\epsilon\phi,S_{\tau t}g J_\epsilon\psi\rangle
                       &=\langle\phi,G(f^*g)e^{-t b}\psi\rangle,\\
  \lim\langle f J_\epsilon\phi,S_{\tau t}\Pi g J_\epsilon\psi\rangle
                       &=\langle\phi,G(f)^*G(g)e^{-t b}\psi\rangle .
 \end{aligned}                                                       \tag{2}
$$
第一式在位置支撑分离时为零，第二式中仍可能有同一光面剖面上的两个不同位置。$\Pi$ 在此极限空间是条件平均，即投到不依赖额外一枚位置的子空间。

**证明。** 半内积是[推进强极限 (1)](../boost/strong.md)对 $f^*g$ 的应用。第一行是恒等式，第二行用
$$
        \Pi f J_\epsilon\psi
                 =J_\epsilon (B_\epsilon Q_f B_\epsilon^*)\psi
$$
与同一强极限。第三行先对 $q(l)=e^{-t l}$，因
$$
         S_{\tau t}J_\epsilon=J_\epsilon e^{-t E_\epsilon},
$$
只需[短时交换 (4)](color.md)和联合谱收敛。具体有算子范数误差
$$
      \| S_{\tau t} f J_\epsilon-f J_\epsilon e^{-t E_\epsilon}\|
                         \le C_f(\tau t)^\sigma .
$$
取指数的有限线性组合再用一致逼近，先得在无穷远有极限的连续 $q$。任意有界连续 $q$ 还只需控制作用在 $fJ_\epsilon\psi$ 上的高谱尾。取在 $[0,L]$ 为一、$[2L,\infty)$ 为零的连续截断 $\chi_L$，对 $1-\chi_L$ 使用已证结论。所得上极限至多 $\|f\|_\infty\|(1-\chi_L)(b)\psi\|$，再送 $L\to\infty$ 即证。逐项操作一致有界给任意有限次迭代。此处没有对原标记空间给出随 $\epsilon$ 改变的抽象等距同构。

## 半次能量

对于 $\psi\in\operatorname{Dom}\sqrt A$，还可在给定测试上读出半次能量，
$$
 \boxed{\begin{aligned}
    \|(\tau K)^{1/2} f J_\epsilon\psi
              - f J_\epsilon b^{1/2}\psi\|&\longrightarrow0,\\
    \|\sqrt\tau\,D^* fJ_\epsilon\psi
              -B_\epsilon^* G(f)b^{1/2}\psi\|&\longrightarrow0.
 \end{aligned}}                                                      \tag{3}
$$
首式用[图上盖 (2)](graph.md)，有
$$
    \sqrt\tau\,\|[\sqrt K,f]J_\epsilon\psi\|
       \le C_f\sqrt\tau\,
         \|(1+\tau^{-1}E_\epsilon)^{(1/2-\sigma)_+}\psi\|
       \le C_f'\tau^{\min(1/2,\sigma)}
                       \|(1+A)^{1/2}\psi\|.
$$
移到右端后 $\sqrt{\tau K}\,J_\epsilon=J_\epsilon\sqrt{E_\epsilon}$，按联合谱给首式。对首式作用 $I^*$，由 $D^*=I^*\sqrt K$ 在标记型域上成立以及推进强极限给次式。由此
$$
     \lim\|(\tau K)^{1/2}(1-\Pi) fJ_\epsilon\psi\|^2
        =\langle\sqrt b\psi,
                (G(|f|^2)-G(f)^*G(f))\sqrt b\psi\rangle .
                                                                    \tag{4}
$$

## 跳跃的尺度

$v=J_\epsilon\psi$，$\psi\in\operatorname{Dom}\sqrt A$。定义两位置测度
$$
 \begin{aligned}
  dR_\epsilon(x,y)&=\tau E_\pi[|D_y v_x|^2 M(dx)M(dy)],\\
  dN_\epsilon(x,y)&=\tau E_\pi[k(x,y)|v_x-v_y|^2 M(dx)M(dy)] .
 \end{aligned}
$$
$D_yv_x$ 是 07 联合型中的记录导数。由 $\mathfrak h(v)\le C\tau^{-1}\|(1+A)^{1/2}\psi\|^2$ 和[双色窗 (1)](color.md)，每个固定紧集 $D$、$\tau\le r\le1$ 有
$$
  \boxed{\quad
     N_\epsilon\big(\{|x-y|\ge r\}\cap
                  \{x\in D\ {\rm 或}\ y\in D\}\big)
             \le C_D(\tau/r)^\sigma\|(1+A)^{1/2}\psi\|^2 .
  \quad}                                                             \tag{5}
$$
只需将跳差平方拆成两端并取 $s=\tau$。同样上盖还控制该区间 $\tau\int |v_x|^2\,d\mathcal J$。于是对任一光滑紧支 $f$，
$$
      \tau\int |f(x)-f(y)|^2 |v_x|^2\,d\mathcal J
                      \le C_f\tau^\sigma\|(1+A)^{1/2}\psi\|^2 .     \tag{6}
$$
$r\ge\tau$ 的二幂档用 (5) 的单端版本乘 $r^2$，大于一的部分合并。$r<\tau$ 时用[图上盖 (7)](graph.md)乘 $r^2$，求和费用 $O(\tau)$。

## 记录微分与实际位置对

对任意有界连续测试 $\Phi(x,y)$，
$$
 \boxed{\begin{aligned}
    \int \Phi\,d(R_\epsilon+N_\epsilon)&\longrightarrow
       \left\langle\sqrt b\psi,\left[
         \iint\Phi((0,z),(0,w))\,\lambda(dz)\lambda(dw)
                         \right]\sqrt b\psi\right\rangle,\\
       \lim_{L\to\infty}\limsup_{\epsilon\downarrow0}
                         N_\epsilon\{|x-y|>L\tau\}&=0 .
 \end{aligned}}                                                       \tag{7}
$$
第二行只给跳跃位置差除以 $\tau$ 后的紧性。对 $R_\epsilon$ 没有这样的断言。

核对传递。由[联合闭型](../../20261211-ising-c4-07-radial-comparison/shell/form.md)与有界势，(3) 和 (6) 给
$$
     \int |f(x)|^2\,d(R_\epsilon+N_\epsilon)
                  \longrightarrow
              \langle\sqrt b\psi,G(|f|^2)\sqrt b\psi\rangle .
$$
事实上 $\tau\mathfrak h(fv)$ 在记录导数项恰为第一位置加权，跳差拆成 $f_x(v_x-v_y)+(f_x-f_y)v_y$，误差按 (6) 和 Cauchy。取一亦成立，故第一边际紧。

按 [t16x 的二阶测度稿 (3)–(5)](../../20261211-ising-kac-fold/mirror/boost.md)的同一代数，在此说明依赖。$v$ 在闭梯度空间且在 $\mathscr V$，由[联合闭型 (2)](../../20261211-ising-c4-07-radial-comparison/shell/form.md)的散度平方分解及 $K I=I A$，有 $d v=0$。令
$$
                c(x,y)=D_y v_x+c_H(x,y)v_x .
$$
则 $c$ 对称，分离的光滑紧支实权 $f,h$ 满足
$$
   \tau\langle D^*fv,D^*hv\rangle
       =\tau E\iint f(x)h(y)\left[
          |c(x,y)|^2-2k(x,y)\bar v_x v_y\right] M(dx)M(dy) .
$$
确实 $d(fv)_{xy}=(f_x-f_y)c(x,y)$，移到另一边时二分之一和两个有序交叉项相消。$k$ 项由标记跳差型展开。由 (6) 或 (5) 的单端版本，$k$ 项在分离测试下趋零。按[两点核 (2)](../energy/kernel.md)的 $|c_H|^2\lesssim k$，可把 $c$ 换成 $D_yv_x$，二次误差乘 $\tau$ 后为 $O(\tau^\sigma)$。左端用 (3) 给 $G(f)G(h)$，故得分离区的极限。

最后仍须第二边际紧。在一端位于固定球 $D$、另一端在加厚一个单位的球外时，$|c_H|^2\le C_D k$ 在无穷远仍成立。按 t16x 稿 (5) 后的双端论证，或用[全平面尾](../../20261211-ising-c4-07-radial-comparison/shell/tail.md)的两次外振幅，固定端与 $H$ 留在有界组，远端到该组的两处振幅在条件三点和参考分母中同时出现，归一 $c_H$ 有确定上盖、$k$ 有确定正下盖。因 $d v=0$，(5) 的单端版本给两种次序的 $D_y v_x$ 的差在此区的平方积分乘 $\tau$ 后趋零。故在交叉区可互换 $R_\epsilon$ 的两个位置，$N_\epsilon$ 已经对称。由第一边际紧性推得第二边际紧性。再用第一边际减去分离部分确定对角线，即得 (7) 首式。取 $r=L\tau$ 于 (5) 再用第一边际紧，即得次式。

通过将输入换为 $\sqrt{E_\epsilon}\psi$，上式也给 $v=\sqrt\tau D B_\epsilon^*\psi$ 在全部 $\psi\in\operatorname{Dom}A$ 上的对应极限，右端 $\sqrt b\psi$ 换成 $b\psi$。因 $\sqrt{E_\epsilon}\psi\to\sqrt b\psi$ 在 $\operatorname{Dom}\sqrt A$ 图中，(3) 和两测度的总质量上盖允许这一步。此页尚未判明两种能量在对角线上的比例。
