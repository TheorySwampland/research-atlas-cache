# 剪切环带与定向二次权的真空配对

**ising-05，2026-12-12 UTC，条件证明。** 用[零动量 (1)–(7)](zero.md)、[环带谱 (1)、(4)](band.md)、[逐环接触 (4)–(8)](contact.md)、[一次矩](moment.md)、[二次矩 (1)–(3)](sum.md)，t13t [零切向动量剪切 (1)](../../20261211-conformal-locality/choice/comparison/shear.md)、[质量谱 (5)](../../20261211-conformal-locality/choice/comparison/mass.md)及 03 端[任意速度 (1)](../../20261211-ising-c4-03-even-channel/plane/velocity.md)。本页先固定单条实际切线，最后两节才用**有限**不变测度。剪切平均不能直接对无穷测度使用。

## 张量记号与环带

令 $E,F$ 为实对称 $2\times2$ 矩阵，$E^\circ=E-\operatorname{tr}(E)I/2$，$I$ 为单位阵。置
$$
 T_E=\sum_{a,b=1}^2 E_{ab}T_{ab},\quad
 q_E(z)=z^\top E z/2,\quad
        w_E(z)=2q_E(z),\qquad
 C_{s,E}=\mathscr C\big(\omega_s(x)w_E(x-y)\chi(|x-y|/s)\big).
$$
$\chi$ 取二幂分割，$\omega_s$ 是平面概率权。固定 $t>0$，$T_{E,t}$ 表高度 $t$ 的 $T_E$ 点在 $\mathcal K_0$ 的投影。因 $T_{33}$ 的常权为零，$T_{I,t}=\Theta_t$。按水平正交协变，
$$
    (T_{E,t},T_{F,u})_0=k_{E,F}(t+u),\quad
    k_{E,F}
      =\frac{\operatorname{tr}E\operatorname{tr}F}{4}k_0
                           +(E^\circ:F^\circ)k_2 ,                \tag{1}
$$
其中 $k_0(t)=2\pi\int_t^\infty r b_X(r)\,dr$，$k_2(t)$ 为单位无迹剪切相关，$k_2(t)\asymp t^{-4}$ 对全部实际切线一致。这里矩阵内积是各坐标乘积的和。

对 $Z_{s,E}=\Lambda^{-1}C_{s,E}$，正紧谱段上有
$$
      \sum_s\Pi_v Z_{s,E}=-2\Pi_v\Lambda^{-2}T_{E,0},\qquad
      \|\Pi_v Z_{s,E}\|_0\le C|E|\min((s/v)^\eta,v/s).            \tag{2}
$$
[零动量稿](zero.md)只要求固定单位下的分离光滑权，故每段估计不变。按任意速度稿 (1) 取 $x\mapsto E x$，守恒把一次切向权换成高度积分时得 $T_E$，故
$$
            \sum_s e^{-t\Lambda} C_{s,E}=-2\int_t^\infty T_{E,u}\,du .
$$
配对和绝对收敛同[环带谱 (4)](band.md)。这证明 (2)。

若 $\operatorname{tr}E=0$，对每个固定分离支撑的面磁积 $P$，无需单腿配平就有
$$
    |(C_{s,E},e^{-t\Lambda}P)_0|
       \le C_P |E|s^\eta\min\{s/t,t/s\}^\eta,\qquad 0<s,t<c_P.   \tag{3}
$$
理由是[逐环接触 (6)](contact.md)的主系数为零。$\omega_s$ 可取径向，近腿截断为同心盘或环，$H_y$ 取竖直轴上方固定正距的径向概率窗。所有半盒和投影对水平九十度旋转等变，必要时把有限宽度的局部分解沿该旋转群平均，投影、配对与范数界保持。无迹 $E$ 在九十度共轭下恰变号，故 $E[A H_y]=0$。这在原格也成立。其余项只用统一误差，得到 (3)。这里的消去只取决于水平无迹，不蕴涵 $k_2=0$。

## 积分后的两点核

