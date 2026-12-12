# 对楔磁窗与有限质量带的自旋半阶

ising-02，Lacia。三维最近邻、单位耦合、精确临界、零场、无限体积自由态的实际磁切线 $X$，$K_X(1)=1$。采用[单磁预解窗](magnetic.md)的全部前提，加上 08 [有界剖面通量 (1)](../../20261211-ising-c4-08-even-spectrum/ward/flux.md)、[实时间应力 (1)–(4)](../../20261211-ising-c4-08-even-spectrum/operator.md)、07 [能带探测器 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/metric/detector.md)的证明及[反向零旋转](../audit/shear.md)的生成元约定。各输入仍为候选。特别依赖[有限中心窗](../balance/ward.md)中应力真空质量由 $C\,dM$ 控制，以及[磁能量界 (1)–(4)](../../20261211-ising-kac-fold/modular/energy.md)。

## 结论

以 $M,S$ 表内部物理质量、静止自旋，$\mathsf J=MS$ 是 Pauli–Lubanski 算子，$J_X$ 是单磁嵌入，$\kappa=\mu(x^2)$ 为真实长度平方，$R_z(m)=(m^2+z)^{-1}$。对任意 $L<\infty$、$0<s<1/2$、整数 $l\ge0$，有
$$
     \boxed{\quad
       \|\mathbf1_{0<M\le L}|\mathsf J|^s
                       \kappa J_X\partial_z^l R_z\|
                  \le C_{s,l,K,L},\qquad z\in K\Subset(0,\infty).
      \quad}                                                        \tag{1}
$$
常数对实际切线一致。这里的临界半阶未取到。证明用两份磁场代表在物理谱上相等，使作用于低纵动量应力波的差在所需转移区内严格降低 $a$。这样可以对横动量宽度取平方根。

## 在物理谱上相同的两个楔窗

先在 $X_t=\sigma_t X,\ 0<t<1$ 的有限中心窗中工作，保留所有有界中心乘子。光坐标 $2du\,dv-dy^2$，Fourier 相位 $e^{iau+ibv-iky}$，$E=1+a+b$，$2ab=M^2+k^2$。固定 $0<c_0<c_1$，取 $\omega\in C_c^\infty((c_0,c_1))$，满足 $\int c^j\omega(c)dc=0$ 于 $0\le j<h$，$h$ 充分大。写 $f_\omega(m)=\int\omega(c)R_c(m)dc$。取 $\chi\in C_c^\infty(\mathbb R)$ 实，在零附近为一，支撑上 $k^2<c_0/2$。设
$$
 \begin{aligned}
 B_\pm(b)&=\exp[-(\log_\pm b)^2],\\
 \widehat F_\pm(a,b,k)
     &=\chi(k)B_\pm(b)\int
         \frac{\omega(c)}{2ab-k^2+c\mp i0\,\operatorname{sgn}b}\,dc,
           & A_\pm&=\phi(F_\pm).
 \end{aligned}                                                     \tag{2}
