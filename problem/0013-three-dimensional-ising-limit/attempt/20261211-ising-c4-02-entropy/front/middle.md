# 中心磁点的盘共轭配对与几何平均

Lacia，`ising-02`。固定[上半圆轨道 (1)–(5)](orbit.md)的实际归一磁切线、同一增广盘、全部候选输入，记 $K_X$ 为磁二点，$\Delta,\mathcal J$ 为该盘模算子和模共轭。以下不是整锥的模共轭。令 $\chi$ 为实非负光滑面窗，支于单位盘且积分一。写 $f_\epsilon(x)=\epsilon^{-2}\chi(x/\epsilon)$，$A_\epsilon=X(0,f_\epsilon)$，$\epsilon<1/2$，记 $v_\epsilon=A_\epsilon\Omega$。这些锐时向量的存在用 t13v [实时间磁场 (1)–(5)](../../20261211-ising-kac-fold/modular/energy.md)，亦可直接用面二点的局部可积性。

## 结论

存在与 $\chi$ 无关的极限
$$
 \begin{aligned}
       \gamma(X)&=\lim_{\epsilon\downarrow0}
                     \langle v_\epsilon,\mathcal J v_\epsilon\rangle
                =\lim_{\epsilon\downarrow0}\|\Delta^{1/4}v_\epsilon\|^2,\\
       B(X)&=\exp\!\left(\int_0^\pi
                      \log K_X(2\sin\theta)\frac{d\theta}{\pi}\right).
 \end{aligned}
$$
在上游候选条件下有
$$
 \boxed{\qquad
        0\le\gamma(X)\le B(X),\qquad
         \gamma(X)=B(X)\quad\Longleftrightarrow\quad
         X\text{ 为整场伸缩固定点}.
     \qquad}                                                       \tag{1}
$$
固定点上二者恰为一。对一般实际切线，若 $\gamma(X)\ge1$ 对所有 $X$ 成立，则得完整 Comparator C。下页[原格中心自旋](center.md)将除去面窗，采用一枚真自旋。

## 中线上的向量

