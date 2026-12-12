# 物理散射的高角动量尾

仍取[同列实际零场的角通道](length.md)及[联合减法 (1)–(2)](joint.md)。$S=4m^2$，$s=S+h$，令
$$
       q_0=q(S,h)=\frac{\sqrt{s}-\sqrt S}{\sqrt s+\sqrt S},
            \qquad \alpha_0=-\log q_0 .
$$
存在 $h_0>0$，使全部 $0<h<h_0$ 及全部正偶数 $n$ 同时满足
$$
 \begin{aligned}
        &\operatorname{Re}M_n(s)>0,\qquad I_n(s)>0,\\
        &\boxed{\quad M_n(s)=
                 \frac{64\pi m\,q_0^n}{n\log^2 n}(1+o(1)),\qquad
              I_n(s)=\frac{|M_n(s)|^2}{16\sqrt{s}} .\quad}
 \end{aligned}
 \tag{1}
$$
渐近沿正偶数 $n\to\infty$，误差相对于首项对全部这些 $h$ 一致。在 $n=0$ 反而 $\operatorname{Re} M_0(s)<0$。角 Fourier 归一见[真实角核 (1)](angular.md)。这一结论给出了实际近阈值散射全部非零偶角动量的方向和无穷多非平凡模式，且无须高能的纯弹性或全双割面假定。

在 $w=e^{i\varphi}$ 平面，完整角核和吸收角核的 Laurent 级数外半径分别恰为 $q_0^{-1}$ 与 $q_0^{-2}$，内半径为各自倒数。最近正向实转移分别为
$$
                       S,\qquad T(s)=4S+\frac{4S^2}{h}.
 \tag{2}
$$
后者的局部跃度另行计算。

## 截取第一条交叉切口

在[联合减法 (1)](joint.md)中，以 $s+i0$ 取真实上缘并固定它。以 $w$ 作变量，
$$
                 t=\tfrac h4(w+w^{-1}-2),\qquad
                 u=-\tfrac h4(w+w^{-1}+2).
$$
$H(s,t)+P(s+i0,t)$ 在 $|t|\le S+r/2$ 一致有界全纯。取 $0<b<r/4$。缩小 $h_0$ 后，$1\le|w|\le4(S+b)/h$ 时 $|t|\le S+r/2$，由 Laurent 系数界，余项的第 $n$ 个正频系数至多 $C(h/(4(S+b)))^n$。对另外两项直接在单位圆上取 Fourier 系数，用[交叉积分 (2)](length.md)的 Poisson 核。得到共同的
$$
        M_n(s)=
             \frac2\pi\int_S^{S+\eta}
                      \frac{D(v,s)}{\sqrt{v(v+h)}} q(v,h)^n\,dv
                        +O\!\left((q_0 e^{-d})^n\right)
 \tag{3}
$$
对某个 $d>0$ 成立。因 $q_0/h\to1/(4S)$，可取 $d$ 与 $h$ 无关。这里仅对低段交叉吸收取 $s>S$，$D(v,s)$ 的全纯性及实正性由[低端平方 (5)](length.md)与非负 Chebyshev 展开。余项本身可含 $s$ 的虚部。没有用 $(S+\eta,\infty)$ 上未得延拓的交叉吸收。

## 指数变量给出的常数

作变换
$$
       x=\alpha(v)-\alpha_0,\quad
       \alpha(v)=\operatorname{arcosh}(1+2v/h)=-\log q(v,h),
       \qquad dx=\frac{dv}{\sqrt{v(v+h)}} .
$$
记逆变换 $v_h(x)$，上限 $a_h=\alpha(S+\eta)-\alpha_0$，有统一正下界。$v_h(x)-S\asymp x$，常数允许依赖 $m,\eta$。由[低端 (5)](length.md)，
$$
              f_h(x):=D(v_h(x),s)
                       \sim \frac{32\pi^2 m}{\log^2 x}\qquad(x\downarrow0)
 \tag{4}
$$
对小 $h$ 一致。于是 (3) 的主项除以 $q_0^n$ 为
$(2/\pi)\int_0^{a_h}e^{-nx} f_h(x)\,dx$。
代 $z=nx$，在 $z<\sqrt n$ 用 $\log^2 n\, f_h(z/n)\le C$，余尾用 $e^{-z}$，得到 (1) 的复数渐近，且首项为正实。由[阈值完备性](complete.md)得虚部等式。因此除有限个正偶数外，对同一段 $h$ 已有严格正号。其余有限个各由[首幂 (1)](length.md)再缩小一次 $h_0$ 即可。零模用[确切分母 (1)](repulsive.md)。

(1) 直接给两份 Laurent 收敛环。取 $w=e^\theta$，$t=h(\cosh\theta-1)/2$，代入 $\theta=\alpha_0,2\alpha_0$ 即得 (2)。由于最终正的实部及非负吸收系数，正实半径处均不能全纯通过。例如一阶或二阶实径向导数分别由 (1) 在端点发散。
