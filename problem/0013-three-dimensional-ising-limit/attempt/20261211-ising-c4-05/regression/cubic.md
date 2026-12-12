# 磁梯度差的三次余项对任意正源有界

**第二批，候选条件证明。** 用[磁差型 (1)–(8)](form.md)、[二次矩阵权 (3)](shear.md)、[一阶项 (1)–(4)](drift.md)和 t16x [正源稿 (1)–(8)](../../20261211-ising-kac-fold/generator/profile.md)、[强场子列 (3)](../../20261211-ising-kac-fold/generator/virial.md)、[面谱 (2)–(3)](../../20261211-ising-kac-fold/generator/spectrum.md)。以下只在实际归一切线上使用。记 $V_{ij}=V_{(e_i e_j^\top+e_j e_i^\top)/2}$，$V=V_{11}+V_{22}$。$Q$ 是一次标记磁差型的生成元，$\partial_i\xi(f)=\xi(-\partial_i f)$。水平 Laplace 算子记为 $\Delta$。

## 对源的强度和支撑一致

对实光滑紧支面窗 $f$，定义
$$
 \begin{aligned}
   R(f)&=Q\xi(f)-\xi(-\Delta f)
                                 -\sum_{i,j} V_{ij}(\partial_i\partial_j f),\\
   S_i(f)&=T_i(f)+\tfrac12\partial_i\xi(f)
                                      +\sum_j V_{ij}(\partial_j f).
 \end{aligned}
$$
存在只依赖 $f$ 及上游统一常数的 $C_f$，使
$$
 \boxed{\qquad
       |E_h R(f)|+\sum_i |E_h S_i(f)|\le C_f
       \qquad(h\ge0\text{ 有界紧支}).
 \qquad}\tag{1}
$$
这里 $E_h$ 取 $e^{\xi(h)}$ 的归一倾斜。该式只约束这些倾斜均值，未给出随机变量的本质上确界。

确实，记 $r=y-x$，$K_h(x,y)$ 是正源稿的双法向核，等于 $2 E_h[d\omega]/(d^2x\,d^2y)$。先取 $h$ 光滑。按磁差型 (7)、一阶项 (4) 和[散度稿 (3)](divergence.md)，两点交换给
$$
 \begin{aligned}
 E_h R(f)
    &=\iint h(y)K_h(x,y)\Big[f(y)-f(x)-r\cdot\nabla f(x)
                                -\tfrac12r^\top\nabla^2 f(x)r\Big]d^2x\,d^2y,\\
 E_h S_i(f)
    &=-\tfrac12\iint h(y)K_h(x,y)r_i
              \Big[f(y)-f(x)-r\cdot\nabla f(x)\Big]d^2x\,d^2y .
 \end{aligned}\tag{2}
$$
核对第一式的一次项。由型配对，$E_h Q\xi(f)$ 等于
$\tfrac12\int(f(y)-f(x))(h(y)-h(x))K_h$。在 $|r|>\epsilon$ 上先交换再平均，等于相同截断下 $\int(f(y)-f(x))h(y)K_h$。按一阶项 (4)，$\sum_i E_h\partial_i\xi(\partial_i f)$ 对应其中的 $\int r\cdot\nabla f(x) h(y)K_h$，用同一径向截断。两式的相减消去奇性。二次项的系数为 $\tfrac12$，来自正源稿 (2)。指数测试可从磁多项式用磁指数矩、Wick 及[非负边权上盖 (4)](../stein.md)传递。

当 $d\le |r|<2d$ 且 $d\le1$，两式的权不含 $h,K_h$ 时都是 $O_f(d^3)$，$x$ 在固定紧片。由正源稿 (4)，该档代价至多 $C_f d g(d)$。当 $d>1$，在 $x$ 的固定支撑内用 $O_f(d^2)$，代价至多 $C_f g(d)$。余下只出现 $f(y)$，故 $x$ 在面积 $O_f(d^2)$ 的片内。第一式费用至多 $C_f g(d)$，第二式直接用 $|r_i|\le2d$ 得到的 $C_f d g(d)$ 不够。以下对第二式的这部分另估。

取固定圆盘 $U$ 包住 $f$ 的支撑，$d$ 远大于其直径，令 $h_0=h{\bf1}_U$。由正源单调性 $K_h\le K_{h_0}$，且 $y\in U$ 的方向同在一个窄锥内。因而
$$
       \int_U|x-y|h(y)K_h(x,y)\,d^2y
                \le C|\nabla m_{h_0}(x)|
                \le C_U g(d)^2/d
           \qquad(\operatorname{dist}(x,U)\asymp d).            \tag{3}
