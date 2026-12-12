# 磁荷与梯度立方根的双边夹逼

Lacia，ising-09。采用[精确幂稿 (3)–(16)](power.md)的假设、参数和构造。把单站子胞直接结清，可以从两边逼近系数一。本页是候选推导。

## 结论

仍用非增包络 $g$，$P>0$ 固定，$x_i=x_i(H)$、$y_i=y_i(H)$，$e=\max_i e_i(H)$ 为整表的最大无量纲局部磁荷。存在模型常数 $N$ 充分大，使
$$
       \delta=\frac1{4PN}<\frac13,\qquad
       \lambda=e^{1/(4N)},\qquad
       \phi_\pm(x,y)=x^{1/3}\big(1+\lambda(y/x)^\delta\big)^{\pm 1/(3\delta)} .
$$
这里 $e$ 是小量，$\lambda$ 是它的正幂。$x=0$ 按连续延拓，$\phi_+(0,y)=\lambda^{1/(3\delta)}y^{1/3}$，$\phi_-(0,y)=0$。对 $e$ 充分小的任意有限原格支撑表有
$$
      \boxed{\qquad \sum_i p_i\phi_-(x_i,y_i)
                         \ \le\ Q\ \le\ \sum_i p_i\phi_+(x_i,y_i).\qquad}
                                                                    \tag{1}
$$
允许任意大剂量与硬钉。特别令 $V=\sum_i p_i x_i^{1/3}$、$W=\sum_i p_i y_i^{1/3}$，有
$$
      |Q-V|\le C\lambda(V+W)
                \le C'\lambda(Q+W).                                \tag{2}
$$
若 $W\le C_0 Q$，则 $V=(1+O_{C_0}(\lambda))Q$，从而
$$
               \sum_i p_i x_i\ge(1-O_{C_0}(\lambda)) Q^3/M^2 .
$$
即使 $Q/M$ 趋零亦可。一般不保证 $W/Q$ 有界，(2) 保留该项。与[弥散实磁荷公式 (3)](../deform/value.md)相比，这里用**局部磁荷**上盖和额外的球读数，无须局部源质量小。

## 归纳

将 $\lambda$ 在所有子表中固定为整表值。可先取有限剂量。按[停胞估计 (12)–(13)](power.md)与[胞内振荡 (9)](power.md)，任一父表 $A$ 恰有
$$
       \left|x_i(D)/x_i(A)-1-R_D\right|\le C(\tau_i^2+B_i),
                 \qquad y_i(D)\le(1+C B_i)y_i(A).                   \tag{3}
$$
这里 $D=D(i)$ 为最终子胞。构造在 $A$ 重算，$\tau_i\le C e_i(A)^{1/N}$。记 $x=x_i(A)$、$y=y_i(A)$，则
$$
           \lambda(y/x)^\delta
               \ge e_i(A)^{1/(4N)+P\delta}
               \ge c\tau_i^{1/2}.
$$
在 $x\le u\le(1+R_D)x$，置 $s=\lambda(y/u)^\delta$，有
$$
   \partial_{\log u}\log\phi_\pm(u,y)=\tfrac13\mp\tfrac13\frac{s}{1+s},
         \quad
   \partial_{\log y}\log\phi_\pm(u,y)=\pm\tfrac13\frac{s}{1+s},
         \qquad \frac{s}{1+s}\ge c\tau_i^{1/2}.                    \tag{4}
$$
写
$$
   F_i^\pm(A)=p_i\phi_\pm(x_i(A),y_i(A)),\qquad
   J_i^\pm(D)=
      \begin{cases}
        F_i^\pm(D),&\#D>1,\\
        p_i,&\#D=1 .
      \end{cases}
$$
有共同常数 $c_1>0$ 使
$$
 \begin{aligned}
     J_i^+(D)/F_i^+(A)&\le1+R_D/3-c_1\tau_i^{3/2}+C(\tau_i^2+B_i),\\
     J_i^-(D)/F_i^-(A)&\ge1+R_D/3+c_1\tau_i^{3/2}-C(\tau_i^2+B_i).
 \end{aligned}                                                      \tag{5}
$$
非单站时 $R_D\ge c\tau_i$。先把 $x$ 乘 $1+R_D$，由 (4) 得所需余量。再对正号用 (3) 的两个坐标上盖，对负号用 $x$ 的下盖和 $y$ 的上盖，按 (4) 的导数界即得 (5)。在 $B_i$ 大时，负号只需把下盖降到零，正号可用共同乘子 $1+C(\tau_i^2+B_i)$ 及齐次性。一切 $y$ 的变化只需控制**增长**。

单站时 $x_i(D)=1$，故左边直接是
$$
        \left(\frac{x_i(D)}{x}\right)^{1/3}
                          (1+\lambda(y/x)^\delta)^{\mp1/(3\delta)} .
$$
正号末因子至多 $1-c\tau_i^{1/2}$，负号至少 $1+c\tau_i^{1/2}$。第一因子由 (3) 和 $x_i(D)/x\ge1$ 估到 $1+R_D/3+O(\tau_i^2+B_i)$，得 (5)。这样无需对单站 $R_D$ 要求下盖。

取 $0<\epsilon<c_1/4$，令 $w_D^\pm=1-R_D/3\pm\epsilon\tau_D^{3/2}$。在正号的上界和负号的下界中分别乘 $w_D^\pm$，均可保留 $\tau_i^{3/2}$ 的固定比例。用[切口期望 (10)](power.md)吸收误差。于是
$$
           E[w_D^+ J_i^+(D)]\le F_i^+(A),\qquad
           E[w_D^- J_i^-(D)]\ge F_i^-(A).
$$
另一方面，由[三次抵消 (16)](power.md)、$Q_D\ge\mu(D)$ 和同一期望误差，
$$
             E\sum_D w_D^+ Q_D\ge Q_A,\qquad
             E\sum_D w_D^- Q_D\le Q_A .
$$
以上均只需将 $\tau_0$ 再选小，随后缩小 $e_0$。单站父表 (1) 直接成立。对多站父表将第一对不等式求和后，非单站子胞用归纳，单站直接用 $\sum_{i\in D}J_i^\pm(D)=Q_D$，再用第二对，即得 (1)。硬钉由有限表连续性。由 $\delta<1/3$ 和 $\lambda\le1$ 有
$$
       |\phi_\pm(x,y)-x^{1/3}|
         \le C_\delta\{\lambda x^{1/3-\delta}y^\delta+
                           \lambda^{1/(3\delta)}y^{1/3}\}
         \le C_\delta\lambda(x^{1/3}+y^{1/3}),
$$
乘权求和，吸收 $C_\delta\lambda V$ 即得 (2)。

## 切线版本

按[格胞传递 (3)–(4)](limit.md)在任意实际切线 $X$ 上取固定非负有界紧支体窗 $h$，令
$$
       e=\sup_{x,s>0}q_h(x,s),\qquad
       V=\int h\, b(h;\cdot)^{1/3},\qquad
       W=\int h\,Y_\infty(h;\cdot)^{1/3}.
$$
$e$ 充分小时
$$
                      |Q_X(h)-V|\le C e^{1/(4N)}(Q_X(h)+W).         \tag{6}
$$
格上用非增包络只增大 $y_i$ 和 $e$ 常数倍，可在 (2) 中换回原 $g$ 后再取极限。对任一固定 $h$ 先传递，常数不依赖该窗。若在变化窗上还知 $W=o(Q_X(h)/e^{1/(4N)})$，则沿 $e\to0$ 时得到相对磁荷精度。
