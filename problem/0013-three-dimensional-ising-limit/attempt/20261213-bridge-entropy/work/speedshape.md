# 两次变速的次序差在真面二次范数中收敛

## 1　结论

固定题定最近邻临界三维模型的一条实际磁切线。沿用[二次时钟稿第 5–8 节](timedilation.md)、t16y [二次权 (2)–(5)][bracket]、[磁速度 (1)–(4)][velocity]、t16v [二次位置图 (1)–(2)][graph]及各自的候选前提。以下也是纸面候选。记真面磁窗为 $\xi(f)$，$f\in C_c^\infty(\mathbb R^2)$，$P_s=e^{-sA}$ 为物理传递，$E_t=e^{-tB}$ 为真实热浴的变速极限，
$$
        w(x)=1+|x|^2,\qquad B=D^*wD .
$$
从两个普通收缩出发，有任意宽高比下的强极限
$$
 \boxed{\quad
   \frac{P_sE_t-E_tP_s}{2st}\,\xi(f)
       \longrightarrow \mathcal R(f):=\xi(\mathscr L f)+V(f),
       \qquad \mathscr L f=-\operatorname{div}(x f).
 \quad}                                                           \tag{1}
$$
这里 $s,t>0$ 任意同时趋零。还有只需二次时钟热流和一个物理生成元的强极限
$$
 \begin{aligned}
 \frac{A E_t\xi(f)-B E_t\xi(f/w)}t
       &\longrightarrow -2\mathcal R(f),\\
 \frac12\big[E_{\theta t}A B E_t
                   -B E_{\theta t} A E_t\big]\xi(f)
       &\longrightarrow \mathcal R(f)
                    \qquad(0<\theta_0\le\theta\le\theta_1<\infty).
 \end{aligned}                                                     \tag{2}
$$
上式均为 $L^2(\pi)$ 收敛，$\pi$ 为零面律。即使不知 $A\xi(f)$ 有二次意义，也不必选择低能或正高度测试向量。特别取 $\theta=1$，可用一枚时钟的离散谱计算该向量的**全范数**。第 5 节给出只含两点及四次正时间更新的一个平方损失。尚不能使它等于零。

## 2　磁点法向展开在倾斜高度上的使用

令 $p_a(x)=P_a\xi(x)$，$a>0$，按正高度壳代表理解。以下 $\partial_{x_j}$ 永远先固定 $a$。置
$$
 U(a,x)=\tfrac12D^*|y-x|^2 Dp_a(x),\qquad
 R(a,x)=x\cdot\nabla_x p_a(x)+U(a,x)/a .
$$
由[二次时钟稿 (8)–(9)](timedilation.md)所用的向量式，
$$
 Bp_a(x)=w(x)A p_a(x)+2a R(a,x),\qquad
 R(a,f):=\int f(x)R(a,x)\,dx\longrightarrow\mathcal R(f).            \tag{3}
$$
常高时第一项可对 $x$ 分部积分。需把第二式用于 $a=s+t w(x)$。

先说明在每个紧片 $K$ 上，对每个固定 $j\ge0$，
$$
 \left\|(a\partial_a)^j R(a,f)\right\|_2\le C_{K,j}\|f\|_{C^1},
 \qquad 0<a\le1,\quad\operatorname{supp} f\subset K.                \tag{4}
$$
第一项由分部积分和 $\|(aA)^jP_a\|_{2\to2}\le C_j$ 得到。第二项用[二次权稿 (4) 的两档估计][bracket]，说明其阶数和窗范数。该处为 $j=0,2$ 估计 $a^{j-1}\partial_a^j U(a,f)$，在磁端只用 $a^j\partial_a^j X(x,a)/g(a)$ 有一个支在 $(x,a)$ 旁半径 $a/4$ 内、上确界一致有界的有号壳代表。[点插入的固定壳表示][point]给任意固定阶同一性质，故每一阶都能原样使用以下估计。在 $|x-y|\ge C a$ 的各档，取磁端到半盒侧顶壁的相对影响，再在远片开孔，正窗支配与 $j=0$ 相同。在 $|x-y|\le 2 C a$ 用 $a$ 作单位，磁端离面有固定余量，故该档费用至多 $C_{K,j}a g(a)\|f\|_\infty$。远档仍用[速度稿 (6) 的逐档估计][velocity]，每个有号磁端的上盖只多 $C_j$，窗只按绝对值进入两端的协方差积分，取上确界后以固定的稍大正窗盖住。该估计的小档与大档分别可和。这里既不微分开孔，也不微分二幂截断。由此得到 (4)。若把上确界换成任意共同固定有限阶的窗范数，以下证明只须相应增加分部积分次数。

