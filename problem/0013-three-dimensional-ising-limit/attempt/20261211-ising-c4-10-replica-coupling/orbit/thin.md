# 一张薄片上的真空差与全平面一次绝对误差

ising-10，Lacia。任一实际磁切线。沿用[过线段截面 (1)–(7)](section.md)全部候选前提，以及 07 [两端重心 (1)](../../20261211-ising-c4-07-radial-comparison/shell/bridge.md)、t16x [位置偏移 (1)–(2)](../../20261211-ising-kac-fold/generator/offset.md)。全篇不要求首态判据、纯幂或任何位置型在光面上的定量收敛。横向测度为实际面积。

## 两个中心

取 $s,t>0$，$r=s+t$，$w=s/r$，$R=(|h|^2+r^2)^{1/2}$。记
$$
    G_X(s,t;h)=V(s,t,h)-2L(s)
$$
为截面稿的差，$L$ 中两磁点的高度是 $0,r$，水平位置是 $0,h$。其中 $V$ 的二次权相对于**连线交点**。令 $B_s^x(y)=D_y u_s^x$，积分按真面标记 $M(dy)$ 及底面概率。则
$$
 \boxed{\begin{aligned}
 G_X(s,t;h)&=2r P_X(R,w)+B_X(s,t;h),\\
 B_X(s,t;h)&= E\!\int
       [y\cdot(y-h)-st] B_s^0(y) B_t^h(y)\,M(dy),\\
 \int_{\mathbb R^2}|B_X(s,t;h)|\,d^2h
                &\le C\{s^{3/2}g_X(s)\, t^{3/2}g_X(t)
                                  +st\,rK_X(r)\}\\
                &\le C r^3 K_X(r).
 \end{aligned}}                                                     \tag{1}
$$
此处 $B_X$ 仅为误差核，勿与首谱算子混用。上盖里没有随层数变化的常数，也没有改成各标记逐点有界。

确实，令 $\gamma_h(dy)= E[B_s^0(y) B_t^h(y)M(dy)]$。它是正测度，总质量 $N_h=-r K'_X(R)/R$，一阶矩为 $w h N_h$。故
$$
   \int y\cdot(y-h)\,d\gamma_h =
           \int |y-wh|^2 d\gamma_h -w(1-w)|h|^2 N_h.
$$
进一步扣掉 $st N_h$，才是截面稿 (2) 的前两项，特别该项不可省略。对后一项用
$$
         \int N_h\,d^2h=2\pi r K_X(r).
$$
对前一项，t16x 位置偏移稿允许用绝对距离，给
$$
 J_s^+(y)=\int |x-y|B_s^x(y)\,d^2x,\qquad
 E[(J_s^+(y))^2 M(dy)]\le C s^3 K_X(s)\,d^2y .
$$
以共同平移将第一磁端也在一枚面积为一的窗中平均，Tonelli 后按标记位置平移回原点，正好用到 $E[J_s^+(y)J_t^+(y)M(dy)]$ 的常数密度。形式上可先对两端半径及标记相对距离作有限截断，在三个位置的联合平移不变测度上分别以第一磁端和标记位置作原点；相对变量之间行列式为一。用 Cauchy 后单调去掉截断，得 (1)。最后用滑动幂 $g_X(s)\le C(r/s)^\beta g_X(r)$。

在 $s=t$ 时还有精确总量
$$
       \int B_X(s,s;h)\,d^2 h
                     = j_X(s)-4\pi s^3 K_X(2s) .                    \tag{2}
$$
$j_X$ 是位置偏移稿 (1) 的有号向量平方密度。证明同上，仅将两份绝对距离换成位移向量后作内积。若已有尺度律，磁点为首态及其平移公式给 $B_X=0$，此时 $j_X(s)$ 本身仍严格正。

## 去掉厚度

对任意固定 $H<\infty$，一致于 $0<w<1$ 和切线，
$$
 \boxed{\qquad
   \int_{|h|\le H}
       \left|\frac{G_X(rw,r(1-w);h)}{2r}
                          -P_X(|h|,w)\right|\,d^2h
                       \le C r^2 K_X(r) ,
            \qquad 0<r\le1 .
       \qquad}                                                       \tag{3}
