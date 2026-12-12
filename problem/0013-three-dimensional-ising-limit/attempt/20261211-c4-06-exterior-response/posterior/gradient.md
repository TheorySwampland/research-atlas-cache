# 单点法向能量把应力迹送到每个水平动量

**ising-06，Lacia，版本 1，2026-12-12 UTC。** 采用[动量稿](momentum.md)、[全分割的逐根消去](capacity.md)、[迹幅度稿 (3)、(5)](amplitude.md)及文末的 05 端候选输入。固定实际归一磁切线 $X$。在每个水平动量 $k$ 的全环带和中保留应力迹振幅。下文给出的上界允许任意有界区间上缺少迹下盖。

## 陈述

$\mathcal K_k$ 为水平动量空间，正时间生成元为 $\Lambda_k$。$C_{j,k}$ 为法向位移环带，$U_{t,k}$ 为高度 $t$ 的应力迹点的真面预测，按[动量稿 (4)–(6)](momentum.md)在纤维中读取。定义
$$
 \begin{aligned}
       S_a(k)&=\sum_{j\in\mathbb Z}e^{-a\Lambda_k}C_{j,k},
                     \qquad a>0,\\
       B(s)&=s^6 b_X(s),\qquad
       D_s=\sup_{u>0}\min(u/s,s/u)^\delta\sqrt{B(u)} .
 \end{aligned}
$$
$\delta>0$ 固定充分小。由[整面稿](capacity.md)，级数绝对收敛。取 05 端[单点法向能量空间][potential]在水平原点的 $\mathcal H_0$，读数 $F$ 的像记为 $v_0(F)$。所有空间复化，内积对第二槽线性。下文构造等距嵌入 $J_k:\mathcal K_k\to\mathcal H_0$。对所有 $a,k$，
$$
 \boxed{\begin{aligned}
  S_a(k)&=-2\int_0^\infty t\,W_{a,k}(t)\,dt,\\
  W_{a,k}(t)&= e^{-a\Lambda_k}\Lambda_k^{1/2}
                J_k^*J_0\Lambda_0^{1/2} U_{t,0},\\
       \|S_a(k)\|_k &\le C a^{-1} D_a\, e^{-a|k|/2} .
 \end{aligned}}                                                     \tag{1}
$$
积分为绝对范数积分，$S_a(k)$ 不依赖完整分割 $\chi$ 的选择。实际还得
$$
 \boxed{\qquad
   \|W_{a,k}(t)\|_k\le C a^{-3}D_t
       \begin{cases}
          (t/a)^{-2+\eta},& 0<t\le a,\\
          (t/a)^{-5/2},&t>a ,
       \end{cases}
 \qquad}                                                           \tag{2}
$$
其中 $\eta>0$ 可先固定，再缩小 $\delta$。式 (2) 在 $t\ll a$ 比直接应用两个等距嵌入多出超过半次幂。即使 $D_t$ 在全部尺度均为常数，直接上盖也不足以定义 (1)。

## 每个动量在同一能量空间内的位置

对任意正高度紧支有界读数 $F$ 写 $u_F=E[F\mid\xi]$，$(u_F)_k$ 表其纤维版本。根据[平方标定 (1)、(8)][square]，
$$
          \|v_0(\tau_x F)\|\le C_F(1+|x|)^{-3}.
$$
常数可取为由支撑和最低高度决定的常数乘 $\|F\|_\infty$。正高度壳上的磁点、应力点可用相同的有界壳代表。定义
$$
           J_k\Lambda_k^{1/2}(u_F)_k
                  =\int_{\mathbb R^2} e^{-ik\cdot x}v_0(\tau_x F)\,d^2x.
                                                                    \tag{3}
$$
用真面能量的光滑密度及平移协变，紧支连续柱函数的平移在能量中连续。一般 $F$ 可由同一有界支撑内的等幅度柱函数逼近。具体，先对两份固定列在正高度下用[法向能量 (1)][normal]的总能量收敛，因最低高度缓冲和半群平滑。由远尾统一上盖，对 $\|v_0(\tau_x F)\|$ 的一次积分也收敛。因而 (3) 可作为绝对积分理解。

(3) 的两份右端取内积，将第二个平移写成 $x+y$，再按 $x$ 积分，得到
$$
  \int e^{-ik\cdot y}\langle u_F,A\tau_y u_G\rangle\,d^2y
                     = ((u_F)_k,\Lambda_k (u_G)_k)_k .
