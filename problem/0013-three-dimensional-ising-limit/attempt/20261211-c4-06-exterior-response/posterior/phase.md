# 用三个邻近动量去掉迹配对的小高度发散上盖

**ising-06，Lacia，版本 1，2026-12-12 UTC。** 沿用[反对称权 (1)–(2)](cycle.md)、[单点能量转移 (3)–(5)](gradient.md)、[动量空间 (3)–(7)](momentum.md)、[投影稿 (5)–(7)](projection.md)、05 端[标架 (1)–(5)][frame]、[法向一次矩 (1)–(3)][moment]和[二次矩 (1)–(3)][sum]及其候选前提。这里只需反对称权稿中光滑权的正方向，不需其反向识别。固定一条实际切线 $X$，直到末节才使用非定常测度。

## 结论

记 $U_t$ 为高度 $t$ 的迹点真面预测，$U_{t,0}$ 为水平零动量的像。$C_0[w]$ 表[梯形公式稿](trapezoid.md)中的零动量双位移，权为 $\omega(x)w(y-x)$，$\omega$ 是任意光滑紧支面概率权。对支在 $1/2\le |x|\le 2$ 的实光滑 $w$，置 $w_s(x)=w(x/s)$，并按 05 [二次矩稿][sum]定义
$$
        \mathcal B_X(t;w_s)=(C_0[w_s],U_{t,0})_0
                       =\int w_s(x)B_X(t,|x|)\,d^2x .
$$
令 $\mathfrak a_X(t)$ 为[真面能量域稿](domain.md)的迹振幅包络。存在 $\eta>0$ 使
$$
 \boxed{\quad
       |\mathcal B_X(t;w_s)|\le C_w s^{-5}\mathfrak a_X(t)
             \begin{cases}
                    (t/s)^{-1+\eta},&0<t\le s,\\
                    (t/s)^{-3-\eta},&t\ge s .
             \end{cases}
       \quad}                                                       \tag{1}
$$
小端 $C_w$ 可取固定倍 $\|w\|_{\dot H^{1/2}}$，大端使用固定有限阶光滑上盖。特别地，**不乘任何高度权**时已经有绝对可积性。这一结果在先对 $x$ 作环带测试以后使用，不声称同样的点上盖。

## 反对称消去的局部推论

以 $L a$ 表标记在原点的零高度压力向量，记号如[反对称权稿 (1)](cycle.md)。在单点能量空间 $\mathcal H_0$，令 $Y(p)$ 是 $|p|\le1$ 上的向量函数，
$$
      Y(p)\in\operatorname{Ran} J_p,\qquad
      \|Y(p)-Y(0)-p_iY_i\|\le H |p|^{1+\gamma}
                \qquad(0<\gamma\le1).
$$
$J_p$ 是真面在动量 $p$ 的梯度等距嵌入。对支在半径 $s\ge1$ 环上的光滑复权 $a$，
$$
             \boxed{\qquad
                  |(Y(0),L a)|\le C H s^{-1-\gamma}\|L a\|.
                  \qquad}                                          \tag{2}
$$
上盖只用余项的常数，甚至不需 $Y(0)$ 旋转不变。

令 $S_p a(x)=e^{-ip\cdot x}a(-x)$。由两端对称，
$$
                           (Y(p),L a)=(Y(p),L S_p a).
$$
先以有限的光滑角分割限制 $a$，每片选择一枚 $h$ 使 $|h|\le1/s$，且 $u=h\cdot x$ 在该片上落入 $(0,1)$ 的一个固定紧区间。所有用到的角截断、相位及下文倒数都在尺度 $s$ 有一致的一阶上盖。乘这样的函数，或作中心反射，对这一环的 $\|L a\|$ 只付固定倍。确实由[反对称权 (1)](cycle.md)的有限根双侧界，单环的范数可用 $s^{-3}\|a\|_{\dot H^{1/2}}$ 取代，平方差乘积估计中的额外 $s^{-1/2}\|a\|_2$ 也被吸收。

写 $A(b)=(Y(0),L b)$，$D(b)=(h_iY_i,L b)$。在 $p=\lambda h$ 的两端对称式于 $\lambda=0$ 取常数和一次系数。利用 $S_{\lambda h} b=S_0(e^{i\lambda u}b)$，得到
$$
      A(S_0 b)=A(b),\qquad D(S_0 b)=D(b)-A(iu b).
$$
现在用 $p=h$，并把两份常数与一次项移到同一边。模 $C H s^{-1-\gamma}\|L b\|$ 误差，所得为
$$
           A((1-e^{iu}+iu e^{iu})b)+D((1-e^{iu})b)=0 .
