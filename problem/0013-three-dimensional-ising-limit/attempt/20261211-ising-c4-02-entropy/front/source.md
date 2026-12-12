# 零长度点源的有限自旋部分

Lacia，`ising-02`。在题定三维最近邻单位耦合、精确临界、零场、无限体积自由态的实际磁切线上，用增广网。也可在 t16x [最小磁权](../../20261211-ising-kac-fold/mellin/weight.md)的直积分中使用。采用该端[点源 (2)–(4)](../../20261211-ising-kac-fold/mellin/source.md)、[对照核 (3)–(5)](../../20261211-ising-kac-fold/mellin/kernel.md)、t16w [转动支撑 (4)](../../20261211-conformal-locality/midpoint/direction.md#转动的支撑性质)、[无零长度](../../20261211-conformal-locality/midpoint/exclude.md)、07 [质量有限传播 (3)](../../20261211-ising-c4-07-radial-comparison/wave/propagation.md)、[静止轴选择](../../20261211-ising-c4-07-radial-comparison/global/angle.md#内部表示)、06 [双截锥实空间交 (1)–(3)](../../20261211-c4-06-exterior-response/disk/intersection.md)及各自候选输入。在各扇区使用其相应版本，静止轴的诱导表示只需 Poincaré 群，保留实际质量谱和重数。所读版本依次为 `63e9556c`、`86930640`、`e27e43c8`、`186bbba2`、`8fe56ada`、`ace32825`、`098cc302`。

## 两个结论

在正质量内部空间，写 $M$ 为质量，$S$ 为有号整数静止自旋，$\mathcal J=MS$，$\Lambda^2=\mu(x^2)$ 是内部位置方差。设 $w$ 属于质量一阶型域的反对偶，消去所有支在 $0<l\le\Lambda\le L<\infty$ 的型域向量，$l,L$ 任意。第一条为
$$
      \boxed{\qquad Sw=jw,\quad j\in\mathbb Z\setminus\{0\}
                       \quad\Longrightarrow\quad w=0 .\qquad}       \tag{1}
$$
这里不能自行把一个点源先投到有号自旋行，投影后未必仍是点源。

第二条适用于可能混合的有限自旋。设 $j\ge0$，$\mathbf1_{|S|\le j}w=w$，并且对每个 $L>0$，
$$
                 \|\mathbf1_{M\le L} w\|\le C L^\sigma,\qquad
                                    0<\sigma<1/2 .
$$
要求 $w$ 在右楔反酉给出的内部实结构下为实。其复化可分两份作，实结构保持 $|S|$ 带及支撑条件。取未来零向量 $n=(1,\mathbf n)/\sqrt2$，$|\mathbf n|=1$。在以 $n$ 为光轴的适配标架中，用 $b_n=p\cdot n$ 定义
$$
           W_n(f)(p)=(i b_n)^j\widehat f(p)w ,
         \qquad \widehat f(p)=\int e^{ip\cdot x}f(x)\,d^3x .
$$
这里同一 $w$ 是**在各自标架中**相同的内部截面。用实空间转动把基准轴送至该轴，横向选择也随之转动。则

$$
 \boxed{\begin{gathered}
       W_n(f)=n^{\mu_1}\cdots n^{\mu_j}
                         W_{\mu_1\ldots\mu_j}(f),\\
        W_{\mu_1\ldots\mu_j}\ \text{为实的对称无迹协变张量真空波},\\
        f\in C_c^\infty(Q_r;\mathbb R)\quad\Longrightarrow\quad
                         W_{\mu_1\ldots\mu_j}(f)\in V_{16r}.
 \end{gathered}}                                                     \tag{2}
$$
$Q_r$ 是原点半径 $r$ 的开菱形，$V_r$ 是其增广网 Tomita 实空间。直积分下结论为逐纤维实空间。对 $f_r(x)=r^{-3}f(x/r)$ 及任意固定 $m\ge0$，
$$
    \boxed{\quad
     \|(1+rP^0)^m W_{\mu_1\ldots\mu_j}(f_r)\|
                \le C_{f,j,m} r^{-j-1/2-\sigma} .
           \quad}                                                    \tag{3}
$$
$P^0$ 是物理时间能量。这是积分输入下的积分范数。没有在每条切线上取相同增幅。$j$ 仅须是自旋绝对值的上盖，无需先分出 $+j$ 与 $-j$。未从真空波推出共同域上的场算子。

## 定自旋的反局域性

取偶 Schwartz $\varphi$，$\varphi(0)=1$，逆 Fourier 支在 $[-1,1]$。令 $v_\epsilon=\varphi(\epsilon M)w$。则
$$
              \mathbf1_{\Lambda>\epsilon}v_\epsilon=0 .
$$
确实余弦波使长度支撑按速度一扩大。可先对 $\min(\Lambda,R)$ 用[内部型 (3)](../review/internal.md#无界抛物线)及 Lipschitz 光滑逼近，再用 07 传播 (3)。把支在 $(\epsilon,\infty)$ 的紧长度带的普通测试对 $\varphi(\epsilon M)$ 移槽，输出在质量型域，且支在正长度紧带，所以被 $w$ 消去。最后取紧带穷尽。

$Sv_\epsilon=j v_\epsilon$。由转动支撑式，$\mathcal J v_\epsilon$ 支在同一长度段，故 $M v_\epsilon$ 也支在那里。为说明这一步的局部性，若 $A=H(\mu(g))$、$0\le g\le x^2$ 光滑紧支，$H$ 在 $[0,\epsilon^2]$ 的邻域恒零，则 $Av_\epsilon=0$。对多乘子图测试 $u$，在 $\langle\mathcal J A^2 u,v_\epsilon\rangle$ 中用两次乘积法则，含 $A$ 及 $H'$ 的项全部为零。由测试稠密性得 $A^2\mathcal J v_\epsilon=0$。穷尽 $g,H$ 即得支撑，不要求 $\mathcal J$ 的谱投影保持长度带。

对 $|s|<\epsilon$ 再用传播，
$$
      e^{isM}v_\epsilon
         =\cos(sM)v_\epsilon+i\int_0^s\cos(tM)M v_\epsilon\,dt
                      \quad\text{支在 }\Lambda\le2\epsilon .
$$
与互补带任意普通向量配对是上半平面有界解析函数的连续边值。由零实段反射，它对所有实 $s$ 消失。由 Fourier 唯一性，每枚紧质量投影作用于 $v_\epsilon$ 后仍有此支撑。令 $\epsilon\downarrow0$，投影后的向量趋向 $w$ 在该带的普通值，故只支在零长度，由无零长度得零。证 (1)。其实只要在每个已有传播结论的 $v_\epsilon$ 上有 $M v_\epsilon$ 的同一支撑，就可以这样做。

## 方向多项式

对每个类时 $p$ 选保向保时 Lorentz 变换送到静止系，写 $n$ 在该静止系的坐标为 $(n'_0,n'_1,n'_2)$，$n'_0=b_n/M$。在基准静止标架中，以该轴适配的有号自旋 $k$ 分量与固定标架只差相位
$$
              \left(\frac{n'_1+i\,\operatorname{sgn}(k)n'_2}
                                   {n'_0}\right)^{|k|}
$$
或取反向约定时的一致共轭。因为静止平面中归一化的轴是 $(n'_1,n'_2)/n'_0$，横向由定向确定。这也由两根参考轴的 Wigner 旋转直接得到。故乘 $b_n^j$ 后是
$$
       M^j (n'_0)^{j-|k|}
                     (n'_1+i\,\operatorname{sgn}(k)n'_2)^{|k|}.
$$
这是关于 $n$ 的 $j$ 次齐次多项式，在零锥上取值。每个有号分量可有任意重数。送回原标架后仍然是多项式。齐次多项式在光锥上的限制恰由对称无迹系数唯一表示，因每份迹都含 $n^2$，取无迹分解后维数为 $2j+1$，同圆上 $-j,\ldots,j$ 的 Fourier 空间。也可直接用 $n_0^{j-|k|}(n_1\pm i n_2)^{|k|}$ 的限制作基。保向 Lorentz 协变由静止标架的搬运得到，缩放 $n$ 时分量乘同次幂。空间反射若不保留给定的 $w$，只把它与其反射列交换。

这一步不将任何裸负质量幂单独施于 $w$。事实上可用 $2j+1$ 枚固定实方向作插值取得全部张量系数。对单个方向由 $b_n\le\sqrt2 P^0$ 及 Schwartz 衰减，其图范数平方至多
$$
      C_N r^{-2j}\int\frac{d^2\boldsymbol p}{p^0}
          (1+rp^0)^{-N}\,d\langle w,\mathbf1_{dM} w\rangle .
$$
外变量的记号与 $db_n\,dk/b_n$ 等价。空间极坐标给质量 $M$ 处 $C\int_M^\infty(1+rE)^{-N}dE$。由质量累计上盖积分得至多 $C r^{-2j-1-2\sigma}$，证 (3)。因此插值在通常 Hilbert 空间成立。若 $W$ 全部为零，用任一方向、任意正质量紧带的外测试即得 $w=0$。

## 一侧实性与开弧

先固定一枚方向，不换标架。以 $u_n$ 为与 $b_n$ 相反的光坐标，即基准轴时 $u=(t-x)/\sqrt2,\ v=(t+x)/\sqrt2$，$b$ 共轭于 $v$。不含纵导数的常外波记为 $W^0(0)$。t16x 点源稿 (2)–(4) 及其第一轴实性证明在这个轴上只需要内部实结构。具体地
$$
 \begin{aligned}
     (\mu(g)-g(0))w&=0\quad\text{于质量型反对偶},\\
     \exp(ib\mu(g(Y+\cdot)))W^0(0)&=e^{ibg(0)}W^0(0)
                \quad\text{于 }(E^{1/2}(1+b)^l\mathcal H)^*
                    \text{ 的图配对意义}.
 \end{aligned}                                                       \tag{4}
$$
最后一式的测试域为 $\operatorname{Dom}(E^{1/2}(1+b)^l)$，$E=1+a+b$，$l$ 足够大。第一式由 $|\mu(g)-g(0)|\le C_g\Lambda^2$ 与质量梯度上盖的两端截断得到。第二式的普通测试横坐标先取 $Y=0$，再对偶延拓，$2\sigma<1$ 支付纵权下的负能量半阶。右楔反酉在适配标架上是内部实结构配横动量反号，模推进在 $b$ 上作正伸缩。故在正质量带上，外变量为常值乘内部实截面时，原楔与对楔的点配对实性正是普通标量外窗的快度移线，静止自旋在此不进入。沿紧质量带穷尽用 (4) 的图上盖。**没有**断言 $W^0$ 在不同光轴间为相同的标量波。

于是对任意真紧局域自伴测试 $B$，只要其整份定位与点 $p$ 严格类空，并且 $u_n-u_n(p)$ 在该定位上有同一严格符号，$W^0(p)$ 与 $B\Omega$ 的配对为实。正号时用在零附近恒零的剖面 $g$ 使定位落在变形对楔，负号时用相反符号的剖面使其落在变形楔。后者由原点楔反射转前者，因 $u,v$ 同时反号。两种剖面都固定波。可先取平移光滑的有界元，使用[剖面对偶](../../20261211-ising-c4-08-even-spectrum/ward/profile.md)及 t16x 同一图稳定性。平移点 $p$ 在小开邻域内变化时这些严格条件仍成立，实分布的纵导数仍为实。故 $W_n(f)$ 在 $f$ 为相应小实窗时仍有该实性，$i^j$ 正是实纵导数的因子。

最后取 06 两个外区，半径 $8r$、盘心在原点，坐标暂用 $t\pm x$，
$$
       O_+=\{t-x>8r,\ |\boldsymbol x|>|t+8r|\},\qquad
       O_-=\{t+x<-8r,\ |\boldsymbol x|>|t-8r|\}.
$$
对紧含于 $O_+$ 的任一有限局域词，取自伴部或虚部。对全部 $p\in Q_r$，其定位均与 $p$ 严格类空，且 $u_n-u_n(p)>0$ 在基准方向的一个开弧上成立。对 $O_-$ 的词，在反方向的一开弧用 $u_n-u_n(p)<0$。开弧可随该词变化。先取平移光滑，去磨光用 (3)。故固定实 $f$ 后，圆上三角多项式
$$
                 n\longmapsto \Im\langle W_n(f),B\Omega\rangle
$$
在相应开弧消失，必在全圆消失。每一枚实张量系数于是同时在两外区的辛正交补。06 实空间交给外正则盘局域，包含于 $V_{16r}$。直积分时可先插任意有界实中心权，或先取可数稠密测试表。证 (2)。

## 接口

在 t16x 对照核稿 (5) 中，$w_v(x)=e^{-izx}v$ 正是这里的输入，$\sigma=\Im z$。因而 (1) 排除非零定自旋。有限个自旋同时在场时，(2)–(3) 将问题送至真菱形内的最高角频，由 t16y 及 08 的传递估计处理。一般核内向量不一定能按有限个静止角截成核内向量。仍未控制无限自旋和近核，也不能据此把对照算子值域当成闭空间。

## 有限自旋的核

接 t16y [最高空间角 (3)](../../20261211-scale-rigidity/mirror/vacuum.md)（`2fdea5be`），采用其中真实零时圆盘 $\mathcal M(D_r)$ 的递推及其候选前提。这里的 $V_{16r}$ 正是 t16x [楔交 (4)–(5)](../../20261211-ising-kac-fold/modular/wedge.md)给出的增广盘实空间，毋须把磁算子独自生成的较小网与它等同。记 $\gamma$ 为该稿磁奇余幂与 t16x 对照核稿所用余幂的较小者。对极端最小磁权，$\mathcal E_{\rm fin}=\bigcup_{j\ge0}\mathbf1_{|S|\le j}\mathcal E$。则 t16x [核 (1)–(2)](../../20261211-ising-kac-fold/mellin/kernel.md) 的结论可将 $\mathcal E_0$ 换成 $\mathcal E_{\rm fin}$。具体地，
$$
  \boxed{\quad
     \ker\mathsf S(z)\cap\mathcal E_{\rm fin}
                  =\ker\mathsf S(z)\cap\mathcal E_0,\qquad
     0<\Im z<\min(1/2,\delta+\gamma).
  \quad}                                                            \tag{5}
$$
翻号偶部分整个 $0<\Im z<1/2$ 的有限自旋核为零。

事实上自旋上限可增至 $j\ge2$。把 $w_v$ 分为内部实部、虚部和翻号支，再按反射取真、赝两种张量。反酉共轭可能改变 $\Re z$ 的符号，此步只用各份仍是点源，且有相同的累计质量上盖。(2)–(3) 及固定能带上盖给最高空间角稿的两项前提，故每份磁奇波是同一纤维上一枚磁导数的倍数，赝支及磁偶支为零。取一个适配轴在正质量壳上消去 $(ib_n)^j$，合回后 $w_v=c(X)\Phi_X$。于是 $v$ 在零自旋行，可直接接对照核稿 (1)–(2)。尤其 $\Im z<\delta$ 时无有限自旋核，$z=i\delta$ 时有限自旋核恰为共同磁直线。这里的并未取闭包。
