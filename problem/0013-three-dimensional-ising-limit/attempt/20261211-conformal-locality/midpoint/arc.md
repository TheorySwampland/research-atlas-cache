# 双磁波的半圆与余弦平台

固定一枚实际切线 $X$。采用 [两横窗 (2)](../shellflux/pair.md)、[剖面 (1)–(3)](../shellflux/profile.md)、[线段配对 (1)–(3)](../shellflux/bridge.md)及 02 的[逐条二次型 (1)–(3)](../../20261211-ising-c4-02-entropy/review/internal.md)和[二阶矩 (1)](../../20261211-ising-c4-02-entropy/review/orbit.md)为候选输入。以下不需要不变测度、实际磁质量的密度或静止自旋图估计。

## 负阶波的读数

令 $I<J$ 为有正间隙的固定有界区间，$y\in I,\ z\in J$。用上述两横窗稿的记号，
$$
     \mathcal H_* = L^2(\mathbb R,dY;\mathcal K),\qquad
     D=(1-\partial_Y^2+M^2)^{1/2},\qquad 2\beta-1<s<1/2.
$$
$\zeta_\eta$ 是按 $\eta(y,z)$ 涂抹的共纵坐标双磁真空波去掉推进变量后的截面。只用其在 $\mathcal H_*^{-s}$ 的存在性。写 $\mu$ 为内部交换位置概率，在每份共同谱上令 $p$ 为将 $\mu$ 平移 $Y$ 所得的标量概率，$G_g=p(g)$。取 $0\le\theta\le1$ 光滑紧支，在 $\bar I$ 邻域为零，在 $\bar J$ 邻域为一。可取 $\theta=\sin^2\vartheta$ 使 $|\theta'|\le C\sqrt{\theta(1-\theta)}$。置
$$
     W=p(\theta),\qquad B=p(x\theta),\qquad
     Y=p(x),\qquad T=p(x^2)=Y^2+\Lambda^2 .
$$
这里 $x$ 是位置概率的测试变量，$\Lambda$ 是真实长度。则在 $\zeta$ 的分布配对中可以作如下替换，
$$
 \boxed{\quad
   B=Wz,\qquad Y=(1-W)y+Wz,\qquad
   T=(1-W)y^2+Wz^2,\qquad
   \Lambda^2=(Y-y)(z-Y).
 \quad}                                                              \tag{1}
$$
例如最后一式给出以 $[y,z]$ 为直径的上半圆。它对 $\zeta$ 的含义是作用于平滑乘子，不要求底空间的联合谱带有固定半径的原子。

精确地，对 $F\in C_c^\infty(\mathbb R^4)$ 及光滑 $\eta$，有
$$
   F(W,B,Y,T)\zeta_\eta
       =\iint F(W,Wz,(1-W)y+Wz,(1-W)y^2+Wz^2)
                              \eta(y,z)\,\zeta_{y,z}\,dy\,dz .        \tag{2}
$$
右边按 $y,z$ 的向量值分布读，$W$ 仍是乘子。使用 (2) 时可再乘 $Y$ 的光滑紧支函数。还可取一个紧支 $F$ 使左、右边皆为 $\zeta_\eta$。以下核验图域与无界二次权。

## 乘子的图估计

