# 反号象限的对称势

输入为[横轴稿](../detector.md)的两个假设及[核方程](kernel.md)。所有式子均在正八分体或正象限。记
$$
  D=\partial_x+\partial_z,\quad \delta=\partial_z-\partial_x,\quad
  l=x+z,\quad X_j(x,z)=\int_0^\infty y^j H_y(x,z)\,dy .
$$
$X_j$ 的积分变量是 $H$ 的下标，区别于[核方程](kernel.md)的 $h_j$。本页的 $T$ 表辅助标量函数。

## 对称势的构造

有唯一的光滑齐次次数 $-6$ 函数 $T(x,y,z)$ 满足
$$
               D_x^2T=Q_x(y,z),\qquad D_y^2T=Q_y(x,z),
                 \qquad D_z^2T=Q_z(x,y).                            \tag{1}
$$
它对三个变量全对称。为证这一点，用 $u_x=(y+z)/2$ 及另两循环变量，此时 $D_i=\partial_{u_i}$。对多重指标 $|\alpha|\ge4$，令 $B_\alpha=D^{\alpha-2e_i}Q_i$，选任一 $\alpha_i\ge2$。由[核方程 (1)](kernel.md)，选取不影响结果，并且 $D_j B_\alpha=B_{\alpha+e_j}$。设
$$
          T=\frac1{6\cdot7\cdot8\cdot9}
                    \sum_{|\alpha|=4}\binom4\alpha u^\alpha B_\alpha .
$$
这是齐次函数的四阶 Euler 式，故满足 (1) 的解只可能为此式。为反验 (1)，把和式写成四个有序指标的求和。一次 $D_i$ 微分有两部分，微分四个坐标因子得 $4$ 乘三坐标收缩，微分 $B$ 时由 $B$ 的次数 $-10$ 和相容性得 $-10$ 乘同一收缩。再微分一次得因子 $3-10=-7$。于是 $D_i^2 T$ 为
$$
       \frac1{8\cdot9} \sum_{j,k}u_j u_k D_jD_k Q_i=Q_i.
$$
全对称性随唯一性成立。

## 积分端点

定义 $T_j(x,z)=\int y^j T(x,y,z)dy$，$j=0,1,2$，另设 $T_b=T(x,0,z),\ X_b=H_0(x,z)$。这些端值和 $X_j,T_j$ 均存在，可对 $x,z$ 逐项求导。

取 $x,z$ 在正象限内一个紧盒。$y$ 小时，沿 $(x-s,y+s,z-s)$ 从固定小正数 $s$ 回推 $T$，二阶导数是 $Q_{y+s}(x-s,z-s)$。其对 $s$ 在零点附近绝对可积，且 $y\downarrow0$ 时在下端一致可积。由[横轴 (2)](../detector.md)在对数轴取一段固定长度的 Sobolev 估计，可用
$$
                C (y+s)^{-1} m_\infty(1/(y+s))^2,\qquad
                     \int_1^\infty m_\infty(t)^2\,dt/t<\infty
$$
上盖，对任意所需有限阶的 $x,z$ 导数也一样。这里 $m_\infty(t)$ 取 $t^{7/2}$ 乘 $F,G$ 及足够多对数导数在 $[ct,Ct]$ 上的最大范数。故 $T$ 及 $\partial_y T$ 有连续边值。对 $H_y$ 取沿同增方向的二阶导数 $P_y$，结论相同。特别 $X_b$ 只是 $H_y$ 对下标的极限。

当 $y$ 大，令 $r=1/y$，由齐次性只需估计 $T(rx,1,rz)$ 与 $H_1(rx,rz)$。仍沿刚才两种方向从 $s=1/4$ 回推，在 $s=0$ 处的上盖为
$$
             C+C\int_0^{1/4} s(r+s)^{-5}m_0(r+s)^2\,ds .
$$
这里 $m_0$ 为上述定义改用 $t^{5/2}$ 在零点附近的版本，$m_0^2$ 对 $dt/t$ 可积。$x,z$ 的对数导数同样，$y$ 的对数导数由 Euler 等式。右边为 $o(r^{-3})$，且乘 $r^2dr$ 可积，后者直接按 $r+s$ 分层。恢复 $y^{-6}$ 后，各项乘 $y^2dy$ 绝对可积，且所需的上端分部积分边界项消失。

## 三个边界条件

有实常数 $a$ 满足
$$
  \boxed{\qquad T_b=X_b,\qquad T_0+X_0=a l^{-5},\qquad
                          T_1-X_1=\frac a4 l^{-4} .\qquad}           \tag{2}