$$
首式由[法向能量 (1)][normal]。对次式可先把 $F,G$ 的所有位置各向上移动一个小正量，再用正时间配对微分。因为两份能量的平移上盖 $(1+|x|)^{-3}(1+|x+y|)^{-3}$ 在二次积分中可积，在移动量的固定小区间常数统一。由此 (3) 保内积。它的定义域稠密，因取高度 $r>0$ 的有界局部面读数可得 $\Lambda_k^{1/2}e^{-r\Lambda_k}$ 作用在稠密集上的像，而 $\ker\Lambda_k=0$。于是 $J_k$ 延拓为等距嵌入。这里没有设 $J_k$ 满射。

按[单点势空间的高度微分][potential]，有
$$
 \begin{aligned}
      D^{\rm en}(t)&=\int_{\mathbb R^2}v_0(\Theta(y,t))\,d^2y
                                =J_0\Lambda_0^{1/2} U_{t,0},\\
      Q_\epsilon^{\rm en}
         &=v_0(T_{33}(|x|^2/2,\epsilon))
                     =\int_\epsilon^\infty(t-\epsilon)D^{\rm en}(t)\,dt .
 \end{aligned}                                                      \tag{4}
$$
第一行直接用 (3) 的 $k=0$，也可先用概率面窗再积分平移。注意 $D^{\rm en}(t)$ 是向量，与正数 $D_t$ 区别。由[迹幅度稿 (5)](amplitude.md)在高度 $t$ 取半径固定小倍 $t$ 的有界迹壳代表，上确界至多 $C D_t t^{-3}$。于是
$$
       \|v_0(\Theta(y,t))\|
             \le C D_t t^{-9/2}(1+|y|/t)^{-3},
           \qquad \|D^{\rm en}(t)\|\le C D_t t^{-5/2}.
                                                                    \tag{5}
$$
这里 $\|v_0\|$ 的尺度因子 $t^{-3/2}$ 来自法向能量是面积密度再加一次高度导数。直接以 $\|\Lambda_k^{1/2}e^{-a\Lambda_k}\|\le C a^{-1/2}$ 相乘得 (2) 的大端。按长度换元，以下取 $a=1$，只须处理 $t\le1$。

## 先标定再作水平振荡

令 $G$ 为中心化翻号偶的有界局部面读数，$G_1$ 为它移到高度一后的版本。取[平方标定][square]的归一近面磁窗 $A_h=A_h^0$，$d(h)\asymp h^{-3}$。$A_h$ 是一枚具体磁窗，不是时间生成元。令
$$
       Z_h(G;k)=\sqrt{d(h)}\int_{\mathbb R^2}e^{-ik\cdot x}
                      \Gamma_\xi(A_h,\tau_x G_1)\,d^2x .
$$
对每个 $G$，被积读数乘 $\sqrt{d(h)}$ 后，二次范数由 $C_G(1+|x|)^{-3}$ 上盖，对足够小的 $h$ 一致，见[平方标定 (8)][square]。任意固定两位置的极化内积由该稿 (1) 收敛。因此
$$
 \begin{aligned}
 \lim_{h\downarrow0}\|Z_h(G;k)\|_2
   &=\|\Lambda_k^{1/2}e^{-\Lambda_k}G\|_k\le C\|G\|_k,\\
 \lim_{h\downarrow0}
     \langle\sqrt{d(h)}\,\Gamma_\xi(A_h,F),Z_h(G;k)\rangle
   &=(v_0(F),J_k\Lambda_k^{1/2}e^{-\Lambda_k}G)_{\mathcal H_0}.
 \end{aligned}                                                      \tag{6}
$$
$F$ 是任一固定正高度有界读数。第一式只在取极限后使用 $\|G\|_k$ 控制，取极限前的绝对积分上盖可依赖整个 $G$。一般复 $G$ 由极化处理。对一枚紧支光滑小面片的 $F$ 的位置积分，也可按有界壳代表应用。

下面取 $V$ 为翻号奇的面读数，仅读原点半宽 $r$ 的底面片，$h\ll r\le c_0$，$c_0$ 充分小。则
$$
   \left|\langle V,Z_h(G;k)\rangle\right|
                     \le C\|V\|_2\, r^{-1/2+2\alpha}\|G\|_k .
                                                                    \tag{7}