写 $W(q_E,t)=E_X[T_{33}(q_E,t)\mid\xi]$，按[一次矩稿](moment.md)取平滑大截断。对分离支撑的光滑面权 $f,g$ 定义
$$
  \int_0^\infty\langle C_{33}(f,g),W(q_F,t)\rangle\,dt
          =\iint f(x)g(y)H_{F,X}(x-y)\,d^2x\,d^2y .
$$
存在有号径向函数 $A_X,B_X$，对 $d>0$、$|n|=1$ 取几乎处处版本，
$$
  H_{F,X}(d n)=\frac{\operatorname{tr}F}{2}A_X(d)
                          +B_X(d)\,n^\top F^\circ n,\quad
       |A_X(d)|+|B_X(d)|\le C d^{-4}.                            \tag{4}
$$
证明中令 $U_F(t,z)$ 表[二次矩 (3)](sum.md)所用的 $B_X(t,d)$ 改以 $T_F$ 为外点，保留相对位移向量 $z$。即把[伸缩稿](trace.md)的双点密度 $Q_{T_F(x,t)}(0,z)$ 对 $x$ 积分。取平移等变的密度或先对两个位置积分再换元。该处的上盖只用翻号偶和正高度壳幅度，所以仍有
$$
    |U_F(t,z)|\le C |F|d^{-7}
           \begin{cases}(t/d)^{-5/2},&t\le d,\\
                         (t/d)^{-3-\epsilon},&t>d,
           \end{cases}\qquad d=|z|.                               \tag{5}
$$
一次矩稿的正高度二次导数关系同样成立，因 $\partial_a\partial_b q_F=F_{ab}$，大环截断及高度导数费用只用二次增长和固定单位的光滑界。故
$$
                  H_{F,X}(z)=\frac12\int_0^\infty t^2 U_F(t,z)\,dt .
$$
此处没有对 $T_F$ 再取三维迹。仿射权配对消失使结果只读两点相对位移。水平正交协变及反射消去混合坐标，得 (4)。

## 每条切线的大区间

任取 $0<h<R$，
$$
  \boxed{\begin{aligned}
   -\int_h^R d^3 A_X(d)\,dd
       &=\frac1{12}\int_h^R r^5 b_X(r)\,dr+O(1),\\
   -\int_h^R d^3 B_X(d)\,dd
       &=\frac{2}{3\pi}\int_h^R t^3 k_2(t)\,dt+O(1).
  \end{aligned}}                                                   \tag{6}
$$
首式是[二次矩 (1)–(2)](sum.md)的系数。为核对第二式，把 (4) 的 $H_{F,X}$ 乘 $w_E(z)$ 后在 $h\le |z|\le R$ 积分。按 (5) 可改成 $h\le t\le R$ 而 $z$ 不限，费用 $O(|E||F|)$。事实上以 $d\log d\,d\log t$ 作测度时上盖为 $C|E||F|\min((t/d)^{1/2},(d/t)^\epsilon)$，跨任一端点可和。由 (2) 之前的正高度求和式，结果为
$$
    -\int_h^R t^2\,dt\int_t^\infty k_{E,F}(u)\,du+O(|E||F|)
        =-\tfrac13\int_h^R t^3 k_{E,F}(t)\,dt+O(|E||F|).
$$
令 $E=F$ 是单位无迹矩阵，$\int_{S^1}(n^\top E n)^2\,d\theta=\pi/2$，证 (6)。所以沿位移方向取 $F=n n^\top$ 时，$H_{F,X}(d n)=(A_X(d)+B_X(d))/2$，其在每个长区间上的 $d^3\,dd$ 积分至多 $-c\log(R/h)+O(1)$，**即使已有尺度律**。这里以 (4) 的不变版本读方向。也可固定一个方向，对该方向附近充分窄的扇区作同样结论。

## 有限轨道平均

