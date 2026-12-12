# 局域角窗的合成及降能估计

这里在任意普通伸缩不变概率下工作，用 c4-08 [增广网][aug]、[伸缩搬运][net]及本端[正质量表示][rep]和[窄管坐标][tube]。本页只讨论候选的补充结论。单条切线没有另行给定尺度律时，不在单纤维上取 $W_\delta$。写 $\Omega$ 为直积分真空，$D$ 为能量，$E_L=\mathbf1_{D\le L}$。令
$$
   u=(t-x^1)/\sqrt2,\qquad v=(t+x^1)/\sqrt2,\qquad
   s=(p^0+p^1)/\sqrt2,\qquad b=(p^0-p^1)/\sqrt2 .
$$
$W_\delta$ 将动量送到 $(s,\delta^2 b,\delta k)$，故在实位置上把 $(u,v,y)$ 送到 $(u,\delta^{-2}v,\delta^{-1}y)$。$R_\theta$ 表空间旋转及其酉实现。取单个有界局域元 $B$，支在紧含于 $v>0$ 的某个有界菱形中，也可同时改用 $v<0$。令
$$
   B_{\delta,\theta}=\operatorname{Ad}(R_\theta W_\delta)B,\quad
   C_{\delta,\theta}=\int h(x)\alpha_x(B_{\delta,\theta})\,d^3x ,
$$
其中 $\alpha$ 为实平移，$\widehat h(p)=\int e^{ip\cdot x}h(x)\,d^3x$ 光滑紧支，时间转移处在 $[-H,-\gamma]$，$H>\gamma>0$。可以只作实验室时间卷积，此时 $h$ 是时间 Schwartz 窗乘空间点质量，同一证明适用。所有算子积分用强积分。取角测度 $d\theta$，距离 $d$ 为短弧长。

## 一致角估计

对 $0<\delta\le1$，每个固定 $L<\infty$ 及 $g\in L^2(S^1)$，有
$$
 \begin{split}
 \int\|C_{\delta,\theta}\xi\|^2\,d\theta
       &\le C_L\delta\|\xi\|^2\qquad(\xi=E_L\xi),\\
 F_\delta(g)&=\delta^{-1/2}\int\overline{g(\theta)}C_{\delta,\theta}\,d\theta,\\
 \|F_\delta(g)E_L\|+\|F_\delta(g)^*E_L\|
       &\le C'_L\|g\|_2 .                                         \tag{1}
 \end{split}
$$
常数可统一于一组有共同有界支撑、共同 $v$ 正下界和算子范数上界的 $B$，以及共同转移带和有界 Schwartz 半范数的 $h$。不在整个 Hilbert 空间上取统一算子范数。

事实上若 $d=d(\theta,\phi)$，则
$$
       \|[C_{\delta,\theta},C_{\delta,\phi}^*]\|
                    \le C_N(1+d/\delta)^{-N}.                      \tag{2}
$$
可用不同两组 $B,h$，同号 $v$，也可任取伴随。证明取两个原支撑点，变换后写成
$$
      z_i=\delta^{-2}v_i n_i+\delta^{-1}y_i e_i+u_i\bar n_i,
$$
$n_i=(1,\omega_i)/\sqrt2$，$\bar n_i=(1,-\omega_i)/\sqrt2$，$e_i=(0,\omega_i^\perp)$。两点差的 Minkowski 平方至多
$$
       -c\delta^{-4}d^2+C\delta^{-3}d+C\delta^{-2}.
$$
其中 $n_i\cdot e_j=O(d)$ 用于第二项。当 $d/\delta$ 足够大时，允许两点各另加欧氏长度至多 $\eta d^2/\delta^2$ 的位移，$\eta>0$ 充分小仍类空，因两点的欧氏长度为 $O(\delta^{-2})$。故卷积中的近部交换，尾部用 Schwartz 衰减与有界算子范数。小的 $d/\delta$ 直接用常数。得到 (2) 后的角核行列积分均为 $O(\delta)$。

令 $N_\delta=\int C_{\delta,\theta}^*C_{\delta,\theta}\,d\theta$。如[整面估计 (1)][detector] 的 Buchholz 型归纳，展开 $\|N_\delta\xi\|^2$，交换中间两项，交换子项由 (2) 至多 $C\delta\langle\xi,N_\delta\xi\rangle$。余项用 Cauchy 后至多
$$
    \iint\|C_{\delta,\theta}C_{\delta,\phi}\xi\|^2d\phi d\theta
        \le C_{L-\gamma}\delta\langle\xi,N_\delta\xi\rangle
$$
依归纳假设。能量 $L<\gamma$ 时为零，故 (1) 首行由平方比较得出。第二个上盖用 Cauchy 与降能，再用伴随至多升 $H$ 的谱支撑。$F_\delta$ 的算子范数常数可取 $C(1+L)^{1/2}$。同时对分离的两个固定闭角弧上的 $g_1,g_2$，两个 $F_\delta$ 及其伴随间交换子的算子范数为 $O_N(\delta^N)\|g_1\|_2\|g_2\|_2$，仅限两组同号 $v$。

在 $g$ 支于一份固定短弧时，可把能量轴换成任一固定未来类时单位向量，只要仍有共同的严格负转移带。按任一这样的轴截定能带均等价到常数。这允许使用小的类空转移片，但这类磨光后的算子和其伴随都杀掉真空，下一节的真空波才专取实验室正、负能量窗。

