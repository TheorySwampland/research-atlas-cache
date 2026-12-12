# 分离尺度上的双点剖面与反向零旋转

Lacia。逐条题定实际切线，采用 07 [反向旋转 (1)–(2)][rotation]、[扣除法向速度 (2)][carrier]、[乘积 (4)–(5)][power]、02 [带权混合 (3)–(6)][mixed]、[内部型 (1)][internal]、08 [横频壳 (1)、(7)][shell] 和本端[逐切线传递](fiber.md)的候选输入。工作在增广网的翻号偶部分。这里先用含横质心的物理表示，下一页才回内部空间。

## 横向尺度

用 $2ab=k^2+M^2$，$Y=i\partial_k$ 保持 $b$，$N$ 是保持 $a$ 的反向零旋转。$p$ 是居中位置概率，$\rho$ 为 $p$ 平移 $Y$ 后的概率，$H_f=b\rho(f)$。实光滑乘积以复线性延拓。定义
$$
   B(F)=b^2\iint F(y,z)\,d\rho(y)d\rho(z),\qquad s(y,z)=(y+z)/2.
$$
取 $u$ 为 07 反向旋转稿的原点推进 Gaussian 测试，即右楔或左楔内的有界紧局域元，作固定小 Poincaré 磨光，作用于真空，再绕原点在推进群上作 Gaussian 卷积。允许有限复线性组合和核乘固定指数。取 $I\Subset(0,\infty)$，$S\ge L\ge1$，取
$$
       \|w\|_{S,*}
             =\|\mathbf1_I(b)(1+a/S^2)^{-1/2}w\| .
$$
固定 $m\in C_c^\infty(\mathbb R^2)$、$\psi\in C_c^\infty(\mathbb R^\times)$。令
$$
               F_L(y,z)=L^{-1}\psi(L(y-z))\,m(y,z) .
$$
则对任意 $\epsilon>0$，
$$
   \boxed{\qquad
     \big\|N B(F_L)u-a B(sF_L)u\big\|_{S,*}
                         \le C_{\epsilon,u,I,m,\psi} S^{1/2+\epsilon}.
        \qquad}                                                      \tag{1}
$$
常数在固定支撑上只用有限阶光滑半范数。对固定局域盒、Poincaré 卷积和 Gaussian，右侧对初始有界元只付一次算子范数。若 $\psi$ 的支撑过零，不直接使用 (1)，本页也不把 $N$ 换成普通空间转动。

## 单槽的两个估计

对支在固定紧段的光滑剖面 $f$，写 $p_j(f)=\sum_{l=0}^j\|f^{(l)}\|_\infty$。有
$$
 \begin{aligned}
   \|[a,H_f]u\|_{S,*}&\le C S^{1/3}p_2(f),\\
   \|([N,H_f]-[a,H_{yf}])u\|_{S,*}
                                  &\le C_\epsilon S^{1/2+\epsilon}p_1(f).
 \end{aligned}                                                       \tag{2}
$$
第一式按 08 [横频壳 (1)][shell] 将 $a\asymp A\ge1$ 的费用上盖于
$C p_2(f) A^{1/6}\min(1,S/\sqrt A)$，两段求和。$a\le1$ 与 $H_f a u$ 用纵频带。第二式由 07 [速度扣除 (2)][carrier] 先得右端 $C\sqrt S\,p_1(f)$，但 $yf$ 被换成 $l_f=yf-2\int_{-\infty}^y f$。把该积分拆为固定平滑阶跃乘 $\int f$ 和一枚紧窗。紧窗由第一式只付 $C S^{1/3}p_1(f)$。固定阶跃由 02 [有界原函数 (3)][mixed] 取 $1/4<r<1/4+\epsilon/2$，在此对偶图至多付 $C S^{2r}$。

这两步的逐切线读法如下。08 壳的 (7) 配 06 [单切线 (2)][jet]，把同一窗和同一物理输入搬到固定有限对数轨道段，单位换元使各纵频、法向频率的变化限于固定倍率。07 速度扣除用[逐切线稿](fiber.md)的有限轨道和 02 同一段的双代表，含 $v f'(y)T_{vv}$ 的真空波只需质量累积 $\rho_{j,X}([0,T])\le C T$，对 $M/\sqrt b$ 的递减权用层饼积分即可，给平方范数 $O(S\|f'\|_2^2)$。有界原函数只需同一固定阶跃及其换单位族。该段的 $b$ 带取稍大，$S$ 取固定倍数，积分后控制指定切线上左侧的平方。各有界代表、固定次群导数和图尾在这些证明中都从同一有界元线性得到，亦可在固定卷积下用一致有界原理取上述常数。没有把某个非例外尺度上的点值界当作指定切线的界。

