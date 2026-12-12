# 单磁法向响应的两份实涂抹

取固定实际切线，用 t16w [点型 (1)–(5)][point]、[有侧法向式 (2)][normal]、[热波增益 (1)–(3)][gain]及其候选上游。以下使用实的两变量核。它让两侧的一阶读数有**逐个正则化参数相同的真空波和伴随真空波**，代价是普通两槽的差留在高类空转移。此处没有取该差的极限。与[有侧法向式][normal]原来的单变量复核不同，[伴随的三阶留数][adjoint]不在真空槽出现。

## 两个方向的核

坐标为 $2du\,dv-dy^2$，平移相位 $au+bv-ky$，真空能谱有 $a,b\ge0$。写 $L=2ab=M^2+k^2$，$M$ 是内部质量，$J$ 为[单磁等距][scalar]，$N$ 为磁质量。$Y=i\partial_k$，$H_q=bG_q$，其中 $G_q=\int q(Y+x)\mu(dx)$，$\Lambda^2=\int x^2\mu(dx)$，剖面概率质心在零。实 $q,f,h\in C_c^\infty(\mathbb R)$。图范数依
$$
     E=1+a+b,\qquad D=1+b,\qquad
     \mathcal D_s=\operatorname{Dom}(E^s D^s),\quad
     \mathcal X=\operatorname{Dom}(E^{1/2}D^{3/2}).
$$

取实 $\chi\in C_c^\infty(1,2)$，可取有号使 $\int\chi(d)dd/d=\int\chi(d)dd/d^2=1$。记
$$
  F(z)=\int_1^2\frac{\chi(d)}{d+z}\,dd,\qquad
  m^\sigma_\epsilon(\alpha,\gamma)=
        F\big(2\epsilon(\alpha+i\sigma0)(\gamma-i\sigma0)\big),
        \quad \sigma=\pm1,\quad 0<\epsilon\le1 .
$$
$\alpha,\gamma$ 是两槽的有号动量差，区别于 $a,b$。作 Fourier 变换时取正相位 $e^{i(\alpha u+\gamma v)}$。以下同样使用 $F'$，它对应把密度换为 $-\chi'$，由分部积分可核对。对这两种符号，下列式子中的核都是真分布，
$$
 \boxed{\begin{aligned}
   &\operatorname{supp}\check m^\sigma_\epsilon
                    \subset\{(u,v):\sigma u\ge0,\ -\sigma v\ge0\},\\
   &m^+_\epsilon-m^-_\epsilon=
          2\pi i\operatorname{sgn}(\alpha)\chi(-2\epsilon\alpha\gamma).
 \end{aligned}}                                                       \tag{1}
$$

确实 $\sigma\Im\alpha>0,-\sigma\Im\gamma>0$ 时乘积避开负半轴。$F$ 在割平面有界，连到两岸的边值均光滑，各阶导数也有界。可将密度在奇点附近扣除局部常数得到一致界，再用分部积分处理导数。故在 $u$ 的错误侧将 $\alpha$ 的反演路径移向 $\sigma i\infty$，在 $v$ 的错误侧同理移动 $\gamma$，按紧支测试分部得到首式。两边的符号满足 $m^\sigma_\epsilon(-\alpha,-\gamma)=\overline{m^\sigma_\epsilon(\alpha,\gamma)}$。当 $\alpha>0,\gamma<0$，正侧沿负实轴的下岸取值，故由 Cauchy 边值有次式，反向同理。$F'$ 的次式以 $-\chi'$ 换 $\chi$。

令 $T_\epsilon^\sigma(f,h)$ 为磁场 $\phi$ 的如下涂抹，其 Fourier 测试为
$$
            \widehat f(k)\widehat h_+(\gamma)
                       m_\epsilon^\sigma(\alpha,\gamma),\qquad
       \widehat f(k)=\int e^{-iky}f(y)dy,\quad
       \widehat h_+(b)=\int e^{ibv}h(v)dv .
