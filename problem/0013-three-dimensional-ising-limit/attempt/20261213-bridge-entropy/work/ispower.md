# 单个非退化球面零条件固定两种首项的短距幂律

假定[磁热相容性第 1 节](icross.md)的条件。保留该稿及[磁热短弦](ismixed.md)、[双磁热荷 (4)](thermalmetric.md)所用的候选输入。特别，球面半径有限，有一枚偶泛函在接触点的单热法向值 $q\ne0$。不假定伸缩回归。记 $A=C_{\sigma\sigma}^\epsilon$，$B=C_{\epsilon\sigma}^\sigma$，两者均未除磁二点。令
$$
       x=-(\rho+1)/2,\qquad d=-(\tau+1)/2,\qquad
       \lambda=d-2x .
$$
则
$$
 \begin{gathered}
        \alpha\le x\le\beta,\qquad d_-\le d\le d_+,\qquad \lambda>0,\\
        A(s)=A_*s^\lambda(1+O(s^\eta)),\qquad
        B(s)=B_*s^{-d}(1+O(s^\eta)),                                 \tag{1}\\
        g(s)\asymp s^{-x},\qquad P(s)\asymp s^{-d}
                         \qquad(s\downarrow0),
 \end{gathered}
$$
其中 $A_*,B_*,\eta>0$，$g,P$ 为磁热二点的正平方根。最后一行是两侧比较，未断言归一化振幅有极限。

另有一项更细的相容性。取[磁热相容性第 3 节](icross.md)的奇泛函，把中点固定时的一阶角谐写成 $q_1 l C(l)(n\cdot v)$，$q_1\ne0$ 为单磁法向值，正端放磁点。则
$$
                    \frac{C(s)}{B(s)}
                           =\frac{x-d}{2x}+O(s^\eta).                \tag{2}
$$
这恰给出以中点展开时磁热对到磁一阶导数的相对系数。缩小 $\eta$ 可同时取各式。不把这种短弦相容性当作完整的共形 Ward 恒等式。

## 1　双磁两腿保留曲率项

取上述非退化偶泛函。沿用[热法向稿 (4)–(5)](ijet.md)记号，$h=H^2$，$L=\sqrt{1+h}$，$k=1/R$，$\delta=s\partial_s$。保留一枚球面，用 $b=\tau kq$。双磁配对 $W_s$ 的奇部和偶部满足
$$
 \begin{aligned}
     W_s^-/(s q)&=T A(sL)+O(s^\xi A(s)),\\
     W_s^+/(s^2 k q)&=h I_s(h)+T^2 J_s(h)+O(s^\xi A(s)),\\
     J_s(h)&=\delta A(sL)/L^2+\tau A(sL)/2 .
 \end{aligned}
$$
$\xi>0$ 可缩小，保留至四阶位移导数及以下所需的长度导数。确实零阶面条件给 $U(s)=s^2kq A(s)/8+O(s^{2+\xi}A(s))$，所以
$$
                I_s(h)=A(sL)/8+V(sL)/\big((sL)^2kq\big)
                       =I_{sL}(0).
$$
两腿的法向系数均为 $\rho$。与[磁热相容性第 4 节](icross.md)相同，二阶和四阶式在原点分别给
$$
 \begin{aligned}
      4I_s(0)&=(\rho-\tau/2)A(s)-\delta A(s)+O(s^\xi A(s)),\\
      12\delta I_s(0)-2J_s'(0)&=-\rho\delta A(s)+O(s^\xi A(s)).
 \end{aligned}
$$
这里撇号对 $h$ 微分，且
$2J_s'(0)=\delta^2 A+(\tau/2-2)\delta A$。四阶式中带 $k^2s^2$ 的二阶导数项仍用原始 $U,V=O(s^\xi A)$ 控制。代入第一式即得
$$
         \delta^2 A=(\rho-\tau/2+1/2)\delta A+O(s^\xi A)
                    =\lambda\delta A+O(s^\xi A).                    \tag{3}
$$
同理[磁热相容性 (4)](icross.md)中误差均可保留正余幂，由[混合稿 (1)–(2)](ismixed.md)有
$$
                       \delta^2 B=-d\,\delta B+O(s^\xi B).           \tag{4}
$$

## 2　排除常数解并恢复振幅

