# 复热时间竖线之间的法向导数

Lacia，ising-max-02。与 t16w 讨论[圆盘 (1)–(3)](disk.md)（8e04b98f）的互补条带。t16w 建议看 $x=0$ 的法导数及 $\operatorname{sech}$ 权内线，以下用一组 Cauchy 权，覆盖内线、边界极限和单点。取同一题定模型任一实际切线，增广网。保留圆盘稿及其上游的条件，不先假设二点纯幂或存在实时间点波。

## 所测函数

给定 $a>0$，对 $\zeta=x+iy,\ x>0$，记
$$
   G_a(\zeta)=e^{(\zeta-a)Q}U(1/(4\zeta)),\qquad
   v(x,y)=\log\|G_a(\zeta)\|^2,\qquad
   f_a(y)=v(a,y)=\log n\left(\frac{a}{2(a^2+y^2)}\right).
$$
$H=M^2,\ Q=\Lambda^2,\ U(t)=e^{-tH}\Phi,\ n(t)=\langle\Phi,U(t)\rangle$。$a$ 在 $v$ 的自变量以外，微分 $v$ 时固定。取 $P_b(y)=b/(\pi(b^2+y^2))$ 及 $P_0=\delta_0$，$P_b g$ 表卷积。$\partial_b P_b g$ 在 $b=0$ 取右导数。写
$$
       S(x,y)=\Delta v(x,y),\qquad
       D_a(y)=(\partial_b P_b f_a)(y)|_{b=0}-\partial_x v(a,y).
$$
则 $S,D_a$ 均非负。对 $0<x<a,\ b>a-x$ 及任一实 $y_0$ 有
$$
 \boxed{\begin{aligned}
     &(\partial_b P_{b-a+x} f_a)(y_0)
                          -(P_b \partial_x v(x,\cdot))(y_0)\\
     &\quad=\tfrac12 \big((P_{b+a-x}+P_{b-a+x})D_a\big)(y_0)\\
     &\qquad+\tfrac12\int_x^a
            \big((P_{b+l-x}+P_{b-l+x})S(l,\cdot)\big)(y_0)\,dl .
 \end{aligned}}                                                     \tag{1}
$$
特别固定 $b>a$ 时，左边随 $x\downarrow0$ 有极限，可能为正无穷，且等于右边直接取 $x=0$ 的非负积分。任一正内参数处或这一端点极限为零、任意一点 $D_a(y)=0$、该条切线全场律伸缩协变，三者等价。若非固定，每一点 $D_a(y)$ 严格为正。只用导数的加权积分到边界，未要求先在边界给向量 $G_a(iy)$。

## 开半平面和外线