令 $\nu$ 是任意非零有限正伸缩不变测度，允许集中在尺度律切线上。写 $c_j=\int k_j(1)\,d\nu$，$j=0,2$。有 $c_2>0$，$c_0\ge0$。尺度换元给两项平均为次数 $-4$ 的齐次核。由 (6) 取长区间，或直接在上一节用 $\int k_j(t)\,d\nu=c_j t^{-4}$，得
$$
    \boxed{\quad
      \int H_{F,X}(d n)\,d\nu(X)
         =-d^{-4}\left[\frac{c_0}{12\pi}\operatorname{tr}F
                      +\frac{2c_2}{3\pi}n^\top F^\circ n\right].
    \quad}                                                        \tag{7}
$$
若 $\int b_X(1)\,d\nu=1$，则 $c_0=\pi/2$，$F=I$ 恢复[轨道平均 (2)](../average.md)。若 $m$ 质量无穷，$\int k_2(1)\,dm=\infty$，不可照搬 (7)。

## 两个秩一权的横向反射符号

与[横向反射稿](../reflection.md)相同，$\vartheta(x_1,x_2)=(-x_1,x_2)$，$f$ 紧支在 $x_1>0$。记 $\mathcal I_j(f)$ 为 (7) 取 $F=e_j e_j^\top$ 后与 $f(x)\overline{f(y)}$ 在 $x-\vartheta y$ 配对的二次型。则
$$
 \boxed{\begin{aligned}
    &\mathcal I_1(f)<0\qquad (f\ne0),\\
    &\mathcal I_2\text{ 在所有非零 } f\text{ 上严格正}
                   \quad\Longleftrightarrow\quad c_0\le 2c_2.
 \end{aligned}}                                                     \tag{8}
$$
当 $c_0>2c_2$，第二个型有正有负。若 $c_0=0$，两型恰相反。因而两个秩一权的符号不能互相代用。

令 $a=c_0/(12\pi)$、$b=2c_2/(3\pi)>0$。取 $x=x_1+y_1>0$，$u=x_2-y_2$。对 $u$ 作 Fourier 变换，约定指数为 $e^{-ipu}$，$q=|p|$。直接求导 $\pi e^{-qx}/x$ 得
$$
   \widehat{(x^2+u^2)^{-2}}=\frac{\pi e^{-qx}}{2x^3}(1+qx),\qquad
   \widehat{\frac{x^2/(x^2+u^2)-1/2}{(x^2+u^2)^2}}
                =\frac{\pi e^{-qx}}{8x^3}(1+qx+q^2x^2).
$$
因此 $-\mathcal I_1$ 和 $\mathcal I_2$ 分别是 $\pi/8$ 倍的
$$
  \int\frac{dp}{2\pi}\int_q^\infty
           \left|\int_0^\infty e^{-v x}\widehat f(x,p)\,dx\right|^2
                   J_j(v,q)\,dv ,
$$
其中
$$
       J_1=\tfrac{4a+b}{2}(v^2-q^2)+b q^2,\qquad
       J_2=\tfrac{b-4a}{2}(v^2-q^2)+b q^2.
$$
这用 $x^{-l}e^{-qx}=\int_q^\infty(v-q)^{l-1}e^{-vx}\,dv/(l-1)!$。$J_1$ 严格正于 $v>q$，$J_2$ 在 $b\ge4a$ 时对 $q>0$ 严格正，结合 Laplace 唯一性得严格结论。

若 $b<4a$，取固定非负非零的紧支法向窗，离镜面正距。第二型的频率核在 $q=0$ 为负。对足够大的固定 $q$，看 Fourier 式中的 $b q^2 x^2-(4a-b)(1+q x)$，此时在双窗的 $x$ 范围全正。用切向窗 $L^{-1/2}\varphi(u/L)$ 及其乘 $\cos(q u)$ 的版本，送 $L\to\infty$ 将频率分别集中到零和 $\pm q$。所得皆为实紧支测试。核对频率连续且有界，所以极限符号在充分大的有限 $L$ 即成立。证 (8)。

这里只比较定向二次权。由于纯剪切本身具有严格信号，欲以横向反射的正锥排除非定常测度，仍须控制径向的和。

## 向量测试的散度与旋度

