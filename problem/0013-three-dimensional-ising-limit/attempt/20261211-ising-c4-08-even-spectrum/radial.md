# 径向传递与两个偏振和的归一变换

本端 ising-c4-08。以[横轴稿](detector.md)的测度及[截锥比较 (7)](parabola.md)为输入。下列谱式与[偏振卷积](helicity/convolution.md)合用，后者还要两光线交换。本篇的 $D$ 是单个无迹标签在 $dM$ 上的范数平方。对 $J_t$ 用 $\mathcal H$ 支撑，对 $J_w$ 用 $\mathcal S$ 支撑。只用 $\Lambda=\sqrt\kappa$，不把 $\kappa$ 认同为更大的模差内部算子。

## 内部长度

在 $\Lambda>0$ 的部分，把内部空间表示为 $L^2(d\lambda;\mathcal N)$，$\Lambda=\lambda$，$U_a v(\lambda)=a^{-1/2}v(\lambda/a)$。这是对数长度乘法和伸缩酉群的 Weyl 表示。将 $J_t\mathcal H,J_w\mathcal S$ 限到此处，分别记为 $V_t,V_w$。二者与长度伸缩交织，任一支在 $(0,R]$ 的输入仅能给同支撑的输出。$\Lambda=0$ 部分不贡献任何正阶矩，但在比较输入范数时要保留。

对 $\Re s>1/2$，存在 $\mathcal N$ 中范数至多 $\sqrt D$ 的全纯函数 $u_j(s)$，$j=t,w$，使
$$
               V_j[\mathbf1_{r>\epsilon}r^{-s}](\lambda)
                         =\lambda^{-s}u_j(s)\qquad(\lambda>\epsilon). \tag{1}
$$
确实，右端在共同区间中不依赖 $\epsilon$，由伸缩得幂。对数坐标中先对任意平移作分布相等，再用平移不变分布为常数即可。平方积分于 $(\epsilon,\infty)$，得范数比较。取 $\epsilon=1$，在 $1<\lambda<2$ 对左边乘 $\lambda^s$ 取平均，得全纯性。

在此表示中，$\mu$ 为 $\lambda$ 的可分解算子值测度，且相对位置 $z/\lambda$ 的测度为一份与 $\lambda$ 无关的交换正算子值概率 $\nu(dy)$。理由是对可数个区间作直积分，在共同交换表示上写成标量测度，再把坐标除以 $\lambda$，由对数平移不变性及可数决定族去掉 $\lambda$ 依赖。$\nu(1)=I,\ \nu(y)=0,\ \nu(y^2)=I$。令 $V(s)=\nu(|y|^s)$，在 $0<\Re s\le2$ 范数至多一，开带内范数全纯，到上边界逐向量强连续。对 $s=2$ 的实端 $V(2)=I$。下文标量等式取真实标签的实 Hilbert 空间复化，记 $(d,u)$ 为对第二变量线性，$\Re s$ 不等于 $s$ 时不作额外的实部化。实结构可用楔反射在内部的反酉，$t,\ell$ 为实，$w$ 为纯虚。可先在实标量子空间上取正交基平凡化 $\Lambda$ 的重数，因为伸缩保实。

写 $d=u_t(1)$。由 [tail (5)](tail.md)，对支在 $[0,R]$ 的 $F$，在 $\lambda>R$ 上
$$
                J_t\mathcal C F=\lambda^{-1}d\int_0^R F .
$$
因此
$$
       \boxed{\qquad \|d\|^2=q_\kappa/4,\qquad
              b_*:=\tfrac12\|F_2+G_2\|^2=2\pi(d,V(1)d).\qquad}      \tag{2}
