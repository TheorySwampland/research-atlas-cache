# 面源的对数积分伸缩速度有统一正下盖

使用[三次能量的分配 (1)、(6)](loss.md)，10 端[实速度 (1)、(5)](../../../20261211-ising-c4-10-replica-coupling/tilt/speed.md)、[三标权 (1)–(2)](../../../20261211-ising-c4-10-replica-coupling/tilt/triple.md)、[三标投影 (1)](../../../20261211-ising-c4-10-replica-coupling/tilt/probe.md)、[Markov 核 (4)](../../../20261211-ising-c4-10-replica-coupling/tilt/operator.md)，以及 t13t [分离平移 (2)](../../../20261211-conformal-locality/local/translation.md)等候选输入。最近邻三维临界原格的实际磁切线 $X$，真实平面迹，磁单位可任取。下文不假设尺度律。

## 结论

令 $f$ 是非负光滑紧支面密度，$q=Q_X$，$f_s(x)=e^{-2s} f(e^{-s}x)$，并记
$$
        B(f)=\left.\partial_s\right|_0 q(f_s),\qquad
        H(f)=q(f)-Dq(f)[f].
$$
对每个 $T\in(0,\infty]$，存在与面窗形状、强度、切线和单位无关的 $c,C>0$，使
$$
   \boxed{\quad
       c\left(|f|-\frac{q(Tf)}T\right)
        \le\int_0^T B(tf)\,\frac{dt}{t^2}
        \le C\left(|f|-\frac{q(Tf)}T\right).
       \quad}                                                       \tag{1}
$$
$T=\infty$ 时用 $q(Tf)/T=0$。设 $F_X(f)$ 为[磁荷的对数积分](kernel.md)。特别地，
$$
    \boxed{\qquad
          c\,|f|\le -\partial_s|_0 F_X(f_s)\le C\,|f|.
         \qquad}                                                    \tag{2}
$$
上盖已有 10 端逐剂量的 $B(f)\le C H(f)$。新增的是全部前缀积分和完整对数积分的严格下盖。**未得** $B(f)\ge c H(f)$ 的逐剂量下盖，也未证明 (2) 的比值与形状无关。

## 两标很近时的零场三标权

按[三标权 (1)–(2)](../../../20261211-ising-c4-10-replica-coupling/tilt/triple.md)记 $P_{xyu}(h)$，其中前两点标法向腿，$r=|x-y|$，$D=\operatorname{diam}(x,y,u)$，三点在同平面。对 $h=tf$，令 $U_t$ 如[分配稿](loss.md)。使用
$$
 \begin{aligned}
       2B(h)&=\iiint h(x)h(y)h(u) P_{xyu}(h)\,d^2x\,d^2y\,d^2u,\\
       0\le P_{xyu}(0)-P_{xyu}(h)
           &\le C K(D)[U_t(x)+U_t(y)+U_t(u)],\qquad
                  P_{xyu}(h)\ge0 .
 \end{aligned}                                                       \tag{3}
$$
若所用的三标核只按有限测试取极限，可在三标分离紧集上先取对应的正测度，其由 $C K(D)$ 支配，正规核可取几乎处处版本。对以下估计只须在每个 $t$ 分别取到 (3)，最终积分的两端均不依赖这份选择。

存在统一 $\tau>0$，使
$$
          \boxed{\quad
       |x-u|\le \tau D\quad\Longrightarrow\quad
                   P_{xyu}(0)+P_{uyx}(0)\ge c_0 K(D)
             \quad}                                                  \tag{4}
$$
于互异点成立。设 $\partial_x^\perp$ 表只把 $x$ 沿共同法线移出的导数，记
$$
     M(x,u,y)=-D^3 q(0)(x,u,y)
        = K(x-y)+K(u-y)
                  -\mathcal L_X\big((X(x)X(u)-K(x-u))X(y)\big).
$$
此式用体场的分离点密度，$\mathcal L_X$ 是[归一远腿](../../transport/charge.md)。[三标投影 (1)](../../../20261211-ising-c4-10-replica-coupling/tilt/probe.md)在零场给
$$
          P_{xyu}(0)/r^2=\partial_x^\perp\partial_y^\perp M .
$$
确实两法向半差作用在含这两点的配对及带远腿三点上，另两份配对消失。按平移不变性，
$$
      \frac{P_{xyu}(0)}{|x-y|^2}+\frac{P_{uyx}(0)}{|u-y|^2}
                          =-(\partial_y^\perp)^2 M .               \tag{5}