$$
说明为何 (7) 在 $h$ 有限时也成立。先取实 $V,G$。由给定真面的分隔，
$$
           E[V\Gamma_\xi(A_h,\tau_x G_1)]
                     = E[V(A_h-\theta A_h)\tau_x G_1]
$$
其中 $\theta$ 为面反射。按[镜奇消去 (3)][cancel]，右端第一份 $V(A_h-\theta A_h)$ 投至半宽 $2r$ 的完整立方壁时，一次范数至多 $C\|V\|_2(h/r)^{3/2}$。它翻号偶、镜奇。再投至半宽 $1/4$ 的完整立方壁，按[镜奇通道 (1)][mirror]上确界至多
$$
               C \|V\|_2(h/r)^{3/2}r^{1+2\alpha}.
$$
两次投影对位于高度一的整张面保留配对。该最终读数局部、中心化，水平动量范数至多同一上盖的常数倍。故在此上盖上乘 $\sqrt{d(h)}\|G\|_k$ 即得 (7)。

为避免把格上的中间替身直接识别成连续壁的函数，也可全程以有限面积平均证明最后一步。先取 $V,G$ 为固定有界连续局部柱函数并保持奇偶。两次投影在原格作，投影后的每份平移只须保留它与高度一的测试的配对。给两边加相同水平调制相位作平移和，按[动量稿 (3)](momentum.md)的格版本，最后一次投影的平均二次范数不超过上述上盖的固定倍。取固定面积过格极限时，左侧只涉及 $\langle V(A_h-\theta A_h),\tau_x G_1\rangle$，而右侧 $G_1$ 的平均范数收敛。末后送面积至无穷，左侧的协方差绝对可积由 (6) 前的上盖，右侧得 $\|G\|_k$。再在固定 $h,r$ 以局部 $L^2$ 逼近一般 $V$，按 (6) 的有限 $h$ 范数传递。由此无需附加预设壁投影的强收敛。

## 对迹的水平位置分层

把 $\Theta(y,t)$ 按 $y$ 的水平半径 $R=t,2t,\dots$ 作固定光滑分割，首项为盘，以 $F_R$ 表该层的水平积分。相应的 $V_R=\Gamma_\xi(A_h,F_R)$ 满足
$$
 \begin{aligned}
   \sqrt{d(h)}\|V_R\|_2 &\le C\,M_R,\qquad
   \sqrt{d(h)}\|(1-\Pi_l)V_R\|_2
                       \le C\,M_R (R/l)^p\quad(l\ge K R),\\
   M_R&=D_t R^{-5/2}(t/R)^{\kappa-1},\qquad p>1,\quad0<\kappa<1 .
 \end{aligned}                                                       \tag{8}
$$
这里 $\Pi_l$ 表给原点半宽 $l$ 面片的预测。先固定 $t,R$，$h$ 足够小。确实[面上通量稿 (2)][profile]对每个张量分量给这两式。用 $R$ 作长度单位，水平积分后的应力量纲为 $R^{-1}$，近磁端二次范数因子为 $(h/R)^{3/2}$。其中各小块只用有界壳代表，所以可将其上盖同乘 $D_t$。这里保留该稿 (2) 的 $(t/R)^{\kappa-1}$，没有把面法向应力专用的守恒积分用到迹。$V_R$ 翻号奇。若 $R\gtrsim1$，用 (6)、(8) 直接得
$$
       |(v_0(F_R),J_k\Lambda_k^{1/2}e^{-\Lambda_k}G)|
                       \le C M_R\|G\|_k .
$$

若 $R$ 小，将 $V_R$ 从 $\Pi_{KR}$ 开始按二幂半径的投影差展开，直到 $l\asymp c_0$。以前各层用 (7)，余项用 (6) 的第一式及 (8) 的第二式。在 (7) 中以 $\sqrt{d(h)}$ 乘每一面片差作为 $V$，其范数上盖恰为 $C M_R(R/l)^p$。合计为
$$
      C M_R\|G\|_k
       \left[\sum_{KR\le l\lesssim c_0}
                      (R/l)^p l^{-1/2+2\alpha}+ R^p\right]
                    \le C M_R R^{-1/2+2\alpha}\|G\|_k .
