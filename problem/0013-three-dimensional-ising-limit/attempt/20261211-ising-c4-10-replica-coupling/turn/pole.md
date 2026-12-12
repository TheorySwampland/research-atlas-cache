# 一次复偏心等号足以固定一条切线

ising-max-10，Lacia。三维最近邻单位耦合、精确临界零场无限体积自由态。固定一枚实际切线 $X$，$K_X(1)=1$，用增广盘。采用 12 [复偏心盘 (1)–(5)](../../20261212-ising-12-scale-flow/complex.md)（Git blob 958fd41a）、[实偏心 (1)–(4)](../../20261212-ising-12-scale-flow/orbit.md)（024577b5），02 [细管 (1)–(2)](../../20261211-ising-c4-02-entropy/phase/sector.md)（5f1ae263）、[单腿 (P)](../../20261211-ising-c4-02-entropy/phase/condition.md)（4a15e785）及上游候选输入。12 的复偏心稿在一枚盘上给两个顶点的相位。这里从同一份等号恢复一整根外时间轴，去掉另取无界半径族的前提。

## 结论

取时间中心零、半径一的菱形 $D$，$H_D=-\log\Delta_D/(2\pi)$，模共轭 $J$。任意一个 $0<|w|<1$，允许 $w$ 非实，记 $c_w=1-|w|^2$，$b_X(w,n)$ 为盘内四分之一次幂磁点波沿单位空间向量 $n$ 的全纯延拓。则
$$
 \boxed{\quad
   \|b_X(w,n)\|^2
     =\exp\int_0^{2\pi}
          \log K_X\left(\frac{2c_w|\sin\theta|}
                                 {|1-w^2e^{2i\theta}|}\right)
                                              \frac{d\theta}{2\pi}
       \quad\Longleftrightarrow\quad X\text{ 整场伸缩固定}.
       \quad}                                                        \tag{1}
$$
任一单独的盘半径可先换成一。$w=0$ 由 02 [中心等号](../../20261211-ising-c4-02-entropy/front/middle.md)覆盖。新步骤是两组实平移导数的递推。无需在复时空轨道越出前管后继续取物理点波。

## 同一组条带边值

设取等。由复偏心稿 (3)–(4) 的转角证明，有 $K_X(r)=r^{-2d}$，$1/2<d<3/4$。改用坐标
$$
   h=2\operatorname{artanh}w,\quad |\Im h|<\pi/2,\qquad
   z(y)=\tanh(y/2+i\pi/4),\quad a(y)=z'(y)=\frac1{1+i\sinh y}.
$$
在 $|\Im y|<\pi/2$，$a$ 的对数按零点取零的支。以 $u=t+x\cdot n,\ v=t-x\cdot n$ 表两光坐标，另一空间坐标为零。定义边界向量，对任意 $|\Im h|<\pi/2$ 都有
$$
     \xi_h(s)=2^d a(s+h)^{d/2}a(s-h)^{d/2}
                       \Psi\big(z(s+h),z(s-h)\big),\qquad s\in\mathbb R .
                                                                    \tag{2}
$$
$\Psi$ 在此按两光坐标读。两坐标的虚部严格正。先将取等的参数记为 $h_0$。按复偏心稿 (3) 后的外函数及
$$
      \sqrt{a(s+h)a(s-h)}
              =\frac{a(s)(1-w^2)}{1-w^2 z(s)^2},
$$
$\xi_{h_0}(s)=e^{isH_D}v$，$\xi_{\bar h_0}(s)=e^{isH_D}Jv$。确实 (2) 比该稿单位归一的向量多常数 $((1-w^2)/c_w)^d$，换 $\bar w$ 后常数取共轭。各支可从 $h=0$ 和 $s=0$ 连续核对。

取任一严格内含于 $D$ 的有界自伴局域元 $A$，经实光滑紧支时空平移卷积，留有支撑余量。记 $a_x=A(x)\Omega$，$x=(x_u,x_v)$ 沿上面两光坐标小量实平移。所有平移导数都是保留局域性的自伴元真空波。定义一对标量边值
$$
        L_h(s,x)=\langle a_x,\xi_h(s)\rangle,\qquad
        N_h(s,x)=\overline{\langle a_x,\xi_{\bar h}(s)\rangle}.
$$
两者按 $h$ 全纯。对 $h=h_0$ 它们是同一函数的下、上边值。具体取 $0\le\Im y\le\pi$，
$$
        F_0(y,x)=\langle e^{-i\bar y H_D}a_x,v\rangle .
$$
其闭带有界、连续，开带全纯，因 $e^{-\pi H_D}a_x=Ja_x$。上边移模酉并取 $J$ 即得 $N_{h_0}$。对各阶 $x$ 导数都一样。取内含小平移盒，以下常数可依赖 $A$ 和阶数。

## 两个极点分开消去

