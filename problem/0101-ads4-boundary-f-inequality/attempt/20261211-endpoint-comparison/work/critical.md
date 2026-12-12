# 固定光锥的半球一阶比较

## 思路与范围

[实时变分](pulse.md)在颈部取 $t$，球帽参数为 $w=\cosh t$。这里直接用 $\alpha=\log w$。把两种几何在整张光锥上对齐，半球的二阶问题变成一个**在临界切上的一阶问题**。所需的响应由一元因果方程和三个光滑球谐控制。其优点是只涉及一个不变态的线性响应。真正要验证的物理接口改为移位视界的单侧模生成元、共同切口的一阶 Ward 响应以及端部的校准。

本文的几何和谱传递定理不假定一般熵匹配。末节明确哪些等式尚未从题设得到。

## 共同切口

用无量纲嵌入坐标 $(T,X_1,X_2,Z,C)$，号为 $(-,+,+,+,-)$，半径单位 $L=1$。$C=\cosh x$。参考墙常数记为 $c=\cosh x_c>1$，

$$
 S=\sinh x_c,\qquad d=c/S,\qquad e=1/S,\qquad
 \rho=(c+1)^{-2},\qquad M=2\pi^2 .
$$

在 $C=Z$ 的过去锥上，圆切为 $T=-C/w$，见[光锥几何](convex.md)。参考切 $w=1$ 在静态 Killing 视界 $P=T+Z=0$ 上，另一零坐标 $Q=Z-T$ 在切口上为 $2C$。它是沿该视界作了位移的切口。通过保持墙的 dS boost 可把 $Q=2C$ 缩至 $Q=2b C$，$b>0$，而不改不变态的熵。取 $b\downarrow0$ 时要有固定墙上朝双叉面的连续性，或独立的静态视界熵恒等式。不能在前一个光锥的能量积分中先把过去端点送到无穷远。

将另一真空放在 $c_{\rm old}=e^\alpha c$ 的墙，取球帽参数 $w_{\rm old}=e^\alpha$。体 AdS 等距变换

$$
 C_{\rm old}=C\cosh\alpha+Z\sinh\alpha,\qquad
 Z_{\rm old}=C\sinh\alpha+Z\cosh\alpha
$$

使两种几何在 $Z=C$ 上有 $C_{\rm old}=e^\alpha C$，**整张截断锥和分叉切都一致**。在参考墙球坐标 $Y=Z/\sinh x$ 上，另一墙写为 $x=x_c+\sigma_\alpha(Y)$，满足

$$
\cosh(x_c+\sigma_\alpha)\cosh\alpha
 +Y\sinh(x_c+\sigma_\alpha)\sinh\alpha=e^\alpha c .
$$

因而 $\sigma_\alpha(d)=0$，$\partial_\alpha\sigma_\alpha|_0=d-Y$。在球面 $-1\le Y\le1$ 上这是一条光滑的常数加一次球谐路径。在 Lorentz 壁面，$Y=d$ 正是共同的类空交面。两套法向导数尚未匹配。标准 dS 边界极限 $d\downarrow1$ 给出特征面。

令 $V=Z-C$，取 $P\partial^\sharp V-V\partial^\sharp P$ 为省去 $2\pi$ 的体 Killing 场，即

$$
\xi=(Z-C)\partial_T+(T+C)\partial_Z+(T+Z)\partial_C .
$$

它在 $V=0$ 是锥面仿射模向量，在 $P=0$ 是以 $Q=2C$ 为零点的移位 boost。它不保整个墙。在墙上置 $p=P/S$、$q=Q/S$，有 $\xi^x=p$。两零面之间的墙片为

$$
 Y=(p+q)/2\ge d,\qquad 0\le p\le Y-\sqrt{Y^2-1}.
$$

由单位 dS 度规，含角周期的体积元在积分掉方位角后为 $M\,dp\,dq$。故对任意只依赖 $Y$ 的响应密度 $B$，

$$
 -M\int p\,B(Y)\,dp\,dq
   =-M\int_d^\infty \omega(Y)B(Y)\,dY,\qquad
 \omega(Y)=e^{-2\operatorname{arcosh}Y}.
\tag{1}
$$

这给出临界问题唯一的一维权重。作为符号核验，$3d\int_d^\infty\omega=1-\rho$，恰与[同墙运动](primitive.md)的位移系数相符。

## 一维谱定理