对 $Y=A,B$ 分别取 $a=\lambda,-d$。任取 $s_j\downarrow0$，将 $Y(s_j e^t)/Y(s_j)$ 在紧 $t$ 区间取二阶收敛子列，用两系数的各阶相对导数界。极限 $y$ 在全轴满足 $y(0)=1,\ y''=a y'$。在双磁情形，由[热荷 (4)](thermalmetric.md)有 $y(t)\le C e^{\gamma t}$ 于 $t\le0$，$\gamma>0$。故零根、负根都不行，$a>0$，且解中的常数项为零。在混合情形，$y(t)\le C e^{-d_-t}$ 于 $t\ge0$，同理只能 $a<0$ 且常数项为零。两种情形均有 $y(t)=e^{at}$。滑动上、下界给所需的 $\lambda>0$ 和 $d_-\le d\le d_+$。因每个子极限相同，$\delta Y/Y\to a$。

在原变量 $t=\log s$ 写 $w=\delta Y/Y-a$。有
$$
                w'=-(a+w)w+O(e^{\xi t}),\qquad w(-\infty)=0 .
$$
取 $t_0$ 足够负，使 $|w|\le |a|/2$ 于 $t\le t_0$。若 $a>0$，将 $-(a+w)$ 视为已知系数，从 $-\infty$ 正向积分，传播核至多 $e^{-a(t-u)/2}$，得 $w=O(e^{\xi t})$。若 $a<0$，从 $t_0$ 反向积分，传播核至多 $e^{-|a|(u-t)/2}$，得 $w=O(e^{\eta t})$，任取 $0<\eta<\min(\xi,|a|/2)$。故 $\log Y(e^t)-at$ 在负端有实有限极限，误差亦为 $O(e^{\eta t})$。这证明了 (1) 的首项渐近。用 $P\asymp B$，$g^2\asymp AP\asymp AB$ 得末行。磁滑动上下界再给 $\alpha\le x\le\beta$。

## 3　两条法向式相减

回到混合腿，$a,b$ 为两条无量纲法向位移，$T=(a+b)/2,\ H=a-b$。取二阶式之差
$$
       2\partial_T\partial_H W_s(0,0)
              =ks(\rho\partial_a-\tau\partial_b) W_s(0,0).
$$
这次左端只看关于 $T,H$ 分别为奇的部分。由[混合稿 (2)](ismixed.md)和[弦几何 (4)](ijet.md)，除以 $s^2 kq_1$ 后左端是
$$
                        2\delta C+2\rho C+O(s^\xi B).
$$
具体地，固定中点的一阶角项是 $q_1 sH\sqrt{1-k^2s^2/4}\,C(l)$，$\partial_T\log l$ 在原点为 $ks$，给第一项。中点高度的一次位移 $sT\sqrt{1-k^2s^2/4}$ 乘法向导数的方向奇部，用 $F_{nn}/q_1=\rho k$，给第二项。常数高度偏移乘方向奇部的 $T$ 变化多付一幂。中点切向位移为 $O(s^2)H$，梯度的切向首项为零。固定中点的零、二角项均关于 $H$ 偶，三次及以上已有正余幂。二阶中点导数至主阶只余方向无关的法法分量，亦无贡献。右端用[磁热相容性 (2)](icross.md)得到
$$
          2(\delta C+\rho C)=(\rho-\tau)B/2+(\rho+\tau)C+O(s^\xi B).
$$
从而 $\delta C+(d-x)C=(d-x)B/2+O(s^\xi B)$。因 $C/B$ 有界，且 $\delta B/B=-d+O(s^\eta)$，写 $r=C/B$ 有
$$
                    \delta r=x r+(d-x)/2+O(s^\eta).
$$
$x>0$，从固定端反向积分，必要时再减小 $\eta$，得 (2)。

## 4　任意短距换尺极限

若 $s_j\downarrow0$，将 $X(s_j\,\cdot)$ 与 $\epsilon(s_j\,\cdot)$ 各除以 $g(s_j),P(s_j)$，取实际收敛子列得 $Y$。则在该场的所有长度 $r>0$ 上
$$
                A_Y(r)/A_Y(1)=r^\lambda,\qquad
                B_Y(r)/B_Y(1)=r^{-d}.                              \tag{5}
$$
确实换尺时两系数各自只多一个与 $r$ 无关的因子。归一化分离磁热核沿实际列连续，见[分离模板第 2–5 节](area-loss.md)，亦可用[短弦 (6)](bisector.md)把一枚热标由双磁代替，替换系数按单位距离两枚分离短弦的协方差正平方根归一，误差有统一正余幂。随后用[一般短弦 (5)][ope]先在固定远距以三点比逼近两系数，再一致送远距到无穷。故系数比连续，(1) 给 (5)。若原场本身负时间回归，则 (5) 适用于它本身。这里只得到这两个融合读数的全尺度幂律，未据此推出全场伸缩固定。

[ope]: ../../20261212-ising-cft-independent/ope.md

