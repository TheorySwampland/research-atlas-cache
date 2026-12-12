# 把定标速度分成空间稀释和实源响应

ising-04，Lacia。用[瞬时速度 (1)–(3)](velocity.md)和[撤场稿](remove.md)的候选链。这里的正性比较另用 [09 的模序 (2)](../../20261211-ising-c4-09/coefficient/minimum.md)或 [t16v 的实场矩阵序](../../20261211-tangent-uniqueness/scale/spectrum.md#非均匀场的矩阵正性)。$Z$ 是当前的零源定标场，正恒源 $z$ 下均值为一，$\chi=F_Z''(z)>0$。写 $C=C_{Z,z}$，$m_f=m_{z+f}$。$f$ 实光滑紧支，$\|f\|_\infty<z$。

## 两个可以独立读取的量

令
$$
 \begin{aligned}
     A(f)&=\int f(m_f-1)
               +\frac1\chi\int (1+C*f-m_f),\\
     D(f)&=\int(m_f-1)(3f+x\cdot\nabla f).
 \end{aligned}                                                      \tag{1}
$$
两项中的无窗积分均在全空间。取 $c=-\delta$，其中 $\delta$ 为[定标稿的磁化速度](velocity.md#沿空间伸缩重新定标)。则 $c>0$，且
$$
                \boxed{\qquad T_X(f)=c\,A(f)-D(f).\qquad}           \tag{2}
$$
确实由均值微分 $\delta=u\chi$。将 $u=-c/\chi$ 代入[速度 (2)](velocity.md)，用 $\int C=\chi$ 和 $\int (3f+x\cdot\nabla f)=0$ 即得。

$A$ 中两项各自非负。第一项由沿 $f$ 的凸性给出。第二项的被积函数几乎处处非负，因为每个非负测试的均值是整个正源锥上的凹函数。有限图上这正是沿任一非负方向的协方差矩阵微分非正，允许另两槽共同取实有号窗。先在保持正性的盒内背景上使用，再扩大盒与宿主，均值和在 $z$ 点的线性响应由[正源极限 (1)](../band/periodic.md)及极端边界比较传递。所有非零 $f$ 下第一项严格正，因为沿射线零处的二阶项为 $\langle f,C f\rangle>0$，用[径向谱 (1)](radial.md)。$D$ 是固定恒源时，只把 $f$ 按总质量不变放大后的压差的负导数。

## 任一有号窗在小振幅上的严格正性

对固定 $f\ne0$，写 $V(f)=\langle f,C f\rangle$，
$$
          P(f)=-\frac{1}{2\chi}
                \left.\partial_h\operatorname{Var}_{\mu_{Z,h}}
                                     Z(f)\right|_{h=z}\ge0 .
$$
则
$$
 \boxed{\begin{aligned}
     \lim_{\lambda\to0} A(\lambda f)/\lambda^2
        &=V(f)+P(f),\\
     \lim_{\lambda\to0} D(\lambda f)/\lambda^2
        &=\frac12\int_{\mathbb R^3}
               (3\widehat C(q)+q\cdot\nabla\widehat C(q))
                                     |\widehat f(q)|^2dq_*,\\
     \tfrac12 V(f)&\le
       \lim_{\lambda\to0}D(\lambda f)/\lambda^2
                                     \le\tfrac32 V(f).
 \end{aligned}}                                                     \tag{3}
$$
第一行由[恒源微分](velocity.md#常源的导数)对局部对数矩母函数施用，低阶项精确相消。第二行以 $-1/2$ 乘 $\langle f_r,C f_r\rangle$ 的对数半径导数，$f_r(x)=r^{-3} f(x/r)$。第三行还需 Fourier 侧的斜率。

为此用[恒场谱证明](../band/periodic.md#截断谱的径向上盖)的横向平均
$b(t)=\int_{\mathbb R^2}C(y,t)\,dy$。它在 $t\ge0$ 连续，由 $2\beta<2$、可积尾及[径向代表](radial.md)；反射正性使 $b(t+s)$ 半正定。按径向稿的右移构造有 $b(t)=\int e^{-\mu t}d\sigma(\mu)$，$\int\mu^{-1}d\sigma<\infty$，故
$$
       \widehat C(q)=\int\frac{2\mu}{\mu^2+|q|^2}\,d\sigma(\mu),
                 \qquad 0\le -q\cdot\nabla\widehat C\le2\widehat C .
$$
这个一维推导中测度取自**横向平均**，与径向稿中对 $C(r)$ 本身的 Laplace 测度不同。它证明 (3) 的两端，并允许直接对光滑快速衰减测试微分。

## 同一瞬时的两侧比值

定标的 Gaussian 窗为 $\rho$。其方差导数为零，故
$$
    c=
     \frac{\int(3\widehat C+q\cdot\nabla\widehat C)
                                   |\widehat\rho|^2dq_*}
                         {2(1+P(\rho))} .
                                                                    \tag{4}
$$
这直接微分方差定标，不对 Gaussian 窗要求紧支。$0<c<3/2$，对归一切线紧集有共同正下盖，由[速度稿](velocity.md)的连续性及 (3)。若 $X$ 没有尺度律，则存在固定非零实光滑紧支窗 $f,g$，使所有充分小的 $\lambda>0$ 上
$$
    \boxed{\qquad
       0<\frac{D(\lambda f)}{A(\lambda f)}<c
                 <\frac{D(\lambda g)}{A(\lambda g)} .
          \qquad}                                                  \tag{5}
$$
这由[同向判别 (1)](direction.md)、[撤场](remove.md)和 (2)–(3) 合并。式 (5) 取**完整非线性**比值。若二次项的速度为零，更高阶仍可能使两份比值严格分开。下界只在固定窗的小振幅上使用，未把空间稀释的符号延到任意有号大扰动。

$P(f)$ 在均值一处的归一与 t16v [正场动量概率](../../20261211-tangent-uniqueness/scale/spectrum.md)一致。该端[标量对照](../../20261211-tangent-uniqueness/scale/obstruction.md)已说明单纯比较零场二点、常源谱与标量压强有局限。此处开放的是同一探测时刻正实源微分与空间微分两种费用的相对排列。
