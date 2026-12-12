# 一次标记磁梯度差的闭型

**第二批，候选条件定理。** 用 [03 混合分部积分 (1)](../../20261211-ising-c4-03-even-channel/boundary.md)、[小片正负矩 (1)–(3)](../../20261211-ising-c4-03-even-channel/mass.md)、[两标互奇异](../../20261211-ising-c4-03-even-channel/variance.md)、t16x [两梯度闭包 (1)–(5)](../../20261211-ising-kac-fold/generator/closure.md)、[远参考的单位](../../20261211-ising-kac-fold/generator/far.md#单位变换及比较)、[两个散度 (1)–(9)](divergence.md)、[一阶配对 (1)](drift.md)。末两篇只在生成元读数中用。以下 $X$ 固定，$\pi$ 为真面磁迹 $\xi$ 的律，$A$ 为物理时间生成元。这里另构造一枚只对磁窗求导的闭型，两个型的核都只有常数。

## 定义与结论

令 $\mathcal C$ 为光滑紧支实面窗读数的有界光滑柱函数，各阶导数有界。$\nabla_x F$ 先按磁窗坐标求导再乘各窗在 $x$ 处的值，按乘积律延拓。取
$$
 \begin{aligned}
    d\omega(x,y)&=k(x,y)M_1(dx)M_1(dy),\quad x\ne y,\\
    \mathcal D F(x,y)&=\nabla_x F-\nabla_y F,\qquad
    \mathfrak a(F,G)=E\iint\overline{\mathcal D F}\,\mathcal D G\,d\omega .
 \end{aligned}
$$
$d\omega$ 是同一张面上的随机对称正测度，对参考窗的选择不变，均值为 $\tfrac12 K_0(|x-y|)d^2x\,d^2y$。因此该二次型在 $\mathcal C$ 有限。它在 $\mathcal H=L^2(\pi)$ 中稠密、可闭，闭包为保一的 Markov 型，生成元记为非负的 $Q$。有
$$
 \boxed{\quad
        \ker Q=\mathbb R\,1,\qquad
        \operatorname{Dom}Q^{1/2}\cap\operatorname{Dom}A^{1/2}
                          =\mathbb R\,1 .
 \quad}\tag{1}
$$
本页的 $\operatorname{Dom}Q^{1/2}$ 取指定测试类的型闭包。对于光滑紧支实窗 $f$，令 $f_{,i}=\partial_{x_i}f$，则 $\xi(f)\in\operatorname{Dom}Q$ 且
$$
 \boxed{\begin{aligned}
      Q\xi(f)&=-2\delta L f-2\sum_i T_i(f_{,i}),\\
      \Pi Q\xi(f)&=\xi\big(\mathcal F^{-1}(q_X\widehat f)\big),\qquad
               q_X(p)=\frac{2m_X(p)}{c_X(p)}\asymp |p|^2 .
 \end{aligned}}\tag{2}
$$
$L$ 为[二阶差稿](taylor.md)的联合向量，$\delta=D^*$ 为**物理**散度，$T_i=(1-\Pi)\delta B_i$，$m_X$ 为[散度稿 (2)](divergence.md)的非负乘子，$\Pi$ 投到面磁线性窗。$q_X$ 只给磁投影，下文没有假定 $Q$ 保持这个子空间。

## 从差恢复本地磁梯度

取中心在原点的面片 $B_R$，为半宽 $R$ 的开正方形，把 $H$ 改到相同尺度的 $H^R=A_R^0$，对应的一次标记写作 $\nu_R$。对任意固定 $b\in\mathbb R$，
$$
   E\left(\frac{\nu_R(B_R)}{R g(R)}\right)^b\le C_b,\quad
       c\nu_R\le\nu_{2R}\le C\nu_R\quad\text{于 } B_{2R},\qquad
        k^R(x,y)\ge c\quad(x,y\in B_{2R},\ x\ne y).
 \tag{3}
$$
前者由远参考稿中一次标记的尺度换元和 03 小片正负矩。改用固定参考在相应紧片上由清洁 Harnack 双向比较，亦给第二项。最后一项由[两点核 (4)](../energy/kernel.md)，先到单位尺度，分离处有确定下盖，靠近对角时 $k^1$ 可比于共同外段振幅的负二次方，外段振幅有确定上界。三项在任一面片中心下常数相同。

设 $\phi(x)=\nabla_x F$，$F\in\mathcal C$，并记
$$
       J(\xi)=\left(\iint|\phi(x)-\phi(y)|^2d\omega\right)^{1/2},
     \qquad a_R=\frac{\int_{B_R}\phi\,d\nu_R}{\nu_R(B_R)}.
$$
按 (3)，对每张有上述质量的面，
$$
 \begin{aligned}
 \int_{B_R}|\phi-a_R|^2 d\nu_R
            &\le C J^2/\nu_R(B_R),\\
 |a_R-a_{2R}|&\le
       C J\big(\nu_R(B_R)\nu_{2R}(B_{2R})\big)^{-1/2}.
 \end{aligned}                                                     \tag{4}
$$
首式展开双份积分即可，次式用两份归一质量和 Cauchy。$a_R$ 随 $R\to\infty$ 在每个有限次均值中趋零。确实 $\phi$ 有界且紧支，固定支撑 $U$ 在 $R$ 单位下的面积为 $O_U(R^{-2})$。$\nu_R(U)/(R g(R))$ 的一次矩至多 $C_U R^{-2}$，由该单位下的确定均值密度上界。分母 $\nu_R(B_R)/(R g(R))$ 一致有负矩，故 $a_R\to0$ 依概率，再用有界性。

固定 $1\le b<2$。在 $R,2R,\ldots$ 用 (4)，对 $J$ 只取二次均值，其余用 (3) 和 Hölder。因
$$
                 \sum_{j\ge0}\frac1{2^j R g(2^j R)}
                             \le \frac C{R g(R)}
$$
由 $\beta<1$，得
$$
 \boxed{\quad
  \|a_R\|_{L^b(\pi)}\le C_b\frac{\mathfrak a(F,F)^{1/2}}{R g(R)},
 \qquad
  \left\|\left(\int_{B_R}|\nabla_x F|^2 d\nu_R\right)^{1/2}\right\|_{L^b(\pi)}
      \le C_b\frac{\mathfrak a(F,F)^{1/2}}{\sqrt{R g(R)}} .
 \quad}\tag{5}
$$
次式对 $a_R\sqrt{\nu_R(B_R)}$ 先用稍大的 $b'<2$ 再用 (3)。特别，在任一固定紧片和固定参考下，$\nabla F$ 的 $L^1(\pi M_1)$ 范数受型半范数控制。这里没有声称 $b=2$ 的端点。

## 可闭性与型域相交

若 $F_j$ 在型半范数下 Cauchy，(5) 给固定紧片上 $\nabla F_j$ 在 $L^1(\pi M_1)$ 的极限 $\phi$，还保留 (5) 的局部估计。$\mathcal D F_j$ 在 $L^2(\pi\omega)$ 的极限必为 $\phi(x)-\phi(y)$。确实局部一次收敛可抽逐点子列，给定 $\pi$ 几乎每张面在 $M_1$ 几乎处处收敛，故在该面的 $kM_1M_1$ 下也两端同时收敛。

为核对表示，若 $F_j\to U$ 于 $\mathcal H$，对任一光滑紧支位置权 $a$、固定正高度紧支有界读数 $G$、及支撑与 $a$ 互隔的有界真面读数 $J$，由 03 混合分部积分有
$$
          E[J U L_a u_G]=E\int J a(y)b_G(y)\phi(y)\,M_1(dy).
 \tag{6}
$$
先对 $F_j$ 用该式，左侧 $L_a u_G\in L^2$，右侧 $b_G$ 局部有界，故可传递。原分部积分若只对多项式给出，先对磁指数用磁指数矩、局部质量矩和 Cauchy，再用 Fourier 反演及光滑截断传到 $\mathcal C$。同一 $\phi$ 满足对全部上述测试的等式。

取 $U=0,G=H$，则 $b_G=1$。式 (6) 迫使 $\phi=0$ 于 $\pi M_1$。这里只需一次可积版的[分离测试稠密性 (4)](../../20261211-ising-kac-fold/generator/closure.md#分离测试稠密)。具体地，该稿对有界 Lipschitz 面柱函数乘固定光滑位置权，以有界重数分割和切去每片附近测试得到**一致有界**的有限分离和，且在 $\pi(M_1+M_2)$ 的紧片限制下二次收敛。取逐点子列即可对一次可积密度传递。再用有限维柱测试决定有限有号测度，逐片穷尽。故 $\mathcal D F_j\to0$，常列也给良定义性。这就证明可闭。$\mathcal C$ 稠密，平滑压缩的链式法则使型不增，对截断先光滑逼近再用闭型下半连续即可。常数一在域内且型为零，故给保一的闭 Markov 型。

若 $U\in\operatorname{Dom}Q^{1/2}$ 且型为零，则 (5) 给 $\phi=0$。取 (6) 的 $J=1$，让 $a$ 以大圆截断趋一。按[两梯度闭包稿末节](../../20261211-ising-kac-fold/generator/closure.md#联合闭包)所引的法向尾及算子核，$L_a u_G\to A u_G$ 于二次范数，$u_G$ 构成 $A$ 的算子核。故 $U\in\ker A=\mathbb R\,1$。

若另有 $U\in\operatorname{Dom}A^{1/2}$，再在 (6) 左边用物理预测作型逼近。对 $G=H$，按同一混合分部积分，右侧改为 $E\int J a(y)(D U)(y)M_2(dy)$。局部两份密度都一次可积，故由分离测试在 $\pi M_1+\pi M_2$ 上确定同一有号测度。两种标记互奇异，迫使 $\phi=D U=0$，得到 (1)。这一结论未使用 $Q$ 的生成元公式。

## 生成元的线性测试

$\xi(f)$ 以光滑有界截断在型范数逼近，使用 $\iint|f(x)-f(y)|^2d\omega$ 的一次可积性和标量链式法则。对 $F\in\mathcal C$ 先取实数，按[散度稿 (3)](divergence.md)和[一阶配对 (1)](drift.md)，
$$
 \begin{aligned}
  -\tfrac12\mathfrak a(\xi(f),F)
     &=\tfrac12 E\iint(f(x)-f(y))(\nabla_y F-\nabla_x F)\,d\omega\\
     &= E[F\,\delta L f]+\sum_i E[F\,T_i(f_{,i})].
 \end{aligned}                                                     \tag{7}
$$
具体地用 $h=y-x$，在 $\delta L f$ 中按两端交换平均，$h\cdot\nabla f(y)$ 产生
$$
       \tfrac12 E\iint h\cdot
        \big(\nabla f(y)\nabla_y F-\nabla f(x)\nabla_x F\big)d\omega .
$$
这正好由 $T_i(f_{,i})$ 消去。每个已配对的项都是绝对积分。用指数、Fourier 反演和截断的扩展同 (6)，此处还用两端均值的重权上盖。右边为二次向量的配对，所以按型核即得 (2)。再取投影并按[散度稿 (1)–(2)](divergence.md)得
$$
            \|Q\xi(f)\|_2^2
                   \asymp\int |p|^4 c_X(p)|\widehat f(p)|^2
                                          \frac{d^2p}{(2\pi)^2}.
$$
光滑紧支逼近及闭性把 (2) 延至实 Schwartz 窗。

## 伸缩读数

由 $h_i K_0=-\partial_i K_X$ 的 Fourier 分部或磁质量谱，$\partial_{p_i}m_X(p)=p_i c_X(p)/2$，所以
$$
       q_X(p)=\frac1{c_X(p)}\int_0^{|p|} s\,c_X(s)\,ds,\qquad
       b_X(p)=\frac{q_X(p)}{|p|^2},\qquad
       (p\cdot\nabla)b_X=1-2v_X b_X,\quad
       v_X=1+\tfrac12 (p\cdot\nabla)\log c_X .
 \tag{8}
$$
径向密度 $c_X(s)$ 以模为自变量。$m_X(0)=0$，原点积分由滑动幂控制。由[磁质量谱](../../20261211-ising-kac-fold/generator/loss.md#磁质量变量中的计算)，
$$
         b_X(p)=
      \frac{\int \frac{a}{a+m}\frac{d\rho(m)}{2a}}
           {\int\frac{d\rho(m)}{2a}},\qquad a=\sqrt{|p|^2+m^2}.
$$
故 $1/2<b_X<1$，纯零质量由严格滑动幂排除。有尺度律时 $b_X=1/(2\Delta_X)$。$b_X$ 为常数也只直接迫使二点有尺度律，不能据此在无额外输入下确认整场律。

由 (1)，任何非常数正时间预测用面磁柱函数在二次空间逼近时，$\mathfrak a$ 能量必趋于无穷，否则型图上有有界子列，弱闭性将迫使它进入共同型域。现阶段未由这个分离性得到[平均谱稿 (1)](white.md)中的矛盾。