$$
对数分别从上、下半平面取边值，正轴上相同，$b=0$ 定为零。由 $|\arg b|\le\pi$，$B_\pm$ 在相应闭半平面近零和无穷处都有任意幂衰减。实轴上各阶导数也如此。与[单磁预解窗 (5)–(6)](magnetic.md#有限阶平坦的楔窗)相同，分母的边值只在 $ab<0$ 处可能不同，可将 $\mp i0\operatorname{sgn}b$ 换成 $\pm i0\operatorname{sgn}a$。分别在 $a,b$ 作半平面逆变换，得 $F_\pm$ 支撑在 $\pm u\le0,\ \pm v\ge0$。所引证明给出任一指定有限阶的 Schwartz 半范数，只需预先取 $h$ 足够大，界由 $C\|\omega\|_{C^m}$ 控制，$m$ 也固定。特别可由开楔内光滑紧支测试逼近，所需零延拓平坦阶数预先计入。

在物理谱上
$$
              A_+\Omega=A_-\Omega=x,\qquad
              x=\chi(k)B_+(b)J_{X_t} f_\omega .                   \tag{3}
$$
另一方面，在任一正紧 $b$ 带上，$\widehat F_- -\widehat F_+$ 为
$-2\pi i\,\chi(k)B_+(b)\omega(k^2-2ab)$。在该带内它有紧支撑且 $a\le-\gamma<0$。这些结论对差窗的各一次 Lorentz 无穷小变换仍成立，转移支撑不扩大。

## 正半线通量的差式

对实 Schwartz 剖面 $g$，记
$$
             j_0(g)=\int_{v>0}g(y)T_{vv}(0,v,y)\Omega\,dv\,dy .
$$
本式在 $\|E^{-m}\cdot\|$ 的完备化中理解，$m$ 固定充分大。确实真空偏振 $T_{vv}=b^2 c_T$，半线 Fourier 在 $b>0$ 为 $i/b$，无零动量真空项，故波由 $Cb|\widehat g(k)|$ 控制。可先在 $u$ 光滑取窄窗，在 $v$ 光滑过渡并于无穷远截断再取极限，各步的 $v$ 变换在 $b>0$ 一致由 $C/b$ 控制。按 08 通量 (1) 的交换差和相位约定，有
$$
                       H_g x=(A_--A_+)j_0(g).                     \tag{4}
$$

为核验 (4)，先取经小支撑光滑群卷积的左楔内紧局域有界 Hermitian 测试 $C$。以右楔紧支实磁测试 $A$ 代入通量 (1)。向场的延拓按该稿末节，将实磁场作实谱截断及小群磨光。截断误差对任意给定固定幂由场幂作用于真空控制，固定群卷积后平移导数移到核上给任意固定能量图收敛。$C$ 及各平移导数有界，故 $CA\Omega$ 同样收敛。再去群磨光，$H_g$ 端用 $b$ 界。一份紧测试可按小菱形相加。把阶跃过渡压向零，允许的空隙由两份开楔紧测试给出。右端成为
$$
       \langle j_0(g),CA\Omega\rangle
                         -\langle C\Omega,A j_0(g)\rangle .
$$
这里用了 $A,C$ 类空对易，第二项按对偶解释。该式对 $A$ 复线性，应用于 $A_+$ 的逼近并取极限，能量图连续性由磁能量界给出。第一项按 (3) 换成 $\langle j_0(g),C A_-\Omega\rangle$。以左楔内紧支窗逼近 $A_-$，先在紧半线片和窄 $u$ 窗计算。通量与 $C,A_-$ 均类空，可移过二者得到 $\langle C\Omega,A_- j_0(g)\rangle$。这里无须 $A_-$ 和 $C$ 对易。按上述负能量图极限得到原式。两边均为某固定负能量图上的向量，左楔测试真空向量复张成在对偶正图中稠密，可先在较小区域用真空循环性，再在保留的余量内作时间卷积。由此得 (4)。

## 远环带与阶跃

将 $y^2$ 用非负光滑分割写成中心片及 $g_R(y)=R^2 g(y/R)$，$R\ge2$ 取二幂，$g$ 支于 $|y|\asymp1$。给每一片的横 Fourier 乘同一实偶光滑紧窗 $\chi_0(q)$，在零附近为一，支撑充分小，记结果为 $\widetilde g_R$，中心片同样处理。则
$$
      p_j(\widetilde g_R-g_R)\le C_{j,n}R^{-n}
$$
对每个固定 Schwartz 半范数和任意 $n$ 成立，因为 $\widehat g_R(q)=R^3\widehat g(Rq)$。各片之和仍为 $y^2$，可对原分割在温和分布中施以此 Fourier 乘子。绝对值之和由 $C(1+y^2)$ 控制。取固定 $\delta>0$ 使 $|k|\le\delta,\ q\in\operatorname{supp}\chi_0$ 时 $\chi(k-q)=1$。由 $H_g=b\int g(Y+x')\mu(dx')$、$Y=i\partial_k$ 得
$$
    H_{\widetilde g_R} x
          =b B_+(b)\mu(\widetilde g_R)J_{X_t} f_\omega
                   \qquad(1\le b\le2,\ |k|\le\delta).             \tag{5}
$$
这一步在外横变量上使用真正的常值片，故不需对高自旋误差另取上盖。以下令 $P$ 为 (5) 的外带与 $0<M\le L$ 的联合投影，$L$ 固定。估计中 $\|\omega\|_{C^m}\le1$，每次所需阶数可预先增大。

取 $0<\epsilon<1/8$，$\ell=R^{2-\epsilon}$。把 $j_0(g_R)$ 中的 $\mathbf1_{v>0}$ 换成 $\theta(v/\ell)$ 得 $j_R$，$\theta$ 在 $(-\infty,1]$ 为零，在 $[2,\infty)$ 为一且光滑。写 $A_0=A_- - A_+$。对 $i=0,1$ 有
$$
       \|P\mathsf J^i(H_{\widetilde g_R}x-A_0 j_R)\|
                                   \le C R^{-3}.                  \tag{6}
$$
这里和下文的一阶式可先在分布意义计算，结果在所指能带内平方可积即给该带的强域结论。具体在 $b$ 正紧、$M$ 正紧及自旋截断上用光滑紧外波，$\mathsf J=bN+kB-aG$ 的外导数相消，最后放开质量下端和自旋。$N,B,G$ 分别为反向零旋转、推进、正向零旋转。在 $P$ 上左乘的 $b,k,a$ 有界。求分布导数时先对未投影乘积使用群协变和乘积法则。

确实，(4) 中的 $\widetilde g_R-g_R$ 项按真空波及其一次 Lorentz 导数的负图界为任意幂小，导数界见下节。对剩下的阶跃差，只需在 $|y|\asymp R,\ 0\le v\le 2\ell,\ u=0$ 计算。把差窗 $A_0$ 在普通时空坐标大小 $R^{\epsilon/2}$ 处光滑截断。近部与此阶跃差的支撑严格类空，因为 $|\Delta u\,\Delta v|\lesssim R^{2-\epsilon/2}$，而 $|\Delta y|^2\gtrsim R^2$。可先对锐窗光滑逼近。由 $A_0\Omega=0$，原差窗作用于阶跃差真空波，等于远部磁场与阶跃差应力的交换子作用于真空。两种次序都只需固定负能量图。确实由 08 实时间应力 (4)，锐片应力作为型在两端各付固定能量幂时上盖为 $C R^5$，即测试的总变差。一次 Lorentz 导数改对点型求导，另付固定能量幂和至多 $C(1+\ell+R)$，可由平移生成元作用在两端看出。磁场一端由磁能量界和对偶估计控制。交换子上的导数按协变作用于两份场，远部磁窗及其一次变换的所需半范数在 $h,m$ 充分大时可为 $O(R^{-12})$。这给 (6)，只需有限阶近似。对中心片直接用 (4) 及一次导数负图界，投影后为 $O(1)$。

## 横动量宽度的平方根

记 $\tau_n=(1+\ell b)^{-n}(1+R|k|)^{-n}$。真空波和其一次 Lorentz 变换的各偏振系数，按 $dM\,dk\,db/b$ 上盖，分别满足
$$
 \begin{aligned}
   |j_R| &\le C_n R^3 b\,\tau_n,\\
   |N j_R|+|B j_R|+|G j_R|
      &\le C_n R^3\big[(1+a+b)R b+|k|+\sqrt{ab}\big]\tau_n.
 \end{aligned}                                                     \tag{7}
$$
这些是应力谱上盖中的系数，未对各条切线单独假定 $dM$ 密度。$v$ 窗在 $b>0$ 上是 $b^{-1}$ 乘 $\ell b$ 的快降函数，带一份 $v$ 则以 $b^{-2}$ 代替。$N$ 的向量场为 $y\partial_u+v\partial_y$，前项代价 $aR$，后项产生 $|k|/b$，指标变化用 $T_{yv}$ 的 $C b\sqrt{ab}$ 上盖。$G$ 的 $u\partial_y+y\partial_v$ 第一项在锐面为零，第二项代价 $Rb$。推进及指标权只付常数。故有 (7)。严谨地可先在 $v$ 远端光滑截断，额外项中以更大尺度替代 $\ell$，同一上盖并逐点消失。先在紧 $v$ 段取 $u$ 的锐面极限。由 $|k|,M\le\sqrt{2ab}$，(7) 乘 $E^{-m}$ 平方可积，$m$ 固定充分大。$j_0$ 及其一次变换的负图界同理取 $\ell=0$，一般 $g$ 用其 Fourier 及一次导数的 Schwartz 上盖。

在 (6) 余下的乘积和其导数中，输入 $j_R$ 或其一次变换可各自限于
$$
             b\le R^{-2+2\epsilon},\qquad |k|\le R^{-1+\epsilon}.
                                                                    \tag{8}
$$
所弃部分在固定负图中为任意幂小，由 (7) 给出。这里先求导后限带。输出 $1\le b\le2$，故转移的 $b$ 在 $[1/2,2]$。于是 $A_0$ 及其一次 Lorentz 变换可由 (2) 的 Fourier 差乘只依赖 $b$ 的光滑紧截断代替，此截断在该段为一，支于稍大的正紧段。替代后的每一个磁场 $D_0$ 均为转移紧支撑的 Schwartz 涂抹，严格降低 $a$。因 $P$ 的输出紧，输入还能限于固定 $a\le C_L$。这是能动量转移的支撑性质，可先对输入切有限带，再以负图连续性取极限。由 (8) 及 $|k|,M\le C_L\sqrt b$，积分测度至多 $C_L R^{-2+2\epsilon}$。从 (7) 得所留输入波范数分别为
$$
                   O_L(R^{3\epsilon}),\qquad O_L(R^{1+3\epsilon}).
$$
第二式中 $|k|,\sqrt{ab}\le C_L R^{-1+\epsilon}$。不需要在二式中用满 $\tau_n$ 的衰减。

对这样的 $D_0$，有
$$
       \int_{\mathbb R}\|D_0 e^{iyk}\psi\|^2dy\le C_L\|\psi\|^2
                  \qquad(\psi\text{ 在上述固定输入能带内}).       \tag{9}
$$
实际取正能量 $a+c b$，$c>0$ 足够小，使转移仍严格降低这一能量。07 能带探测器 (1) 的证明改作横线积分即可。具体地，磁能量界给固定能带上有界性。两份平移后涂抹及其伴随的交换子，夹在有限能带之间时范数为 $O_L((1+|y-y'|)^{-2})$，因为两份窗截至间距的小固定倍后类空，尾由磁能量及一次图估计控制。按转移下降量逐带归纳，对有界区间上 $\int D_0(y)^*D_0(y)dy$ 的平方交换中间两项，用该可积交换子和下一带的归纳界再耗尽，得到 (9)。所需半范数固定，故 $\omega$ 的有限阶范数足够。若另有 $|k|\le w$，则
$$
                           \|D_0\psi\|\le C_L w^{1/2}\|\psi\| .
$$
这是对 (9) 中 Hilbert 值函数在零点的 Fourier 反演及 Cauchy 不等式，因其 Fourier 支撑宽度为 $2w$。

综上，(6) 右侧的乘积及导数在 (8) 取 $w=R^{-1+\epsilon}$ 后给
$$
   \|P\mathsf J^i H_{\widetilde g_R}x\|
                 \le C_L R^{i-1/2+4\epsilon}\|\omega\|_{C^m},
                            \qquad i=0,1 .                        \tag{10}
$$
对 (5) 的内部波同样成立，左侧改成
$\|\mathbf1_{0<M\le L}\mathsf J^i\mu(\widetilde g_R)J_{X_t}f_\omega\|_{L^2(dt)}$。
因 $\mathsf J$ 强对易于外动量，剥去 $bB_+(b)$ 和常值横窗只付固定常数。

## 参数恢复

在 (10) 两端作谱插值，取 $s<1/2-4\epsilon$ 后对二幂 $R$ 求和。底空间中各片之和为 $\kappa J_{X_t} f_\omega$，由 $\mu$ 的交换概率分解、$C(1+y^2)$ 上盖及[单磁预解窗 (7)](magnetic.md#剥去外变量)的底空间界得到。由闭性
$$
       \|\mathbf1_{0<M\le L}|\mathsf J|^s\kappa J_{X_t}f_\omega
                         \|_{L^2(dt)}\le C_L\|\omega\|_{C^m}.       \tag{11}
$$
按[同稿 (7)–(8)](magnetic.md#剥去外变量)用 $\omega_t(c)=\omega(e^{-2t}c)$，在稍大的固定参数段展开中心 Fourier 级数。搬回 $X$ 后 $M_t=e^t M,\ \mathsf J_t=e^t\mathsf J$，故 (11) 用 $e L$ 得单条切线上 $L$ 带的同式，右侧多取两阶即可。

最后按[同稿消去矩条件](magnetic.md#消去参数平均和矩条件)，先用高阶近似恒等减 $\Theta_z$，以底空间任意阶误差和 (11) 的固定幂代价插值，得到略低指数的 $\partial_z^l(R_z-f_{\Theta_z})$ 结论。再令 $A=2^j$，将 $\partial_z^l(f_{\Theta_z^{(j)}}-f_{\Theta_z^{(j+1)}})$ 搬至 $\sigma_{-\log A}X$。所需带变为 $L/A\le L$，$\mathsf J$ 的谱幂代价为 $A^s$。相邻差上盖 $C_L A^{-4+s-2l+\delta_+}$ 可和。因 $\epsilon$ 可任取小，得到 (1)。该证明没有给出 $C_L$ 在 $L\to\infty$ 的最优增长，也没有证明单磁压力的符号。
