# 截锥导数的角能量上界与质量分辨

## 1　作用在什么波上

采用[截锥导数的磁加权极限](rgplusmean.md)、[内部质量共轭 (2)](currenttransport.md)、02 [共用磁列][column]、[长度 Mellin 式 (2)][mellin]、03 [抛物线 (1)–(4)][par]及[角能量和式 (1)–(5)][strip]的候选前提，取**同一增广网**和磁二点正权概率。结论限于这份概率。以下均为纸面候选。

记正权磁维数为 $d=1/2+\delta$，$\nu=1-\delta$，$0<\delta<1/4$。共用单磁嵌入、真质量和真长度记为
$$
        J:L^2(m^{2\delta-1}dm)\longrightarrow\mathcal K,\qquad
        M J=Jm,\quad Q=\Lambda^2 .
$$
磁振幅并入 $J$ 的等距归一。长度侧的伸缩乘子用粗体 $\mathbf m$，角质量型为 $A+2tC+t^2 I$，沿用 03 的规范。定义非负偶函数
$$
 g(t)=1-\|\mathbf m(t)\|^2+\frac{A[\mathbf m(t)]}{1+t^2},
 \qquad B(t)=(1+t^2)g(t).
$$
由 03 条带式 $g$ 有界。若真长度无零分量，则 $B=A[\mathbf m]$。保留首项使下文不必先作此假设。本文的角指对数长度分解中的角变量。

取 $f(m)=e^{-m^2/2} a(m^2)$，$a$ 实，允许常数加实 Schwartz 函数。特别可取任意偶光滑紧支磁质量波。令 $b(y)=e^{-y}a(y)^2$，故 $b(m^2)=f(m)^2$。取 $s>0$，测补偿后的质量能量
$$
 E_s(f)=s^2\left\|M e^{iQ/(2s)}e^{isM^2/2} Jf\right\|^2 .
$$
这里相位后的输出不投回磁列。置
$$
 \mathcal R(f)=
    \int_0^\infty |f'(m)|^2 m^{2\delta-1}dm
       -\frac{\nu^2}{2}\int_0^\infty
                   \frac{b(y)-b(0)}{y^{1+\nu}}\,dy .
$$

**候选定理。** 存在不依赖 $f$ 的有限实常数 $\mathfrak b$，由第 4 节公式给出。$s\to\infty$ 时
$$
 \boxed{\quad
 E_s(f)=\mathcal R(f)+s^\nu
    \left[\mathfrak b f(0)^2+\frac12\int_0^\infty t^\delta g(t)b(t/s)\,dt\right]
       +\begin{cases}
           O_f(s^{-\delta}),&\bar k(\infty)<\infty,\\
           O_f(1),&\text{一般情形}.
         \end{cases}
       \quad}                                                        \tag{1}
$$
$\bar k$ 是前稿的磁加权截锥期望。对正质量紧窗令 $v(x)=e^{-\nu x}f(e^x)$，则 $\mathcal R(f)=\|v'\|_2^2$，角项和全部增长直接局部化为
$$
       E_s(f)=\|v'\|_2^2+
           \tfrac12\int_0^\infty t g(t)
                |v(\tfrac12\log(t/s))|^2\,dt
                     +\text{式 (1) 的余项}.                       \tag{2}
$$
特别，这里没有用不同角频率之间的互消来作上界。

将 $f_*(m)=e^{-m^2/2}$ 放入 (1)，$N=\|f_*\|^2=\Gamma(\delta)/2$，得到
$$
 \boxed{\quad
   8R^2\bar k'(R)=3+
       \frac{(2R)^\nu}N\left[2\mathfrak b+
                 \int_0^\infty t^\delta e^{-t/(2R)}g(t)\,dt\right]
               +\text{式 (1) 的余项}.
       \quad}                                                        \tag{3}
$$
此处截面 $R$ 按[上轮导数稿](rgplusmean.md)的半单位虚时磁点，$s=2R$。具体地，[全纯稿 (3)](rgplus.md)中 $\epsilon=1$ 的左边按 $x$ 分解，每档为 $2x E_{s/x}(f_*(\,\cdot\,/\sqrt x))$ 乘磁振幅常数。共用列的几何伸缩把这变为 $2x^\delta E_s(f_*)$ 乘该常数。同样的档波普通范数平方为 $x^\delta N$ 乘该常数，总普通范数为一。于是 $8R^2\bar k'(R)-1=2E_s(f_*)/N$。而 $\mathcal R(f_*)=(\delta+\nu)N=N$，得到 (3)。

## 2　把两个不同的分析输入接起来

记 $p=\pi/2$，沿用 03 的
$$
 D(t)=1-\|\mathbf m(t+i)\|^2,\quad
 F(t)=(t^2+\nu^2)(1-D(t)),\qquad U(t)=t-F(t)/t .
