# 面积 Fisher 之后的梯度项，和实际整体伸缩试验的联合极限

## 1　精确关系

用[法向一次矩](irroundform.md)、[独立白噪声](irroundwhite.md)的候选前提。涉及整体面倍率实验时另用[真面 Fisher (1)–(8)][plane]、[面积作用 (1)–(5)](irpotential.md)及[真面压力 (1)–(5)](irplane.md)。以下为纸面候选。

写 $S_X(g)=2\int_0^\infty dt\int g(x)U_X(x,t)d^2x$，即前两稿的 $M_X$ 把 $t$ 改为二。$S_X$ 是**整面预测**按水平位置加权之和，指示函数时为真面 Fisher 稿的 $K(A)$。它与仅观测方片的分数相差一个边界项。其水平协方差及总质量为
$$
     k_X(z)=4\int_0^\infty u B_X(\sqrt{|z|^2+u^2})du,\qquad
        J_X=\int k_X(z)d^2z=4\pi\int_0^\infty r^3 B_X(r)dr .
$$
当 $J_X<\infty$ 时，$S_X(g)$ 在 $g\in L^2$ 中有强二次意义。固定短端且 $h<2$ 时是这样。对一般实际 $X$，先定义以下非负差，
$$
      \mathcal D_X(L;f)=\frac12\int k_X(x-y)
                    |f(x/L)-f(y/L)|^2\,d^2x\,d^2y,\qquad
          0\ne f\in C_c^\infty(\mathbb R^2),\quad L>0 .
$$
若 $J_X<\infty$，则
$$
     \mathcal D_X(L;f)=L^2 J_X\|f\|_2^2
                                 - E_X S_X(f(\,\cdot\,/L))^2.       \tag{1}
$$
一般情形可把 $S_X$ 的高度限于 $[\epsilon,\infty)$，$J_X$ 也作对应截断，再将 (1) 的差传极限。截断的 $k_X$ 只需将 $u$ 因子换成 $(u-2\epsilon)_+$，故这一步由单调收敛成立。

保留 $g_R(x)=R^{-1}g(x/R)$ 的记号，则
$$
 \boxed{\quad
       \mathcal D_X(L;f)
           =6\int_0^1 \sum_{i=1,2}
                      W_X((\partial_i f)_{L/\sqrt u})\,du .
        \quad}                                                       \tag{2}
$$
因此 $\mathcal D_X$ 有限恰好当 $X$ 有固定短端。此时对非固定轨道随 $L$ 严格递增，从零趋于
$$
        \frac{\pi}{2}\|\nabla f\|_2^2\int_{\mathbb R}b(\sigma_t X)\,dt .
                                                                    \tag{3}
$$
包括极限无穷。特别若两端固定且短端 $h<2$，(1) 给真实整面**平滑**伸缩积分方差的面积首项和有限次项，次项只含 Dirichlet 积分与全程累计。方片分数的硬边误差并未估计到 $o(1)$，故不能把 (1) 换成方片分数的次项。

证明先将前稿的 $\mu_X$ 限于紧质量带 $[1/N,N]$。此时 $S$、$M$ 的协方差乘子在这一带分别为
$$
      K_0(p)=24\pi\int\frac{m\,d\mu_X(m)}{(m^2+|p|^2)^{5/2}},
           \quad
      K_1(p)=10\pi\int\frac{m\,d\mu_X(m)}{(m^2+|p|^2)^{7/2}} .
$$
第二式是[法向一次矩 (5)](irroundform.md)，第一式对同一 Fourier 核乘 $4u$ 作高度积分。所需恒等式只有
$$
                  -\partial_{|p|^2} K_0(p)=6 K_1(p).
$$
用 $L^2[K_0(0)-K_0(p/L)]$ 对 $|\widehat f(p)|^2$ 积分，应用微积分基本定理即得 (2)。左边用实空间的正差，右边用正谱，均可按质量带单调取极限。若短端固定，$r\le1$ 上的二阶零使 $\mathcal D_X$ 的近处由 $C_f\int_0^2 r^5 B_X(r)dr$ 加常数控制；远处始终有限。这也可由 (2) 和[法向一次矩 (6)](irroundform.md)得到，因为 $W_X(g_R)$ 的增长不超过常数乘 $1+\log R$。若短端不固定，(2) 的被积函数处处无穷。其余断言用前稿 (1) 的极限和严格性。

## 2　同时看有量纲和无量纲两种信号

现固定非固定 $X$，两端皆固定，短端 $h<2$。写
$$
    J=4\pi\int_0^\infty r^3B_X(r)dr,\qquad
    C=\frac{2\pi}3\int_0^\infty r^4 B_X(r)dr,\qquad
    A=\frac{\pi}{12}\int_0^\infty r^5 B_X(r)dr .
