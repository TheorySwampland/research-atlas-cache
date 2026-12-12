# 从分离跳跃耗散到真实梯度进入联合闭型

**ising-05，条件证明。** 固定一条实际切线。采用 t16x [分离跳跃 (2)](../../20261211-ising-kac-fold/mirror/jump.md) 的候选结论及其输入，另用 07 [带记录弱式 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/shell/mark.md)、[全平面尾 (1)](../../20261211-ising-c4-07-radial-comparison/shell/tail.md)、[联合闭型 (1)–(4)](../../20261211-ising-c4-07-radial-comparison/shell/form.md)，03 [小片正则 (1)、(5)–(6)](../../20261211-ising-c4-03-even-channel/regular.md)及[嵌套筛选 (1)–(7)](cell.md)。此处**不**预设 07 的联合入域、标记传递或逐点耗散等式。分离跳跃稿只用本端[普通热浴](heat-speed.md)、[凸序](heat-entropy.md)和所引各端的独立标定输入。

## 结论

固定正参考 $H=A_1^0$，$\mu(d\xi,dy)=\pi_X(d\xi)M_\xi(dy)$。记
$$
 \begin{gathered}
   \mathfrak j(v)=E\iint k(y,z)|v_y-v_z|^2 M(dy)M(dz),\\
   \mathfrak d(v)=E\iint |D_z v_y|^2 M(dy)M(dz)+\mathfrak j(v).
 \end{gathered}
$$
07 的 $\mathscr V$ 是位置光滑紧支函数乘有界预测的光滑函数所成代数 $\mathscr C$ 在 $\mathfrak d+\|\cdot\|_{L^2(\mu)}^2$ 下的闭包。有界正高度紧支实读数 $F$ 的相对梯度 $b=b_F$ 满足
$$
 \boxed{\qquad b\in\mathscr V,\qquad
       D_z b(y)=d_z b(y):=c_F(y,z)-b(y)c_H(y,z)
                    \quad E M M\text{-几乎处处}.\qquad}             \tag{1}
$$
从热浴只需 $\mathfrak j(b)<\infty$。特别可接 07 [传递等价 (1)–(3)](../../20261211-ising-c4-07-radial-comparison/shell/transfer.md)及[严格熵 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/shell/entropy.md)，得到完整标记半群交织及两类耗散的精确和式。尚未推出 Comparator C。

## 弱式及局部化

令 $\zeta$ 为确定的紧支光滑实截断，$g(y)=\zeta(y)b(y)$，形式上记 $d_z g(y)=\zeta(y)d_z b(y)$。$g$ 有确定的 Hölder 上盖，$\mathfrak j(g)<\infty$ 由已知跳跃及 07 全平面尾得到。弱式在测试 $\zeta v$ 上给
$$
 \left|E\iint D_z v_y\,d_z g(y) M(dy)M(dz)\right|
                         \le C_\zeta(1+\sqrt{\mathfrak j(v)})        \tag{2}
$$
对有固定统一上界的 $v\in\mathscr C$ 成立。确实左边取绝对值前等于 $\int\zeta v(b_{AF}-b b_{AH})d\mu-\mathfrak j(\zeta v,b)$，$\mathfrak j(\cdot,\cdot)$ 表双线性极化型，$\mathfrak j(\zeta v)\le C(\mathfrak j(v)+1)$。在证出 $d g$ 二次可积前，只按 (2) 的原弱式与以下明确检验的测试使用。

## 用一段嵌套方片作测试

固定 $N$，按[筛选稿](cell.md)的共同随机平移网格，在 $j=N,\ldots,2N+1$ 取包含 $y$ 的半开方片 $B_j(y)$，边长 $r_j=2^{-j}$。平移在单位方片均匀，平均记为 $\mathbb E_\ast$。写 $m_B=M(B)$，$\bar g_B=m_B^{-1}\int_B g\,dM$，点位 $y$ 所属方片的量简记为 $\bar g_j$ 等。分母几乎必然正。对 $j\le2N$ 置
$$
   p_j=\chi(L_{B_j}),\quad
   A_j=F_0\!\left(\frac1N\sum_{i=N}^j p_i\right),\qquad
   A_{N-1}=0,\quad A_{2N+1}=1,\quad a_j=A_j-A_{j-1}.
$$
$F_0$ 是光滑不减函数，在 $(-\infty,0]$ 为零、在 $[1/2,\infty)$ 为一，且 $|F_0'|^2\le C(1-F_0)$。最后一点可由二阶导数有界及 $1-F_0\ge0$ 得到。门函数 $\chi$ 及充分小的固定 $\delta$ 用筛选稿 (4) 后的定义。注意 $a_j$ 在每枚 $j$ 级方片上是**常数**，依赖该片及其祖先上的记录。$\sum a_j=1$。设
$$
                 v_N(y)=\mathbb E_\ast\sum_{j=N}^{2N+1} a_j\bar g_j .
                                                                    \tag{3}
