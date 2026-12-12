# 越过单侧水平解析管的特征线

在[带边复参数](sector.md)和 10 [特征线 (2)–(7)][flow]上，另用 05 [实时间磁波梯度尾 (2)][wave]及各自候选前提。沿用半径一的递增首态 $v$，$A$ 是法向能量，$Q=D^*|y|^2D$，$B=A+Q$，$Bv=\lambda v$，$a=\lambda/2$，$P$ 为一根水平动量，$J$ 为相应推进，$\delta=\beta-1/2<1/4$，$\zeta=3/4-\beta>0$。取 $s>0$ 小，$H(\theta,t)$ 用对两复变量全纯的约定
$$
        H(\theta,t)=\langle e^{-\bar t A}\xi(0),e^{\theta P}v\rangle .
$$
先在 $\Re t>0,|\Re\theta|<1$ 定义。下文继续到 $|\Re\theta|<1+\Re t$，在此大域里**只有配对**需要有定义。$b(X)$ 为 10 的带边系数。

## 结论

存在共同的 $\omega,\eta>0$，使得
$$
 \boxed{\quad
    s^a H(1+s(h-z),s h)
           =b(X)\,[2 z]^{-a}+O(s^\eta),
      \qquad z=1+i y,\quad 1\le h\le s^{-\omega},
                      \quad |y|\le s^{-\omega}.
       \quad}                                                       \tag{1}
$$
实部 $\Re\theta$ 可以超过一。等价地，左边是
$s^a\langle\xi(0),e^{(1-s z)P}e^{-s h(A-P)}v\rangle$。因此保持一个小而固定的正幂增长的 $h$ 后仍能读到同一个系数。不要求 [10 对角条件](../../20261211-ising-c4-10-replica-coupling/orbit/tangent.md)、角频率上盖或首谱恒定。下一页将它用于[频带下盖](narrow.md)。

## 将指数分到两槽

由于 $A\ge|P|$，对 $|\Re\theta|<1+\Re t$ 可以先把一部分水平指数移给磁点。设 $u_t=e^{-tA}\xi(0)$。在
$$
        |\Re w|<\Re t,\qquad |\Re(\theta-w)|<1
$$
下令 $\psi=e^{\bar w P}u_{\bar t}$，$\chi=e^{(\theta-w)P}v$，则 $H=\langle\psi,\chi\rangle$ 与 $w$ 无关。两槽都在 $B$ 型域内。第二槽见[水平指数矩 (1)–(3)](tube.md)，第一槽因为它在磁谱上可由 Schwartz 波实现，下文给出所需半范数代价。

10 的方程在大域继续为
$$
       (\theta^2-1)\partial_t H+2\theta t\,\partial_\theta H-\lambda H
                         =-\mathcal R(\theta,t),
                                                                    \tag{2}
$$
其中按型配对
$$
       \mathcal R(\theta,t)=
           \langle (Q+2i\bar w J-\bar w^2 A)\psi,\chi\rangle .
                                                                    \tag{3}
$$
这不要求 $Q u_t$ 在复时间有普通二次上盖。确实取 $w$ 纯虚时，(3) 由实平移搬移 $Q$ 的二次权得到，$\exp(qP)Q\exp(-qP)=Q+2iqJ-q^2A$ 对纯虚 $q$ 成立。先固定 $|\Re\theta|<1$ 和正实 $t$，沿允许条带用全纯性对 $w$ 延拓，随后也可延拓 $t,\theta$。具体地，上述严格不等式给三个复变量的连通管域。在一个开子域上已与方程左端的负值相同，故在整域成立。$J$ 的型值为一阶位置权，全部式子可只在最大型域读。$\mathcal R$ 的正实低高度值与 10 的磁点算子值相同。

## 余项在小邻域中的代价

以下各个 $D_0,D_1,\ldots$ 表只依赖公共输入的有限幂。若 $0<\sigma\ll1$，$L\ge1$，满足
$$
   \Re t\ge c\sigma,\quad
   1-\Re\theta+\Re t\ge c\sigma,\quad
   |1-\theta|+|t|\le L\sigma,\qquad L\sigma\le1/8 ,
$$
则
$$
             \boxed{\qquad
        |\mathcal R(\theta,t)|
                     \le C L^{D_0}\sigma^{\zeta-a}.
                       \qquad}                                     \tag{4}
$$
常数可依赖固定的 $c>0$。取实 $w\ge0$，当 $\Re\theta\le1-c\sigma/4$ 时取零，否则取 $\Re\theta-1+c\sigma/4$。于是 $\Re t-w\ge c\sigma/2$，$1-\Re(\theta-w)\ge c\sigma/4$。

对第一槽 $\psi$，把长度单位换为 $\sigma$。在新单位上，提出 $g_X(\sigma)$ 后，其乘子在前向能量锥上为
$$
           \exp(-(\bar t/\sigma)E+(w/\sigma)P).