$$
第一步用正源稿 (2) 在 $x$ 有正余量的版本。第二步按[磁点外估 (2)](../../20261211-conformal-locality/local/point.md)，磁点一阶导数可由 $x$ 周围半径 $c d$ 的小薄壳上有界代表替代，均值零，上界 $C g(d)/d$。测试 $e^{\xi(h_0)}$ 的支撑在 $U$ 内。由[内外相对表 (2)–(4)](../../20261211-tangent-uniqueness/fk/mixing.md)，以它归一倾斜后，薄壳边际相对原律的密度改变至多 $C_U g(d)$，对倾斜强度一致。故有 (3)。乘 $x$ 的面积后费用 $C_f d g(d)^2$，因 $\alpha>1/2$ 可和。两档间的固定范围直接用正源稿 (4)。由有界紧支同界逼近、磁指数矩及二次 Cauchy，(1) 从光滑源传到所述各源。此证明未把外估 (3) 延至有号源。

## 磁投影严格有号

令 $v_X=1+(p\cdot\nabla)\log c_X/2$，$b_X=q_X/|p|^2$。对 $R,S_i$ 分别有
$$
 \begin{aligned}
      \Pi R(f)&=\xi\big(\mathcal F^{-1}[
                |p|^2(b_X+v_X-\tfrac32)\widehat f]\big),\\
      \Pi S_i(f)&=\xi\big(\mathcal F^{-1}[
                          ip_i(v_X-1)\widehat f]\big).
 \end{aligned}\tag{4}
$$
确实 $V_{ij}$ 的磁乘子为 $\delta_{ij}/2+(v_X-1)p_i p_j/|p|^2$，代入即可。对全部 $p\ne0$，
$$
       b_X+v_X-\tfrac32
          =-E_p\frac{s(1-s)(2+s)}{2(1+s)}\le-c<0,\qquad
       s=m/a,\quad a=\sqrt{m^2+|p|^2}.
 \tag{5}
$$
$E_p$ 用归一的磁质量谱 $d\rho(m)/(2a)$。按磁差型 (8)，$b_X=E_p[1/(1+s)]$，$v_X=(1+E_p s^2)/2$。只有纯零质量才能取零，已由严格滑动幂排除。$1-v_X$ 亦严格正。两处下盖可先在 $|p|=1$ 由紧性取得。连续性用面谱导数的紧环带估计、$m_X(p)$ 的位置积分及滑动幂支配，再按变换 $X_{[d]}$ 获得全部频率。

特别，对每枚非零光滑紧支实窗 $f$，$Z=R(f)$ 或 $S_i(f)$ 均满足
$$
 \boxed{\quad
    \inf_X\|(1-\Pi)Z\|_2>0,\qquad
    \sup_{h\ge0\text{ 有界紧支}} |E_h[(1-\Pi)Z]|=\infty
                           \quad\text{对每一条 }X .
 \quad}\tag{6}
$$
写 $\Pi Z=\xi(l_X)$。由 (4)–(5)，$l_X$ 连续且非零，对 $X$ 局部一致连续，且 $|l_X(x)|\le C_f(1+|x|)^{-3}$。确实磁谱及其对数导数在每个二幂档有符号估计，$m_X$ 的导数用磁差型 (8)。低频 $\tau\le1$ 的单档逆变换绝对值至多 $C_{f,N}\tau^3(1+\tau|x|)^{-N}$，高频则迅降。固定 $X$，选非负非零光滑紧源 $h$，支在 $l_X$ 的一个严格同号片。对附近切线仍有严格同号下盖。按正源稿 (1)，在 $h$ 的固定正水平集上，$m_{th}\ge c_h g(r_t)$，而在 $h=0$ 处 $m_{th}=o(g(r_t))$ 一致成立，$t r_t^2 g(r_t)=1$。所以
$$
             |E_{th}\xi(l_X)|\ge c_{h,f} g(r_t)\to\infty .
$$
此处 $l_X$ 可先截断再用一次和上确界尾及固定强度指数矩取极限。合用 (1) 得 (6) 后式。选取有限覆盖和固定足够大的 $t$，用 Wick 给 $e^{t\xi(h)}$ 一致二次上盖，Cauchy 得 (6) 首式。

## 强源发现新生成元的非线性部分