$$
在 $t\ge1$ 有 $|U(t)|\le C t$。由 03 [角能量和式 (5)][strip]在极点取零后微分，
$$
 U'(t)= p^2 F(0)\operatorname{csch}^2(pt)
                     +(K*g)(t),\qquad K(t)=\tfrac p2\operatorname{sech}^2(pt).
                                                                    \tag{4}
$$
$K$ 偶、质量一、指数衰减。由 03 抛物线极限，$\bar k(\infty)<\infty$ 等价于 $c=\lim_{t\to\infty}tD(t)<\infty$，此时 $U$ 在 $[1,\infty)$ 有界，$D(t)=O(1/t)$，且 $g$ 可积。此处 03 整锥用单位高度，换成半高并重选磁单位只差正的固定因子。以下精确系数均直接按上节计算。

设 $q(s)=\|\Lambda e^{isM^2/2}Jf\|^2$，参考值为
$$
 q_0(s)=\int|\partial_m(e^{ism^2/2}f(m))|^2m^{2\delta-1}dm .
$$
参考值由 02 [磁波 (3)][scalar]的 Gaussian 变换及极化得到。对本页的 $a$，在 $m^2$ 作 Fourier 展开，积分在质量、参考长度的一阶图内均绝对收敛。真长度图由参考图控制。相位共轭给
$$
 \begin{split}
 E_s(f)&=s^2\|MJf\|^2-s q'(s)+q(s)\\
       &=\|f'\|^2+(s\partial_s-1)[q_0(s)-q(s)] .                    \tag{5}
 \end{split}
$$
第一行用 $q'=-i[M^2,Q]/2$ 的型期望，微分的输入有同样的 Gaussian 图控制。第二行用 $q_0(s)$ 的二次式，$\|f'\|$ 按原磁质量测度。下文利用 (4) 把 (5) 中看似不定号的导数变成可在角频率上切分的正量。

## 3　有号磁波的 Mellin 展开

取有限复测度 $\sigma$，满足 $a(y)=\int e^{iuy/2}\,d\sigma(u)$。它由零点原子和 Schwartz 密度组成，且 $d\sigma(-u)=\overline{d\sigma(u)}$。定义
$$
  z_u=\tfrac12(1-i(s+u)),\qquad
  w(t)=\frac1{2\pi}e^{\pi t/2}
                 \left|\Gamma\left(\frac{1+\delta-it}{2}\right)\right|^2 .
$$
由 02 [长度 Mellin (2)–(3)][mellin]，$q_0-q$ 对应 $u,v$ 的两槽核是
$$
 \int_\mathbb R D(t) w(t)
 \exp\left\{\tfrac{\nu}{2}(\log\bar z_u+\log z_v)
             +\tfrac{it}{2}(\log z_v-\log\bar z_u)-\tfrac{\pi t}2\right\}dt .
$$
此处对原 Mellin 变量反号，$D$ 为偶函数。右半平面取主对数。要对上式乘 $d\bar\sigma(u)d\sigma(v)$ 积分。以下写 $\mathcal B(y)=-\delta b(y)-y b'(y)$。有
$$
  (s\partial_s-1)(q_0-q)
     =(s/2)^\nu\int_\mathbb R w(t)D(t)\mathcal B(t/s)\,dt
           +\begin{cases} O_f(s^{-1}),& c<\infty,\\
                            O_f(1),&\text{一般情形}.
             \end{cases}                                            \tag{6}
$$

说明余项的阶。先限 $|u|,|v|\le s^{1/8}$，补集在原两槽积分及 $s\partial_s$ 后皆快降，因参考长度图和其导数至多按 $1+s+|u|+|v|$ 多项式增长。令 $\tau=1-i(v-u)/2$，将
$\log z_v=\log(s/2)-i\pi/2+\log(1+(v+i)/s)$ 及共轭式代入。提出 $(s/2)^\nu e^{-\tau t/s}$ 后，剩余指数的一阶修正是
$$
      \frac{\nu(u+v)}{2s}
          -\frac{it}{4s^2}(v+u)(v-u+2i).
$$
在 $(u,v)\mapsto(-v,-u)$ 下变号，$\tau$ 和测度不变，因此这一项及其 $s\partial_s$ 均消去。余项乘回主指数，除去 $(s/2)^\nu$ 后，连同一次对数导数，由
$$
  \frac{C(1+|u|+|v|)^6}{s^2}(1+|t|/s)^3
      \begin{cases}
         e^{-t/(2s)},& t\ge0,\\
         e^{2|t|/s},& t<0
      \end{cases}
$$
控制。直接对两对数用余项积分，再用 $|e^z-1-z|\le |z|^2 e^{|z|}$ 即得，因截断后修正中乘 $|t|/s$ 的系数为 $o(1)$。这里导数先对核作再截取积分区，不微分截断。$w(t)$ 在负端指数降，在正端 $O((1+t)^\delta)$。余项积分用 $D\le1$ 给 $O(s^{\nu-2+1+\delta})$，有限 $c$ 时多得一幂。主项撤去 $u,v$ 截断亦只损快降，$e^{-\tau t/s}$ 的两槽积分恰为 $b(t/s)$，证得 (6)。

