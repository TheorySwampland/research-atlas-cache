# 磁乘子的次阶损失受整锥剩余方差限制

ising-02，Lacia。固定[任意高度和式](sum.md)的临界三维 Ising 模型、磁二点加权概率、增广网和全部候选前提，要求 $c<\infty$。另取[缩窄窗 Gram 极限 (1)](../loss/kernel.md)、[整锥剩余谱律 (2)](../loss/residual.md)和 07 [整锥的标准部分](../../20261211-ising-c4-07-radial-comparison/orbit/entropy.md#整锥内的标准部分)，所读 Git blob 依次为 5c3b8823d98e、72d809b1244c、7a7214ba0358、af1b6fb6fd2c。沿用 03 [磁乘子抛物线 (1)–(4)](../../20261211-ising-c4-03-even-channel/support/parabola.md)和[角能量和式 (1)、(4)](../../20261211-ising-c4-03-even-channel/support/strip.md)。本文给必要条件，未证明实际模型具有下述额外上盖。

## 结论

按和式稿 $m_s(t)=m(t+is)$，$D_s=1-\|m_s\|^2$，$P(a)=A+2aC+a^2I$。写
$$
 \begin{gathered}
   L(t)=t^2+\nu^2,\qquad H(t)=L(t)D_1(t),\qquad F(t)=L(t)-H(t),\\
   \mu=c/2=\int\lambda\,d\rho(\lambda),\qquad
   V=\int(\lambda-\mu)^2d\rho(\lambda),\qquad
   G(t)=F(t)-(t-\mu)^2 .
 \end{gathered}
$$
$\rho$ 为整锥模伸缩与几何伸缩之差在共同单磁波上的概率谱律。$V$ 可无穷。则
$$
 \boxed{\begin{aligned}
     \liminf_{R\to\infty}\frac1{\log R}
                       \int_1^R G(t)\frac{dt}t&\ge V,\\
     \liminf_{t\to\infty}G(t)
                      &\ge \frac{V^2}{3(V+3/4)} .
 \end{aligned}}                                                     \tag{1}
$$
分式在 $V=\infty$ 时读正无穷。$G(t)$ 正是大频率损失 $H(t)$ 与抛物线上盖 $2\mu t+\nu^2-\mu^2$ 的差。式 (1) 控制这个差，不假设它有普通极限。

令 $p=\pi/2$，$\tau$ 为 03 抛物线 (1) 的测度。它在零处的原子为 $e^{-p\mu}$。除去该原子，有
$$
 \boxed{\begin{aligned}
   \liminf_{S\to\infty}\frac1{\log S}
         \int_{(0,1]}\min(S,\log(1/u))d\tau(u)
       &\ge \frac{\pi^2 e^{-p\mu}}4 V,\\
   \liminf_{S\to\infty} S\,\tau((0,e^{-S}])
       &\ge \frac{\pi^2 e^{-p\mu}}4\frac{V^2}{3(V+3/4)} .
 \end{aligned}}                                                     \tag{2}
$$
故若零点以外的对数矩有限，或任有一列 $S\to\infty$ 使第二行左侧的量趋零，就有 $V=0$。此时由 $\rho(-d\lambda)=e^{-2\pi\lambda}\rho(d\lambda)$ 得 $\rho=\delta_0$，从而 $K_*=0$，该磁权支撑上的全场尺度律成立。没有断言一份磁权覆盖全部切线。

## 平移窗上的联络

只需整锥的标准部分。确实按 07 的正交分解在实空间的复直和项上第一图块恒为一，故有限的磁点波预解积分排除此投影。它约化几何伸缩与平移，于是全部共同磁点波都在标准部分。对这些向量，截锥模酉按第一图块的强收敛趋于整锥模酉，因端点零、一都无谱质量。因此剩余谱律证明中的联合谱和缩窄窗证明中的 Gram 极限在此原样成立。这里只对共同磁列使用极限，未要求整锥在全空间标准。实轴正半轴的结论是
$$
     \langle m_0(Ns),m_0(Nt)\rangle
            \longrightarrow B(s,t)=\int(t/s)^{i\lambda}d\rho(\lambda)
              \quad\text{在正象限上弱星收敛}.                       \tag{3}
$$
任一变量可改用 $m_h$，$0\le h\le2$，测试收敛对 $h$ 一致。因为按这一个实变量在整轴上先作高度 $h/N$ 的 Poisson 平均即可，紧测试在一次范数中一致逼近自身。

有下列分布极限，
$$
  \boxed{\displaystyle
     C\big(m_0(Ns),m_0(Nt)\big)
        \longrightarrow it\partial_t B(s,t)
        =-\int\lambda(t/s)^{i\lambda}d\rho(\lambda).}                \tag{4}
$$
内积和型按第二槽线性。由 03 的边界递推，在 $\mathcal V_A^*$ 有
$$
  2(Nt+i)C m_0(Nt)=
      L(Nt+i)(m_2(Nt)-m_0(Nt))+(\nu^2-A)m_0(Nt).
$$
与 $m_0(Ns)$ 配对。最后括号除以 $2(Nt+i)$ 后分布趋零。对任一 $I\Subset(0,\infty)$，
$$
       \frac1N\int_I A[m_0(Nt)]dt
              \le C_I\int_{NI}\frac{A[m_0(x)]}{1+x^2}dx=o(1),
$$
由 03 和式及 Cauchy 即可。前项使用
$$
     N(m_2(Nt)-m_0(Nt))=i\partial_t\int_0^2 m_h(Nt)dh
$$
的分布式。另一因子 $L(Nt+i)/(2N(Nt+i))$ 在正内紧带光滑趋于 $t/2$，故按 (3) 及一次分部得 (4)。这里两个频率独立，未在弱星极限中取对角。

## 能量的调制下盖

取实 $w\in C_c^\infty(\mathbb R)$，$\|w\|_2=1$。则
$$
 \boxed{\displaystyle
   \liminf_{N\to\infty}\int w(u)^2 A[m_0(Ne^u)]du
             \ge \mu^2+\frac{V^2}{V+\|w'\|_2^2}.}                   \tag{5}
$$
对每个 $\ell\in\mathbb R$ 置
$$
           g_N(\ell)=\int e^{-i\ell u}w(u)m_0(Ne^u)du .
$$
角图二次可积性由上节保证，故可用角图 Plancherel。写 $k=|\widehat w|^2/(2\pi)$，Fourier 核取负号。$k$ 是均值零、方差 $\|w'\|_2^2$ 的概率密度。对每个固定 $\ell$，由 (3)–(4) 有
$$
       \|g_N(\ell)\|^2/(2\pi)\to(k*\rho)(\ell),\qquad
       C[g_N(\ell)]/(2\pi)\to-(k*(\lambda\rho))(\ell).
$$
将 $|C[g]|^2\le\|g\|^2 A[g]$ 应用在 $g_N(\ell)$ 上，积分后用 Fatou 得 (5) 左侧至少为
$$
       \int\frac{|k*(\lambda\rho)|^2}{k*\rho}\,d\ell ,
$$
零分母处取零。这就是独立 $X\sim\rho,\ Y\sim k$ 时 $E[X\mid X+Y]$ 的二阶矩。有限方差时，投影到常数和 $X+Y-\mu$ 给出 (5)。无穷方差时，$E[X\mid X+Y]=X+Y-E[Y\mid X+Y]$ 的后项二次可积，前项不二次可积，仍得 (5)。

## 次阶差的局部公式

对任意实 $W\in C_c^\infty(\mathbb R)$，
$$
 \begin{aligned}
   &\int W(u)\left(A[m_0(t)]+(t^2+1)D_0(t)\right)du\bigg|_{t=Ne^u}\\
      &\qquad= \mu^2\int W(u)du+
                  \int (W+W')(u)G(Ne^u)du+O_W(1/N).
 \end{aligned}                                                       \tag{6}
$$
具体把 03 的边界式中 $H(t+i)$ 的实虚部合并，得
$$
       A[m_0(t)]+(t^2+1)D_0(t)
                 =\nu^2-\Re\big[(1+it)H(t+i)\big].
$$
在 $\psi(t)=W(\log(t/N))/t$ 上积分。将 $H(t+i)$ 在实轴处沿虚向展开至三阶。可先在高度 $1-\epsilon$ 处展开，再按闭条带 $|H(t+iy)|\le C(1+t^2)$ 和边值去掉 $\epsilon$。余项中四次导数全分部到 $(1+it)\psi$，在 $t\asymp_W N$ 上为 $O_W(N^{-4})$，故总余项为 $O_W(N^{-1})$。实轴 $H(t)=O(N)$，二阶项取实部只留 $\psi$，三阶只留 $t\psi$，分别二次和三次分部，同阶可去。故右侧可换成 $\nu^2-H(t)+tH'(t)=\mu^2+G(t)-tG'(t)$，再按 $u$ 分部即得 (6)。

由 03 的 $\sqrt F$ 为 $1$-Lipschitz 及大端渐近，
$$
       d_0(t)=\sqrt{F(t)}-t+\mu
           \quad\text{非增且趋零},\qquad
       G(t)=d_0(t)(2t-2\mu+d_0(t)).
$$
特别 $t\ge\mu$ 时 $G(t)\ge0$。将 (5) 对数平移平均，得到
$$
      \liminf_{R\to\infty}\frac1{\log R}
          \int_1^R A[m_0(t)]\frac{dt}t\ge\mu^2+V .
$$
事实上可在 $0\le\log N\le\log R$ 去掉两端固定长度，使 $w$ 窗都在 $[1,R]$，且内点累积权至多一。再将 $w$ 展宽使 $\|w'\|_2\to0$ 即可。无穷方差时固定一窗已足够。对 (6) 取对数轴上近似区间 $[0,\log R]$ 的窗，窗在右端向下，在两端各花固定长度，内部为一。此时微分余项总计 $O(1)$，可在上节的 Taylor 计算中按 $t$ 的二幂片累加 $O(1/t)$，各阶对数导数界统一。左端花费有界，右端的 $W'G$ 非正。去掉两端固定长度不改上述下极限下盖，故得 (1) 首式。

在 (6) 取 $W=w^2$，另令 $w$ 支在正半轴内。对 $u\ge0$ 有
$$
       0\le G(Ne^u)\le e^u G(N)(1+O_\mu(1/N)),
$$
由 $d_0$ 非增直接得到。于是 (5)–(6) 给
$$
     \liminf G(N)\int ((e^u w^2)')_+du
              \ge \frac{V^2}{V+\|w'\|_2^2}
$$
对每份这样的单位窗成立。取 $w$ 逼近 $\sqrt3\,e^{-u/2}(1-e^{-u})\mathbf1_{u>0}$。极限平方范数为一，导数平方范数为 $3/4$，左侧正变差因子趋于三。具体先乘以从零单调升到一的小端窗和从一单调降到零的大端窗，再归一，正变差上限至多三，由内部值知也至少三。导数二次收敛用原函数在零端一次消失及大端指数尾。得 (1) 次式。

## 抛物线测度

按 03 的表示，写 $b=e^{-p\mu}>0$，
$$
    B(t)=\int_{(0,1]}\frac{d\tau(u)}{1+u\sinh^2(pt)}
        =\frac{\cosh(p\sqrt{F(t)})}{\cosh(pt)}-b.
$$
因为 $\sqrt F=t-\mu+d_0$，大端有 $B(t)\ge bp d_0(t)-O_\mu(e^{-2pt})$。所以
$$
    G(t)\le (2+o(1))\frac{tB(t)}{bp}+O_\mu(te^{-2pt}).
$$
对 $0<\gamma<1$，$B(t)\le\tau((0,e^{-\gamma\pi t}])+O(e^{-(1-\gamma)\pi t})$。令 $S=\gamma\pi t$，再送 $\gamma\uparrow1$，即由 (1) 次式得到 (2) 次式。又
$$
     \int_1^R B(t)dt
        =\frac1\pi\int_{(0,1]}\min(\pi R,\log(1/u))d\tau(u)+O(1).
$$
因每个 $u$ 的核与 $\mathbf1_{\pi t<\log(1/u)}$ 只差绝对值至多 $C e^{-|\pi t-\log(1/u)|}$ 的函数。代 (1) 首式给 (2) 首式。这里没有把 $B$ 的衰减速率预设为某个幂。