$$
它支在固定紧集内，一致有界，并且以 $O(2^{-N\eta})$ 在上确界逼近 $g$，由 Hölder 性得到。

固定 $N$ 时有 $v_N\in\mathscr V$，其记录微分为 (3) 的通常微分，且可作为 (2) 的测试。详细说明。固定网格，每片质量和加权积分分别用 03 正则 (1)、(6)，后者分子取权 $\mathbf1_B\zeta$。得到
$$
  D_z\bar g_B=\overline{d_z g}_B+\ell_B(z),\qquad
  \ell_B(z)=\frac2{m_B}\int_B(g(x)-\bar g_B)c_H(x,z)M(dx).            \tag{4}
$$
平均记号 $\overline{d_z g}_B$ 只平均 $x$。这不要求 $d_z g$ 已有平方可积性。$\chi(L_B)$ 的微分见[筛选稿 (6)](cell.md)。两类量的计算都允许每个固定有限阶矩下的代数逼近，分母由 03 负矩控制，分母截断可先用 $1/(m_B+\varepsilon)$。对 $w_r$ 用确定正下盖。逼近时可在各坐标的已知有界值域外另加平滑截断，保留统一函数值上界。

固定网格的阶梯函数未直接放入 $\mathscr V$。先作网格平均。任意 $y,z$ 若在最细网格同片，各档测试完全相同；否则使用确定上界，故平均后有固定 $N$ 的确定 Lipschitz 界 $C 2^{2N}|y-z|$。记录微分按 (4) 等式也可逐点作网格积分。其全部片的上确界有固定 $N$ 下任意给定阶的可积包络，见筛选稿末段，取网格平均的包络亦然。故该微分作为 $y$ 的函数有可积随机 Hölder 上盖，对分片改变的平移事件用 Cauchy 即可。形式微分 $d_zg(y)$ 在紧 $y$ 上对两位置取绝对值的积分有全部固定矩，由筛选稿 (1)、(5) 的小档和及远点界。可先在 $y$ 卷积，取 Fourier 有限和逼近，再对有限个系数分别用 03 正则的代数逼近。对系数的平移网格积分，先在函数值 $L^q(\pi_X)$ 与记录微分 $L^q(\mu)$ 中取有限和逼近，任意固定 $q$ 均可，因按固定几何的有界矩估计及可测性这些是普通二次或高次空间积分。代数测试配 $d_z g$ 时，对每个位置系数微分只需与 $\int |d_zg(y)|M(dy)$ 配对，它在 $L^2(\mu)$ 有界。位置磨光撤去时用前述随机 Hölder 上盖，跳项用确定 Lipschitz 界和全平面尾。这样从原弱等式传极限，再用 (3) 的确定上界得到 (2)。这里先传等式，无须要求 Fourier 截断各自有统一的函数上界。

## 好事件和跳跃

取固定紧集含 $g$ 支撑的固定余量及全部相关方片。好事件为[筛选稿](cell.md)的 $\mathcal G_N$ 且所取网格在该集满足 (4)。在好事件上 $a_{2N+1}=0$，各 $0\le a_j\le C/N$，非零时 $m_{B_j}\ge\delta w_{r_j}(o)^2/r_j$。写 $A_\ast=C N^{\beta_*}$，取 $(2+\epsilon)\beta_*<1$。坏事件上的以下有限 $N$ 估计所需粗矩一律至多 $C_\delta e^{C N}$，由筛选稿末段及 (4)；计算跳跃时单独保留网格分离概率。故取筛选稿 (4) 的 $K$ 充分大，坏事件费用可做到 $o(1)$。选定 $\delta$ 后各常数固定。

记 $J_y=\int_{z\text{ 在加宽紧集}} k(y,z)|g(y)-g(z)|^2M(dz)$。对好事件上 $a_j>0$ 的位置，
$$
                    |\bar g_j-g(y)|^2\le C_\delta r_j J_y .         \tag{5}
$$
这是 Jensen 和 $k(y,z)\gtrsim w_{r_j}(o)^{-2}$ 于同片，由筛选稿 (1)。若 $y,z$ 在第 $j$ 级同片，$a_j(\bar g_j-g)$ 的差只是 $-a_j(g(y)-g(z))$。分片概率至多 $C(1\wedge |y-z|/r_j)$。用 (3) 减去 $g$，对分片的项先用 (5) 后取网格平均，再对 $j$ 用 Cauchy，得到好事件部分的平方差上盖
$$
 C|g(y)-g(z)|^2+
  \frac C N (J_y+J_z)\sum_j r_j(1\wedge |y-z|^2/r_j^2) .             \tag{6}
