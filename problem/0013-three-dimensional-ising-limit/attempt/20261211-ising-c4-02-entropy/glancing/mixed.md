# 真实振子的两个不同端点

Lacia，ising-max-02。采用[全自旋首项 (1)](uniform.md)（2442d899）、[两端方向 (1)–(7)](liouville.md)（8e04b98f）、t16w [点源定相 (4)–(7)][phase]（Git blob 9e72e6fc4d05）及所列候选前提，题定模型，增广网。本稿一端用零长度磁点 $\Phi$，另一端用低质量代表 $Z$。单条切线先保留换元因子；取平均时用普通伸缩不变概率，和点源定相稿的二点正权区分。

## 质量与长度的混合读数

令 $T=(H+Q)/2$ 按型和定义，$H=M^2,\ Q=\Lambda^2$。两端都在 $\operatorname{Dom}(1+T)^{1/2}$ 的反对偶，因为各自累计范数由 $C(1+L)^{\delta_+}$ 控制，这里 $L$ 分别是质量或长度。定义
$$
 \begin{aligned}
       f_X(t)&=\langle Z_X,e^{-tT_X}\Phi_X\rangle\qquad(\Re t>0),\\
       d\omega_X(\lambda)&=(1+\lambda)
        \langle (1+T_X)^{-1/2} Z_X,
               dE_{T_X}(\lambda)(1+T_X)^{-1/2}\Phi_X\rangle .
 \end{aligned}
$$
于是 $f_X(t)=\int e^{-t\lambda}d\omega_X(\lambda)$。测度实而可有符号，有共同上盖
$$
      |\omega_X|([0,L])\le C(1+L)^{\delta_+}.
                                                                    \tag{1}
$$
确实，$M$ 或 $\Lambda$ 作用在 $T\le L$ 的单位波上范数至多 $\sqrt{2L}$。测试相应的点源，先取至 $\sqrt{1+L}$，再按二幂段用一阶图支付，故两个泛函的范数至多 $C(1+L)^{\delta_+/2}$。对谱分割用 Cauchy 即得。实性用内部楔实结构。

存在 $g_X$ 在 $\Re z>-\pi^2/4$ 全纯，任意紧集上的上盖对切线一致，满足
$$
 \boxed{\begin{aligned}
       f_X(t)&=g_{\sigma_{\log\sqrt t}X}(t^2) &&(t>0\text{ 实}),\\
       g_X(0)&=1,\qquad
       g_X'(0)=-\int_0^1 v A_X(v/2)\,dv,\qquad
       A_X(y)=\frac{c_X(Q e^{-yH}\Phi_X)}{4y}.
 \end{aligned}}                                                     \tag{2}
$$
特别地，取普通不变概率 $m$，$\omega=\int\omega_X dm,\ g=\int g_X dm$。则在公共连通域有
$$
   \int e^{-t\lambda}\,d\omega(\lambda)=g(t^2),\qquad
                     g'(0)=-\tfrac12\int A_X(1)\,dm .
$$
纯虚时间满足
$$
   \boxed{\quad
      \int\sin(u\lambda)d\omega(\lambda)=0\quad(|u|<\pi/2),
      \qquad
      \left.\partial_u^2\int\cos(u\lambda)d\omega(\lambda)\right|_{u=0}
                              =\int A_X(1)\,dm .
          \quad}                                                    \tag{3}
$$
均按 Abel 或分布读取，右边的时间函数实际为实解析。未将 (3) 的二阶系数当作绝对收敛的谱矩。若 $\varphi$ 为实偶 Schwartz 函数且 Fourier 支在 $(-\pi/2,\pi/2)$，则有通常积分 $\int\lambda\varphi(\lambda)d\omega(\lambda)=0$，直接在 (3) 对 $u$ 求一次导数即可。

## 在单条切线上放大

记 $Q_R=\min(Q,R)$。用点源定相稿的
$$
         v_R(l,z)=e^{-l(H+zQ_R)/2}\Phi,\qquad u_l=e^{-lH/2}\Phi .
$$
这里只用该稿 (4) 的有限井和 (6) 的 Duhamel 论证。单条切线 $0<l\le1$ 用
$$
           \|e^{\theta Q/(2l)}u_l\|
           + l^{-1}\|Q e^{\theta Q/(2l)}u_l\|
                              \le C_\theta l^{-\delta_+/2}
                                          \quad(0<\theta<1)
$$
代替该稿 (5)，由[热核分片](evolution.md#留住正权的时间分片)换单位，取共同滑动上幂。固定 $0<\kappa<\pi/2$，限 $\Re z\ge-\kappa^2$。取三个递增的正 $\epsilon_j$ 使 $\kappa(1+\epsilon_j)<\pi/2$，对 $0\le l\le1$ 有
$$
  \omega_j(l)=\kappa\cot(\kappa(l+\epsilon_j))>0,
       \qquad \omega_j'(l)+\omega_j(l)^2=-\kappa^2 .
$$
在 Duhamel 的积分上把权 $\omega_1(l)$ 搬到输入时间 $p$ 的 $\omega_1(p)$，利用 $\sup_{0\le p\le1}p\omega_1(p)<1$ 得
$$
       \|e^{\omega_1(l) Q/2}(v_R(l,z)-u_l)\|
                                     \le C |z| l^{2-\delta_+/2}.
$$
对 $R'\ge R$，差的 Duhamel 式中 $(Q_{R'}-Q_R)v_R$ 在第二份权下多出 $O(e^{-cR})$，因两权差在闭时间段上有正下界。固定 $l=1$ 后，$v_R(1,z)$ 在第二份权下局部一致强收敛，$Z$ 在相应负权中一致有界。故
$$
       g_X(z)=\lim_{R\to\infty} c_X(v_R(1,z))