令 $W_X(f)=(1-\Pi)Q\xi(f)$。任一非零实光滑紧支窗有
$$
 \boxed{\qquad
       \inf_X\|W_X(f)\|_2>0,\qquad
       \sup_{h\ge0\text{ 有界紧支}} |E_h W_X(f)|=\infty
                                        \quad\text{对每条 }X.
 \qquad}\tag{7}
$$
给定 $X$，沿任意 $t\to\infty$ 取 t16x [面积压强 (2)–(4)](../../20261211-ising-kac-fold/generator/pressure.md)的子列。写 $a(t)=\log E e^{t\xi({\bf1}_{(0,1)^2})}$，$a(tu)/a(t)\to\varphi(u)$，$\varphi$ 为偶凸 $C^1$ 函数，在正轴严格正，$\varphi(1)=1$。以 $p_{\rm area},m_{\rm area},v_{\rm area}$ 记正源稿的三个常源函数。按该稿 (8)，
$$
             p_{\rm area}(tu)/a(t)\longrightarrow\varphi(u).
$$
误差用该式的方片边长一，$t/a(t)\to0$。沿子列在有界正半轴区间一致收敛，凸性及极限 $C^1$ 使 $t m_{\rm area}(tu)/a(t)$ 也一致趋于 $\varphi'(u)$，包括零点。因此按正源稿 (1)，对非负光滑紧源 $h$，
$$
 \begin{aligned}
 \lim \frac{t}{a(t)} E_{th}\xi(f)
        &=\int f(x)\varphi'(h(x))\,d^2x,\\
 \lim \frac{t}{a(t)} E_{th} V_{ij}(f)
        &=\delta_{ij}\int f(x)
                  \left(\varphi'(h(x))-\frac{\varphi(h(x))}{h(x)}\right)d^2x,\\
 \lim \frac{t}{a(t)} E_{th} Q\xi(f)
        &=\int (-\Delta f)(x)\frac{\varphi(h(x))}{h(x)}\,d^2x .
 \end{aligned}\tag{8}
$$
零点的商取连续延拓零。第三行由 (1) 消去前两行相同的项。第一行也适用于乘子 $q_X$ 作用在 $f$ 后得到的窗 $q_X(D)f$，按 (4) 后相同的二幂尾界及 $m_{th}$ 的统一上盖即可。

若 (7) 的第二式不成立，则对所取子列和任一这样的 $h$，
$$
       \int (-\Delta f)\frac{\varphi(h)}h
                         =\int (q_X(D)f)\,\varphi'(h).
$$
用非负光滑逼近取 $h=u{\bf1}_B$，其中 $B$ 为任意小圆盘，$u>0$。则
$$
         q_X(D)f=\frac{\varphi(u)}{u\varphi'(u)}(-\Delta f).
$$
$f$ 非零，故该系数是常数 $b$，而 $q_X(p)/|p|^2=b$ 在非空开集上成立。由面谱实解析性及[磁差型 (8)](form.md)，$b_X$ 在非零处实解析，因而处处等于 $b$。所以 $v_X=1/(2b)=:\Delta_X$，$K_X(r)=r^{-2\Delta_X}$。最后一步只用径向 $c_X$ 解一阶齐次方程和二点归一，不推断多点尺度律。由滑动幂 $1/2<\Delta_X<1$。

纯幂二点使 $r_t=t^{-1/(2-\Delta_X)}$，由面积压强 (3)，$\varphi(u)\asymp u^{2/(2-\Delta_X)}$ 对全部 $u>0$，比较常数与 $u$ 无关。另一方面 $\varphi(u)/(u\varphi'(u))=b$ 强迫 $\varphi(u)=u^{1/b}=u^{2\Delta_X}$，故 $\Delta_X(2-\Delta_X)=1$，矛盾。得 (7) 后式。

对固定 $h$，$E_h W_X(f)$ 随 $X$ 连续。第一部分按磁差型 (7) 的对称两点差及正源核的磁矩级数，用逐边上盖、分离核传递和尾部 $K_0$ 可积性即可。第二部分按 $q_X(D)f$ 的统一衰减、面磁矩传递与指数矩。由紧性取有限组固定 $h$，对每条切线至少有一组给 $|E_h W_X(f)|$ 严格正下界。再用二次 Cauchy，证 (7) 前式。

(7) 在有尺度律时也成立。因而即使 $\lambda=0$，$Q$ 仍不能按其磁投影当作普通的常数倍水平 Laplace 算子。此处未得到[常数平均谱](white.md)的排除条件。
