# 横动量相位的整条跃变和临界积分

Lacia，ising-max-02。固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的一枚实际磁切线。采用增广网去真空，沿用本端[速度 (1)–(4)](../front/velocity.md)、[零旋转 (7)](../edge/joint.md)，t16y [横向截距 (1)](../../20261211-scale-rigidity/sphere/intercept.md)、[转轴坐标 (5) 前](../../20261211-scale-rigidity/sphere/curvature.md)，t16x [单向极限 (1)–(5)](../../20261211-ising-kac-fold/mellin/ray.md)、[横移积分 (3)–(5)](../../20261211-ising-kac-fold/mellin/carrier.md)及其候选前提。后四页的 Git blob 依次为 `78f0e613cccd`、`fcce4f0fb921`、`7cfcf70cb114`、`a6a65d1545ba`。不假设整未来锥标准、内部质量有密度或反向传播。本文的 $D_n$ 是**原物理空间**的推进速度，$D_x,D_y$ 是两个微分算子。

## 两侧

$n=e_1$，$b=(E-p_1)/2,\ k=p_2,\ z=\sqrt b,\ x=k/(2z),\ \rho=M/(2b)$。取
$$
        L=2\sqrt P,\qquad B_t=e^{i\sigma t x},\quad
              \sigma\in\{-1,1\},\quad D_x=-i\partial_x .
$$
对任意实数 $\ell$，在全部去真空空间强收敛
$$
 \boxed{\qquad
    B_t^*\mathbf1_{L\le t+\ell}B_t\ \longrightarrow\
       \mathbf1_{\rho<1}\mathbf1_{\sigma D_x\le\ell}
                       \qquad (t\to+\infty).
        \qquad}                                                     \tag{1}
$$
$\rho<1$ 上使用 t16y 截距。$\rho=1$ 没有谱质量，因 $db/b$ 和内部质量分开。补证 $\rho>1$。