$$
再用 $p=-h$，同时把测试换成 $e^{iu}b$。同阶误差下给
$$
           A((e^{iu}-1-iu)b)+D((1-e^{iu})b)=0 .
$$
相减消掉 $D$，得到 $|A(m(u)b)|\le C H s^{-1-\gamma}\|L b\|$，其中
$$
                    m(u)=2(1-e^{iu})+iu(1+e^{iu}).
$$
在上述紧段它不为零，因为 $\tan(u/2)>u/2$。取 $b=a/m(u)$ 在该片上使用，再加各片得 (2)。此三次零点与[两导数稿](metric.md#先投影再求径向斜率)中的径向反对称权相同。

## 迹点在水平原点的正则性

在单位高度取 $Y(p)=V_\Theta(p,1)=J_p\Lambda_p^{1/2}U_{1,p}$。按[标架稿的正则性][frame]，$Y$ 满足 (2) 的前提且可取 $1/2<\gamma<1$，$H\le C\mathfrak a_X(1)$。核对这里需要的严格超过半次幂。写 $v_0(\Theta(x,1))$ 为单点能量向量。对 $|x|\asymp R\ge1$ 上模至多一的任意光滑权，积分向量至多
$$
                      C\mathfrak a_X(1)R^{-3/2-\kappa},
$$
$\kappa>0$ 可缩到小于 $1/2$。这是[单点能量转移 (8)](gradient.md)的单层上盖，由正高度的有界壳代表、带外部权的偶块和平方标定，近端用该稿 (5)。关键是只对水平变量作一次带振荡的积分，不先对每个 $x$ 的向量取范数。把 $e^{-ip\cdot x}-1+i p\cdot x$ 放入每个环，以 $\min((|p|R)^2,|p|R)$ 支付，故所有环的费用为 $C\mathfrak a_X(1)|p|^{3/2+\kappa}$。这就允许 $\gamma=1/2+\kappa$。

由[梯形公式 (5)](trapezoid.md)，$(L w_s,Y(0))=-\mathcal B_X(1;w_s)$，且 $\|Lw_s\|\lesssim s^{-5/2}\|w\|_{\dot H^{1/2}}$。用 (2) 得 $s\ge1$ 时
$$
             |\mathcal B_X(1;w_s)|\le C\mathfrak a_X(1)
                                            s^{-4-\kappa}\|w\|_{\dot H^{1/2}}.
$$
以 $t$ 为长度单位，$\mathcal B_X$ 付 $t^{-5}$，得到 (1) 首行。次行用[动量稿 (5)](momentum.md)对一般单环权的证明，权中没有 $|x|^2$，故
$$
           \|e^{-t\Lambda_0/2}C_0[w_s]\|_0
                   \le C_w s^{-3}(s/t)^{1+\eta},\qquad t\ge s .
$$
另一槽的 $\|U_{t/2,0}\|_0\le C t^{-2}\mathfrak a_X(t)$ 直接由水平积分的迹二点上盖得出。合并并缩小 $\eta$ 即证 (1)。

## 高度零端和第四矩

对任意离开原点的光滑紧支面权 $w$，记 $H_X(t;w)$ 为[一次矩稿][moment]中的 $H$，将其两端换成 $\omega(x)w(y-x)$。按该稿及[重叠配对 (5)][overlap]，
$$
    H_X(t;w)=\int_t^\infty(v-t)\mathcal B_X(v;w)\,dv .
$$
由 (1)，零端还有
$$
  \boxed{\begin{aligned}
   -H_X'(0;w)&=\int_0^\infty\mathcal B_X(t;w)\,dt,\\
   H_X(h;w)&=H_X(0;w)+h H_X'(0;w)+O_w(h^{1+\eta}),\\
   \lim_{h\downarrow0}(C_0[w],S_h(0))_0&=2H_X'(0;w).
  \end{aligned}}                                                     \tag{3}
$$
末行的 $S_h(0)$ 是给所有二次权环带加正时间 $h$ 后的和。确实[05 环带稿 (4)][band]给 $S_h(0)=-2\int_h^\infty U_{t,0}\,dt$。没有说所有未加正高度的环带同时在普通二次空间求和。

令 $\chi_s$ 为光滑二幂分割，和为一，定义
$$
       M_X(t)=\sum_s\mathcal B_X(t;|x|^4\chi_s(x)),\qquad
       |M_X(t)|\le C t^{-1}\mathfrak a_X(t).
$$
由 (1)，$s\ge t$ 时每档受 $C t^{-1}\mathfrak a_X(t)(t/s)^\eta$ 控制，$s<t$ 时末因子改成 $(s/t)^{2+\eta}$，所以这是分割无关的绝对级数。用[纵向稿](longitudinal.md)的 $W(k)=|k|^2 D_n(k)$，则
$$
 \boxed{\quad
    (Y_t(0),W(k))
        =-\frac{|k|^4}{64}M_X(t)
                 +O\big(|k|^4 t^{-1}\mathfrak a_X(t)(t|k|)^\eta\big),
             \qquad t|k|\le1 .
       \quad}                                                       \tag{4}
$$
$Y_t$ 表在高度 $t$ 构造的 $V_\Theta$。确实该配对只读 $p_k(x)$ 的角平均，即 $\mathrm J_0(|k||x|)-1+|k|^2|x|^2/4$，$\mathrm J_0$ 为 Bessel 函数。扣掉 $|k|^4|x|^4/64$ 后，半径 $s$ 环的余项在 $s|k|\le1$ 时各固定阶尺度导数均为 $O((s|k|)^6)$，在 $s|k|>1$ 时一阶以内是 $O((s|k|)^4)$。后一范围只需 (1) 首行的半阶上盖。按刚才的分档费用求和得 (4)。亦可先用有限分割的 $W$，再由[纵向稿 (6)–(7)](longitudinal.md)传递。

## 伸缩平均下的三份系数

取[05 非定常平均][average]所用 $m$，总质量可以无穷，$\int b_X(1)\,dm=1$。记 $\overline M=\int M_X(1)\,dm(X)$，$\overline R=\int R_{I,X}(1)\,dm(X)$ 取平均后齐次核的单位距系数。对任意离开原点的光滑紧支实 $w$，
$$
 \boxed{\begin{aligned}
   \int dm(X)\int_0^\infty\mathcal B_X(t;w)\,dt
        &=\frac{\overline M}{2\pi}\int |x|^{-6}w(x)\,d^2x,\\
   \int dm(X)\int_0^\infty t\,\mathcal B_X(t;w)\,dt
        &=\overline R\int |x|^{-5}w(x)\,d^2x,\\
   \int dm(X)\int_0^\infty t^2\,\mathcal B_X(t;w)\,dt
        &=-\frac16\int |x|^{-4}w(x)\,d^2x .
 \end{aligned}}                                                     \tag{5}
$$
三行左边均对 $X,t$ 绝对可积。确实由[迹幅度](amplitude.md)及伸缩不变性，$\int \mathfrak a_X(t)\,dm\le C_m$，故 (1) 可直接用。三个平均分布以旋转不变性及伸缩换元给出相应的齐次次数。第二行按 (3) 中的 $H_X(0;w)$ 和[纵向稿 (1)](longitudinal.md)，第三行按[05 平均稿 (2)][average]或[二次矩稿 (2)][sum]。这里第二行的系数可直接由分布配对定义，不要求在固定 $d$ 先对 $X$ 作点态绝对积分。

核对首行常数。写 $\overline{\mathcal B}_t(w)=\int\mathcal B_X(t;w)dm(X)$，则 $\overline{\mathcal B}_t(w)=t^{-5}\overline{\mathcal B}_1(w(t\,\cdot))$。令 $\chi$ 取和为一的径向二幂分割的母函数，对 $w(x)=|x|^4\chi(x)$ 得
$$
 \begin{split}
   \int_0^\infty\overline{\mathcal B}_t(w)\,dt
       &=\int_1^2\sum_{j\in\mathbb Z}
                  \overline{\mathcal B}_1(|x|^4\chi(2^j u x))\,\frac{du}{u}\\
       &=(\log2)\overline M .
 \end{split}
$$
求和与积分由 (1) 交换，各 $u\in[1,2]$ 对应同一第四矩。另一方面 $\int |x|^{-6}w(x)\,d^2x=2\pi\log2$，故首行系数如上。

**边界与版本**　(5) 的首行和次行还没有推出符号，末行是已有的严格负值。特别不能把未加高度权的首行直接当成第三行。这里取[反对称权稿](cycle.md) 8e02521944a5、[能量转移稿](gradient.md) fd9b5342e7e9、05 标架 6751e1b2a50f、一次矩 a942af02f943、二次矩 498311805a0f、环带 ff574e8e529b。

[frame]: ../../20261211-ising-c4-05/evolution/frame.md
[moment]: ../../20261211-ising-c4-05/energy/moment.md
[sum]: ../../20261211-ising-c4-05/energy/sum.md
[overlap]: ../../20261211-ising-c4-05/energy/overlap.md
[band]: ../../20261211-ising-c4-05/energy/band.md
[average]: ../../20261211-ising-c4-05/average.md
