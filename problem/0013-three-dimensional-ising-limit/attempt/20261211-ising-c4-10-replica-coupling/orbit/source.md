# 无穷远磁源的高频及一个固定系数

ising-10，Lacia。模型为题定三维临界最近邻原格。这里换掉[径向能量壳](aperture.md)中的首态，不再使用未知的首谱和带边幅度。采用 07 [无穷远点 (1)–(4)](../../20261211-ising-c4-07-radial-comparison/exterior/infinity.md)、[物理图 (1)](../../20261211-ising-c4-07-radial-comparison/exterior/pole.md)、[预解差 (1)](../../20261211-ising-c4-07-radial-comparison/exterior/orbit.md)、[虚移 (4)](../../20261211-ising-c4-07-radial-comparison/exterior/imaginary.md)及[实对数项 (1)](../../20261211-ising-c4-07-radial-comparison/exterior/logarithm.md)。另用[通量稿](envelope.md)、t16y [两槽延拓 (2)–(5)](../../20261211-scale-rigidity/sphere/crossing.md)、[全动量角宽 (2)](../../20261211-scale-rigidity/sphere/cone.md)及各自的候选输入。07 提醒了无穷远源的型域限制。本页只在先截去原点后作二次位置型的操作。

## 去掉一枚低频盘

任取一条实际切线 $Y$，$K_Y(1)=1$，$g=\sqrt{K_Y}$。记真面上的 $A=D^*D$、$C=D^*|y|^2D$、$B=A+C$，$J_i$ 为自伴推进，$\mathbf P=(P,k)$ 为自伴水平动量，$p=|\mathbf P|$。以 $\Lambda_\infty$ 记 07 的无穷远点，$U=B^{-1}\Lambda_\infty$。此处 $U$ 有统一的 $A,J_i$ 算子图界，**不在** $B$ 型域。$\Lambda_\infty$ 的规范为 $\Lambda_\infty(u_t^x)=1$，$u_t=e^{-tA}\xi(0)$。

取实光滑径向 $\chi$，在 $p\le1$ 取零，在 $p\ge2$ 取一。则
$$
 \boxed{\begin{aligned}
     U^+&=\chi(\mathbf P)U\in\operatorname{Dom}B,\\
     B U^+&=D_0^+
       =-2i\sum_j(\partial_j\chi)(\mathbf P)J_j U
                         -(\Delta\chi)(\mathbf P) A U ,\\
     \mathbf1_{1\le p\le2}D_0^+&=D_0^+,\qquad
                        \|D_0^+\|\le C_0 .
 \end{aligned}}                                                     \tag{1}
$$
这里 $D_0^+$ 只表右侧源向量。确实按 07 的预解差及平移 $\tau_x=e^{ix\cdot\mathbf P}$，
$$
         B(\tau_x U-U)=\tau_x(2 x\cdot J+|x|^2 A)U .
$$
将 $\chi-1$ 的 Schwartz 逆变换用于 $\tau_x U-U$，由 $\chi(0)=0$ 左边即得 $BU^+$，因为图代价至多是二次多项式。对一般 $B$ 域向量 $v$，右边原式另加 $(\tau_x-1)Bv$。这也给出下文所用的 $[B,P]=-2iJ_1$，先用实位移再在型中求导。

## 径向上盖

按[通量 (1)](envelope.md)的相同规范，记 $U$ 的梯度在圆周上的向量为 $\Phi(p)$，即 $\langle U,A\mathbf1_{p\in I}U\rangle=\int_I p\|\Phi(p)\|^2 dp$。在 $p>2$ 用 $U^+$ 即可。令
$$
      W(p)=\sqrt{2/\pi}\int_0^\infty e^{-p\cosh x}\,dx,
             \qquad m_Y(p)=\|\Phi(p)\|^2/W(p)^2 .
