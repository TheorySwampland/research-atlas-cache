# 双磁波的有限质量与角位移

ising-02，Lacia。目标模型是三维最近邻、单位耦合、精确临界、零场、无限体积自由态。用[端点自旋谱](../front/mode.md)的候选前提和下文有限轨道窗的额外图输入，逐条实际磁切线 $X$ 工作。以下为条件推导，待独立复核。它把该稿 (7) 的内段检验送入正的有限质量比带，并允许在两端分配任意固定比例的横向调制。不要求 $X$ 伸缩不变。未得排除该带的上盖。

## 左端结论

对两端 $y<z$ 写 $r=z-y,\ \ell=Y-y,\ w=\ell/r$。取[端点稿 (1)–(4)](../front/mode.md)的 $b(v),b_h(v)$，$h$ 作用在 $\ell$，$\eta$ 为两端的光滑紧支测试。设 $\theta=2\beta-1\in(0,1/2)$，取 $0<\gamma<1/2-\theta$。若内段核 $\Lambda_{X,a}(r,\ell)$ 在 $0<\ell<r$ 的某点非零，则在该点取
$$
   m_*=\sqrt{\frac w{1-w}},\qquad
   s_*=\frac r2\sqrt{\frac w{1-w}} .
$$
取任意包含 $(m_*,s_*)$ 的开矩形 $U\Subset(0,\infty)^2$，$\chi$ 光滑紧支且在零附近为一。可取该点两端的任意小邻域中的 $\eta$，使
$$
 \boxed{\quad
    \liminf_{v\to\infty}
       \|\mathbf1_{\{(M/v,S/v)\in U\}}\,
                         b_{\chi(v^\gamma\,\cdot)}(v)\|>0 .\quad}    \tag{1}
$$
$M$ 是内部物理质量，$S$ 为使 $\mathscr R'(v)=iB_v\mathscr R(v)$ 的静止自旋，$J=MS,\ B_v=2J/(v^2+M^2)$。换轴酉 $\mathscr R(v)$ 翻转 $S$。端点稿的 $L_v=-B_v$。右端的检验由反射得到，未在 (1) 对 $v$ 取平均。

