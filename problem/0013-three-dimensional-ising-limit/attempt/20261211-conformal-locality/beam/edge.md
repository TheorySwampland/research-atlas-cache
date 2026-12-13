# 固定一轴的局部光向动量为零时只有真空态

Lacia。题定三维最近邻、单位耦合、精确临界、零场无限体积自由态的实际磁切线列 $X_i\to X$，采用 07 [能量紧空间的局部正规性 (1)][local]、[固定一轴的远荷 (1)][far]、[普通角约化 (1)][angle]、[普通角 (1)–(5)][ordinary]、[从属性 (1)][inside]和[空间直线唯一性 (1)][ground]及各自的候选输入。尤其用非负剖面荷、二重对易子的速度等号及共同能带上的整线应力等式。不先设极限表示全局真空正规。

## 结论

令 $\mathcal L$ 为 07 的物理能量紧超积，$P$ 为平移生成元，$\mathfrak B=\pi(\mathfrak A_X)''$ 为局域列生成的全局代数。取固定未来光向 $n$，写
$$
 Q_*=\lim_{R\to\infty} H_{n,\chi(y/R)},\qquad
 D_*=P\cdot n-Q_* .
$$
这里极限是在 $\mathcal L$ 内先取每个固定窗的荷，再在 $P\cdot n$ 有界带取强极限。$0\le\chi\le1$ 为光滑紧支平顶窗，沿两半轴单调。由远荷稿 $D_*\ge0$，它的酉与 $\mathfrak B$ 和全部平移对易。则对每个 $z\in\ker Q_*$，
$$
 \boxed{\quad \langle z,\pi(A)z\rangle
               =\|z\|^2\langle\Omega_X,A\Omega_X\rangle
                                 \quad(A\in\mathfrak A_X).\quad}    \tag{1}
$$
因此此核包含在全局真空副本的中心支撑中。此处 $n$ 可事先固定，不作零测集豁免。不需要 $Q_*$ 自己从属于 $\mathfrak B$。也没有把没有横向逃逸的真空副本当作全部真空副本。

## 一条固定方向与两条普通方向

取 $d$ 为反向光向，$d\cdot n=1$，$e$ 为正交空间单位矢量，$e^2=-1$。记
$$
 n(t)=n+t e+t^2 d/2,\qquad e(t)=e+t d .
$$
在 $\mathcal K=L^2(I;\mathcal L)$ 上取 $I=(1,2)$。下标 $t,t+1$ 表 07 普通角稿中的第零轴、第一轴。写
$$
 b_s=P\cdot n(s),\qquad k_s=-P\cdot e(s),\qquad a=P\cdot d,
 \qquad Q_s=b_s-D_s\quad(s=t,t+1) .
$$
$Q_s$ 是普通角空间上的有限位置总荷。$D_s$ 的酉与物理平移、$\mathfrak B$ 及角乘法对易。由从属性稿，各实光滑紧横剖面 $H_{s,g}$ 从属于 $\mathfrak B_I=\mathfrak B\vee L^\infty(I)$。故 $D_*$ 的常值作用与这两方向的所有 $H_{s,g}$ 强对易。$Q_*,Q_t,Q_{t+1}$ 及角乘法、物理动量有联合谱，因它们由三份远荷和物理动量给出，且 $D_*$ 与 $Q_s$ 及 $b_s$ 强对易。下文只对两条普通方向用从属性。

在 $\mathcal K$ 中，取物理能量有界的 $w\in\ker Q_*$。设 $s=t$ 或 $t+1$，$r$ 为另一普通参数或常数零。若 $r=0$，约定 $b_0=P\cdot n,\ D_0=D_*,\ Q_0=Q_*$。令
$$
       h=r-s,\quad g_R(y)=y\chi(y/R),\qquad
       U_R=\exp(iz H_{s,g_R}) ,
