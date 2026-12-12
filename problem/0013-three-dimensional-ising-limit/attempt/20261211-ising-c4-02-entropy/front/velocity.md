# 共同光荷谱带的推进速度和能量二次项

Lacia，`ising-02`。题定三维最近邻单位耦合、精确临界、零场、无限体积自由态的一枚实际磁切线，增广网。采用 t16y [共同谱带 (1)](../../20261211-scale-rigidity/traceprobe/band.md)及[平方根传播 (1)–(5)](../../20261211-scale-rigidity/traceprobe/tube.md)、[全角约束 (3)](hankel.md)、07 [非真空零壳排除](../../20261211-ising-c4-07-radial-comparison/massless/energy.md)及各自的候选前提。本文的谱微分和极限步骤只需传播及群表示。下文去真空。

## 五份交换读数

以 $P_\lambda=\mathbf1_{P\le\lambda}$ 表全部 $Q_n$ 的谱带交投影，$Y=\log P$，$Z=\sqrt P$。$P$ 在所用空间无零原子，由全角约束 (3) 的等距嵌入即得。记 $K_1,K_2$ 为两轴 Lorentz 推进的自伴生成元，$J$ 为空间转动。沿 $n$ 的推进 $e^{isK_n}$ 将时空的 $t+n\cdot x$ 乘 $e^s$。$H_u=u^0E-\mathbf u\cdot\mathbf p$ 为未来因果平移生成元，$E$ 是物理能量。

存在五个互相强对易、与 $P$ 强对易的有界自伴算子
$$
       D=(D_1,D_2),\qquad V=(V_0,\mathbf V),\qquad
       |D|\le1,\quad |\mathbf V|\le V_0\le1/4 .                     \tag{1}
$$
$D,\mathbf V$ 在空间转动下为向量，$V_0$ 为标量。置 $D_n=n\cdot D$，$V_u=u^0 V_0-\mathbf u\cdot\mathbf V$。对全部实 $s$，
$$
 \boxed{\begin{aligned}
   e^{-isY} K_n e^{isY}&=K_n+sD_n
                                   &&\text{在原算子域},\\
   e^{-isZ} H_u e^{isZ}&=H_u+sT_u+s^2 V_u
                                   &&\text{在原闭型域}.
 \end{aligned}}                                                      \tag{2}
$$
这里 $T_u$ 是 $\operatorname{Dom}\sqrt{H_u}$ 上的连续 Hermitian 型。对实 $f\in C_c^\infty(0,\infty)$，取 $W_s=e^{is f(Z)}$，则以下均为强预解极限，
$$
 \boxed{\begin{aligned}
      s^{-1} W_s^* K_n W_s &\longrightarrow \tfrac12 Z f'(Z)D_n,\\
      s^{-2} W_s^* H_u W_s &\longrightarrow f'(Z)^2 V_u,
                                      &&s\longrightarrow+\infty .
 \end{aligned}}                                                      \tag{3}
$$
还可将第二行的 $f(Z)$ 取为 $Z$。未得 $|D|=1$、$V=(1,D)/4$ 或不同方向 $Q_n$ 的强对易。

## 有限速度的微分

自伴 $X$ 下的传播宽度至多 $d$ 指 $A$ 在相距大于 $d$ 的两个 $X$ 谱段之间的矩阵块为零。若 $A$ 有界且有此性质，则
$$
       \left\|\partial_s^k(e^{-isX}Ae^{isX})\right\|
                                  \le d^k\|A\| .                    \tag{4}
$$
先对两端紧谱的单位向量取矩阵元。它在实轴模不超过 $\|A\|$，Fourier 支在 $[-d,d]$，由两端谱分割逼近看出。用 Bernstein 不等式即可。为固定常数，取 $b>d$，在 $[-b,b]$ 将 $i\xi$ 展成反周期 $2b$ 的 Fourier 级数，频率 $(k+1/2)\pi/b$，系数为 $(-1)^k b/(\pi^2(k+1/2)^2)$。绝对值和为 $b$，在 $\xi=b$ 代入即见。先乘频率空间的小光滑平台为一于 $[-d,d]$、支在 $(-b,b)$，即可把一阶导数写成实平移的这份可和组合。对分布也可先用反周期光滑近似单位，系数被同一可和列控制，内段上所有固定阶导数收敛。迭代并令 $b\downarrow d$，紧谱向量稠密及多一阶的上盖给算子范数导数。

推进 $U_t=e^{itK_n}$ 关于 $Y$ 的传播宽度至多 $|t|$，因 t16y 的 (5) 同时适用于 $U_t,U_t^*$。故 $e^{-isY}U_t e^{isY}-U_t$ 的范数至多 $|ts|$，按群差商的有界性判定域，$e^{isY}$ 保持 $\operatorname{Dom}K_n$。除以 $it$ 令 $t\to0$，由 (4) 的二阶上盖，极限对 $s$ 仿射，差斜率有界自伴，范数至多一。再用相位加法得它与 $Y$ 强对易。不同轴的线性关系可在群光滑核上比较，因全部一阶生成元的共同域在相位下保持，且在此域李代数关系线性成立。故有 (2) 首行，暂只知各方向收缩。