$$
验证第二式时，用横轴稿 (3) 证明中的余弦近似 $H_0(\epsilon M)$，有 $R J_t H_0(\epsilon M)\to(F_2+G_2)/(4x)$。在 $\lambda>C\epsilon$ 的原向量恰为 $\sqrt{\pi/2}\,\lambda^{-1}d$，小长度部分在任意紧位置环上由二阶矩得 $O(\sqrt\epsilon)$。对正位置 $x=\lambda y$，$\lambda^{-2}d\lambda=y x^{-2}dx$。横向反射使 $d$ 不变，正 $y$ 的一次矩是 $V(1)$ 的一半在此方向的配对。两侧范数相等即给 (2)。$d$ 在原来 $J_t$ 的尺度下，未作除以 $\sqrt D$ 的归一。

## 二次型与额外上界

取 $s=3/2+i\xi$，$m=|1-s|^2=\xi^2+1/4$。沿用[偏振卷积 (1)](helicity/convolution.md)的 $p,q$，正半轴只计了一侧，故物理二次型为 $2p,2q$。有
$$
 \boxed{\begin{aligned}
    2p(\xi)&=|s|^2\|u_t(s)\|^2,\qquad
    2q(\xi)=m\|u_w(s)\|^2,\\
    2p(\xi)&\le Dm+4\Re(d,u_t(s))-2\|d\|^2 .
 \end{aligned}}                                                     \tag{3}
$$

先说明第一行。对支在 $r>0$ 的任意紧环内的 $G$，$\lambda V_j G$ 的 $L^2$ 范数不超过 $\|r G\|_2\sqrt D$，由投影比较。因此 $r^{3/2}G(r)\mapsto\lambda^{3/2}V_jG(\lambda)$ 在对数测度间为有界平移不变算子，Fourier 乘子是 $u_j(3/2+i\xi)$，这里平面波取 $e^{-i\xi\log r}$。严谨地可取 Schwartz 频率窗并在 $r>\epsilon$ 截断，按 (1) 在 $\lambda>\epsilon$ 逐频率还原，再取 $\epsilon\downarrow0$。

参考变换 $\mathcal H_j=\mathcal H,\mathcal S$ 的齐次系数为
$$
  m_t(s)=\sqrt{2/\pi}\,\frac{\Gamma(1+s)}{1-s}\cos(\pi s/2),\qquad
  m_w(s)=\sqrt{2/\pi}\,\Gamma(s)\sin(\pi s/2) .
$$
即对 $M^{s-1}$ 形式变换得到 $m_j(s)r^{-s}$。实际只须用于 $\mathcal H_j\psi_z$ 关于 $z$ 的 Mellin 变换。先在 $0<\Re s<1$ 用截断及核的通常正弦、余弦积分计算，三半阶核的第一项用 $\sin t/t=\int_0^1\cos(at)da$。对有衰减的 $\psi_z$，先保留指数阻尼，再对 $z$ 积分，原点按核消失阶、无穷用分部积分或指数函数的显式 Laplace 变换。具体 $\psi_1$ 的两变换在小 $r$ 分别为 $O(r^2),O(r)$，在大 $r$ 都是 $O(r^{-4})$。换元 $r/z$ 后有
$$
       \int_0^\infty z^{3-s}\mathcal H_j\psi_z(r)\,dz
                  =\Gamma(4-s)m_j(s)r^{-s}
$$
可全纯延拓到 $0<\Re s<4$。由 Gamma 反射和递推，$\Re s=3/2$ 时两系数的模平方为 $|s|^2,m$。把上述变换代入两份二次型，按对数变量的 Plancherel 定理获得第一行，连续性去掉几乎处处限制。

第二行还用余弦表示。令 $F=\mathcal C\mathcal H G$，即
$$
             F(r)=\int_r^\infty G(z)\frac{dz}{z}-G(r),\qquad
             I_R=\int_0^R F=R\int_R^\infty G(z)\frac{dz}{z}.
$$
写 $v=J_t\mathcal H G$，$d_R(\lambda)=\mathbf1_{\lambda>R}\lambda^{-1}d$。按上节的余项，$P_R v-d_R I_R=P_R J_t\mathcal C(\mathbf1_{r>R} F)$，$P_R=\mathbf1_{\Lambda>R}$。故
$$
    \|P_R v\|^2\le D\|\mathbf1_{r>R} F\|^2
             +2\Re\Big(\overline{I_R}\langle d_R,v\rangle\Big)
             -\|d\|^2 |I_R|^2/R .                                 \tag{4}