$$
$z$ 暂取有界实角乘子。$h$ 与 $1/h$ 均有界。对 $U_R w$ 使用 $b_r\ge D_r$。按普通角稿 (4)–(5)，
$$
  0\le \langle Q_r\rangle
   +\left\langle -hzH_{s,g'_R}
                     +\tfrac14 h^2z^2 H_{s,(g'_R)^2}\right\rangle
                +\tfrac12 Z_R(h^2 z),                              \tag{2}
$$
其中 $\langle\cdot\rangle$ 指 $w$ 的未归一型，$Z_R(\nu)$ 为同一能带代表上 $\nu\,i[a,H_{s,g_R}]$ 的型极限，角变量中把实乘子 $\nu$ 放在左边。说明这一步的量词。

* $b_r=b_s-hk_s+h^2a/2$，故共轭只需第 $s$ 轴两条公式。对 $r=0$，把原本的普通方向远荷换成 $D_*$ 完全够用，因 $D_*$ 与 $U_R$ 对易。$b_0$ 是固定物理动量，**没有**把原列固定方向的有限窗当成普通角的切片。
* 光滑紧频横窗的近似、$b_s$ 带及物理能量正谱截断与普通角稿相同。$Z_R(\nu)$ 在共同能带中可由配对的两槽各移动一次 $a$ 读出。判别式与 $\sup_R\|g_R'\|_\infty<\infty$ 给一致上盖。允许角乘子可先取有限阶梯，逐格取原列的共轭式，再由一致逼近处理本页连续有界的各系数。对 $a$ 的二次型传到极限时只用下半连续，所以 (2) 的方向保持。
* 当 $R\to\infty$，两份含 $g'_R$ 的荷都在所用带上强趋 $Q_s$。这是有限横读数上的有界逐点收敛，未让 $H_{s,g_R}$ 自身取强极限。

## 消去一次项

先取 $r=0,\ h=-s$。在 (2) 让 $z$ 等于任意实常数乘有界连续实权 $\nu$。此时常数项为零，二次项有界，且两种符号都可用。因此
$$
       \lim_{R\to\infty} Z_R(s^2\nu)
                             =-2\langle s\nu Q_s\rangle .            \tag{3}
$$
事实上在每个 $R$ 一次项就必须精确为零。现在取 $r$ 为另一普通方向。代 (3) 入 (2)，得到
$$
       0\le \left\langle Q_r+
             \left(-\frac{hr}{s}z+\frac{h^2 z^2}4\right) Q_s
                                                   \right\rangle .
$$
取 $z=2r/(sh)$，便有 $\langle Q_r\rangle\ge\langle(r/s)^2 Q_s\rangle$。以角权 $s/r$ 乘 $w$ 后交换两方向，得反向。三份 $Q$ 都与物理能量和角乘法强对易，故在 $\ker Q_*$ 上作为联合谱等式有
$$
        \boxed{\qquad Q_{t+1}=((t+1)/t)^2 Q_t .\qquad}              \tag{4}
$$
此式先在每个共同能量带上按极化读取，再取并集。

## 读出空间直线

对物理能量有界的单位向量 $z\in\mathcal L\cap\ker Q_*$，令 $w(t)=z$。按 (4)，
$\exp(iu(Q_{t+1}-((t+1)/t)^2Q_t))$ 固定 $w$，也固定 $w$ 乘任意角权。该酉在 $\mathfrak B_I$ 上的共轭是按角度的物理平移，位移为
$$
    u\,v(t),\qquad
    v(t)=n(t+1)-((t+1)/t)^2 n(t)
        =\left(1-\frac{(t+1)^2}{t^2}\right)n-\frac{t+1}{t}e .
$$
因为两份 $D$ 的酉均在交换子代数内，且与各 $b$ 强对易。于是对每枚固定局域 $A$、实 $u$，用任意角权得 $z$ 对 $A$ 的态在 $u\,v(t)$ 平移下几乎处处不变。物理平移的强连续性给**每个** $t\in I$，可统一选 $t=3/2$。

$v(t)^2=-(t+1)^2/t^2<0$。用一枚固定 Lorentz 变换转为纯空间直线，物理能量带至多扩大固定倍数。该变换在原列逐项使用，保持能量紧空间和真空，且将共同有界菱形送入共同有界菱形。局域正规稿的提升在固定 Lorentz 变换下相容，也可直接对时空磁指数酉检验再用局部正规性。因此 07 空间直线唯一性给 (1)。一般 $z$ 在此核中按物理能量截断即可。最后，态为目标真空的单位向量的循环表示就是该真空表示，故有文首的中心支撑结论。

[local]: ../../20261211-ising-c4-07-radial-comparison/massless/local.md
[far]: ../../20261211-ising-c4-07-radial-comparison/massless/tail.md
[angle]: ../../20261211-ising-c4-07-radial-comparison/massless/angle.md
[ordinary]: ../../20261211-ising-c4-07-radial-comparison/massless/ordinary.md
[inside]: ../../20261211-ising-c4-07-radial-comparison/massless/affiliation.md
[ground]: ../../20261211-ising-c4-07-radial-comparison/massless/ground.md