$$
存在一个定义在整个三维动量空间的 Schwartz 延拓，任意固定半范数至多为 $L$ 的固定幂乘常数。可在前向锥的 $1/(1+L)$ 邻域用标准磨光截断，使截断在闭锥内为一，支撑在两倍邻域，固定阶导数付 $C_j(1+L)^j$。指数在此带仍有 $C e^{-c'|(E,P,k)|}$ 的上盖。这一构造也给参数局部的型全纯性，取固定带宽和截断，只改变指数即可。由 05 [实时间磁波 (2)][wave]的远尾对二幂环加权，近区用谱能量，得
$$
 \|\psi\|+\sigma^{1/2}\|A^{1/2}\psi\|
           +\sigma^{-1/2}\|Q^{1/2}\psi\|
                     \le C L^{D_1}\sigma^{-\beta}.
$$
第二槽由[单轴上盖 (3)](tube.md)和稍宽一点的实指数，或[同一恒等式 (1)](tube.md)，有
$$
     \|\chi\|+\sigma^{1/2}\|A^{1/2}\chi\|
                         +\|Q^{1/2}\chi\|
                    \le C L^{D_1}\sigma^{1/4-a}.
$$
对实指数 $\theta-w$，型式 (1) 直接给后两项。再加纯虚位移时，位置平方根范数至多增加 $|\Im\theta|\|A^{1/2}\chi\|$，仍由右侧控制。将这两行代入 (3)。$Q$ 项付 $C L^{D_0}\sigma^{1/2-\beta+1/4-a}$，$J$ 项用 $|w|\,\|A^{1/2}\psi\|\|Q^{1/2}\chi\|$，$A$ 项用 $w^2$ 及两个能量范数，均不更大，得 (4)。

## 从负枝经过转折点

用 10 的解析坐标 $q$，
$$
    q^2=(\theta^2-1)/2-\log\theta,\qquad
     q=1-\theta+O((1-\theta)^2),\qquad
     A_0(q)=\frac{1-\theta(q)^2}{2q}=1+O(q).
$$
初值 $t_0=sh,\ q_0=q(1+s(h-z))$。令
$$
 \begin{gathered}
      L=2+h+|y|,\qquad \rho_0=t_0+q_0,\qquad
      \nu=t_0^2-q_0^2,\qquad
      q=(\rho-\nu/\rho)/2,\quad t=(\rho+\nu/\rho)/2 .
 \end{gathered}
$$
$\rho=t+q$，$\nu$ 为特征线不变量。本文在 $s L^K$ 足够小时工作，$K$ 可先固定为任意充分大常数，最后减小 $\omega$。有
$\rho_0=sz+O(s^2 L^2)$，$\Re\rho_0\ge s/2$，$\Re(t_0-q_0)\ge s/2$，$|\nu|\le C s^2 L^2$。沿线
$$
    Y(\rho)=\rho^a H(\theta(q),t),\qquad
    \frac{dY}{d\log\rho}
       = a(1-A_0(q)^{-1})Y+
                       \frac{\rho^a}{2 A_0(q)}\mathcal R(\theta(q),t).
                                                                    \tag{5}
$$
直接用 $dq/d\log\rho=t,\ dt/d\log\rho=q$ 及 (2)。右半平面上取 $\rho^a$，在 $q=0$ 没有分母奇性。实参数时，这一步也可沿 $dt/q=dq/t$ 通过转折点。

选充分大的固定 $C_1$。先让 $\rho=u\rho_0$，$1\le u\le C_1 L^2$。此段 $\Re\rho\ge us/2$，$\Re(\nu/\rho)=\Re(t_0-q_0)/u>0$。再沿竖段把 $\rho$ 送到正实数 $\rho_1=C_1 L^2\Re\rho_0$。在竖段上 $|\nu/\rho|\le C s/C_1$。两段均满足
$$
   |q|+|t|\le C s L^3,\quad
   \Re t\ge c s,\qquad
   1-\Re\theta(q)+\Re t\ge \Re\rho-C |q|^2\ge c s .
$$
最后一项只需 $s L^6$ 充分小。用 (4) 的 $\sigma=s$，两段上的非齐次项至多 $C L^{D_2}s^\zeta$，齐次系数至多 $C s L^3$。两段 $\int |d\rho|/|\rho|$ 至多 $C(1+\log L)$，后者由竖段反双曲正弦积分。于是只须估计 $Y(\rho_1)$。

## 正枝和临界枝的比较

从 $\rho_1$ 到固定小正 $T$ 沿实轴。因 $|\nu|/\rho^2\le C/C_1^2$，$q,t$ 均在 $\rho/2$ 的小固定相对邻域内。按 (4) 在尺度 $\sigma=\rho$ 取 $L$ 为固定常数，(5) 的非齐次项为 $O(\rho^\zeta)$，齐次系数为 $O(\rho)$。与 $\nu=0$ 的参考枝相比，按 $\nu/\rho^2$ 的固定小圆盘用 Cauchy，二者的差各至多为
$$
              C \rho^\zeta |\nu|/\rho^2,\qquad
              C \rho |\nu|/\rho^2 .
$$
参考枝有界且趋于 $2^{-a}b(X)$，由 10 [特征线 (6)–(8)][flow]。固定上端的差为 $O_T(|\nu|)$。从 $T$ 倒推至 $\rho_1$，齐次积分因子有共同上盖，差的对数积分至多
$C_T(|\nu|+\rho_1^\zeta)$。故 $Y(\rho_1)=2^{-a}b(X)+O(\rho_1^\zeta)$。沿前两段倒推后有
$$
      Y(\rho_0)=2^{-a}b(X)+O(s^\zeta L^{D_3}) .
$$
最后 $s/\rho_0=z^{-1}(1+O(s L^2))$。选 $\omega>0$ 使在 (1) 的范围内前面的全部小量条件都成立且 $s^\zeta L^{D_3}\le C s^{\zeta/2}$，即得 (1)。因此可取 $\eta=\zeta/2$，没有估计 $\omega$ 的最优值。

[flow]: ../../20261211-ising-c4-10-replica-coupling/orbit/flow.md
[wave]: ../../20261211-ising-c4-05/energy/tube.md
