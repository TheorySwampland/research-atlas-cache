# 二次时钟的高角动量试波与压力的局部分解

## 1　结果

固定一条实际磁切线 $X$。采用[二次时钟稿](timedilation.md)的最大闭型
$$
    B_r=rA+Q/r,\qquad Q=D^*|y|^2D,\qquad r>0 .
$$
这里 $A$ 是物理时间生成元，$y$ 是真面坐标。另用 05 [单磁标架 (3)–(5)][frame]、07 [推进坐标][channel]、[高斯波 (1)][gauss]、[真磁点 (1)–(3)][point] 和各自的候选前提。全篇为纸面候选，不用方向不明的谱隙假设。

在单磁空间上，水平动量为 $p(\cos\varphi,\sin\varphi)$，$p>0$，质量为 $m$，$E=(p^2+m^2)^{1/2}$。按 05 的规范，内积测度为 $p\,dp\,d\varphi\,d\rho_X(m)/E$，
$$
   K_X(t)=\frac{2\pi}{t}\int e^{-tm}\,d\rho_X(m).
$$
取 $x>0$，写
$$
 f_x(m)=e^{-m^2/(2x)},\quad Z(x)=\|f_x\|^2_{L^2(\rho_X)},\qquad
 q(x)=\frac{\|m f_x\|^2}{x Z(x)}=\frac{x Z'(x)}{Z(x)}.
$$
$q$ 只需磁二点。固定光滑实截断 $\chi$，支于 $(-1/2,1/2)$，在 $[-1/4,1/4]$ 为一。对所有正整数 $n$，取
$$
 \begin{aligned}
    r&=\sqrt{n/x},\quad p_0=n/r,\quad z=(p-p_0)/\sqrt x,\qquad
    h_n(z)=\pi^{-1/4}e^{-z^2/2}\chi(z/\sqrt n),\\
    \psi_{n,x}(p,\varphi,m)&=e^{in\varphi}h_n(z) f_x(m),\\
    d_n(x)&=\frac{B_r[\psi_{n,x}]}{\|\psi_{n,x}\|^2}
                  -2n-1-2q(x).
 \end{aligned}                                                       \tag{1}
$$
方括号为未除范数的闭型。角动量取相反号不影响结论。波在单磁空间内，计算时钟能量时不要求时钟保持该空间。

**如果 C 失败，则存在一条实际切线、一段 $I=[a,b]\Subset(0,\infty)$ 和 $\delta,c>0$，在这同一条切线上同时发生以下两件事。**

* 每个充分大的整数 $n$ 都有
  $|\{x\in I:d_n(x)\le-\delta\}|\ge c$。换回半径，异常集合在 $[\sqrt{n/b},\sqrt{n/a}]$ 内有正的统一相对测度。
* 每个充分大的实数 $r$ 都有
  $$
   \#\{n\ge1:n/r^2\in I,\ d_n(n/r^2)\le-\delta\}\ge c r^2 .
  $$
  对其中每一个 $n$，这同一个 $B_r$ 的翻号奇、平面角动量 $n$ 扇区，至少有一个能级不超过 $2n+1+2q(n/r^2)-\delta$。这里用[整面计数][count]的紧预解及旋转协变。各扇区按重数计，未断言能量互异。

**如果 C 成立，** 每条实际切线各有 $\sup_{x>0}|d_n(x)|\to0$。因此对每条切线，只需在某一条可依赖切线的无穷稀疏角序列上排除第一种正测度负差即可。正向用的是指定试波。没有把整个奇扇区的最低能级与单磁压缩的最低能级混同。

下面给出两种平均极限，及从该极限恢复 07 压力的公式。07 [实推进角平均 (1)][boundary]使用一个点的复水平位移，将无穷多个角合并。本页可先钉住任意一个大整数角。另一方向可在固定半径只保留指定角带。

## 2　有限角的正项

用 05 的单点能量空间和标架 $W(p,\varphi)=\mathcal R_\varphi W_p$，记其内部旋转生成元为 $J_0$，$\mathcal R_\varphi=e^{i\varphi J_0}$。标架是 $L^2(\rho_X)$ 到单点空间的等距映射，$W_p f$ 在纵轴反射下不变。定义
$$
  T(p;f)=\|\partial_p(W_p f)\|^2+p^{-2}\|J_0 W_p f\|^2 .
$$
这里只在 $f=f_x$ 及有限阶 $x$ 导数上使用。局部弱导数由第 3 节给出。对实径向窗 $H$ 支于正紧段，有
$$
 \begin{split}
 Q[e^{in\varphi}H(p)f]
   =2\pi\int_0^\infty p\left[
       (|H'|^2+n^2 H^2/p^2)\|f\|^2+H^2T(p;f)\right]dp .
 \end{split}                                                       \tag{2}
$$
确实，协变 Fourier 梯度为 $W(p,\varphi)$ 乘原波，$Q$ 是其普通平面动量导数范数平方。径向交叉项由 $\partial_p\|W_p f\|^2=0$ 消失，角向交叉项由反射消失。

还有一个与单磁标架具体矩阵元无关的下界。记角 $n$ 单磁波为 $e^{in\varphi}F(p,m)$，$s(p)=\|F(p,\cdot)\|$。只需波在 $B_r$ 型域中。径向导数平方至少为 $|s'|^2$，角向平方至少为 $n^2s^2$，后者仍由反射。展开
$\int p|s'-(n/p-r)s|^2dp$，得到
$$
 \boxed{\quad
 B_r[\psi]\ \ge\
    (2n+1)\,2\pi\int s^2\,dp+
    \frac{2\pi}{r}\int p|s'-(n/p-r)s|^2dp
      \ \ge\ (2n+1)\|\psi\|^2 .\quad}                             \tag{3}
$$
先在紧环带上截断，再撤截断。因 $n\ge1$，$\int s^2 dp/p$ 和 $\int p s^2 dp$ 都有限，二幂截断的导数费用趋零。这个下界只对单磁波成立。它还差一项才能达到 (1) 的阈值。

## 3　真实标架的局部平均

以 $J$ 为 05 的单磁内部等距嵌入，$\Lambda$ 为光面真长度。对 $u\in C_c^\infty(0,\infty)$ 有
$$
 \boxed{\qquad
    \lim_{R\to\infty}\int u(s) T(Rs;f_x)\,ds
                    =\|\Lambda J f_x\|^2\int u(s)\,ds .
 \qquad}                                                            \tag{4}
$$
还可让 $x=x(s)>0$ 连续变动，将右边相应地放进积分。以下给细节，以免由单点角分布的弱收敛直接推二阶矩。

取实光滑紧窗 $g$ 支于 $(0,\infty)$，$h$ 支于实轴且 $\int h^2=1$。真面动量记为 $(P,k)$。考虑单磁波
$$
               g(P/R)h(k) f_x(m).
$$
用 07 [推进坐标][channel]的 $\epsilon=1/(\sqrt2R)$，推进回去后 $P/R=b-\epsilon^2 a$。由 07 [高斯波 (1)][gauss]，此波的 $Q$ 除以 $R$ 趋于
$$
       \int g^2\,ds\,\big(\|h'\|_2^2\|f_x\|^2+\|\Lambda J f_x\|^2\big).
$$
这里 $\mathcal Q=b(-\partial_k^2+\Lambda^2)$ 中的 $b$ 与内积中的 $1/b$ 抵消。该上盖对紧段内的 $x$ 一致，并对 $\partial_x^j f_x$ 也成立。确实 $m^2=2a(b-\epsilon^2 a)+2\epsilon^2 a^2-k^2$，故所需任意固定次幂都落在高斯波稿允许的有限和中。

这些波的真面 Fourier 梯度有局部平方可积的一阶动量导数。在窗非零处除去窗，转极坐标，由 $W(p,\varphi)=\mathcal R_\varphi W_p$ 得 $W_p f$ 的径向弱导数和角生成元的局部可积性。具体地，在任一小扇形的乘积坐标中，径向差商先乘 $\mathcal R_{-\varphi}$，角向用旋转群差商。取更大 $R$ 并平移或改变窗可覆盖所需的正动量紧段。参数 $x$ 的导数也是图中导数，可先对 $x$ 作分布微分，利用上述各阶图上盖及闭性。下文取对几乎所有 $p$ 关于 $x$ 连续可微的版本。

因窗实，普通动量微分与标架微分的交叉项实部为零。扣去两项窗微分费用，得
$$
 \int g(s)^2 h(k)^2 T(\sqrt{R^2s^2+k^2};f_x)\,ds\,dk
      \longrightarrow \|\Lambda J f_x\|^2\int g^2\,ds .
$$
将 $s$ 换成 $v=\sqrt{s^2+k^2/R^2}$，$g^2$ 连同 Jacobian 改变量为 $O(R^{-2})$，支撑在共同正紧段。先用稍大的平顶窗及 $T\ge0$ 得每个正紧段上 $\int T(Rv;f_x)\,dv$ 一致有界，再撤去该改变量。对 $g$ 极化即得 (4)。

为允许变动的参数，任给正紧段 $K,L$ 有
$$
 \sup_{R\gg1}\int_K\sup_{x\in L}
        \big(T(Rs;f_x)+|\partial_x T(Rs;f_x)|\big)\,ds<\infty .      \tag{5}
$$
直接对两份向量 $\partial_p(W_p f_x),p^{-1}J_0 W_p f_x$ 用一维参数 Sobolev 上盖，至多取两阶 $x$ 导数，再用上一段的一致积分界。光面对应各阶长度图也有相同的参数连续性。因此先把 $x(s)$ 一致逼近为有限分片常值，再在每片用 (4)，端点对极限测度无质量。这也说明在 (4) 中连续紧窗和区间截断都可用。

## 4　两种大角极限

记
$$
       d(x)=\frac{x\|\Lambda J f_x\|^2}{Z(x)}-q(x).
$$
这是连续函数。对任意实连续紧窗 $u$ 支于 $(0,\infty)$，有
$$
 \boxed{\begin{aligned}
    \lim_{n\to\infty}\int u(x)d_n(x)\,dx
       &=\int u(x)d(x)\,dx,\\
    \lim_{r\to\infty}\frac1{r^2}\sum_{n\ge1}u(n/r^2)d_n(n/r^2)
       &=\int u(x)d(x)\,dx .
 \end{aligned}}                                                     \tag{6}
$$
这里第一个极限完全不对整数角求和，第二个极限完全不对半径积分。

**先算标架之外的费用。** 写 $t_z=1+z/\sqrt n$，在所用支撑上 $1/2\le t_z\le3/2$，$p=\sqrt{nx}\,t_z$。用 $2\pi\sqrt x$ 除去面波范数平方所得为
$$
       N_n(x)=\int h_n^2(z)\,dz\int(p/E) f_x^2\,d\rho_X
                     = Z(x)+O(n^{-1}),
$$
其中内积分的 $p$ 依赖于外变量 $z$。以下误差均在 $x$ 正紧段上一致。由 (2)，用同一常数除 $B_r[\psi]-2n\|\psi\|^2$ 后得到
$$
 \begin{aligned}
 &Z(x)\int\big(t_z|h_n'|^2+z^2 h_n^2/t_z\big)\,dz\\
 &\qquad +2n\int h_n^2\,dz\int(1-p/E) f_x^2\,d\rho_X\\
 &\qquad +x\int t_z h_n(z)^2 T\big(\sqrt x(\sqrt n+z);f_x\big)\,dz.
 \end{aligned}                                                     \tag{7}
$$
第一行来自 $n(t_z+t_z^{-1}-2)=z^2/t_z$ 及径向微分，趋于 $Z(x)$，因为归一高斯的谐振子能量为一。第二行趋于 $\|m f_x\|^2/x$，由 $2n(1-p/E)\le m^2/(x t_z^2)$ 和高斯尾。最后一行记为 $G_n(x)\ge0$。因而
$$
           d_n(x)=G_n(x)/N_n(x)-q(x)+o(1).                         \tag{8}
$$

**先钉住整数角。** 在 $G_n$ 对 $u(x)$ 的积分中固定 $z$，取 $s=\sqrt x,\ R=\sqrt n+z$。由 (4) 的变参数版本，标架项可以在积分中替换为 $\|\Lambda J f_x\|^2$ 取极限。整个支撑上 $R\ge\sqrt n/2$，(5) 给 $z$ 方向共同的可积高斯上盖。故可积分，并可将 $N_n$ 换为 $Z$。这证明第一行。

**再钉住半径。** 记 $x_n=n/r^2$，$p_n=n/r$。可先将 $u(x_n)x_n/N_n(x_n)$ 换为 $v(x_n)=u(x_n)x_n/Z(x_n)$，误差由下述同一绝对上盖控制。换元 $p=p_n+\sqrt{x_n}z$，$s=p/r$，标架项成为
$$
 \int \frac1r \sum_{n:\,x_n\in K}
     v(x_n)\,\frac{s}{x_n^{3/2}}\,
         h_n\!\left(\frac{r(s-x_n)}{\sqrt{x_n}}\right)^2
                                    T(rs;f_{x_n})\,ds .           \tag{9}
$$
$K$ 是正紧段，内点包含窗支撑。$s$ 也被限制在共同正紧段。上式的权绝对值由 $C r^{-1}\exp(-c r^2(s-x_n)^2)$ 支配，和一致有界，额外乘 $|s-x_n|$ 后和为 $O(1/r)$。因此 (5) 容许把 $T(rs;f_{x_n})$ 换成 $T(rs;f_s)$，积分误差趋零。

所剩权重和一致趋于 $v(s)$。确实在 $|r(s-x_n)|\le L$ 先把连续系数里的 $x_n$ 换成 $s$，此处截断最终恒一。变量 $r(x_n-s)$ 的网格间距是 $1/r$，所得和为核 $\pi^{-1/2}s^{-1/2}\exp(-z^2/s)$ 积分的 Riemann 和。尾部对 $r,s$ 一致高斯小，窗延零处理端部。再用一次 (4) 得 (6) 第二行。这个论证没有假定 $p\mapsto T(p;f)$ 在宽度一的动量窗上已经平坦。

## 5　压力与符号

同一条切线上，对每个 $t>0$ 有
$$
     \boxed{\qquad
       \int_0^\infty e^{-t^2 x}\sqrt{\pi/x}\, Z(x)d(x)\,dx
                        =-4 P_X(2t,1/2).
     \qquad}                                                       \tag{10}
$$
为核准常数，用 07 [真磁点稿 (3) 及末段][point]的
$\psi_c=e^{-a-cb}\xi(0)$，$c=t^2/2$。由该稿
$$
          (\mathcal Q-2a)[\psi_c]=-4P_X(2t,1/2).
$$
在 $b=x$ 上，磁波为 $\exp(-k^2/(2x)-cx) f_x$，内积测度为 $dx\,dk\,d\rho_X/x$。$\mathcal Q=x(-\partial_k^2+\Lambda^2)$ 的微分项与 $2a=(k^2+m^2)/x$ 中的 $k^2$ 项逐点相消。再积 $k$ 即得 (10)。两正型都有限，故积分绝对收敛。

若 C 失败，07 [真磁点 (2)][point]给出一条实际切线满足 $P_X(1,1/2)>0$。由 (10)，$d$ 在某个闭正区间 $I$ 上小于 $-3\delta$。取 $0\le u\le1$ 支于该段，$\int u>0$。由 (6) 的任一行，相应的加权平均最终小于 $-2\delta$。但由 (3)，$d_n(x)\ge-2q(x)$，在 $I$ 上有共同常数下界。因此 $\{d_n\le-\delta\}$ 必须占正比例。分别按 Lebesgue 测度和步长 $r^{-2}$ 的计数测度读，即得第 1 节的两项结论。

若 C 成立，则每一实际切线有自己的尺度律，故压力在一切 $t>0$ 为零，(10) 和 Laplace 唯一性给 $d\equiv0$。还有一个关键的精确协变性。以 $\lambda=1/\sqrt x$ 作新长度单位，所有动量和质量乘 $\lambda$，$r$ 变为 $r/\lambda=\sqrt n$，$A$ 乘 $\lambda$，$Q$ 除以 $\lambda$。最后两式直接由传递时间和真面位置能量换元得到，也是 [07 真磁点稿 (7) 前][point]的换元。单磁波 (1) 中的新自变量恰为 $x'=1$，波振幅至多多出共同场单位，在 Rayleigh 商中抵消。固定切线换单位后仍是它自身，故 $d_n(x)=d_n(1)$。由 (6) 第一行即得声称的全 $x$ 一致收敛。这里的固定切线还满足 $q(x)=\Delta-1/2$，由 $K_X(t)\propto t^{-2\Delta}$ 的 Laplace 表示立得。因此实测的高角试波能量在固定时为 $2n+2\Delta+o(1)$。

## 6　尚缺的估计

有限角下已经有 (3) 和 (7) 的正项。对指定试波，这些只自动给出 $2n+1+q(x)+o(1)$，第一个 $q$ 来自动量壳的精确内积。无论角多高，第二个 $q$ 仍须从标架的真实运动取得。其平均要求为
$$
            x^2\|\Lambda J f_x\|^2\ \ge\ \|m f_x\|^2 .
$$
按 (10) 和 07 判据，在所有实际切线上逐 $x$ 证明它就足够。只有非负性尚未给出此式。若从时钟入手，则允许完全跳过任意多的整数角，也允许每一保留角上出现相对测度趋零的坏半径。办法仍须控制标架项或在指定单磁波上直接给出锐下界。没有从单磁扇区的下界推断整个奇扇区的下界，也没有得到 C。

[frame]: ../../20261211-ising-c4-05/boost/spin.md
[channel]: ../../20261211-ising-c4-07-radial-comparison/ground/channel.md
[gauss]: ../../20261211-ising-c4-07-radial-comparison/ground/gaussian.md
[point]: ../../20261211-ising-c4-07-radial-comparison/ground/point.md
[boundary]: ../../20261211-ising-c4-07-radial-comparison/ground/boundary.md
[count]: ../../20261213-single-source-dynamics/work/counting.md