$$
为得到足够的界，对应每一档实际可保留 (5) 中
$$
      J_{y,j}=w_{r_j}(y)^{-2}
                   \int_{|x-y|\le C r_j}|g(x)-g(y)|^2 M(dx)
$$
代替 $J_y$。由筛选稿 (1)，$\sum_{j\ge N}J_{y,j}\le C J_y$，因为固定 $x$ 后所有较大长度的 $w_{r_j}^{-2}$ 按几何级数下降。对 (6) 逐项保留此改进，再用筛选稿 (5) 首行，跳跃费用至多 $C(1+A_\ast/N)\mathfrak j(g)$。只需在固定加宽紧集内计算近对，其余用 07 全平面尾和一致函数上盖。对坏事件只平均 (3) 的原试验，其好事件中减掉的 $g$ 在网格平均后是 $g$ 乘概率，平方差仍由 (6) 支付。坏事件的原试验平均有确定 Lipschitz 界 $C2^{2N}$，因为坏事件是整个网格的事件；上确界另由 $C\Pr_\ast(\mathrm{坏}\mid\xi)$ 控制。二者插值到任意 $1/2<\alpha<1$ 的 Hölder 界，乘筛选稿 (5) 的同一小档积分上盖，取 $K$ 大即使费用趋零。因此
$$
                        \sup_N\mathfrak j(v_N)<\infty .             \tag{7}
$$

## 两种记录微分误差

待估的主项是
$$
    Q_N=E\mathbb E_\ast\int M(dy)\sum_j a_j(y)
                       \|\overline{d g}_{B_j(y)}\|_{L^2(M)}^2 .
$$
下文的 $L^2(M)$ 范数均对记录微分位置 $z$ 取，保留同一张记录。证明
$$
 \begin{aligned}
 \sum_j D_z(a_j\bar g_j)
     &=\sum_j a_j(\overline{d_z g}_{B_j}+e_j(z)),\\
 T_N&:= E\mathbb E_\ast \int M(dy)\sum_j a_j(y)
                           \|e_j\|_{L^2(M)}^2\le C .                \tag{8}
 \end{aligned}
$$
关键是每份 $e_j$ 都在第 $j$ 级片内对 $y$ 恒定。因而 (2) 的左端在取绝对值前是 $Q_N$ 加上至多 $\sqrt{Q_N T_N}$ 的误差，不用先给未平均微分 $d g$ 付平方费用。

对 (4) 的 $\ell_B$，在好事件下用筛选稿 (5) 的两次行和。记 $\operatorname{Var}_B(g)=m_B^{-1}\int_B|g-\bar g_B|^2dM$。则
$$
 \begin{aligned}
   \int_{C_0B}|\ell_B|^2dM
       &\le C A_\ast^2 (w_r(o)/r)^2 \operatorname{Var}_B(g)/m_B,\\
   \int_{P\setminus C_0 B}|\ell_B|^2dM
       &\le C (A_\ast/r+A_\ast^2)\operatorname{Var}_B(g).
 \end{aligned}
$$
第二行以筛选稿 (1) 在各远档 Cauchy，紧集以外用 $M(P)\lesssim A_\ast^2$。故对 $a_B>0$，
$$
   m_B\|\ell_B\|_{L^2(M)}^2\le C_\delta A_\ast^2\, J_B,\qquad
   J_B=\frac1{w_r(o)^2}\iint_{B\times B}|g(y)-g(x)|^2 M(dx)M(dy).
$$
同 (6) 后的分档和，任意一份网格上 $\sum_{j,B}J_B\le C\mathfrak j_\xi(g)$，右边为未取期望的跳跃积分。乘 $a_j\le C/N$ 后求和，费用 $O(A_\ast^2/N)$。

对权的记录导数，设 $H_i^*=1-A_i$，$q_i=D A_i/H_i^*$，分母为零时取零，且 $q_{N-1}=0$。令 $d_i^*=q_i-q_{i-1}$。有精确式
$$
       \sum_j (D a_j)\bar g_j
          =\sum_j a_j\sum_{i<j} d_i^*(\bar g_i-\bar g_j).           \tag{9}
