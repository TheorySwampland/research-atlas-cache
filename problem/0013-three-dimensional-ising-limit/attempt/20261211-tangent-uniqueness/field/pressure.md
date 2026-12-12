# 从一个高斯窗的高尾选择全部二点和体压

## 结论

沿用[联合密度稿](density.md)的假设、$\psi(x)=e^{-|x|^2}$、$A_R^2=\operatorname{Var}\sum_z\psi(z/R)\sigma_z$ 和 $X_R(f)=A_R^{-1}\sum_z f(z/R)\sigma_z$。压力 $P(h)=\int_0^h m(u)\,du$ 按临界齐次场、每站、相对零场定义。令
$$
     K_R(t;f)=\log E e^{t X_R(f)},\qquad
     K_X(t;f)=\log E e^{t X(f)}
$$
其中 $X$ 是任一实际切线。记 $D_k(R)=(E X_R(\psi)^{2k})^{1/(2k)}$。下列五项等价。

1. 只对一个高斯窗有
    $$
     \lim_{t\to\infty}
       \frac{\limsup_{R\to\infty}K_R(t;\psi)}
            {\liminf_{R\to\infty}K_R(t;\psi)}=1.                    \tag{1}
    $$
2. $\displaystyle\lim_{k\to\infty}\frac{\limsup_R D_k(R)}{\liminf_R D_k(R)}=1$。不要求任一固定高阶矩收敛。
3. 对 $t=1,2,3$，每个 $R^3 P(t/A_R)$ 在 $R\to\infty$ 时有极限。
4. 存在 $H,C>0$，$\frac{3+s_-}{2}\le H\le\frac{3+s_+}{2}$，使 $A_R$ 正则变化、指数为 $H$，且对所有实 $t$ 有
    $$
                       R^3 P(t/A_R)\longrightarrow C |t|^{3/H}.
                                                                    \tag{2}
    $$
5. 存在共同 $H,C$，范围同上，任意非零实 Schwartz 窗 $f$ 满足
    $$
            K_X(t;f)\sim C t^{3/H}\int |f(x)|^{3/H}\,dx
                              \qquad(t\to\infty),                  \tag{3}
    $$
    对所有切线一致。