$$
有所述全纯性。具体可先把输出截在有限长度，取全纯配对，再由第三份权的余量去尾。实 $z>0$ 时极限为 $c_X(e^{-(H+zQ)/2}\Phi)$，由递增型极限和 $H\le H+zQ_R$ 先把点源以磁热波逼近，见点源定相稿的证明。可测性可用固定长度、有限井及热磁波近似，均在真实质量与长度的有界演算生成的可测族中。

换单位取 $R_0=\sqrt t,\ Y=\sigma_{\log R_0}X$，用[统一稿](uniform.md)的内部酉 $T_{R_0,X}$，与振子 $T$ 分开。此酉把 $Y$ 的 $H+t^2Q$ 变成 $t(H_X+Q_X)$，$\Phi_Y$ 变成 $\Phi_X/h_X(1/R_0)$，$Z_Y$ 变成 $h_X(1/R_0) Z_X$。两个标量正好抵消。证 (2) 首行。第二行由 $c_X(u_l)=1$，以及
$$
   g_X'(0)=-\tfrac12\int_0^1 c_X(e^{-(1-v)H/2} Q u_v)\,dv
           =-\tfrac12\int_0^1 c_X(Q u_v)\,dv .
$$
可先在有限井微分，按前述指数上盖、$c_X$ 的连续性和相容热再生式去截断。这就给所列系数。取不变平均及边值，(1) 保证温和分布的 Abel 收敛；导数只在延拓开段内取。证 (3)。

## 附加长度矩

对每个整数 $j\ge0$，可把 $Z$ 换成 $Q^j Z$，实 $t>0$ 的读数为
$$
      \langle Q^j Z_X,e^{-tT_X}\Phi_X\rangle
             =t^j g_{j,\sigma_{\log\sqrt t}X}(t^2),
       \qquad
      g_{j,X}(0)=c_X(Q^j e^{-H/2}\Phi_X) .
                                                                    \tag{4}
$$
右边初值即 $c_X(Q^j u_1)$。这里 $e^{-tT_X}\Phi_X$ 对实 $t$ 由上节已在正指数长度图，配对用指数余量定义。全纯性和共同紧集上盖同前。对 $j=1$ 读数还等于 $-2 f_X'(t)$。确实 $\langle Z,H v\rangle=0$ 对有指数长度余量的光滑测试成立，可先用 $E_u\Phi/\|E_u\Phi\|^2$ 移槽，再送 $u\downarrow0$。对 $v=e^{-tT_X}\Phi_X$，$T_Xv$ 在普通空间，$Qv$ 由指数余量普通，故 $v\in\operatorname{Dom}H$。$T_Xv$ 的指数长度余量可由下节的实谱上盖，或由正时间分割的质量传播取得。于是 $H v=2T_X v-Qv$ 也有此余量。对不变概率作平均，得 $\int g_{1,X}(z)dm=-4g'(z)$。

## 实谱上的局部化

补充上一段和高阶读数的定义。在 $0<l\le1$，对有限井 $(H+Q_R)/2$ 用 $\omega(l)=\tfrac12\tanh(l/2)$，有 $\omega'+\omega^2\le1$。为避免截断方向，将指数权也取为 $\omega(l)Q_R/2$。与点源定相稿 (4) 同样分部，得到
$$
           \|e^{\omega(l)Q/2}e^{-lT}\|\le1 .
$$
先对 $Q_R$ 的型作时间微分，势的正号支付全部长度项，取极限时先限输出在任一固定长度带即可。用 $l=\min(t/2,1)$ 分出一枚这样的热算子，余下 $T^k e^{-(t-l)T}\Phi$ 在普通空间，证前段所需。又在 $T\le B$ 的谱带内取 $l=(1+B)^{-1}$ 可知
$\|e^{cQ/(1+B)}\mathbf1_{T\le B}\|\le e$，常数共同。故 $(Q^j Z)$ 限到该带的泛函范数至多 $C_j(1+B)^{j+\delta_+/2}$，由长度分段得到。因此 (4) 也给相应的有号谱分布。其普通不变平均在 $|u|<\pi/2$ 的 Fourier 变换是 $(iu)^j\int g_{j,X}(-u^2)dm$，有与 $j$ 匹配的奇偶性。

**界线。** $Z$ 与 $\Phi$ 的配对不带正性。即在固定点，混合标量核按参考振子给 $(\cosh t)^{-\delta}$，其谱系数也正负交替。这里尚未用混合相位消去额外振子谱。

[phase]: ../../20261211-conformal-locality/trap/phase.md