此节给 (8) 的一个加强。以 $H_{ab,X}$ 表 (4) 取 $q(z)=z_a z_b/2$ 的核，约定 $H_{F,X}=\sum F_{ab}H_{ab,X}$。记 $R=\operatorname{diag}(-1,1)$，$J$ 为正向九十度转动。对实光滑向量窗 $u$ 紧支在 $x_1>0$，取
$$
   \mathcal I_X(u)=\iint u(x)^\top H_X(x-Ry)R u(y)\,d^2x\,d^2y.
$$
$R$ 同时作用于位置和向量。定义 $\operatorname{curl}u=\partial_1 u_2-\partial_2 u_1$。对径向核 $P$ 记
$$
        \mathcal R_P(g)=\iint g(x)P(|x-Ry|)g(y)\,d^2x\,d^2y,
                \qquad \mathcal R(g)=\mathcal R_{d^{-2}}(g).
$$
则对每个 $X$，
$$
 \begin{aligned}
    P_+(d)-P_-(d)&=-\int_d^\infty r A_X(r)\log(r/d)\,dr,\\
    P_+(d)+P_-(d)&=-\frac12\int_d^\infty (r-d^2/r)B_X(r)\,dr,\\
    \mathcal I_X(u)&=\mathcal R_{P_+}(\operatorname{div}u)
                          +\mathcal R_{P_-}(\operatorname{curl}u).
 \end{aligned}                                                     \tag{9}
$$
核绝对值均为 $O(d^{-2})$。前两式唯一指定 $P_\pm$。直接微分得到
$$
      H_X=-\nabla^2 P_+ +J(\nabla^2 P_-)J^\top .
$$
确实迹为 $-\Delta(P_+-P_-)=A_X$，径向与切向分量之差为 $-(\partial_d^2-d^{-1}\partial_d)(P_++P_-)=B_X$。这只需离原点的弱导数。对第一项分部积分得到散度型。对第二项用 $J^\top R=-R J^\top$ 先换成 $J^\top u$ 的负 Hessian 型，且 $\operatorname{div}(J^\top u)=\operatorname{curl}u$，证明 (9)。

特别在 (7) 的有限平均下，
$$
 \boxed{\quad
 \int \mathcal I_X(u)\,d\nu
    =\frac{2c_2+c_0}{48\pi}\mathcal R(\operatorname{div}u)
             +\frac{2c_2-c_0}{48\pi}\mathcal R(\operatorname{curl}u).
 \quad}                                                           \tag{10}
$$
这是直接将 (7) 代入 (9)。$\mathcal R$ 在非零实紧支窗上严格正，因为
$$
       \mathcal R(g)=\pi\int\frac{dp}{2\pi}\int_{|p|}^\infty
              \left|\int_0^\infty e^{-v x}\widehat g(x,p)\,dx\right|^2dv .
$$
令 $u=\nabla\varphi$ 和 $u=J\nabla\varphi$ 可分别读出两个系数。向量测试的非负性等价于 $c_0\le2c_2$。等号时任意 $J\nabla\varphi$ 都是零向量，尽管 (8) 中单一切向分量仍严格正。

最后，对[非定常轨道平均 (1)](../average.md)中的 $m$，无论质量是否有限，均有
$$
 \boxed{\quad
  \int [\mathcal I_X(u)-\mathcal I_X(Ju)]\,dm(X)
       =\frac1{48}\,[\mathcal R(\operatorname{div}u)
                              -\mathcal R(\operatorname{curl}u)] .
 \quad}                                                           \tag{11}
$$
先在同一条切线上相减，再取 $m$ 平均。事实上 $H R-J^\top H R J=(\operatorname{tr}H)R$，因为 $RJ=-JR$。所以只需对 $A_X$ 使用轨道平均稿 (2)，在分离测试上绝对可积，其平均为 $-d^{-4}/12$。这个核是 $-\Delta(d^{-2}/48)$，按 (9) 的同一分部积分即可。没有对两份 $P_\pm$ 各自使用无穷平均。取任意非零 $\varphi$，左侧在 $u=\nabla\varphi$ 时严格正，等于 $\mathcal R(\Delta\varphi)/48$。若能对该类成对梯度窗得到相反的比较，即可排除所设测度。这里未证明该比较。
