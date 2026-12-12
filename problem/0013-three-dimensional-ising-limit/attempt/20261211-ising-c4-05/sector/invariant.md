# 任一非零时空方向的不变态

**ising-05，Lacia，候选证明。** 沿用[固定轴底态稿](ground.md)的全部输入。这里不需要[单点动量模型](point.md)。在 [07 沿空间直线不变的态](../../20261211-ising-c4-07-radial-comparison/massless/ground.md)的基础上，补出类时及零方向。

## 命题

在能量紧序列表示 $\mathcal L$ 中，若单位向量 $w$ 在有界物理能带内，局域态对某个 $v\ne0$ 满足
$$
      \langle w,U(sv)\pi(A)U(-sv)w\rangle
              =\langle w,\pi(A)w\rangle
                    \quad(s\in\mathbb R,\ A\in\mathfrak A_Y),
$$
则
$$
       \boxed{\qquad \langle w,\pi(A)w\rangle
                  =\langle\Omega_Y,A\Omega_Y\rangle .\qquad}       \tag{1}
$$
这里只要求态不变，允许 $w$ 在总平移下运动。类空方向由 07 稿直接得到。固定 Lorentz 搬运不改变结论，因为有界能带仍有界，且共同有界支撑的局域列仍是这类列，因而 $\mathfrak B$ 保持。原网真空在固定变换下保持，目标真空副本亦然，参见 [07 楔模算子的变化](../../20261211-ising-c4-07-radial-comparison/cone/flip.md#楔模算子的变化)。故余下只证 $v=d$ 和 $v=n+d$，$n,d$ 为相反的归一零轴。

## 斜率由不变性确定

按[底态稿](ground.md#辅助角)将 $w$ 作为 $\mathcal K=L^2((1,2);\mathcal L)$ 的常值向量。其对 $\mathfrak B_I$ 的态对同一方向不变，由局域代数的弱稠密性和角乘法得到。下文也适用于 $\mathcal K$ 中任一有界物理能带、对 $\mathfrak B_I$ 的态具有此不变性的单位向量 $z$。

记角变量为 $t\in(1,2)$。在有限多条轴 $r=r(t)=c t$ 上工作，$0<|c|\le1$。逐轴按普通角参数换元使用 $Q_r,D_r,F_R=H_{r,y f_R}$。系数可随轴依赖，换元只须在各个固定 $c$ 分别进行。$Q_r$ 与 $D_s$、$P$ 和角乘法强交换，$D_s$ 与 $F_R$ 强交换，见[底态稿](ground.md)。令 $\mathbb E_z(X)$ 表在 $z$ 上的型期望。对任一有界实角乘子 $m$，
$$
                  \mathbb E_z\big(m\,i[P\cdot v,F_R]\big)=0.       \tag{2}
$$
确实 $F_R$ 从属于 $\mathfrak B_I$，先用其实谱有界截断乘 $m$，对不变性求导。导数用 $z$ 的有界能量即可。送截断到无穷，因 $z,(P\cdot v)z$ 在同一物理紧带，$F_R$ 对这两向量有定义。这里不把不变性传至未证明从属于此代数的固定轴荷。

令 $m$ 仍为任意有界实角乘子。由 $[b_r,F_R]=0$ 和 $i[k_r,F_R]=H_{r,(y f_R)'}$，(2) 给
$$
 \lim_R\mathbb E_z\big(m\,i[a,F_R]\big)=\mathbb E_z(m Z_r),\qquad
 Z_r=\begin{cases}
       0 & (v=d),\\
       -2r Q_r/(2+r^2) &(v=n+d).
     \end{cases}                                                   \tag{3}
$$
第二式用了 $P\cdot(n+d)=b_r+r k_r+(1+r^2/2)a$。所有乘子在各有界带上使用。

## 两轴比较

取另一轴 $s=r+h$。对 $Q_s=b_s-D_s$ 使用 [07 二次式 (4)–(5)](../../20261211-ising-c4-07-radial-comparison/massless/ordinary.md#角方向的凸性)，以 $e^{im F_R}$ 共轭后令 $R\to\infty$。按[底态稿 (4)](ground.md#辅助角)同样的下半连续及 (3)，得到
$$
     0\le\mathbb E_z\left(
         Q_s+m(-hQ_r+h^2 Z_r/2)+m^2h^2 Q_r/4\right).
$$
$h$ 是两个不同系数之差乘 $t$，故每一对轴的 $1/h$ 有界。零方向取 $m=2/h$，类时取 $m=2(1+rh/(2+r^2))/h$，依次得到
$$
       \mathbb E_z(Q_s)\ge\mathbb E_z(Q_r),\qquad
       \mathbb E_z(Q_s)\ge
              \mathbb E_z\big((1+rh/(2+r^2))^2 Q_r\big).           \tag{4}
$$
两式分别适用于上述两种 $v$。

任一 $Q_r,Q_s$ 与角乘法的共同谱投影 $F$ 属于 $\mathfrak B_I$ 且与物理平移强交换。故 $Fw$ 非零时，其归一化也满足对 $z$ 的要求。于是 (4) 是 $w$ 的联合谱上逐点不等式，取违反片的指标即可。对零方向交换 $r=t$ 与 $s=-t$，立即有 $Q_t=Q_{-t}$ 于此谱上。对类时方向，逐点除以 $2+s^2$，用
$$
    \frac{2+r^2}{2+s^2}\left(1+\frac{rh}{2+r^2}\right)^2
             =1-\frac{2h^2}{(2+r^2)(2+s^2)} .
$$
沿 $r_i=(1-2i/N)t$，$0\le i\le N$，取奇数 $N$ 以避开常值零轴。各步上式之积至少为 $(1-8/N^2)^N$，$N\ge3$。端点的分母相同，故送 $N\to\infty$ 并反向比较，仍得
$$
                        (Q_t-Q_{-t})w=0 .                           \tag{5}
$$
这里每个奇数 $N$ 用有限个相互强交换的量即够，端点谱关系可取可数交。

由[底态稿末节](ground.md#横移)，$(Q_t-Q_{-t})/(2t)$ 实现横向空间平移的同一共轭作用，故 (5) 给原态的横移不变性。应用 07 的空间直线唯一性得 (1)。
