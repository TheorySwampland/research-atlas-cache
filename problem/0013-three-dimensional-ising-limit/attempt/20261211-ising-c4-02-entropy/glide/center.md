# 中心点波在有限时间区间上的比较图

Lacia，ising-02。此页先作独立的轴上分析。[单点判据](tilt.md)用整个半轴，下面改用关于零对称的有限区间。这样可使后续的原格矩阵只含一枚正自旋。全篇 Fourier 变换为 $\widehat f(E)=\int_{\mathbb R}e^{itE}f(t)dt$。

## 纯幂上的最优投影

给定 $-1/2<\eta<1/2$，取 Hilbert 空间及闭子空间
$$
    \mathcal H_\eta=L^2(\mathbb R,|E|^{2\eta}dE),\qquad
    \mathcal G_\eta=\overline{\{\widehat h:h\in C_c^\infty(-1,1)\}}
                                      \ \subset\mathcal H_\eta.
$$
置
$$
     g(E)=\mathbf1_{E>0}e^{-E},\qquad
     f_\eta(t)=\frac{\mathbf1_{|t|<1}(1-t^2)^\eta}
                           {2^\eta 2\pi(1+it)},\qquad
     F_\eta=\widehat f_\eta .
$$
则
$$
       \boxed{\qquad
        P_{\mathcal G_\eta}g=F_\eta,\qquad
             \|F_\eta\|_\eta^2=\tfrac12\|g\|_\eta^2 .
                 \qquad}                                          \tag{1}
$$

先给两条外段上的正幅和复权
$$
     p_\eta(t)=\frac{\mathbf1_{|t|>1}(t^2-1)^\eta}{2^\eta 2\pi},
         \qquad
     q_\pm(t)=e^{\mp i\pi\eta\,\operatorname{sgn}t}
                              \frac{p_\eta(t)}{1+it}.
$$
在两侧各自的开区间，用紧支光滑函数逼近 $f_\eta,q_\pm$，其 Fourier 变换可在 $\mathcal H_\eta$ 中收敛。确实在距任一端点量级 $\epsilon$ 的二幂带上取光滑分割，缩到单位长度后各固定阶导数至多 $C\epsilon^\eta$，故每份 Fourier 加权范数至多 $C\epsilon^\eta\epsilon^{1/2-\eta}=C\sqrt\epsilon$。在 $|t|\asymp L$ 的大端相同范数至多 $C L^{2\eta-1}L^{1/2-\eta}=C L^{\eta-1/2}$。两列均可和。由于逆权在频率零点局部可积，范数收敛也给分布收敛。

函数 $f_\eta+q_\pm$ 是 $(1-z^2)^\eta/[2^\eta 2\pi(1+iz)]$ 分别由上、下半平面趋实轴的边值，其中幂在内段取正。对 $E>0$ 向上移动轮廓，极点 $i$ 给 $e^{-E}$。对 $E<0$ 向下移动，无极点。可直接与远离零的紧频测试配对，平移后用指数阻尼及任意阶分部积分，端点因 $\eta>-1$ 可积。故
$$
           (g-F_\eta)(E)
           =\begin{cases}
                \widehat q_+(E),& E>0,\\
                \widehat q_-(E),& E<0 .
             \end{cases}                                          \tag{2}
$$
它正交于 $\mathcal G_\eta$。取内段变量 $t$、外段变量 $u$，用 $\exp(-\epsilon|E|)$ 先作频率正则化。计算与内段测试的配对，正负半轴上 $\int e^{iE(t-u)}|E|^{2\eta}dE$ 的极限，在去掉共同的 $\Gamma(1+2\eta)|t-u|^{-1-2\eta}$ 后，分别为 $e^{\mp i\pi(1/2+\eta)\operatorname{sgn}u}$。与 $\overline{q_\pm(u)}$ 相乘后两相位化为 $e^{\mp i\pi\operatorname{sgn}u/2}$，恰好相消。可先把两份 $q$ 同时乘相同的外段紧支截断，再用上面的二幂带逼近。

为算范数，按内积右线性，
$$
 \begin{aligned}
       \|F_\eta\|_\eta^2
          &=\langle g,F_\eta\rangle_\eta\\
          &=\frac{\Gamma(1+2\eta)}{2^\eta 2\pi}
             \int_{-1}^1
                  \frac{(1-t^2)^\eta}{(1+it)(1-it)^{1+2\eta}}dt .
 \end{aligned}