在 $\log a$ 上，一阶差商的余项由二阶导数控制。先固定步长用 (3)，再送步长到零，逐阶得 $(a\partial_a)^j R(a,f)\to0$ 对所有 $j\ge1$ 成立。$p_a(f)$ 也有同样的正阶结论，零阶极限是 $\xi(f)$。

给 $h(x)=s+t w(x)$，$s,t\ge0$，$s+t>0$，记
$$
 R_h(f)=\int f(x)R(h(x),x)\,dx,\quad
 X_h(f)=\int f(x)p_{h(x)}(x)\,dx.
$$
当 $s+t\downarrow0$，一致于两者比例，有
$$
 \begin{split}
 R_h(f)&\to\mathcal R(f),\qquad X_h(f)\to\xi(f),\\
 \int f(x)[(a\partial_a)^j R(a,x)]_{a=h(x)}\,dx&\to0
                                                       \quad(j\ge1).
 \end{split}                                                       \tag{5}
$$
这里不能直接把常高弱窗结果代入曲面。写 $\rho=s+t$，以光滑截断将 $u\mapsto R(\rho u,x)$ 限在一个正紧区间，截断在 $h(x)/\rho$ 的整个值域附近为一，向两侧延零再周期化。关于 $u$ 的第 $n$ 个 Fourier 系数与任意面窗 $g$ 配对，按 (4) 有 $C_N(1+|n|)^{-N}\|g\|_{C^1}$ 上盖。代入 $u=h(x)/\rho$ 时，面窗变成 $f$ 乘相位，$C^1$ 至多多付 $C(1+|n|)$。固定 $n$ 后这些窗构成紧族，故常高收敛可一致使用。取 $N\ge4$ 后求和即得 (5)。正阶导数和 $p_a$ 同理。对每个固定正 $\rho$，点壳及其固定阶导数在该区间光滑，故 Fourier 代入与普通积分一致。

## 3　变速热流与不等高的物理推进

置
$$
 S(s,t;f)=2\int f(x)(s+t w(x))R(s+t w(x),x)\,dx,\qquad
 Y_t(f)=X_{t w}(f)-E_t\xi(f).
$$
由 (5)，
$$
 \begin{aligned}
 S(0,t;f)/t,\quad \partial_t S(0,t;f)&\longrightarrow 2\mathcal R(w f),\\
 \partial_s S(s,t;f)&\longrightarrow 2\mathcal R(f),\\
 \|\partial_t^2 S(0,t;f)\|_2 &\le C_f/t .
 \end{aligned}                                                     \tag{6}
$$
特别第二行允许任意宽高比。由 (3)，
$$
 (\partial_t+B)X_{s+t w}(f)=S(s,t;f),\qquad
 X_{s+t w}(f)=E_tP_s\xi(f)+\int_0^t E_{t-u}S(s,u;f)\,du .           \tag{7}
$$
在正高度上可以在 $B$ 图中积分，由正高度壳和[二次位置图][graph]对壳的识别可知。到原点用 (5) 和 (6) 即可。取 $s=0$ 得
$$
 \begin{split}
 t^{-2}Y_t(f)&\to\mathcal R(w f),\qquad
 t^{-1}Y_t'(f)\to2\mathcal R(w f),\\
 \|B Y_t(f)\|_2+\|A Y_t(f)\|_2&=o(t),\\
 \|B Y_t'(f)\|_2+\|A Y_t'(f)\|_2&=o(1).
 \end{split}                                                       \tag{8}
$$
前两项分别由积分 (7) 和将其导数移到 $S$ 后的积分给出，零端 $S(0,0;f)=0$。因 $B Y=S-Y'$，第二行的 $B$ 项成立。为证第三行，记 $Z(u)=\partial_u S(0,u;f)$，则
$$
 B Y_t'=(I-E_t) Z(t)
        +\int_0^t B E_{t-u}\,[Z(u)-Z(t)]\,du .
$$
在 $u\le t/2$ 使用 $Z$ 的强极限及 $\|B E_{t-u}\|\le C/t$。在 $t/2<u<t$ 另有 $\|Z(u)-Z(t)\|\le C(t-u)/t$。换元 $u/t$ 后由支配收敛得 $o(1)$，也证明了该式在 $B$ 图中合法。两处 $A$ 项皆由[二次位置图 (1)][graph]的 $\|A v\|\le C\|(I+B)v\|$ 得到。

## 4　强交换子

