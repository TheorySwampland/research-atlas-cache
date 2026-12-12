# 低质量代表的二次位置源低于一阶

ising-max-10，Lacia。题定的三维临界 Ising 模型，单条实际切线 $X$，$K_X(1)=1$，增广网翻号奇、正质量内部空间。采用 02 [全自旋首项 (1)](../../20261211-ising-c4-02-entropy/glancing/uniform.md)、[两端 (1)–(3)](../../20261211-ising-c4-02-entropy/glancing/liouville.md)、[局部型 (3)–(4)](../../20261211-ising-c4-02-entropy/glancing/eigen.md)、[法向壳 (2)](../../20261211-ising-c4-02-entropy/pencil/annulus.md)和[点源图](../../20261211-ising-c4-02-entropy/glancing/jet.md#点源图和方程)的候选前提，前四个 Git blob 为 2778401f、c69ca9ba、43c43c82、ad507f90。用 03 [第二虚度 (4)](../../20261211-ising-c4-03-even-channel/cone/threshold.md)的估计。此处不在输出质量上截断。

## 局部泛函

$H=M^2$，$D=\sqrt{1+H}$，$Q=\Lambda^2$ 是实际内部位置概率 $\mu$ 的二阶矩。$\Phi$ 为单磁点，$U_z=(H+z)^{-1}\Phi$，$N_X(z)=\langle\Phi,U_z\rangle$。$Z$ 为 02 在**全体自旋**的低质量代表，$c_X(v)=\langle Z,v\rangle$。用 $L_R=\mathbf1_{\Lambda\le R}$，在 $L_Rv=v,\ v\in\operatorname{Dom}M$ 上定义
$$
    B_X(v)=\langle M\chi(Q)Q Z,Mv\rangle ,
$$
$\chi$ 光滑紧支并在 $[0,R^2]$ 的邻域恒一。02 的局部型证明表明这与 $\chi$ 的选择无关。

按全自旋首项取任意许可的 $\eta>0$，令 $\delta_+$ 是 $h_X(y)=\sqrt{K_X(1/y)/y}$ 的滑动上指数。取
$$
       0<d<2/3,\qquad \gamma=\frac{d\eta}{\eta+1-d+\delta_+}>0.
$$
则有与切线无关的常数
$$
 \boxed{\qquad
        |B_X(v)|\le C_{R,d,\eta}
                       \|v\|^\gamma\|Dv\|^{1-\gamma}.
       \qquad}                                                      \tag{1}
$$
同样的式子适用于有界常数倍的 $c_X$，以及在任意概率直积分中的积分泛函，右端范数相应取直积分范数。

## 证明

$0<\epsilon\le1$，记 $Z_\epsilon=U_{\epsilon^2}/N_X(\epsilon^2)$。按第二虚度稿 (4)，
$$
        \|L_{R'}(Z-Z_\epsilon)\|\le C_{R'}\epsilon^\eta ,
                             \qquad \|L_{R'} Z\|\le C_{R'} .
$$
设 $b=\chi(Q)Q,\ Y=Z-Z_\epsilon$。质量型的局部乘积式给
$$
   \|M bY\|^2=\langle Y,\Gamma(b)Y\rangle
                        +\epsilon^2\Re\langle Z_\epsilon,b^2Y\rangle .
$$
确实 $HY=\epsilon^2 Z_\epsilon-\Phi/N_X(\epsilon^2)$ 在局部型对偶中，$b$ 在零点为零，消去点源项。所有局部计算可先以更大的光滑长度截断乘 $Z$，其在截断常值内的作用由局部调和性给出。径向速度使 $\Gamma(b)$ 为紧支有界，故
$$
            \|M b(Z-Z_\epsilon)\|\le C_{\chi}\epsilon^\eta .         \tag{2}
$$

另一方面，法向壳稿 (2) 在单位尺度给
$\|M^{1+d}Q U_1\|\le C_d$。以长度 $1/\epsilon$ 为单位，低端 $N_X(\epsilon^2)\asymp h_X(\epsilon)^2/\epsilon^2$，$U_{\epsilon^2}$ 的换元倍率为 $h_X(\epsilon)/\epsilon^2$，$M,Q$ 的倍率分别为 $\epsilon,\epsilon^{-2}$。于是
$$
      \|M^{1+d} Q Z_\epsilon\|
         \le C_d\epsilon^{-1+d}/h_X(\epsilon)
         \le C'_d \epsilon^{-(1-d+\delta_+)} .                       \tag{3}
$$
这里 $Q Z_\epsilon$ 已在质量图，配 $Mv$ 时可去掉 $\chi$，由有限传播给出的分离长度带局部性即可。(3) 不把一般长度截断看作高阶质量图乘子。由 (2)–(3) 与质量谱插值，
$$
  |B_X(v)|
      \le C\left(\epsilon^\eta\|Dv\|
           +\epsilon^{-(1-d+\delta_+)}\|v\|^d\|Dv\|^{1-d}\right).
$$
非零 $v$ 取 $\epsilon=(\|v\|/\|Dv\|)^{d/(\eta+1-d+\delta_+)}$，得 (1)。最后用 Hölder。不由局部插值断言 $HQ Z$ 是普通向量。