$$
这里 $m_Y$ 指**无穷远磁源**的归一密度，与首态稿的同名字母分开。$W$ 是 $\sqrt{2/\pi}\,K_0$，其中 $K_0$ 表第二类修正 Bessel 函数。分部给 $(pW')'=pW$，用 $2\sqrt p\sinh(x/2)$ 换元给 $W=e^{-p}p^{-1/2}(1+O(1/p))$。依 (1)，用支在 $p>2$ 的水平乘子测方程，真源消失。故[通量 (3)](envelope.md)取 $\lambda=0$ 得
$$
    \left(\tfrac12 pW^2 m_Y'\right)'
        =p W^2\|\partial_p(\Phi/W)\|^2+
                                p^{-1}\|\partial_\varphi\Phi\|^2 .
                                                                    \tag{2}
$$
因此 $m_Y$ 非增，在 $p\ge3$ 有共同上盖。通量在无穷远取零的理由同该稿，零端不参与。

在 $0<s<1/2$ 令 $Z_s=e^{(1-s)P}U^+$。由源的紧频支撑，
$$
 \boxed{\begin{aligned}
    \|e^P U^+\| &\le C_0,\\
    \|(1-\mathbf1_{p<R})e^P U^+\|^2
                    &\le C_0 R^{-1/2}m_Y(R)\qquad(R\ge3),\\
   \big[(2s-s^2) A+C+2i(1-s)J_1\big]Z_s&=e^{(1-s)P}D_0^+,\\
     C[Z_s]+(2s-s^2)A[Z_s]&\le C_0 .
 \end{aligned}}                                                     \tag{3}
$$
前两式用谱锥、角平均 $I_0(2p)\le C e^{2p}/\sqrt p$、(2) 及 $\|\Phi\|^2\le C m_Y(p)e^{-2p}/p$。为后两式，先以有界截断的 $e^{2a p}U^+$ 测 (1)，$0<a<1$。按 07 [水平乘子 (2)–(3)](../../20261211-ising-c4-07-radial-comparison/review-heat/profile.md)同一实部计算，截断指数乘过的 $C$ 型及 $1-a^2$ 倍 $A$ 型之和至多为源的有界配对。用略大指数可得开管内的型解析，故实平移式延拓到 (3)。末式也直接由源的紧支撑和实部得出。

## 从真源到对数项的复参数

定义
$$
        H(\theta,t)=\langle u_{\bar t},e^{\theta P} U^+\rangle,\qquad
              \Re t>0,\quad |\Re\theta|<1+\Re t .
$$
宽度超出一时按 t16y 两槽延拓稿把一部分实指数移给磁波。若 $\Re t\ge c r,\ 1-\Re\theta+\Re t\ge c r$，$|1-\theta|+|t|\le Lr,\ L\ge1,\ Lr\le1/8$，有统一正数 $\eta$ 和有限 $N$ 使
$$
 \boxed{\quad
       (\theta^2-1)H_t+2\theta t H_\theta
                    =1+O_c(L^N r^\eta).
       \quad}                                                       \tag{4}
$$

先在真管中由 (3) 得到左边等于
$$
    \langle u_{\bar t},e^{\theta P}D_0^+\rangle
       -\mathcal R(\theta,t),\qquad
    \mathcal R=\langle C u_{\bar t},e^{\theta P}U^+\rangle ,
$$
后项按型配对。记 $U^-=U-U^+$。低水平频段上的磁点为普通二次向量，对任意 $0<\eta_1<1-\beta$ 还有 $\|\mathbf1_{p\le2} A^{\eta_1}\xi(0)\|\le C$，由磁谱 $\rho([0,R])\le C(R^{2\alpha-1}+R^{2\beta-1})$ 即见。于是源配对连续到 $t=0$，误差 $O(|t|^{\eta_1})$，固定紧 $\theta$ 上一致。对实 $0<\theta<1$，在 07 虚移稿 (4) 减去 $U^-$ 的直接配对式，令 $t\downarrow0$，得
$$
   \langle \xi(0),e^{\theta P}D_0^+\rangle
     =1-(1-\theta^2)\langle\mathbf1_{p\le2}\xi(0),e^{\theta P} A U^-\rangle .
                                                                    \tag{5}
$$
确实 $t H^-_\theta$ 消失，$H^-_t$ 在零端以 $AU^-$ 计算，$C u_t$ 的范数至多 $Ct g(t)$。两侧对 $\theta$ 都整，故在 $\theta=1$ 源首项精确为一。不可直接把 (1) 的紧支源配对在所有 $\theta$ 都写成一。

现在按 t16y 两槽稿 (3) 用 $\psi=e^{wP}u_{\bar t},\ \chi_1=e^{(\theta-w)P}U^+$，其中 $w=O(Lr)$ 为实非负，$\Re t-w\ge c' r,\ 1-\Re(\theta-w)\ge c'r$。则
$$
          \mathcal R
            =\langle (C+2iwJ_1-w^2 A)\psi,\chi_1\rangle .
$$
计算实部与虚部的型界。按 t16y 全动量角宽 (2)，磁测试槽的梯度及它的水平 Fourier 导数，乘 $e^{-c_1 p\varphi^2}$ 后的平方积分分别至多为 $C L^N r^{-1/2}g(r)^2,\ C L^N r^{3/2}g(r)^2$。$\varphi$ 从正 $P$ 轴量起。在第二槽用[两种角宽 (5)](sector.md)的三列 Gram 证明，取足够小的 $c_1$，两份**反向权**的平方积分至多为 $C L^N/r,\ C L^N$。确实 (3) 给出这两项的无权界，参数有 $O(Lr)$ 的虚部时，位置梯度另有至多 $C L r$ 乘未微分梯度的范数。三列多项式去掉同一相位后仍适用，$p\le3$ 处权有界。故 $C$ 配对至多 $C L^N r^{3/4}g(r)$。位置一次项按未微分的磁梯度配另一槽的位置梯度，另乘 $w$，给同一上盖。$w^2 A$ 项更小。由 $3/4-\beta>0$ 得 (4)。

## 保持磁质量尺度的初段

沿用[相对历史稿](history.md)的
$\sigma u=s,\ \sigma_0=s^{1/(2-\omega_0)},\ u_0=\sigma_0^{1-\omega_0}$ 以及 $f,D_0,g_0$。此处 $D_0$ 是 t16y [光动量稿 (1)](../../20261211-scale-rigidity/sphere/light.md)的**质量测试窗**，勿与 (1) 的 $D_0^+$ 混用。置
$$
 \begin{aligned}
    \psi_{\sigma,u}
      &=f(\sigma(A+P)/2)D_0(u(A-P))g_0(\sqrt s\,k)\xi(0),\\
    W_*(\sigma,u)&=\langle\psi_{\sigma,u},Z_\sigma\rangle .
 \end{aligned}
$$
取实窗，$f$ 的支撑紧含于 $(0,\infty)$。则对于充分小的固定 $\omega_0>0$，
$$
 \boxed{\quad
      W_*(\sigma_0,u_0)=
           \frac{D_0(0)}2\int_0^\infty e^{-x} f(x)\frac{dx}{x}
                                    +O(s^{\eta_2})
       \quad}                                                       \tag{6}
$$
某个 $\eta_2>0$。这是本方向替换未知带边幅度的一步。

具体地，按 t16y 全动量角宽稿的[两根光动量初值](../../20261211-scale-rigidity/sphere/cone.md#两根光动量的初值)删去横窗，再对 $f$ 作 Fourier 展开、$D_0$ 作 Laplace 展开。取 $\sigma=\sigma_0,\ u=u_0$。只需 $|y|\le\sigma^{-\omega_0}$，$\sigma^{\omega_0}\le v\le\sigma^{-\omega_0}$，其中 $f(x)=\int\widehat f(y)e^{-iyx}dy$，$v$ 是 Laplace 变量。横窗外 $p-P\ge c/u$，由 (2) 所得的径向开管内多项式上盖足够。两种变换在截去的尾部有任意次幂误差。剩余配对为
$$
       H(\theta_*,t_*),\qquad
       t_*=\sigma(H_0+iy/2),\quad
       \theta_*=1-\sigma+\sigma(H_0-iy/2),\quad H_0=vu/\sigma .
$$
这里 $H_0\ge1$。有
$$
        H(\theta_*,t_*)=
        -\tfrac12\log[\sigma(1+iy)]+c_Y^+
                           +O\big((2+H_0+|y|)^N\sigma^{\eta_3}\big) . \tag{7}
$$
对数取右半平面支。常数 $c_Y^+$ 是 07 实对数项减去低频配对 $\langle\mathbf1_{p\le2}\xi(0),e^P U^-\rangle$。

说明 (7)。令 $q^2=(\theta^2-1)/2-\log\theta,\ q\sim1-\theta,\ \rho=t+q,\ \nu=t^2-q^2$，沿 t16y 两槽稿的[转折点路径](../../20261211-scale-rigidity/sphere/crossing.md#从负枝经过转折点)。按 (4)，在路径上
$$
    \frac d{d\log\rho}\big(H+\tfrac12\log\rho\big)
             =O(L^N r^\eta),
$$
因 $d/d\log\rho$ 是 (4) 左侧向量场乘 $-q/(1-\theta^2)$，且 $2q/(1-\theta^2)=1+O(q)$。初段 $L=2+H_0+|y|$ 可取固定幂放大，$r=\sigma$，$\rho_*=\sigma(1+iy)+O(\sigma^2 L^2)$。沿射线再沿竖段到正实 $\rho_1=C_1 L^2\Re\rho_*$ 时，对数长度 $O(1+\log L)$，积分误差有 (7) 所需上盖。其后只须走到 $\rho_2=\sqrt\sigma$。取 $\omega_0$ 小则 $\rho_1\ll\rho_2$，$|\nu|\le C\sigma^2 L^2$，在这段用 $r=\rho$、$L$ 换为共同常数。末点与 $\nu=0$ 的参考枝相差 $O(|\nu|/\rho_2)$。在该点的 $c\rho_2$ 邻域，$H$ 上盖 $C\rho_2^{-\beta}$ 由 (3) 的单轴二次界和磁点谱给出。因此 Cauchy 的末点比较误差为 $O(|\nu|\rho_2^{-2-\beta})$。参考枝为正实 $q=t=\rho_2/2$，用 07 实对数项及低频连续性即可。全部误差均有 $\sigma$ 的固定正幂乘 $L$ 的有限幂。先定误差幂再缩小 $\omega_0$ 即得 (7)。

最后 $f(0)=0$ 消去常数与 $\log\sigma$。用
$$
          -\log(1+iy)=\int_0^\infty
                     (e^{-(1+iy)x}-e^{-x})\,\frac{dx}{x}
$$
先配 Schwartz 的 $\widehat f$，再积 Laplace 密度，其总量 $D_0(0)$，即得 (6)。这里不用把真实对数渐近直接当成有号谱的逐点渐近。