$$
的确，$Q_x=(\partial_y+\delta)^2T$，$C^\top_x(y,z)=(\partial_y-\delta)^2H_y(x,z)$。故[核方程 (3)](kernel.md)的第二个等式为
$$
        \delta^2(T_1-X_1)-2\delta(T_0+X_0)+T_b-X_b=0.
$$
$T_j,X_j,T_b,X_b$ 对 $x,z$ 都对称，取反对称部分就得 $\delta(T_0+X_0)=0$。其次 $[Q]_2+[C^\top]_2$ 由反号标量交换式为对称，反对称部分给 $\delta(T_1-X_1)=0$，代回即得 $T_b=X_b$。两差和只能依赖 $l$，幂次由齐次性固定。最后，$\mu$ 一阶矩为零给 $\int y(P_y-Q_y)(x,z)\,dy=0$，即
$$
           D^2(T_1-X_1)+2D(T_0+X_0)+T_b-X_b=0.
$$
因 $D^2 l^{-4}=80l^{-6}$ 及 $D l^{-5}=-10l^{-6}$，常数比为 $1/4$。

## 二阶矩和迹

写
$$
 \begin{aligned}
  R&=T_2+X_2,\qquad S=h_2+h_2^*,\\
  A(x,z)&=\int_0^\infty y^2(P_y+Q_y)(x,z)\,dy,\\
  B(x,z)&=\int_0^\infty y^2(C_y+C_y^\top)(x,z)\,dy,\\
  \phi_J(x,z)&=x^{-5}\langle F_2+G_2,J(z/x)\rangle,\qquad J=F,G .
 \end{aligned}
$$
四个核满足
$$
 \boxed{\begin{aligned}
       D^2R&=A+6a l^{-5},  &\delta^2R&=\phi_G-2a l^{-5},\\
       D^2S&=\phi_F,       &\delta^2S&=B .
 \end{aligned}}                                                     \tag{3}
$$
第一行左式对 $(\partial_y+D)^2H_y+(\partial_y-D)^2T$ 乘 $y^2$ 积分，得 $A=D^2R+4D(T_1-X_1)+2(T_0+X_0)$，再用 (2)。右式对 $Q_x+C_x^\top$ 用相同权重。第二行左式见[核方程 (8)](kernel.md)，右式把 $C_y(x,z)$ 写作 $(\partial_y+\delta)^2H_z(x,y)$，并用[核方程 (5)](kernel.md)在 $j=0,1$ 的结论。

## 零阶矩

光线测度在横轴零点可以有原子。记 $J_\pm=J_{A_\pm}$，令
$$
     E_{ij}(x,z)=\Re\langle J_i\psi_x,\mu(\{0\}) J_j\psi_z\rangle
                         \qquad (i,j=+,-).
$$
设 $d$ 是 $J_t^*J_t=J_w^*J_w=dI$ 的常数。总质量及 $J_+^*J_-=0$ 给
$$
 \begin{aligned}
    1440d l^{-7}-E_{++}(x,z)&=\int_0^\infty(P_y+Q_y)(x,z)\,dy\\
                   &=120a l^{-7}-\partial_y[H_y(x,z)+T(x,y,z)]_{y=0},\\
               -E_{+-}(x,z)&=\int_0^\infty(C_y+C_y^\top)(x,z)\,dy\\
                   &=-\partial_y[H_x(y,z)+H_z(y,x)]_{y=0}.
 \end{aligned}                                                      \tag{4}
$$
第一式中 $D^2 l^{-5}=120l^{-7}$，边值 $T_b-X_b$ 消失。第二式用 (5) 的 $j=0,-1$ 消去两项。对这个边值，可以用正象限式沿 $D_y$ 特征线反推 $P$，正如[二次式 (4)](../quadratic.md)，在一个自变量趋零、另一个留在紧集时，把该稿上盖中的 $u^{-1}$ 换成对上端衰减函数 $m_\infty$ 的可积上盖。具体地，端项变为 $C u^{-1}m_\infty(1/u)^2$，积分项以 $C\int_0^c(u+s)^{-1}m_\infty(1/(u+s))^2ds$ 控制。因此沿 $D_0$ 用 $P$ 两次积分得到 $H$ 的一阶边值。也可只对第二式之和取分布边值，利用 $C_y,C_y^\top$ 在 $y=0$ 邻域的绝对可积性。式 (4) 保留导数和原子，不能直接认定 $a$ 由 $d$ 单独给出。另见[卷积式](convolution.md)从二阶矩确定 $a$ 的方法。