乘子在 $\|\cdot\|_{S,*}$ 上的范数至多
$$
           \|H_g\|_{S,*\to S,*}
                   \le C_I\big(p_0(g)+S^{-1}p_1(g)\big).             \tag{3}
$$
在对偶的一次图上，用 $\Gamma_a(H_g)=b\rho(|g'|^2)/2$ 和光滑函数的乘子界，再对偶。也可对实部、虚部各自用互补平方根的质量型恒等式。$H_g$ 不改变 $b$ 带。

## 只合并同一条对角线的两侧

记 $\mathcal T_D(f\otimes g)=H_g[D,H_f]u$，$D=N,a$。若 $F$ 为光滑紧支核且在对角邻域为零，则
$$
       [D,B(F)]u
                 =\mathcal T_D(F)+\mathcal T_D(F^{\rm op}),
                    \qquad F^{\rm op}(y,z)=F(z,y).                 \tag{4}
$$
具体地，单个张量展开 $[D,H_f H_g]$ 时，还要减去 $[H_f,[D,H_g]]$。对 $D=N$ 该项是 $H_{yf'g'-(fg)'}$，对 $D=a$ 为 $H_{f'g'}$。两者只读对角上的有限阶导数，合并后均为零。

说明型域。$a$ 的式子在一次图上由 02 内部型加回质心直接成立。对 $N$，先用 07 [反向稿 (1)–(2)][rotation] 的双侧测试。含 $NH_f u$ 的项按 (2) 的对偶图读取，留在正紧纵带时 $H_g$ 可由 (3) 移槽。等价地，先用 07 [内部展开 (2)–(3)][introt] 和[逐切线传递](fiber.md)的 [07 乘积 (5)][power] 得 $MS$ 的两乘子式（此处 $S$ 指自旋）。再在
$$
                  MS=bN+kB_0-a bY
$$
中用普通的推进 $B_0$、横移 $k$ 乘积公式和已经成立的 $a$ 式，除以 $b$ 复原 (4) 及上述对角项。这里 $k,B_0$ 对剖面乘子的交换子分别只多一枚横导数和一枚常系数，$Y$ 与乘子对易。先在紧 $(b,Y)$ 段内的群光滑测试上读分布式，右端由 (2)–(3) 在整份 $I$ 上连续，故可去 $Y$ 截断。卷积张量展开在任意固定光滑阶收敛即可传递 (4)。

把 (2) 的第二式用于 $\mathcal T_N(F_L)$，主项为 $\mathcal T_a(yF_L)$。为与 $\mathcal T_a(s F_L)$ 相减，还需估计 $\mathcal T_a((y-z)F_L)/2$。固定大盒，在两个变量上给 $m$ 作光滑 Fourier 分解并乘独立紧截断，再把 $\psi$ 作 Fourier 积分。所得张量中的两枚剖面分别为固定窗乘频率 $\lambda_1+Lt,\lambda_2-Lt$ 的指数，相应系数为三个频率参数的快降权乘 $L^{-1}$。由 $S\ge L$，(3) 只花频率参数的固定多项式。因而
$$
 \begin{aligned}
  \|\mathcal T_N(F_L)-\mathcal T_a(yF_L)\|_{S,*}
               &\lesssim L^{-1}S^{1/2+\epsilon}L,\\
  \|\mathcal T_a((y-z)F_L)\|_{S,*}
               &\lesssim L^{-2}S^{1/3} L^2 .
 \end{aligned}
$$
第二行把 $\psi(t)$ 换为 $t\psi(t)$，多取一次 $L^{-1}$。转置项同理。最后，$B(F_L)Nu,B(sF_L)au$ 在该带的普通范数都为 $O(L^{-1})$。这证明 (1)。分离条件只在 (4) 用到，常数没有另付一个间距的倒数。

[rotation]: ../../20261211-ising-c4-07-radial-comparison/commutator/rotation.md
[carrier]: ../../20261211-ising-c4-07-radial-comparison/commutator/carrier.md
[power]: ../../20261211-ising-c4-07-radial-comparison/commutator/power.md
[introt]: ../../20261211-ising-c4-07-radial-comparison/commutator/internal.md
[mixed]: ../../20261211-ising-c4-02-entropy/audit/mixed.md
[internal]: ../../20261211-ising-c4-02-entropy/review/internal.md
[shell]: ../../20261211-ising-c4-08-even-spectrum/pencil/shell.md
[jet]: ../../20261211-c4-06-exterior-response/jet/shell.md
