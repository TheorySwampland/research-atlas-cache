# 有限迹谱在高横动量等距像上的投影

固定一枚实际归一磁切线 $X$。采用本端[质量谱 (4)–(7)](../../choice/comparison/mass.md)、[剪切下盖](../../choice/comparison/shear.md)，02 [真空标签 (1)–(4)](../../../20261211-ising-c4-02-entropy/balance/ward.md)、[有限质量和接触 (1)–(5)](../../../20261211-ising-c4-02-entropy/balance/zero.md)、[逐切线换轴 (1)–(3)](../../../20261211-ising-c4-02-entropy/balance/vector.md)、[高横动量 (1)–(6)](../../../20261211-ising-c4-02-entropy/balance/high.md)和各自候选上游。高频配对也可用 06 [变谱核 (1)–(5)](../../../20261211-c4-06-exterior-response/limit/kernel.md)。内积第二槽线性。

设 $b_X(r)=\langle\Theta(0)\Theta(re_3)\rangle_X$，以 $D=\rho_{2,X}$ 表一份剪切偏振的真实质量谱，$\rho_0$ 表逆质量迹的谱。用 08 [两份零动量核](../../../20261211-ising-c4-08-even-spectrum/average.md#平均的范围)的单位，在**一枚切线**上记
$$
 \begin{gathered}
    k(x)=k_{2,X}(|x|)=\int_0^\infty M^3 e^{-|x|M}\,dD(M),
          \qquad \tau(x)=k(x)/8,\qquad x\ne0,\\
    H(x)=\operatorname{sgn}(x)\int_{|x|}^\infty k(s)\,ds,\qquad
    \psi(x)=3H(x)/k(x)-x,\qquad \mathcal B_X=\int_0^\infty r^4 b_X(r)\,dr .
 \end{gathered}
$$
$k$ 是两枚单位无迹切向应力在平面上的零动量配对。$k(x)\asymp |x|^{-4}$，$|k^{(j)}(x)|\le C_j |x|^{-4-j}$，由 $D([0,L])\le CL$、单位带的下盖及伸缩换元。假定 $\mathcal B_X<\infty$。无需假设短距端有尺度律。

## 投影公式

在光向内部空间中记 $Z=-J_\ell 1/2$。这是通常的二次向量，因为
$$
       b_X(r)=\frac1{4\pi r}\int_0^\infty M^4 e^{-Mr}\,d\rho_0(M),
       \qquad \|Z\|^2=\tfrac14\int d\rho_0=\frac{\pi}{6}\mathcal B_X .
                                                                    \tag{1}
$$
这里按 Tonelli，且零质量无原子。以 $\iota$ 表交换位置概率 $\mu$ 的等距膨胀，$Y$ 表膨胀空间中的位置乘法，所以 $\mu(f)=\iota^* f(Y)\iota$，$\mu(x)=0,\ \mu(x^2)=\Lambda^2$。令
$$
 \begin{aligned}
  v_q&=J_t\frac{q^2}{M^2+q^2}-J_w\frac{qM}{M^2+q^2},\qquad
          Z_q=Z-v_q,\qquad q\in\mathbb R^\times,\\
  A_q&=q^2\big(e^{-iqY}\iota Z_q-\iota Z\big),\\
  A(g)&=\int\varphi(q) A_q\,dq,\qquad
            g(x)=\int\varphi(q)e^{iqx}dq,\quad
                    g\in C_c^\infty(\mathbb R^\times).
 \end{aligned}
$$
在正长度带上 $Z$ 即所引接触稿的 $Z$，可用 $J_\ell H_0(\epsilon M)$ 按 (1) 收敛。长度零处 $\mu$ 为 $\delta_0$，$v_q$ 在该处无分量，故上述定义与 02 的 $A_q$ 完全一致。下文容许 $Z$ 有长度零的分量，所有配对中会自动消去或计入余项。

有一枚等距映射 $W:L^2(\tau\,dx)\to\mathcal L$，$\mathcal L$ 为膨胀空间，满足
$$
 \boxed{\begin{aligned}
      Wg'&=A(g),\qquad W^*\iota Z=\psi,\\
      \frac18\int_{\mathbb R}\frac{|x k(x)-3H(x)|^2}{k(x)}\,dx
            +\|\iota Z-W\psi\|^2&=\frac{\pi}{6}\mathcal B_X .
 \end{aligned}}                                                     \tag{2}
$$
另有不要求 $\iota Z\in\operatorname{Dom}Y$ 的一次矩
$$
 \boxed{\qquad
       \langle\iota Z,Y A(g)\rangle
                         =-\tfrac12\langle\iota Z,A(xg)\rangle .
       \qquad}                                                       \tag{3}
$$
[后页](margin.md)将用 (3) 证明 (2) 第二项占右端的统一正比例。

## 推出投影

由[逐条等距](../../../20261211-ising-c4-02-entropy/balance/high.md)，$\|A(g)\|^2=\int |g'|^2\tau$，足以定义 $W$。这些导数稠密，因若 $u$ 与所有导数正交则 $\tau u$ 在每条半轴恒定，$\int_1^\infty1/\tau=\infty$ 迫常数为零。

$Z$ 与两份真实剪切列正交。用 $\nu(q)=1-\mu(e^{iqx})$，由[有理和式代入后的单项](../../../20261211-c4-06-exterior-response/limit/kernel.md#积分变换)有
$$
 \begin{aligned}
    B(q)&=\langle\iota Z,A_q\rangle
            =-q^2 h(q),\qquad h(q)=\langle Z,\nu(-q)Z_q\rangle,\\
    B(q)&=\tfrac14\int_0^\infty
             \frac{q^4(q^2-M^2)}{(q^2+M^2)^2}\,dD(M).
 \end{aligned}                                                       \tag{4}
$$
$h(q)$ 是 06 所用 $\langle Z_q,\nu(q) Z\rangle$ 的共轭，实性由其有理式保证。固定 $M>0$ 时，
$$
 \frac{q^4(q^2-M^2)}{(q^2+M^2)^2}
      =q^2-3M^2+\frac{M^4(3M^2+5q^2)}{(q^2+M^2)^2}.
$$
前两项对 $\varphi$ 消失。末项乘 $1/4$ 正是
$(4+x\partial_x)M^3 e^{-M|x|}/8$ 的整线 Fourier 变换。先限 $M$ 到正紧段，再去掉截断。左侧合并的有理核对 $D$ 的绝对积分至多 $C |q|^3$，可按质量段直接验证，右侧 $g$ 的支撑离零给无穷端指数截断。故
$$
    \langle\iota Z,A(g)\rangle
         =\tfrac18\int g(x)(4 k(x)+x k'(x))\,dx
         =\int \psi(x) g'(x)\tau(x)\,dx .                           \tag{5}
$$
即使一开始未知 $\psi$ 的平方可积性，上式也说明 $\tau(W^*\iota Z-\psi)$ 在两条半轴分别为常数。因 $|\psi(x)|\le C|x|$，无穷端平方可积，故两个常数皆零。这证明 (2)。

## 有号一次矩

先验证导数的符号。置
$$
      K(p,q)=\langle Z,\nu(-p) Z_q\rangle\qquad (p q\ne0).
$$
按[标量接触 (4)](../../../20261211-ising-c4-02-entropy/balance/mixed.md#以零动量边界值作输出)的逐纤维身份或[两光线 (2)](../../../20261211-ising-c4-02-entropy/balance/vector.md)投到 $Z$，得 $K(p,q)/p^2=K(q,p)/q^2$。使用第二种证明时参数是 $(-p,q)$，$\mathscr R(q-p)$ 在 $Z$ 上为一，余项只在剪切列，再作横反射即可。两个参数均可微。第二个参数只对 $v_q$ 求导，第一个参数用 $Y\iota Z_q$，其范数为 $\|\Lambda Z_q\|\le C|q|^{-1/2}$，在正负两个开半轴连续，见[长度尾](../../../20261211-ising-c4-02-entropy/balance/zero.md)及其[求导](../../../20261211-ising-c4-02-entropy/balance/rational.md#两个局部实量)。于是
$$
 \begin{aligned}
   \partial_p K(p,q)\big|_{p=q}&=\tfrac12 h'(q)+h(q)/q,\\
   q^2\langle\iota Z,Y e^{-iqY}\iota Z_q\rangle
                     &=-i q^2\partial_p K(p,q)\big|_{p=q}
                       =\tfrac i2 B'(q) .
 \end{aligned}
$$
最后一行可以直接对 $\varphi$ 积分，因为 $q^2\|Y\iota Z_q\|\le C|q|^{3/2}$。用 $\int q^2\varphi(q)dq=0$ 和闭图，左侧积分就是 $\langle\iota Z,Y A(g)\rangle$。右侧分部，$B(q)=O(|q|^3)$ 消去零端，$xg(x)$ 的 Fourier 系数为 $i\varphi'(q)$，故得 (3)。此处仅对合成的 $A(g)$ 用一次位置，未把每份 $A_q$ 当作在其定义域内。