由 (7) 及 $P_s X_{t w}=X_{s+t w}$，
$$
 (P_sE_t-E_tP_s)\xi(f)
   =(I-P_s)Y_t(f)+
       \int_0^t E_{t-u}[S(s,u;f)-S(0,u;f)]\,du .
$$
第一项范数至多 $s\|A Y_t(f)\|=o(st)$。第二项中差除以 $s$ 一致强趋 $2\mathcal R(f)$，由 (6) 的第二行。对这个固定极限向量，左侧热流在整个积分段上一致强趋恒等。得 (1)。

再令 $G_t=A E_t\xi(f)-B E_t\xi(f/w)$。从 (3) 得
$$
 G_t=-S(0,t;f/w)-A Y_t(f)+B Y_t(f/w).
$$
按 (6)、(8)，$G_t/t$ 和 $G_t'$ 都强趋 $-2\mathcal R(f)$。注意 $w$ 只乘窗一次。于是
$$
 (E_{\theta t}A B E_t - B E_{\theta t} A E_t)\xi(f)
            =-E_{\theta t}G_t'-B E_{\theta t}G_t .
$$
后一项为 $o(1)$，因为 $G_t/t$ 强收敛，$tB E_{\theta t}$ 一致有界且强趋零。得 (2)。这并未宣称 $A E_t\xi(f)$ 在 $B$ 的算子域内。

## 5　正时间读数的一枚无零点窗

选一枚非负偶实光滑紧支面窗 $\varphi$，积分一。令 $\varphi_a(x)=a^{-2}\varphi(x/a)$，固定
$$
                  f=\int_{1}^{2}\varphi_a*\varphi_a\,da .
$$
于是 $\widehat f(k)>0$ 处处成立，因为被积式为实平方，固定 $k$ 时该整函数在 $a=0$ 等于一。置 $F=\xi(f)$、$L=\xi(\mathscr L f)$、$d=-\langle F,L\rangle/\|F\|^2$、$N=L+d F$。这些只用两点即可计算。$F$ 非零由正二点知。由 (1) 的反对称性，$\langle F,\mathcal R(f)\rangle=0$。因此
$$
 \boxed{\qquad
 \begin{aligned}
 \|V(f)-d F\|_2^2
   &= \lim_{s,t\downarrow0}\left\{
    \frac{\langle F,(E_tP_{2s}E_t+P_sE_{2t}P_s-2E_tP_sE_tP_s)F\rangle}
                   {4s^2t^2}
      -\frac{\langle N,(P_s E_t-E_tP_s)F\rangle}{st}
      +\|N\|_2^2\right\}.
 \end{aligned}
 \qquad}                                                          \tag{9}
$$
这是把 (1) 减去 $N$ 后取平方，在实二次空间展开。等价地，取 $B$ 的实标准正交本征基 $v_j$、本征值 $\lambda_j$，令 $a_{ij}=\langle v_i,A v_j\rangle$，$F_j,N_j$ 为相应坐标。由 (2) 的 $\theta=1$ 有
$$
 \|V(f)-d F\|_2^2
  =\lim_{t\downarrow0}\sum_i\left|
   \tfrac12\sum_j e^{-t(\lambda_i+\lambda_j)}
                  (\lambda_j-\lambda_i)a_{ij}F_j-N_i\right|^2.     \tag{10}
$$
对每个 $t>0$，先对输入作谱截断，正时间热流和图上盖保证在二次范数中撤去截断。这里能在**全部输出**上取平方再过零时间，故小时间高谱不另留一份待定损失。

若 (9) 或 (10) 读零，则 $V(f)=d\,\xi(f)$，由平移等变得到全部平移窗。令 $Z=V-d\,\xi$。由[单腿速度 (2)][velocity]和单位方片的平移一致上盖，$Z$ 在 Schwartz 窗上定义连续的二次向量值缓增分布。逐个标量化后 $\widehat f\,\widehat Z=0$，在任意频率紧片上可除去 $\widehat f$，所以 $Z=0$。接[单腿速度 (4)][velocity]即得该条线固定。反向在尺度律下 $d$ 等于磁维数，平方为零。若每条实际切线都读零，即接[固定端选择](selection.md)得 C。

本页取得的是以真实有序热更新恢复伸缩速度及其范数。单站热浴保持递增性只能分别约束各次序的正输入。式 (9) 的首项含交错次序的负系数，现有单站响应正性未给出使整个平方消失的上盖。

[bracket]: ../../20261211-scale-rigidity/traceprobe/bracket.md
[velocity]: ../../20261211-scale-rigidity/traceprobe/velocity.md
[graph]: ../../20261211-tangent-uniqueness/harnack/rotation/radial.md
[point]: ../../20261211-conformal-locality/local/point.md