$$
同式在整个平面也成立。事实上，t16w [单条线段 (1)](../../20261211-conformal-locality/light/single.md)在单位距离的积分公式以及同一公式微分一次给
$$
           |P_X(u,w)|+|u\partial_u P_X(u,w)|\le C K_X(u).
$$
按长度单位换元只须在 $u=1$ 看原公式，微分只增加一个 Laplace 变量因子，不损两端可积性。故 $|h|\le r$ 的误差由 $\int_0^{2r} x K_X(x)\,dx\le C r^2K_X(r)$ 支付，其余至多 $C r^2\int_r^\infty K_X(x)\,dx/x$。两者用滑动幂及 (1) 得证。全平面结论只说差可积，不说各项本身可积。

## 一个固定窗便足够

设 $\psi$ 是任何固定非零非负有界 Schwartz 函数，或有界非负紧支窗，非零按面积读。则在以上及 t16w [中点判据 (1)–(5)](../../20261211-conformal-locality/escape/length/README.md)、02 [原格回归 (6)–(7)](../../20261211-ising-c4-02-entropy/balance/return.md)及 07 [固定点选择](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)的候选输入下，
$$
 \boxed{\quad
  \text{完整 C}\quad\Longleftrightarrow\quad
   \liminf_{r\downarrow0}\frac1r\int\psi(h)\,
                     G_X(r/2,r/2;h)\,d^2h\le0
                         \quad\text{对每条实际切线 }X .
   \quad}                                                           \tag{4}
$$
例如可取一枚指定高斯窗，不需要任意窄的窗。右边的下极限其实是极限。若 C 失败，对该窗必有一条切线使左边所测的未除厚度积分在**每个充分小的正实厚度**都至少为 $c r$。尚无排除此情形的上盖。

证明时记 $x\in\mathbb R$，
$$
  \bar K_X(e^x)=\int\psi(h)K_X(e^x|h|)\,d^2h,\qquad
  \bar P_X(e^x)=\int\psi(h)P_X(e^x|h|,1/2)\,d^2h .
$$
(3) 给出 (4) 右侧恰为 $\bar P_X(1)\le0$。$\bar K_X$ 保留滑动幂、对数导数上盖和跨切线连续性，且 $\bar K_X(e^{-l})>e^l\bar K_X(1)$ 对 $l>0$ 成立。后者逐个距离用磁质量表示及正质量非空即得。由 t16w [中点正余量 (1)](../../20261211-conformal-locality/escape/length/upper.md)在 $\log |h|+x$ 处取非负平均，得到
$$
 \bar P_X(e^x)+\frac{e^{-2Dx}}{4\pi}\partial_x
       \left[\pi\bar F_D(x)-\int_0^\infty k(l)\bar F_D(x-l)\,dl\right]
       \ge0,\qquad \bar F_D(x)=e^{2Dx}\bar K_X(e^x),                 \tag{5}
$$
$k(l)=2/\sqrt{e^{2l}-1}$，$D>1/2$ 任意。因 $e^{-2D(x+\log |h|)}$ 的额外因子与真核的相同幂抵消，窗不必带任何维数权。对每条非固定切线，(5) 仍严格。没有把 $\bar K$ 当作另一条实际切线的二点。

令 $\bar\nu(X)$ 为方程
$$
        \int_0^\infty k(l)\left[1-e^{-2Dl}
               \frac{\bar K_X(e^{-l})}{\bar K_X(1)}\right]dl=0
$$
的唯一根 $D>1/2$，$\bar A(X)$ 为左端在该根处的正导数。与中点判据同理，根、导数均连续，根在紧正段且严格大于 $1/2$，沿轨道有有界连续一次导数。将 (5) 在 $x=0$ 处取比较参数 $\bar\nu(X)$，先将参数看作常数，再用隐函数公式。共同换元在 $\bar K$ 的比值中消去，故
$$
         \frac{\bar P_X(1)}{\bar A(X)\bar K_X(1)}
                           \ge \dot{\bar\nu}(X)/(4\pi)
$$
在非固定处严格。若 (4) 右侧成立，导数全域非正且在非固定处严格负。C 若失败，02 的非零回归测度支于非固定集，该有界连续函数的轨道导数单边有号，按该稿 (6)–(7) 可积且积分为零，矛盾。反向若 C 成立则唯一切线固定，$P$ 消失，直接用 (3)。末尾按[原题单位和混合矩归约](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)恢复全部量词。