## 4　长角频率的正项和短频率的常数

在整个实轴定义
$$
 W(t)=w(t)D(t)-2^{-\delta}\mathbf1_{t\ge1}
                       t^{\delta-1}(U(t)+\nu^2/t).
$$
由 $t^{\delta-1}(U+\nu^2/t)=t^\delta(1+\nu^2/t^2)D$ 和 Stirling 余项，$W$ 在正端为 $O(t^{\delta-2}D(t))$，负端指数降。将 (6) 对 $W$ 的项换成
$-\delta(s/2)^\nu b(0)\int W$，一般情形误差 $O_f(1)$，有限 $c$ 时 $O_f(s^{-\delta})$。确实正端只需对 $|W|$ 积 $\min(1,t/s)$，在负端保留 $O_f((|t|/s)e^{2|t|/s})$ 即可。

对剩余两项按 $t$ 分部，
$$
 \begin{split}
 \int_1^\infty t^{\delta-1}U(t)\mathcal B(t/s)\,dt
     &=U(1)b(1/s)+\int_1^\infty t^\delta U'(t)b(t/s)\,dt,\\
 \int_1^\infty t^{\delta-2}\mathcal B(t/s)\,dt
     &=-\tfrac{\delta}{\nu} b(0)
       -s^{-\nu}\int_0^\infty\frac{b(y)-b(0)}{y^{1+\nu}}dy+O_f(s^{-1}).
 \end{split}                                                        \tag{7}
$$
第二行先减常数再令 $t=sy$，$\delta+\nu=1$。注意 (6) 中此时的总前因子变成 $s^\nu/2$。

置 $h_s(t)=\mathbf1_{t\ge1}t^\delta b(t/s)$，$h_*(t)=\mathbf1_{t\ge1}t^\delta$。由 (4)，
$$
 \int h_s U' - \int_0^\infty t^\delta b(t/s)g(t)dt
         = b(0)\,\mathcal J+O_f(s^{-1})+O_f(s^{-\nu}) ,
$$
其中
$$
 \mathcal J=p^2F(0)\int_1^\infty t^\delta\operatorname{csch}^2(pt)dt
       +\int_\mathbb R (K*h_*-h_*)g-\int_0^1 t^\delta g(t)dt .
$$
有限 $c$ 时可去掉 $O_f(s^{-\nu})$。为证此式，将 $K$ 移到窗上。$K*h_*-h_*$ 的正端尾为 $O(t^{\delta-2})$，因 $K$ 的一阶矩为零。对 $h_s-b(0)h_*$ 用同一消去，$t>2$ 时卷积减原函数的绝对值至多
$$
          C_f\{ t^{\delta-2}\min(1,t/s)+s^{-1}e^{-c_1t}\}.
$$
只需在 $|r|\le t/2$ 对窗的 $t-r$ 变量用二阶导数界，补集用核的指数尾。$t\le2$ 时用 $C_f s^{-1}e^{-c_1|t|}$，$c_1>0$ 可缩小。故对有界 $g$ 积分给 $O_f(s^{-\nu})$，对可积 $g$ 给 $O_f(s^{-1})$。式中其余两项有紧支或指数降。

合并以上各式即得 (1)，其中
$$
       \mathfrak b=-2^{-\nu}\delta\int_\mathbb R W
                   +\tfrac12\left(U(1)-\delta\nu+\mathcal J\right).
$$
对 $f(0)=0$ 把 $\mathcal R$ 在 $x=\log m$ 下分部即得 (2)。若乘子是常单位向量，则 $g(t)=\nu^2/(1+t^2)$，$E_s(f)=\|f'\|^2$，此时 (1) 的 $s^\nu$ 级常数必须相消。不能只保留高频正项就把增长系数当作严格正。

## 5　上界的范围

式 (3) 给出的反向控制只用实际角能量和长度零部分。举例，若 $\int_0^T B(t)\,dt\lesssim T^{1+\zeta}$ 对 $T\ge1$ 成立，$0\le\zeta\le2$，则
$$
  \bar k(2R)-\bar k(R)
   \lesssim
   \begin{cases}
        R^{-\delta},&\zeta<\nu,\\
        R^{-\delta}\log(2R),&\zeta=\nu,\\
        R^{\zeta-1},&\zeta>\nu .
   \end{cases}
$$
直接分二幂段即可。下篇[临界矩与次项](coneuppersecond.md)说明第一行何时恰有非零首项，并给无需事先知道 $\zeta$ 的次项上界。这里没有从相位共轭本身证明角能量的增长指数，也未得到对所有实际场的 $R^{-1/4}$ 估计。

[column]: ../../20261211-ising-c4-02-entropy/glancing/simple.md
[mellin]: ../../20261211-ising-c4-02-entropy/mellin.md
[scalar]: ../../20261211-ising-c4-02-entropy/scalar.md
[par]: ../../20261211-ising-c4-03-even-channel/support/parabola.md
[strip]: ../../20261211-ising-c4-03-even-channel/support/strip.md