$$
最后一步用 $p>1>2\alpha-1/2$。再取 $h\downarrow0$，(6) 给所求谱配对。对 $R\ge c$ 求和至多 $C D_t t^{\kappa-1}\|G\|_k$。对较小的 $R$，逐档费用为
$$
        C D_t R^{-3+2\alpha}(t/R)^{\kappa-1}\|G\|_k .
$$
由于 $-2+2\alpha-\kappa<0$，求和至多 $C D_t t^{-3+2\alpha}\|G\|_k$。这就给出 (2)，可取 $0<\eta<2\alpha-1$。

## 完整环带和

固定光滑紧支实面窗 $f$，取有界中心化翻号偶的局部面读数 $G$，$G_a$ 为它移到高度 $a$ 后的版本。按[整面稿 (9) 的证明](capacity.md)，保留该式的势而不令其为零，得到
$$
    \sum_j\langle C_j(f),e^{-aA}G\rangle
        =-2\lim_{\epsilon\downarrow0}
           \int f(z)(Q_\epsilon^{\rm en},v_0(\tau_{-z}G_a))\,d^2z .
                                                                    \tag{9}
$$
该步只用[伸缩稿 (3)–(5)][trace]与势的二次权尾界，未用尺度律。实内积的右边在复窗时按第一槽取共轭。

对固定正 $\epsilon$，(9) 右侧积分内由 (4) 写出 $t$ 积分，再按 (3) 作水平 Fourier 变换。所得配对是
$$
        -2\int \widehat f(k)
              \int_\epsilon^\infty (t-\epsilon)
                         (W_{a,k}(t),G)_k\,dt\,d\bar k ,
          \qquad d\bar k=\frac{d^2k}{(2\pi)^2}.
$$
固定 $\epsilon$ 时 $v_0(\tau_xG_a)$ 的一次范数和 (5) 直接保证换序。去掉 $\epsilon$ 时按 (2) 用 $D_t\le D_a\max(t/a,a/t)^\delta$，取 $\delta<\min(\eta,1/2)$。$t$ 积分后的范数至多 $C D_a/a$，而 $\|G\|_k$ 有共同上盖，$\widehat f$ 迅降。对左侧按[动量稿 (7)](momentum.md)的同一谱反演，得到 $\int\widehat f(k)(S_a(k),G)_k\,d\bar k$。两个配对作为 $k$ 的函数都连续，右侧用 (3) 的绝对积分、(2) 的一致积分上盖，左侧按[正高度绝对收敛](capacity.md)。故对每一 $k$，与任意 $G$ 配对相同。以稠密性证 (1) 首式。先取 $a/2$ 的上界，再用 $S_a=e^{-(a/2)\Lambda_k}S_{a/2}$ 和 $\Lambda_k\ge|k|$，得末式。

$k=0$ 时 $J_0^*J_0=I$，所以
$$
         S_a(0)=-2\Lambda_0^{-1}U_{a,0}
                   =-2\int_a^\infty U_{t,0}\,dt .
$$
与 05 的环带谱相符。$k\ne0$ 时 (1) 的两个等距嵌入不同。未证明可以把 $J_k^*J_0$ 换成任何指定的幺正识别。下游见[动量连续性](representative.md)。

**核验与范围**　(7) 中只有一因子 $\sqrt{d(h)}$，用 (8) 的面片差时另一因子由 $V$ 提供。两者合并才与 (6) 的第二式相符。上游对象分别为 05 法向正性 ddf3ad106538、平方标定 1a21a2a8e2e2、通量小窗 ccd786d4ecd1、镜奇消去 a6b728caae47、单点势空间 7b461bd8b6f6、伸缩双点积分 dc3a89fab85f，以及 t16w 镜奇 0d015d1df48f。此页不含使 $S_a(k)$ 消失的原格论证。

[normal]: ../../20261211-ising-c4-05/energy/normal.md
[square]: ../../20261211-ising-c4-05/energy/square.md
[profile]: ../../20261211-ising-c4-05/energy/profile.md
[cancel]: ../../20261211-ising-c4-05/energy/cancellation.md
[potential]: ../../20261211-ising-c4-05/energy/potential.md
[trace]: ../../20261211-ising-c4-05/energy/trace.md
[mirror]: ../../20261211-conformal-locality/fold/vector.md