$$
这里只微分第三枚远离近对的点，避免分别估计近对法向导数的损失。前两项贡献为 $-K'(r)/r-K'(|u-y|)/|u-y|$，至少 $c K(D)/D^2$。可用[磁质量表示 (1)](../../../20261211-conformal-locality/light/scalar.md)的 $-sK'(s)\ge K(s)$，亦可用 $K$ 的凸递减和滑动幂，在充分大固定倍处取割线。

余项对 (5) 至多贡献 $C(|x-u|/D)^\gamma K(D)/D^2$。说明这一步的统一性。令 $l=|x-u|$，先将近对各标投到互不交的半宽 $c l$ 的清洁壳，乘积范数至多 $C K(l)$。中心化偶乘积再投到包住这两点、半宽小固定倍 $D$ 的壳，由[偶混合 (2)–(3)](../../thermal/even.md)其范数至多 $C (l/D)^\gamma K(D)$。$y$ 标投到另一个不交的 $D$ 量级小壳，范数至多 $C\sqrt{K(D)}$。可先把点换成任意足够小的单位质量体窗，再按[开壳分隔](../../box/markov.md)和原格投影上盖传到切线。在 $y$ 的壳外留两个互不交的平移层，[平移公式 (2)](../../../20261211-conformal-locality/local/translation.md)对二次导数给两个范数为 $C/D$ 的有界乘数。先在有限远窗求导，最后用[远端逼近及一次范数 (2)–(3)](../../transport/charge.md)传递，各固定阶在小邻域内一致。$\mathcal L_X$ 对直径 $O(D)$ 读数的范数至多 $C/\sqrt{K(D)}$。乘起即得上述误差。点窗缩至零由[分离核导数](thin.md#分离三次核)或同一平移上盖再多取一阶保证。取 $\tau$ 充分小后由 (5) 得 (4)。

## 三点能量中短边所占份额

对任意无原子面测度 $\mu$，有
$$
          E_3(\mu)\le C_\tau
                 \int_{|x-u|\le \tau D} K(D)\,\mu(dx)\mu(du)\mu(dy).
                                                                    \tag{6}
$$
在直径 $[r,2r)$，$r$ 二幂，以边长 $\eta r$ 的方盒分组，$\eta$ 远小于 $\tau$。同[能量稿 (2)](loss.md)选质量最大的一枚 $I$ 及距它至少 $r/4$ 的一枚 $J$。三盒的质量积至多 $\mu(I)^2\mu(J)$。把两点都放进 $I$、一点放进 $J$，全部三角形都满足短边条件，直径在 $[r/8,4r]$，$K$ 可比。每个 $I,J$ 至多被 $C_\eta$ 组三盒使用，对各二幂 $r$ 也只有固定次重叠。得 (6)。

取 $\delta$ 足够小，三点均在 $W_t=\{U_t\le\delta\}$ 时，(3) 的两份误差之和可在 (4) 中吸收。由正性，将 (3) 的积分限于三点均弱且边 $xu$ 短的区域，在交换 $x,u$ 后取平均。记 $b_t=tf\mathbf1_{W_t}$，由 (6) 得到对每个 $t>0$ 的下盖
$$
                           B(tf)\ge c E_3(b_t).                    \tag{7}
$$
对 (7) 用 $dt/t^2$ 积分及[能量分配 (6)](loss.md)即得 (1) 下盖。上盖沿用 10 端[几何速度 (1)](../../../20261211-ising-c4-10-replica-coupling/tilt/speed.md)及 $-(q(tf)/t)'=H(tf)/t^2$。由[对数积分 (4)–(5)](../../../20261211-ising-c4-10-replica-coupling/tilt/operator.md)即得 (2)。

## 单位及局部方向

从 (1) 对任一非负非增强度权 $w(t)$ 有
$$
     \int_0^\infty w(t) B(tf)\frac{dt}{t^2}
         \asymp\int_0^\infty w(t) H(tf)\frac{dt}{t^2}.
$$
用前缀指标的正混合即可。对单一平面上的非负有限测度 $\mu$，若有紧支及[质量上盖 (1)](kernel.md)，$d>b$，则 (2) 的积分版本
$$
     c\,|\mu|\log\lambda\le
      F_X(\mu)-F_X((\lambda\,\cdot)_\#\mu)
                         \le C\,|\mu|\log\lambda\qquad(\lambda>1)
$$
也成立。先在正面窗上沿 $s$ 积分，再平面内磨光传递。对不到二维的测度，没有要求三标核在这份奇异测度下另有一致极限。