取 $c^2+d^2=1,\ n'=(c^2-d^2,-2cd)$，$n'^\perp=(2cd,c^2-d^2)$。令 $N=K_{n'^\perp}-J$，$b'=(E-\mathbf p\cdot n')/2$，$u=(c+d x/z,\rho d)$。则
$$
 \begin{gathered}
        b'=z^2 |u|^2,\qquad N^2\le4b'Q_{n'},\\
 B_t^* N B_t/t\longrightarrow
           \pm\sigma z\,(c,-\rho d)\cdot u
                       \qquad \text{强预解}.                       \tag{2}
 \end{gathered}
$$
三份 $N,b',Q_{n'}$ 强交换。第一式是动量换轴。最后一式可在群酉上直接检验。对正推进和正转动搬动动量时，$x$ 的两轴推进导数为 $x/2,z(1+\rho^2)/2$，转动导数为 $z(\rho^2-1)/2$，合成所示函数。算子作用在波上时可能整体反号，无碍于平方。具体在 $e^{isN/t}$ 旁把乘子移到左侧，标量相位由可微性逐点收敛，模为一，余下群酉强趋一。这样不需控制静止自旋的大小。由于 $b'$ 与 $B_t$ 对易，(2) 可与 $b'$ 同取联合相位酉。

在 $\{L\le t+\ell\}$ 内必有 $2\sqrt{Q_{n'}}\le t+\ell$，因此也在 $N^2/t^2\le b'(1+\ell/t)^2$ 中。在 $\rho>1$ 的每个动量点选 $2c+d x/z=0$，此时 $d\ne0$ 且 $u=-(c,-\rho d)$。极限平方与 $b'$ 的比值为 $c^2+\rho^2 d^2>1$。每个固定方向上的严格违反区由联合谱收敛给出左侧投影强趋零，可先把比值同一留隙并限制 $b'$ 在正紧段。可数稠密方向的严格违反区覆盖 $\rho>1$。用闭线性张成即得 (1)。没有做变动方向的算子代入。

## 临界层的精确积分

换成纵坐标 $r=\log(2b/M)$ 与 $y=e^{r/2}x=k/\sqrt{2M}$，$D_y=-i\partial_y$。以 $d\nu(M)$ 表内部直积分的底测度，保留重数。物理测度 $db\,dk/b$ 变为
$$
                 \sqrt{2M}\,dr\,dy\,d\nu(M).
$$
适配标架中 $U_s=e^{isK_n}$ 使 $r\mapsto r+s$，$y$ 保持不动。$v\in\operatorname{Dom}K_n$ 时，以 $v_0$ 表其 $r=0$ 的 Hilbert 值一阶 Sobolev 迹，配对用 $\sqrt{2M}\,dy\,d\nu(M)$。预先任取 $0<c<C<\infty$、连续紧支 $G$，则
$$
 \boxed{\begin{aligned}
 &\lim_{T\to\infty}\int_{cT}^{CT}
       \big\|\sqrt{1-D_n}\ G(L-t) B_t v\big\|^2\,dt\\
 &\hspace{15mm}
       =2\log(C/c)
          \left\langle v_0,
             \left(\int_{\sigma D_y}^{\infty}|G(u)|^2du\right)v_0
          \right\rangle .
 \end{aligned}}                                                     \tag{3}
$$
$t$ 未除以区间长度，右侧读累计量。特别同时涵盖横移积分 (3) 的零迹情形及 $\rho>1$ 支撑的零迹情形。若 $v_0\ne0$，可选一枚 $G$ 得严格正值。

### 证明

置 $\alpha=e^{s/2},\ L_s=\alpha^{-1}U_s L U_s^*,\ D_n(s)=U_sD_nU_s^*$。在紧实 $s$ 区间，用 $U_s^* B_T=B_{\alpha T} U_s^*$、$U_s D_x U_s^*=\alpha D_x$ 及 (1) 得
$$
       B_T^*\mathbf1_{L_s\le T+\ell} B_T
                 \ \longrightarrow\
                     \mathbf1_{r+s>0}\mathbf1_{\sigma D_x\le\ell}.
                                                                    \tag{4}
$$
固定非负 $g\in C_c^\infty(\mathbb R)$，$F(q)=\int_q^\infty g(u)du$。按 t16x (4) 或速度稿的一阶链式，以下正算子值测度在任一有限区间 $[a,b_1]$ 的积分为端点差，
$$
 \begin{aligned}
    A_{T,g}(ds)
      &=\tfrac12 B_T^*(1-D_n(s))L_s g(L_s-T) B_T\,ds ,\\
    A_{T,g}([a,b_1])
      &= B_T^*(F(L_{b_1}-T)-F(L_a-T)) B_T\\
      &\longrightarrow
                \mathbf1_{-b_1< r<-a}F(\sigma D_x).
 \end{aligned}                                                       \tag{5}
$$
最后一步由 (4) 对 $\ell$ 积分。该测度总量在任一段至多为 $\|g\|_1$ 倍单位。光滑假设可由同支撑略放大的光滑窗一致逼近撤掉，误差用一个共同非负平台的总量界控制。

对 $w(s)=U_s v$，(5) 可以用于连续变化的测试。具体由横移积分 (5) 的向量三角不等式，任何长度 $h$ 的子段 $I$ 上把 $w(s)$ 换成其左端值，误差的测度二次范数平方至多
$\|g\|_1 h\int_I\|w'(s)\|^2 ds$。求和后趋零。亦可在密度中把 $g$ 改为支撑在同一紧集、随 $s$ 一致连续变化的 $g_s$。先分段冻结，差用共同平台乘以变化模作上盖，配 $w$ 的积分由上述三角不等式一致控制，故可先固定分段后送 $T\to\infty$。极限右侧在 $s=-r$ 读 $w(-r)(r,y)=v(0,y)$，因端点抽样的平移量趋零，$v$ 在 $r$ 上有 Hilbert 值连续版本。这同时证明相应变测试的换元，无须在任一固定 $r$ 上选择间断代表。

在 $s\in[2\log c,2\log C]$ 用 $g_s(u)=\alpha |G(\alpha u)|^2$。由 $D_x=e^{r/2}D_y$，右侧的 $F_s(\sigma D_x)$ 于 $r=-s$ 恰为 (3) 的累计读数。左侧移回 $U_s$、令 $t=\alpha T$，得
$$
        \int_{cT}^{CT}
          \langle B_t v,(1-D_n)(L/t)|G(L-t)|^2 B_t v\rangle\,dt .
$$
窗内 $L/t=1+O_G(1/T)$，两份非负积分可乘法比较。得到 (3)。

## 适用边界

本页没有证明 $\Lambda$ 在大质量相位后的反向速度，也没有取 $M=2b$ 的内部算子截面极限。跃变面自身是零测集，(3) 来自对同轴推进的**整个**区间积分。它给出了在 $1-D_n$ 上保留有限带宽时，什么输入能在一次整倍率扫描中留下非零贡献。
