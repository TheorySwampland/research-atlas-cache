# 两个实预解参数上的参考谱修正

固定[压力稿 (2)–(4)](pressure.md#快速短距支)中的 $X,Q,\Delta,A$，写 $\delta=\Delta-1/2\in(0,1/4)$。复用[长度窗 (3)–(5)](../length/upper.md#任意参考维数下的长度截断)、[两槽正型 (3)](../length/average.md#正型的平均)的候选输入。这里取参考维数 $\Delta$。对 $R_z(m)=(m^2+z)^{-1}$、$z>0$，写
$$
 \begin{gathered}
   G_{z,t^2}^{\rm res}(m)=\int_t^\infty\psi_z(v)j_\delta(mv)\,dv,\quad
      j_\delta(u)={}_0F_1(\delta;-u^2/4),\\
   \psi_z(v)=\frac{2v^{2\delta-1}}{4^\delta\Gamma(\delta)}
            \int_0^\infty a^{-\delta}e^{-za-v^2/(4a)}\,da,\\
   F_{z,y}(m)=\int_0^\infty 2t G_{z,t^2}^{\rm res}(m)
                               G_{y,t^2}^{\rm res}(m)\,dt
                     -\frac{4m^2}{(m^2+z)^2(m^2+y)^2}.
 \end{gathered}
$$
$G^{\rm res}$ 就是两槽正型稿 $G_{a,T}$ 对 $a$ 作实 Laplace 变换，按该稿图界可在二次空间取。令
$$
 \begin{aligned}
    \mathfrak d_X(f,g)
        &=\int\bar f'g'\,d\rho_X-\langle\Lambda J f,\Lambda J g\rangle,\\
        W_z(T)&=\mathbf1_{\Lambda^2\le T} J G_{z,T}^{\rm res}.
 \end{aligned}
$$
其中 $W_z$ 属于对 $dT$ 积分的二次空间。则
$$
 \boxed{\begin{aligned}
    \langle W_z,W_y\rangle
       &=\mathfrak d_X(R_z,R_y)+\int F_{z,y}(m)\,d\rho_X(m),\\
    \int F_{P^2 z,P^2 y}(m)\,d\rho_X(m)
       &= O_{X,I,\nu}(P^{-6+2\delta-\nu})\qquad(P\ge1,\ z,y\in I).
 \end{aligned}}                                                     \tag{1}
$$
$I\Subset(0,\infty)$，$1<\nu<\min(a,2\alpha)$，$a>1$ 在 $w(r)=O_X(r^a)$ 中使用。第二式可对 $z,y$ 取任意固定阶混合导数，常数随阶数而变。要点是保留超过一次的幂。这里不把真实磁谱在高质量的偏差逐质量点上盖。

## 齐次参考

第一式是[两槽正型 (3)](../length/average.md#正型的平均)逐槽 Laplace 积分。参考谱 $d\rho_Q=C m^{2\delta-1}dm$ 给
$$
           \int F_{z,y}\,d\rho_Q=0,\qquad
                  F_{P^2z,P^2y}(m)=P^{-6} F_{z,y}(m/P).            \tag{2}
$$
为核对零值，可在热参数 $a,b>0$ 上用该稿的 $G_{a,T}$。记 $H(t)=\int e^{-t m^2}d\rho_Q=C' t^{-\delta}$。对 $T$ 的 Fourier 变换为 $(B_a(\xi)-f_a)/(i\xi)$，取正相位，$f_a=e^{-a m^2}$，$B_a$ 用[长度窗 (3)](../length/upper.md#任意参考维数下的长度截断)。将 $B_a(\xi)\overline{B_b(\xi)}$ 按 $\rho_Q$ 积分得到 $H(a+b)$，混合项为 $H(a+b)(1\pm4i\xi ab/(a+b))^{-\delta}$。故对 $T,m$ 的热窗配对为
$$
    H(a+b)\int_{\mathbb R}
      \frac{1-\Re(1+4i\xi ab/(a+b))^{-\delta}}{\pi\xi^2}d\xi
       = H(a+b)\frac{4ab\delta}{a+b}
       =\int f_a'f_b' d\rho_Q .
$$
中间等号用 Gamma 概率的一次矩。再取双 Laplace 变换即得 (2) 第一式。第二式对 $\psi$ 换元即可。

## 核在质量右半平面的延拓

写 $F=F_{z,y}$，也允许取其任意固定阶 $z,y$ 导数。$F(m)$ 在 $\Re m>0$ 全纯，在原点一个固定小圆盘内也全纯。存在 $C,N$，使
$$
           |F(m)|\le C(1+|m|)^{-1-2\delta}
                        (|m|/\Re m)^N .                             \tag{3}
$$
导数只改变常数和 $N$。说明积分延拓。对正 $v$ 先令 $a=v u$，得
$$
    \psi_z(v)=\frac{2v^\delta}{4^\delta\Gamma(\delta)}
               \int_0^\infty u^{-\delta}
                              e^{-v(zu+1/(4u))}du .
$$
右侧在 $\Re v>0$ 全纯。沿 $v=e^{-i\theta}b$、$b>0$，$|\theta|<\pi/2$，写 $D=1/\cos\theta$。对 $j,k$ 固定，
$$
          |(v\partial_v)^k \partial_z^j \psi_z(v)|
                  \le C D^N b^{2\delta-1}e^{-c b/D}.
$$
事实上 $\partial_z$ 带 $-v u$，Euler 导数的多项式因子用减半指数控制，再留一份 $e^{-c b/D}$，余下 $u$ 积分用 $e^{-cbu/D}$ 即得。

取 $\theta=\arg m$，把 $t$ 及两份 $v$ 的积分射线都转到 $e^{-i\theta}\mathbb R_+$，$v$ 积分从同射线的 $t$ 起。此时 $mv$ 实。固定这条射线后，$m$ 在相应的小邻域可使 $|\Im(m e^{-i\theta})|<c/(2D)$。由[长度窗稿](../length/upper.md#任意参考维数下的长度截断)的有限区间积分式，$j_\delta$ 至多为一次多项式乘 $e^{|\Im(mv)|}$，故给局部全纯函数。相近射线可在上述小邻域内连续变形，严格地，先在 $v$ 上用由无穷远起的全纯原函数定义尾积分，合适窄扇形内无穷远端一致消失。随后转动 $t$ 射线，小圆端因 $\delta>0$ 和 $t\,dt$ 消失。故这些局部定义在重叠的小邻域相容，沿实轴使用原射线。小 $|m|$ 直接用实射线，不必旋转。

给出大 $|m|$ 时的增益。对实 $u$，
$$
       j_\delta(u)=\left(1+\frac{u}{2\delta}\partial_u\right)
                        j_{\delta+1}(u),\qquad
       |j_{\delta+1}(u)|\le C(1+|u|)^{-1/2-\delta}.
$$
后式从 $(1-x^2)^{\delta-1/2}$ 在 $(-1,1)$ 的 Fourier 表示得到，取两端宽 $1/|u|$ 的小段，余段分部一次。用前式对 $v$ 分部，把 $G^{\rm res}_{z,t^2}$ 写为边界项 $-t\psi_z(t)j_{\delta+1}(mt)/(2\delta)$ 及权
$\psi_z-(v\psi_z)'/(2\delta)$ 对 $j_{\delta+1}$ 的尾积分。令 $a_0=1/2+\delta>2\delta$，则二者之和及固定参数导数的模至多
$$
         C D^N |m|^{-a_0} |t|^{2\delta-a_0}e^{-c|t|/D}.
$$
由 $2\delta-a_0>-1$，两份相乘对 $2t\,dt$ 积分即给 (3)。有理项在高质量直接有更强衰减，有限区间用到虚轴的距离缴付 $D$ 的幂。

## 质量 Laplace 逆的分段界

令 $\kappa_0=1+2\delta$。存在支在 $[0,\infty)$ 的分布 $f$，使 $F$ 是它的 Laplace 变换。对任意固定 $K$，在 $[1/2,2]$ 内的光滑测试 $\phi$ 上有
$$
        |\langle f,\phi(\cdot/L)\rangle|
                         \le C_K\min(L^{\kappa_0},L^{-K})
                                             \|\phi\|_{C^{N_K}}.   \tag{4}
$$
为完整起见，取整数 $n>N+3$，将 $F(m)/(1+m)^n$ 沿竖线 $\Re m=b>0$ 反演，
$$
          u(t)=\frac1{2\pi}\int_{\mathbb R}
                      e^{(b+i x)t}\frac{F(b+i x)}{(1+b+i x)^n}dx .
$$
由 (3) 可沿右半平面移动竖线，$t<0$ 取 $b\to\infty$ 得零。正 $t$ 取 $b=1/t$，得到多项式增长，零端有 $O(t^{n+\kappa_0-1})$。故 $f=(1+\partial_t)^n u$ 如所需，由竖线 Fourier 反演即得变换。尤其用光滑截断删去长 $L$ 的零端再送 $L\to0$，对固定光滑测试仅有 $O(L^{\kappa_0})$ 代价，没有额外的原点项。

对 (4) 用 $b=1/L$，将配对写为
$$
        \frac1{2\pi}\int_{\mathbb R}
             F((1+i x)/L)\int e^{(1+i x)v}\phi(v)dv\,dx.
$$
$L\le1$ 用 (3) 和内层的快降。$L\ge1$ 先减去 $F$ 在原点的 $K-1$ 阶 Taylor 多项式，其逆变换只在零点。余项在 $|(1+i x)/L|$ 小时由解析性控制，在其余区域由 (3) 控制，均至多 $C_K L^{-K}(1+|x|)^{N'_K}$。据此得 (4)。

## 配以真实磁二点

令 $G_X(t)=tK_X(t)/(2\pi)=\int e^{-mt}d\rho_X(m)$。由 (2) 只需求
$$
      \int F(m/P)d\rho_X(m)=
            \left\langle f,G_X(\cdot/P)-A^2 G_Q(\cdot/P)\right\rangle .
                                                                    \tag{5}
$$
按正半轴光滑二幂分割读右端。逐段可先换序，由 (4) 将 $\phi(v)$ 取为固定环窗乘 $e^{-mLv/P}$，导数代价由 $C e^{-mL/(4P)}$ 支付。其按两份质量谱的积分在 $L\le P$ 至多 $C(P/L)^{2\delta}$，由[短距二点 (4)](pressure.md#在真实空间取得幂余量)。在 $L\ge P$ 至多为常数。因 $\kappa_0>2\delta$，各段绝对可和。对每个固定 $m>0$ 两端截断可去，由上述 $u(t)$ 的估计及 $e^{-mt/P}$ 的无穷尾即有 (5)。

在 $L\le P$，两份 $G$ 的差及所需 Euler 导数在 $t\asymp L$ 上有
$C(L/P)^{\nu-2\delta}$ 上盖。这里先对 $K_X$ 用[压力稿 (4)](pressure.md#在真实空间取得幂余量)的略大指数，再用该稿末段的环带插值。$L>P$ 则用有界性。与 (4) 逐段相乘求和，取 $K$ 充分大，得 (5) 为 $O(P^{2\delta-\nu})$。这证明 (1)。整个证明只用 $z,y$ 为正实参数及它们的有限阶导数，未对靠近虚质量轴的真实磁谱作点值断言。
