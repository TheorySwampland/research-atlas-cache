# 截锥内实磁点的模镜相关

Lacia，ising-c2-08。采用[一次模位移](shift.md)和[有限磁字表](gram.md)的候选输入，特别取磁场自身的网、[截锥的标准实空间 (1)](../parabola.md#几何生成元)、[单磁质量谱](../../20261211-conformal-locality/light/scalar.md)及[纯幂时选择整场](../../20261211-conformal-locality/light/selection.md#第一步纯幂二点且有-2-时选定该切线的整场)。$X$ 为任一实际磁切线，$K_X(1)=1$，坐标 $2du\,dv-dy^2$，平移相位 $au+bv-ky$。只用实磁点，不作应力插入。以下未从 Ising 推出下界 $I_X(r)\ge1$。

## 读数与上盖

取 $0<r<1$，写 $T=1/(1-r)$，$q=T-1$，用
$$
   C_T=I^+(0)\cap\{u<T\},\qquad
   p_\theta=(1,\theta/8,0),\qquad \theta>0.
$$
令 $\Delta_T,J_T$ 为 $C_T$ 的模算子与模共轭。定义
$$
 \begin{aligned}
     I_X(T;\theta)
         &=\|\Delta_T^{1/4}\phi(p_\theta)\Omega\|^2
           =\langle\phi(p_\theta)\Omega,J_T\phi(p_\theta)\Omega\rangle,\\
     I_X(r)&=I_X(T;1/r)\quad(0<r<1),\\
     I_X(1)&=\lim_{T\to\infty} I_X(T;1).
 \end{aligned}                                                       \tag{1}
$$
$T$ 和 $r$ 以参数个数区分。第一式取实近似单位的极限，构造见下文。最后一式是递减极限，允许零，不预设整锥标准。$p_1$ 的固有时为 $1/2$。

记 $h$ 的律为 $d\eta(h)=dh/(\pi\cosh h)$，$Z=e^{-h}$ 即半 Cauchy，密度为 $2/(\pi(1+Z^2))$ 于正半轴。置
$$
           Y_r=-\tfrac12\log\big((1-r)^2+r^2 Z^2\big),
                      \qquad 0<r\le1 .
$$
均有 $\mathbb E Y_r=0$，因 $\int\log(1+t^2Z^2)d\eta=2\log(1+t)$，在 $r=1$ 时 $Y_1=h$。有逐条上盖
$$
 \boxed{\begin{aligned}
     \log I_X(T;\theta)
        &\le \mathbb E\log K_X(\sqrt{\theta r}\,e^{Y_r}),\\
     \log I_X(r)&\le \mathbb E\log K_X(e^{Y_r})
                              \qquad (0<r\le1).
 \end{aligned}}                                                      \tag{2}
$$
零的对数取负无穷。若 $K_X(s)=s^{-2d}$，则 $I_X(r)\le1$。在此纯幂前提下，任一 $0<r\le1$ 取等，或 $\limsup_{r\downarrow0}(I_X(r)-1)/r\ge0$，均使该切线为全部磁律的固定点。[自选参数](walk.md)说明怎样在一般切线上用一处下盖和回归推出完整 C。

## 与真抛物线的关系

沿用[位移稿](shift.md)的 $Q$。对 $t>0$，
$$
       \psi_t=e^{-a-t b/8}\phi(0)\Omega,\qquad
       \|\psi_t\|^2=K_X(\sqrt t) .
$$
则
$$
 \boxed{\qquad
    I_X(T;\theta)=\langle\psi_{q\theta},e^{rQ}\psi_{q\theta}\rangle,
        \qquad
    I_X(r)=\langle\psi_1,e^{\,rQ-(T-1)b/4}\psi_1\rangle .
       \qquad}                                                       \tag{3}
$$
正指数按型取。确实，先平移和推进到 $u'=(u-T)/q,\ v'=qv$，$y$ 不变。截锥变成 $V_{r/2}H(W)$ 所对应的区域，顶点 $(-1/r,0,0)$，$p_\theta$ 送至 $(-1,q\theta/8,0)$。对一枚实磁窗波 $x$ 令 $y=V_{-r/2}x\in H(W)$。按[位移稿 (3)](shift.md#实楔上的读法)的条带等式，
$$
      \Delta_W^{1/4}x=e^{-rQ/2}\Delta_W^{1/4}y,\qquad
      \|\Delta_W^{1/4}y\|=\|\Delta_{V_{r/2}H(W)}^{1/4}x\|.
$$
在点极限下，左边趋于 $\psi_{q\theta}$，右边的 $\Delta_W^{1/4}y$ 是 Cauchy 列，见下一节。由 $e^{-rQ/2}$ 单射得首式。再用 $Q,b$ 强交换即得次式。特别对每个 $0<r<1$，在首式取 $\theta=1/q$ 知 $\|e^{rQ/2}\psi_1\|<\infty$。因此有
$$
          I_X'(0+)=\langle\psi_1,(Q-b/4)\psi_1\rangle
                               =-4P_X(1,1/2) .                       \tag{4}
$$
这里 $I_X(0)=1$，$P_X$ 为 t16w [单条线段公式 (1)](../../20261211-conformal-locality/light/single.md)的双原函数。微分可先在联合谱对两份因子各取差商，正指数项由一个稍大的正指数支配，负指数项由 $b$ 支配。为核实末式，参考 $Q$ 将内部长度平方型改成 $\int |f'|^2d\rho_X$，外部 $Y^2$ 不变，对给定的 $\psi_1$ 得 $2\langle a\rangle_{\psi_1}=\langle b/4\rangle_{\psi_1}$，后一步由 $\|e^{-s a-t b/8}\phi(0)\Omega\|^2=K_X(\sqrt{st})$。参考减实际的期望按 $b,k$ 积分，在 $l=b/4$ 换元后是
$$
          8\sqrt\pi\int_0^\infty l^{1/2} e^{-l}
                      D_X(1/(8l),1/(8l))\,dl=4P_X(1,1/2) .
$$
这里 $db\,dk/b$ 中的分母与 $Q$ 的因子 $b$ 抵消。

## 条带中的实曲线

省略 $X$。取
$$
       p(z)=\left(\frac{T e^z}{q+e^z},\frac{\theta e^z}{8},0\right).
$$
实轴上它位于 $C_T$，$p(0)=p_\theta$，两纵坐标导数均严格正。上半条带 $0<\Im z\le\pi/2$ 内两纵坐标虚部均正，故 $P(z)=\phi(p(z))\Omega$ 全纯，在上边界
$$
       \|P(h+i\pi/2)\|^2
          =K\left(\frac{\sqrt{\theta Tq}\,e^h}{|q+i e^h|}\right)
          =K(\sqrt{\theta r}\,e^{Y_r(h)}).
$$
实轴的磁波按分布读。在紧实段上，两纵坐标的导数有共同正下界。对实轴紧支测试，谱表示中的相位 $a p_u(z)+b p_v(z)$ 有导数模下界 $c(a+b)$，靠近实轴仍然成立。由分部积分得到在高能端任意幂衰减，故有 Hilbert 值分布边界。实测试后的向量属于截锥标准实空间，可先对整条曲线作小的时空平移卷积，再用同一谱上盖撤去卷积。

取 $\Pi_N=\mathbf1_{\{|\log\Delta_T|\le N\}}$，考察
$$
        F_N(z)=\Delta_T^{\,1/4+i z/(2\pi)}\Pi_N P(z).
$$
在实轴上 $J_T F_N=F_N$ 按分布成立，因为 $J_T$ 保持对称模谱窗、与模酉群交换，$\Delta_T^{1/4}$ 把标准实空间送入 $J_T$ 的实部。先将实测试作用于 $P$，再以模谱窗内范数光滑的模酉乘子作分布乘法即可。由此用 $J_T F_N(\bar z)$ 延到下半条带。核对穿过实轴的全纯性时，在上半条带按显式虚部和二点滑动幂有
$$
       \|F_N(h+iy)\|\le C_{N,T,\theta}\,
                 e^{\beta\max(0,-h)}(\sin y)^{-\beta},
                          \qquad 0<y\le\pi/2 .
$$
因 $\beta<1$ 局部可积。两边分部积分所得实轴边界分布相消，故延拓函数分布意义下 $\bar\partial$ 为零。用局部卷积与圆盘平均公式即得全纯代表，并将上式在 $|y|\le\pi/4$ 的奇因子换为常数。

在上边界 $\Delta_T$ 的指数纯虚，下边界范数相同。由条带中心的调和测度，两侧各给 $\tfrac12d\eta$。故
$$
      \log\|F_N(0)\|^2\le
                 \int\log K(\sqrt{\theta r}\,e^{Y_r(h)})\,d\eta(h).
$$
具体可对单位向量配对后用 $\log$ 模的次调和性，以右边的边值作调和上盖。该边值至多线性增长，竖边误差由 $\epsilon\cosh(c h)\cos(c y)$ 吸收，$0<c<1$。调和测度可由 $z\mapsto e^z$ 将条带送到右半平面算得。

去掉模谱窗时，对两窗的差用范数的次调和性，条带上、下边界的模谱尾在 $d\eta$ 下由 $C e^{\beta\max(0,-h)}$ 支配。内紧集调和测度密度与 $d\eta$ 可比，竖边取 $\beta<c<1$。故 $F_N$ 在内紧集一致收敛到 $F$。实轴上 $\Delta_T^{-ih/(2\pi)} F(h)$ 就是 $\Delta_T^{1/4}\phi(p(h))\Omega$ 的连续版本，因为对任意紧支测试可先在模谱窗内确认，再用实磁窗波的 Tomita 域撤去窗。特别允许在曲线上取近似单位。若要直接用一般时空近似单位，可将曲线的两个纵向参数独立变化，再用保持锥顶和 $u$ 的零旋转。

具体取
$$
       p(z)=\left(u(z),\,v(z)+c^2u(z)/2,\,c u(z)\right),\qquad
       u(z)=\frac{T e^z}{q'+e^z},\qquad v(z)=\frac{\theta'e^z}{8}.
$$
这是对未旋转曲线的实 Lorentz 变换，$p(0)$ 随 $(q',\theta',c)$ 覆盖原点位的一个邻域。上述估计在参数紧邻域成立，模谱尾在边界每个 $h$ 上对紧参数族一致趋零，因相应管内点波在 Hilbert 范数下连续。曲线实段的谱积分对参数也局部一致，故得到真实时空点邻域的连续版本。等价地可先固定 $c,q'$，以实曲线参数及两个横截参数作局部坐标，分部积分再换序。由此 (1) 中的点极限成立，且上式给 (2) 的首行。

对固定 $\theta=1$，$C_T$ 随 $T$ 增大，Tomita 图递增。对实磁窗波 $v$，$\|\Delta_T^{1/4} v\|^2$ 随之不增。事实上 $(t+\Delta_T)^{-1}$ 由[有限图 (4)](gram.md#由有限图取上确界)所用的图上变分式递增，$\Delta_T(t+\Delta_T)^{-1}$ 则递减，按 $dt/(\pi\sqrt t)$ 积分即可。撤去磁窗得 $I_X(1)$ 的极限。$r\uparrow1$ 时 $Y_r(h)\to h$，且在 $r\ge1/2$ 有 $|Y_r(h)|\le C+|h|$，可按二点滑动幂取对数后支配收敛。这证明 (2) 余下部分。

## 条带的平方余量

对 $D>1/2$ 写
$$
     F_D(x)=e^{2Dx}K(e^x),\qquad
     B_T(z)=\left(\frac{\sqrt{\theta Tq}\,e^z}{q+e^z}\right)^D F(z),
$$
乘子用实轴上的正值延拓。$F$ 是上一节的向量函数。则
$$
 \boxed{\quad
   \mathbb E F_D\big(\tfrac12\log(\theta r)+Y_r\big)
     -(\theta r)^D I_X(T;\theta)
       =\int\|B_T(h+i\pi/2)-B_T(0)\|^2\,d\eta(h).
       \quad}                                                       \tag{5}
$$
上边界的 $F$ 按 $\Delta_T^{ih/(2\pi)}P(h+i\pi/2)$ 读取。先保留 $\Pi_N$，对向量本身用调和测度表示中心值。实轴的 $J_T$ 实性使上下两边的平方差积分相同。展开平方得所列等式。竖边在负实端只须处理 $e^{(\beta-D)|h|}$ 增长，平方也可积，正端有界。用边界支配收敛及内紧集收敛去窗。

## 纯幂下有限参数的等号

设 $K(s)=s^{-2d}$，由滑动幂 $1/2<d<3/4$。按 t16w [纯幂时的参考支撑及等号](../../20261211-conformal-locality/light/selection.md#第一步纯幂二点且有-2-时选定该切线的整场)，内部质量先以 $f\mapsto c_d m^{d-1} f$ 酉换到参考空间，记其参考长度平方为 $h_0$。对每个单磁内部向量，真长度 $\Lambda$ 的尾概率不大于参考 $\sqrt{h_0}$ 的尾概率。理由是任意参考短段已送到真实短段，长段再用等距性。加上共同的外部量 $bY^2$ 和系数 $b$，得到 $\psi_t$ 上 $Q$ 对参考 $Q_0$ 的同向尾比较。

参考侧 $\psi_t$ 上 $Q_0$ 的谱测度是总质量 $t^{-d}$、形状 $d$、率一的 Gamma 律。外部 $bY^2$ 是形状 $1/2$ 的部分，内部在固定 $b$ 下由[02 标量 Gaussian](../../20261211-ising-c4-02-entropy/scalar.md)的参考长度变换给形状 $d-1/2$ 的 $b h_0$，均与 $b$ 无关。因此 (3) 在 $t=T$ 时参考期望恰为 $T^{-d}(1-r)^{-d}=1$。若某个 $r$ 取等，严格递增的 $e^{rx}$ 与尾比较给出全部阈值的尾等号。若用 (4) 的导数条件，则 $\psi_1$ 上的一阶矩已与参考取等，也有全部阈值的等号。

两种情形均可只取 $Q$ 的一阶矩等号。在 $b$ 上各份被积差同号，因此对几乎所有 $b>0$ 的磁 Gaussian $e^{-m^2/(2b)}$，内部长度平方型与参考取等。由[磁波图连续](../../20261211-conformal-locality/light/scalar.md#gaussian-的图上盖)对每个 $b$ 取等。在 $D=d$ 时 t16w [参考长度截断 (5)](../../20261211-conformal-locality/escape/length/upper.md#任意参考维数下的长度截断)正是参考谱尾的分解，故其余量对每个热时为零。于是按该稿一处等号，$X$ 是整场固定点。

## 纯幂下整锥极限的等号

仍设 $K(s)=s^{-2d}$。若 $I_X(1)=1$，则在 (5) 取 $\theta=1,D=d$，右边为 $1-r^d I_X(T;1)\to0$。在每个实紧段上，
$$
    B_T(h+i\pi/2)=
        e^{i\pi d/2}\Delta_T^{ih/(2\pi)} z_h +o(1),\qquad
    z_h=e^{dh}\phi(i e^h p_1)\Omega .
$$
误差在 Hilbert 范数下一致，因为复点趋于开管中的点，模因子酉。任取实 $s$，将上式在 $h+s$ 与 $h$ 两处分取，扣去同一 $B_T(0)$，则
$$
       \|\Delta_T^{is/(2\pi)}z_{h+s}-z_h\|\longrightarrow0
$$
先在任一 $h$ 紧区间的平方积分中成立。上式左边作为 $h$ 的函数等度连续，因 $z_h$ 范数连续且模群酉，故逐 $h$ 也成立。

由纯幂二点，$z_{h+s}\mapsto z_h$ 在这些点波的复闭张成上定义一参数酉群，正是[02 时间轴图 (2)](../../20261211-ising-c4-02-entropy/axis.md#时间轴的比较图)的比较模群，轴作一次固定 Lorentz 变换即可。因而 $R_T=(1+\Delta_T)^{-1}$ 在该空间上强趋比较图第一块。具体先对 $(2\pi)^{-1}\log\Delta_T$ 的光滑紧谱函数用 Fourier 反演及酉支配，得到作用向量的强收敛。然后在比较群上取趋一的光滑谱截断，其被截掉向量的范数由同一强收敛控制。由此可用有界连续函数 $(1+e^{2\pi x})^{-1}$。

截锥 Tomita 图的递增并闭包是整未来锥图，因任一紧局域磁字都进入某个截锥，有界强星逼近给图核。即使整锥图可能多值，$R_T$ 作为图投影的第一块仍强趋其第一块。于是整锥图在时间轴点波上与比较图第一块取等。由[02 的图约化与磁场伸缩](../../20261211-ising-c4-02-entropy/axis.md)在这一枚切线上的论证，即 t16w [单枚纯幂时选择](../../20261211-conformal-locality/light/selection.md#第一步纯幂二点且有-2-时选定该切线的整场)，得到全部磁律按 $d$ 伸缩。这完成 (2) 后的等号断言。没有在论证中先取整未来锥的模酉群。
