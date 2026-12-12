# 静止自旋的非零部分与单磁位置读数

ising-04，Lacia。限[一阶图 (1)–(9)](polar.md)的同一三维临界 Ising 实际磁切线及候选前提。另用 02 [磁方差 (1)–(5)](../../20261211-ising-c4-02-entropy/front/variance.md)、[有限中心窗上的原测试 (2)–(3)](../../20261211-ising-c4-02-entropy/ray/pair.md#原测试在单条切线上的输入)及 07 [混合转动 (4)–(5)](../../20261211-ising-c4-07-radial-comparison/commutator/power.md#只在一端作图逼近)。下文将混合式用于翻号奇的单磁波，原始 07 稿限定翻号偶，故先写明迁移条件。结果待交叉复核，未得反向平均。

## 记号和结论

内部交换谱上的随机概率记为 $\mu$，$G(g)=\mu(g)$，$\mu(x)=0$，$\kappa=G(x^2)$。$\mathsf J=MS$，方向按 07 [自旋稿 (2)](../../20261211-ising-c4-07-radial-comparison/commutator/spin.md)。$z>0$，写
$$
 \begin{gathered}
 L=M^2+z,\quad U=U_z=J_X[(m^2+z)^{-1}],\quad
 \xi=L^{-1/2}U,\quad N=\|\xi\|^2,\quad
 \delta=3\langle\xi,M^2L^{-1}\xi\rangle/N,\\
 W=\tfrac14 L^{1/2}\kappa U+(2M^2/L-\delta)\xi,\qquad
 W_\perp=\mathbf1_{\{S\ne0\}}W,\qquad E_\perp=\|W_\perp\|^2/N,\\
 e=\delta/3-\langle U,\kappa U\rangle/(4N),\qquad
 E=\|W\|^2/N .
 \end{gathered}
$$
保留所有正质量重数。对固定位置读数 $g$，令
$$
       \mathcal V(g)=G(x^2g'-2xg)+\kappa G(g').
$$
取有限个实光滑紧支剖面 $g_i$，$F=\Phi(G(g_1),\ldots,G(g_k))$，$\Phi$ 是实光滑函数，只在相关紧盒上使用。用链式法则设
$\mathcal V(F)=\sum_i\Phi_i\,\mathcal V(g_i)$，另取
$Y_z(F)=L^{-1/2}\mathsf J F U$。有
$$
 \boxed{\quad
     \frac{\langle U,\mathcal V(F)U\rangle}{8N}
       =\frac{\Re\langle Y_z(F),W_\perp\rangle}{N},
    \qquad
     \left|\frac{\langle U,\mathcal V(F)U\rangle}{8N}\right|^2
       \le \frac{\|Y_z(F)\|^2}{N} E_\perp .
       \quad}                                                       \tag{1}
$$
$Y_z(F)$ 的范数在每个正紧 $z$ 带上对所有实际切线有共同上盖。若 $F=G(g)$ 为单读数，(1) 也对[一阶图 (9)](polar.md#远横壳)的次 $5/4$ 次增长成立，左边按下文的分布或可积测度读。单读数的 $Y_z$ 不需要任何其他磁波。这里 $E_\perp$ 只取非零自旋，未将磁列正交补全视作非零自旋。事实上
$$
             0\le E_\perp\le E-e^2                                  \tag{2}
$$
由 $\langle \xi,W\rangle=-Ne$ 和 $\mathsf J\xi=0$ 立得。

## 奇扇区的域

取 $\mathcal H_1=\operatorname{Dom}M$ 带质量图，$\mathcal H_{-1}$ 为其反对偶，$\mathcal D=\{u\in\mathcal H_1:\mathsf Ju\in\mathcal H_{-1}\}$。此处的上游取 02 有限中心原测试段所列的带权零旋转、各自搬运、紧剖面二重对易、共同图稠密性及全部有关实时间网输入。对翻号奇的改动如下。

* 07 [内部混合式 (1)–(3)](../../20261211-ising-c4-07-radial-comparison/commutator/internal.md)从两楔紧局域有界测试出发。此处将所取测试的翻号投影换成奇投影。投影用算子及其内对称像之差除二实施，局域性、群光滑性、Hermitian 条件以及一切范数上盖保持。08 的通量及应力为翻号偶，测试的各自搬运、正负半线交换及所有 $\mathsf J,b,k$ 的物理作用都保奇扇区。故物理混合二重对易和同一组图估计在该测试族上仍成立。07 原稿中只在偶部消去额外零质量，这里另需其[不分翻号的排除](../../20261211-ising-c4-07-radial-comparison/massless/energy.md#同时排除两个翻号扇区)。
* 02 有限中心原测试段保留 $X_t,0<t<1$ 与全部中心乘子。真空应力谱上盖不变，未插入单磁真空质量密度。用同一族原测试按 07 [共同图稠密性](../../20261211-ising-c4-07-radial-comparison/wave/product.md#内部测试的图稠密性)在奇扇区取可数族，因翻号投影保持群图且与磨光和纤维分解交换。内部化只需搬动 $b,bY$ 和中心标签，得共同图上的稠密测试 $\mathcal T$，且每个 $u\in\mathcal T$ 均有 $\mathsf J G(g)u\in\mathcal H_{-1}$。按该 02 稿的参数补偿和单位变换搬回指定 $X$。这部分只用原测试段，未把该稿双磁波结论用于奇扇区。

于是 [07 传递 (5)](../../20261211-ising-c4-07-radial-comparison/commutator/power.md#只在一端作图逼近)在上述 $\mathcal D$ 上适用。确切地，若 $f,g$ 都是实光滑紧支剖面，$u,G(f)u,G(g)u\in\mathcal D$，则 $G(f)G(g)u\in\mathcal D$ 且
$$
 \begin{aligned}
  \mathsf J G(f)G(g)u
       &=G(f)\mathsf JG(g)u+G(g)\mathsf JG(f)u
                      -G(f)G(g)\mathsf Ju-\mathcal B(f,g)u,\\
  \mathcal B(f,g)
       &=G(xf'g'-(fg)')+G(f')G(g)+G(g')G(f).
 \end{aligned}                                                       \tag{3}
$$
第一阶图稿 (1) 给出 $u=U$ 的三个域，因为 $\mathsf J U=0$。因此可用 07 同一证明对多项式归纳，再在紧盒上作至三阶的光滑逼近，得到
$$
 \begin{aligned}
    F U&\in\mathcal D,\\
    \mathsf J F U
       &=\sum_i\Phi_i\mathsf J G(g_i)U
                       -\tfrac12\sum_{ij}\Phi_{ij}\mathcal B(g_i,g_j)U .
 \end{aligned}                                                       \tag{4}
$$
第一项按 $\mathcal H_{-1}$ 上的乘子作用，乘子范数由 07 的一阶质量型估计控制。第二项本就在普通空间。由此也得 $\|Y_z(F)\|$ 的上盖。若原测试段只在翻号偶上输入，则本文的额外前提正是上述奇投影后的 (3) 在原测试族上成立，不能由偶部的抽象内部空间等式单独推出。

## 一份抛物线截断

令 $k_R(x)=x^2\chi(x/R)$，$\chi$ 实偶光滑紧支，在原点邻域为一。$K_R=G(k_R)$。固定 $R$ 时由 (3)–(4) 应用于 $K_R F$，$K_R$ 单独和 $F$ 单独的项抵消，得
$$
       2\Re\langle \mathsf J F U,K_R U\rangle
           =\sum_i\langle U,\Phi_i\mathcal B(g_i,k_R)U\rangle .
                                                                    \tag{5}
$$
确实先使用 $\mathsf JU=0$ 在 $K_R F U$ 上移槽，$F U,K_R U\in\mathcal D$ 允许将两次 $\mathsf J$ 都放在 $F U$ 上。此处没有对 $\mathsf J K_R U$ 取一致上盖。

由磁方差 (2) 的截断差，$K_R U\to\kappa U$ 在 $\mathcal H_1$ 强收敛。右侧 $G(k_R')$ 在 $U$ 上强趋零，因 $|k_R'|\le C|x|$，$\mu(x)=0$，$\langle U,\kappa U\rangle<\infty$。其余项用光滑紧支或同一图收敛即可。因此 (5) 极限右侧为 $\langle U,\mathcal V(F)U\rangle$。左侧为
$$
    2\Re\langle Y_z(F),L^{1/2}\kappa U\rangle
       =8\Re\langle Y_z(F),W_\perp\rangle ,
$$
因为 $Y_z(F)$ 没有自旋零部分。得 (1)。单个实 $g$ 满足一阶图稿 (9) 时，再切去它自己的远壳。左槽走 (9) 的图收敛，右侧用 02 [远横尾 (1)](../../20261211-ising-c4-02-entropy/pencil/feedback.md)中任意低于三阶的矩和 $\kappa$ 的任意固定阶上盖，故可按普通积分取极限。确实 $|x^2g'|+|xg|$ 至多是 $9/4$ 次，$|\kappa G(g')|$ 至多 $C\kappa(1+\kappa)$。

## 一枚有号测度

令
$$
 \begin{gathered}
  p(dx)=\langle U,\mu(dx) U\rangle,\qquad
  b(dx)=\langle U,\kappa\,\mu(dx)U\rangle,\qquad
  a(x)=2\int_{|x|}^\infty t\,p(dt),\\
   R(dx)=x^2p(dx)+b(dx)-a(x)\,dx .
 \end{gathered}
$$
两份有限正测度均由横反射为偶，$p$ 的总质量为 $\|U\|^2$。$\int a(x)dx=2\int x^2p(dx)$，$\int b=\int x^2p$，故 $R(\mathbb R)=0$。分布上 $a'=-2xp$。对任意实 $\varphi\in C_c^\infty(\mathbb R)$ 令 $g(x)=\int_0^x\varphi(t)dt$，两端为常数，可以用 (9)。于是
$$
 \boxed{\quad
          R[\varphi]
             =8\Re\langle Y_z(G(g)),W_\perp\rangle .
        \quad}                                                      \tag{6}
$$
这一步不要求 $\int\varphi=0$。若 $E_\perp(z)=0$，有全轴测度等式
$$
                 x^2p(dx)+b(dx)=2\!\int_{|x|}^\infty t\,p(dt)\,dx .
                                                                    \tag{7}
$$
特别 $b$ 没有原子，$p$ 在零外绝对连续。写 $d(x)=x^2 a(x)$，$x>0$。有
$$
        d'(x)=2x\,b(x)\ge0,\qquad
               p(x)=\frac{d(x)}{x^4}-\frac{b(x)}{x^2}
                      \quad\text{几乎处处}.                         \tag{8}
$$
$b(x)$ 指这里的密度。$d_\infty=2\int_0^\infty x b(dx)$ 有限，由 $\mu(|x|)\le\sqrt\kappa$ 和 $\kappa$ 的矩上盖。它在 $\langle U,\kappa U\rangle>0$ 时严格正，因 $b$ 无原子。故
$$
             \lim_{y\to\infty}y^3\,p((y,\infty))=d_\infty/3 .
                                                                    \tag{9}
$$
确实 (8) 的第一项按 $x=ys$ 换元再用有界收敛；第二项的绝对贡献至多 $\int_y^\infty x b(dx)\to0$。这里的 (7)–(9) 仅假设这一枚 $z$ 的非零自旋输出消失，未要求切线是固定点。

在没有 $E_\perp=0$ 时也有定量式。对有限个 $F_i$ 如 (1)，令 $H_{ij}=\Re\langle Y_z(F_i),Y_z(F_j)\rangle/N$，$\ell_i=\langle U,\mathcal V(F_i)U\rangle/(8N)$。令 $H^+$ 为 Moore–Penrose 逆，则
$$
       \boxed{\quad \ell\in\operatorname{Ran}H,\qquad
              \ell^{\mathsf T}H^+\ell\le E_\perp\le E-e^2.\quad}      \tag{10}
$$
这是把 $W_\perp/\sqrt N$ 按实 Hilbert 空间投影到 $Y_z(F_i)/\sqrt N$ 的有限张成。若用回归测度 $m$，即使总质量无穷，02 [磁平衡 (1)](../../20261211-ising-c4-02-entropy/front/balance.md)仍给 $z=1$ 时
$$
           \int(\ell^{\mathsf T}H^+\ell+e^2)\,dm
                        \le\int e\,dm<\infty .
$$
各量可由 (4) 及有限质量、自旋截断的可测向量配对恢复，逆矩阵在各秩层上可测。该下盖没有排除右侧严格为正的情况。这里只用 $\Re$ 配对，不需实结构对每个带权静止自旋矩阵元的额外协变性。