令 $W$ 为[轨道稿的条带收缩](orbit.md#把盘的实性移到条带中线)。用 $u_y=\operatorname{sech}y$，该稿的 $O$ 及 $a(0)=1,\ a(-i\pi/2)=1/2$。有
$$
         \boxed{\qquad
               \gamma(X)=B(X)\|W(-i\pi/2)\|^2 .
                \qquad}                                           \tag{2}
$$
特别未将点源 $X(0)\Omega$ 当作普通二次向量代入模共轭。

详细说明 $\Delta^{1/4}$ 的点值。对实面位置 $x$ 和 $r>0$ 满足 $|x|+r\le1$，在轨道稿的构造中换用
$$
                 \Psi_{r,x}(z)=U_{\rm space}(x)\Psi(r\,t(z)),
                     \qquad t(z)=\tanh(z/2+i\pi/4).
$$
先不乘 $\sqrt a/O$ 或归一常数。$P_L$ 仍为盘模生成元 $K$ 在 $[-L,L]$ 的谱投影。则
$$
                e^{-izK}P_L\Psi_{r,x}(z)
$$
在 $-\pi/2<\Im z\le0$ 上有相同的中线实性和反射延拓。因为在每个有限实段，中线时间窗都严格落在以 $x$ 为横坐标的允许区间。上下边界范数至多 $C_r e^{\beta|\Re z|}$。为在 $L\to\infty$ 时保持局部一致性，可先乘 $e^{-z^2}$，用条带两边的向量 Poisson 积分取极限，再除去此因子。其内点值关于 $x$ 连续，由空间平移的强连续性及两边共同支配。写 $v(r,x)$ 为中线实部零处的极限。也即先反射再取点值。

对任意支在 $|x|<1-r$ 的实光滑面窗 $f$，
$$
                \int f(x)v(r,x)\,d^2x
                      =\Delta^{1/4}X(0,f)\Omega .                  \tag{3}
$$
确实先在 $P_L$ 内读中线分布，再用 $f$ 积分。由于面涂抹后时间平移在普通二次范数连续，实时间 $r\tanh(y/2)$ 的轴波此时为连续向量。因此在 $y=0$ 正得 $P_L\Delta^{1/4}X(0,f)\Omega$。后者在去掉 $P_L$ 后存在，因为实磁窗的自伴截断给 Tomita 实空间的向量，$\mathcal J\Delta^{1/2}v_f=v_f$。左边用刚证的内点收敛即可。取 $f=f_\epsilon$、$r=1/2$，得 $\Delta^{1/4}v_\epsilon\to v(1/2,0)$。由 (3) 可见 $v(r,0)$ 在 $0<r<1$ 不依赖 $r$。沿 $r\uparrow1$ 两边 Poisson 积分有同一支配，所以也等于 $v(1,0)$。

对 $r=1,\ x=0$，乘回轨道稿的标量，得到
$$
                  W(-i\pi/2)
                     =\frac{v(1,0)}{\sqrt{2K_X(2)}\,O(-i\pi/2)} .
$$
实空间关系给 $\langle v_\epsilon,\mathcal Jv_\epsilon\rangle=\|\Delta^{1/4}v_\epsilon\|^2$。按轨道稿 (3) 的两份 Poisson 积分，
$$
   \log\!\left(2K_X(2)O(-i\pi/2)^2\right)
       =\int_{\mathbb R}\log\big(2u_y K_X(2u_y)\big)
                                             \frac{dy}{\pi\cosh y}.
$$
令 $\theta=2\arctan e^y$，则 $\sin\theta=u_y$ 且 $d\theta=u_y\,dy$。由 $\int_0^\pi\log(2\sin\theta)d\theta=0$，证 (2)。最后的积分可用正弦倍角和反射直接算出。

因 $W$ 是解析收缩，(1) 的上盖成立。若其在中线取单位范数，则用该值作标量配对，最大模原理迫 $W$ 为常向量，两边均为 $\phi$。由轨道稿 (1) 的单盘等号原理，$X$ 整场固定。反向同稿两项平方都为零，故 $W\equiv\phi$。固定点时 $K_X(r)=r^{-2d}$，上式的正弦积分即给 $B(X)=1$。

## 常数一和端点

定义连续有界函数
$$
          \mathcal L(X)=\int_0^\pi\int_0^{\log(2\sin\theta)}
                   \log K_X(e^t)\,dt\,\frac{d\theta}{\pi}.
$$
内层为有向积分。严格滑动幂使其绝对值至多 $C(1+|\log\sin\theta|^2)$，尺度一阶导数也有可积上盖。由伸缩换元，
$$
              \left.\frac d{ds}\mathcal L(\sigma_sX)\right|_{s=0}
                              =\log B(X).                           \tag{4}
$$
确实 $\log K_{\sigma_s X}(e^t)=\log K_X(e^{s+t})-\log K_X(e^s)$，第二项的系数为零，第一项给两个端点之差。若 $\gamma(X)\ge1$ 对全部切线成立，则 (4) 非负，在非固定部分处处严格正。由[单侧端点平衡 (7)](../balance/return.md#正性和较弱的端点条件)亦即不可能存在非固定切线，随后用[单盘稿](../glide/site.md)所引的正实格距选择。没有用 $\log\gamma$ 的可积性。

## 两份缺口的定量关系

令 $D(X)=k^\circ(X)-\dot{\mathcal F}(X)$，$z_X=1-\gamma(X)/B(X)$。对每个固定 $0<\eta<1$ 有
$$
              \boxed{\quad z_X/4\le D(X)\le C_\eta z_X^{1-\eta} .\quad}
                                                                    \tag{5}
$$
在条带上下两边合用概率 $p_{\pi/2}^\pm(y)dy$，边值分别写 $V_+=W(y),\,V_-=\mathcal J W(y)$。由 (2)，$z_X$ 是这两边相对平均 $v=W(-i\pi/2)$ 的总平方差。换成相对 $\phi$ 的总平方差只会增大。对轨道稿的两份核作比较，$p_{\pi/2}^\pm$ 与 $p_v^\pm/v$ 在 $v\downarrow0$ 时的极限之比至多二，故有下盖。

为证上盖，$V_+$ 在 $[-2,2]$ 上每个固定阶导数有共同上盖。这里需要说明 $K$ 的导数。可对 $P_L$ 构造的条带波在 $\Im z=0$ 附近延到一枚**共同宽度**的小条带，或直接使用下列谱尾。对 $|y|\le2$，热时 $u_y\ge\operatorname{sech}2$，实插入时刻 $t_0=\tanh y$ 仍在 $(-1,1)$ 的同一紧段。以 $t_0$ 为中心取一枚固定小半径的内菱形，和一枚包含单位菱形的固定大楔。按[谱尾 (2)](../glide/edgeweight.md)的证明，分别用内实时间段的正谐测度和外楔的正推进角，得到两端某个一致正指数的谱尾。也可只在零的较小邻域使用。对 $t_0$ 与虚时的紧参数，内段谐测度有正下界，楔中允许的角亦有正下界。对固定阶能量导数用稍大紧参数盒的向量 Cauchy 公式即可，先在 $P_L$ 内用局部全纯性再去谱截断。$O$ 的固定阶导数在该段有共同上盖，见 (3) 及轨道稿的取值论证。这给所需的导数上盖。

在上边实段取光滑截断 $\zeta$，在 $[-1,1]$ 为一，支在 $[-2,2]$。有 $\|\zeta(V_+-v)\|_2^2\le C z_X$，和任意固定高阶 Sobolev 范数的统一界。因此在 $[-1,1]$ 的一阶 Sobolev 范数平方至多 $C_\eta z_X^{1-\eta}$，由 Fourier 权的 Hölder 插值。特别 $\|v-\phi\|^2$ 也被它控制。对 $V_+(y)-\phi$ 用一维 Hardy 不等式，在 $|y|\le1$ 的 $dy/y^2$ 费用由这一阶导数平方支付。其余部分及下边整条的核被中线概率密度的常数倍支配，故得 (5)。本页没有由这些正平方得到 $\gamma(X)$ 所需的下盖。
