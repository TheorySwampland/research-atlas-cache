# 从双软角求出任意圈的标量主部

本节在给定谱与第一幂支撑下，直接从 $u\leftrightarrow v$ 推导标量终端在首个双热极点的最高齐次主部。结果与 [FFOPE III，式 (26) 后的八边形核](https://arxiv.org/pdf/2112.10569v2) 在该级完全相同，无需把已拟合的 $G$ 当作输入。若其弱耦合系数为带通常权界的热多项式，则这确定旧单元 work/period-free-bes.md 所需的全部最高源次数。此处的角点主部、第一幂的最高迭代长度和原题的完整最大符号是三个不同投影。

## 条件与结果

沿用 [软角唯一性](thermal.md) 的 $q=g^2,a=\log u,b=\log v,\ell=\log((1-u)/u)$，假定以下条件。

1. [双角展开](soft.md) 与 $R_3$ 的交换对称成立。第一幂由有实谱的双标量和共轭胶子、费米子三类穷尽，采用 [FFOPE III §3](https://arxiv.org/pdf/2112.10569v2) 的两种同快度支撑及 [FFOPE II §4](https://arxiv.org/pdf/2105.13367v2) 的 Born 密度。大费米子轮廓从零上方通过，正虚部至 $i$ 之间无极点。不附加混合片的其它第一幂态。
2. 采用 [Basso §4.1](https://arxiv.org/pdf/1010.5237v2) 的色通量管谱、[BSV 附录 E](https://arxiv.org/pdf/1306.2058v2)、[BSV 附录 C](https://arxiv.org/pdf/1402.3307v1) 的标量与胶子测度、五边形及 FFOPE III 式 (25)。实际只用下段给出的首个极点局部数据。
3. 在 $r=i/2+x,s=i/2+y$，$[q^m]\log G$ 仅有轴极点，负总次数至多 $2m$，最奇异的 $-2m$ 次项记为 $P_m(x^{-1},y^{-1})$。允许它为零。需有 [移线](thermal.md) 的极点与增长条件。总权至多 $2m$ 的单腿 polygamma 乘积满足这些要求。对这类乘积，$P_m$ 是齐次多项式。还可允许各 $P_m$ 是有限齐次 Laurent 多项式。

记 $x=z+q/z$，$y=w+q/w$，取 $z\sim x,w\sim y$ 的形式支，写 $t=g/z,t'=g/w$。则

$$
\boxed{\quad
\exp\!\left(\sum_{m\ge1}q^m P_m\right)
=\frac{1-tt'}{\sqrt{(1-t^2)(1-t'^2)}} .
\quad}
\tag{1}
$$

同时，$m\ge1$ 时 $[uv]R_3^{(m+1)}$ 的最高总对数次数至多 $2m$，这一级为

$$
\boxed{\quad
\left[-3\frac{\binom{2m}{m}}{(m!)^2}
+4\,\mathbf 1_{m=1}\right] a^m b^m .
\quad}
\tag{2}
$$

例如 $m=1$ 时系数为 $-2$，$m=2$ 时为 $-9/2$。公式没有用圈数有限的余项表。

## 局部计次

同时令 $x,y,g$ 次数为一，$a,b$ 次数为负一。沿 [双留数证明](thermal.md) 提取 $uv$。先剥去整体 $q$ 和 $e^{-\ell}$。标量 Born 测度的首项为 $3\,dx\,dy/(xy)$，次数为零。胶子密度 $-\pi^2/\cosh^2\pi r$ 的首项为 $dx/x^2$，次数为负一。二者下一项均至少升二次。费米子相位 $e^{2ir\ell}$ 在首个上方极点 $r=i$ 才给 $e^{-2\ell}$，故无贡献。提取 $uv$ 时 $\ell=-a$ 即可。取留数守恒上述次数。因此标量只需零次，胶子需负一次与零次。

下面说明所用局部输入的推导。若记

$$
d(r)=-\frac\pi2\tanh\pi r,\qquad
h(r)=\frac{\psi(\tfrac12+ir)+\psi(\tfrac12-ir)-2\psi(1)}2,\qquad
M_n=\sum_{j\ge0}\frac{g^{n+2j}\partial_r^{n+2j-1}}{j!(n+j)!},
$$

则在 $i/2+x$，$d=-1/(2x)+O(x)$，$h=i/(2x)+O(x)$。对 BES 核的每个矩阵元 $K_{ij}=O(g^{i+j})$，源本身的次数非负。因此二次型中非平凡的逆核项都至少升二次。谱中源还乘 $g$ 及一个对数，这个判断不变。Bessel 展开给出

$$
M_n d\ \leadsto\ \frac{(-1)^n}{2n}t^n,\qquad
M_n h\ \leadsto\ -i\frac{(-1)^n}{2n}t^n,\qquad
2\sum_{j\ge1}\frac{q^j}{(j!)^2}\partial_r^{2j-1}d
\ \leadsto\ \log(1+t^2).
\tag{3}
$$

箭头取零次。前两式可将 $\partial_r^k(1/x)=(-1)^k k!/x^{k+1}$ 代入，再用 $t=(g/x)(1+t^2)$ 的 Lagrange 反演。末式同理。固定阶只需有限个指标。

具体地，取 FFOPE III 的标量源 $\kappa_n,\tilde\kappa_n$。对奇 $n$ 的 $\tilde\kappa_n$ 和偶 $n$ 的 $\kappa_n$，展开 $J_n(2gT)$ 后，$T$ 的幂等价于对 $d$ 求导，给 $(-1)^{\lfloor(n-1)/2\rfloor}M_nd$。互补的两个序列给 $(-1)^{\lfloor n/2\rfloor}M_n h$。这里忽略与快度无关的正次数常数，$n=1$ 取过减的 $h$ 已含 $\psi(1)$。两序列均只作同模平方或同模异腿乘积，模号符号抵消。单腿的初等测度指数来自 $(J_0-1)(2e^{T/2}\cos rT-J_0-1)/(e^T-1)$ 乘 $dT/T$，含快度的部分即 (3) 末式。谱在保留的核阶只有真空奇模 $4gJ_1$，故动量修正为 $4gM_1d$，标量能量修正为 $4gM_1 h$。这些归一化也可与旧单元 work/period-free-dispersion.md 的式 (3)–(6) 逐项对照。

## 标量

将两测度、逆直接五边形和未知终端相乘。用 Watson 比消去反对称相位后，Gamma 比消去，Born 相对快度有理核保持不变。两个初等指数留下单腿测度之和。二次型留下

$$
\sum_{n\ge1}(-1)^{n+1}n
\left[(\tilde\kappa_n^r+\tilde\kappa_n^s)^2-
(\kappa_n^r+\kappa_n^s)^2\right].
$$

因此以 $B(f,j)=\sum_{n\ge1}n(M_n f)(r)(M_n j)(s)$ 记双线性型，零次有 $B(d,d)=-\tfrac14\log(1-tt')$ 及 $B(h,h)=-B(d,d)$。二次型为对两腿所有有序配对求和的 $B(d,d)-B(h,h)$。连同初等指数及 $dx/x=(1-t^2)dz/((1+t^2)z)$，得到标量首项测度

$$
3\frac{dz\,dw}{zw}\,
\frac{\sqrt{(1-t^2)(1-t'^2)}}{1-tt'}
\exp\!\left(\sum_{m\ge1}q^m P_m\right).
\tag{4}
$$

传播相位用 $p-i\leadsto2z$，$E-1\leadsto 2iq/z$，其中取谱的一次项，即

$$
\exp\left(-iaz+ibq/z-iaw+ibq/w\right).
\tag{5}
$$

在形式 Laurent 级数上换元取留数合法，每个 $q$ 阶只有有限多负幂。也可逐单项用全微分留数为零及 $dx/x$ 的留数为一证明。

先代入 (1) 作为候选，(4) 的乘子完全消去。移线给 $i^2$，双常数项成为

$$
-3\left(\sum_{j\ge0}\frac{(qab)^j}{(j!)^2}\right)^2 .
\tag{6}
$$

## 胶子

胶子在 $r=i/2+x$ 的谱零核阶满足

$$
p-i=2z+O_{\rm deg}(3),\qquad
E-1=2q+O_{\rm deg}(3).
$$

动量的奇模仍以 $d$ 生成。能量用 $h$ 的两个 $\tfrac12$ 换成 $\tfrac32$，在 $x=0$ 正则且取值 $1/2$。高阶导数不生极点。即使偶真空模无阻尼积分先做再展开，也从 $g^4$ 开始。成对相位于是给 $e^{-2iaz}(1+2qb+O_{\rm deg}(2))$。

密度归一化修正到一次为

$$
\frac{(1+t^2)^2}{1-t^2}+O_{\rm deg}(2).
\tag{7}
$$

为核对此式，在 BSV 附录 C 的 $\mu_F/P_{F\bar F}$ 中四个根式消去，留下 $((r^2+1/4)/(x^+x^-))^2$，其中 $x^-=z$，$x^+\sim r+i/2$ 是另一支的常规大根。该因子给 $(1+t^2)^2$，其余初等指数在 $i/2$ 正则，从 $q$ 开始。源二次型在逆核取单位时为 $4\sum_n(-1)^{n+1}n(\tilde\kappa_{F,n}^2-\kappa_{F,n}^2)$。奇模正弦和偶模余弦的含快度积分同标量热源至多差符号，故给 $4B(d,d)(r,r)=-\log(1-t^2)$。互补的源在 $i/2$ 正则，平方至少二次。热源中余弦的常数减项只在偶模出现，至少二次。因此无隐含的一次项。

换元后 (7) 与 $dx/x^2$ 合为 $dz/z^2$，所需留数为

$$
i\operatorname{Res}_{z=0}z^{-2}e^{-2iaz}(1+2qb)=2a+4qab .
\tag{8}
$$

这也说明潜在的 $2m+1$ 次对数在 $m>0$ 消失。根据 [归一化](soft.md)，$\log\mathcal W_3-R_3$ 的 $uv$ 系数为 $(2a-3)\Gamma_{\rm cusp}/4$，在 $m\ge1$ 不影响 $2m$ 次层。于是 (6)、(8) 在该层相加得到 (2)。

## 强制性

候选 (1) 的每个 $q^m$ 系数都是 $x^{-1},y^{-1}$ 的对称 $2m$ 次齐次多项式。若实物的主部在 $m=M$ 首次不同，则只比较总对数次数 $2(M+k)$ 的层。该层双方均对称，候选由 (6)、(8) 直接保证。两者差的 $b$ 次数至多 $k$，因为取得每个 $b$ 至少要多用一阶 $q$。由 [热反演式 (3)](thermal.md) 取 $d=2M$，得到首差各系数均零，矛盾。低于主部的源在更早阶即使不同，也不进入这一级。对 Laurent 主部可用同文末段的加长矩阵。

最后，八边形核的距离平方型 $\log G$ 在此级为 $2B(d,d)(r,r)+2B(d,d)(s,s)-4B(d,d)(r,s)$，恰给 (1)。若 $[q^m]\log G$ 是总次数至多 $2m$ 的 $T(r),T(s)$ 多项式，则 $P_m$ 直接给出所有 $2m$ 次系数。余项的低次热多项式在旧单元 work/first-power-conditional-closure.md 的长度上界中至少降一，故第一幂的最高长度不再需要假设八边形核的拟合系数。对一般 polygamma 组合，上述局部主部只固定这些组合映射到极点的像，不保证固定它们在整条实谱线上的最高长度。