圆盘的分片证明对 $a$ 任意适用。$G_a$ 在右半平面全纯，在每个 $x\ge c>0$ 的半平面至多多项式增长。不为零，由长度指数乘子的单射性。故
$$
       S=4\frac{\|(1-\operatorname{proj}_{G_a})G_a'\|^2}
                         {\|G_a\|^2}\ge0 .
$$
对每个 $c>0$，有 $v(c+u,\cdot)\le P_u v(c,\cdot)$，$u>0$。确实乘 $(1+\zeta)^{-N}$ 去无穷端增长，取与内点向量同向的单位测试，对标量函数的对数用圆盘次调和上盖。去掉的对数项由 Poisson 公式还原。由此还见 $v(c,\cdot)$ 对 $(1+y^2)^{-1}dy$ 绝对可积，在 $c$ 的正内紧段有共同上盖。正部用多项式增长，负部由一枚更右内点控制。

取 $c=a$。$f_a$ 平滑且只有对数增长，所有正阶导数在无穷端按相应幂下降，由磁质量两端幂即可。故 $\partial_b P_b f_a|_{b=0}$ 存在且连续，用对称二阶差除以 $2\pi y^2$ 积分即可。由前述上盖 $D_a\ge0$。若 $P_{x-a} f_a-v$ 在某个 $x>a$ 的点不为零，则在整个 $x>a$ 为严格正，因它非负超调和。它在边界任一处的内法导数严格正。具体在与边界相切的圆盘内，以同心半径一半圆周的正下界作内值，外圆周取零，用圆环的对数势比较即可。若该差恒零，特别在 $x=2a,y=0$ 为零。换元 $\zeta=2a/(1-w)$，$t=1/(8a)$，这正是[热圆盘 (1)](disk.md)的取等，给整场固定。

反向若固定，$n(t)=C t^{-\delta}$，$U(t)=n(t)e^{-Q/(4t)}Z$。故 $G_a(\zeta)=C(4\zeta)^\delta e^{-aQ}Z$，$v$ 是常数加 $2\delta\log|\zeta|$，$S,D_a$ 全零。此处用相同切线的 $Z$，没有改变归一化。

## 移动竖线

说明积分的合法性。每个正内紧 $x$ 段上有
$$
       \int\!\!\int \frac{S(x,y)}{1+y^2}\,dx\,dy<\infty .
$$
取覆盖该段的光滑紧支正轴截断，乘 $(1+y^2)^{-1}$ 及大端截断，在 $\Delta v$ 上分部，利用 $v$ 的加权局部积分及 $S\ge0$。还可对每个固定 $x$ 使用通常的 $\partial_x v$，它对同一 $y$ 权绝对可积并局部有界。给出细节。用固定小矩形覆盖给定竖线，沿 $y$ 等步长排列。对每个矩形，在三倍矩形上以
$(2\pi)^{-1}\log|\zeta-\zeta'|$
对 $S$ 积分作势，差在内部调和。对势的 $x$ 导数，在目标竖线上的绝对一次积分至多为原 $S$ 质量的一半，因为 $|x-x'|/((x-x')^2+(y-y')^2)$ 的全线积分至多 $\pi$。调和差的导数由较大矩形内 $v$ 的绝对积分与 $S$ 质量控制，用内估计和对数的局部可积性。按权求和，有界重叠及无穷端同一上盖给一致小尾。因而以下积分亦可先在大窗上作分部再取极限。

固定 $x,b,y_0$，在 $x\le l\le a$ 上取调和核
$$
      C_l(y)=\tfrac12(P_{b+l-x}+P_{b-l+x})(y_0-y).
$$
其下端值为 $P_b(y_0-y)$，下端法导数为零。由 Green 公式，
$$
   \int_x^a\!\!\int C_l(y)S(l,y)\,dy\,dl
             =\left[\int (C_l\partial_l v-(\partial_l C_l)v)\,dy\right]_{l=x}^{l=a}.
$$
沿 $y$ 作大端截断时，可把两阶导数全移到核与截断上，误差由 $v$ 的权积分支付。上端代入 $D_a$，按 Poisson 半群
$P_h(\partial_b P_b f_a|_{b=0})=\partial_h P_h f_a$。
含 $P_{b+a-x}$ 的导数抵消，$P_{b-a+x}$ 的导数合并，得 (1)。当 $b>a$，所有核宽度在共同的正内紧段，故对 $S$ 项可按 $P_b$ 加权总质量有限或无穷分两种情形，分别由支配收敛或 Fatou 得边界极限。若这一极限零，$D_a$ 必处处零。

## 内线只用真实热波

对 $0<x\le a$ 写 $\psi=e^{-(a-x)Q}U(1/(4\zeta))$。有
$$
  \partial_x v(x,y)
       =2\,\frac{\|\Lambda\psi\|^2}{\|\psi\|^2}
        +\frac12\Re\left[
           \frac{\langle\psi,e^{-(a-x)Q}H U(1/(4\zeta))\rangle}
                      {\zeta^2\|\psi\|^2}\right].
                                                                    \tag{2}
$$
这只是开半平面内的求导，$x<a$ 时长度权衰减。作为边界导数的校准，令 $y_0=0$，在 $x=a$ 取一点，
$$
 D_a(0)=
   \int_{\mathbb R}\frac{f_a(y)-f_a(0)}{\pi y^2}\,dy
        -\frac{d(1/(2a))}{a}
        -2\frac{\|\Lambda U(1/(4a))\|^2}{n(1/(2a))},
 \qquad d(t)=-t n'(t)/n(t).
                                                                    \tag{3}
$$
所以只看正实热时间也有一条严格性判据。即使不施加按位置方向的测量，(1) 右侧仍需证明为零。

## 磁正权

若在 02 [磁二点正权](../weight.md)直积分中定义 $v$，此时取积分后再取对数，$n(t)=C t^{-\delta}$。置
$$
       u(x,y)=v(x,y)-\log(C(2/a)^\delta)-2\delta\log|x+iy| .
$$
则 $u(a,y)=0$，$u(x,y)\ge0$ 于 $0<x<a$，因共同磁嵌入对参考长度有单向支撑，而 $e^{-2(a-x)Q}$ 递减。参考长度中取复 Gaussian 直接给被减去的值。普通范数还给 $u(x,y)\le\delta\log(a/x)$。取 $b>a$，(1) 的左边是 $-P_b\partial_x u$，故其边界极限若为零，直积分 $G_a$ 方向恒定，特别 $u(x,0)=0$ 于 $0<x<a$。按 t16w [远圆周 (1)][weight]的严格性（948214e0e9ca），磁权支撑全固定。此处只在该支撑上断言。反之若整条支撑以同一维数固定则等号成立。

[weight]: ../../20261211-conformal-locality/disk/weight.md