对 $C_t=\cos(t\sqrt{H_u})$ 取 $X=Z$，传播宽度为至多 $c|t|$，$c=\sqrt{u^0+|\mathbf u|}/2$。设
$$
       q_t(s)=\frac2{t^2}\langle e^{isZ}x,(1-C_t)e^{isZ}x\rangle .
$$
$q_t\ge0$，$|q_t''|\le2c^2\|x\|^2$，故 $|q_t'|\le2c\|x\|\sqrt{q_t}$。于是 $\sqrt{q_t(s)}\le\sqrt{q_t(0)}+c|s|\|x\|$。对 $x$ 在型域，Fatou 得相位保型域，再由谱支配把 $q_t$ 换为能量型。由 (4) 有 $|q_t'''|\le2c^3|t|\|x\|^2$，所以极限是二次以下的多项式。极化后，二次系数 $V_u$ 满足 $0\le V_u\le c^2$，一次系数按
$$
          |T_u[x]|\le 2\sqrt{V_u[x]}\|\sqrt{H_u}x\|
$$
在型域连续。相位加法给 $V_u$ 与 $Z$ 对易。可先在 $\operatorname{Dom}\sqrt E$ 上比较不同方向，存在公共二次系数向量，$V_u=u^0 V_0-\mathbf u\cdot\mathbf V$。取时间轴及全部光向即得 $V_0\le1/4$ 和因果锥的型不等式。

## 链式与强极限

对 $K_n$，由 (2) 首行作 Fourier 积分，$g\in C_c^\infty(\mathbb R)$ 有 $[K_n,g(Y)]=-i g'(Y)D_n$。取 $g(y)=f(e^{y/2})$，右侧有界且与相位对易，故 (3) 首行在共轭后恰为 $K_n/s$ 加所示极限。对 $H=H_u$ 在型域上有
$$
       [e^{iaZ},[H,e^{ibZ}]]
                   =-2ab\, e^{i(a+b)Z}V_u .
$$
这是 (2) 第二行依次代 $a,b,a+b$ 取混合差。用已得的相位型上盖作 Fourier 积分，
$$
        [f(Z),[H,f(Z)]]=2 f'(Z)^2 V_u .
$$
$f(Z)$ 是型域上的有界乘子。右侧与 $f(Z)$ 对易，故 $W_s^* H W_s$ 在型域上为精确二次式，二次项为 $f'(Z)^2 V_u$，一次项仍为连续型。

记该二次项为 $V_*$，一次型为 $T_*$，$A_s=s^{-2}W_s^*HW_s$。仅由型在固定测试上收敛不能直接断言强预解收敛。取 $\gamma>0$，$y_s=(\gamma+A_s)^{-1}x$。则 $\|y_s\|$ 和 $\|\sqrt H W_s y_s\|/s$ 有界，故 $\|\sqrt H y_s\|/s$ 有界，用相位 $-s$ 的型上盖即可。沿任意弱聚点 $y$，$y_s/s$ 在型域中弱趋零。对固定型域测试 $v$，
$$
   \langle v,x\rangle=\langle v,(\gamma+V_*)y_s\rangle
       +T_*(v,y_s/s)+s^{-2}\langle\sqrt H v,\sqrt H y_s\rangle .
$$
后两项趋零，故 $y=(\gamma+V_*)^{-1}x$。在每个 $\gamma$ 均有这一弱收敛。以邻近两个 $\gamma$ 的差商逼近负的预解平方，误差对 $A_s\ge0$ 一致，故范数也收敛。得 (3)。此步也适用于 $f(Z)=Z$。

## 交换性

对 $s\to+\infty$，(3) 给出缩参后的群酉在每个固定参数上的强收敛。不需要在无界二阶生成元共同域上写李括号。

* 三份平移在共轭以前交换，故极限的相位酉交换。取 $f(Z)=Z$ 得各 $V$ 互相对易。
* 推进之间先用 $e^{isY}$ 共轭，两个参数各除以 $s$。在 Lorentz 群中交换四元积的对数为一份 $O(s^{-2})$ 转动加 $O(s^{-3})$ 的余项。用局部第二类坐标拆成一次转动和两次推进，转动与 $Y$ 对易，推进经共轭后为 $K_i+sD_i$。故交换四元积仍强趋一，前者用强连续，后者用有界扰动和原推进的强连续。因此 $D_i$ 互相对易。
* 推进与平移用同一个 $W_s$，推进参数除以 $s$、平移参数除以 $s^2$。交换四元积是一份参数 $O(s^{-3})$ 的平移。其共轭强趋一，由 (3) 和缩放后生成元在固定向量上谱尾紧即可。任一实平移可用固定的三根未来因果向量及实系数表示。故 $(Z/2) f'(Z)D_i$ 与 $f'(Z)^2V_u$ 对易。取 $f'$ 在任一正紧段为一，在该段上消去 $Z/2$，再穷尽。

最后按可数稠密方向及共同谱演算，由所有方向的型上盖得到 (1)。旋转协变直接由 $P$ 与旋转对易及 (2) 的唯一系数。