$$
三者皆正有限。写 $\Gamma=\left(\begin{smallmatrix}J&C\\ C&A\end{smallmatrix}\right)$。则
$$
  \boxed{\qquad
    (S_X(f_L),M_X(f_L))_{f}\ \Longrightarrow\
          (\mathcal N_0(f),\mathcal N_1(f))_{f},\qquad
             E\mathcal N_i(f)\mathcal N_j(g)=\Gamma_{ij}\int f g,
                       \qquad JA>C^2 .
   \qquad}                                                         \tag{4}
$$
为任意有限组有界紧支窗的联合高斯极限，同时与长距磁极限独立。这里 $S_X(f_L)$ 已将伸缩积分除以 $L$。在 $f=\mathbf1_{[0,1]^2}$ 时还可将该读数换成仅看边长 $L$ 方片的真正对数倍率分数除以 $L$。因此法向一次矩的极限信号中，仍有方差 $A-C^2/J$ 的白噪声与全部面积伸缩白噪声独立。

确实对任一有限高度段 $[a,c]\subset(0,\infty)$，先将 $M$ 与 $S$ 都限在该段。换到 $L$ 长度单位，$M$ 的高度在 $[a/L,c/L]$，$S_X(f_L)$ 相当于在 $M$ 的积分中再乘 $2/(Lt)$。这份乘数由 $2/a$ 上盖。[白噪声 (5)](irroundwhite.md)的证明原样允许在每个区间上再乘有界的高度函数，只用 (3) 的协方差核绝对值上盖和 (7) 的逐格估计。由于 $H$ 有界，得任意线性组合的高斯逼近及与长距磁极限独立。对 $S$ 和 $M$，高度尾的协方差总质量均随 $a\downarrow0,c\to\infty$ 趋零，故可以一致撤去。取全高度后每个水平协方差核都非负可积，经换元，其与 $f_L,g_L$ 的配对趋向该核总质量乘 $\int fg$。交叉核是 $\int_0^\infty u^2 B_X(\sqrt{|z|^2+u^2})du$，总质量给上述 $C$。最后按[真面 Fisher (4)][plane]替换方片分数。

严格行列式用[多层迹谱](current.md)第 4 节的 $r B_X(r)=\int e^{-mr}d\rho_X(m)$ 正谱。由增长界零处无原子。直接积分给
$$
          \Gamma=2\pi\int m^{-3}
              \begin{pmatrix} 2\\ m^{-1}\end{pmatrix}
              \begin{pmatrix}2&m^{-1}\end{pmatrix}
                                                   d\rho_X(m).
$$
取等迫使支撑只有一枚质量。那样 $B_X(r)\sim c/r$ 于原点，违反[短端选择 (2)](selection.md)的 $B_X(r)\sim c' r^{-2h}$、$h>1$。从而 (4) 的独立剩余严格存在。

## 3　真方片上能同时作这两次测量

取单位方片 $D$，$f$ 有界且紧支在 $D$ 内部。实际测量一次矩时只保留方片 $LD$ 上磁资料，读
$$
      T_L(f)=E_X[M_X(f_L)\mid LD].
$$
则 $\|T_L(f)-M_X(f_L)\|_2\to0$。确实在任意固定 $[a,c]$ 内由[面作用 (2)](irpotential.md)的贴壁上盖，逐点预测差至多 $C_{a,c,f}L^{-1-\kappa}$，积分乘水平 $O(L)$ 即趋零，高度尾仍由 (4) 证明的二次上盖。由 $L^2$ 稠密及共同上盖，可同时取 $f=\mathbf1_D$。

在长距单位 $L$ 中，给这同一个方片试验施加对数倍率 $u/L$，磁幅度按固定短端补偿。所有读数仍使用基点 $X$ 的同一版本。由[真面 Fisher (8)][plane]的局部渐近正态性和[真面压力 (4)](irplane.md)的正矩，极限计算等于将 (4) 的高斯向量乘密度
$$
             \exp\{u\mathcal N_0(\mathbf1_D)-u^2J/2\}.
$$
这里只对**方片内**的联合观测作此换律。的确基点对数似然与上述线性二次式的差趋零于概率，似然的共同二次矩足以在有界连续观测上取极限。于是 $T_L(f)$ 极限均值移动 $u C\int_D f$，与面积分数正交后的
$$
              T_L(f)-\frac C J S_X(f_L)
$$
在把后者也条件到方片上后，极限均值完全不动。对 $S_X(f_L)$ 同一方片条件化误差按上述固定高度近似亦趋零。故无量纲累计并不能由面积 Fisher 的伸缩均值一个参数穷尽。没有得到排除这份额外噪声的原格恒等式。

[plane]: ../../20261213-single-source-dynamics/work/sharpshell.md
