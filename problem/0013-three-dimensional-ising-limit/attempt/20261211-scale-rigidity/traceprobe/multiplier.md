# 一处缩盘与时间轴图的比较迫使二点为幂

采用[缩盘时间轴 (1)–(6)](tiny.md)的真实切线及记号。$\Pi_t$ 表到时间轴磁波闭张成 $\mathcal L_S$ 的正交投影，$\Pi_\sigma$ 表到完整单磁子空间的投影。两者一般不同。沿用 t16x [时空实磁窗的能量域与局域性][energy]，不假定任何质量区间的谱投影保持真实图。

## 结论

固定一枚 $\lambda>0$，令 $R$ 是[真实小盘预解式](band.md) $R_{s,\lambda}$ 沿某列 $s\downarrow0$ 的弱算子极限。若
$$
          \boxed{\qquad
             \Pi_t R\Pi_t=E_\lambda^S ,
          \qquad}                                                   \tag{1}
$$
则 $K(r)=r^{-2d}$，$\alpha\le d\le\beta$。由[夹逼 (6)](tiny.md)，(1) 只需逐枚时间轴磁热波 $\psi_t$ 上压缩至该下盖，同一列上取稠密正热时即可。没有要求同一条切线的其它尺度上的压缩也满足 (1)。

## 质量平方乘子

按[径向稿](radon.md)的单磁分解，质量变量为 $m$，能量 $E\ge m$，时间轴磁子空间由只依赖 $E$ 的函数组成。置
$$
        \theta(E)=\frac{\int_{(0,E]}m^2\,d\rho(m)}
                             {\int_{(0,E]}d\rho(m)} .
$$
故 $0\le\theta(E)\le E^2$。我们证明在 (1) 下
$$
         \theta(E) (\mathcal A f)(E)\in\mathcal C_\lambda^S
                            \qquad(f\in C_c^\infty((-\infty,\lambda))) .
                                                                    \tag{2}
$$
只需说明在完整单磁子空间中
$$
            R\,[m^2\mathcal A f(E)]=m^2\mathcal A f(E) .           \tag{3}
$$
确实 (1) 与 $0\le R\le1$ 使时间轴子空间约化 $R$。该子空间中下盖的像全为一特征向量，正交补在 $R$ 下为零。于是在 (3) 取 $\Pi_t$ 即得 (2)。

沿用[缩盘稿 (5)](tiny.md)的恢复列，允许把两槽权 $1+E$ 加强到任意固定的 $(1+E)^k$。具体在辅助常权中，
$$
 \begin{aligned}
   \|E^{k/2}U_s(a)\psi_\tau\|_0
        &\le C_{k,\tau}(1+|a|)^k e^{ks|a|},\\
   \|E^{k/2}J_s U_s(a)\psi_\tau\|_0
        &\le C_{k,\tau}s^{-k}e^{ks|a|}.
 \end{aligned}
$$
由该稿 (2) 对指数波直接积分，原 Gaussian 卷积的证明逐项保留。图内逼近的时域压缩和小支撑卷积也保留此权。取 $k=5$，足够乘 $m^2$ 后回到真实谱权的两槽。任一时间轴测试 $h$ 的两份波乘 $m^2$ 属于真实图，即把测试作用在 $-\square X$ 上。严格在 $(-s,s)$ 内紧支时，先对空间点用小窗，再对全时空测试作波算子；局域性不变。去掉空间窗由 $m\le E$ 和时间 Fourier 快降控制，反向槽也一样。因而真实加权图内有向量强趋于 $(m^2\mathcal A f,0)$。对这一固定向量取图投影，得 (3)。

## 从一个门槛得到多项式

在辅助实平面上令 $E=|x|^2$，$B=2\sqrt\lambda$。对 $\mathcal C_\lambda^S$ 的任一元素，$x$ 变量的 Fourier 支撑都在闭盘 $|p|\le B$。这是[缩盘稿](tiny.md)中径向变换的同一规范，闭包可在温和分布中取，因为 $S^{-1}$ 在 $E=0$ 附近局部可积，远处有界。因而 (2) 表示
$$
         a(x)=\theta(|x|^2)
$$
乘任意 Fourier 变换光滑、径向且紧支于 $|p|<B$ 的函数，所得分布仍支在该闭频带内。取其中一枚在零点为一的函数 $\phi$，使用 $\phi(\epsilon x)$ 再送 $\epsilon\downarrow0$，得 $\widehat a$ 本身支在此闭盘。

以下说明实际只能支在原点。$a$ 有整延拓，各条单位轴的限制为指数型至多 $B$ 的整函数，实轴上至多四次增长。取任意 $\delta\in(0,B)$。可选一枚径向 $\phi$，其 Fourier 变换非负、支在开盘且在 $B-\delta<|p|<B-\delta/2$ 的一段内严格正。对实 $y$ 有
$$
      \phi(i y e_1)\ge c_\delta e^{(B-\delta)|y|},\qquad
      |(a\phi)(i y e_1)|\le C_\delta e^{B|y|}.
$$
后者也由 $a\phi$ 一次可积和 Fourier 支撑得到。此处利用乘子恒等式在实轴成立，故整延拓也为同一乘积。于是 $a(i y e_1)$ 至多 $C_\delta e^{\delta |y|}$。在上半平面两个象限对
$$
               a(w e_1)(w+i)^{-4}\exp(i\delta w)
$$
用 Phragmén–Lindelöf 原理，下半面同理，可得该轴在任意虚高 $y$ 处的上盖 $C_\delta(1+|w|)^4 e^{\delta |y|}$。这使轴上 Fourier 支撑在 $[-\delta,\delta]$，例如对区间外的紧支测试移线即可。$\delta$ 任意，故为偶多项式，至多四次。旋转不变性及 $0\le a(x)\le|x|^4$ 给
$$
                                \theta(E)=c E^2.
$$
在右连续版本逐点成立。由正质量且任意小正带内有谱质量，$0<c<1$。

最后以 $S(E)=2\pi\rho((0,E])$ 记累积谱。对 $(0,\infty)$ 上的分布微分，
$$
                   (1-c)E^2\,dS(E)=2c E S(E)\,dE .
$$
故 $S(E)$ 为常数乘 $E^{2c/(1-c)}$，经时间 Laplace 变换和磁单位约定即得结论。这个步骤并未从单磁结论推断长程的全部多点律。

[energy]: ../../20261211-ising-kac-fold/modular/energy.md