## 角合成的真空波形

在翻号偶去真空部分写 $d^2\mathbf p\,dm/(2p^0)$ 的正质量表示，重数为 $\mathcal V$，见[内部表示][rep]。取 $B$ 翻号偶，$B^*\Omega$ 去掉逐纤维真空分量后为 $\psi(s,k,m)$，采用适配 $s$ 的标架。另要求 $\psi$ 的任意阶能量矩有限。取 $B$ 先作小的时空紧支光滑卷积可保证这一点而保留 $v$ 方向。设 $r=|\mathbf p|$，$\varphi=\arg\mathbf p$。输出的静止标架取沿当前空间动量方向的适配标架，即把 $\mathbf p$ 旋到正第一轴后用固定 $s$ 标架。这个选取使空间旋转只移角坐标。

固定 $\delta$，用酉坐标
$$
   (\mathcal J_\delta z)(r,\varphi,\xi)
       =\left(\frac{\delta r}{E_\delta}\right)^{1/2}
                           z(r,\varphi,\delta\xi),\qquad
   E_\delta=\sqrt{r^2+\delta^2\xi^2} .
$$
目标测度为 $\tfrac12dr\,d\varphi\,d\xi$。取 $a(p)=\overline{\widehat h(-p)}$。则有强极限
$$
  \boxed{\quad
  \mathcal J_\delta F_\delta(g)^*\Omega
     \longrightarrow
    g(\varphi)\,a(r,r\omega_\varphi)\,
          \frac1r\int_{\mathbb R}\psi(\sqrt2 r,k,\xi)\,dk .
       \quad}                                                     \tag{3}
$$
这是变化的质量坐标内的极限。原物理空间中这些向量弱趋零。

证明从共同的 $L^2$ 上盖开始，独立于 (1)。给 $\psi$ 按原能量 $E=(s+(\xi^2+k^2)/(2s))/\sqrt2$ 截到 $E\le H_0$。实验室窗的输出有 $p^0\in[\gamma,H]$。若 $\delta H_0\le c\gamma$，由 $p^0=(s+\delta^2 b)/\sqrt2$ 和 $|k|\le H_0$，角 $\theta$ 的被积向量在输出方向上只占 $|\varphi-\theta|\le C_\gamma\delta H_0$。反向空间轴的动量已由 $p^1_{\rm axial}=(s-\delta^2 b)/\sqrt2$ 正下界排除。较大 $H_0$ 时按整个圆周估计。由角变量逐点 Cauchy 后对输出积分，
$$
  \left\|\delta^{-1/2}
        \int g(\theta)a(P) R_\theta W_\delta\psi\,d\theta\right\|
      \le C\sqrt{1+H_0}\,\|g\|_2\|\psi\| .
$$
二幂能带相加，得到源端 $D^\beta$ 图范数上盖，任取 $\beta>1/2$，在零端用 $1+D$。右端 (3) 由 $k$ 变量的带权 Cauchy 同样有界。故只需对光滑紧支的 $g,\psi$ 核对，$\psi$ 可避开 $s=0,\xi=0$，且重数截到有限组旋转特征。

写 $\theta=\varphi-\delta\lambda$。对每一有贡献的紧输入，$r$ 在离零紧带，$\lambda$ 在有界区间内，输入坐标为
$$
       s=(E_\delta+r\cos(\delta\lambda))/\sqrt2,\qquad
       k=r\sin(\delta\lambda)/\delta,\qquad m_{\rm in}=\xi .
$$
$W_\delta$ 的动量系数为 $\delta^{-1}$，换到 $\mathcal J_\delta$、乘上角系数及 $d\theta$ 后余下 $\sqrt{r/E_\delta}$。源端标架经推进和伸缩对应到按 $\omega_\theta$ 适配的输出标架。它与按 $\omega_\varphi$ 适配的输出标架的相对旋转趋于恒等。具体两条归一纵轴分别为 $m n_i/(p\cdot n_i)-p/m$，$n_i=(1,-\omega_i)/\sqrt2$，其欧氏静止系夹角的余弦为 $1-m^2(n_1\cdot n_2)/((p\cdot n_1)(p\cdot n_2))$，此处 $m=\delta\xi$，分母有正下界。方向取同一保向约定。故以 $k=r\lambda$ 换元、支配收敛得 (3)。原空间弱收敛由撤去任意小正质量带后范数趋零和[零质量排除](fiber.md)得到。

## 可得的源

用一枚固定的小菱形，允许的 $B$ 的复线性组合在上述平移图范数里给稠密的偶源波。先取略小的菱形，逐纤维由 Reeh–Schlieder 取 Hilbert 稠密性，直积分允许中心有界权。作共同小时间磨光后从 Hilbert 范数到每个固定图范数连续，最后使磨光宽度趋零，取翻号偶投影即可。于是 (3) 的右侧在 $a$ 非零的壳片上给稠密的波形，可以先取 $\psi$ 在 $k$ 上为积分一的紧窗。可固定 $v$ 的正号或负号分别实现。这里的逼近不控制 $B$ 的算子范数随精度的增长，也不同时指定另一共轭顺序的波。

[aug]: ../../20261211-ising-c4-08-even-spectrum/ward/algebra.md
[net]: ../../20261211-ising-c4-08-even-spectrum/net.md
[rep]: ../global/angle.md
[tube]: ../metric/tube.md
[detector]: ../metric/detector.md