任一项成立并采用 [Qiu 的二点旋转定理 A](https://arxiv.org/html/2611.35889v1#S1.SS2)，就给出**二点切线唯一**，协方差为 $c_H |x-y|^{2H-6}$，常数由高斯窗方差一决定。相应 $\chi_R,q(R),m(h)$ 都正则变化，指数分别是 $2H-3,2H-6,3/H-1$。特别地，**仅仅 $X_R(\psi)$ 的一维分布收敛**便足以得到上述全部结论。本文没有证明 (1) 或其余等价项在原格上实际成立，也没有从二点唯一推出其余高阶矩唯一。

## 空间常场的误差

给定边长 $n$ 的格立方。一组任意实外场在盒内取固定值 $h$ 时，各内站磁化同齐次全空间 $m(h)$ 的差至多 $2a_l^+\lesssim\sqrt{q(l)}$，其中 $l$ 是到盒外的格距，常数内允许一格偏移。确实，条件于紧邻外层，任意图样被全正全负夹住，差由 [Ding–Song–Sun 边界影响比较](https://arxiv.org/abs/2107.09243) 上盖到撤场时的正负差。用站数和尺度比较得
$$
  \sum_{l\le n} C n^2\sqrt{q(l)}
                 \le C' n^3\sqrt{q(n)} .                          \tag{4}
$$
此处使用 $(3-s_-)/2<1$，对小距离可调大常数。于是
$$
 \left|n^{-3}\log E e^{h\sum_{[0,n)^3}\sigma_z}-P(h)\right|
                    \le C |h|\sqrt{q(n)} .                         \tag{5}
$$
它以全尺度接线估计为输入。此前在只有部分尺度受控时的压力比较见[切面稿 (6)](../core/surface.md)。

沿任意 $X_R\to X$ 的子列，取 $h=t/A_R,\ n=\lfloor LR\rfloor,\ L\ge1$。(5) 乘 $R^3$ 后，误差至多 $C|t| L^{-1/2}$。固定 $L$ 后，锐窗读数和指数矩收敛，由二点可积包络近似、Wick 上界即可。故存在
$$
 \Pi_X(t):=\lim_{R\to\infty} R^3 P(t/A_R)
     =\lim_{L\to\infty} L^{-3}K_X(t;\mathbf1_{[0,L)^3}).           \tag{6}
$$
左侧沿所取子列。该极限是偶凸函数，$\Pi_X(0)=0$。对 $t>0$，用 $A_r\asymp A_R/t$ 的匹配半径及[正场估计 (8)](positive-field.md)，有 $R^3P(t/A_R)\asymp(R/r)^3$，常数不依赖 $t$，只须 $R$ 对固定 $t$ 充分大。特别地 $\Pi_X$ 在正轴严格正、严格递增，且
$$
 \begin{array}{ll}
   t^{6/(3+s_+)}\lesssim\Pi_X(t)\lesssim t^{6/(3+s_-)}
                          & (t\ge1),\\
   t^{6/(3+s_-)}\lesssim\Pi_X(t)\lesssim t^{6/(3+s_+)}
                          & (0<t\le1).
 \end{array}                                                       \tag{7}
$$
按固定倍数改变自变量只造成统一的固定倍数变化。这些比较来自 $A_R/A_r\asymp (R/r)^{3/2}\sqrt{\chi_R/\chi_r}$。

## 任意实窗口的高场局部公式

任意固定非零实 Schwartz 窗 $f$，有某个 $\epsilon>0$ 使
$$
 K_X(t;f)
      =\int_{\mathbb R^3}\Pi_X(t f(x))\,dx
                                  +O_f(t^{-\epsilon}\Pi_X(t)),
                       \qquad t\to\infty.                          \tag{8}
$$
误差对切线一致，右边主项与 $\Pi_X(t)$ 同阶。主项上界由凸性、固定倍率比较及 $\int|f|<\infty$，下界取 $f$ 的绝对值有正下界的一枚小球。

在原格上固定 $t\ge1$，取 $0<\delta\le1$。按格边长 $n=\lfloor\delta R\rfloor$ 平铺，$f_\delta$ 在每块上取 $f$ 在一角的值。以 $f_\delta$ 替换 $f$，原格对数矩母函数的误差至多
$$
 \frac{C_f t}{A_R}\,\delta R^3\,m(C_f t/A_R)
                         \lesssim_f\delta R^3P(t/A_R).
$$
因为逐站场绝对值至多 $C_f t/A_R$，FKG 将磁化夹在两齐次场之间，且误差窗绝对值总和为 $O_f(\delta R^3)$。最后一步用匹配半径的磁化、体压比较。相同上界也适用于以 $P$ 逐站求和的替换。

对分块常源，沿强度积分，用 (4) 逐块比较任意外部背景与各自的空间常场。各块绝对权乘站数之和至多 $C_f R^3$。因此
$$
 \left|K_R(t;f)-\sum_z P(t f(z/R)/A_R)\right|
   \le C_f\left(\delta R^3 P(t/A_R)
                      +t\,\delta^{-(3-s_-)/2}\right).
$$
对无限支撑可先取有限块，再用绝对可和性。固定 $t,\delta$，沿原子列取极限，和式趋于 $\int\Pi_X(t f)$，由凸函数收敛在紧区间上一致及快速衰减尾界。取 $\delta=t^{-\epsilon}$，其中 $0<\epsilon<(6/(3+s_+)-1)/(1+(3-s_-)/2)$，用 (7) 即得 (8)。

## 一个窗口决定尺度因子

对 $a>0$ 记 $f_a(x)=f(x/a)$，
$$
 c_X(a)=\sqrt{E X(\psi_a)^2},\qquad
 X^a(f)=X(f_a)/c_X(a).
$$
沿给出 $X$ 的子列，$A_{aR}/A_R\to c_X(a)>0$，且 $X^a$ 是另一枚实际切线。由 (6) 和凸函数收敛，
$$
                 \Pi_{X^a}(t)=a^3\Pi_X(t/c_X(a)).                  \tag{9}
$$

假设 (1)。任取一枚基准切线 $X_0$，记 $K_0(t)=K_{X_0}(t;\psi)$。固定 $t$，原格上、下极限即切线族中相应的上、下确界，因而 $K_X(t;\psi)\sim K_0(t)$ 对全部切线一致。另一方面 (8) 给
$$
 \frac{K_{X^a}(t c_X(a);\psi)}{K_X(t;\psi)}
             =\frac{K_X(t;\psi_a)}{K_X(t;\psi)}
                         \longrightarrow a^3 .
$$
所以 $K_0(t c_X(a))/K_0(t)\to a^3$。这对每个固定 $a$ 只允许一个 $c_X(a)$：若 $b>c>0$，凸性与 $K_0(0)=0$ 给 $K_0(tb)/K_0(tc)\ge b/c$。由任意子列紧性，$A_{aR}/A_R$ 因此沿全列有极限。它关于 $a$ 连续且乘法，故为 $a^H$，指数范围由滑动尺度界给出。

## 由高斯积分恢复真实体压

仍假设 (1)。取
$$
               T_X(t)=\int_{\mathbb R^3}\Pi_X(t\psi(x))\,dx .
$$
固定 $t>0$，在 $X^a$ 上使用 (8)，强度取 $a^H t$，并用 (9)，得到
$$
                  a^{-3}K_{X^a}(a^H t;\psi)\longrightarrow T_X(t)
                                     \qquad(a\to\infty).
$$
因为 (1) 的相对比较对变化的切线 $X^a$ 仍然一致，$T_X(t)$ 与 $X$ 无关。再由 (9)，$T_X(a^H t)=a^3 T_X(t)$，故 $T_X(t)=C_0 t^{3/H}$。

对实 $z$，令 $g(z)=\Pi_X(e^z)$ 和 $Ag(z)=\int_0^\infty u^{1/2}g(z-u)\,du$。径向积分给 $T_X(e^z)=2\pi Ag(z)$。再作用一次，
$$
       A^2g(z)=\frac{\pi}{8}\int_0^\infty u^2 g(z-u)\,du .
$$
由 (7)，积分在负无穷端指数收敛。对最后一式作三次微分可恢复 $g$。故 $\Pi_X(t)=C t^{3/H}$，其中 $C=C_0/\int\psi^{3/H}$。任意子列具有同一压力极限，这就给出第 4 项。

反过来由第 4 项及 (8) 立即有第 5 项，第 5 项蕴涵第 1 项。第 4 项也蕴涵第 3 项。为证第 3 项已足够，记三个共同的正极限为 $p_1,p_2,p_3$。应用 (9) 于任意 $X^a$，得
$$
           \frac{\Pi_X(j/c_X(a))}{\Pi_X(1/c_X(a))}
                         =p_j/p_1\qquad(j=2,3).
$$
尺度界给连续函数 $c_X(a)$ 在零端趋零、无穷端趋于无穷，故 $1/c_X(a)$ 遍及正轴。两个倍率生成稠密乘法群，连续性迫使 $\Pi_X(t)=p_1t^\rho$ 于 $t>0$，指数由 $p_2/p_1$ 确定。代回 (9) 得 $c_X(a)=a^{3/\rho}$，从而有第 4 项。

## 任意高阶的原矩

若第 2 项成立，则任给 $\delta>0$，所有充分大的 $k$ 及任意两切线 $X,X'$ 有
$$
                   E X(\psi)^{2k}\le (1+\delta)^{2k}E X'(\psi)^{2k}.
$$
对指数级数求和，未比较的有限首段由统一多项式控制。因此
$$
               e^{K_X(t;\psi)}
              \le e^{K_{X'}((1+\delta)t;\psi)}+C_\delta(1+t)^{C_\delta}.
$$
由 (7)、(8)，多项式对高场对数主项无影响。凸性及 $K_{X'}(2t;\psi)\le C K_{X'}(t;\psi)$ 给放大 $1+\delta$ 的相对代价至多 $1+C\delta$，故有第 1 项。

若第 5 项成立，则在 $\psi$ 上有共同的 $K_X(t;\psi)\sim D t^\rho$，$\rho=3/H>1,\ D=C\int\psi^\rho$。凸性给 $K_X'(t;\psi)\sim \rho D t^{\rho-1}$，其一致性可用固定左右差商再缩小步长。因此[鞍点公式 (1)](saddle.md)给
$$
       \log \Pr\{|X(\psi)|\ge x\}\sim -B x^\nu,\qquad
       \nu=\frac{\rho}{\rho-1},\quad
       B=(\rho-1)D(\rho D)^{-\nu},
$$
在切线间一致。用 $B\pm\delta$ 夹逼大 $x$ 尾，积分 $2k x^{2k-1}$ 乘此尾，得高阶矩的 $1/(2k)$ 次根与
$$
                 B^{-1/\nu}\Gamma(1+2k/\nu)^{1/(2k)}
$$
之比趋一，切线间一致，因任意固定首段积分的相应根有界而上式发散。固定 $k$ 的原格上下极限正是切线矩的极值，给出第 2 项。

## 二点与磁化指数

前面至此没有用旋转不变性。最后为取出二点，任意子列可再抽取位移核测度
$$
 \nu_R=(R^3/A_R^2)\sum_{z\in\mathbb Z^3}G(z)\delta_{z/R}
      \ \longrightarrow\ \nu
$$
模糊收敛。由于 $A_R^2\asymp R^3\chi_R$，这是有界正倍数的 [Qiu 定理 A](https://arxiv.org/html/2611.35889v1#S1.SS2) 所用的二点切线。该定理陈述针对整数宽度，实宽换为下取整后位移测试的改变量趋零，比例常数可再抽取。因此 $\nu$ 径向。二点幂界排除原点原子并控制快速衰减尾。由高斯自卷积，
$$
            a^{2H}=(\pi/2)^{3/2}a^3
                     \int e^{-|z|^2/(2a^2)}\,\nu(dz).
$$
这在所有 $a>0$ 上给出 $|z|^2$ 推前测度的 Laplace 变换。唯一性和径向性因此给 $\nu(dz)=c_H |z|^{2H-6}\,dz$，常数由 $a=1$ 确定。单位立方的 $\nu$ 质量给 $\chi_R\sim c A_R^2/R^3$。在非原点用[二点相对梯度界](../higher/fusion.md)将弱收敛传为紧集逐点收敛，得 $q(R)\sim c_H A_R^2/R^6$。

最后 $A_R$ 对高斯窗是连续严格递增的，且趋于无穷。故 $1/A_R$ 走遍一段零点右邻域。由 (2) 除以 $t=1$ 的同式，$P$ 在零端正则变化、指数 $3/H$，凸性和差商给 $h m(h)/P(h)\to3/H$。这证明所述三个指数结论。


## 原格高排名零点的等价读数

还有一种只在高斯窗上测量的同一条件。令 $\zeta_j(R)$ 是方差归一后 $X_R(\psi)$ 的正特征零点，按重数递增。上述五项等价于
$$
          \lim_{j\to\infty}\frac{\limsup_{R\to\infty}\zeta_j(R)}
                                  {\liminf_{R\to\infty}\zeta_j(R)}=1 .
                                                                    \tag{10}
$$
不要求任何固定排名的零点极限存在。在这些等价条件下，对任意非负非零 Schwartz 窗 $f$，其切线正零点计数函数满足
$$
      N_X(y;f)\sim
         \frac{C\sin(\pi\rho/2)}{\pi}\,
                    y^\rho\int f(x)^\rho\,dx,\qquad
      \rho=3/H,\qquad y\to\infty,                                  \tag{11}
$$
在切线间一致。

为证，按[原格排名界 (1)](zero.md)和全尺度比较，每条切线在 $f$ 上都有无穷多个有限正零点，且以 $z_j$ 记第 $j$ 枚，
$$
            c j^{(3+s_-)/6}\le z_j\le C_f j^{(3+s_+)/6}.
$$
这里及下文常数可依 $f$。这是先固定 $j$ 取格极限，原格常数与 $j$ 无关。沿任意场收敛子列，各固定排名的根依重数收敛到对应的切线根。零点乘积没有额外高斯项，在 $(0,\infty)$ 上
$$
                      K_X(t;f)=\sum_j\log(1+t^2/z_j^2).
$$
若 (10) 成立，任给 $\delta>0$，任意两切线的 $\psi$ 根在足够大排名后都相差至多 $1+\delta$ 倍。因此 $K_X(t;\psi)\le K_{X'}((1+\delta)t;\psi)+C_\delta\log(2+t)$。和原矩条件的证明一样，这给 (1)。

反向假设 (3)，记 $D=C\int f^\rho$，取任意 $t\to\infty$ 和变化的切线。对
$$
               \nu_t=t^{-\rho}\sum_j\delta_{z_j/t}
$$
有 $\nu_t(0,u]\le C_f u^\rho$，因为 $z_j\le tu$ 的各项在 $K_X(tu;f)$ 中至少贡献 $\log 2$，小 $tu$ 用 Wick 二次界。于是 $\nu_t$ 模糊紧，对任意子列极限 $\nu$ 及每个 $s>0$，
$$
         \int_0^\infty\log(1+s^2/u^2)\,\nu(du)=D s^\rho .
$$
零端和无穷端由上述计数上盖逐壳处理，分别使用 $\rho>0$ 和 $\rho<2$。对 $s^2$ 求导，得到 $u^2$ 推前测度的 Stieltjes 变换，从而确定测度。分部积分给
$$
 \int_0^\infty\log(1+s^2/u^2)\,d(u^\rho)
                     =\pi s^\rho/\sin(\pi\rho/2),
$$
故 $\nu(0,u]=D\sin(\pi\rho/2)u^\rho/\pi$。在 $u=1$ 取质量即得 (11)，取广义逆给出各高排名根的一致渐近，特别有 (10)。