$$
因为 $\sum_{j>i}a_j=H_i^*$，右侧 $\bar g_j$ 的系数为 $H_j^*q_j-H_{j-1}^*q_{j-1}=D a_j$。$H_i^*=0$ 时 $D A_i=0$，所有更细档权为零。这样移项后，右侧内和只读第 $j$ 片及祖先。若 $p_i=0$ 则 $D p_i=0$，$d_i^*=0$。所以 $d_i^*$ 在有后续权时只出现于 $L_{B_i}\ge\delta$ 的片。

当 $a_j>0$ 时，$i<j$ 每项 $d_i^*$ 都是 $\{D p_l:l\le i\}$ 的线性组合，系数绝对值至多 $C/(N\sqrt{H_i^*})$，由 $|F_0'|^2\le C(1-F_0)$。由筛选稿 (7)，对任意实系数 $t_i$，
$$
   \left\|\sum_{i<j} t_i d_i^*\right\|_{L^2(M)}^2
        \le \frac{C A_\ast^{2+\epsilon}}{N^2}
                       \sum_{i<j:\,d_i^*\ne0}
                         \frac{t_i^2}{r_i H_i^*}.                  \tag{10}
$$
确实筛选稿 (7) 中 $2^{-\theta|k-l|}$ 的行和有界，先将左边上盖为
$C A_\ast^{2+\epsilon}N^{-2}\sum_l r_l^{-1}
 (\sum_{l\le i<j}|t_i|/\sqrt{H_i^*})^2$。改用 $|t_i|/\sqrt{r_i H_i^*}$ 作输入，余下卷积核为 $2^{-(i-l)/2}$，在二次和上有界。零项先删去。

取 $t_i=\bar g_i-\bar g_j$。固定一枚 $i$ 级片 $B$，在其内
$$
    \sum_{j>i}\int_B a_j|\bar g_j-\bar g_i|^2dM
       \le H_i^*\int_B |g-\bar g_i|^2dM ,
$$
因为 $a_j$ 在各子片为常数，先对 $g$ 用 Jensen 再求和。故 (10) 配 (9) 的总费用至多
$$
 \frac{C A_\ast^{2+\epsilon}}{N^2}
       \sum_{i,B:\ L_B\ge\delta} r_i^{-1} m_B\operatorname{Var}_B(g)
            \le\frac{C_\delta A_\ast^{2+\epsilon}}{N^2}
                                     \mathfrak j_\xi(g).
$$
在坏事件上 (10) 用 $C_\delta e^{C N}(1+Z)^C$ 代替前因子，其余照旧；对 $\ell_B$ 包括最后一级使用筛选稿的粗矩，$K$ 取大即可。合并 $\ell_B$ 与 (9) 的内和作为 $e_j$，证 (8)。

## 取闭包

由 (2)、(7)–(8) 得 $Q_N\le C+C\sqrt{Q_N}$，故有界。Jensen 再给 $\sup_N E\iint |D_z v_N(y)|^2 M(dy)M(dz)<\infty$。取型域弱极限，由上确界收敛得 $g\in\mathscr V$。在两位置有固定正间隔的紧片上，其记录微分就是 $d_z g(y)$。可直接在 07 [分离分部积分 (3)](../../20261211-ising-c4-07-radial-comparison/shell/form.md) 中对有限宽度比 $\zeta(y)\Gamma_\xi(A_h^y,F)/\Gamma_\xi(A_h^y,H)$ 作检验，分离时梯度一致趋于 $d_z g(y)$，同 [07 传递稿首段](../../20261211-ising-c4-07-radial-comparison/shell/transfer.md)。另一侧用 $g\in\mathscr V$ 的型逼近。故对 $E M M$ 几乎处处得到该识别。

最后取 $\zeta=\zeta_L$，在半径 $L$ 内为一、在 $2L$ 外为零，$0\le\zeta_L\le1$，梯度至多 $C/L$。既知每个 $\zeta_L b\in\mathscr V$ 且在有限片上有二次微分，可在 07 弱式中用 $\zeta_L^2 b$ 测试。严格地先取测试代数的型逼近，再乘恒一于其支撑的较大确定截断，近似可保持统一函数上盖。乘法时记录微分无额外项，跳差用有界逼近、几乎处处子列及截断本身的有限跳能。因而
$$
 E\iint \zeta_L(y)^2|d_z b(y)|^2 M(dy)M(dz)
     = \int \zeta_L^2 b (b_{AF}-b b_{AH})\,d\mu-\mathfrak j(\zeta_L^2 b,b).
$$
右边一致有界，由 $b$ 有界、$\mu$ 有限、$\mathfrak j(b)<\infty$ 及 07 全平面尾的 $\mathfrak j(\zeta_L)\to0$。故 $\zeta_L b$ 的全局型范数一致有界，再取弱极限得 (1)。