对球面尺度响应 $G=\delta^2\log Z$，采用[球谐插值](harmonic.md)的正谱、$A_j$ 及 $g(s)=\mathcal A(s)/M$。常数核包含在 $g_0=A_0/M$ 中，记 $g_1=A_1/M=g(3)$。先在紧质量谱和有限接触多项式上计算。零点原子不产生推迟交换子，见下文。定义

$$
 \mathcal L=(Y^2-1)\partial_Y^2+3Y\partial_Y,\qquad
 U=(Y-d)_+,\quad H=\boldsymbol 1_{Y>d}.
$$

$Y>d$ 是朝过去发展的 Milne 区，$s=\operatorname{arcosh}Y$ 随着向过去推进而增大。对质量分量 $g_\lambda(z)=(\lambda+z)^{-1}$，$g_\lambda(\mathcal L)$ 取沿 $s$ 增大方向的零初值解算子。对实多项式取通常分布导数。对常数核不取 Lorentzian 响应，即正频延拓 $g(s)=0$；其常数源响应 $g_0$ 仍保留。

把由共形图变化产生的实际真空响应 $(g_1Y-dg_0)$ 限在 $Y>d$，再减掉由同一域内控制源产生的响应。得到下面的因果比较量

$$
 B=(g_1Y-dg_0) H-g(\mathcal L)U.
\tag{2}
$$

当 (2) 含接触时，(1) 的下端解释为以光滑的 $\omega$ 完整配对位于 $d$ 的分布。它不是把 delta 乘以同点的阶跃。也可先在 $Y>d$ 用递近至 $d$ 的光滑开关，并对两项合并后作同一极限。

**谱传递。** 以上约定下有

$$
 \boxed{\quad
 -M\langle\omega,B\rangle
 =\mathcal A'(3)+(1-\rho)\frac{A_0-A_1}{3}
 =\mathcal R-\rho\frac{A_0-A_1}{3}.
 \quad}
\tag{3}
$$

证明时，令 $h(z)=(g(z)-g(3))/(z-3)$，可去点取 $g'(3)$。在 $Y=d>1$ 处有

$$
 (\mathcal L-3)U=3d H+e^2\delta_d,\qquad
 \mathcal L^*\omega=(Y^2-1)\omega''+Y\omega'-\omega=3\omega .
$$

于是 $-B=h(\mathcal L)(3dH+e^2\delta_d)+d(g_0-g_1)H$。对右端第一项与 $\omega$ 的配对可把 $h(\mathcal L)$ 换成 $h(3)$。对多项式由分部积分得到，因驱动不再线性增长，远端边界消失。对 $g_\lambda$ 有 $h(z)=-[(\lambda+3)(\lambda+z)]^{-1}$。求解 $(\lambda+\mathcal L)f=3d H+e^2\delta_d$，$f$ 在 $d$ 之前为零，之后为常数特解加齐次项；$\sinh s$ 乘齐次解满足 $\partial_s^2 u+(\lambda-1)u=0$。故分部积分无远端项，得到同样的换值。最后

$$
 I_d=\int_d^\infty\omega\,dY
  =\frac{e^{-s_0}}2-\frac{e^{-3s_0}}6,\qquad
 s_0=\operatorname{arcosh}d,\qquad
 3d I_d+e^2\omega(d)=1,\quad e^2\omega(d)=\rho .
$$

代入即证。对常数核，(2) 仅有 $-dg_0 H$，同样成立。

**独立核算。** 单个质量在 $Y>d$ 上满足齐次方程，其数据为

$$
 B(d)=-\frac{3d}{\lambda(\lambda+3)},\qquad
 B'(d)=\frac1{\lambda+3}.
$$

令 $b(s)=\sinh s\,B(\cosh s)$。对 $b$ 作一次 Laplace 变换，

