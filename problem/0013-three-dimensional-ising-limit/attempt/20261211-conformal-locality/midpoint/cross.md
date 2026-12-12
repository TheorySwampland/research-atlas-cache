# 另一侧的磁质量 Stieltjes 公式

沿用[磁零矩 (1)–(7)](cancel.md)、[对称核 (1)–(4)](symmetric.md)、[静止角轨道 (3)](endpoint.md#沿角轨道移回)及其单切线候选前提。本页在纵动量比 $w=b'/b>1$ 工作，与[原来的 Stieltjes 公式 (1)](stieltjes.md)恰在相反一侧。应力质量为 $M>0$，磁质量为 $N>0$，写 $r=M^2,\ t=N^2$。传递动量平方的负值记为 $\xi$。沿角轨道的旋回系数为 $\mathscr H(M,N,\xi)$，在 $\xi>0$ 上与零转移稿一致；在 $\xi<0$ 时先按真实两行物理振幅沿角轨道定义，没有假定跨越 $\xi=0$ 的解析性。

## 结论

取 $0<\sigma<1$，在
$$
           L>\frac{\sigma r}{1-\sigma}
$$
的开域工作。此域等价于 $w=1/(1-\sigma)$、$k^2>0$，其中 $L=(1-\sigma)k^2+\sigma r/(1-\sigma)$。有
$$
 \boxed{\begin{aligned}
       \int_N\mathscr H(M,N,L-\sigma t)&=0,\\
       \int_N t\,\mathscr H(M,N,L-\sigma t)&=0,\\
       \int_N\frac{\mathscr H(M,N,L-\sigma t)}{t+\tau}
                      &=2\pi\,d\Gamma_{L+\sigma\tau,\tau}(M)
                                         \qquad(\tau>0).
 \end{aligned}}                                                     \tag{1}
$$
对 $M,L$ 作紧支光滑测试，等式保持到 $\sigma=0$。末行给出已知对称剪切测度沿正斜率线 $\lambda=L+\sigma\tau$ 的解析延拓，以 $\tau$ 为变量延至割面 $\mathbb C\setminus(-\infty,0]$。此处不将 $\Gamma$ 的两个参数任意独立地复化。

## 积分和角变量

对 $w>1$、$k>0$，
$$
 \begin{aligned}
         \xi &= \frac{k^2+(1-w)t}{w}-(1-w)r=L-\sigma t,\\
         2M\Delta
             &=\frac{t+k^2}{w}-wr
              =(1-\sigma)t+L-\frac{1+\sigma}{1-\sigma}r .
 \end{aligned}
$$
在这些参数的内紧片，$k\ne0$ 保证 $Q^2=\Delta^2+k^2$ 不为零。由[旋回 (3)](stieltjes.md#静止转动和上盖)，原振幅中已经有第一行 $\xi$ 所给的全部取值。确实对给定的 $(M,N,\xi)$，$k^2=w(\xi+t+(1-w)r)-t$ 关于 $w$ 严格凹，允许的正 $k$ 区间相连。拉回后对 $\xi$ 作分布微分即可。

[磁零矩稿 (4)、(6)](cancel.md)的裸磁积分消失和上盖可将 $1<w<2$、$1\le w\le3/2$ 分别扩大到 $1<w<\infty$、$1\le w\le C$，取任意固定的有限 $C$。前者的谱分离只需在任一内紧片上有 $b'-b>0$ 的余量。后者的大 $N$ 静止标架中 $z=h/(2w)+O(N^{-2})$，故 $z,\ h-z,\ z-j$ 的正下界只依赖所取有限盒。其余证明用到的 $\Delta\asymp N^2$ 及各缩放后的有界系数也不变。于是以 $N$ 的二幂和积分以下广义函数均收敛，
$$
      I_i(\sigma,L)=\int_N t^i \mathscr H(M,N,L-\sigma t)
             \quad(i=0,1),\qquad
      G_\tau(\sigma,L)=\int_N \frac{\mathscr H(M,N,L-\sigma t)}{t+\tau}.
$$
式中保留 $M$ 为分布参数。对 $M,L$ 作测试时关于 $\sigma$ 连续。将测试中 $k$ 换为 $L$ 的函数只多固定光滑代价，允许与 $M$ 的联合测试，按光滑张量展开即可。对 $N$ 的各个固定紧带，角平均把 $M,N$ 测试转到有界能带上的点型矩阵元。对两端用[零矩稿](cancel.md#第二个零矩)的可和上盖。故首式在截断下可直接按 $\sigma$ 微分，去掉截断时将微分放在测试上，得到
$$
       \partial_\sigma I_0=-\partial_L I_1,\qquad
       \partial_\sigma G_\tau=-\partial_L I_0+\tau\partial_L G_\tau .
                                                                    \tag{2}
$$
在各固定带上先沿 $\xi$ 作 $\mathscr H$ 的定义，无须先对 $N$ 微分。

## 两组特征线

以第二极化作裸磁积分，$U_w=2k\Delta\mathscr H$，故[裸磁腿零式](cancel.md#一枚裸磁腿在另一侧)给
$$
           (1-\sigma) I_1+
               \left(L-\frac{1+\sigma}{1-\sigma}r\right) I_0=0 .
                                                                    \tag{3}
$$
代入 (2)，得
$$
      (1-\sigma)\partial_\sigma I_0
         -\left(L-\frac{1+\sigma}{1-\sigma}r\right)\partial_L I_0
                     =I_0 .
$$
特征线为固定 $k^2>0$ 的
$$
             L=(1-\sigma)k^2+\frac{\sigma r}{1-\sigma}.
$$
沿线 $(1-\sigma)I_0$ 恒定。按分布可直接把 $(\sigma,L)$ 换成 $(\sigma,k^2)$ 得导数为零。整段从当前值到 $\sigma=0$ 保持在所用开片，且有上节的连续取值，故由[磁零矩 (1)](cancel.md)得 $I_0=0$，再用 (3) 得 $I_1=0$。

对 $G_\tau$，由 (2) 得 $\partial_\sigma G_\tau=\tau\partial_L G_\tau$。改用 $L+\sigma\tau$ 为第二坐标，$G_\tau$ 对 $\sigma$ 的导数为零。从当前值退至零时 $L$ 增加，右侧的几何门槛下降，故仍有整段特征线。用[两预解式的定义 (1)](symmetric.md)即得 (1) 末行。

## 反演可及的区域

对固定 $\sigma$ 和上述紧支测试，左侧给一份有限复测度的 Stieltjes 变换，即使分母去掉也可绝对控制每个 $N$ 带的总费用。左侧测度绝对连续于磁质量谱，理由与[剪切质量上盖 (4) 后](stieltjes.md#静止转动和上盖)一样，在紧带把两槽作用次序互换。故右侧的割面延拓及其反演都唯一。连同[原来的反演](stieltjes.md#可以读什么)，两路读数决定全部严格非平行的类时两腿上的两行振幅。具体给定 $M,N>0$，若
$$
                        \xi>-(M-N)^2 ,
$$
则 $k^2=w(\xi+t+(1-w)r)-t$ 关于 $w$ 的正值集是非空开区间。可从其中择 $w\ne1$。当 $w<1$ 时用应力质量的反演，$w>1$ 时用本页的磁质量反演，负 $k$ 用横反射。两条等式均为局部核的分布恒等式，取小片即可。这还没有控制 $Q=0$ 上的可能项，也没有给剪切测度的逐质量正性。