对一张有限的实光滑有界剖面表 $g_i$，各阶导数有界，取有界实光滑函数 $L$，记 $U=L(p(g_i))$。置
$$
      \mathcal G(U)=p\left(\left|
               \sum_i (\partial_i L)(p(g_j)) g_i'(x)\right|^2\right).
$$
则 $U$ 保持 $\mathcal H_*^1$，对 $h\in\operatorname{Dom}D^2$ 有
$$
   \|DUh\|^2=\Re\langle D^2h,U^2h\rangle+
                        \langle h,\mathcal G(U)h\rangle .             \tag{3}
$$
事实上，内部 $M^2$ 的一半双对易子给 $p(g_i'g_j')-p(g_i')p(g_j')$，用平移后的剖面即可。外变量 $-\partial_Y^2$ 补回 $p(g_i')p(g_j')$。全体乘子交换，双对易子是乘子，按乘积法则得到多项式的 (3)。用实多项式在固定紧盒作 $C^1$ 逼近便得所需光滑函数。若 $A=\|U\|_\infty>0$，给 $U$ 和 $(2A^2-U^2)^{1/2}$ 各用一次 (3) 再相加，得
$$
       \|DUh\|^2\le 2A^2\|Dh\|^2+
                             2\|\mathcal G(U)\|_\infty\|h\|^2 .       \tag{4}
$$
平方根可先在实际值域邻域作光滑延拓。由 $D$ 的谱截断，这给全 $\mathcal H_*^1$ 上的界。插值和对偶给 $\mathcal H_*^{\pm s}$ 上的有界性。

对 $F(W,B,Y,T)$，按上式计算 $\mathcal G$ 时相应的四份函数为 $\theta,x\theta,x,x^2$。为验证可用 (3)–(4)，先将后两个换成
$$
             l_R(x)=x/(1+x^2/R^2),\qquad
             m_R(x)=x^2/(1+x^2/R^2),\qquad R\ge1.
$$
有 $|l_R'|\le1,\ |m_R'|^2\le4m_R$。有界位置二阶矩逐谱点成立。四个参数的截断版本及导数中所需的 $L^2(p)$ 向量逐谱点收敛，且全式的 $\mathcal G$ 有一致上盖，因为 $\partial_T F$ 只在 $p(m_R)$ 的固定紧段上非零。故对截断之差用 (3) 得 $\operatorname{Dom}D^2$ 到 $\mathcal H_*^1$ 的逐向量收敛，再由 (4) 得 $\mathcal H_*^1$ 强收敛。也有 $\mathcal H_*^{\pm s}$ 上的强收敛，用一致有界和稠密测试即可。同理可同时包含有限个有界剖面及其光滑函数。由此得到原式的 (3)–(4)。对复值读数可分别处理实、虚两部分。

## 插值

按[有界剖面式 (1)](../shellflux/profile.md)，
$$
     G_g\zeta_\eta=(1-W)\zeta_{g(y)\eta}+W\zeta_{g(z)\eta}.
$$
对有限表及多项式乘子反复应用，因所有乘子在负阶图中仍交换。若换成光滑函数，可以在固定盒作任意有限阶的多项式逼近。为说明右端的收敛，在支撑固定的稍大矩形上展开 $y,z$ 的 Fourier 级数。每个系数为 $W$ 的光滑函数，按 (4) 只需在 $[0,1]$ 的 $C^1$ 界，再用 $\|\zeta_\eta\|_{-s}\le C_s\|\eta\|_2$。因此取足够多的 $y,z$ 阶数，整个级数按负阶范数绝对可和。在 $W,B,p(l_R),p(m_R)$ 上使用，令 $R\to\infty$，左端按上一节强收敛，右端在两窗的紧盒上所有固定阶导数收敛，得 (2)。

还可取趋于一的乘子 $\chi(T/n)$，其中 $\chi$ 在原点附近为一，光滑紧支。在谱上 $|Y|\le\sqrt T$，故它在实际取值处可写成上述紧支 $F$。截断可在相关紧值域的邻域都为一。由 $\mathcal G(\chi(T/n))\le C/n$ 及 (4)，它在负阶图中强趋于一。按 (2)，只要 $n$ 大到超过两个横窗所需的统一上盖，作用在 $\zeta_\eta$ 上的右端即恒定。因此 (1) 也可用作消去任何避开相应半圆的光滑长度截断。

## 余弦平台

令 $f$ 为支在 $I,J$ 间开缺口的实光滑紧支函数，$\eta\in C_c^\infty(I\times J)$ 实。置
$$
    L_*=\min_{Y\in\operatorname{supp} f,\,(y,z)\in\operatorname{supp}\eta}
                           \sqrt{(Y-y)(z-Y)}>0 .
$$
两测试非零。沿用[单条线段稿 (1)](../light/single.md)，写
$$
   b_X(r,w)=-\partial_w^2 P_X(r,w)=r\Lambda_{X,a}(r,rw),\qquad
   \mathcal I_X(f,\eta)=
       \int_I dy\int_J dz\,\eta(y,z)
                  \int_0^1 f(y+w(z-y)) b_X(z-y,w)\,dw .
$$
本页的 $b_X$ 只表磁线段密度。若 $H$ 是支在 $(-L_*,L_*)$ 中的实偶光滑紧支函数的 Fourier 变换，则有
$$
 \boxed{\qquad
     \langle f(Y)J_\ell H,\zeta_\eta\rangle
                           =-H(0)\,\mathcal I_X(f,\eta).
 \qquad}                                                            \tag{5}
$$
即在第一个允许长度之前，逐切线的迹质量余弦变换按分布为一份常数。这里 $J_\ell$ 的规范为[线段配对](../shellflux/bridge.md)的 $-M^{-2}\Theta_M$。

确实，取 $\chi_0\in C_c^\infty(0,\infty)$ 在上述最小值与最大值之间为一，支撑下端严格在 $H$ 所用长度支撑的半径以上。按 (1) 有 $\chi_0(\Lambda) f(Y)\zeta_\eta=f(Y)\zeta_\eta$。由 02 的[单枚切线余弦尾 (1)](../../20261211-ising-c4-02-entropy/balance/fiber.md)或[逐切线支撑及拆分](../../20261211-ising-c4-02-entropy/balance/zero.md)，有
$$
          \chi_0(\Lambda)J_\ell H=-2H(0)\chi_0(\Lambda) Z ,
$$
其中 $Z$ 是 $J_t1$ 在正长度上的局部边界值。该式可直接用 $J_t+J_\ell/2$ 的余弦支撑和 $J_t$ 的三半阶支撑，所需 $H$ 允许原像跨过零点。由 (3)–(4)，左侧乘 $f(Y)$ 后在正一阶图中。故 (5) 左边只依赖 $H(0)$。取 $H(0)=1$ 的长度窗连续缩到原点，按[线段配对 (1)–(4)](../shellflux/bridge.md)，$G_f\zeta_\eta=0$，其极限正好为 $-\mathcal I_X(f,\eta)$。这证明 (5)。不需要在原像退到点后直接对 $J_\ell1$ 求图范数。

下页将用 (2) 和 (5) 给出[二点分布邻域的定量下界](tube.md)。这些式子只对负阶波及其容许乘子断言，未将该波认作二点分布事件的底空间向量。
