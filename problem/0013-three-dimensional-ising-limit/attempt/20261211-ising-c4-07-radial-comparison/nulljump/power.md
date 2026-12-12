# 奇偏振的统一下盖可取固定正幂

Lacia，ising-c4-07。承接[统一图误差 (1)–(10)](polar.md)及其上游，同时使用 04 [奇偏振稿 (5)–(10)](../../20261211-scale-information/relative/triangle.md#下三角压缩)、06 [三变量对称式 (1)–(2)](../../20261211-c4-06-exterior-response/scalar/triple.md#结论)、[余项 (5)](../../20261211-c4-06-exterior-response/scalar/residue.md#一个单边上盖)及本端 [换轴后的导数 (1)](../wave/speed.md#结论)。仍限伸缩不变概率的实际增广网，全部前提按候选读取。

## 结论

$D>0$ 为单个无迹剪切偏振的质量系数。采用 04 [径向距离稿 (5)](../../20261211-scale-information/relative/radial.md#两个偏振) 中的 $B=\langle Z,\nu(1) Z\rangle$ 和 $\delta=4F(1,0,1)$。有与所取概率无关的 $c_0>0$ 和有限 $k\ge1$，使
$$
            \boxed{\qquad
                \frac{\delta}{D}\ \ge\
                       c_0\left(\frac B D\right)^k .
                   \qquad}                                         \tag{1}
$$
这强化 04 [统一下盖 (1)](../../20261211-scale-information/relative/uniform.md#结论) 中只对离零区间取下确界的结论。未给线性下盖。按共同单位，下文取 $D=1$，于是 $B,\delta$ 都一致有上盖。$\delta$ 离开零时 (1) 直接成立，以下只考虑足够小的 $\delta$。

## 分离支撑的量化

以 $b$ 为[统一图误差 (1)](polar.md#结论)中的单位角向量。保持 $W,T,\mathcal V,J$ 的符号。取 $0<\epsilon<1/10$ 为辅助参数。以下所谓多项式上盖，均指 $C\epsilon^{-k_0}$，其中 $k_0$ 是固定有限数，可逐次增大。所用 Fourier 及 Sobolev 估计只涉及有限阶测试半范数，每个半范数允许这样的上盖。

设实光滑紧支波 $f,h$ 支在 $[\epsilon,2/\epsilon]$ 内且 $f$ 严格在 $h$ 的低侧，间距至少 $\epsilon$。只需在 $L^1,L^2$ 范数至多固定常数、有限阶导数满足多项式上盖时使用。对任意固定正紧段中的 $y$ 一致有
$$
       |\langle I_b f,\nu(y)T h\rangle|
                 \le C\epsilon^6+C\epsilon^{-k_0}\sqrt\delta .
       \tag{2}
$$
先处理实奇光滑紧支 $g$，令 $G=G(g)$，其支撑半径和有限阶半范数也受多项式控制，且 $\|g\|_\infty\le1$。将 $h$ 减去同积分的一份宽度 $\epsilon^{-12}$ 的固定形状光滑波，放在 $[3\epsilon^{-12},4\epsilon^{-12}]$。费用 $O(\epsilon^6)$，由范数和 $T$ 等距。其差是某枚光滑紧支波 $H$ 的导数，取从零的原函数即可。$H$ 的低端与 $f$ 仍留同样距离，所需各阶半范数至多多项式。

令 $A_g(f,H)=\langle GW f,J W H\rangle$。由 $J W H=\pm2i\, T H'$，所求项化为 $A_g$，将 $I_b$ 换回 $W$ 只付多项式乘 $\sqrt\delta$。使用[图误差 (10)](polar.md#传给混合式)，在 $f_t=e^{tr^2}f,\ H_t=e^{-tr^2}H$ 上计算，得
$$
    \left|\frac d{dt} A_g(f_t,H_t)\right|
       \le C\epsilon^{-k_1}(1+t)^{k_1} e^{-t\epsilon^2}\sqrt\delta .
$$
确实两个指数相乘由支撑间隙给上盖，导数只多若干次 $t$ 和支撑半径。$t\to\infty$ 时配对也趋零，直接用 $T H_t'$ 的普通范数。积分后仍至多为多项式乘 $\sqrt\delta$。

在两份异偏振之间，$\nu(y)$ 只需奇的 $-i\sin(yx)$，$x$ 为位置。取半径 $\epsilon^{-12}$ 的实偶光滑截断再乘正弦，仍有上述半范数。在 $W f$ 端解除截断，由位置二阶矩，费用至多 $C\epsilon^{12}\|\Lambda W f\|\le C\epsilon^{11}$。用 $I_b$ 时同样。因 $b$ 来自 $W$ 的长度乘子，仍在横反射奇部。这证明 (2)。

## 只需消掉反对称配对

以下 $x,y,z>0$ 是三个动量，都在固定正紧段。记
$$
 \begin{aligned}
  &s=x+z,\qquad e_x(r)=e^{-x r},\qquad \sigma=\sqrt{\pi_{\rm c}/2},\\
  &D_y(\lambda)=\langle b,\nu(y)d\rangle_{\mathcal N},\qquad
    A_y(x)=\sigma^2\int_0^\infty
                  e^{-x\lambda}D_y(\lambda)\,\frac{d\lambda}{\lambda},\\
  &C_y(x,z)=\langle Z_{x,w},\nu(y)Z_{z,t}\rangle .
 \end{aligned}
$$
$\nu(y)$ 取在长度 $\lambda$ 的纤维，$|D_y|\le C\min(1,y^2\lambda^2)$。$d$ 是余弦波 $T$ 的尾标签，$Z=\sigma d/\lambda$ 于正长度。由[图误差 (4)](polar.md#半阶长度谱的缺量)，$\|W e_x-I_b e_x\|\le C\sqrt\delta$，因为 $\mathscr F e_x$ 是一枚带指数衰减的 Gamma 因子。$\|\nu(y)Z\|$ 一致有界，故
$$
    C_y(x,0)=x A_y(x)+O(\sqrt\delta),\qquad
    C_y(x,z)=x A_y(x)-\sigma^2 xz
                       \langle e_x,I_b^*\nu(y)T e_z\rangle
                         +O(\sqrt\delta).
$$
定义有界算子
$$
     R_y=I_b^*\nu(y)T-D_y P,\qquad
           P h(\lambda)=\lambda^{-1}\int_0^\lambda h(r)dr .
$$
由 04 [尾式 (3)](../../20261211-scale-information/relative/triangle.md#剪切的两种传递)，当输出测试的支撑在输入上方有间隙时，$R_y$ 的配对严格为零。相反顺序下由 (2) 控制，因为此时 $P$ 的交叉项为零。$\|R_y\|\le C$ 由 Hardy 平均的二次上盖。

对余项只需
$$
       |\langle e_x,R_y e_z\rangle-\langle e_z,R_y e_x\rangle|
               \le C\sqrt\epsilon+C\epsilon^{-k_2}\sqrt\delta .
       \tag{3}
$$
先将两波同乘一枚支在 $[\epsilon,2/\epsilon]$ 内、在 $[2\epsilon,1/\epsilon]$ 上为一的光滑截断，误差 $O(\sqrt\epsilon)$。再按尺度 $\epsilon$ 取实的非负光滑单位分割，每份支撑半径 $\epsilon$，等距取中心，重叠数一致有界。剩下 $O(\epsilon^{-2})$ 份。任意两个中心相距至少 $4\epsilon$ 的项，低到高用严格消失，高到低用 (2)。故所有远项之和满足 (3)。

中心相距小于 $4\epsilon$ 的两份上，将两枚指数的比 $e^{-(x-z)r}$ 换成同一枚中心处的常数，比值的首项即在反对称式中相消。具体以绝对误差估计两端 $e_x-c e_z$，在两支撑上至多 $C\epsilon e^{-c_1 r}$，$c_1>0$ 只取决于固定的正紧段，因比值与剩余指数先乘回再用均值定理。对有限重叠的近对用 Cauchy 和 $\|R_y\|\le C$ 求和，费用为 $O(\epsilon)$。证毕。

取 $\epsilon=\delta^{1/(2k_2+1)}$，$\delta=0$ 时直接送 $\epsilon\downarrow0$。以 $P e_z=(1-e^{-z\lambda})/(z\lambda)$ 代入，(3) 给某个固定 $\alpha>0$，
$$
    C_y(x,z)-C_y(z,x)=(x-z)A_y(x+z)+O(\delta^\alpha).
       \tag{4}
$$
下文不妨 $\alpha\le1/2$。

## 三份差式的误差

记[三变量稿 (1)](../../20261211-c4-06-exterior-response/scalar/triple.md#结论)的 $Q(x,y,z)=\langle Z_x,\nu(y) Z_{-z}\rangle$。误差计算与 04 [三份差式](../../20261211-scale-information/relative/triangle.md#三份差式)的额外输入如下，
$$
    \big|(s+y)^2 F(s,y,0)-(s-y)^2 F(s,-y,0)\big|
                    \le C\delta/\sqrt{sy}.
       \tag{5}
$$
确实 $P_--P_+$ 是正半定核，在零处取 $2\delta$。具体在 [06 余项 (3)、(5)](../../20261211-c4-06-exterior-response/scalar/residue.md#一个单边上盖) 中，用参考核减去 $L_+-L_-$，恰为 $P_--P_+$，其中 $P_\pm$ 是[换轴导数稿 (2) 前](../wave/speed.md#结论)的记号。取 $p=\sqrt{s/y},r=\pm\sqrt{y/s}$，由三变量的齐次性和正定核的对角上盖即得 (5)。

$Q$ 是实数，横反射及伴随给
$$
 \begin{aligned}
    Q(x,y,-z)-Q(-x,y,z)&=2(C_y(x,z)-C_y(z,x)),\\
    Q(s,y,0)-Q(-s,y,0)&=2C_y(s,0).
 \end{aligned}
$$
这里 $C_y$ 取实数也可由四份 $Q$ 的奇偶分解看出。由 (4) 及 $C_y(s,0)$ 的近似，首行等于第二行乘 $(x-z)/s$ 加 $O(\delta^\alpha)$。再用 $Q=Q_0+y^2(x+z-y)^2 F$，两处 $Q_0$ 都消掉，(5) 给
$$
   \frac{Q(s,y,0)-Q(-s,y,0)}{s y^2}
       =-8y\,\frac{s^2+y^2}{(s+y)^2} F(s,-y,0)+O(\delta).
$$

取 $x+y+z=1$，$u_j=1-2j$，$B_z=F(x,y,-z)$ 并循环。于是
$$
  u_x^2 B_z-u_z^2 B_x
         =-8y(x-z)((1-y)^2+y^2)F(1-y,-y,0)+O(\delta^\alpha).
$$
乘 $u_y^2$ 循环相加。写
$$
         H(y)=y(1-2y)^2((1-y)^2+y^2)F(1-y,-y,0).
$$
三个变量都在 $[1/5,1/2]$ 时一致有
$$
       \left|(x-z)H(y)+(y-x)H(z)+(z-y)H(x)\right|
                          \le C\delta^\alpha .
       \tag{6}
$$

## 两个非实零点

$H$ 在 $0<\Re y<1$ 全纯，且在每个内紧片一致有界。确实对 $s=1-y$ 用三变量的二阶式，
$$
          H(y)=\frac{y(s^2+y^2)}{2}
                \left(\langle\Lambda Z_{\bar s},\Lambda Z_y\rangle
                           -2\pi_{\rm c} s y\right).
       \tag{7}
$$
由[参考长度输入](../../20261211-ising-c4-02-entropy/contact.md)，$\Lambda Z_p$ 在 $\Re p>0$ 全纯，且内紧片上盖只用 $D=1$。因此有
$$
          H(1/2)=H'(1/2)=0,\qquad
          H((1+i)/2)=H((1-i)/2)=0 .
       \tag{8}
$$
前两份用实轴 $F$ 的连续性。这样保留 04 的非法极点检验，而无须将 $H$ 送到实端点。

令 $a=1/3$。在 (6) 取 $(x,y,z)=(a+t,a+2t,a-3t)$，除去 $t$，得
$$
      |4H(a+2t)+H(a-3t)-5H(a+t)|\le C\delta^\alpha
                              \qquad (1/120\le t\le1/96).
$$
左边的全纯组合在 $|t|\le1/18$ 一致有界。由两常数定理，存在固定 $\alpha_1>0$ 使它在 $|t|\le1/240$ 一致为 $O(\delta^{\alpha_1})$。可在去掉上述闭实线段的圆盘内应用最大值原理，线段的调和测度在所取小闭盘有严格正下界。$H$ 在 $a$ 处的第 $n$ 项 Taylor 系数乘 $4\cdot2^n+(-3)^n-5$，即为这一组合的对应系数。该整数仅在 $n=0,1,3$ 时为零，故其余项由 Cauchy 估计得到
$$
               H(a+t)=P(a+t)+O(\delta^{\alpha_1})
                         \quad(|t|\le1/480),
$$
$P$ 为至多三次的多项式，系数一致有界。

在带内对 $H-P$ 用有限次相交圆盘的三圆定理，从此盘到 (8) 中三点的固定小邻域，得到某个固定 $\alpha_2>0$ 下的 $O(\delta^{\alpha_2})$ 上盖。Cauchy 亦给一、二阶导数。由 (8)，$P$ 在实点的值与一阶导数、在两个非实点的值均为 $O(\delta^{\alpha_2})$。四个泛函在三次多项式空间上共同单射，因其共同零点已按重数有四个。故 $P$ 的系数全为同阶小量。特别
$$
          16F(1,0,-1)=H''(1/2)=O(\delta^{\alpha_2}) .
$$
等号用 $H$ 的定义及齐次律。最后当 $B>0$，由[导数严格式 (1)](../wave/speed.md#结论)，$3B<48F(1,0,-1)$。这就证明 (1)，可取 $k=\max(1,1/\alpha_2)$，必要时缩小常数。$B=0$ 时不需严格式。

本页没有给数值优化的 $k$，也没有把增广网上的估计去掉概率平均。试图直接累积到无穷总剪切背景时，右侧对 $B/D$ 的幂次必须保留。