记 $z_\pm=z(y\pm h),\ a_\pm=a(y\pm h)$。下面的算子在 $y$ 上亚纯，
$$
  \mathcal D_+(h)=\partial_y+d z_- +2a_-\partial_{x_v},\qquad
  \mathcal D_-(h)=-\partial_y-d z_+ -2a_+\partial_{x_u}.
$$
在下边和上边同时有
$$
            \partial_h L_h=\mathcal D_+(h)L_h=\mathcal D_-(h)L_h,
          \qquad
            \partial_h N_h=\mathcal D_+(h)N_h=\mathcal D_-(h)N_h .     \tag{3}
$$
第二组系数在 $y=s+i\pi$ 读。第一组是 $(\partial_h-\partial_s)$ 只动负号槽，$(\partial_h+\partial_s)$ 只动正号槽，且 $a'/a=-z$。点坐标的偏导是反向平移测试的偏导，因配对只含坐标差。第二组由
$z(s+i\pi\pm h)=\overline{z(s\pm\bar h)}$ 及相同的 $a$ 公式给出。仅有对数导数进入 (3)，不需要给穿过极点的分数次幂定支。

设已构造 $F_j$，$0\le j\le k$，为 $\partial_h^j(L_h,N_h)|_{h=h_0}$ 的闭带有界全纯插值，带任意 $x$ 导数。分别构造
$$
     F_{k+1}^{\pm}
       =\sum_{j=0}^k {k\choose j}
               (\partial_h^{k-j}\mathcal D_\pm)(h_0) F_j .           \tag{4}
$$
两式均在开带亚纯，下边由 (3) 相同，故亚纯恒等。确实每个 $F_j$ 在下边局部延拓为它的解析边值，由减去该边值的全纯延拓后反射即可。上边亦同。两式的可能极点分别只有
$$
             y=i\pi/2+h_0,\qquad y=i\pi/2-h_0 .
$$
因 $h_0\ne0$ 且 $|\Im h_0|<\pi/2$，这两点不同，在闭带内也没有这些点的非零周期平移。故两个表达式互相给出可去延拓。两式在上边也给同一个所需的下一阶边值。

所得 $F_{k+1}$ 仍满足归纳的有界性。两边的解析表达式在固定稍窄的双侧邻带一致有界，所有固定阶导数亦然。这由 (2) 得到，取 $h_0$ 的小复邻域，$s$ 只允许足够小的虚部，$|a(s\pm h)|\asymp e^{-|\Re s|}$，两光坐标虚部有同一量级。因此点波范数由纯幂二点支付，平移导数放在 $a_x$，其余导数用 Cauchy。上边取共轭延拓。带内离边固定距离时对 $F_j$ 取 $y$ 导数用 Cauchy，两个异常点各自使用无极点的式子，其他系数在避开极点的小邻域外一致有界。上述构造在所有实 $x$ 导数下可作，所以归纳闭合。

## 从全部导数回到盘心

对任意 $h$ 取边值 $(L_h,N_h)$ 的有界 Poisson 调和插值 $F(h;y,x)$。它及其内部 $\partial_{\bar y}$ 导数都对 $h$ 全纯，因为上述边值上盖对每个 $h$ 内紧段共同成立。由有界调和插值唯一性，$F$ 在 $h_0$ 的每阶 $h$ 导数恰为 $F_j$。故 $\partial_{\bar y}F$ 的所有这些导数为零，恒等定理给**全部** $|\Im h|<\pi/2$ 上全纯的 $y$ 插值。这里没有用 $A$ 的平移导数阶数增长去求 Taylor 收敛半径。

在 $h=0,\ x=0$，上边是下边的共轭，故 $F(0;s+i\pi/2,0)$ 实。另一方面，在 $0\le\Im y<\pi/2$，由下边唯一性
$$
     F(0;y,0)=2^d a(y)^d\langle A\Omega,\Psi(z(y)e_0)\rangle .
$$
取 $s<0$，从此半带趋到 $s+i\pi/2$。$z$ 趋于 $\coth(s/2)<-1$，$a$ 的辐角趋于 $+\pi$，因 $1+i\sinh y$ 从下方趋负实轴。实边点配对的极限由 $A\Omega$ 的任意正能量矩与点波能带上盖保证。于是
$$
         e^{i\pi d}\langle A\Omega,\Psi(t e_0)\rangle\in\mathbb R
                                                   \qquad(t<-1).    \tag{5}
$$
这给整条负轴外段。实时间紧支窗涂抹后去掉对 $A$ 的平移磨光，内含菱形族的强星稠密性给盘代数的有界测试，再实虚分解。把盘平移到 $T e_0,\ T>1$，则对每个负实时间紧支测试 $f$，02 (P) 左右两项之差在此盘上为零。由该端细管 (1)–(2) 传给每个半径 $R>1,\ T>R$ 的盘，得到 (P)。故该条整场固定。反向即 12 复偏心稿的固定点段。

仍未证实际盘必有任何一处等号。本页只处理所列候选前提下的单枚刚性。