$$
写 $T_{\epsilon,F'}^\sigma$ 表示改为 $F'$。在点型稿的域 $\beta/2<s\le1/2$ 上，二者都是一致有界的 Hermitian 型。具体证明如下。

在两槽同时限制 $a\le A,b\le B$，$A,B\ge1$。守恒的平移给转移矩形 $|\alpha|\le A,|\gamma|\le B$。先在这个矩形把 $m^\sigma_\epsilon$ 光滑截到两倍大，所需反变换的一次范数至多
$$
                     C(1+\log(2+\epsilon A B)).
$$
当 $\epsilon A B\le1$，将两坐标分别缩放到单位矩形，固定阶导数有共同上盖。否则先分 $|\alpha|\lesssim1/(\epsilon B)$ 与外面的二幂段 $|\alpha|\asymp A_0$。首段同前。外段用 $\alpha=A_0 x,\ \gamma=y/(\epsilon A_0)$，$x$ 在避零的紧段上。两岸的 $F(2xy)$ 连同至二阶的 $x,y$ 导数均有 $C/(1+|y|)$ 上盖，截断的各阶导数有界。故二阶 Sobolev 范数有界，反变换的一次范数由 Cauchy 给出。层数给出对数。符号乘到原场型相当于按这份可积核平均两方向的共同平移共轭。于是点型稿 (3) 给该矩形上的算子范数上盖
$$
       C\|f\|_1\|h\|_1 (AB)^{\beta/2}
                     (1+\log(2+\epsilon A B)).
$$
按两槽分别取 $1+a,1+b$ 的二幂段，余下的正幂 $s-\beta/2$ 吸收对数并绝对求和。取到单个矩形内的转移后，式 (1) 是光滑函数恒等式，故也是精确的矩阵元恒等式。

## 一阶读数

定义实线性于 $q$ 的 Hermitian 型
$$
 \begin{aligned}
     \mathcal A_\epsilon^\sigma
         &=\frac{i[H_q,T_\epsilon^\sigma(f,h)]
                      +T_\epsilon^\sigma(q f,h')}{2\epsilon}
               +T_{\epsilon,F'}^\sigma(q'f',h') .
 \end{aligned}                                                       \tag{2}
$$
此处对 $T(f,h)$ 的两个自变量分别是横窗和纵窗。$H_q$ 保持 $b$，从 $\mathcal X$ 到 $\mathcal D_{1/2}$ 有界，见[双楔稿 (1) 后][twin]及点型稿的保图证明。因而 (2) 有 $C/\epsilon$ 的 $\mathcal X\to\mathcal X^*$ 上盖。公式中的加号来自将 $v+q(y)$ 的位移移到实测试上所得的负号。

置
$$
   C_\epsilon^F=
        \frac{\Lambda^2}{4\epsilon}J[F(\epsilon N^2)]
                          +\frac12 J[F'(\epsilon N^2)] .
$$
用 $\delta_+=\beta-1/2$。则
$$
 \boxed{\begin{aligned}
     \mathcal A_\epsilon^+\Omega
          &=\mathcal A_\epsilon^-\Omega
           =(\mathcal A_\epsilon^+)^*\Omega
           =(\mathcal A_\epsilon^-)^*\Omega=:z_\epsilon,\\
     z_\epsilon(b,Y)
          &= i b\,\widehat h_+(b) f(Y)q''(Y)\, C_\epsilon^F
                     +O_{q,f,h,\chi,\eta}(\epsilon^\eta),\\
     \|C_\epsilon^F\|&\le C \epsilon^{-\delta_+/2},
                    \qquad 0<\eta<(3-4\beta)/10 .
 \end{aligned}}                                                       \tag{3}
$$
首行按型的伴随读取，且真空波确实在 Hilbert 空间内。第二行也是**普通 Hilbert 范数**。内部波 $C_\epsilon^F$ 不再带 $b$ 参数。若 $q''$ 在横窗上为零，读数的真空腿趋零。

先证长短尺度所需的界。写 $j_\epsilon=J[F(\epsilon N^2)]$、$j'_\epsilon=J[F'(\epsilon N^2)]$，撇号只对 $F$ 的变量求导。按
$$
 F(z)=\int_0^\infty w(s)e^{-sz}\,ds,\quad
      w(s)=\int_1^2 \chi(d)e^{-sd}\,dd\qquad(z\ge0),
$$
在热波估计中以 $w(s)$ 和 $-s w(s)$ 积分。$s\downarrow0$ 时 $\delta_+/2<1$，大端有指数衰减。[单磁长度上盖][scalar]按热 Gaussian 的余弦分片对 $\Lambda^2$ 多付 $C s\epsilon$。从而
$$
 \|j_\epsilon\|+\|j'_\epsilon\|\le C\epsilon^{-\delta_+/2},\qquad
 \|\Lambda^2j_\epsilon\|+\|\Lambda^2j'_\epsilon\|
                                \le C\epsilon^{1-\delta_+/2}.
$$
同样由[热波增益 (2)][gain]，对每个 $Y$ 一致有
$$
    (G_q(Y)-q(Y))j_\epsilon
          =\tfrac12 q''(Y)\Lambda^2j_\epsilon
                                    +O(\epsilon^{1+\eta}) .
                                                                    \tag{4}
$$
在 $s\epsilon>1$ 的尾只用上文的长度界与 $\|G_q\|\le\|q\|_\infty$ 即可。对 $j'_\epsilon$，只用 $|G_q-q|\le C_q\Lambda^2$。

两份 $T\Omega$ 都按 $\widehat f(k)\widehat h_+(b) J[F(\epsilon(N^2+k^2))]$ 读取。上述式子若 $b\to0$ 不加因子，需按负图理解。这里 $T(f,h)$ 在 (2) 真空上带 $H_q$，其余两项都带 $\widehat{h'}_+(b)=-ib\widehat h_+(b)$，故只需控制乘 $b$ 后的普通范数。按 $k$ 作 Taylor 得
$$
      F(\epsilon L)(f\otimes J1)
            =f\otimes j_\epsilon-\epsilon f''\otimes j'_\epsilon
                                  +O(\epsilon^{2-\delta_+/2})
$$
于横向和内部的二次范数，因 Laplace 积分中的余量只多付 $C\epsilon^2 s^2 k^4$。左端为这一磁谱定义的记号。将 $f$ 换成 $q f$ 同样成立。于是 (2) 的首分式在省掉 $ib\widehat h_+$ 后给
$$
     \frac{f q''}{4\epsilon}\Lambda^2 j_\epsilon
                   +(q'f'+q''f/2)j'_\epsilon
                           +O(\epsilon^\eta).
$$
最后一项的主部为 $-q'f'j'_\epsilon$，证 (3)。在以上计算中可以先用正紧 $b$ 带。去掉该带时 $b\widehat h_+\in L^2(db/b)$，零动量真空由翻号排除，其他 $b=0$ 分量在单磁真空腿不存在。

## 外楔上的实作用

$h$ 支于 $[v_-,v_+]$。对正号令 $C$ 为开楔 $u<0,v>v_+$ 内的紧局域平移光滑有界算子，负号用 $u>0,v<v_-$。则对两侧分别有
$$
    \boxed{\qquad
     \mathcal A^\sigma_\epsilon C\Omega=C z_\epsilon,\qquad
      (\mathcal A^\sigma_\epsilon)^* C\Omega=C z_\epsilon .
      \qquad}                                                        \tag{5}
$$
按 $\mathcal X^*$ 读。用严格 $v$ 余量，先在小实 $\tau$ 上将 $T^\sigma_\epsilon$ 换成 $e^{i\tau H_q}T^\sigma_\epsilon e^{-i\tau H_q}$。依[晚楔计算 (5)][point]，$e^{-i\tau H_q} C e^{i\tau H_q}$ 留在有足够 $v$ 余量的相应楔内，并保持所需的图域。由 (1)，原来的实核卷积场在对楔一侧。为使严格支撑成立，先将核与支在相同开象限的小光滑近似单位卷积。频率上乘 Schwartz 窗，整体为 Schwartz，空间大截断保持所用对楔。逐个真空腿和伴随腿在紧截断时用有界谱函数对易，再在图配对下撤去大截断。撤去小卷积可在固定矩形上用平移连续性，其余按上节的共同图上盖。注意在这一步卷积前后可保持同一个 $v$ 余量。最后在 $\tau=0$ 求导，$e^{i\tau H_q}$ 对 $\mathcal X$ 向 $\mathcal D_{1/2}$ 强可微，由半阶保图及多出的一次 $D$ 权即可。另两份未共轭的 $T$ 同理。这给 (5)，没有对共轭后的算子要求关于平移光滑。

## 余下的差

在固定 $b$ 上盖 $B$ 内，(1) 使每项两侧之差只读磁场转移
$$
                   -2\epsilon\alpha\gamma\in[1,2],\quad
                   |\alpha|\ge (2\epsilon B)^{-1}.                \tag{6}
$$
在 (2) 的对易子中，(6) 约束的是 $H_q$ 作用之后的两槽。即使原输入是紧普通能带，也不能将该带上盖加在 $H_q$ 输出的 $a$ 上。上下两项无 $H_q$ 时，在原输入输出同属固定紧能带下均严格消失。

在参考纯幂表示中，代入 $\Lambda^2 J[e^{-sN^2}]=J[(4(d-1/2)s-4s^2N^2)e^{-sN^2}]$，可验算 $C_\epsilon^F$ 的分布极限为 $(d-1)J1$。这里用了 $F'(0)=-1$。尚未在实际切线上求出 $C_\epsilon^F$ 的极限或排除 (6) 在非真空方向的残项。

[point]: ../../20261211-conformal-locality/shellflux/point.md
[normal]: ../../20261211-conformal-locality/shellflux/normal.md
[gain]: ../../20261211-conformal-locality/shellflux/gain.md
[adjoint]: ../../20261211-conformal-locality/shellflux/adjoint.md
[scalar]: ../../20261211-conformal-locality/light/scalar.md
[twin]: ../../20261211-conformal-locality/shellflux/twin.md
