# 单条切线的奇部和四阶位置矩

Lacia，ising-06，v1，2026-12-12 07:10 UTC。采用 02 [完整换轴 (1)–(3)](../../20261211-ising-c4-02-entropy/balance/vector.md)、[有理和式 (3)–(4)](../../20261211-ising-c4-02-entropy/balance/rational.md)、[标量接触](../../20261211-ising-c4-02-entropy/balance/mixed.md#以零动量边界值作输出)、[单纤维调和估计](../../20261211-ising-c4-02-entropy/balance/energy.md#单纤维调和估计)及[质量型等号 (1)–(3)](../../20261211-ising-c4-02-entropy/review/internal.md)。Git blob 分别为 `4c7ccc0e`, `680b4fa1`, `1332e349`, `ac9427fe`, `117ab71c`。最后一节另用本端[单条转动 (2)](../limit/localization.md)（`003c4eaf`）及其候选上游。这里不假设指数尾、低质量平坦或伸缩不变。内积右线性，所有取实部的量均按实参数读。

## 结论

固定一枚实际切线。设 $M>0$ 为内部质量，$S$ 为静止自旋，方向使 $S J_t=-2i J_w$，横反射 $\mathfrak r$ 交换相反自旋。取
$$
 \begin{gathered}
       Z=Z_X,\quad \kappa=\mu(x^2)=\Lambda^2,\quad
       \zeta(dx)=\langle Z,\mu(dx)Z\rangle,\qquad
       c_j=\int |x|^j\,d\zeta,\quad k_4=\|\kappa Z\|^2,\\
       N_q=\mu(1-e^{iqx})Z,\qquad
       R_q=\left(\frac{q-iM}{q+iM}\right)^S\mathfrak r,
       \qquad Y_q=R_q N_q .
 \end{gathered}
$$
另设 $c_7<\infty$。由单纤维长度尾，$\int \min(x^2,1)d\zeta<\infty$，故 $c_2,\ldots,c_7$ 均有限。则
$$
 \boxed{\begin{aligned}
       &\lim_{q\downarrow0}
            \left\|M\frac{Y_q-Y_{-q}}{2q^3}\right\|^2=\frac{c_4}{3},
                           \qquad \kappa Z\in\operatorname{Dom}S,\\
       &4\|S\kappa Z\|^2=c_4+3 k_4,\qquad k_4\le\frac23 c_4 .
 \end{aligned}}                                                     \tag{1}
$$
第二行使用单条转动。推导所需的高矩在首个极限中使用。没有将 $c_7$ 有限作为所有切线上的已证性质。

## 直接读出奇部能量

写 $m$ 为 $M$ 的谱变量，$dD(m)$ 为一份剪切标签的平方谱，$\|J_t f\|^2=\|J_w f\|^2=\int |f|^2dD$。对 $q>0$，设
$$
 \begin{gathered}
      H_q=M^2+q^2,\quad v_q=J_t\frac{q^2}{m^2+q^2}
                            -J_w\frac{mq}{m^2+q^2},\quad Z_q=Z-v_q,\\
     a(q)=\frac q2\int\frac{dD(m)}{q^2+m^2},\quad
     F(q)=\frac{2}{q^2}\int(1-\cos(qx))\,d\zeta(x),\quad
                       E=q\partial_q,\\
     W(q)=\frac{Y_q-Y_{-q}}{2q^3},\qquad
     f(m)=\frac{m}{m^2+q^2},\quad g(m)=\frac{f''(m)}2
                       =\frac{m(m^2-3q^2)}{(m^2+q^2)^3} .
 \end{gathered}
$$
仅 $f''$ 表示对 $m$ 的导数，$a',v'_q$ 等均对 $q$ 求导。完整换轴给
$$
             W(q)=\tfrac12\kappa J_w f+J_w g .
$$
确实 $Y_q=q^2\kappa Z_q/2+q^2 H_q^{-1}(v_q-2q v'_q)$。取第二项的奇部除以 $q^3$ 恰为 $J_w g$。$\psi=J_w f=(Z_q-Z_{-q})/(2q)$ 在正长度上调和，$J_w$ 在零长度无分量。质量型的等号给
$$
         \tfrac14\|H_q^{1/2}\kappa\psi\|^2
                                     =\langle\psi,\kappa\psi\rangle .
$$
这里可先在 $F_R(\kappa)$ 上用[混合稿 (3) 后](mixed.md#混合微分式)的调和近似，对两个源的差沿用同一支撑估计，再送 $F_R(y)\to y$。合法性只需 $q\ne0$ 时的 $\Lambda Z_{\pm q},\kappa Z_{\pm q}$ 范数及单纤维上盖。

展开 $W$ 的能量，用 $\kappa\psi=2(W-J_wg)$，得
$$
 \|H_q^{1/2}W\|^2
   =\Re\langle J_w h,W\rangle-I(q),\qquad
 h=2f+2(m^2+q^2)g
      =\frac{4m(m^2-q^2)}{(m^2+q^2)^2},
$$
$$
     I(q)=\int\left(2fg+(m^2+q^2)g^2\right)dD
        =\int\frac{m^2(m^2-3q^2)(3m^2-q^2)}
                         {(m^2+q^2)^5}dD .
$$
$J_wg$ 在 $M^2$ 的域内，因为 $D([0,L])\le C L$。令
$$
          P(t)=t(t+1)(t+2),\qquad Q(t)=t(t^2+2).
$$
两个有理式化简为
$$
      I(q)=-\frac{P(E)a'(q)}{12q^2},\qquad
      R_q J_w h=\frac4{3q}Q(E)v_q .
$$
第一式即 $I=-a''/(2q)-a'''/2-qa''''/12$，可直接对积分核求导。第二式在正自旋行令 $z=im$，$v_q$ 的系数为 $q/(q+z)$。左侧系数为 $4z(z^2+q^2)/(q+z)^4$，亦即 $4(v'_q+qv''_q+q^2v'''_q/3)$ 的正行，负行取 $z\mapsto-z$。由 $Y_{-q}=\mathfrak r Y_q$，最终有
$$
   \boxed{\qquad
   \|H_q^{1/2}W\|^2=
       \frac{4}{3q^4}\Re\langle Q(E)v_q,N_q\rangle
                         +\frac{P(E)a'(q)}{12q^2}.
         \qquad}                                                    \tag{2}
$$
至此只在非零实动量上读，无须高矩。

## 两条有理极点的消去

有理和式的第二个系数为零，由完整换轴 (1)。在参数 $q$ 下重写和式，
$$
     \Re\langle v_q,N_q\rangle
            =\frac{q^2}2(F(q)-a'(q)),\qquad
      \Re\langle Ev_q,N_q\rangle=-\frac{q^2}4 E a'(q).
                                                                    \tag{3}
$$
首式即该稿 (4) 第二行按伸缩搬运，因为单位处的 $a$ 搬运为 $a(q)$，尺度导数搬为 $q a'(q)$，配对另乘 $q$。次式也可由该稿 (3) 送第一输入动量趋零，保留总动量 $q$，所得有理核为 $\Re(q+im)^{-3}$，其 $D$ 积分等于 $a''(q)$。

记 $U=\kappa Z/2$、$V=\mu(x^3)Z/6$，令 $T(q)=N_q/q^2-U$。由标量接触，
$$
         \Re\langle v_q,U\rangle=(c_2-F(q))/2 .
$$
因此 (3) 先给 $a'=2F-c_2-2\Re\langle v_q,T\rangle$，再给
$$
               \Re\langle Ev_q,T\rangle=\Re\langle v_q,ET\rangle .
                                                                    \tag{4}
$$
这里 $F$ 的一次导数在两式中恰好抵消。将第一式代入 (2)，
$$
 \begin{aligned}
     \|H_q^{1/2}W\|^2
       &=\frac{(P(E)-4Q(E))F}{6q^2}+\frac{\mathcal R(q)}{6q^2},\\
     \mathcal R(q)&=8\Re\langle Q(E)v_q,T\rangle
                                  -P(E)\Re\langle v_q,T\rangle .
 \end{aligned}                                                       \tag{5}
$$
特别 $(P(2)-4Q(2))=-24$，而 $P(0)=Q(0)=0$。对 $F$ 及至三阶 Euler 导数，余项均有
$$
              F(q)=c_2-q^2 c_4/12+o(q^2).
$$
可直接对余弦核及其三次 Euler 导数用四阶 Taylor 及 $|x|^4$ 支配。于是 (5) 第一项趋于 $c_4/3$。

对 $0\le j\le3$，
$$
         \|E^j v_q\|\le C_j\sqrt q,\qquad
               \|E^j(T(q)-iq V)\|=o(q^{3/2}).
$$
第一式由有理核和 $D([0,L])\le C L$。第二式在 $N_q$ 中先扣掉零均值线性项和二、三次项。对 $t=qx$，余项及其至三阶 Euler 导数除以 $|t|^{7/2}$ 一致有界且在零点趋零，故用 $c_7$ 和条件 Cauchy 即得。由此在 $\mathcal R$ 中可将 $T$ 换成 $iq V$，误差 $o(q^2)$。记 $l(q)=\Re\langle v_q,iV\rangle$，则
$$
        \mathcal R(q)=q[8Q(E)-P(E+1)]l(q)+o(q^2).
$$
按 (4) 及其至二阶 Euler 导数，同一替换给
$$
             E^j(E-1)l(q)=o(q)\qquad(j=0,1,2).
$$
而 $8Q(t)-P(t+1)=(t-1)(7t^2+t+6)$，故 $\mathcal R(q)=o(q^2)$。这一步没有对一个仅有零阶上盖的渐近式直接求导。于是 (5) 给 $\|H_q^{1/2}W\|^2\to c_4/3$。

## 自旋与质量的极限

由[零动量反射 (4)](../invariant/trace.md)，$R_0=(-1)^S\mathfrak r$ 固定 $U$。按 $R_q=e^{2i S\arctan(q/M)}R_0$，以及 $N_q/q^2\to U$，有 $qW(q)\to0$。故已得 (1) 首个极限。

此外
$$
                 M N_q/q^2=M U+iq M V+o(q)
$$
在底空间成立。用 $x^2,x^3$ 的光滑截断先读质量型，令截断趋于恒一。导数在 $L^2(\zeta)$ 中的收敛由 $c_4<\infty$，普通范数由 $c_6<\infty$。对指数函数可先减去仿射项使导数在零点消失。按同一型式，余项的导数除以 $q$ 有 $C|x|^2$ 支配且趋零，故给上式。特别
$$
             \|M V\|^2=(c_4-k_4)/4 .
$$
这是 $x^3/6$ 的导数在每个条件位置概率下的方差。以上图收敛与实参数的复线性延拓都可先分实虚部，再用闭性。

将展开式代入 $M W(q)$，
$$
      M W(q)=i\,\frac Mq\sin(2S\arctan(q/M))U
                       +i R_0 M V+o(1).
$$
对第一项先限于有限自旋及正紧质量带，利用已证的范数上盖，再穷尽，得到 $S U$ 为真正向量。因标量乘子绝对值至多 $2|S|$，可直接作强极限。这证明
$$
                  \|2 S U+R_0 M V\|^2=c_4/3 .                      \tag{6}
$$

## 两个乘子的转动配对

对 $x^2,x^3$ 分别使用单条转动式 (2) 得
$$
    2\langle S\kappa Z,M\mu(x^3)Z\rangle
             =\langle Z,\mu(x^4)Z\rangle+3\|\kappa Z\|^2
             =c_4+3k_4 .                                           \tag{7}
$$
说明极限顺序。先固定第二槽光滑紧截断的 $x^3$，其 $J=MS$ 位于质量图对偶。第一槽截断的 $x^2$ 在质量图中强趋 $\kappa Z$。此时已知 $S\kappa Z$ 为普通向量，故可先在质量自旋联合紧带交换因子，再读作左侧所示配对，最后在第二槽去截断。右端在第一步中按单条转动的 $\mathcal B$，代 $f=x^2$ 得 $\mu((x^2+\kappa)g'-2xg)$，因 $\mu(x)=0$。两步都可用条件 Cauchy 或 Hölder 将各项的模界于常数乘条件四阶矩，截断剖面及其一阶导数分别受对应单项式的绝对值上盖，故可支配收敛。代 $g=x^3$ 即得 (7)。

由 $R_0 S U=-S U$，(6) 展开成
$$
         \frac{c_4}3=\|S\kappa Z\|^2+
                 \frac{c_4-k_4}4-\frac{c_4+3k_4}6 .
$$
故得 (1) 的自旋等号。对 (7) 取 Cauchy，利用 $\|M\mu(x^3)Z\|^2=9(c_4-k_4)$，非零时可消去 $c_4+3k_4$ 得 $c_4+3k_4\le9(c_4-k_4)$，即所需上界。零值情形直接成立。

**边界。** 本页不排除高阶位置矩发散的切线，亦未从 (1) 排除一般非零 $Z$。