以下只用非零内段附近能选出[端点稿 (5)](../front/mode.md#把相位消在一端)的非零测试，按该稿末节若 C 失败便有这类切线。结论中的点值采用内段解析代表。

## 原测试在单条切线上的输入

写 $D_v=(1+M^2/v^2)^{1/2},\ r_v=D_v^{-2}$。内部交换谱的标量概率记作 $\rho$，$G(g)=\rho(g)$，与外部 $Y$ 无关。固定
$$
              \theta<\delta<1/2,\qquad \sigma=1-\delta .
$$
使用以下原测试族 $\mathcal T_X$，在 $\operatorname{Dom}M$ 的图中稠密。对 $u\in\mathcal T_X$ 及任意实 $g\in C_c^\infty(\mathbb R)$，
$$
 \begin{gathered}
 u\in\operatorname{Dom}M^2\cap\operatorname{Dom}J,\qquad
   \|D_1^{-\sigma} M^2G(g)u\|+\|D_1^{-\sigma}JG(g)u\|<\infty .        \tag{2}
 \end{gathered}
$$
在有限个这类读数 $F_i=G(g_i)$ 的光滑函数 $P(F)$ 上，取 $L=M^2,2J$ 分别有
$$
 \begin{aligned}
 L P u &=P Lu+\sum_i P_i[L,F_i]u-\sum_{ij}P_{ij}\mathcal Q^L_{ij}u,
                  \qquad\text{在 }(\operatorname{Dom}D_1)^*\text{ 中},\\
 \mathcal Q^{M^2}(g,h)&=\Gamma(g,h)=\rho(g'h')-\rho(g')\rho(h'),\\
 \mathcal Q^{2J}(g,h)&=\mathcal B(g,h)
            =\rho(xg'h')-\operatorname{Cov}_\rho(g',h)
                                   -\operatorname{Cov}_\rho(h',g).
 \end{aligned}                                                       \tag{3}
$$
两种型在光滑函数上按一阶链式法则使用。这里的 $x$ 是内部位置。特别 $\mathcal Q^{2J}$ 无正号要求。

记录由上游得到逐切线版 (2)–(3) 所用的范围。使用 [02 有限轨道窗 (1)–(3)](../balance/ward.md)、[06 有限窗的有界测试段](../../20261211-c4-06-exterior-response/limit/stress.md#有限轨道窗中的有界测试)、[07 两端各自搬运](../../20261211-ising-c4-07-radial-comparison/commutator/shear.md)、[内部稿 (1)–(3)](../../20261211-ising-c4-07-radial-comparison/commutator/internal.md)、[幂稿 (1)–(5)](../../20261211-ising-c4-07-radial-comparison/commutator/power.md)及本端[四分之一阶 (1)](../audit/quarter.md)、[带权反向旋转 (1)](../audit/mixed.md) 的条件。这里保留两端各自搬运和两项分数阶输入，06 该稿只取有界测试所用的有限窗估计，不把其半阶结论加强后直接引用。

* 在 $X_t=\sigma_t X,\ 0<t<1$ 上用 $dt$ 及全部有界中心乘子。有限轨道窗的应力真空质量测度各自受 $C\,dM$ 上盖，模算子及增广网逐纤维实现。按 06 该段，真空波的二次上盖、两代表恢复和仿射项都允许这一替换。本端四分之一阶对紧支剖面的法窗细化只在应力波积分处使用此上盖。带权反向旋转再用 $r=\sigma/2>1/4$，纵向阶跃项中的 $\int(1+z^2/2)^{-2r}dz$ 仍有限。两份估计中的固定局域群导数、推进高斯及模反射全在同一个有限窗中，远盖的伸缩按有限轨道窗稿在两个区间间换元。07 各自搬运稿的纵移和切向零旋转是 Poincaré 作用，与中心乘子对易，所用光面谱上盖相同。此处不用真实应力的插入传递。
* 因此在这份直积分上，[非孤立权重稿 (3)](weight.md#两个对易子所需的分数阶)的计算以 $\theta$ 换为 $\sigma$，给 (2)。具体地，先限纵向正紧带，$2ba=k^2+M^2$，对物理 $\psi=H_g x$ 和 $k\psi$ 分别取得 $(1+a)^{-\sigma/2}J$ 图界。$J=bN+kB-aG_{\rm sh}$ 中最后一项用 $(1+a)^{1-\sigma/2}$ 的图界，因 $1-\sigma/2<3/4$。再去掉 $k$ 的权，及对 $k$ 作 Fourier 变换。对紧盒上的光滑剖面用闭图及加权 Fourier 模求和。在 $b,Y$ 及中心 $t$ 同时取共同满测纤维，这样可在选定的纤维平移剖面。
* 对两重对易子同样先保留中心乘子，再按 07 内部稿的独立推进方向平移和切向零旋转作 $b,bY$ 的 Fourier 唯一性。对[07 共同图稠密性](../../20261211-ising-c4-07-radial-comparison/wave/product.md#内部测试的图稠密性)的可数族一起选纤维，所需 $M^2u$ 由群光滑性给出。于是该纤维保有 $\operatorname{Dom}M\cap\operatorname{Dom}J$ 的共同图稠密性，亦在 $\operatorname{Dom}M$ 的图稠密，先截去大 $J$ 即可。按 07 幂稿 (4)–(5) 的单侧图逼近得到 $2J$ 的 (3)，质量项用[内部质量型](../review/internal.md)。选一枚合格的 $X_t$ 再用单位换元搬回指定的 $X$。质量和 $J$ 同次换元，剖面作固定实伸缩，故 (2) 的有限性及 (3) 不变。

这条路径只用原局域测试，无须 $G(g)Z$ 有超出一阶的质量正则性。下文也可直接以 (2)–(3) 为给定的内部假设。

## 两簇坐标与调制

选离零的紧支光滑实截断 $0\le\chi_1,\chi_2\le1$，各有一段内区间取值一，分别支在负、正半轴。在第一内区间取 $-\ell$，在第二内区间取 $r-\ell$。写
$$
   a=\rho(\chi_1),\quad c=\rho(\chi_2),\qquad
   X_1=\rho(x\chi_1)/a,\qquad X_2=\rho(x\chi_2)/c.
$$
这里 $a$ 是左簇权，与迹接触参数无关。取实光滑振幅 $A=A(a,c,X_1,X_2)$，支在 $a,c$ 各有正下界、$X_i$ 各严格位于相应内区间的开集。各分式在稍大范围以外作固定光滑延拓。取 $q\ge0$ 光滑紧支，避开上述 $X_i$ 的支撑投影，在两截断的过渡区上为一，$|q'|^2\le C q$，令 $Q=\rho(q)$。可取光滑截断的平方，适当放宽内区间保证存在。取实光滑紧支 $\Phi$ 在零附近为一。

固定任意实 $\alpha$。定义
$$
 \begin{gathered}
 T=(1-\alpha) X_1+\alpha X_2,\quad
 h=(1-\alpha)^2/a+\alpha^2/c,\quad
 C=(1-\alpha)^2 X_1/a+\alpha^2 X_2/c,\quad
 B=C/h,\qquad \Delta=T-B,\\
     \Psi_v[A]=e^{ivT}\Phi(vQ)A u,\qquad u\in\mathcal T_X .
 \end{gathered}                                                       \tag{4}
$$
$h\ge1$ 由 $a+c\le1$ 和 Cauchy。只在 $A$ 的支撑上使用这些符号。下文的振幅也允许含其余固定紧支光滑读数。

有
$$
 \boxed{\begin{aligned}
 \|D_v\Psi_v[A]\|&\le C_A,\\
 \|D_v(r_v\Psi_v[A]-\Psi_v[A/h])\|
       +\|D_v(B_v\Psi_v[A]-\Psi_v[BA])\|
                                &\le C_A v^{-\delta}.
 \end{aligned}}                                                       \tag{5}
$$
常数可取固定有限阶振幅范数的常数倍，允许依赖固定 $u$ 和图表。

**符号。** 写 $a_i=a,c$ 分别对应两簇，$l_i(x)=(x-X_i)\chi_i(x)/a_i$，$d_i=l_i'$。对 $X_i$ 的一阶变分为 $l_i$。有 $\rho(l_i)=0$，并且
$$
 \rho(d_i)=1+O(Q),\qquad \rho(d_i^2)=1/a_i+O(Q),\qquad
 \rho(xd_i^2)=X_i/a_i+O(Q),\qquad \rho(d_i l_i)=O(Q).
$$
确实 $\chi_i^2-\chi_i$ 和 $\chi_i'$ 只在过渡区有贡献。不同簇的 $d_i,d_j$ 或 $d_i,l_j$ 乘积为零。故
$$
     1+\Gamma(T,T)=h+O(Q),\qquad
           \mathcal B(T,T)=C+O(Q).                                 \tag{6}
$$
另有 $\Gamma(Q,Q)=O(Q)$ 和 $\mathcal B(Q,Q)=O(Q)$。交叉 $\Gamma(T,Q),\mathcal B(T,Q)$ 都是 $O(\sqrt Q)$，由 $|q'|^2\le Cq$、剖面紧支和 Cauchy 得到。

**误差。** 令 $P=e^{ivT}\Phi(vQ) A$。它及 $v^{-1}P_i$ 在 $D_v$ 图和对偶图上是统一有界乘子。确实其普通上确界有界，一阶读数导数至多 $O(v)$，故由 07 幂稿末节的质量乘子估计得到。这给 (5) 第一行。对 $L=M^2,2J$，在 (3) 右边除以 $v^2$，一阶项在 $D_v^{-1}$ 图的范数至多 $C_A v^{-1+\sigma}$。这里用 (2) 和 $\|D_v^{-1}D_1^\sigma\|\le v^\sigma$。$P Lu$ 项只需普通范数。二阶项的主项为 $P\mathcal Q^L(T,T)u$。两导数同打 $\Phi$ 时用 $O(Q)$，一份打 $\Phi$ 一份打相位时用 $O(\sqrt Q)$，其余项为 $O(1/v)$。由 $Q\le C/v$ 及 (6)，
$$
 \|D_v^{-1}(D_v^2\Psi_v[A]-\Psi_v[hA])\|
   +\|D_v^{-1}(2J\Psi_v[A]/v^2-\Psi_v[CA])\|
                                 \le C_A v^{-\delta}.
$$
第一式换振幅为 $A/h$ 及 $BA$，与第二式合并即 (5)。无需单独把 $J\Psi_v[A]$ 放在普通空间。

对 $\psi\in C_c^\infty(\mathbb R^2)$，还得到
$$
 \|D_v(\psi(r_v,B_v)\Psi_v[A]-
                      \Psi_v[\psi(1/h,B) A])\|\le C_{A,\psi}v^{-\delta}.
                                                                         \tag{7}
$$
用 (5) 对振幅 $A\exp(i t(s_1/h+s_2 B))$，$0\le t\le1$，常数对 $s_1,s_2$ 只有固定幂增长。按 Duhamel 公式把读数指数换成联合谱指数，再对 $s_1,s_2$ 作 Fourier 积分即可。

## 两端的位移

记 $b_\alpha(v)=\zeta_{\exp(iv(y+\alpha r))\eta}(k=v)$，用 $b_{\alpha,H}(v)$ 表示在积分中另乘 $H(\ell-\alpha r)$，$H$ 是光滑紧窗。故 $b_\alpha(0)=b(0)$，$b_0(v)=b(v)$。取 $u$ 任意满足上面的原测试要求，内积对第二槽线性。主张
$$
 \boxed{\begin{split}
 &\langle b_{\alpha,H}(v),\,\mathscr R(v)\psi(r_v,B_v)\Psi_v[A]\rangle\\
 &\qquad=\left\langle b(0),\,
       A\,\psi(1/h,B)\,\overline{H(B-T)}\,u\right\rangle
                                    +O(v^{\theta-\delta}).
 \end{split}}                                                       \tag{8}
$$
$\psi=1$ 也允许。若 $\alpha=0$，可取 $H(t)=\chi(v^\gamma t)$，此时误差为 $O(v^{\theta+\gamma-\delta})$，右端 $H(B-T)=1$。这条式子对每个实 $v\to+\infty$ 成立。

先证精确相消
$$
         \langle b_\alpha(v),\,\Psi_v[A]\rangle
                                  =\langle b(0),A u\rangle .          \tag{9}
$$
按[端点稿 (3)–(5)](../front/mode.md#负阶向量与定点取值)，有 $0\le\ell\le r$，且每一内部读数 $G(g)$ 在 $\zeta$ 上替为
$$
                (1-\ell/r)g(-\ell)+(\ell/r)g(r-\ell).
$$
任意固定参数的光滑读数函数也可用此替换，按[两团方差稿 (4)](../isolate/tube.md#正负阶配对)用联合 Fourier 演算。故在振幅非零处必有 $X_1=-\ell,\ X_2=r-\ell,\ a=1-w,\ c=w,\ Q=0$。此时 $T=-\ell+\alpha r$，调制恰与第一槽的 Fourier 因子相消。这里使用负阶波的测试等式，不对它应用任意 Borel 位置谱投影。

在固定 $|s|\le v/2$ 时，
$$
 \|D_v(\mathscr R(v+s)\Psi_{v+s}[e^{-is\Delta}A]
                     -\mathscr R(v)\Psi_v[A])\|
                    \le C_A |s|(1+|s|)^k v^{-\delta}.               \tag{10}
$$
确实对 $t$ 微分 $\mathscr R(v+t)\Psi_{v+t}[e^{-it\Delta}A]$，由于 $\mathscr R'=iB_{v+t}\mathscr R$ 且换轴翻转 $B_{v+t}$，主项为 $i\mathscr R(v+t)$ 乘
$$
       \Psi_{v+t}[B e^{-it\Delta}A]-B_{v+t}\Psi_{v+t}[e^{-it\Delta}A].
$$
用 (5) 即可。微分截止项 $Q\Phi'((v+t)Q)$ 等于 $(v+t)^{-1}$ 乘另一个固定紧窗的同类项，在 $D_v$ 图为 $O_A((1+|t|)^k/v)$。所用频率段的图一致等价，微分可先截取有限质量和有限自旋，再按 (5) 去带。当 $\alpha=0$ 时 $B=T$ 在振幅支撑邻域恒等，故可取 $k=0$。

按端点稿 (3)–(4)，$\|D_v^{-1} b_\alpha(t)\|\le C_\eta(v+|t|)^\theta$ 且 $\mathscr R(t)b_\alpha(t)=b_\alpha(t)$ 于 $t>0$。用 (10) 后以 (9) 相消，
$$
 \langle b_\alpha(v+s),\mathscr R(v)\Psi_v[A]\rangle
      =\langle b(0),A e^{-is\Delta}u\rangle
                       +O_A(|s|(1+|s|)^k v^{\theta-\delta}).
$$
将 $H(d)=\int\eta_H(s)e^{-isd}ds$ 代入，第一槽反线性给 $\overline{H(-\Delta)}$。$|s|>v/2$ 的两端由 Fourier 快降消去，左用 $b_\alpha(v+s)$ 上盖，右用乘子 $A e^{-is\Delta}$ 在 $D_1$ 图的线性增长。$\alpha=0$ 的缩窗只需一次矩 $O(v^\gamma)$，尾部仍迅降。故有 $\psi=1$ 的 (8)。同一卷积给 $\|D_v^{-1}b_{\alpha,H}(v)\|\le C v^\theta$，包括该缩窗。最后用 (7) 得一般 (8)。

在两原子读数上，$B-T$ 对应的新纵向比例由
$$
      \ell'=\alpha r+B-T
         =r\,\frac{\alpha^2(1-w)}
                      {(1-\alpha)^2 w+\alpha^2(1-w)}
$$
给出。谱窗 $\psi$ 在换轴前取值，若移至 $b_{\alpha,H}$ 一端，角变量应反号。此处没有对实际的负阶波引入新的概率测度。

## 非零的选择和有限质量

取 $\alpha=0$，于是 $1/h=a,\ B=X_1$。在相应内段小盒上选非零检验 $c_{\eta,f}$，取 $A$ 在这份检验所用的两点参数上为一，支撑再略放大。可从 $\eta$ 和 $f$ 的支撑使每个贡献点都位于此盒。由端点稿 (5) 在 $v=0$ 的写法及 (9) 的替换，
$$
              \langle b(0), A\,G(f) Z\rangle =c_{\eta,f}\ne0 .
$$
若用 $v>0$ 的 (5) 起步，只需在内段把调制消去，所得同一配对直接给此式。$G(f)Z\in\operatorname{Dom}M$ 由 [06 零参数图 (1)](../../20261211-c4-06-exterior-response/limit/endpoint.md)。$A$ 保持质量图，$b(0)$ 在其反对偶中，故可在 (2) 的图稠密族中选固定 $u$ 使 $\langle b(0),A u\rangle\ne0$。无须对选出的 $u$ 的分数阶常数取一致上盖。

在 $(r_v,B_v)=(a,X_1)$ 的小盒中，换轴后的两项是
$$
        M/v=\sqrt{1/a-1},\qquad
        S/v=-X_1/(2a\sqrt{1/a-1}).
$$
代入 $a=1-w,\ X_1=-rw$ 正是开头的 $(m_*,s_*)$。故取支在该小盒、在振幅上为一的 $\psi$，使换轴后谱支撑在 $U$ 内。取 $\theta+\gamma<\delta<1/2$，代入 (8)，由 (5) 及 Cauchy 即得 (1)。精确谱投影只作用于正紧质量比带，此时负阶波已经是普通向量。

## 版本和限制

父端端点稿 Git blob 短号 f23ab1b615e5，本端有限窗 49d4cf4c64b1，06 有限窗有界测试 42b360b44c2b，07 两端搬运 56db1fe77806、内部稿 c359c2bde416、共同图稠密性 4e9b34fd5b9d、幂稿 d58b13f0511a，t16w 的两点、剖面、位移、线段分别为 976cc8e32d89、29d73a4fcbdb、3a1063864f77、33e3d72580bc。分数阶估计依赖本端四分之一阶 171d7abe0f28 和带权反向旋转 e14dbdd34827。

本页的端点窗指数范围小于[端点稿 (2)](../front/mode.md)中的上界，代价换来固定物理质量比和有号自旋比以及逐频率读数。尚未得到矛盾。特别不能由 $Q b_\alpha=0$ 的局部版本直接声称 $\mathbf1_{\{Q=0\}}$ 保持该负阶波。