$$
取 $t=\tan(u/2)$，积分化为
$\tfrac12\int_{-\pi/2}^{\pi/2}(\cos u)^\eta e^{i\eta u}du
 =\pi/2^{1+\eta}$。这是 $2^{-\eta}(1+z)^\eta$ 在 $z=e^{2iu}$ 的圆平均乘 $\pi/2$，可先取半径小于一再由可积性取极限。故 $\|F_\eta\|_\eta^2=\Gamma(1+2\eta)2^{-2-2\eta}$，即 (1)。

## 一份有号核的全倾斜符号

此后 $d$ 在 $0<d_0\le d\le d_1<1/4$ 中变化。定义
$$
 \begin{aligned}
   w_d(E)&=e^{-2E}-2\big(|e^{-E}-F_d(E)|^2+|F_d(-E)|^2\big)
                                                  \quad(E>0),\\
   k_d(u)&=e^{(1+2d)u}w_d(e^u),\\
   I_d(S)&=\int_0^\infty w_d(E)S(E)dE
        =\int_{\mathbb R} k_d(u)e^{-2du}S(e^u)du .
 \end{aligned}
$$
有 $|k_d(u)|\le C e^{-|u|}$。低端用 $f_d$ 的一致可积性，高端用
$|F_d(E)|\le C(1+|E|)^{-1-d}$。后者把内段按端点二幂带分割，每份至多
$C_N\epsilon^{1+d}(1+\epsilon|E|)^{-N}$，再相加即可。因 $F_d$ 在实轴实值，平方可写成普通平方。关于 $d$ 的各式在小复邻域全纯，幂上盖改用 $\Re d$ 即可。

固定 $a$ 满足 $1/2<a<1-2d_1$。对 $|b|\le a$，令 $\eta=d+b/2$。这使 $-1/2<\eta<1/2$。由 (1) 的最优性和正交分解，
$$
   \boxed{\qquad \int e^{bu} k_d(u)du
         =\|g\|_\eta^2-2\|g-F_d\|_\eta^2
         =-2\|F_\eta-F_d\|_\eta^2 .
      \qquad}                                                      \tag{3}
$$
这里 $F_d$ 也在 $\mathcal G_\eta$，因端点二幂带的范数为 $O(\epsilon^{d+1/2-\eta})$，指数严格正。右边仅在 $b=0$ 为零，且为二阶零。确实 $f_d$ 的参数导数为 $f_d(t)\log((1-t^2)/2)$，非零。差商收敛的加权二次支配可按同样分割，额外只付固定次对数。故
$$
        \int k_d=0,\qquad \int u k_d(u)du=0 .
$$

## 不需要二次原函数逐点定号

取
$$
       P_d(x)=-\int_{-\infty}^x(x-u) k_d(u)du
              =-\int_x^\infty(u-x)k_d(u)du .
$$
于是 $-P_d''=k_d$，且 $|P_d|+|P_d'|\le C e^{-|x|}$。按 (3) 及 $d,b$ 的紧性，存在共同 $c>0$ 使
$$
                    \int e^{bx}P_d(x)dx\ge c
                                   \qquad(|b|\le a).               \tag{4}
$$
取 $m_L(x)=\exp(-a\sqrt{L^2+x^2})$。固定充分大 $L$ 后
$$
     \boxed{\qquad
        c' m_L(x)\le (m_L*P_d)(x)\le C m_L(x)
                      \quad(x\in\mathbb R,\ d\in[d_0,d_1]).
             \qquad}                                               \tag{5}
$$
确实 $|(\log m_L)'|\le a$，二阶导数绝对值至多 $a/L$。取 $b=-(\log m_L)'(x)$，则
$$
   \left|\frac{m_L(x-u)}{m_L(x)}-e^{bu}\right|
                  \le e^{a|u|}\frac{a u^2}{2L}.
$$
与 $P_d$ 配对误差为 $O(1/L)$，用 (4) 即得。该步只需全部所列实倾斜下的严格符号，不需要验证 $P_d$ 自身的凸序符号。