$$
乘 $2R\,dR$ 积分。在 $G=r^{-s}$ 的对数平面波上，$F=(1/s-1)G$，$I_R=R^{1-s}/s$，$\langle d_R,v\rangle=R^{-s}(d,u_t(s))/s$。最后三种积分变换在对数变量中都是右侧的指数卷积或恒等，因此可在紧环测试上用这些乘子作 Plancherel 运算。逐频率乘 $|s|^2$ 即得 (3)。特别 $d=0$ 时已经达到 Neumann 的二次型上盖。式 (4) 的差额正是丢到 $\Lambda\le R$ 的一份范数平方。

## 与横轴和的关系

对 $1<\Re s<2$，令 $\xi$ 由 $s=3/2-i\xi$ 定义，沿用[偏振卷积](helicity/convolution.md)中 $f,g$ 的规范，则
$$
  \boxed{\qquad
       f(\xi)+g(\xi)=\frac{4\cos(\pi s/2)}{1-s}
                           (d,V(s)u_t(s)).\qquad}                    \tag{5}
$$
先在 $1/2<\Re s<3/2$ 计算位置带上的变换，和所需带取交。对于 $J_t\psi_z$，在正 $\lambda$ 部分有
$$
        \int_0^\infty z^{3-s} J_t\psi_z(\lambda)\,dz
                    =\Gamma(4-s)m_t(s)\lambda^{-s} u_t(s).
$$
按长度 $\lambda$ 的紧环取向量积分。$z$ 大时由 $\|\psi_z\|\lesssim z^{-7/2}$，小 $z$ 时由参考长度在固定门槛以上的尾，按每个所需阶数作相应加权。具体 $\mathcal H\psi_z(r)=z^{-4}\mathcal H\psi_1(r/z)$，其绝对值在 $r$ 远离零点时至多 $C r^{-4}$，所以可在 $r\ge\epsilon$ 积分。把 (1) 用于该截断即可。

配以第一节的 $\lambda^{-1}d$，在固定正位置紧环 $x$ 上读数，$\lambda^{-1-s}d\lambda=y^{s}x^{-1-s}dx$。长短两端换序可由 Cauchy 和 $0<\Re s<2$ 的矩界处理。更明确地，取 $x\in[a,b]$，对 $\lambda$ 的二幂段 $[\ell,2\ell]$，两向量分别有 $O(\ell^{-1/2})$ 和对 $z$ 的加权范数积分 $O(\ell^{1/2-\Re s})$。测度读数算子上界是 $\min(1,4\ell^2/a^2)$，故各段绝对可和。正半轴在横向反射偶的配对中再给一半。由 $R J_t\psi_z(x)=x^{-4}(F(z/x)+G(z/x))/2$，以及 $\sqrt{\pi/2}\,R(\lambda^{-1}d)=(F_2+G_2)/(4x)$，得到
$$
   \int_0^\infty z^{3-s}\langle F_2+G_2,F(z)+G(z)\rangle dz
              =4\sqrt{\pi/2}\,\Gamma(4-s)m_t(s)(d,V(s)u_t(s)).
$$
除 $\Gamma(4-s)\Gamma(1+s)$ 即 (5)，再用[偏振卷积 (3)](helicity/convolution.md)的收敛取边界。由 $f,g$ 的反演，$s=1,2$ 两端给完全相同的数值 $b_*$。因 $V(2)=I$，
$$
                 (d,u_t(2))=\frac{\pi}{2}(d,V(1)d).                \tag{6}
$$

**核验范围。** 这是关于所列候选输入的谱推导。尚未从 (2)–(6) 与两个卷积方程迫使 $d=0$。式 (6) 不给 $u_t(2)=d$。