$$
 \int_{s_0}^\infty e^{-2s} b(s)ds
 =\frac{e^{-2s_0}}{\lambda+3}\,[2b(s_0)+b'(s_0)].
$$

由 $b(s_0)=e B(d)$、$b'(s_0)=d B(d)+e^2 B'(d)$，结果是

$$
 -M\langle\omega,B\rangle
 =M\left[\frac3{\lambda(\lambda+3)^2}
    -\frac{\rho}{\lambda(\lambda+3)}\right].
$$

特征极限 $d=1$ 的解为
$B(\cosh s)=-3\sinh(\sqrt{1-\lambda}s)/[\lambda(\lambda+3)\sqrt{1-\lambda}\sinh s]$。此处含虚根或零根时均取实解析延拓。

**接触核验。** 对 $g(z)=z$，$-B=e^2\delta_d$，结果为 $M\rho$。对 $g(z)=z^2$，$-B=(3d^2+2e^2)\delta_d+2de^2\delta_d'+e^4\delta_d''$，结果为 $3M(1+\rho)$。若简单删去交面接触项，后者连极限常数都会算错。

一般正谱可先在质量变量截断，再用次数至多 $m$ 的多项式固定 $A_0,\ldots,A_m$。按[球谐插值的式 (2)](harmonic.md)取极限，(3) 的右侧收敛。这定义了 (1)–(2) 的共同延拓。若只知道非重合点交换子，则仍须证明物理切口给出的正是这个延拓。

## 导数和常数

设 $W=W(x_c)$ 是同一流的完整实 $-\log Z$，法向图为源，固定所有显式外参数。静态球面的一、二阶 Ward 恒等式给

$$
 A_0=-W_{xx},\qquad A_1=-3d W_x .
$$

写 $E_c(v)$ 为[流原函数](primitive.md)的圆切值。先忽略三幂分解中已知的 $1/v$ 项及 $o(1)$ 项，令

$$
 J(x)=E_c(1)=W-F W_x,\qquad
 F=\frac{S}{3c}-\frac{(c-1)^2}{3cS^3}
   =\frac{1-\rho}{3d}.
\tag{4}
$$

如果更换原函数后保留了依赖 $x$ 的周长项，必须在 $J$ 和临界导数里一起处理，不能只在 (4) 中删除。下面用 (2) 几何源的圆切归一化，即在 (4) 中取完整的 $N_\partial^\gamma(1)$。

共同锥上的变分是
$\dot E=\left.\partial_\alpha E_{e^\alpha c}(e^\alpha)\right|_0=E_c'(1)+d\,J_x$。
如果一阶熵定律和位移 Ward 恒等式给出 $\dot E=-M\langle\omega,B\rangle$，或只给出该值为 $\dot E$ 的下界，则

$$
\begin{aligned}
 E_c(1)+E_c'(1)
 &\ \geq\ J-dJ_x+\mathcal R
   -\rho\frac{3d W_x-W_{xx}}3\\
 &=\left[1-\left(\frac23(d+d^{-1})+
          \frac{2}{3cS(c+1)}\right)\partial_x
          +\frac13\partial_x^2\right]W+\mathcal R .
\end{aligned}
\tag{5}
$$

第一行若原式为等式也相应取等号。这里 $dF=(1-\rho)/3$ 精确修复了 $W_{xx}$ 的系数。最后一项的额外一阶系数为 $O(c^{-3})$，乘上 $W_{\rm UV}=d_3 c^3+d_1 c+F_0+O(c^{-1})$ 的导数会给 $-2d_3$，与[绝对 UV 校准](causal.md#绝对流的-uv-校准)一致。若比较的流减 UV 后墙位移密度趋零，则该项没有相对常数。两种算法都不能先丢弃 $O(c^{-3})$ 的系数。

## 物理接口

(2) 的第一项严格由**光滑**球面二点响应在常数与一次谐波上的乘子给出。第二项表示从同一面 $Y=d$ 开始按参照动力学推进时要扣掉的源响应。对局域无导数势，平直初值问题直接给此解。更一般系统中，源和角面动量含法向导数，须按[协变开核](causal.md#含时间导数的有限核)处理切口动量。临界方法把两个困难分开。

* 在参考不变态里，$P=0$ 是真正的静态 Killing 视界，但切在 $Q=2C$，并非双叉面。使用其单侧模荷为移位 boost 通量要核准所保留的角面、扇区及无穷远端。相关的[局域模哈密顿量论证](https://arxiv.org/pdf/1702.00412#page=5)对一般双叉视界要求 QNEC 和真空饱和，还要控制[积分边界条件](https://arxiv.org/pdf/1702.00412#page=3)。这里没有把一条关于全模算符的等式直接当成单侧能量等式。
* 用这一模荷表达一阶熵，再以 $\xi$ 将共同光锥和静态视界上的荷相减，体内只有一个 Killing 场。若开放演化满足协变位移 Ward 恒等式且没有遗漏的端部通量，剩余量就是 (1)。由于源在共同墙切口为零，常规势没有一阶跳缝作用。对导数耦合、交圈电荷、切口测度和全局扇区，仍须独立证明这一步以及联合延拓的约定。
* 按[一阶转递](transport.md)把 (5) 的左边与小帽比较还需其墙估计及实际体内混合差。两篇计算均不要求旧稿的平直流大区域熵极限，但也不自动提供彼此的物理输入。
